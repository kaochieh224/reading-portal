"""Check catalogue scope, GLB topology, Blender reloads and signed contact sheets."""
import argparse
from collections import Counter
from pathlib import Path
import re
import struct
import subprocess
import sys

sys.dont_write_bytecode = True
SRC = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC))
from config import (ROOT, CATALOG, MANIFEST, ASSETS, LODS, ROSE, CRANE, VIEWS,
                    TEXTURES, MAP_SIZE, QA, PILOT, NEUTRAL, ORIGINAL, DETAILS,
                    LOD_PLATE, COMPARISON, REVISION, REVIEW, WEAR_PLATE,
                    IMAGE_LIMIT, BYTE_TARGET, BYTE_TOTAL, POSITION_EPS_M, LOD_SIZE_TOLERANCE)
from series import (read, write, assets, SAMPLES, BATCHES, GROUP, FRAMING, sheet, evidence, receipt, digest)
from inspect_glb import Glb, geometry, require


def inventory():
    records = read(MANIFEST)
    catalog = read(CATALOG)[1:]
    kinds = {x["id"]: x["k"] for x in catalog}
    require(len(kinds) == len(catalog) and Counter(kinds.values()) == dict(f=386, d=19, b=275),
            "Unexpected catalogue counts or duplicate IDs")
    scope = {i for i, k in kinds.items() if k in ("f", "d")} | {ROSE.id}
    rows = {r["id"]: r for r in records}
    require(len(rows) == len(records) and set(rows) == scope,
            f"Duplicate IDs or scope mismatch: missing {scope-rows.keys()}, extra {rows.keys()-scope}")
    require(set(GROUP) == scope-SAMPLES.keys() and len(GROUP) == sum(len(g) for _, g in BATCHES.values()),
            "Check batch membership")
    require(len({r["object"].strip() for r in records}) == len(records), "Duplicate object")
    require(len({r["why"].strip() for r in records}) == len(records), "Duplicate explanation")
    folders = {p.name for p in ROOT.iterdir() if p.is_dir() and p.name not in
               {".work", "qa", "textures", "src", "__pycache__"}}
    require(folders <= scope, f"Unexpected asset folders {folders-scope}")
    for key, r in rows.items():
        require(set(r) == set(ROSE.concept()) and re.fullmatch(r"[a-f0-9]{8}", key),
                "Fields or invalid ID "+key)
        require(r["status"] in ("concept", "built", "passed"), "Status "+key)
        why = r["why"]
        require(r["object"].strip() and r["confidence"] in ("high", "low") and
                type(r["seed"]) is int and r["seed"] == int(key, 16) and
                re.fullmatch(r"[^。！!？?\n]+。", why) and re.search(r"[\u4e00-\u9fff]", why)
                and not re.search("不是.*而是", why), "Name, seed, confidence or explanation "+key)
        if key in SAMPLES:
            a = SAMPLES[key]
            require(kinds[key] == a.k and a.title in next(x["t"] for x in catalog if x["id"] == key)
                    and all(r[k] == a.concept()[k] for k in ("object", "why", "confidence", "seed")),
                    "Sample changed "+key)
        folder = ROOT/key
        if r["status"] == "passed":
            require(key in folders, "Missing reviewed object "+key)
        if key in folders:
            require({p.name for p in folder.iterdir()} == {key+".glb", "why.txt"} and
                    (folder/"why.txt").read_text(encoding="utf8").strip() == why,
                    "Expected GLB and matching why.txt for "+key)
        if r["status"] == "concept":
            require(key not in folders and all(r[k] == [] for k in ("size_m", "tris", "materials")),
                    "Unexpected build data for concept "+key)
    for code, (_, ids) in BATCHES.items():
        passed = [key for key in ids if rows[key]["status"] == "passed"]
        require(not passed or passed == ids, "Partially signed batch "+code)
    if any(kinds[i] == "d" and i not in SAMPLES and r["status"] != "concept" for i,r in rows.items()):
        require(all(r["status"] == "passed" for i,r in rows.items() if kinds[i] == "f"),
                "Review all films before documentaries")
    return rows, kinds


def inspect_asset(asset, record):
    require(0 < asset.path.stat().st_size <= BYTE_TARGET, "GLB size "+asset.id)
    model = Glb(asset.path)
    names, textures = model.check_palette()
    frame = FRAMING[asset.id] if asset.id not in SAMPLES else None
    levels = [geometry(tris, frame if i == 0 else None) for i, tris in enumerate(model.levels())]
    require(record["materials"] == names and record["tris"] == [s["tris"] for s in levels],
            "Material or triangle list mismatch "+asset.id)
    sizes = record["size_m"]
    require(len(sizes) == 3 and all(x > 0 and abs(x-y) <= POSITION_EPS_M
            for x, y in zip(sizes, levels[0]["size_m"])), "Size mismatch "+asset.id)
    for name, level in zip(LODS, levels):
        if asset.id == CRANE.id or asset.id not in SAMPLES:
            require(level["contact_area_mm2"] > 0, "Missing flat support "+name)
        require(all(abs(x-y) <= LOD_SIZE_TOLERANCE*x for x, y in zip(sizes, level["size_m"])),
                f"LOD size exceeds {LOD_SIZE_TOLERANCE:.0%} tolerance {asset.id} {name}")
    return levels, textures


