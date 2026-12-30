"""Read back the actual GLB streams and check watertight, positive-volume shells."""
from collections import defaultdict
from math import isfinite, cos, sin, radians
import json
import struct

from config import MM, LODS, SCENES, TRI_LIMIT, POSITION_EPS_M, CONTACT_EPS_MM, TEXTURES
from materials import FINISHES, OPTICAL, EMITTERS, EMISSIVE_MAPS, BLENDED
from parts import sub, cross, dot, length, mul

TYPES = {5120: "b", 5121: "B", 5122: "h", 5123: "H", 5125: "I", 5126: "f"}
SIZE = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Glb:
    def __init__(self, file):
        data = file.read_bytes()
        magic, version, size, n, kind = struct.unpack_from("<4sIII4s", data)
        require((magic, version, size, kind) == (b"glTF", 2, len(data), b"JSON"), "Bad header")
        self.doc = json.loads(data[20:20+n])
        length, kind = struct.unpack_from("<I4s", data, 20+n)
        self.buf = data[28+n:]
        require(kind == b"BIN\0" and length == len(self.buf) ==
                self.doc["buffers"][0]["byteLength"], "Bad binary chunk")
        self.file = file

    def read(self, index):
        attr = self.doc["accessors"][index]
        view = self.doc["bufferViews"][attr["bufferView"]]
        token = TYPES[attr["componentType"]]
        fmt = struct.Struct("<"+token*SIZE[attr["type"]])
        stride = view.get("byteStride", fmt.size)
        off = attr.get("byteOffset", 0)
        n = attr["count"]
        require(off+(n-1)*stride+fmt.size <= view["byteLength"], "Read past buffer")
        off += view.get("byteOffset", 0)
        rows = [fmt.unpack_from(self.buf, off+i*stride) for i in range(n)]
        if attr.get("normalized"):
            limit = {"b": 127, "h": 32767, "H": 65535, "B": 255}[token]
            rows = [tuple(max(-1, x/limit) for x in v) for v in rows]
        require(all(isfinite(x) for row in rows for x in row), "Non-finite vertex")
        return rows

    def check_palette(self):
        doc = self.doc
        used = set()
        names = [m["name"] for m in doc["materials"]]
        require(len(names) == len(set(names)), "Duplicate finish")
        for m in doc["materials"]:
            name = m["name"]
            require(name in FINISHES, "Unknown finish "+name)
            finish = FINISHES[name]
            require(m.get("emissiveFactor") == EMITTERS.get(name), "Emission "+name)
            require(m.get("alphaMode","OPAQUE") == ("BLEND" if name in BLENDED else "OPAQUE"),
                    "Alpha mode "+name)
            require(m.get("extensions", {}) == OPTICAL.get(name, {}), "Glass parameters "+name)
            require(set(m.get("extensions", {})) <= set(doc.get("extensionsUsed", ())), "Extension list")
            pbr = m["pbrMetallicRoughness"]
            require(pbr["baseColorFactor"] == finish.linear and pbr["metallicFactor"] ==
                    finish.metallic and pbr["roughnessFactor"] == finish.roughness, "PBR "+name)
            for record, field, stem in ((pbr, "baseColorTexture", finish.albedo),
                                        (m, "emissiveTexture", EMISSIVE_MAPS.get(name)),
                                        (pbr, "metallicRoughnessTexture", finish.response),
                                        (m, "normalTexture", finish.normal)):
                require(bool(stem) == (field in record), field+" "+name)
                if not stem:
                    continue
                img = doc["textures"][record[field]["index"]]["source"]
                uri = doc["images"][img]["uri"]
                file = (self.file.parent/uri).resolve()
                require(file == (TEXTURES/(stem+".png")).resolve() and file.is_file(), uri)
                if field == "normalTexture":
                    require(record[field]["scale"] == finish.relief, "Normal scale "+name)
                used.add(file)
        require(len(used) == len(doc.get("images", [])), "Unused or embedded texture")
        return names, used

    def levels(self, *, enforce_limit=True):
        doc = self.doc
        require([n["name"] for n in doc["nodes"]] == list(LODS), "Unexpected LOD names")
        require([s["name"] for s in doc["scenes"]] == list(SCENES), "Unexpected scene names")
        require(doc["scene"] == 0 and [s["nodes"] for s in doc["scenes"]] ==
                [[i] for i in range(len(LODS))], "LOD scenes overlap")
        referenced = set()
        for i, node in enumerate(doc["nodes"]):
            require(node == {"mesh": i, "name": LODS[i]}, "Unbaked node transform")
            tris, names = [], set()
            for prim in doc["meshes"][node["mesh"]]["primitives"]:
                require(prim.get("mode", 4) == 4, "Non-triangle primitive")
                attrs = prim["attributes"]
                columns = {k: self.read(v) for k, v in attrs.items()}
                positions, normals = columns["POSITION"], columns["NORMAL"]
                require(all(len(c) == len(positions) for c in columns.values()), "Vertex count")
                require(all(abs(length(n)-1) < .0001 for n in normals), "Unit normals")
                material = doc["materials"][prim["material"]]
                require(material["name"] not in names, "Material not batched")
                names.add(material["name"])
                referenced.add(material["name"])
                if "normalTexture" in material:
                    require("TEXCOORD_0" in columns and "TANGENT" in columns, "Missing tangent frame")
                    for n, t in zip(normals, columns["TANGENT"]):
                        require(abs(dot(n, t)) < .0001 and abs(length(t)-1) < .0001 and
                                abs(t[3]) == 1, "Invalid tangent frame")
                indices = [j[0] for j in self.read(prim["indices"])]
                require(len(indices) % 3 == 0 and set(indices) == set(range(len(positions))),
                        "Incomplete or out-of-bounds primitive")
                for k in range(0, len(indices), 3):
                    face = indices[k:k+3]
                    a, b, c = (positions[idx] for idx in face)
                    n = cross(sub(b, a), sub(c, a))
                    require(all(dot(n, normals[idx]) > 0 for idx in face), "Inverted corner normal")
                    tris.append((a, b, c))
            require(0 < len(tris) and (not enforce_limit or len(tris) <= TRI_LIMIT[i]), f"{LODS[i]} over budget: {len(tris)}")
            yield tris
        require(referenced == {m["name"] for m in doc["materials"]}, "Unused material")


