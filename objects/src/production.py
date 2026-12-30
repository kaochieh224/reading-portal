"""Run inside Blender via studio.py --batch NN. Unit of design is one mm."""
import argparse
from dataclasses import replace
import importlib
from math import sin, cos, radians
from pathlib import Path
import sys
import traceback

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from config import WORK, LODS, TRI_LIMIT, BYTE_TARGET, MANIFEST, STUDIOS, MM, VIEWS
from series import BATCHES, assets, read, write, digest, ANGLES
from parts import dot, sub, add, mul, cross
from workshop import Kit
from contact import inspect
from glb import pack_model
from inspect_glb import geometry, Glb, require
from render import setup, aim


def make(asset, code):
    """Inspect the actual mesh in Blender before promoting staged binary data."""
    generator = getattr(importlib.import_module("batches.b"+code), "p_"+asset.id)
    levels, errors = [], []
    for i in range(3):
        kit = Kit(i, asset.seed)
        generator(kit)
        parts = kit.finish()
        if i==0:
            focus, hero = kit.target, kit.hero
        tri = sum(len(f.ids)-2 for part in parts for f in part.faces)
        if tri > TRI_LIMIT[i]:
            errors.append(f"L{i} {tri} tris")
        stats = inspect(parts)
        if stats["components"] != 1 or stats["crossings"]:
            errors.append(f"L{i} {stats}")
        levels.append(parts)
    blob, record = pack_model(asset,levels)
    if len(blob)>BYTE_TARGET: errors.append(f"{len(blob)} bytes")
    path=WORK/(asset.id+".glb")
    path.write_bytes(blob)
    doc=Glb(path)
    doc.check_palette()
    for i,tris in enumerate(doc.levels(enforce_limit=False)):
        try:
            stats=geometry(tris)
            if not stats["contact_area_mm2"]:
                errors.append(f"L{i} no flat support")
            actual=stats["size_m"]
            if any(abs(a-b)>.05*a for a,b in zip(record["size_m"],actual)):
                errors.append(f"L{i} {actual} vs {record['size_m']}")
        except ValueError as exc:
            errors.append(f"L{i} {exc}")
    if errors:
        raise ValueError(" | ".join(errors))
    from glb import bounds
    points=[v for p in levels[0] for v in p.vertices]
    lo,hi=bounds(points)
    center=mul(add(lo,hi),.5)
    x,y,z=sub(hi,lo)
    fields=[max(x,y),max(y,z),max(x,y),max(x,z)]
    base=max(x,y,z)
    if not focus:
        # Aim for a real front-facing surface near the visual centre.
        target=min(points,key=lambda p: (p[0]-center[0]+.11*x)**2+(p[1]-center[1]-.06*y)**2+
                   .4*(p[2]-hi[2])**2)
        focus=[-26,33,target,base*.57]
    a,e=map(radians,hero)
    view=(sin(a)*cos(e),sin(e),cos(a)*cos(e))
    right=(cos(a),0,-sin(a))
    up=cross(view,right)
    span=max(2*max(abs(dot(sub(v,center),axis)) for axis in (right,up))+
             dot(sub(v,center),view)*.50 for v in points)
    frame=dict(center=center, fields=[f*1.125 for f in fields],
               hero=[*hero,center,span*1.115],detail=focus)
    write(WORK/"drafts"/(asset.id+".json"),dict(record=record,frame=frame,hash=digest(path)))
    print("OK", asset.id,record["tris"],len(blob), flush=True)


def publish(code, selected):
    rows=read(MANIFEST)
    by_id={r["id"]:r for r in rows}
    drafts={}
    for a in selected:
        meta=read(WORK/"drafts"/(a.id+".json"))
        require(meta["hash"]==digest(WORK/(a.id+".glb")), "Stale draft "+a.id)
        require(by_id[a.id]["status"]!="passed", "Already reviewed "+a.id)
        for k in ("object","why","confidence","seed"):
            require(by_id[a.id][k]==meta["record"][k], "Changed brief "+a.id)
        drafts[a.id]=meta
    for a in selected:
        meta=drafts[a.id]
        by_id[a.id].update(meta["record"])
        a.path.parent.mkdir(parents=True,exist_ok=True)
        a.path.write_bytes((WORK/(a.id+".glb")).read_bytes())
        a.note.write_text(a.why+"\n",encoding="utf8",newline="\n")
        camera=WORK/"framing"/(a.id+".json")
        if not camera.is_file():
            write(camera,meta["frame"])
    write(MANIFEST,rows)


