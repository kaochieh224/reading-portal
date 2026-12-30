"""Assemble inspection plates from Cycles PNGs. Only finished plates enter qa/."""
from functools import lru_cache
from io import BytesIO
import json
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont, ImageStat

from config import (ASSETS, ROSE, MANIFEST, QA, WORK, ORIGINAL, DRAFT, VIEWS, LABELS,
                    PILOT, NEUTRAL, COMPARISON, LOD_PLATE, WEAR_PLATE, REVISION, DETAILS,
                    CELL, IMAGE_LIMIT)

INK = "#F2F1ED"
QUIET = "#BEC1C6"
BG = "#1A1C1F"
RULE = "#565A60"
STAGE = (70, 74, 80)
KIND = {"b": "書籍", "f": "電影", "d": "紀錄片"}
DATA = {r["id"]: r for r in json.loads(MANIFEST.read_text(encoding="utf8"))}


@lru_cache(None)
def font(size, mono=False, bold=False):
    directory = Path(os.environ.get("WINDIR", "."))/"Fonts"
    path = os.getenv("OBJECT_MONO" if mono else "OBJECT_TC")
    if not path:
        path = directory/("consola.ttf" if mono else "NotoSansTC-VF.ttf")
    face = ImageFont.truetype(str(path), size)
    if not mono:
        try:
            face.set_variation_by_axes([600 if bold else 430])
        except (AttributeError, OSError):
            pass
    return face


def shot(run, asset, view, lod=0):
    folder = run if isinstance(run, Path) else WORK/run
    return folder/f"{asset.id}_{lod}_{view}.png"


def render_file(path):
    with Image.open(path) as im:
        im.load()
        assert im.width == im.height and im.width >= 500, path.name
        if im.mode == "RGBA":
            base = Image.new("RGB", im.size, STAGE)
            base.paste(im, mask=im.getchannel("A"))
        else:
            base = im.convert("RGB")
    assert ImageStat.Stat(base.convert("L")).stddev[0] > 2, path.name
    return base


def store(plate, path):
    # Keep the PNG contact sheet sharp. Adapt its resolution, never its framing.
    if path.suffix == ".png":
        for scale in (1., .95, .9, .85, .8, .75, .7, .65, .6):
            im = plate if scale == 1 else plate.resize(
                (round(plate.width*scale), round(plate.height*scale)), Image.Resampling.LANCZOS)
            out = BytesIO()
            im.quantize(colors=256, dither=Image.Dither.NONE).save(out, format="PNG", optimize=True)
            if out.tell() < IMAGE_LIMIT:
                break
    else:
        im = plate
        for quality in (95, 93, 91, 89, 87, 85, 82, 79, 76):
            out = BytesIO()
            im.save(out, format="JPEG", quality=quality, optimize=True, subsampling=0)
            if out.tell() < IMAGE_LIMIT:
                break
    assert 0 < out.tell() < IMAGE_LIMIT, path.name
    path.write_bytes(out.getvalue())
    print("PLATE", path.name, im.size, out.tell(), flush=True)


def title_for(asset):
    return f"{KIND[asset.k]}　《{asset.title}》　{asset.object}"


def stats(asset):
    item = DATA[asset.id]
    dims = " x ".join(f"{v*1000:.1f}" for v in item["size_m"])
    return f'{asset.id}    /    {dims} mm    /    {item["tris"][0]:,} TRI    /    {asset.path.stat().st_size:,} B'


