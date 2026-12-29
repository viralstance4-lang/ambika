"""Night road for the dealership section: wet asphalt, painted kerb and street lamps.
Camera matches the 'drive' pose in studio.py. The city behind comes from a photo, joined in scripts/places.mjs.
  blender -b -P night.py -- --out DIR --hdri <night 360 photo .jpg> --tex <folder with textures>
"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__))
i = sys.argv.index('--tex'); TEX = sys.argv[i + 1]; del sys.argv[i:i + 2]
exec(compile(open(os.path.join(_D, 'kit.py'), encoding='utf-8').read(), 'kit.py', 'exec'))

def surface(name, tex, size, wet):
    """Photographed ground material; wet > 0 adds glossy damp patches."""
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m
    N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; L.new(tc.outputs['Object'], mp.inputs[0])
    def img(k, data):
        t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(TEX, f'{tex}_{k}.jpg')); L.new(mp.outputs[0], t.inputs[0])
        if data: t.image.colorspace_settings.name = 'Non-Color'
        return t
    L.new(img('diff', False).outputs[0], b.inputs['Base Color'])
    nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = .9 if not wet else .45; L.new(img('nor', True).outputs[0], nm.inputs['Color']); L.new(nm.outputs[0], b.inputs['Normal'])
    r = img('rough', True)
    if not wet: L.new(r.outputs[0], b.inputs['Roughness']); return
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 5; L.new(tc.outputs['Object'], n.inputs['Vector'])
    q = N.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value = .42; q.inputs['From Max'].default_value = .62; q.inputs['To Min'].default_value = .3; q.inputs['To Max'].default_value = .85; L.new(n.outputs[0], q.inputs['Value'])
    k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; L.new(r.outputs[0], k.inputs[0]); L.new(q.outputs[0], k.inputs[1]); L.new(k.outputs[0], b.inputs['Roughness'])
surface('asphalt', 'asphalt_02', 3, 1); surface('paving', 'concrete_pavement', 2.4, 0)
mat('line', (.62, .62, .58), .55, 0, ('noise', 30, .3, .002)); mat('kerbdark', (.02, .02, .02), .6, 0, ('noise', 60, .4, .003)); mat('kerbyellow', (.75, .5, .02), .6, 0, ('noise', 60, .4, .003))
mat('lamp', (1, .84, .58), .3, emit=30)
flat = lambda x0, x1, y0, y1, z, m: pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], m, ROOT)
flat(-30, 30, -14, 2.9, 0, 'asphalt'); flat(-30, 30, 3.05, 9.2, .15, 'paving')
for i in range(-22, 22): box((i * .75 + .375, 2.98, .07), (.735, .16, .17), 'kerbyellow' if i % 2 else 'kerbdark', ROOT, .015)
for i in range(-7, 8): flat(i * 3.2 - .8, i * 3.2 + .8, -2.45, -2.31, .003, 'line')
flat(-30, 30, 2.42, 2.52, .003, 'line')
def spot(loc, power, size=2.5):
    d = bpy.data.lights.new('s', 'SPOT'); d.energy = power; d.spot_size = size; d.spot_blend = .8; d.shadow_soft_size = .12; d.color = (1, .8, .54)
    o = bpy.data.objects.new('s', d); col.objects.link(o); o.location = loc
for x in (-14, -4.7, 4.7, 14):
    cyl((x, 7.6, .3), .085, .4, 'z', 'black', ROOT); tube([(x, 7.6, .15), (x, 7.6, 2.98), (x, 6.8, 3.14)], .042, 'black', ROOT, .35)
    box((x, 6.6, 3.12), (.17, .5, .07), 'black', ROOT, .02); box((x, 6.58, 3.075), (.13, .4, .03), 'lamp', ROOT, .01); spot((x, 6.58, 3.02), 420, 2.7)
for x in (-8, 0, 8): spot((x, -6.5, 5.5), 850)
for x in (-9, -3, 3, 9): spot((x, 1.2, 5.6), 420)  # more lamps out of the picture

w = bpy.data.worlds.new('w'); scene.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; bg = next(n for n in N if n.type == 'BACKGROUND')
env = N.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(A.hdri); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, pi)
L.new(tc.outputs['Generated'], mp.inputs[0]); L.new(mp.outputs[0], env.inputs[0]); L.new(env.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .4
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); col.objects.link(cam); scene.camera = cam
el, d = .09, 7.4 * 1.16; t = Vector((0, 0, .86)); cam.location = t + Vector((0, -d * math.cos(el), d * math.sin(el))); cam.rotation_euler = (t - cam.location).to_track_quat('-Z', 'Y').to_euler()
r = scene.render; r.engine = 'CYCLES'; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.resolution_percentage = 100
c = scene.cycles; c.device = 'CPU'; c.samples = A.spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; c.sample_clamp_indirect = 3; c.caustics_reflective = False
scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Punchy'; scene.view_settings.exposure = .25
os.makedirs(A.out, exist_ok=True)
for name, W, (x0, x1, y0, y1) in (('road', 1920, (-.9, .9, -.62, .62)), ('road-p', 900, (-.6, .6, -.8, 1.5))):  # same boxes as places.mjs
    u = x1 - x0; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36 * u; cam.data.lens = 78; cam.data.shift_y = -(y0 + y1) / 2 / u
    r.resolution_x, r.resolution_y = W, round(W * (y1 - y0) / u); r.filepath = os.path.join(A.out, name + '.png'); bpy.ops.render.render(write_still=True)
print('DONE')