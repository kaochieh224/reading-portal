"""CPU Cycles contact sheets are rendered from the delivered GLBs, never the generators."""
import argparse
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import (ASSETS, LODS, MM, RESOLUTION, SAMPLES, THREADS, VIEWS, WORK,
                    DRAFT, STUDIOS, LIGHT_CARDS, MACROS)

ANGLES = VIEWS+("wear",)


def blender(p):
    x, y, z = p
    return Vector((x, -z, y))


def contact_floor(width, background):
    """Camera-only matte. Ray-traced contact occlusion stays out of the GLB."""
    bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, -.000015))
    plane = bpy.context.object
    plane.visible_diffuse = plane.visible_glossy = plane.visible_shadow = False
    mat = bpy.data.materials.new("Studio / matte")
    mat.use_nodes = True
    tree = mat.node_tree
    ao = tree.nodes.new("ShaderNodeAmbientOcclusion")
    ao.inputs["Distance"].default_value = width*.145
    ao.inputs["Color"].default_value = (*background, 1)
    ao.samples = 8
    light = tree.nodes.new("ShaderNodeEmission")
    tree.links.new(ao.outputs["Color"], light.inputs["Color"])
    tree.links.new(light.outputs[0], tree.nodes["Material Output"].inputs["Surface"])
    plane.data.materials.append(mat)
    return plane


def setup(asset, size, spp, studio):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    result = bpy.ops.import_scene.gltf(filepath=str(asset.path), import_shading='NORMALS')
    assert 'FINISHED' in result
    s = bpy.context.scene
    for name in LODS:
        ob = bpy.data.objects[name]
        # Blender excludes secondary glTF scenes from its active view layer.
        for collection in list(ob.users_collection):
            collection.objects.unlink(ob)
        s.collection.objects.link(ob)
        assert ob.type == "MESH" and len(ob.data.polygons) > 0
        assert all(p.loop_total == 3 for p in ob.data.polygons)
        print("IMPORT", asset.id, name, len(ob.data.polygons), flush=True)
    for im in bpy.data.images:
        if im.source == 'FILE':
            assert im.size[0] > 0 and im.size[1] > 0, im.name
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.render.threads_mode = 'FIXED'
    s.render.threads = THREADS
    s.cycles.samples = spp
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = .017
    s.cycles.use_denoising = True
    s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.denoising_use_gpu = False
    s.cycles.max_bounces = 6
    s.cycles.diffuse_bounces = 3
    s.cycles.glossy_bounces = 4
    s.cycles.sample_clamp_indirect = 6
    s.cycles.seed = 310
    s.render.film_transparent = studio == "original"
    s.render.resolution_x = s.render.resolution_y = size
    s.render.resolution_percentage = 100
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'
    s.render.image_settings.color_depth = '8'
    s.render.filter_size = 1.2
    s.render.dither_intensity = 0
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Medium High Contrast'
    s.render.image_settings.color_management = 'FOLLOW_SCENE'
    s.world = bpy.data.worlds.new("Diffuse studio")
    s.world.use_nodes = True
    ambient, background, _ = STUDIOS[studio]
    tree = s.world.node_tree
    bg = tree.nodes['Background']
    bg.inputs[0].default_value = (1, 1, 1, 1) if studio == "neutral" else (.74, .8, .94, 1)
    bg.inputs[1].default_value = ambient
    plate = tree.nodes.new("ShaderNodeBackground")
    plate.inputs[0].default_value = (*background, 1)
    path = tree.nodes.new("ShaderNodeLightPath")
    mixer = tree.nodes.new("ShaderNodeMixShader")
    tree.links.new(path.outputs["Is Camera Ray"], mixer.inputs[0])
    tree.links.new(bg.outputs[0], mixer.inputs[1])
    tree.links.new(plate.outputs[0], mixer.inputs[2])
    tree.links.new(mixer.outputs[0], tree.nodes["World Output"].inputs[0])
    floor = contact_floor(asset.fields[0]*MM*asset.scale, background)
    cd = bpy.data.cameras.new("Inspection")
    cd.clip_start = .0001
    cd.clip_end = 10
    cam = bpy.data.objects.new("Inspection", cd)
    s.collection.objects.link(cam)
    s.camera = cam
    panels = []
    for name, color in (("Key", (1, .915, .811)), ("Strip", (.8, .89, 1)),
                        ("Kicker", (1, .94, .85)), ("Fill", (.87, .94, 1))):
        light = bpy.data.lights.new(name, 'AREA')
        light.shape = 'RECTANGLE'
        light.color = (1, 1, 1) if studio == "neutral" else color
        ob = bpy.data.objects.new(name, light)
        s.collection.objects.link(ob)
        panels.append(ob)
    return s, cam, panels, floor


