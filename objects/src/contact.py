"""Inspect the contact graph and non-adjacent self-crossings in millimetres."""
from collections import Counter
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import CONTACT_EPS_MM, LODS
from glb import triangles, pack_model
from series import assets, model


def inspect(parts):
    trees, bounds, crosses = [], [], Counter()
    for p in parts:
        p.orient()
        vs = [Vector(x) for x in p.vertices]
        fs = [tuple(f.ids[k] for k in tri) for f in p.faces for tri in triangles(vs, f.ids)]
        bvh = BVHTree.FromPolygons(vs, fs, all_triangles=True)
        for i, j in bvh.overlap(bvh):
            if i < j and set(fs[i]).isdisjoint(fs[j]):
                crosses[p.name] += 1
        trees.append((bvh, vs))
        bounds.append([(min(col), max(col)) for col in zip(*vs)])
    adj = [set() for _ in parts]
    for i, (a, va) in enumerate(trees):
        for j in range(i):
            b, vb = trees[j]
            if any(min(l[1], r[1])+CONTACT_EPS_MM < max(l[0], r[0])
                   for l, r in zip(bounds[i], bounds[j])):
                continue
            if a.overlap(b) or any(b.find_nearest(x, CONTACT_EPS_MM)[0] is not None for x in va) or any(
                    a.find_nearest(x, CONTACT_EPS_MM)[0] is not None for x in vb):
                adj[i].add(j)
                adj[j].add(i)
    comps, pending = [], set(range(len(parts)))
    while pending:
        group = set()
        stack = [pending.pop()]
        while stack:
            i = stack.pop()
            group.add(i)
            for k in adj[i]:
                if k in pending:
                    pending.remove(k)
                    stack.append(k)
        comps.append(group)
    comps.sort(key=len, reverse=True)
    loose = Counter(parts[i].name for g in comps[1:] for i in g)
    return dict(components=len(comps), loose=dict(loose), crossings=dict(crosses))


def main():
    selected = set(sys.argv[sys.argv.index("--audit")+1:])
    by_id = {a.id: a for a in assets()}
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for key in sorted(selected):
        asset = by_id[key]
        print("Loading", key, flush=True)
        for obj in list(bpy.data.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        for scene in list(bpy.data.scenes):
            if scene != bpy.context.scene:
                bpy.data.scenes.remove(scene)
        bpy.data.orphans_purge(do_recursive=True)
        result = bpy.ops.import_scene.gltf(filepath=str(asset.path), import_shading='NORMALS')
        if "FINISHED" not in result:
            raise ValueError("Blender failed to import "+asset.id)
        if any(im.source == "FILE" and not all(im.size) for im in bpy.data.images):
            raise ValueError("Blender failed to decode a texture")
        levels = [model(asset, i) for i in range(len(LODS))]
        if pack_model(asset, levels)[0] != asset.path.read_bytes():
            raise ValueError("Not reproducible "+key)
        for i, name in enumerate(LODS):
            parts = levels[i]
            mesh = bpy.data.objects[name].data
            if len(mesh.polygons) != sum(len(f.ids)-2 for p in parts for f in p.faces):
                raise ValueError("Blender triangle count mismatch")
            stats = inspect(parts)
            print("CONTACT", asset.id, name, stats, flush=True)
            if stats["components"] != 1 or stats["crossings"]:
                raise ValueError("Disconnected parts or a self-intersecting shell")


if __name__ == "__main__":
    main()