def shoot(asset, args):
    from config import TEXTURES
    from series import evidence
    camdata=read(WORK/"framing"/(asset.id+".json"))
    asset=replace(asset, **camdata)
    target=WORK/"studio"/asset.id
    target.mkdir(exist_ok=True,parents=True)
    maps=Glb(asset.path).check_palette()[1]
    stamp=target/"capture.json"
    keys=dict(id=asset.id,model=digest(asset.path),camera=camdata,size=args.size,samples=args.spp,
              textures={p.name:digest(p) for p in sorted(maps)})
    if 3.5*min(asset.fields)<.74*max(asset.fields):
        keys['orthographic_clearance']=True
    if stamp.is_file():
        previous=read(stamp)
        if all(previous.get(k)==v for k,v in keys.items()) and all(
                (target/(v+".png")).exists() and digest(target/(v+".png"))==previous.get(v) for v in ANGLES):
            print("CACHED",asset.id, flush=True)
            return
        if not (target/"previous.png").exists():
            (target/"previous.png").write_bytes((target/"three_quarter.png").read_bytes())
            (target/"close.png").write_bytes((target/"detail.png").read_bytes())
    scene, cam, lights, floor=setup(asset,args.size,args.spp,"night")
    scene.render.use_persistent_data=True
    scene.render.use_stamp=False
    scene.cycles.max_bounces=4
    scene.cycles.diffuse_bounces=2
    scene.cycles.glossy_bounces=3
    cam.data.clip_end=1000
    for i,lod in enumerate(LODS):
        bpy.data.objects[lod].hide_render=i!=0
    for view in ANGLES:
        neutral=view=="neutral"
        name="three_quarter" if neutral else view
        if neutral:
            ambient,bg,_=STUDIOS["neutral"]
            tree=scene.world.node_tree
            tree.nodes["Background"].inputs[0].default_value=(1,1,1,1)
            tree.nodes["Background"].inputs[1].default_value=ambient
            for node in tree.nodes:
                if node.type=="BACKGROUND" and node!=tree.nodes["Background"]:
                    node.inputs[0].default_value=(*bg,1)
            for light in lights: light.data.color=(1,1,1)
        floor.hide_render=view!="three_quarter"
        aim(cam,lights,asset,name,"neutral" if neutral else "night")
        # For long thin subjects use the overall extent to position soft lights.
        if max(asset.fields)>asset.fields[0]*1.2:
            temp=replace(asset, fields=[max(asset.fields)]*4)
            aim(cam,lights,temp,name,"neutral" if neutral else "night")
            aim(cam,[],asset,name,"neutral" if neutral else "night")
        path=target/(view+".png")
        scene.render.filepath=str(path)
        bpy.ops.render.render(write_still=True)
        keys[view]=digest(path)
    write(stamp, keys)
    print("CAPTURED", asset.id, flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--batch",choices=BATCHES,required=True)
    parser.add_argument("--ids",nargs="+",type=int)
    parser.add_argument("--make",action="store_true")
    parser.add_argument("--publish",action="store_true")
    parser.add_argument("--render",action="store_true")
    parser.add_argument("--size",type=int,default=256)
    parser.add_argument("--spp",type=int,default=8)
    args=parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    code=args.batch
    ids=BATCHES[code][1]
    by_id={a.id:a for a in assets()}
    rows={r["id"]:r for r in read(MANIFEST)}
    if code=="16":
        require(all(rows[k]["status"]=="passed" for k,a in by_id.items() if a.k=="f"),
                "Films first")
    selected=[by_id[ids[i-1]] for i in (args.ids or range(1,len(ids)+1))]
    if args.make:
        failed=[]
        for a in selected:
            try:
                make(a,code)
            except Exception as exc:
                failed.append(ids.index(a.id)+1)
                lines=traceback.extract_tb(exc.__traceback__)
                print("ISSUE",failed[-1],a.id,"/".join(str(f.lineno) for f in lines[-5:]),
                      type(exc).__name__, str(exc)[:550],flush=True)
        require(not failed, "Fix rows "+str(failed))
    if args.publish:
        publish(code,selected)
    if args.render:
        for a in selected:
            shoot(a,args)


if __name__=="__main__":
    main()