def aim(cam, lights, asset, view, studio):
    i = ANGLES.index(view)
    if i < 4:
        angle, elevation = ((0, 0), (90, 0), (180, 0), (0, -90))[i]
        target, field = asset.center, asset.fields[i]
    else:
        angle, elevation, target, field = MACROS[asset.id] if i == 6 else (asset.hero, asset.detail)[i-4]
    a, e = math.radians(angle), math.radians(elevation)
    d = blender((math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e)))
    right = blender((math.cos(a), 0, -math.sin(a)))
    up = d.cross(right)
    rotation = Matrix([right, up, d]).transposed().to_quaternion()
    target = blender(target)*MM*asset.scale
    field *= MM*asset.scale
    cam.data.type = 'ORTHO' if i < 4 else 'PERSP'
    cam.data.ortho_scale = field
    cam.data.lens = 72 if i == 4 else 82
    cam.data.sensor_width = 36
    # A side view of a long object can put the camera inside the near end.
    # Pull the orthographic eye clear, without changing the framing or field.
    distance = field*cam.data.lens/36 if i>=4 else max(3.5*field, .74*max(asset.fields)*MM*asset.scale)
    cam.location = target+d*distance
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = rotation
    # Soft cards, normalized by subject size. Rotate with the inspection camera
    # so the floor of a recessed socket can be assessed from the underside.
    base = asset.fields[0]*MM*asset.scale
    center = blender(asset.center)*MM*asset.scale
    for light, (x, y, z, w, h), watts in zip(lights, LIGHT_CARDS, STUDIOS[studio][2]):
        offset = right*x + up*y + d*z
        light.location = center+offset*base
        light.rotation_mode = 'QUATERNION'
        local = offset.normalized()
        u = up.cross(local).normalized()
        light.rotation_quaternion = Matrix([u, local.cross(u), local]).transposed().to_quaternion()
        light.data.size = w*base
        light.data.size_y = h*base
        light.data.energy = watts*base*base


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run")
    parser.add_argument("--ids", nargs="+", default=[a.id for a in ASSETS])
    parser.add_argument("--views", nargs="+", choices=ANGLES, default=ANGLES)
    parser.add_argument("--lod", nargs="+", type=int, default=[0, 1, 2])
    parser.add_argument("--size", type=int, default=RESOLUTION)
    parser.add_argument("--spp", type=int, default=SAMPLES)
    parser.add_argument("--studio", choices=STUDIOS, default="night")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    assert args.run.isidentifier()
    folder = DRAFT if args.run == "draft" else WORK / args.run
    folder.mkdir(parents=True, exist_ok=True)
    assert set(args.ids).issubset({a.id for a in ASSETS})
    for asset in ASSETS:
        if asset.id not in args.ids:
            continue
        scene, cam, lights, floor = setup(asset, args.size, args.spp, args.studio)
        for lod in args.lod:
            for name in LODS:
                bpy.data.objects[name].hide_render = name != LODS[lod]
            for view in args.views:
                if lod > 0 and view != "three_quarter":
                    continue
                floor.hide_render = view != "three_quarter" or args.studio == "original"
                aim(cam, lights, asset, view, args.studio)
                path = folder / f"{asset.id}_{lod}_{view}.png"
                scene.render.filepath = str(path)
                bpy.ops.render.render(write_still=True)
                assert path.is_file()
                im = bpy.data.images.load(str(path), check_existing=False)
                pixels = np.empty(len(im.pixels), dtype=np.float32)
                im.pixels.foreach_get(pixels)
                pixels = pixels[::64]
                bpy.data.images.remove(im)
                assert max(pixels)-min(pixels) > .035, f"Empty frame {path.name}"
                print("SHOT", path.name, flush=True)


if __name__ == "__main__":
    main()


