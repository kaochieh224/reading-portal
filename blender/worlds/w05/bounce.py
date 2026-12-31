"""Cycles 多重反彈。python bounce.py rooms.json [samples] [輸出資料夾]"""
import json
import sys
from pathlib import Path

import bpy
import cv2
import numpy as np

ROOMS = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
OUT = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).resolve().parents[3] / "site" / "worlds" / "w05"
SAMPLES = int(sys.argv[2]) if len(sys.argv) > 2 else 72
SIZE = 1024

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.render.threads_mode = "FIXED"
scene.render.threads = 10
scene.cycles.samples = SAMPLES
scene.cycles.max_bounces = 5
scene.cycles.diffuse_bounces = 4
scene.cycles.use_adaptive_sampling = False
scene.cycles.sample_clamp_indirect = 5
world = bpy.data.worlds.new("overcast")
scene.world = world
if world.node_tree is None:
    world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs[0].default_value = (1, 1, 1, 1)


def xyz(p):
    x, y, z = p
    return x, -z, y


def diffuse(name, value):
    material = bpy.data.materials.new(name)
    if material.node_tree is None:
        material.use_nodes = True
    nodes = material.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs[0].default_value = (value, value, value, 1)
    bsdf.inputs["Roughness"].default_value = .5
    return material


body = diffuse("paint", .34)
occluder = diffuse("jamb", .20)


def solid(name, p, size):
    bpy.ops.mesh.primitive_cube_add(size=1, location=xyz(p))
    o = bpy.context.object
    o.name = name
    o.dimensions = (size[0], size[2], size[1])
    o.data.materials.append(occluder)


def area(p, sx, sy):
    light = bpy.data.lights.new("window", "AREA")
    light.shape = "RECTANGLE"
    light.size, light.size_y = sx, sy
    obj = bpy.data.objects.new("window", light)
    scene.collection.objects.link(obj)
    obj.location = xyz(p)
    return light