def hero_span(points, center, angles):
    """Required field at the focus plane for the studio's 72 mm lens, 36 mm sensor."""
    a, e = map(radians, angles)
    view = sin(a)*cos(e), sin(e), cos(a)*cos(e)
    right = cos(a), 0, -sin(a)
    up = cross(view, right)
    offsets = (sub(v, center) for v in points)
    return max(2*max(abs(dot(p, right)), abs(dot(p, up)))+.5*dot(p, view) for p in offsets)


def check_framing(points, frame):
    # Only the detail view may crop. The neutral exposure shares the hero camera.
    center = frame["center"]
    spans = [2*max(abs(p[i]-center[i]) for p in points) for i in range(3)]
    for i, (u, v) in enumerate(((0, 1), (2, 1), (0, 1), (0, 2))):
        require(max(spans[u], spans[v]) < frame["fields"][i], f"Cropped orthographic view {i}")
    a, e, focus, width = frame["hero"]
    require(hero_span(points, focus, (a, e)) < width, "Cropped three-quarter view")


def geometry(tris, frame=None):
    # Weld exact position tuples across material / hard normal / UV seams.
    # Distinct shells remain separate; no tolerance that can hide hairline cracks.
    ids, points = {}, []
    edges = {}
    adjacency = [[] for _ in tris]
    incident = defaultdict(list)
    seen = set()
    for k, tri in enumerate(tris):
        a, b, c = tri
        require(length(cross(sub(b, a), sub(c, a))) > 1e-16, f"Degenerate face {k}")
        keys = []
        for p in tri:
            if p not in ids:
                ids[p] = len(points)
                points.append(p)
            keys.append(ids[p])
        key = tuple(sorted(keys))
        require(key not in seen, f"Duplicate face {k}")
        seen.add(key)
        for i, j in zip(keys, keys[1:]+keys[:1]):
            e = min(i, j), max(i, j)
            require(e not in edges or edges[e] is not None, f"Non-manifold edge {e}")
            if e in edges:
                src, q = edges[e]
                require(src == j, f"Incorrect winding at {e}")
                adjacency[k].append(q)
                adjacency[q].append(k)
                incident[i].append((q, k))
                incident[j].append((q, k))
                edges[e] = None
            else:
                edges[e] = i, k
    require(all(v is None for v in edges.values()), "Open boundary")
    # A closed vertex must have a single fan, not two shells pinched at a point.
    for i, pairs in incident.items():
        links = defaultdict(list)
        for a, b in pairs:
            links[a].append(b)
            links[b].append(a)
        remaining = set(links)
        queue = [remaining.pop()]
        while queue:
            for j in links[queue.pop()]:
                if j in remaining:
                    remaining.remove(j)
                    queue.append(j)
        require(not remaining, f"Non-manifold vertex {i}")
    remaining, volumes = set(range(len(tris))), []
    while remaining:
        start = remaining.pop()
        anchor = tris[start][0]
        queue, volume6 = [start], 0.
        while queue:
            f = queue.pop()
            a, b, c = tris[f]
            volume6 += dot(sub(a, anchor), cross(sub(b, anchor), sub(c, anchor)))
            for j in adjacency[f]:
                if j in remaining:
                    queue.append(j)
                    remaining.remove(j)
        require(volume6 > 6e-17, f"Zero or negative volume at {start}")
        volumes.append(volume6/6)
    if frame is not None:
        check_framing([mul(v, 1/MM) for v in points], frame)
    low, high = [tuple(op(seq) for seq in zip(*points)) for op in (min, max)]
    require(abs(low[1]) <= POSITION_EPS_M, f"Ground offset {low[1]}")
    feet = [v for v in points if v[1] < low[1]+CONTACT_EPS_MM*MM]
    # Footprint spans include gaps between pads. Measure the triangles on the
    # datum separately, so that one low point cannot pass as a folded base.
    area = sum(abs(cross(sub(b, a), sub(c, a))[1]) for a, b, c in tris
               if max(a[1], b[1], c[1])-low[1] <= POSITION_EPS_M)/(2*MM*MM)
    contact = []
    for d in (0, 2):
        lo, hi = min(v[d] for v in feet), max(v[d] for v in feet)
        require(lo < 0 < hi and abs(lo+hi) < 2*POSITION_EPS_M, f"Off-centre foot {lo} {hi}")
        contact.append(round((hi-lo)/MM, 3))
    return dict(tris=len(tris), size_m=[round(v, 7) for v in sub(high, low)],
                shells=len(volumes), support_mm=contact, contact_area_mm2=round(area, 3))
