"""Build only this pilot. Rebuilding identical assets preserves a signed-off status."""
import importlib
import json
import sys
sys.dont_write_bytecode = True
from config import ASSETS, ROSE, CAMERA, CRANE, MANIFEST, CATALOG, LODS, TRI_LIMIT, BYTE_TARGET
from glb import pack_model

GENERATORS = {ROSE.id: "rose", CAMERA.id: "camera", CRANE.id: "crane"}


def write_manifest(items):
    MANIFEST.write_text(json.dumps(items, ensure_ascii=False, indent=2)+"\n",
                        encoding="utf8", newline="\n")


def build(asset):
    module = importlib.import_module(GENERATORS[asset.id])
    return pack_model(asset, [module.model(i) for i in range(len(LODS))])


def main():
    catalog = json.loads(CATALOG.read_text(encoding="utf8"))[1:]
    old = {x["id"]: x for x in json.loads(MANIFEST.read_text(encoding="utf8"))} if MANIFEST.exists() else {}
    selected = set(sys.argv[1:]) or set(GENERATORS)
    if not selected <= GENERATORS.keys():
        raise SystemExit("Select a configured pilot ID")
    items = []
    for asset in ASSETS:
        rows = [x for x in catalog if x["id"] == asset.id]
        assert len(rows) == 1 and rows[0]["k"] == asset.k and asset.title in rows[0]["t"]
        if asset.id not in selected:
            items.append(old.get(asset.id, asset.concept()))
            continue
        glb, item = build(asset)
        print(asset.id, item["size_m"], item["tris"], len(glb), "bytes")
        asset.path.parent.mkdir(exist_ok=True, parents=True)
        same = asset.path.exists() and asset.path.read_bytes() == glb
        if not same:
            asset.path.write_bytes(glb)
        asset.note.write_text(asset.why+"\n", encoding="utf8", newline="\n")
        if same and old.get(asset.id) == {**item, "status": "passed"}:
            item["status"] = "passed"
        if any(a>b for a,b in zip(item["tris"], TRI_LIMIT)) or len(glb) > BYTE_TARGET:
            print("Over budget. This build cannot pass review.")
        items.append(item)
    old.update({item["id"]: item for item in items})
    write_manifest(list(old.values()))


if __name__ == "__main__":
    main()
