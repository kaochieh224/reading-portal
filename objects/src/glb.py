"""Deterministic indexed glTF 2.0 writer. One primitive per finish and LOD."""
from collections import defaultdict
from math import acos, cos, radians
import json
import os
import struct

from config import LODS, SCENES, MM, TEXTURES, PACK_DIRECTIONS
from materials import FINISHES, OPTICAL, EMITTERS, EMISSIVE_MAPS, BLENDED
from parts import O, WHITE, sub, add, mul, dot, cross, length, unit, polygon_normal


def triangles(vertices, ids):
    # Convex cap fans and the shorter diagonal for warped quads.
    if len(ids) == 4:
        a, b, c, d = (vertices[k] for k in ids)
        if length(sub(a, c)) > length(sub(b, d)):
            return ((0, 1, 3), (1, 2, 3))
    return [(0, i-1, i) for i in range(2, len(ids))]


def normals(part):
    """Connect only face corners separated by a smooth edge, then angle-weight."""
    parent = {}
    edges = {}
    values = {}
    directions = []
    threshold = cos(radians(part.crease))
    vs = part.vertices

    def root(k):
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    for f, face in enumerate(part.faces):
        poly = face.ids
        area = polygon_normal(vs, poly)
        n = unit(area)
        directions.append(n)
        for i, v in enumerate(poly):
            a, b = poly[i-1], poly[(i+1) % len(poly)]
            u0, u1 = unit(sub(vs[a], vs[v])), unit(sub(vs[b], vs[v]))
            angle = acos(max(-1., min(1., dot(u0, u1))))
            weight = angle*(length(area)**.64 if part.weighted else 1.)
            values[f, v] = mul(n, weight)
            parent[f, v] = (f, v)
        for a, b in zip(poly, poly[1:]+poly[:1]):
            if (b, a) in edges:
                g = edges[b, a]
                if dot(directions[g], n) > threshold:
                    for v in (a, b):
                        parent[root((f, v))] = root((g, v))
            edges[a, b] = f
    accum = defaultdict(lambda: O)
    for k, value in values.items():
        r = root(k)
        accum[r] = add(accum[r], value)
    blended = {}
    for key in parent:
        n = unit(accum[root(key)])
        base = directions[key[0]]
        # Acute, tightly rolled returns can sweep a normal past the tangent
        # plane even though every individual join is under the crease angle.
        blended[key] = n if dot(n, base) > .12 else unit(add(n, mul(base, 1.15)))
    return blended, directions


def chart(vs, face, n, mat):
    if face.uv:
        return face.uv
    # Metric box projection on hard faces. A face normal picks the UV axes.
    w = max(range(3), key=lambda i: abs(n[i]))
    x, y = {0: (2, 1), 1: (0, 2), 2: (0, 1)}[w]
    p = mat.pitch or 50
    return [(vs[i][x]/p, -vs[i][y]/p) for i in face.ids]


def tangent(vs, uv):
    a, b, c = vs[:3]
    p, q, r = uv[:3]
    e, f = sub(b, a), sub(c, a)
    du, dv, su, sv = q[0]-p[0], q[1]-p[1], r[0]-p[0], r[1]-p[1]
    det = du*sv-dv*su
    sign = 1 if det > 0 else -1
    assert abs(det) > 1e-14, (vs, uv)
    t = unit(sub(mul(e, sign*sv), mul(f, sign*dv)))
    return t, sign


class Batch:
    def __init__(self, mat):
        self.mat = mat
        self.lookup = {}
        self.rows = []
        self.indices = []
        self.tangents = []
        self.colored = False

    def corner(self, pos, n, rgb, uv, tan, sign):
        key = (pos, n, rgb, uv, sign)
        idx = self.lookup.get(key)
        if idx is None:
            idx = len(self.rows)
            self.lookup[key] = idx
            self.rows.append(key)
            self.tangents.append(O)
            if rgb != WHITE:
                self.colored = True
        if tan:
            self.tangents[idx] = add(self.tangents[idx], tan)
        return idx

    def arrays(self):
        columns = {"POSITION": [], "NORMAL": []}
        if self.mat.textured:
            columns["TEXCOORD_0"] = []
        if self.mat.normal:
            columns["TANGENT"] = []
        if self.colored:
            columns["COLOR_0"] = []
        for k, (pos, n, rgb, uv, sign) in enumerate(self.rows):
            columns["POSITION"].append(pos)
            columns["NORMAL"].append(n)
            if uv:
                columns["TEXCOORD_0"].append(uv)
            if self.mat.normal:
                t = self.tangents[k]
                t = unit(sub(t, mul(n, dot(t, n))))
                columns["TANGENT"].append((*t, sign))
            if self.colored:
                columns["COLOR_0"].append((*[min(255, max(0, round(v*255))) for v in rgb], 255))
        return columns


def collect(parts, scale):
    batches = {}
    for part in parts:
        part.orient()
        ns, directions = normals(part)
        vs = part.vertices
        for k, f in enumerate(part.faces):
            mat = FINISHES[f.mat]
            if f.mat not in batches:
                batches[f.mat] = Batch(mat)
            batch = batches[f.mat]
            uv = chart(vs, f, directions[k], mat) if mat.textured else None
            tan, sign = tangent([vs[i] for i in f.ids], uv) if mat.normal else (None, 0)
            corners = []
            for j, v in enumerate(f.ids):
                n = ns[k, v]
                rgb = tuple(a*b for a, b in zip(part.colors[v], f.tint))
                corners.append(batch.corner(mul(vs[v], MM*scale), n, rgb,
                                            uv[j] if uv else (), tan, sign))
            for tri in triangles(vs, f.ids):
                batch.indices.extend(corners[i] for i in tri)
    return batches


