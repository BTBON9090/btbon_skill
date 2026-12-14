"""Blender background-only. Diagnostic views of an evaluated, static mesh assembly.
See references/body-review.md. Never saves a blend or writes into an existing folder.
"""
import argparse
import csv
import json
from pathlib import Path
import re
import sys

import bpy
from mathutils import Matrix, Vector


VIEWS = {
    # camera position relative to vehicle centre. Front is world -Y
    'front': (0, -1, 0), 'side': (1, 0, 0), 'top': (0, 0, 1),
    'rear': (0, 1, 0), 'side-neg': (-1, 0, 0),
    'front-low-pos': (.67, -1, -.055), 'front-low-neg': (-.67, -1, -.055),
    'front-high-pos': (.85, -1, .58), 'front-high-neg': (-.85, -1, .58),
    'rear-pos': (.80, 1, .12), 'rear-neg': (-.80, 1, .12),
    'flank-pos': (.34, 1, -.04), 'flank-neg': (-.34, 1, -.04),
}
ORTHO = {'front', 'side', 'top', 'rear', 'side-neg'}


def options():
    p = argparse.ArgumentParser(description=__doc__)
    target = p.add_mutually_exclusive_group(required=True)
    target.add_argument('--root', help='object with mesh descendants')
    target.add_argument('--collection', help='collection of mesh objects')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--width', type=int, default=1600)
    p.add_argument('--samples', type=int, default=12)
    p.add_argument('--views', nargs='+', choices=VIEWS, default=list(VIEWS))
    p.add_argument('--stripes', action='store_true', help='add diagnostic reflection bands')
    p.add_argument('--match', type=Path, help='reuse framing from an earlier views.json')
    p.add_argument('--cut', action='append', default=[], help='plane, e.g. Y=-1.2 in world metres')
    p.add_argument('--panels', help='optional name regex filtering sections only')
    p.add_argument('--exclude', help='name regex excluding helpers from all views')
    args = p.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if not bpy.app.background or args.out.exists():
        p.error('Use background Blender and a NEW output directory.')
    if args.width < 128 or args.samples < 1:
        p.error('Choose width >= 128 and positive samples.')
    return args


def assembly(args, source):
    if args.root:
        obj = source.objects[args.root]
        candidates = [obj, *obj.children_recursive]
    else:
        candidates = bpy.data.collections[args.collection].all_objects
    graph = bpy.context.evaluated_depsgraph_get()
    parts, ignored, points = [], [], []
    for obj in candidates:
        if (obj.type not in {'MESH', 'CURVE', 'FONT', 'SURFACE'} or obj.hide_render
                or (args.exclude and re.search(args.exclude, obj.name))):
            ignored.append(obj.name)
            continue
        if obj.name not in bpy.context.view_layer.objects:
            raise ValueError('Object excluded from evaluation: ' + obj.name)
        evaluated = obj.evaluated_get(graph)
        mesh = bpy.data.meshes.new_from_object(evaluated, depsgraph=graph)
        if not mesh.polygons:
            ignored.append(obj.name)
            continue
        matrix = evaluated.matrix_world.copy()
        mesh.materials.clear()
        copy = bpy.data.objects.new('diag-' + obj.name, mesh)
        copy.matrix_world = matrix
        parts.append((obj.name, copy))
        points.extend(matrix @ v.co for v in mesh.vertices)
    if not points:
        raise ValueError('No renderable mesh. Realize instances in a working copy first.')
    lo = Vector([min(p[i] for p in points) for i in range(3)])
    hi = Vector([max(p[i] for p in points) for i in range(3)])
    return parts, ignored, lo, hi


def sections(args, parts, metres):
    # Intersect evaluated triangles. Keep part names and both skins separate.
    with (args.out / 'sections.csv').open('x', encoding='utf-8', newline='') as out:
        writer = csv.writer(out)
        writer.writerow(['plane_m','object','x1','y1','z1','x2','y2','z2'])
        for label in args.cut:
            axis, val = label.upper().split('=')
            dim, value = ['X','Y','Z'].index(axis), float(val)
            count = 0
            for name, part in parts:
                if args.panels and not re.search(args.panels, name):
                    continue
                mesh = part.data
                points = [(part.matrix_world @ v.co) * metres for v in mesh.vertices]
                mesh.calc_loop_triangles()
                for tri in mesh.loop_triangles:
                    a, b, c = (points[i] for i in tri.vertices)
                    hits = []
                    for p, q in ((a,b), (b,c), (c,a)):
                        if (p[dim] < value) != (q[dim] < value):
                            hits.append(p.lerp(q, (value-p[dim]) / (q[dim]-p[dim])))
                    if len(hits) == 2 and (hits[0]-hits[1]).length > 1e-7:
                        writer.writerow([label,name,*hits[0],*hits[1]])
                        count += 1
            print('Cut segments', label, count)
            if not count:
                print('WARNING: plane missed geometry or --panels matched nothing.')


