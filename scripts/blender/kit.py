"""Shared materials, mesh helpers and wheel for the Ambika render scripts."""
import bpy, bmesh, math, os, sys, argparse
from mathutils import Vector, Matrix

ap = argparse.ArgumentParser()
ap.add_argument('--shots', default='hero')
ap.add_argument('--out', default='//')
ap.add_argument('--hdri', required=True)
ap.add_argument('--w', type=int, default=960)
ap.add_argument('--spp', type=int, default=48)
ap.add_argument('--threads', type=int, default=0)
ap.add_argument('--paint', default='orange')
ap.add_argument('--cargo', action='store_true')
ap.add_argument('--load', action='store_true', help='open goods tray instead of the passenger body')
ap.add_argument('--word', default='AMBIKA')
ap.add_argument('--prefix', default='')
ap.add_argument('--wheels', type=int, default=0, help='render only the wheel areas, at this many spin angles')
ap.add_argument('--night', action='store_true', help='street lamp light and headlamp on, for the dealership road')
A = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
col = scene.collection
pi = math.pi

# ------------------------------------------------------------------ materials
MATS = {}

def mat(name, color, rough=.5, metal=0., bump=None, coat=0., alpha=None, emit=0., trans=0., spec=None, ghost=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = .04
    b.inputs['Transmission Weight'].default_value = trans
    if spec is not None: b.inputs['Specular IOR Level'].default_value = spec
    if emit:
        b.inputs['Emission Color'].default_value = (*color, 1)
        b.inputs['Emission Strength'].default_value = emit
    if bump:
        kind, scale, strength, dist = bump
        tc = N.new('ShaderNodeTexCoord')
        t = N.new('ShaderNodeTexVoronoi' if kind == 'cell' else 'ShaderNodeTexNoise')
        t.inputs['Scale'].default_value = scale
        L.new(tc.outputs['Object'], t.inputs['Vector'])
        bp = N.new('ShaderNodeBump')
        bp.inputs['Strength'].default_value = strength
        bp.inputs['Distance'].default_value = dist
        L.new(t.outputs[0], bp.inputs['Height'])
        L.new(bp.outputs[0], b.inputs['Normal'])
        # slight roughness break-up so surfaces do not look like plastic
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 9; n.inputs['Detail'].default_value = 6
        L.new(tc.outputs['Object'], n.inputs['Vector'])
        r = N.new('ShaderNodeMapRange')
        r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7
        r.inputs['To Min'].default_value = rough * .8; r.inputs['To Max'].default_value = min(1, rough * 1.25)
        L.new(n.outputs[0], r.inputs['Value']); L.new(r.outputs[0], b.inputs['Roughness'])
    if alpha == 'perf':      # punched sheet: round holes on a 12 mm grid
        tc = N.new('ShaderNodeTexCoord')
        v = N.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; v.inputs['Scale'].default_value = 1 / .017
        L.new(tc.outputs['Object'], v.inputs[0])
        f = N.new('ShaderNodeVectorMath'); f.operation = 'FRACTION'; L.new(v.outputs[0], f.inputs[0])
        s = N.new('ShaderNodeVectorMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = (.5, .5, .5); L.new(f.outputs[0], s.inputs[0])
        k = N.new('ShaderNodeVectorMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = (1, 0, 1); L.new(s.outputs[0], k.inputs[0])
        ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(k.outputs[0], ln.inputs[0])
        g = N.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .32; L.new(ln.outputs['Value'], g.inputs[0])
        L.new(g.outputs[0], b.inputs['Alpha'])
    if ghost:
        tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); mx.name = 'GHOST'
        mx.inputs[0].default_value = 0
        L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    MATS[name] = m
    return m

PAINTS = {'orange': (.62, .085, .008), 'pink': (.62, .012, .19), 'blue': (.012, .09, .36), 'green': (.02, .2, .05), 'red': (.5, .008, .008), 'white': (.72, .73, .72), 'grey': (.045, .05, .058), 'purple': (.045, .014, .2), 'yellow': (1, .72, .004), 'sky': (.003, .2, .55), 'silver': (.2, .205, .21), 'jet': (.011, .011, .012)}
P = PAINTS[A.paint]
for nm, gh in (('paint', False), ('paintside', True)):
    mat(nm, P, .3, .35, ('noise', 900, .04, .0004), coat=1, ghost=gh)
mat('boxpaint', PAINTS['blue'], .3, .35, ('noise', 900, .04, .0004), coat=1)
mat('paintdark', tuple(c * .45 for c in P), .42, .2, ('noise', 500, .08, .0005), coat=.4)
mat('black', (.012, .012, .013), .34, .0, ('noise', 700, .12, .0006), coat=.35)
mat('blackperf', (.012, .012, .013), .4, .0, alpha='perf')
mat('plastic', (.02, .02, .021), .55, 0, ('noise', 600, .25, .0008))
mat('mat', (.025, .025, .026), .8, 0, ('cell', 120, .5, .002))
mat('rexine', (.017, .016, .017), .36, 0, ('cell', 420, .35, .0012))
mat('pattern', (.3, .02, .05), .42, 0, ('cell', 420, .3, .001))
mat('piping', (.75, .5, .02), .45)
mat('rubber', (.017, .017, .018), .82, 0, ('noise', 160, .25, .001))
mat('chrome', (.86, .87, .88), .07, 1)
mat('steel', (.42, .43, .45), .32, 1, ('noise', 260, .15, .0006))
mat('alu', (.45, .46, .48), .42, 1, ('noise', 420, .5, .0012))
mat('copper', (.7, .28, .12), .3, 1)
mat('yellow', (.012, .012, .013) if A.paint == 'yellow' else (.86, .6, .008), .38, 0, coat=.5)
mat('orange', (.8, .2, .01), .4, 0, coat=.5)
mat('lining', (.62, .62, .6), .75, 0, ('noise', 60, .4, .004))
mat('vinyl', (.33, .345, .36), .3, 0, ('noise', 45, .6, .006))
mat('glass', (.96, .98, .98), .015, 0, trans=1)
mat('lens', (.95, .97, 1), .03, 0, ('cell', 70, .3, .003), trans=1)
mat('amber', (1, .28, .01), .12, 0, ('cell', 160, .3, .002), trans=.55, emit=.25)
mat('red', (.75, .01, .01), .14, 0, ('cell', 160, .3, .002), trans=.4, emit=.2)
mat('extred', (.65, .015, .012), .22, 0, coat=1)
mat('plate', (.006, .22, .09), .35, 0, coat=.5)
mat('white', (.8, .8, .79), .4)
mat('silver', (.75, .76, .78), .22, 1)
mat('case', (.035, .036, .04), .42, 0, ('noise', 350, .25, .0008))
mat('casetop', (.55, .03, .025), .36, 0, ('noise', 350, .15, .0006))
mat('bulb', (1, .93, .78), .3, emit=1.5)

def diamonds():
    """Multi-colour diamond upholstery like the photographed seats."""
    m = MATS['pattern']; N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (pi / 4, 0, 0)
    L.new(tc.outputs['Object'], mp.inputs[0])
    sn = N.new('ShaderNodeVectorMath'); sn.operation = 'SNAP'; sn.inputs[1].default_value = (10, .062, .062)
    L.new(mp.outputs[0], sn.inputs[0])
    wn = N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '3D'; L.new(sn.outputs[0], wn.inputs[0])
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
    cs = [(0, (.02, .018, .02)), (.3, (.3, .012, .06)), (.52, (.5, .06, .12)), (.72, (.62, .3, .02)), (.88, (.09, .02, .06))]
    e = r.color_ramp.elements
    while len(e) < len(cs): e.new(.5)
    for el, (p, c) in zip(e, cs): el.position = p; el.color = (*c, 1)
    L.new(wn.outputs['Value'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
diamonds()

def clear_glass():
    """Thin sheet: see-through plus sharp reflections. Noise-free, unlike refraction."""
    m = MATS['glass']; N, L = m.node_tree.nodes, m.node_tree.links
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.88, .92, .92, 1)
    gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .02
    lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5
    pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 4; L.new(lw.outputs['Facing'], pw.inputs[0])
    fr = N.new('ShaderNodeMath'); fr.operation = 'MULTIPLY_ADD'; fr.inputs[1].default_value = .3; fr.inputs[2].default_value = .02; L.new(pw.outputs[0], fr.inputs[0])
    mx = N.new('ShaderNodeMixShader')
    L.new(fr.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
clear_glass()

# ------------------------------------------------------------------ parts and mesh helpers
ROOT = bpy.data.objects.new('root', None); col.objects.link(ROOT)
PARTS = {}
for n in ('roof', 'body', 'seats', 'battery', 'motor', 'chassis', 'front', 'rear'):
    e = bpy.data.objects.new(n, None); col.objects.link(e); e.parent = ROOT; PARTS[n] = e
WHEELS = []

def add(me, material, part, bevel=0, seg=3, angle=35, solid=0):
    me.materials.append(MATS[material])
    me.shade_smooth()
    me.set_sharp_from_angle(angle=math.radians(angle))
    o = bpy.data.objects.new(me.name, me)
    col.objects.link(o)
    o.parent = PARTS[part] if isinstance(part, str) else part
    if solid:
        s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = solid; s.offset = -1
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'
        b.angle_limit = math.radians(30); b.harden_normals = True
    return o

def pydata(v, f, material, part, **k):
    me = bpy.data.meshes.new(material); me.from_pydata([tuple(p) for p in v], [], f)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return add(me, material, part, **k)

def box(c, s, material, part, bevel=.006, rot=(0, 0, 0), seg=3):
    R = Matrix.Rotation(rot[2], 3, 'Z') @ Matrix.Rotation(rot[1], 3, 'Y') @ Matrix.Rotation(rot[0], 3, 'X')
    v = [Vector(c) + R @ Vector((x * s[0] / 2, y * s[1] / 2, z * s[2] / 2)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return pydata(v, f, material, part, bevel=min(bevel, min(s) / 2.05), seg=seg)

def plate(pts, y, t, material, part, bevel=.003):
    """XZ outline extruded by t across Y, centred on y."""
    n = len(pts)
    v = [(x, y - t / 2, z) for x, z in pts] + [(x, y + t / 2, z) for x, z in pts]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return pydata(v, f, material, part, bevel=bevel)

def fillet(pts, r):
    pts = [Vector(p) for p in pts]
    if r <= 0 or len(pts) < 3: return pts
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        d1, d2 = (a - b), (c - b)
        k = min(r, d1.length * .48, d2.length * .48)
        p, q = b + d1.normalized() * k, b + d2.normalized() * k
        out += [p.lerp(b, t).lerp(b.lerp(q, t), t) for t in [i / 7 for i in range(8)]]
    return out + [pts[-1]]

def tube(pts, r, material, part, bend=.05, smooth=False, res=5):
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True
    if smooth:
        sp = cu.splines.new('NURBS'); q = [Vector(p) for p in pts]; sp.points.add(len(q) - 1)
        sp.use_endpoint_u = True; sp.order_u = 4; sp.resolution_u = 8
    else:
        q = fillet(pts, bend); sp = cu.splines.new('POLY'); sp.points.add(len(q) - 1)
    for p, c in zip(sp.points, q): p.co = (*c, 1)
    sp.use_smooth = True
    cu.materials.append(MATS[material])
    o = bpy.data.objects.new('tube', cu); col.objects.link(o)
    o.parent = PARTS[part] if isinstance(part, str) else part
    return o

def lathe(profile, c, axis, material, part, n=56, angle=30, closed=False):
    """profile: (radius, along-axis) pairs."""
    ax = {'x': (Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))),
          'y': (Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0))),
          'z': (Vector((0, 0, 1)), Vector((1, 0, 0)), Vector((0, 1, 0)))}[axis]
    v, f, m = [], [], len(profile)
    for i in range(n):
        a = 2 * pi * i / n
        d = ax[1] * math.cos(a) + ax[2] * math.sin(a)
        v += [Vector(c) + d * max(r, 1e-4) + ax[0] * h for r, h in profile]
    for i in range(n):
        j = (i + 1) % n
        for k in range(m if closed else m - 1):
            l = (k + 1) % m
            f.append((i * m + k, i * m + l, j * m + l, j * m + k))
    return pydata(v, f, material, part, angle=angle)

def cyl(c, r, h, axis, material, part, n=40, e=.004):
    e = min(e, r * .4, h * .3)
    return lathe([(0, -h / 2), (r - e, -h / 2), (r, -h / 2 + e), (r, h / 2 - e), (r - e, h / 2), (0, h / 2)], c, axis, material, part, n)

def grid(fn, nu, nv, material, part, solid=0, bevel=0, angle=50):
    v = [fn(i / nu, j / nv) for i in range(nu + 1) for j in range(nv + 1)]
    w = nv + 1
    f = [(i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1) for i in range(nu) for j in range(nv)]
    return pydata(v, f, material, part, solid=solid, bevel=bevel, angle=angle)

def strokes(lines, w, t, place, material, part):
    """Flat lettering from polylines. place(u, v, depth) -> 3D point."""
    v, f = [], []
    for ln in lines:
        P2 = [Vector((*p, 0)) for p in ln]
        closed = P2[0] == P2[-1]
        if closed: P2 = P2[:-1]
        n = len(P2); L_, R_ = [], []
        for i, p in enumerate(P2):
            a = P2[i - 1] if (i or closed) else None
            b = P2[(i + 1) % n] if (i < n - 1 or closed) else None
            d1 = (p - a).normalized() if a else (b - p).normalized()
            d2 = (b - p).normalized() if b else d1
            n1, n2 = Vector((-d1.y, d1.x, 0)), Vector((-d2.y, d2.x, 0))
            mi = (n1 + n2).normalized()
            k = w / 2 / max(.45, mi.dot(n1))
            L_.append(p + mi * k); R_.append(p - mi * k)
        for i in range(n if closed else n - 1):
            j = (i + 1) % n; s = len(v)
            q = [L_[i], L_[j], R_[j], R_[i]]
            v += [place(p.x, p.y, 0) for p in q] + [place(p.x, p.y, t) for p in q]
            f += [(s, s + 1, s + 2, s + 3), (s + 4, s + 7, s + 6, s + 5)] + [(s + a, s + (a + 1) % 4, s + 4 + (a + 1) % 4, s + 4 + a) for a in range(4)]
    return pydata(v, f, material, part)

GLYPH = {
    'A': [[(0, 0), (.42, 1), (.62, 1), (.86, 0)]],
    'M': [[(0, 0), (.12, 1), (.5, .3), (.88, 1), (1, 0)]],
    'B': [[(0, 1), (.58, 1), (.74, .86), (.74, .66), (.56, .5), (.74, .34), (.74, .14), (.58, 0), (0, 0)], [(.2, .5), (.56, .5)]],
    'I': [[(.05, 0), (.05, 1)]],
    'R': [[(0, 0), (0, 1), (.58, 1), (.74, .86), (.74, .6), (.58, .46), (0, .46)], [(.36, .46), (.76, 0)]],
    'F': [[(0, 0), (0, 1), (.66, 1)], [(0, .5), (.54, .5)]],
    'E': [[(.66, 1), (0, 1), (0, 0), (.66, 0)], [(0, .5), (.56, .5)]],
    'L': [[(0, 1), (0, 0), (.62, 0)]],
    'K': [[(0, 0), (0, 1)], [(.72, 1), (.12, .5), (.76, 0)]],
}
def wordmark(h, place, material, part, t=.002):
    x, lines = 0, []
    for ch in A.word:
        g = GLYPH[ch]
        lines += [[((x + u) * h + v_ * h * .18, v_ * h) for u, v_ in ln] for ln in g]
        x += max(p[0] for ln in g for p in ln) + .34
    W = (x - .34) * h
    return strokes([[(u - W / 2, v_ - h / 2) for u, v_ in ln] for ln in lines], h * .17, t, place, material, part)

def emblem(r, place, material, part, t=.002, w=.085):
    oc = [(r * math.cos(pi / 8 + i * pi / 4), r * math.sin(pi / 8 + i * pi / 4)) for i in range(8)]
    k = r * .62
    ln = [oc + [oc[0]],
          [(-k * .95, -k * .7), (-k * .95, k * .45), (-k * .5, k * .95), (-k * .1, k * .95), (-k * .1, -k)], [(-k * .95, 0), (-k * .1, 0)],
          [(k * .85, k * .7), (k * .55, k * .95), (k * .14, k * .95), (k * .14, -k), (k * .55, -k), (k * .85, -k * .75)], [(k * .14, 0), (k * .85, 0)]]
    return strokes(ln, r * w * 2, t, place, material, part)

sides = (-1, 1)
lerp = lambda a, b, t: a + (b - a) * t
def interp(tab, x):
    if x <= tab[0][0]: return tab[0][1]
    for (a, b), (c, d) in zip(tab, tab[1:]):
        if x <= c:
            t = (x - a) / (c - a); return lerp(b, d, t)
    return tab[-1][1]
def smooth(a, b, x):
    t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
LOAD = A.load
CARGO = A.cargo or LOAD

# ------------------------------------------------------------------ wheels
def wheel(c, part, accent, w=.098, R=.235):
    e = bpy.data.objects.new('wheel', None); col.objects.link(e); e.parent = PARTS[part]; e.location = c; WHEELS.append(e)
    h = w / 2
    o = (0, 0, 0)
    lathe([(.150, -h * .72), (.166, -h * .92), (.19, -h), (.212, -h * .95), (.2265, -h * .74), (.231, -h * .4), (.232, 0), (.231, h * .4), (.2265, h * .74),
           (.212, h * .95), (.19, h), (.166, h * .92), (.150, h * .72)], o, 'y', 'rubber', e, 96, 60)
    for s in sides:  # moulded sidewall rings
        for r in (.178, .204): lathe([(r - .002, s * h * .96), (r, s * h * 1.03), (r + .002, s * h * .97)], o, 'y', 'rubber', e, 72)
    v, f = [], []
    def block(a, y, da, dy, sk, r0=.226, r1=.2375):
        s = len(v)
        for r in (r0, r1):
            for (i, j) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                aa = a + i * da + j * sk; yy = y + j * dy
                rr = r - (abs(yy) / h) ** 2 * .008
                v.append((rr * math.cos(aa), yy, rr * math.sin(aa)))
        f.extend([(s, s + 1, s + 2, s + 3), (s + 4, s + 7, s + 6, s + 5)] + [(s + q, s + (q + 1) % 4, s + 4 + (q + 1) % 4, s + 4 + q) for q in range(4)])
    n = 44
    for i in range(n):
        a = 2 * pi * i / n
        block(a, 0, .058, .0085, .03 if i % 2 else -.03)
        block(a + .05, .0225, .052, .0085, .04); block(a + .05, -.0225, .052, .0085, -.04)
        block(a, .041, .047, .006, .02); block(a, -.041, .047, .006, -.02)
    pydata(v, f, 'rubber', e, bevel=.0012, seg=1)
    # rim barrel and lips
    lathe([(.128, -h * .6), (.146, -h * .74), (.155, -h * .82), (.153, -h * .7), (.138, -h * .5), (.132, 0), (.138, h * .5), (.153, h * .7), (.155, h * .82), (.146, h * .74), (.128, h * .6), (.124, 0)], o, 'y', 'black', e, 72, 40, True)
    for s in sides:
        lathe([(.1475, s * h * .765), (.1515, s * h * .835), (.1555, s * h * .815)], o, 'y', 'alu', e, 72)
    cyl(o, .1, w * .52, 'y', 'steel', e)      # drum
    cyl(o, .036, w * 1.02, 'y', 'black', e)
    for s in sides:
        cyl((0, s * h * 1.04, 0), .021, .008, 'y', 'alu', e)
        for i in range(5):
            a = 2 * pi * i / 5
            ca, sa = math.cos(a), math.sin(a)
            tr = lambda r, q: (r * ca - q * sa, r * sa + q * ca)
            for q in sides:
                pts = [tr(.03, q * .004), tr(.03, q * .022), tr(.08, q * .021), tr(.142, q * .035), tr(.142, q * .017), tr(.08, q * .006)]
                if q < 0: pts = pts[::-1]
                plate(pts, s * h * .66, .016, 'black', e, .003)
                ac = [tr(.092, q * .0095), tr(.092, q * .019), tr(.138, q * .031), tr(.138, q * .021)]
                if q < 0: ac = ac[::-1]
                plate(ac, s * (h * .66 + .009), .002, accent, e, .0005)
            cyl((.026 * math.cos(a + .6), s * h * 1.0, .026 * math.sin(a + .6)), .0045, .012, 'y', 'chrome', e, 6)
    return e

