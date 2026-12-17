"""Read-only Blender assembly audit and optional matched Cycles proof pair.

Run in a fresh background process. No scene is saved. See references/production.md.
"""
import argparse
import json
import sys
from pathlib import Path
import re

import bmesh
import bpy
from mathutils import Vector


def inspect(obj, deps, scale):
    bm = bmesh.new()
    try:
        bm.from_object(obj, deps)
        # Do not let the positive volume of a neighbour hide an inverted shell.
        # Non-planar quads on rolled lips need Blender's actual tessellation.
        # A single averaged face normal can reverse the sign on thin solids.
        tessellation = {}
        for triangle in bm.calc_loop_triangles():
            tessellation.setdefault(triangle[0].face, []).append(triangle)
        seen = set()
        volumes = []
        for face in bm.faces:
            if face in seen:
                continue
            todo = [face]
            seen.add(face)
            anchor = face.verts[0].co.copy()
            volume = 0.0
            while todo:
                f = todo.pop()
                for tri in tessellation.get(f, ()):
                    a,b,c = (loop.vert.co-anchor for loop in tri)
                    volume += a.dot(b.cross(c))/6
                for edge in f.edges:
                    for adjacent in edge.link_faces:
                        if adjacent not in seen:
                            seen.add(adjacent)
                            todo.append(adjacent)
            volumes.append(volume * abs(scale) ** 3)
        invalid = sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
        vertices = sum(not v.is_manifold for v in bm.verts)
        determinant = obj.evaluated_get(deps).matrix_world.to_3x3().determinant()
        return dict(name=obj.name, triangles=sum(len(f.verts)-2 for f in bm.faces),
                    bad_edges=invalid, bad_vertices=vertices, shells=len(volumes),
                    bmesh_signed_m3=bm.calc_volume(signed=True)*abs(determinant)*scale**3,
                    smallest_signed_m3=min(volumes, default=0)*abs(determinant),
                    world_determinant=determinant,
                    review=not volumes or min(volumes)<=0 or bool(invalid or vertices) or determinant<=0)
    finally:
        bm.free()


def studio(scene, scale):
    # The Focus review rig. Use only in place of the source lights.
    for obj in scene.objects:
        if obj.type=='LIGHT':
            obj.hide_render=True
    scene.world=bpy.data.worlds.new('Daylight')
    scene.world.color=(.63,.71,.85)
    for x,y in [(4,-4),(-3,1),(1,5)]:
        data=bpy.data.lights.new('Strip','AREA')
        data.shape='RECTANGLE'
        data.energy=480/scale**2
        data.size,data.size_y=5/scale,1/scale
        obj=bpy.data.objects.new('Strip',data)
        scene.collection.objects.link(obj)
        obj.location=Vector((x,y,4))/scale
        obj.rotation_euler=(Vector((0,0,.7))/scale-obj.location).to_track_quat('-Z','Y').to_euler()
    bpy.ops.mesh.primitive_plane_add(size=90/scale,location=(0,0,0))
    floor=bpy.data.materials.new('Floor')
    floor.diffuse_color=(.129,.142,.169,1)
    bpy.context.object.data.materials.append(floor)


def render_pair(scene, args, parts):
    scale = scene.unit_settings.scale_length
    if args.studio:
        studio(scene,scale)
    camera = bpy.data.cameras.new('Review lens')
    cam = bpy.data.objects.new('Review camera', camera)
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.location = Vector(args.eye) / scale
    delta = Vector(args.aim) / scale - cam.location
    if delta.length < 1e-6:
        raise ValueError('Eye and target coincide')
    cam.rotation_euler = delta.to_track_quat('-Z', 'Y').to_euler()
    camera.lens, camera.sensor_width, camera.clip_start = args.mm, 36, .015/scale
    camera.sensor_fit = 'HORIZONTAL'
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = args.samples
    scene.cycles.seed = 43
    scene.render.resolution_x, scene.render.resolution_y = args.size
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1
    scene.render.use_border = scene.render.use_sequencer = False
    scene.render.image_settings.file_format = 'PNG'
    clay = bpy.data.materials.new('Proof clay')
    clay.use_nodes = True
    shader = next(n for n in clay.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    shader.inputs['Base Color'].default_value = (.51,.52,.53,1)
    shader.inputs['Roughness'].default_value = .42
    for obj in parts:
        if args.hide and re.search(args.hide, obj.name):
            obj.hide_render = True
    for mode in ('finish','clay'):
        if mode=='clay':
            for obj in parts:
                if not obj.material_slots:
                    obj.data=obj.data.copy()
                    obj.data.materials.append(clay)
                for slot in obj.material_slots:
                    if args.keep and slot.material and re.search(args.keep,slot.material.name):
                        continue
                    slot.link='OBJECT'
                    slot.material=clay
        scene.render.filepath=str(args.out.resolve()/(mode+'.png'))
        bpy.ops.render.render(write_still=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',default='CarRoot')
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--eye',nargs=3,type=float)
    p.add_argument('--aim',nargs=3,type=float)
    p.add_argument('--mm',type=float,default=55)
    p.add_argument('--size',type=int,nargs=2,default=[1280,720])
    p.add_argument('--samples',type=int,default=16)
    p.add_argument('--studio',action='store_true',help='Replace lamps and world, add floor at Z=0')
    p.add_argument('--keep',help='Material regex retained in clay, e.g. Glass')
    p.add_argument('--hide',help='Object regex hidden in BOTH renders, e.g. helmet shell')
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    if not bpy.app.background or args.out.exists() or not bpy.data.filepath:
        p.error('Use a saved file, a new folder and background Blender')
    if bool(args.eye)!=bool(args.aim) or min(*args.size,args.mm,args.samples)<=0:
        p.error('Supply both --eye and --aim and positive settings')
    scene=bpy.context.scene
    root=scene.objects[args.root]
    parts=[o for o in [root,*root.children_recursive] if o.type=='MESH' and o.name in scene.objects]
    if not parts:
        p.error('No mesh in assembly')
    graph=bpy.context.evaluated_depsgraph_get()
    rows=[inspect(o,graph,scene.unit_settings.scale_length) for o in parts]
    issues=[r['name'] for r in rows if r['review']]
    report=dict(settings=vars(args),blender=bpy.app.version_string,frame=scene.frame_current,
                scene=scene.name,unit_m=scene.unit_settings.scale_length,
                view=scene.view_settings.view_transform,exposure=scene.view_settings.exposure,
                objects=len(rows),triangles=sum(r['triangles'] for r in rows),review=issues,parts=rows)
    args.out.mkdir(parents=True)
    (args.out/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str))
    print('ASSEMBLY',len(rows),'meshes',report['triangles'],'triangles',len(issues),'review',flush=True)
    if args.eye:
        render_pair(scene,args,parts)
    if issues:
        raise RuntimeError('Inspect audit.json, starting with '+', '.join(issues[:4]))


if __name__=='__main__':
    main()