def bounds(points):
    cols = list(zip(*points))
    return [min(c) for c in cols], [max(c) for c in cols]


def padded(b, fill=b'\0'):
    return b+fill*(-len(b) % 4)


def pack_model(asset, levels):
    blob = bytearray()
    doc = dict(asset={"version": "2.0", "generator": "Reading Portal / objects"},
               scene=0, scenes=[], nodes=[], meshes=[], materials=[],
               accessors=[], bufferViews=[], images=[], textures=[])
    textures, palette = {}, {}
    if PACK_DIRECTIONS:
        doc["extensionsUsed"] = doc["extensionsRequired"] = ["KHR_mesh_quantization"]

    def texture(stem):
        if stem not in textures:
            path = TEXTURES / (stem+".png")
            assert path.is_file(), path.name
            index = textures[stem] = len(doc["images"])
            doc["images"].append({"uri": os.path.relpath(path, asset.path.parent).replace(os.sep, '/')})
            doc["textures"].append({"source": index})
        return {"index": textures[stem]}

    def material(name):
        if name not in palette:
            f = FINISHES[name]
            pbr = dict(baseColorFactor=f.linear, metallicFactor=f.metallic, roughnessFactor=f.roughness)
            record = dict(name=name, pbrMetallicRoughness=pbr)
            if f.albedo:
                pbr["baseColorTexture"] = texture(f.albedo)
            if f.response:
                pbr["metallicRoughnessTexture"] = texture(f.response)
            if f.normal:
                record["normalTexture"] = {**texture(f.normal), "scale": f.relief}
            if name in EMITTERS:record["emissiveFactor"] = EMITTERS[name]
            if name in EMISSIVE_MAPS:
                record["emissiveTexture"] = texture(EMISSIVE_MAPS[name])
            if name in BLENDED:
                record["alphaMode"] = "BLEND"
            if name in OPTICAL:
                record["extensions"] = OPTICAL[name]
                for ext in OPTICAL[name]:
                    if ext not in doc["extensionsUsed"]:
                        doc["extensionsUsed"] = [*doc["extensionsUsed"], ext]
            palette[name] = len(doc["materials"])
            doc["materials"].append(record)
        return palette[name]

    def accessor(name, rows):
        color = name == "COLOR_0"
        index = name == "INDICES"
        direction = name in ("NORMAL", "TANGENT") and PACK_DIRECTIONS
        uv16 = name == "TEXCOORD_0" and all(0 <= v <= 1 for row in rows for v in row)
        size = 1 if index else len(rows[0])
        scalar, component = ('H', 5123) if index else (('B', 5121) if color else ('f', 5126))
        if direction:
            scalar, component = 'h', 5122
            flat = [round(x*32767) for row in rows for x in (*row, *((0,) if size == 3 else ()))]
        elif uv16:
            scalar, component = 'H', 5123
            flat = [round(x*65535) for row in rows for x in row]
        else:
            flat = rows if index else [x for row in rows for x in row]
        data = struct.pack(f"<{len(flat)}{scalar}", *flat)
        view = dict(buffer=0, byteOffset=len(blob), byteLength=len(data),
                    target=34963 if index else 34962)
        attr = dict(bufferView=len(doc["bufferViews"]), count=len(rows), componentType=component,
                    type="SCALAR" if index else "VEC"+str(size))
        if name == "POSITION":
            attr["min"], attr["max"] = bounds(struct.iter_unpack("<3f", data))
        if direction and size == 3:
            view["byteStride"] = 8
        if color or direction or uv16:
            attr["normalized"] = True
        doc["bufferViews"].append(view)
        blob.extend(padded(data))
        doc["accessors"].append(attr)
        return len(doc["accessors"])-1

    sizes, counts = [], []
    for i, parts in enumerate(levels):
        batches = collect(parts, asset.scale)
        lo, hi = bounds(v for b in batches.values() for v, *_ in b.rows)
        # For scene-sized objects, round the bounds to the encoded POSITION values
        # first. A binary32 step can exceed the catalogue tolerance at this scale.
        if max(map(abs, (*lo, *hi))) >= 16:
            lo = struct.unpack("<3f", struct.pack("<3f", *lo))
            hi = struct.unpack("<3f", struct.pack("<3f", *hi))
        sizes.append([round(b-a, 7) for a, b in zip(lo, hi)])
        counts.append(sum(len(b.indices)//3 for b in batches.values()))
        primitives = []
        for name, batch in batches.items():
            attrs = {k: accessor(k, rows) for k, rows in batch.arrays().items()}
            primitives.append(dict(attributes=attrs, indices=accessor("INDICES", batch.indices),
                                   material=material(name)))
        doc["meshes"].append(dict(name=asset.id+"_"+LODS[i], primitives=primitives))
        doc["nodes"].append(dict(name=LODS[i], mesh=i))
        doc["scenes"].append(dict(name=SCENES[i], nodes=[i]))
    if not textures:
        del doc["textures"], doc["images"]
    doc["buffers"] = [dict(byteLength=len(blob))]
    header = padded(json.dumps(doc, separators=(',', ':'), allow_nan=False).encode(), b' ')
    glb = (struct.pack("<4sIII4s", b"glTF", 2, 28+len(header)+len(blob), len(header), b"JSON")
           + header + struct.pack("<I4s", len(blob), b"BIN\0") + blob)
    record = asset.concept()
    record.update(size_m=sizes[0], tris=counts, materials=list(palette), status="built")
    return glb, record
