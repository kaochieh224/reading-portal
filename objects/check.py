"""Verify the configured pilot and the exact files reviewed in the studio."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import subprocess
import sys

sys.dont_write_bytecode = True
SRC = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC))
import build
from config import (ROOT, CATALOG, MANIFEST, ASSETS, LODS, ROSE, CRANE, VIEWS,
                    TEXTURES, MAP_SIZE, QA, PILOT, NEUTRAL, ORIGINAL, DETAILS,
                    LOD_PLATE, COMPARISON, REVISION, REVIEW, WEAR_PLATE,
                    IMAGE_LIMIT, BYTE_TARGET, BYTE_TOTAL, POSITION_EPS_M, LOD_SIZE_TOLERANCE)
from inspect_glb import Glb, geometry, require


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def inventory(pending):
    records = read(MANIFEST)
    ids = [a.id for a in ASSETS]
    require(len(ids) == len(set(ids)) and [r["id"] for r in records] == ids,
            "Manifest does not match the configured pilot")
    require(len(set(r["object"] for r in records)) == len(ids), "Duplicate object")
    catalog = read(CATALOG)[1:]
    folders = {p.name for p in ROOT.iterdir() if p.is_dir() and re.fullmatch("[0-9a-f]{8}", p.name)}
    require(folders == set(ids) and not (ROOT/"glb").exists(), "Unexpected model folders")
    for asset, row in zip(ASSETS, records):
        rows = [r for r in catalog if r["id"] == asset.id]
        require(len(rows) == 1 and rows[0]["k"] == asset.k and asset.title in rows[0]["t"],
                "Catalog mismatch "+asset.id)
        require(set(asset.path.parent.iterdir()) == {asset.path, asset.note},
                "Expected exactly the GLB and why.txt for "+asset.id)
        require(row["status"] in (("built", "passed") if pending else ("passed",)),
                "Missing review for "+asset.id)
        why = row["why"]
        require(row["object"].strip() and row["confidence"] in ("high", "low") and
                isinstance(row["seed"], int) and re.fullmatch(r"[^。！!？?\n]+。", why)
                and re.search(r"[\u4e00-\u9fff]", why) and not re.search("不是.*而是", why)
                and asset.note.read_text(encoding="utf8").strip() == why,
                "Invalid name, seed, confidence or explanation for "+asset.id)
    return records


def inspect_asset(asset, record):
    data = asset.path.read_bytes()
    require(0 < len(data) <= BYTE_TARGET, "GLB size "+asset.id)
    model = Glb(asset.path)
    names, textures = model.check_palette()
    levels = [geometry(tris) for tris in model.levels()]
    require(record["materials"] == names and record["tris"] == [s["tris"] for s in levels],
            "Material or triangle list mismatch "+asset.id)
    sizes = record["size_m"]
    require(len(sizes) == 3 and all(x > 0 and abs(x-y) <= POSITION_EPS_M
            for x, y in zip(sizes, levels[0]["size_m"])), "Size mismatch "+asset.id)
    for name, level in zip(LODS, levels):
        if asset.id == CRANE.id:
            require(level["contact_area_mm2"] > 0, "Missing flat belly "+name)
        require(all(abs(x-y) <= LOD_SIZE_TOLERANCE*x for x, y in zip(sizes, level["size_m"])),
                f"LOD size exceeds {LOD_SIZE_TOLERANCE:.0%} tolerance {asset.id} {name}")
    # Check the generator without overwriting the files under review.
    rebuilt, expected = build.build(asset)
    require(rebuilt == data, "GLB differs from the seeded rebuild "+asset.id)
    require(record == {**expected, "status": record["status"]}, "Metadata differs "+asset.id)
    print(asset.id, len(data), "B", record["tris"], "support mm", levels[0]["support_mm"],
          "shells", [level["shells"] for level in levels], flush=True)
    return levels, textures


def check_textures(used):
    require(used == set(TEXTURES.iterdir()), "Missing or unreferenced shared texture")
    for path in used:
        head = path.read_bytes()[:24]
        key = path.stem.removesuffix("-n").removesuffix("-mr")
        require(path.suffix == ".png" and head.startswith(b"\x89PNG\r\n\x1a\n") and
                struct.unpack(">II", head[16:]) == MAP_SIZE.get(key, MAP_SIZE["default"]),
                "Invalid texture "+path.name)


def check_plates():
    plates = {PILOT, NEUTRAL, DETAILS, LOD_PLATE, COMPARISON, REVISION, WEAR_PLATE,
              *(a.plate for a in ASSETS)}
    plates.update(ORIGINAL/f"{ROSE.id}_0_{v}.png" for v in ("front", "three_quarter", "detail"))
    require(plates == {p for p in QA.rglob("*") if p.is_file() and p != REVIEW},
            "Missing plate or unexpected QA intermediate")
    for path in plates:
        data = path.read_bytes()
        require(0 < len(data) < IMAGE_LIMIT, "Image size "+path.name)
        if path.suffix == ".png":
            require(data.startswith(b"\x89PNG\r\n\x1a\n") and data[-8:-4] == b"IEND", path.name)
        else:
            require(data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9"), path.name)
    print(len(plates), "QA images, largest", max(f.stat().st_size for f in plates), "B")
    return plates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--built", action="store_true", help="check models before studio review")
    mode.add_argument("--approve", action="store_true",
                      help="record sign-off only after personally reviewing all final plates")
    args = parser.parse_args()
    rows = inventory(args.built or args.approve)
    stats, textures = {}, set()
    for a, row in zip(ASSETS, rows):
        stats[a.id], images = inspect_asset(a, row)
        textures.update(images)
    total = sum(a.path.stat().st_size for a in ASSETS)
    require(total <= BYTE_TOTAL, "Total GLB budget exceeded")
    check_textures(textures)
    subprocess.run(["node", SRC/"validate.cjs", *(a.path for a in ASSETS)], check=True)
    subprocess.run([sys.executable, "-B", SRC/"studio.py", "--audit"], check=True)
    if not args.built:
        files = textures | check_plates() | {a.path for a in ASSETS}
        checksums = {p.relative_to(ROOT).as_posix(): sha256(p.read_bytes()).hexdigest()
                     for p in sorted(files)}
        review = dict(views=list(VIEWS), levels=stats, sha256=checksums)
        if args.approve:
            REVIEW.write_text(json.dumps(review, indent=2)+"\n", encoding="utf8", newline="\n")
            build.write_manifest([{**row, "status": "passed"} for row in rows])
        else:
            require(read(REVIEW) == review, "Files or measurements changed since visual review")
    print("BUILT" if args.built else "PASS", len(ASSETS), "objects,", len(ASSETS)*len(LODS),
          "levels,", total, "GLB bytes,", len(textures), "shared textures")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, IndexError, struct.error, subprocess.CalledProcessError) as error:
        sys.exit(f"FAIL {error}")