def material(bands):
    mat = bpy.data.materials.new('Diagnostic bands' if bands else 'Neutral clay')
    mat.use_nodes = True
    tree = mat.node_tree
    nodes = tree.nodes
    nodes.clear()
    link = tree.links.new
    output = nodes.new('ShaderNodeOutputMaterial')
    if not bands:
        shader = nodes.new('ShaderNodeBsdfDiffuse')
        shader.inputs['Color'].default_value = (.64,.64,.64,1)
    else:
        # Reflection-space stripes, not UVs. A break can also indicate bad normals.
        coord = nodes.new('ShaderNodeTexCoord')
        dot = nodes.new('ShaderNodeVectorMath')
        dot.operation = 'DOT_PRODUCT'
        dot.inputs[1].default_value = (9, 12, 33)
        link(coord.outputs['Reflection'], dot.inputs[0])
        sine = nodes.new('ShaderNodeMath')
        sine.operation = 'SINE'
        link(dot.outputs['Value'], sine.inputs[0])
        remap = nodes.new('ShaderNodeMapRange')
        for i, v in enumerate((-.24, .24, .035, 1.35), 1):
            remap.inputs[i].default_value = v
        link(sine.outputs[0], remap.inputs[0])
        shader = nodes.new('ShaderNodeEmission')
        link(remap.outputs[0], shader.inputs['Strength'])
    link(shader.outputs[0], output.inputs['Surface'])
    return mat


def main():
    args = options()
    source = bpy.context.scene
    unit = source.unit_settings.scale_length
    parts, ignored, lo, hi = assembly(args, source)
    center = (lo + hi) * .5
    span = (hi - lo).length * 1.10
    if span < 1e-5:
        raise ValueError('Degenerate bounds')
    if args.match:
        prev = json.loads(args.match.read_text(encoding='utf-8'))
        if prev['metres_per_unit'] != unit or prev['width'] != args.width:
            raise ValueError('Match units and width to the baseline')
        center, span = Vector(prev['center']), prev['span']
    scene = bpy.data.scenes.new('Diagnostic only')
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = args.samples
    scene.cycles.device = 'CPU'
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 2
    scene.render.resolution_x = scene.render.resolution_y = args.width
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    world = scene.world = bpy.data.worlds.new('Diagnostic grey')
    world.use_nodes = True
    world.node_tree.nodes.get('Background').inputs['Color'].default_value = (.22,.22,.22,1)
    for _, obj in parts:
        scene.collection.objects.link(obj)
    for xyz, power, size in [((.48,-.55,.86), 15,.75), ((-.7,.52,.49), 9,.48)]:
        data = bpy.data.lights.new('Softbox', 'AREA')
        data.shape = 'RECTANGLE'
        data.energy = power * span**2
        data.size, data.size_y = size * span, .28 * span
        light = bpy.data.objects.new('Softbox', data)
        scene.collection.objects.link(light)
        light.location = center + Vector(xyz) * span
        light.rotation_euler = (center - light.location).to_track_quat('-Z','Y').to_euler()
    camera = bpy.data.cameras.new('Diagnostic lens')
    cam = scene.camera = bpy.data.objects.new('Diagnostic camera', camera)
    scene.collection.objects.link(cam)
    camera.clip_start, camera.clip_end = span / 1000, span * 10
    camera.ortho_scale = span
    camera.lens, camera.sensor_width = 60, 36
    report = dict(metres_per_unit=unit, width=args.width, center=list(center), span=span,
                  ortho_mm_per_px=1000*unit*span/args.width, bounds_m=[list(lo*unit),list(hi*unit)],
                  objects=[n for n,_ in parts], ignored=ignored, views={},
                  source_frame=source.frame_current, source_scene=source.name)
    args.out.mkdir(parents=True)
    if args.cut:
        sections(args, parts, unit)
    mats = {}
    for name in dict.fromkeys(args.views):
        direction = Vector(VIEWS[name]).normalized()
        camera.type = 'ORTHO' if name in ORTHO else 'PERSP'
        cam.location = center + direction * span * (2 if name in ORTHO else 1.82)
        # In the top view +Y points up on paper. Front (-Y) points down.
        cam.rotation_euler = (0,0,0) if name == 'top' else (-direction).to_track_quat('-Z','Y').to_euler()
        scene.view_layers[0].update()
        if args.match and name in prev['views']:
            cam.matrix_world = Matrix(prev['views'][name]['camera_world'])
            scene.view_layers[0].update()
        spec = {'projection':camera.type,'camera_world':[list(row) for row in cam.matrix_world],
                'lens_mm':camera.lens,'sensor_width_mm':camera.sensor_width}
        report['views'][name] = spec
        for bands in ([False,True] if args.stripes else [False]):
            if bands not in mats:
                mats[bands] = material(bands)
            for _, part in parts:
                if not part.data.materials:
                    part.data.materials.append(mats[bands])
                else:
                    part.data.materials[0] = mats[bands]
            scene.render.filepath = str(args.out.resolve() / (name + ('-bands' if bands else '-clay') + '.png'))
            bpy.ops.render.render(write_still=True, scene=scene.name)
    (args.out / 'views.json').write_text(json.dumps(report, indent=2,ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    main()
