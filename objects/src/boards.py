"""Compose one compact seven-view sheet from each batch of delivered GLBs."""
from io import BytesIO
from pathlib import Path
import argparse
import sys
sys.dont_write_bytecode=True
from PIL import Image, ImageDraw, ImageStat
from plates import font, INK, QUIET, BG, RULE, DATA
from series import (read, write, assets, sheet, BATCHES, ANGLES, evidence, digest,
                    receipt, WORK)
from config import LABELS, IMAGE_LIMIT
from inspect_glb import Glb, require

CELL=184
LABEL=196
HEAD=68
W=LABEL+CELL*len(ANGLES)
NAMES=(*LABELS,"中性光")
SPLIT=6


def artwork(code, items, partial):
    board=Image.new("RGB",(W,HEAD+CELL*len(items)),BG)
    pen=ImageDraw.Draw(board)
    pen.text((15,9),f'{code}   {BATCHES[code][0]}',INK,font(19,bold=True))
    pen.text((15,37),"ID / LOD / mm",QUIET,font(15,True))
    for i,label in enumerate(NAMES):
        pen.text((LABEL+CELL*(i+.5),HEAD/2),label,INK,font(17),anchor="mm")
    textures=set()
    for j,a in enumerate(items):
        folder=WORK/"studio"/a.id
        stamp=read(folder/"capture.json")
        maps=Glb(a.path).check_palette()[1]
        require(stamp["model"]==digest(a.path) and
                stamp["textures"]=={p.name:digest(p) for p in maps}, "Render again "+a.id)
        textures.update(maps)
        y=HEAD+j*CELL
        info=DATA[a.id]
        pen.text((16,y+21),a.id,QUIET,font(16,True))
        title=info["object"]
        lines=[title[i:i+9] for i in range(0,len(title),9)]
        for i,line in enumerate(lines):
            pen.text((16,y+47+i*25),line,INK,font(18,bold=True))
        pen.text((16,y+114)," / ".join(map(str,info["tris"])),QUIET,font(14,True))
        dims=" × ".join(f"{v*1000:.0f}" for v in info["size_m"])
        pen.text((16,y+141),dims,QUIET,font(12 if len(dims)>19 else 14,True))
        for i,v in enumerate(ANGLES):
            path=folder/(v+".png")
            require(digest(path)==stamp[v], "Changed shot "+path.name)
            with Image.open(path) as im:
                im=im.convert("RGB")
                require(im.size==(stamp["size"],)*2 and
                        ImageStat.Stat(im.convert("L")).stddev[0]>.9, "Empty view "+path.name)
                board.paste(im.resize((CELL-2,CELL-2), Image.Resampling.LANCZOS),(LABEL+i*CELL,y+1))
        pen.line((0,y,W,y),RULE)
    for q in range(94,54,-3):
        out=BytesIO()
        board.save(out,"JPEG",quality=q,optimize=True,subsampling=0 if q>=85 else 2)
        if out.tell()<IMAGE_LIMIT:break
    require(out.tell()<IMAGE_LIMIT, "JPEG too large")
    dest=WORK/"boards"/code
    dest.mkdir(exist_ok=True,parents=True)
    result=(dest/"preview.jpg") if partial else sheet(code)
    result.write_bytes(out.getvalue())
    if not partial:
        write(receipt(code,False),evidence(code,items,textures))
    print(result.name, board.size, q, out.tell())
    # These strips are crops of the actual compressed deliverable for 1:1 review.
    with Image.open(result) as im:
        for j in range(0,len(items),SPLIT):
            im.crop((0,0 if not j else HEAD+j*CELL,W,min(im.height,HEAD+(j+SPLIT)*CELL))).save(
                dest/f"{1+j//SPLIT}.png")
    revised=[a for a in items if (WORK/"studio"/a.id/"previous.png").exists()]
    if revised:
        before=Image.new("RGB",(4*256+128,256*len(revised)),BG)
        pen=ImageDraw.Draw(before)
        for j,a in enumerate(revised):
            pen.text((12,256*j+90),a.id,INK,font(17,True))
            for i,v in enumerate(("previous","three_quarter","close","detail")):
                with Image.open(WORK/"studio"/a.id/(v+".png")) as im:
                    before.paste(im.convert("RGB").resize((256,256)),(128+i*256,j*256))
        before.save(dest/"comparison.jpg",quality=92)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("code",choices=BATCHES)
    parser.add_argument("--ids",nargs="+",type=int)
    args=parser.parse_args()
    index={a.id:a for a in assets()}
    ids=BATCHES[args.code][1]
    chosen=[index[ids[i-1]] for i in (args.ids or range(1,len(ids)+1))]
    # Recreating a reviewed board must leave its JPEG and receipt intact.
    preview=bool(args.ids) or any(DATA[a.id]["status"]=="passed" for a in chosen)
    artwork(args.code,chosen,preview)