# 左右壁的 u 都往面向室內時的右側增加，與 fabrication.js 的牆面座標相同。
faces = [
    [(-2.8, 0, .90), (2.8, 0, .90), (2.8, 0, -3.3), (-2.8, 0, -3.3)],
    [(-2.8, 0, -3.3), (2.8, 0, -3.3), (2.8, 4, -3.3), (-2.8, 4, -3.3)],
    [(-2.8, 0, .90), (-2.8, 0, -3.3), (-2.8, 4, -3.3), (-2.8, 4, .90)],
    [(2.8, 0, -3.3), (2.8, 0, .90), (2.8, 4, .90), (2.8, 4, -3.3)],
    [(-2.8, 4, -3.3), (2.8, 4, -3.3), (2.8, 4, .90), (-2.8, 4, .90)],
    [(2.8, 0, .90), (2.8, 0, 6.10), (-2.8, 0, 6.10), (-2.8, 0, .90)],
]
# 街面法線朝上，u 橫過街道。
faces[5].reverse()
mesh = bpy.data.meshes.new("alcove")
mesh.from_pydata([xyz(p) for f in faces for p in f], [], [tuple(range(i, i+4)) for i in range(0, 24, 4)])
mesh.update()
obj = bpy.data.objects.new("alcove", mesh)
scene.collection.objects.link(obj)
obj.data.materials.append(body)
uv = mesh.uv_layers.new(name="light")
for i in range(6):
    for j, (u, v) in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i*4+j].uv = ((i % 3 + .025 + .95*u) / 3, (i // 3 + .025 + .95*v) / 2)

for x in [-2.66, 2.66]:
    solid("pier", (x, 2, .8), (.32, 4, .48))
    solid("opposite pier", (x, 2, 6.18), (.32, 4, .48))
    solid("neighbour", (x*1.14, 3, -1), (.4, 6, 4.3))
solid("neighbour opposite", (0, 4, 7.25), (20, 8, 1.4))
solid("return", (0, 4.2, -.8), (7, .38, 5.3))
solid("fascia", (0, 3.88, .8), (5.8, .32, .23))
solid("landing left", (-5.6, -.18, 2.6), (5.6, .36, 8))
solid("landing right", (5.6, -.18, 2.6), (5.6, .36, 8))
lamp = area((-.4, 3.85, -1.36), 1.55, .45)
strip = area((0, 3.46, .94), 1.05, .28)
sky = area((0, 9, 3.5), 4.5, 10)
img = bpy.data.images.new("irradiance", SIZE, SIZE, float_buffer=True, alpha=False)
nt = body.node_tree
active = nt.nodes.new("ShaderNodeTexImage")
active.image = img
nt.nodes.active = active
bpy.ops.object.select_all(action="DESELECT")
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
maps = []
for name, energy in [("day", (0, 0, 350, .72)), ("lamp", (100, 48, 0, 0))]:
    lamp.energy, strip.energy, sky.energy, bg.inputs[1].default_value = energy
    bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, margin=7, margin_type="EXTEND", use_clear=True)
    pixels = np.empty(SIZE*SIZE*4, dtype=np.float32)
    img.pixels.foreach_get(pixels)
    # TextureLoader 設 flipY=false，列 0 對應 uv.y=0。
    raw = pixels.reshape(SIZE, SIZE, 4)[:, :, 0]
    print(name, "quantiles", np.percentile(raw, [5, 25, 50, 80, 98, 100]), flush=True)
    raw = cv2.GaussianBlur(raw, (0, 0), 2.0)
    maps.append(np.sqrt(np.clip(raw / 2.0, 0, 1)))
# 把舊的房型圖縮入第一格。其他十一格取自網頁的實際幾何，同一次 bake 分三色打光。
standard = np.stack([*maps, np.maximum(*maps)], axis=-1)
for old in list(scene.objects):
    bpy.data.objects.remove(old, do_unlink=True)
bg.inputs[0].default_value = (1, 0, 0, 1)
bg.inputs[1].default_value = .082
panel = diffuse("receiver", .383)
caster = diffuse("joinery", .274)
dest = panel.node_tree.nodes.new("ShaderNodeTexImage")
dest.image = img
panel.node_tree.nodes.active = dest
targets = []


def make_mesh(name, points, triangles, material):
    data = bpy.data.meshes.new(name)
    data.from_pydata(points, [], triangles)
    data.update()
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def source(p, channel, energy, wh=None, aim=None):
    typ = "AREA" if wh else "POINT"
    light = bpy.data.lights.new("apartment", typ)
    obj = bpy.data.objects.new("apartment", light)
    scene.collection.objects.link(obj)
    obj.location = pos(p)
    if wh:
        from mathutils import Vector
        light.shape = "RECTANGLE"
        light.size, light.size_y = wh
        obj.rotation_euler = (Vector(pos(aim))-obj.location).to_track_quat("-Z", "Y").to_euler()
    else:
        light.shadow_soft_size = .072
    light.energy = energy
    light.color = [(1, 0, 0), (0, 1, 0), (0, 0, 1)][channel]


for i, raw in enumerate(ROOMS):
    def pos(p):
        return xyz((p[0] + i*48, p[1], p[2]))

    pts = [pos(v) for v in raw["v"]]
    make_mesh("furniture", pts, raw["cast"], caster)
    lit = make_mesh("floor, walls and tops", pts, raw["f"], panel)
    layer = lit.data.uv_layers.new(name="bounce")
    for j, loop in enumerate(lit.data.loops):
        layer.data[j].uv = raw["uv"][loop.vertex_index]
    targets.append(lit)
    # R 巷道天光，G 該戶的實燈，B 穿過鐵花和窗紗的窗光。
    source((.35, 2.53, 2.4), 0, 24, (3.7, 2.33), (0, 1.12, -1.22))
    if i < 4:
        source((-.32 if i == 3 else 0, 1.758, -2.866 if i != 2 else -2.824),
               2, [19, 16, 21, 31][i], (1.315, 1.037), (.72, .41, .51))
    if i == 0:
        source((-.34, 1.807, -1.381), 1, 22)
    elif i == 1:
        source((-.854, 1.117, -1.648), 1, 4.2, (.293, .127), (-.572, .711, -1.39))
        source((-2.215, 1.35, -2.29), 1, 7.8)
    elif i == 2:
        source((1.796, 1.245, -.012), 1, 15)
    elif i == 3:
        source((-.394, 3.452, .029), 1, 46, (1.471, .18), (-.213, 0, -.06))
    elif i == 4:
        source((1.46, 1.402, -.078), 1, 27)
    elif i == 5:
        source((-.513, 2.115, -.606), 1, 21)
        source((-.32, 1.658, -2.834), 2, 18, (1.541, 1.133), (.12, .693, .316))
    elif i in (6, 7, 8):
        # 長廊上的兩間借冷光，最後一間的窗後還開著燈。
        source((-.4, 3.673, -.28 if i == 8 else -1.15), 1, 25 if i == 7 else 49,
               (1.47, .203), (0, 0, -.5))
        source((.24, 1.415, -3.08), 2, 27 if i == 8 else 9, (1.32, .89), (-.12, .47, .32))
        if i == 7:
            source((-1.936, 1.096, -2.406), 1, 4.1, (.296, .172), (-1.49, .76, -2.096))
    elif i in (9, 10):
        source((0, 1.758, -2.866), 2, 16, (1.33, .904), (.381, .324, -.111))
        source((-.38, 2.976, -1.341), 1, 15, (1.16, 1.31), (0, 0, -1.221))

bpy.ops.object.select_all(action="DESELECT")
for obj in targets:
    obj.select_set(True)
bpy.context.view_layer.objects.active = targets[0]
bpy.ops.object.join()
bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, margin=3,
                    margin_type="EXTEND", use_clear=True)
img.pixels.foreach_get(pixels)
raw = pixels.reshape(SIZE, SIZE, 4)[:, :, :3]
for i in range(1, len(ROOMS)+1):
    x, y = i % 3*341, i//3*256
    lit = raw[y:y+256, x:x+341]
    print(i, np.percentile(lit.reshape((-1, 3)), [50, 80, 93, 99.9], axis=0), flush=True)
layers = np.sqrt(np.clip(cv2.GaussianBlur(raw, (0, 0), .72)/4, 0, 1))
layers[:256, :341] = cv2.resize(standard, (341, 256), interpolation=cv2.INTER_AREA)
OUT.mkdir(exist_ok=True, parents=True)
ok, jpg = cv2.imencode(".jpg", np.rint(255*layers[:, :, ::-1]).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 97])
if not ok:
    raise OSError("無法編碼 bounce.jpg")
(OUT / "bounce.jpg").write_bytes(jpg.tobytes())
print("baked", SIZE, SAMPLES, "generic x2, homes x4", flush=True)
