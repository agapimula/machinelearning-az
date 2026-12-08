# Metarithmika 3D logo intro: 1080x1920, 30 fps, 5 s.
# run: blender -b -P intro.py -- <out_dir> [--test FRAME] [--samples N]
import bpy, math, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else 'frames')
TEST = int(argv[argv.index('--test') + 1]) if '--test' in argv else None
SAMPLES = int(argv[argv.index('--samples') + 1]) if '--samples' in argv else 64
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, END = 30, 150

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = False  # this Blender build has no OpenImageDenoise
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.02
sc.cycles.sample_clamp_indirect = 3.0  # tames fireflies on the gold without a denoiser
sc.cycles.blur_glossy = 1.0
sc.cycles.max_bounces = 6
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, END
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
sc.view_settings.look = 'None'
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = os.path.join(OUT, 'f_')

def hexrgb(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*lin, a)

world = bpy.data.worlds.new('World'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']; bg.inputs[0].default_value = hexrgb('#0b1218'); bg.inputs[1].default_value = 1.0

def gold(name, rough=0.22):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexrgb('#e2bd6f')
    b.inputs['Metallic'].default_value = 1.0
    b.inputs['Roughness'].default_value = rough
    return m

def fading(base, name):
    """copy of a material with a Mix to Transparent we can key (0 hidden, 1 shown)"""
    m = base.copy(); m.name = name
    nt = m.node_tree; out = nt.nodes['Material Output']; bsdf = nt.nodes['Principled BSDF']
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(bsdf.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    m.blend_method = 'HASHED' if hasattr(m, 'blend_method') else None
    return m, mix.inputs[0]

GOLD = gold('Gold')
floor_m = bpy.data.materials.new('Floor'); floor_m.use_nodes = True
fb = floor_m.node_tree.nodes['Principled BSDF']
fb.inputs['Base Color'].default_value = hexrgb('#0b1218'); fb.inputs['Roughness'].default_value = 0.4; fb.inputs['Metallic'].default_value = 0.0

# ---------- floor: a dark, softly reflective stage ----------
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); floor = bpy.context.object; floor.data.materials.append(floor_m)

# ---------- emblem: three bars and a rising arrow ----------
def key_ease(obj, path, frames_vals, index=-1, interp='BEZIER', handle='AUTO_CLAMPED'):
    for f, v in frames_vals:
        if index >= 0:
            getattr(obj, path)[index] = v; obj.keyframe_insert(path, index=index, frame=f)
        else:
            setattr(obj, path, v); obj.keyframe_insert(path, frame=f)
    if obj.animation_data:
        for fc in obj.animation_data.action.fcurves:
            if fc.data_path == path and (index < 0 or fc.array_index == index):
                for k in fc.keyframe_points:
                    k.interpolation = interp; k.handle_left_type = k.handle_right_type = handle

def bar(x, h, start):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5))
    o = bpy.context.object; o.name = f'bar_{x}'
    bpy.ops.object.transform_apply(location=True)  # origin at the base
    o.location = (x, 0, 0); o.scale = (0.42, 0.42, h)
    bev = o.modifiers.new('bev', 'BEVEL'); bev.width = 0.04; bev.segments = 3; bev.affect = 'EDGES'
    o.data.materials.append(GOLD)
    # rise: hidden, then up with a small overshoot and a 4-frame settle
    key_ease(o, 'scale', [(1, 0.001), (start, 0.001), (start + 12, h * 1.07), (start + 16, h)], index=2)
    return o

EMB_Z = 1.95  # emblem sits on a plinth line above the text
bars = [bar(-0.6, 0.9, 10), bar(0.0, 1.35, 16), bar(0.6, 1.85, 22)]
emblem = bpy.data.objects.new('emblem', None); sc.collection.objects.link(emblem)
for b in bars: b.parent = emblem
emblem.location = (0, 0, EMB_Z)

