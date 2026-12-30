"""Registry for film and documentary props, shared by Blender, QA and the checker."""
import importlib
import json
from hashlib import sha256
from config import Asset, ASSETS, CATALOG, MANIFEST, ROOT, QA, WORK, LODS, VIEWS
from batches import BATCHES, GROUP

SAMPLES = {a.id: a for a in ASSETS}
ANGLES = (*VIEWS, "neutral")


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


FRAMING = read(ROOT/"src"/"batches"/"framing.json")


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf8", newline="\n")
    tmp.replace(path)


def assets():
    catalog = {x["id"]: x for x in read(CATALOG)[1:]}
    for r in read(MANIFEST):
        key = r["id"]
        if key in SAMPLES:
            yield SAMPLES[key]
        else:
            x = catalog[key]
            yield Asset(key, x["k"], x["t"], r["object"], r["why"], r["seed"],
                        1, 1, (), (), (), (), r["confidence"])


def model(asset, lod):
    if asset.id in SAMPLES:
        from build import GENERATORS
        return importlib.import_module(GENERATORS[asset.id]).model(lod)
    from workshop import Kit
    make = importlib.import_module("batches.b"+GROUP[asset.id])
    kit = Kit(lod, asset.seed)
    getattr(make, "p_"+asset.id)(kit)
    return kit.finish()


def sheet(code):
    return QA / ("batch-"+code+".jpg")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def evidence(code, items, textures):
    files = [sheet(code), *sorted(textures)]
    for a in items:
        files.extend([a.path, a.note])
    return dict(views=list(ANGLES), rows=[a.id for a in items],
                sha256={p.relative_to(ROOT).as_posix(): digest(p) for p in files})


def receipt(code, approved):
    return (QA if approved else WORK) / ("batch-"+code+".json")