def plate(path, title, code, headings, rows, size, *, labels=None):
    columns = len(headings)
    pad, gap = 48, 6
    line, cap = 84, 66
    w = 2*pad+columns*size+(columns-1)*gap
    h = 129+cap+sum(size+(line if left else 0)+gap for left, _, _ in rows)+pad
    if labels:
        h += cap*(len(rows)-1)
    page = Image.new("RGB", (w, h), BG)
    draw = ImageDraw.Draw(page)

    def label(x, y, text, px, *, mono=False, ink=INK, bold=False, end=False):
        f = font(px, mono, bold)
        anchor = "rm" if end else "lm"
        box = draw.textbbox((x, y), text, font=f, anchor=anchor)
        if box[0] < 0 or box[2] > w or box[1] < 0 or box[3] > h:
            raise ValueError("Text overflow "+text)
        draw.text((x, y), text, fill=ink, font=f, anchor=anchor)
        return box

    def pair(y, left, right, px):
        a = label(pad, y, left, px, bold=True)
        b = label(w-pad, y, right, 25, mono=True, ink=QUIET, end=True)
        assert a[2]+28 < b[0], (left, right)

    pair(63, title, code, 48)
    draw.line((pad, 123, w-pad, 123), fill=RULE, width=2)
    y = 129
    for r, (left, right, photos) in enumerate(rows):
        assert len(photos) == columns
        if r == 0 or labels:
            for j, heading in enumerate(labels[r] if labels else headings):
                x = pad+j*(size+gap)
                label(x, y+31, f"{(r*columns if labels else 0)+j+1:02d}", 24,
                      mono=True, ink=QUIET)
                bound = label(x+54, y+29, heading, 27)
                assert bound[2] < x+size, heading
            y += cap
        if left:
            pair(y+40, left, right, 30)
            y += line
        for col, image in enumerate(photos):
            source = render_file(image)
            cell = source.resize((size, size), Image.Resampling.LANCZOS)
            page.paste(cell, (pad+col*(size+gap), y))
        y += size+gap
    store(page, path)


def single(asset):
    plate(asset.plate, title_for(asset), stats(asset), LABELS[:3],
          [("", "", [shot("night", asset, v) for v in VIEWS[j:j+3]]) for j in (0, 3)],
          864, labels=[LABELS[:3], LABELS[3:]])


def comparison():
    angles = ("front", "three_quarter", "detail")
    rows = [("初版", "ORIGINAL    /    SAME LENS", [shot(ORIGINAL, ROSE, v) for v in angles]),
            ("修訂後，同一組燈光", "REVISED    /    SAME LENS", [shot("matched", ROSE, v) for v in angles]),
            ("修訂後，暗棚", "REVISED    /    NIGHT", [shot("night", ROSE, v) for v in angles])]
    plate(COMPARISON, "玫瑰的三次觀察", "1a70bb1c    /    CAMERA MATCH",
          ("正面", "四分之三", "近距離"), rows, 550)


def assemble():
    QA.mkdir(exist_ok=True)
    for a in ASSETS:
        single(a)
    plate(PILOT, "視閱單　象徵物件", "PILOT     /     LOD0     /     NIGHT",
          LABELS, [(title_for(a), stats(a), [shot("night", a, v) for v in VIEWS])
                   for a in ASSETS], CELL)
    for stage, file, title in (("night", DETAILS, "暗棚　外觀與細節"),
                                ("neutral", NEUTRAL, "中性光　材質檢查")):
        rows = [(label, "LOD0", [shot(stage, a, v) for a in ASSETS])
                for label, v in (("四分之三", "three_quarter"), ("近距離", "detail"))]
        plate(file, title, "MATERIALS     /     "+stage.upper(), [a.object for a in ASSETS], rows, 862)
    plate(WEAR_PLATE, "局部結構與磨損", "PILOT     /     LOD0     /     MACRO",
          ("盆緣缺口與釉裂", "握把蒙皮與黃銅底材", "翼根反摺與底部支撐"),
          [("", "", [shot("night", a, "wear") for a in ASSETS])], 900)
    plate(LOD_PLATE, "同鏡位精度比較", "PILOT     /     LEVEL OF DETAIL",
          ("近景   LOD0", "中景   LOD1", "遠景   LOD2"),
          [(title_for(a), "   /   ".join(f"{n:,} TRI" for n in DATA[a.id]["tris"]),
            [shot("night", a, "three_quarter", lod) for lod in range(3)]) for a in ASSETS], 644)
    comparison()
    if DRAFT.exists():
        plate(REVISION, "三件樣品的修訂", "NIGHT     /     CAMERA MATCH",
              ("四分之三　草稿", "四分之三　修訂後", "近距離　草稿", "近距離　修訂後"),
              [(title_for(a), a.id, [shot(stage, a, v) for v in ("three_quarter", "detail")
                                      for stage in (DRAFT, "night")]) for a in ASSETS], 700)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        single(next(a for a in ASSETS if a.id == sys.argv[1]))
    else:
        assemble()
