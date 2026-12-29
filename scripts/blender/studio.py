"""Lighting, camera, poses and render loop. Run after a vehicle is built."""
# ------------------------------------------------------------------ studio
w = bpy.data.worlds.new('w'); scene.world = w; w.use_nodes = True
N, L = w.node_tree.nodes, w.node_tree.links
bg = next(n for n in N if n.type == 'BACKGROUND')
env = N.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(A.hdri)
tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, 2.2)
L.new(tc.outputs['Generated'], mp.inputs[0]); L.new(mp.outputs[0], env.inputs[0]); L.new(env.outputs[0], bg.inputs[0])
bg.inputs[1].default_value = .55
def light(loc, target, size, power, color=(1, 1, 1)):
    d = bpy.data.lights.new('l', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = size; d.energy = power; d.color = color
    o = bpy.data.objects.new('l', d); col.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
if A.night:  # warm lamps behind and above, weak cool sky from the camera side
    bg.inputs[1].default_value = .035
    light((-2.4, 3.2, 4), (0, 0, .7), (.7, .7), 210, (1, .72, .38))
    light((3, 3, 4), (0, 0, .7), (.7, .7), 170, (1, .74, .42))
    light((.5, -3.6, 4.6), (0, 0, .7), (1.6, .8), 85, (1, .8, .52))
    light((-1, -6, 2), (0, 0, .8), (6, 2), 32, (.55, .7, 1))
    for m_, e_ in (('bulb', 60), ('lens', .6), ('red', 2.5)):
        b_ = next(n for n in MATS[m_].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b_.inputs['Emission Strength'].default_value = e_
        if m_ == 'lens': b_.inputs['Emission Color'].default_value = (1, .9, .7, 1)
else:
    light((-1.5, -2.6, 5.2), (0, 0, .8), (4.5, 2.2), 170)
    light((-5, -3.2, 2.2), (0, 0, .9), (1.1, 3.2), 150, (1, .97, .93))
    light((4.6, 2.6, 2.6), (0, 0, 1), (1.2, 3.4), 210, (.92, .96, 1))
bpy.ops.mesh.primitive_plane_add(size=30); fl = bpy.context.object; fl.is_shadow_catcher = True
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); col.objects.link(cam); scene.camera = cam
cam.data.lens = 78

r = scene.render
r.engine = 'CYCLES'
r.resolution_x, r.resolution_y, r.resolution_percentage = A.w, A.w * 3 // 4, 100
r.film_transparent = True
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
r.use_persistent_data = True
if A.threads: r.threads_mode = 'FIXED'; r.threads = A.threads
c = scene.cycles
c.device = 'CPU'; c.samples = A.spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.adaptive_min_samples = A.spp // 2
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
c.max_bounces = 7; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 5; c.transparent_max_bounces = 10
c.film_transparent_glass = True; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Punchy'
scene.view_settings.exposure = .25

# ------------------------------------------------------------------ poses: must match lib/story.ts order
K = ('ry', 'el', 'dist', 'cz', 'roof', 'body', 'seats', 'battery', 'motor', 'ghost', 'cx')
POSES = {
    'hero':    (-2.42, .13, 7.4, .86, 0, 0, 0, 0, 0, 0, 0),
    'motor':   (-3.98, .11, 7.5, .82, 0, 0, 0, 0, 1, 0, 0),
    'battery': (-5.85, .20, 7.2, .84, 0, 0, 0, 1, 0, 1, 0),
    'chassis': (-6.95, .16, 11.2, 1.62, 1.55, .62, 1.12, .28, 0, 0, 0),
    'cabin':   (-5.93, .36, 8.6, 1.1, .75, 0, 0, 0, 0, 0, 0),
    'ready':   (-7.42, .10, 7.2, .86, 0, 0, 0, 0, 0, 0, 0),
    'scooter': (-2.5, .12, 5.0, .62, 0, 0, 0, 0, 0, 0, 0),
    'drive':   (-6.45, .09, 7.4, .86, 0, 0, 0, 0, 0, 0, 0),
}
ORDER = ['hero', 'motor', 'battery', 'chassis', 'cabin', 'ready']

def pose(p, roll=0):
    p = dict(zip(K, p))
    ROOT.rotation_euler = (0, 0, p['ry'])
    for n in ('roof', 'body', 'seats'): PARTS[n].location.z = p[n]
    b = p['battery']; PARTS['battery'].location = (0, -.72 * b, .28 * max(0, p['body'] - .3))
    if p['body'] > 0: PARTS['battery'].location.z = p['body'] * .28
    PARTS['motor'].location = (-.78 * p['motor'], 0, .03 * p['motor'])
    MATS['paintside'].node_tree.nodes['GHOST'].inputs[0].default_value = smooth(0, .45, p['ghost'])
    for w_ in WHEELS: w_.rotation_euler = (0, roll, 0)
    t = Vector((0, 0, p['cz'])); d = p['dist'] * 1.16
    cam.location = t + Vector((0, -d * math.cos(p['el']), d * math.sin(p['el'])))
    cam.rotation_euler = (t - cam.location).to_track_quat('-Z', 'Y').to_euler()

def render(name):
    f = os.path.join(A.out, A.prefix + name + '.png')
    if os.path.exists(f): return
    r.filepath = f; bpy.ops.render.render(write_still=True)

def wheel_boxes():
    """Pixel boxes (left, top, width, height) around the wheels, on a 16 px grid; overlapping ones are merged."""
    from bpy_extras.object_utils import world_to_camera_view as project
    bpy.context.view_layer.update()
    W, H, out = r.resolution_x, r.resolution_y, []
    for w_ in WHEELS:
        m = w_.matrix_world.to_translation(); q = ROOT.matrix_world.to_quaternion()
        ps = [project(scene, cam, m + q @ Vector((.25 * math.cos(a * pi / 12), y, .25 * math.sin(a * pi / 12)))) for a in range(24) for y in (-.06, .06)]
        x0, x1 = min(p.x for p in ps) * W, max(p.x for p in ps) * W; y0, y1 = (1 - max(p.y for p in ps)) * H, (1 - min(p.y for p in ps)) * H
        out.append([int(x0 // 16 * 16), int(y0 // 16 * 16), int(-(-x1 // 16) * 16), int(-(-y1 // 16) * 16)])
    i = 0
    while i < len(out):
        j = next((j for j in range(i + 1, len(out)) if out[i][0] < out[j][2] and out[j][0] < out[i][2] and out[i][1] < out[j][3] and out[j][1] < out[i][3]), None)
        if j is None: i += 1; continue
        a, b = out[i], out.pop(j); out[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]; i = 0
    return [[max(0, a), max(0, b), min(W, c_) - max(0, a), min(H, d) - max(0, b)] for a, b, c_, d in out]

SPIN = 2 * pi / 30       # wheel turn per sequence frame: a sixth of the five-spoke pattern
def shot(name, p, roll):
    """The whole picture, or with --wheels only the wheel areas at N angles over one spoke gap (joined in images.mjs)."""
    if not A.wheels: pose(p, roll); render(name); return
    import json
    pose(p, roll); boxes = wheel_boxes(); W, H = r.resolution_x, r.resolution_y
    json.dump(boxes, open(os.path.join(A.out, A.prefix + name + '.json'), 'w'))
    r.use_border = True; r.use_crop_to_border = False
    for n in range(A.wheels):
        pose(p, roll + 2 * pi / 5 * n / A.wheels)
        for k, (x, y, w_, h) in enumerate(boxes):
            r.border_min_x, r.border_max_x = max(0, x - 4) / W, min(W, x + w_ + 4) / W
            r.border_min_y, r.border_max_y = max(0, H - y - h - 4) / H, min(H, H - y + 4) / H
            render(f'{name}-p{n}-{k}')

# Close-ups for the product pages: point looked at, camera offset from it, in vehicle coordinates
NEAR = {
    'front': ((.95, 0, .86), (2.5, -1.35, .3)), 'cabin': ((-.62, 0, .98), (1.0, -3.3, .75)), 'dash': ((.72, 0, 1.0), (-.95, -1.75, .42)), 'rear': ((-1.3, 0, .82), (-2.8, -1.5, .55)),
    'body': ((-.72, 0, .95), (-1.9, -3.2, 1.35)),
    'lamp': ((.4, 0, .98), (1.75, -1.0, .2)), 'seat': ((-.45, 0, .7), (.5, -2.2, .8)), 'deck': ((.2, 0, .52), (.75, -2.1, .75)), 'hub': ((-.66, 0, .36), (-.75, -1.45, .28)),
}
def near(name):
    pose(POSES['hero']); ROOT.rotation_euler = (0, 0, 0); t, o_ = (Vector(q) for q in NEAR[name])
    cam.location = t + o_; cam.rotation_euler = (t - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = o_.length - .35; cam.data.dof.aperture_fstop = 5.6
    render('near-' + name); cam.data.dof.use_dof = False
def part(name, turn=0, step=1):
    """Close-up of one part on its own, for the battery EV section of the home page."""
    ROOT.rotation_euler = (0, 0, 0)
    if name == 'plug':  # three-pin plug with its lead
        PARTS['plug'] = e = bpy.data.objects.new('plug', None); col.objects.link(e); e.parent = ROOT
        box((0, 0, .032), (.052, .056, .05), 'plastic', 'plug', .012, seg=5); box((.029, 0, .032), (.008, .05, .046), 'black', 'plug', .003)
        for i in range(5): box((-.012 + i * .007, 0, .058), (.003, .04, .003), 'black', 'plug', .001)
        cyl((.044, 0, .044), .0042, .03, 'x', 'steel', 'plug', 32)
        for q in sides: cyl((.041, q * .0125, .022), .0034, .024, 'x', 'steel', 'plug', 32)
        for i in range(5): cyl((-.031 - i * .006, 0, .028), .0085 - i * .0007, .004, 'x', 'black', 'plug', 24)
        tube([(-.024, 0, .028), (-.07, 0, .026), (-.11, .015, .006), (-.13, .06, .005), (-.06, .1, .005), (.03, .085, .005), (.1, .12, .005), (.2, .2, .005)], .0046, 'plastic', 'plug', smooth=True)
    keep = 'front' if name == 'wheel' else name
    for n, e in PARTS.items():
        for o in e.children_recursive: o.hide_render = n != keep
    if name == 'wheel':  # the front wheel only
        for o in PARTS['front'].children_recursive: o.hide_render = o.parent is not WHEELS[2]
    c_, d, az, el = {'battery': ((-1.13, 0, .6), 2.6, -.62, .42), 'motor': ((-.95, .03, .25), 1.75, 2.55, .32), 'wheel': ((1.04, 0, .235), 1.75, -.55, .14), 'plug': ((0, .02, .024), .56, .75, .5)}[name]
    fl.location.z = {'battery': .48, 'motor': .11, 'wheel': 0, 'plug': 0}[name]
    if name == 'plug': cam.data.clip_start = .01
    t = Vector(c_); cam.location = t + Vector((d * math.sin(az) * math.cos(el), -d * math.cos(az) * math.cos(el), d * math.sin(el)))
    cam.rotation_euler = (t - cam.location).to_track_quat('-Z', 'Y').to_euler()
    if not turn: render('part-' + name); return
    # floating turntable: square pictures, no floor, the part turns under fixed lights
    from mathutils import Matrix
    near_ = {'battery': .72, 'motor': .7, 'wheel': .76, 'plug': 1.2}[name]
    cam.location = t + (cam.location - t) * near_; r.resolution_y = A.w; fl.hide_render = True
    for i in range(0, turn, step):
        ROOT.matrix_world = Matrix.Translation(t) @ Matrix.Rotation(2 * pi * i / turn, 4, 'Z') @ Matrix.Translation(-t)
        if name == 'wheel': WHEELS[2].rotation_euler = (0, 2 * pi * i / turn, 0)
        render(f'{name}-{i:02d}')

os.makedirs(A.out, exist_ok=True)
STEPS = 28  # frames per transition
for s in A.shots.split(','):
    if s.startswith('seq:'):
        a, b, st = map(int, s.split(':')[1:])
        for i in range(a, b, st):
            k = min(i // STEPS, len(ORDER) - 2); t = i / STEPS - k
            shot(f'f{i:03d}', [lerp(x, y, t) for x, y in zip(POSES[ORDER[k]], POSES[ORDER[k + 1]])], i * SPIN)
    elif s.startswith('drive:'):
        n = int(s.split(':')[1])
        for i in range(n): pose(POSES['drive'], roll=2 * pi / 5 * i / n); render(f'd{i:02d}')
    elif s.startswith('part:'): part(s[5:])
    elif s.startswith('prop:'):  # prop:NAME:PICTURES[:STEP]
        exec(compile(open(os.path.join(_D, 'props.py'), encoding='utf-8').read(), 'props.py', 'exec')); q_ = s.split(':'); prop(q_[1], int(q_[2]), int(q_[3]) if len(q_) > 3 else 1)
    elif s.startswith('near:'): near(s[5:])
    elif s.startswith('spin:'):  # one full turn in N pictures, first one is the usual product view
        _, n, base = s.split(':'); p = list(POSES[base])
        for i in range(int(n)): pose([p[0] - 2 * pi * i / int(n)] + p[1:]); render(f's{i:02d}')
    else:
        # same wheel angle as the matching sequence frame, so stills and frames line up
        shot(s, POSES[s], ORDER.index(s) * STEPS * SPIN if s in ORDER else 0)
print('DONE')