# arrow: a rod and a cone, rising diagonally past the bars
bpy.ops.mesh.primitive_cylinder_add(radius=0.055, depth=1, location=(0, 0, 0.5), vertices=48); rod = bpy.context.object
bpy.ops.object.transform_apply(location=True)
bpy.ops.mesh.primitive_cone_add(radius1=0.16, depth=0.3, location=(0, 0, 0.0), vertices=48); tip = bpy.context.object
bpy.ops.object.transform_apply(location=True)
for o in (rod, tip): o.data.materials.append(GOLD)
arrow = bpy.data.objects.new('arrow', None); sc.collection.objects.link(arrow)
rod.parent = arrow; tip.parent = arrow
arrow.parent = emblem
arrow.location = (-1.05, -0.4, 0.1); arrow.rotation_euler = (0, math.radians(55), 0)
L = 2.55
# the rod grows along its length only; the tip rides on its end
key_ease(rod, 'scale', [(f, (1, 1, v)) for f, v in [(1, 0.0001), (30, 0.0001), (44, L * 1.05), (48, L)]])
key_ease(tip, 'location', [(f, (0, 0, v + 0.15)) for f, v in [(1, 0.0001), (30, 0.0001), (44, L * 1.05), (48, L)]])
key_ease(tip, 'scale', [(f, (v, v, v)) for f, v in [(1, 0.0001), (30, 0.0001), (36, 1.0)]])  # uniform scale grows the arrow out of its foot

# ---------- wordmark ----------
def text(body, font, size, z, ext, name):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body
    cu.font = bpy.data.fonts.load(os.path.join(HERE, 'fonts', font))
    cu.size = size; cu.extrude = ext; cu.bevel_depth = ext * 0.06; cu.bevel_resolution = 1
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = 1.12
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o)
    o.rotation_euler = (math.radians(90), 0, 0); o.location = (0, 0, z)
    return o

word = text('METARITHMIKA', 'Cinzel-Bold.ttf', 0.44, 1.3, 0.05, 'wordmark')
sub = text('YOUR ACCOUNTING DEPARTMENT', 'Cinzel-Medium.ttf', 0.15, 0.88, 0.012, 'subtitle')
wm, wfac = fading(GOLD, 'GoldWord'); word.data.materials.append(wm)
sm, sfac = fading(gold('GoldSub', 0.35), 'GoldSubFade'); sub.data.materials.append(sm)

def key_socket(sock, frames_vals):
    for f, v in frames_vals:
        sock.default_value = v; sock.keyframe_insert('default_value', frame=f)

key_socket(wfac, [(1, 0.0), (50, 0.0), (64, 1.0)])
key_socket(sfac, [(1, 0.0), (66, 0.0), (80, 1.0)])
key_ease(word, 'location', [(1, 0.95), (50, 0.95), (66, 1.3)], index=2)  # rises into place as it appears
key_ease(sub, 'location', [(1, 0.6), (66, 0.6), (82, 0.88)], index=2)

# ---------- lights ----------
def area(name, loc, rot, energy, size, color='#fff3dc'):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = energy; d.size = size; d.color = hexrgb(color)[:3]
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return o

area('key', (-4.5, -5.5, 6.5), (math.radians(50), 0, math.radians(-38)), 900, 4)
area('rim', (4.5, 4, 5), (math.radians(-55), 0, math.radians(140)), 700, 3, '#cfe0ff')
area('fill', (3.5, -6, 1.5), (math.radians(80), 0, math.radians(30)), 70, 6)
area('front', (0, -6.5, 1.0), (math.radians(90), 0, 0), 320, 3.5)  # lifts the letter faces
# the sweep: a narrow strip light that crosses the gold from left to right
sweep = area('sweep', (-6, -4, 2.4), (math.radians(90), 0, 0), 1400, 0.6)
sweep.data.shape = 'RECTANGLE'; sweep.data.size_y = 6
key_ease(sweep, 'location', [(1, -6.0), (84, -6.0), (124, 6.0)], index=0, handle='AUTO_CLAMPED')

# ---------- camera: slow push-in with a slight orbit ----------
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 32; cam_d.sensor_fit = 'VERTICAL'
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 4.0
cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
target = bpy.data.objects.new('target', None); sc.collection.objects.link(target); target.location = (0, 0, 1.95)
cam_d.dof.focus_object = target
tr = cam.constraints.new('TRACK_TO'); tr.target = target; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
key_ease(cam, 'location', [(1, Vector((1.6, -12.4, 3.9))), (END, Vector((0.25, -9.4, 2.55)))], handle='AUTO_CLAMPED')

sc.frame_set(1)
if TEST:
    sc.frame_set(TEST); sc.render.filepath = os.path.join(OUT, f'test_{TEST:03d}.png')
    bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