def check_textures(used):
    for path in used:
        head = path.read_bytes()[:24]
        # A normal map may need more resolution than its roughness map.
        key = path.stem.removesuffix("-n").removesuffix("-mr")
        expected = MAP_SIZE.get(path.stem, MAP_SIZE.get(key, MAP_SIZE["default"]))
        require(path.suffix == ".png" and head.startswith(b"\x89PNG\r\n\x1a\n") and
                struct.unpack(">II", head[16:]) == expected,
                "Invalid texture "+path.name)


def check_plate(path):
    data = path.read_bytes()
    require(0 < len(data) < IMAGE_LIMIT, "Image size "+path.name)
    if path.suffix == ".png":
        require(data.startswith(b"\x89PNG\r\n\x1a\n") and data[-8:-4] == b"IEND", path.name)
    else:
        require(data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9"), path.name)


def pilot(stats, textures):
    plates = {PILOT, NEUTRAL, DETAILS, LOD_PLATE, COMPARISON, REVISION, WEAR_PLATE,
              *(a.plate for a in ASSETS)}
    plates.update(ORIGINAL/f"{ROSE.id}_0_{v}.png" for v in ("front", "three_quarter", "detail"))
    for p in plates:
        check_plate(p)
    files = textures | plates | {a.path for a in ASSETS}
    checksums = {p.relative_to(ROOT).as_posix(): digest(p) for p in sorted(files)}
    require(read(REVIEW) == dict(views=list(VIEWS), levels=stats, sha256=checksums),
            "Pilot files or measurements changed since visual review")
    return plates | {REVIEW}


def external(command):
    proc = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf8", errors="replace")
    if proc.returncode:
        raise ValueError("\n".join(proc.stdout.splitlines()[-16:]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--built", action="store_true", help="include generated models awaiting review")
    mode.add_argument("--approve", action="store_true", help="sign a batch after inspecting its plate")
    mode.add_argument("--complete", action="store_true", help="require all 406 sign-offs")
    mode.add_argument("--inventory", action="store_true", help="check IDs, fields, folders and text only")
    parser.add_argument("--batch", choices=BATCHES)
    args = parser.parse_args()
    require(not args.approve or args.batch, "Specify the reviewed --batch")
    require(not args.complete or not args.batch, "Use --complete for the full collection")
    rows, kinds = inventory()
    accepted = Counter(kinds[k] for k,r in rows.items() if r["status"] == "passed")
    print(f'Inventory {len(rows)} | passed f {accepted["f"]}/386, d {accepted["d"]}/19, '
          f'rose {accepted["b"]}/1 | books paused: 275 (includes the retained rose)', flush=True)
    if args.inventory:
        return
    complete = all(r["status"] == "passed" for r in rows.values())
    require(not args.complete or complete, "Unreviewed entries remain")
    index = {a.id: a for a in assets()}
    total = sum(p.stat().st_size for p in ROOT.glob("*/*.glb") if p.parent.name in rows)
    maps = set(TEXTURES.iterdir())
    require(total+sum(p.stat().st_size for p in maps) <= BYTE_TOTAL, "Asset budget exceeded")
    all_maps, expected, checked = set(), set(), []
    for code in ([args.batch] if args.batch else ["pilot", *BATCHES]):
        ids = list(SAMPLES) if code == "pilot" else BATCHES[code][1]
        passed = all(rows[i]["status"] == "passed" for i in ids)
        if not passed and not (args.built or args.approve):
            require(not args.batch, "No sign-off yet, use --built for inspection")
            continue
        items = [index[i] for i in ids if rows[i]["status"] == "passed" or index[i].path.exists()]
        if args.batch:
            require(len(items) == len(ids), "Batch not fully built")
        if not items:
            continue
        stats, textures = {}, set()
        for a in items:
            try:
                stats[a.id], images = inspect_asset(a, rows[a.id])
            except Exception as exc:
                raise ValueError(a.id+" "+str(exc)) from exc
            textures.update(images)
        check_textures(textures)
        all_maps.update(textures)
        if code == "pilot":
            expected |= pilot(stats, textures)
        elif passed or args.approve:
            check_plate(sheet(code))
            require(read(receipt(code, passed)) == evidence(code, items, textures),
                    "Changed files since rendering/review "+code)
            expected.update((sheet(code), receipt(code, True)))
        external(["node", SRC/"validate.cjs", *(a.path for a in items)])
        checked.extend(items)
        print(f"{code} | {len(items)} GLB | topology + validator OK", flush=True)
    if complete and not args.batch:
        require(all_maps == maps, "Unused texture")
        require(expected == {p for p in QA.rglob("*") if p.is_file()}, "Unexpected QA files")
    if checked:
        external([sys.executable, "-B", SRC/"studio.py", "--audit", *(a.id for a in checked)])
    if args.approve:
        require(not passed and all(rows[a.id]["status"] == "built" for a in checked),
                "Expected a whole batch pending review")
        write(receipt(args.batch, True), evidence(args.batch, checked, textures))
        for a in checked:
            rows[a.id]["status"] = "passed"
        write(MANIFEST, list(rows.values()))
    label = ("APPROVED" if args.approve else "BUILT" if args.built else
             "PASS" if args.batch or complete else "PARTIAL")
    print(label, len(checked), "objects,", len(checked)*len(LODS),
          "levels reloaded in Blender | collection", total, "GLB bytes,", len(maps), "textures")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, IndexError, struct.error) as error:
        sys.exit(f"FAIL {error}")

