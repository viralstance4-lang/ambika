"""Realistic stand-alone parts and short actions for the light sections. Run through studio.py:
   rickshaw.py --shots prop:NAME:PICTURES[:STEP]      NAME is a key of PROPS at the end of this file
   loader needs --load --paint white, garbage needs --cargo --paint green."""
SMALL = {}
E = bpy.data.objects.new('prop', None); col.objects.link(E); PARTS['prop'] = E

def empty(parent=None, at=(0, 0, 0)):
    o = bpy.data.objects.new('e', None); col.objects.link(o); o.parent = parent or E; o.location = at; return o

def wmat(name, base, rough, metal=0, dust=(.23, .19, .14), amt=.35, bump=(300, .2, .0006), coat=0):
    """Used surface: patchy colour, and dust that settles on faces pointing up."""
    m = mat(name, base, rough, metal, ('noise', *bump), coat); N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 11; n1.inputs['Detail'].default_value = 9; n1.inputs['Roughness'].default_value = .68
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    r1 = N.new('ShaderNodeMapRange'); r1.inputs['From Min'].default_value = .42; r1.inputs['From Max'].default_value = .72; r1.inputs['To Max'].default_value = amt; L.new(n1.outputs[0], r1.inputs['Value'])
    g = N.new('ShaderNodeNewGeometry'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], sx.inputs[0])
    r2 = N.new('ShaderNodeMapRange'); r2.inputs['From Min'].default_value = -.2; r2.inputs['From Max'].default_value = 1; r2.inputs['To Min'].default_value = .3; L.new(sx.outputs['Z'], r2.inputs['Value'])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(r1.outputs[0], mu.inputs[0]); L.new(r2.outputs[0], mu.inputs[1])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*base, 1); mx.inputs[7].default_value = (*dust, 1)
    L.new(mu.outputs[0], mx.inputs[0]); L.new(mx.outputs[2], b.inputs['Base Color'])
    return m

wmat('tyre', (.02, .02, .021), .74, 0, (.17, .145, .115), .5, (210, .4, .001))
wmat('rim', (.012, .012, .013), .26, .1, amt=.16, coat=.6)
wmat('case2', (.018, .019, .021), .46, 0, amt=.3, bump=(520, .3, .0006))
wmat('lid2', (.42, .012, .012), .4, 0, amt=.28, bump=(520, .22, .0005))
wmat('cast', (.33, .335, .345), .5, 1, (.12, .1, .08), .5, (260, .55, .0012))
wmat('iron', (.075, .078, .083), .52, .6, amt=.45, bump=(230, .6, .0014), coat=.15)
wmat('mblack', (.016, .017, .019), .33, .25, amt=.25, bump=(420, .2, .0005), coat=.35)
wmat('lead', (.36, .36, .37), .42, 1, (.5, .5, .48), .4, (300, .5, .001))
wmat('wood', (.36, .2, .085), .68, 0, (.16, .08, .03), .8, (55, .5, .002))
wmat('card', (.42, .27, .145), .8, 0, (.3, .19, .1), .7, (90, .3, .001))
wmat('jute', (.45, .34, .19), .92, 0, (.28, .2, .1), .7, (260, .9, .003))
mat('tape', (.52, .36, .17), .3, 0, coat=.4)
mat('bag', (.008, .009, .01), .2, 0, ('noise', 14, 1, .02), coat=.3); mat('bag2', (.01, .05, .02), .22, 0, ('noise', 14, 1, .02), coat=.3)
mat('cblue', (.01, .1, .5), .4, 0, coat=.4); mat('cred', (.5, .012, .01), .4, 0, coat=.4); mat('cgreen', (.01, .24, .06), .4, 0, coat=.4); mat('cyel', (.8, .52, .01), .4, 0, coat=.4)
mat('gunmetal', (.18, .185, .195), .3, 1); mat('sheet', (.055, .06, .068), .42, .3, ('noise', 900, .3, .0005), coat=.2)
mat('greyplug', (.22, .225, .235), .5, 0, ('noise', 500, .2, .0005)); mat('glassblack', (.004, .004, .005), .05, 0, coat=1)

def picture(name, metal=0., rough=.35, emit=0.):
    if 'pic_' + name in MATS: return 'pic_' + name
    m = mat('pic_' + name, (1, 1, 1), rough, metal); N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(_D, 'labels', name + '.png'))
    L.new(t.outputs[0], b.inputs['Base Color'])
    if emit: L.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return 'pic_' + name

def label(material, o, u, v, parent):
    """Printed picture on a flat patch: o is its lower left corner, u and v its edges."""
    o, u, v = Vector(o), Vector(u), Vector(v)
    me = bpy.data.meshes.new('label'); me.from_pydata([tuple(o), tuple(o + u), tuple(o + u + v), tuple(o + v)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='uv')
    for i, c_ in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c_
    return add(me, material, parent)

def bolt(c, r, axis, parent, h=.006, washer=True):
    if washer: cyl(c, r * 1.7, .002, axis, 'steel', parent, 24, .0005)
    k = {'x': (h / 2, 0, 0), 'y': (0, h / 2, 0), 'z': (0, 0, h / 2)}[axis]
    for q in sides: cyl(tuple(a + q * b for a, b in zip(c, k)), r, h, axis, 'gunmetal', parent, 6, .0008)

# ------------------------------------------------------------------ parts
def battery_unit(at=(0, 0, 0)):
    """12 V lead acid battery, 0.5 x 0.19 x 0.25 m, standing on z = 0."""
    e = empty(None, at)
    box((0, 0, .1), (.488, .178, .196), 'case2', e, .008, seg=4)
    box((0, 0, .012), (.498, .188, .024), 'case2', e, .005); box((0, 0, .186), (.5, .19, .016), 'case2', e, .004)
    for s in sides:
        for i in range(7):
            for q in sides: box((q * (.139 + i * .0155), s * .0905, .1), (.005, .006, .148), 'case2', e, .002)
        box((0, s * .0897, .1), (.246, .003, .15), 'case2', e, .001)
        label(picture('battery'), (-s * -.115, s * .0915, .032), (-s * .23, 0, 0), (0, 0, .143), e) if s > 0 else label(picture('battery'), (-.115, -.0915, .032), (.23, 0, 0), (0, 0, .143), e)
        for i in range(4): box((s * .2455, -.06 + i * .04, .09), (.006, .005, .13), 'case2', e, .002)
        # moulded handle and grip
        box((s * .252, 0, .176), (.02, .11, .014), 'case2', e, .004)
        tube([(s * .252, -.045, .205), (s * .262, -.045, .262), (s * .262, .045, .262), (s * .252, .045, .205)], .0045, 'plastic', e, .02)
        cyl((s * .262, 0, .262), .0085, .062, 'y', 'plastic', e, 20)
    box((0, 0, .209), (.504, .194, .032), 'lid2', e, .007, seg=4)
    box((0, 0, .227), (.44, .074, .012), 'lid2', e, .005, seg=4)
    for i in range(6):
        x = (i - 2.5) * .07
        cyl((x, 0, .237), .0165, .012, 'z', 'cyel', e, 32, .002); cyl((x, 0, .2445), .0115, .004, 'z', 'cyel', e, 32, .001)
        box((x, 0, .2465), (.019, .0035, .003), 'case2', e, .0006)
    for q in sides:
        box((q * .208, -.066, .228), (.044, .042, .01), 'lid2', e, .003)
        lathe([(0, 0), (.013, 0), (.0115, .022), (.0105, .024), (0, .024)], (q * .208, -.066, .232), 'z', 'lead', e, 40)
        box((q * .208, -.066, .2335), (.03, .03, .003), 'cred' if q > 0 else 'case2', e, .001)
    return e

def cable(a, b, m_, h=.05):
    """Battery link with a pressed ring lug at both ends."""
    e = empty(); a, b = Vector(a), Vector(b); d = (b - a).normalized(); up = Vector((0, 0, h))
    for p, k in ((a, d), (b, -d)):
        cyl(tuple(p), .013, .0025, 'z', 'copper', e, 28, .0005); bolt((p.x, p.y, p.z + .001), .0075, 'z', e, .007, False)
        tube([p + k * .008, p + k * .034 + up * .12], .0058, 'copper', e, 0)
    tube([a + d * .026 + up * .08, a + d * .05 + up * .55, a.lerp(b, .35) + up, a.lerp(b, .65) + up, b - d * .05 + up * .55, b - d * .026 + up * .08], .0068, m_, e, smooth=True)
    return e

def motor_unit(parent=None):
    """Finned motor, axis along x, on its cradle; lowest point z = 0."""
    e = empty(parent); z = .118; y_ = lambda r, a: (r * math.cos(a), z + r * math.sin(a))
    lathe([(0, -.088), (.082, -.088), (.084, -.08), (.084, .08), (.082, .088), (0, .088)], (0, 0, z), 'x', 'mblack', e, 72)
    for i in range(34):
        a = 2 * pi * i / 34; yy, zz = y_(.0885, a)
        if abs(math.sin(a) - 1) < .1 or abs(math.cos(a) + 1) < .13: continue
        box((0, yy, zz), (.152, .017, .0042), 'mblack', e, .0014, (a, 0, 0), 2)
    for q in sides:  # cast end covers
        lathe([(0, .112), (.024, .112), (.03, .108), (.05, .105), (.074, .1), (.09, .092), (.0965, .084), (.0965, .074), (.085, .072)], (0, 0, z), 'x', 'cast', e, 80) if q > 0 else \
            lathe([(0, -.112), (.024, -.112), (.03, -.108), (.05, -.105), (.074, -.1), (.09, -.092), (.0965, -.084), (.0965, -.074), (.085, -.072)], (0, 0, z), 'x', 'cast', e, 80)
        for i in range(8):
            a = 2 * pi * (i + .5) / 8; yy, zz = y_(.06, a)
            box((q * .104, yy, zz), (.012, .034, .006), 'cast', e, .002, (a, 0, 0))
        for i in range(6):
            a = 2 * pi * i / 6 + .3; yy, zz = y_(.0855, a); bolt((q * .0965, yy, zz), .0052, 'x', e, .006)
    lathe([(0, .108), (.021, .108), (.021, .116), (.0125, .117), (.0125, .162), (.0105, .164), (0, .164)], (0, 0, z), 'x', 'gunmetal', e, 48)
    box((.143, 0, z + .0125), (.03, .0042, .004), 'steel', e, .0006)
    # plate pad towards the reader, terminal box on top
    box((0, -.0905, z), (.13, .014, .082), 'mblack', e, .003); label(picture('motor', .55, .3), (-.056, -.0982, z - .0335), (.112, 0, 0), (0, 0, .067), e)
    for q in sides:
        for r_ in sides: cyl((q * .0595, -.098, z + r_ * .035), .0028, .003, 'y', 'steel', e, 16, .0005)
    box((-.01, 0, z + .098), (.096, .074, .034), 'mblack', e, .005, seg=4); box((-.01, 0, z + .117), (.1, .078, .007), 'case2', e, .003)
    for q in sides:
        for r_ in sides: cyl((-.01 + q * .042, r_ * .031, z + .122), .0038, .003, 'z', 'steel', e, 20, .0006)
    for i, m_ in enumerate(('cyel', 'cgreen', 'cblue')):
        y0 = -.022 + i * .022
        cyl((-.062, y0, z + .1), .0095, .014, 'x', 'plastic', e, 6); cyl((-.072, y0, z + .1), .0078, .01, 'x', 'plastic', e, 24)
        tube([(-.07, y0, z + .1), (-.115, y0, z + .1), (-.158, y0 * 1.1, z + .07), (-.176, y0 * 1.3, z), (-.186, y0 * 1.6, .035), (-.215, y0 * 2, .012), (-.25, y0 * 2.4, .0085)], .006, m_, e, smooth=True)
        tube([(-.249, y0 * 2.4, .0085), (-.272, y0 * 2.6, .0085)], .0052, 'copper', e, 0); cyl((-.282, y0 * 2.68, .006), .0115, .003, 'z', 'copper', e, 28, .0005); cyl((-.282, y0 * 2.68, .0063), .005, .0034, 'z', 'case2', e, 20, .0003)
    for q in sides:  # cradle
        plate([(q * .055 - .006, .0), (q * .055 + .006, 0), (q * .055 + .006, .05), (q * .055 - .006, .05)], 0, .15, 'iron', e, .002)
    box((0, 0, .005), (.17, .2, .01), 'iron', e, .003)
    for q in sides:
        for r_ in sides: bolt((q * .07, r_ * .086, .01), .007, 'z', e, .006)
    return e

def used_wheel(e):
    """The vehicle's wheel with worn materials, sidewall ribs and a valve."""
    for o in e.children:
        n = o.data.materials[0].name if hasattr(o.data, 'materials') and o.data.materials else ''
        if n.startswith('rubber'): o.data.materials[0] = MATS['tyre']
        elif n.startswith('black'): o.data.materials[0] = MATS['rim']
        elif n == 'steel': o.data.materials[0] = MATS['iron']
    for s in sides:
        for i in range(120):
            a = 2 * pi * i / 120; ca, sa = math.cos(a), math.sin(a)
            if (i // 15) % 2: box((.191 * ca, s * .0484, .191 * sa), (.016, .0016, .0022), 'tyre', e, .0004, (0, -a, 0), 1)
    tube([(.128, -.02, .02), (.112, -.036, .018)], .004, 'plastic', e, 0); cyl((.108, -.04, .0175), .0042, .008, 'x', 'steel', e, 16)

def axle():
    """Rear axle: new housing, motor and gear case with the vehicle's own springs and wheels. Axle centre above the origin."""
    x, z = RW
    for w_ in WHEELS[:2]: used_wheel(w_)
    g = empty(); g.location = (-x, 0, 0)
    lathe([(0, -.17), (.034, -.17), (.036, -.14), (.05, -.115), (.082, -.085), (.105, -.045), (.112, -.012), (.124, -.011), (.124, .011), (.112, .012), (.105, .045), (.082, .085), (.05, .115), (.036, .14), (.034, .17), (0, .17)], (x, 0, z), 'y', 'iron', g, 80, 40)
    for i in range(12):
        a = 2 * pi * i / 12; bolt((x + .117 * math.cos(a), -.012, z + .117 * math.sin(a)), .0055, 'y', g, .006)
    for q in sides:
        cyl((x, q * .27, z), .03, .24, 'y', 'iron', g, 40); cyl((x, q * .37, z), .052, .02, 'y', 'iron', g, 40)
        for a in (0, pi / 2, pi, 3 * pi / 2): box((x + .062 * math.cos(a), q * .1, z + .062 * math.sin(a)), (.05, .08, .008), 'iron', g, .003, (0, -a, 0))
    cyl((x - .108, .03, z), .012, .014, 'x', 'steel', g, 6)
    m_ = motor_unit(g); m_.rotation_euler = (0, 0, pi / 2); m_.location = (x + .215, .05, z - .1)
    box((x + .12, -.075, z + .01), (.25, .06, .13), 'iron', g, .025, seg=5)
    for dx in (.02, .1, .19):
        for dz in sides: bolt((x + dx, -.107, z + .01 + dz * .048), .0055, 'y', g, .006)
    for w_ in WHEELS[:2]: w_.parent = g
    for o in list(PARTS['rear'].children):
        if o not in WHEELS: o.parent = g; o.hide_render = False
    return g

def rounded(w_, h_, r_, x=0, z=0):
    return [(x + sx * (w_ / 2 - r_) + r_ * math.cos(a), z + sz * (h_ / 2 - r_) + r_ * math.sin(a)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 3 * pi / 2)) for a in (a0 + pi / 2 * i / 8 for i in range(9))]

def phone():
    e = empty(); f_ = empty(e, (0, 0, .012)); f_.rotation_euler = (-.2, 0, 0)
    plate(rounded(.0755, .1585, .0125, 0, .083), 0, .0082, 'gunmetal', f_, .002); plate(rounded(.0725, .1555, .011, 0, .083), -.0040, .0012, 'glassblack', f_, .0004); plate(rounded(.0725, .1555, .011, 0, .083), .0040, .0012, 'sheet', f_, .0004)
    label(picture('phone', 0, .06, 1.15), (-.0345, -.00475, .0095), (.069, 0, 0), (0, 0, .147), f_)
    plate(rounded(.031, .04, .007, .0165, .134), .0052, .003, 'gunmetal', f_, .0008)
    for dx, dz in ((.009, .143), (.009, .126), (.024, .1345)): cyl((dx, .0068, dz), .0062, .003, 'y', 'glassblack', f_, 32, .0006)
    for z in (.1, .118): box((.0385, 0, z), (.0014, .0032, .013), 'gunmetal', f_, .0005)
    # stand
    lathe([(0, 0), (.044, 0), (.046, .002), (.046, .006), (.043, .008), (0, .008)], (0, .016, 0), 'z', 'gunmetal', e, 72)
    plate(rounded(.05, .09, .008, 0, .055), 0, .004, 'gunmetal', f_, .001).location.y = .0085
    box((0, -.002, -.002), (.05, .024, .006), 'case2', f_, .002)
    return e, f_

def liion():
    e = empty()
    box((0, 0, .125), (.46, .26, .23), 'sheet', e, .008, seg=4); box((0, 0, .241), (.468, .268, .012), 'sheet', e, .004)
    for q in sides:
        for r_ in sides: cyl((q * .2, r_ * .1, .005), .016, .01, 'z', 'plastic', e, 28); bolt((q * .218, r_ * .118, .247), .0045, 'z', e, .004)
        tube([(q * .2295, -.06, .19), (q * .262, -.06, .19), (q * .262, .06, .19), (q * .2295, .06, .19)], .0075, 'steel', e, .02)
        for i in range(9): box((q * .2315, 0, .05 + i * .011), (.004, .15, .004), 'sheet', e, .001)
        for i in range(5): box((q * .2, -.131, .04 + i * .009), (.02, .002, .003), 'plastic', e, .0005)
    label(picture('lithium'), (-.205, -.1306, .115), (.262, 0, 0), (0, 0, .11), e)
    box((.142, -.1315, .19), (.11, .005, .04), 'glassblack', e, .002)
    leds = []
    for i in range(5):
        m = mat(f'led{i}', (.05, .9, .2), .3); leds.append(next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'))
        box((.1 + i * .021, -.1345, .19), (.015, .003, .022), f'led{i}', e, .001)
    # two-pole connector: fixed half on the pack, loose half on the charger lead
    box((.13, -.136, .1), (.066, .02, .044), 'greyplug', e, .003); box((.13, -.1445, .1), (.074, .004, .052), 'plastic', e, .001)
    p = empty(e); box((0, 0, 0), (.054, .06, .034), 'greyplug', p, .004); box((0, -.034, 0), (.046, .016, .028), 'greyplug', p, .003)
    for q in sides: box((q * .0275, .004, 0), (.003, .034, .02), 'greyplug', p, .001); tube([(q * .012, -.036, 0), (q * .013, -.09, -.004), (q * .016, -.15, -.05), (q * .02 + .02, -.19, -.0905), (q * .02 + .09, -.24, -.0925), (q * .02 + .2, -.27, -.0925), (q * .02 + .36, -.25, -.0925)], .0068, 'cred' if q > 0 else 'plastic', p, smooth=True)
    return e, p, leds

# ------------------------------------------------------------------ goods and waste
def crate(s_=(.38, .3, .24)):
    e = empty(PARTS['body']); a, b, c_ = s_
    box((0, 0, .012), (a, b, .02), 'wood', e, .003)
    for q in sides:
        for i in range(3):
            z = .02 + (i + .5) * (c_ - .02) / 3; h_ = (c_ - .02) / 3 - .012
            box((0, q * (b / 2 - .006), z), (a, .012, h_), 'wood', e, .002); box((q * (a / 2 - .006), 0, z), (.012, b - .026, h_), 'wood', e, .002)
        for r_ in sides: box((q * (a / 2 - .028), r_ * (b / 2 - .022), c_ / 2), (.026, .022, c_), 'wood', e, .002)
    return e
def fruit(e, m_, s_=(.38, .3, .24)):
    for i in range(5):
        for j in range(4):
            r_ = .038; cyl_ = lathe([(r_ * math.sin(pi * k / 14), -r_ * math.cos(pi * k / 14)) for k in range(15)], ((i - 2) * .066, (j - 1.5) * .066, s_[2] - .012 + .012 * ((i * 7 + j * 5) % 3)), 'z', m_, e, 24, 80)
def carton(s_):
    e = empty(PARTS['body']); box((0, 0, s_[2] / 2), s_, 'card', e, .004); box((0, 0, s_[2] + .0006), (s_[0] * 1.002, .045, .0012), 'tape', e, .0003)
    for q in sides: box((q * (s_[0] / 2 + .0006), 0, s_[2] - .04), (.0012, .045, .08), 'tape', e, .0003)
    box((.02, -s_[1] / 2 - .0005, s_[2] * .55), (s_[0] * .34, .001, s_[2] * .3), 'white', e, .0002)
    return e
def sack(m_='jute', s_=(.44, .3, .17)):
    e = empty(PARTS['body'])
    def fn(u, v):
        a, b = lerp(-pi, pi, u), lerp(-pi / 2, pi / 2, v); f = lambda w, p: math.copysign(abs(w) ** p, w)
        x, y, z = f(math.cos(b), .55) * f(math.cos(a), .55), f(math.cos(b), .55) * f(math.sin(a), .55), f(math.sin(b), .7)
        k = 1 + .05 * math.sin(a * 5 + b * 3) + .035 * math.sin(a * 11 - b * 7)
        return (x * s_[0] / 2 * k, y * s_[1] / 2 * k, s_[2] / 2 + z * s_[2] / 2 * (1 + .08 * math.sin(x * 6 + y * 5)))
    grid(fn, 90, 40, m_, e, angle=80); return e

fall = lambda t, t0, d=.2: (1 - min(1, max(0, (t - t0) / d)) ** 2) + (.05 * math.sin(pi * min(1, max(0, (t - t0 - d) / .09))) if t > t0 + d else 0)
glide = lambda a, b, t: smooth(a, b, t)

# ------------------------------------------------------------------ scenes: build() returns pose(t, i, n)
def turntable(o, extra=None):
    def pose_(t, i, n):
        o.rotation_euler.z = 2 * pi * i / n + (extra or 0)
    return pose_
def s_battery(): return turntable(battery_unit())
def s_motor(): return turntable(motor_unit())
def s_wheel():
    h_ = empty(); w_ = WHEELS[2]; used_wheel(w_); w_.parent = h_; w_.location = (0, 0, .2375)
    for o in w_.children: o.hide_render = False
    return turntable(h_)
def s_axle():
    g = axle(); h_ = empty(); g.parent = h_
    for w_ in WHEELS[:2]:
        for o in w_.children: o.hide_render = False
    def pose_(t, i, n):
        h_.rotation_euler.z = 2 * pi * i / n
        for w_ in WHEELS[:2]: w_.rotation_euler = (0, 2 * pi * i / n, 0)
    return pose_
def packs(count):
    h_ = empty()
    at = [(x * .256, y * .101) for y in (1, -1) for x in (-1, 1)] if count == 4 else [(0, (2 - k) * .2) for k in range(5)]
    us = []
    for x, y in at: q = battery_unit((x, y, 0)); q.parent = h_; us.append(q)
    T = .253; X = .208
    if count == 4: links = [((-.256 + X, .101 - .066, T), (.256 - X, .101 - .066, T)), ((-.256 + X, -.101 - .066, T), (.256 - X, -.101 - .066, T)), ((.256 + X, .035, T), (.256 + X, -.167, T))]
    else: links = [((X * (1 if k % 2 else -1), (2 - k) * .2 - .066, T), (X * (1 if k % 2 else -1), (1 - k) * .2 - .066, T)) for k in range(4)]
    cs = []
    for k, (a, b) in enumerate(links): c_ = cable(a, b, 'cred' if k % 2 else 'plastic', .045); c_.parent = h_; cs.append(c_)
    def pose_(t, i, n):
        h_.rotation_euler.z = -.62 + .5 * glide(0, 1, t)
        for k, q in enumerate(us): q.location.z = 1.2 * max(0, fall(t, k * .5 / count, .2)) if t < k * .5 / count + .2 else .03 * max(0, fall(t, k * .5 / count, .2))
        for k, c_ in enumerate(cs):
            a = glide(.7 + k * .05, .8 + k * .05, t); c_.location.z = .25 * (1 - a)
            for o in c_.children: o.hide_render = a <= .02
    return pose_
def s_lithium():
    e, p, leds = liion()
    def pose_(t, i, n):
        e.rotation_euler.z = -.5 + .55 * glide(0, 1, t); p.location = (.13, -.178 - .16 * (1 - glide(.05, .3, t)), .1)
        for k, b in enumerate(leds):
            on = glide(.36 + k * .11, .42 + k * .11, t); b.inputs['Base Color'].default_value = (.02 + .02 * on, .05 + .8 * on, .03 + .15 * on, 1); b.inputs['Emission Color'].default_value = (.08, 1, .25, 1); b.inputs['Emission Strength'].default_value = 3.5 * on
    return pose_
def s_phone():
    e, f_ = phone()
    def pose_(t, i, n):
        e.rotation_euler.z = .62 * math.sin(2 * pi * t); buzz = max(0, math.sin(4 * pi * t)) ** 2
        f_.rotation_euler.y = .02 * buzz * (1 if i % 2 else -1)
    return pose_
def s_loader():
    items = []
    def put(e, at, rz=0): e.rotation_euler.z = rz; items.append((e, at))
    c1 = crate(); fruit(c1, 'cred'); put(c1, (-1.16, .27, .575)); c2 = crate(); fruit(c2, 'cgreen'); put(c2, (-1.16, -.27, .575), .04)
    put(carton((.42, .46, .34)), (-.68, .27, .575), .03); put(sack(), (-.68, -.28, .575), .1); put(carton((.34, .4, .4)), (-.25, -.27, .575), -.05); put(sack(), (-.24, .28, .575), 1.45)
    put(sack(), (-.68, -.27, .72), -.12); put(carton((.32, .3, .22)), (-.68, .27, .917), .2); put(sack(), (-1.14, 0, .86), .3); c3 = crate(); fruit(c3, 'cyel'); put(c3, (-.27, .05, .8), .08)
    def pose_(t, i, n):
        pose((-2.42 - .35 * glide(0, 1, t), .27, 7.0, .8, 0, 0, 0, 0, 0, 0, 0))
        for k, (e, at) in enumerate(items):
            t0 = .02 + k * .082; f_ = fall(t, t0, .15); e.location = (at[0], at[1], at[2] + 1.9 * f_ if t < t0 + .15 else at[2] + .5 * f_)
            for o in e.children: o.hide_render = t < t0
    return pose_
def s_garbage():
    top = 1.29; lids = [[], []]
    for o in list(PARTS['body'].children):
        zs = [(v[2], v[0]) for v in o.bound_box]
        if min(z for z, _ in zs) > 1.27 and max(z for z, _ in zs) < 1.5 and max(x for _, x in zs) < .1:
            if o.data.materials[0].name in ('boxpaint', 'chrome'): lids[0 if sum(x for _, x in zs) / 8 < -.68 else 1].append(o)
    hs = []
    for k, x in enumerate((-1.04, -.32)):
        h_ = empty(PARTS['body'], (x, -.5, 1.3)); hs.append(h_)
        for o in lids[k]: o.parent = h_; o.location = (-x, .5, -1.3)
        box((x, 0, top + .002), (.62, .88, .004), 'case2', 'body', .001)
        for q in sides: box((x + q * .33, 0, top + .008), (.03, .96, .022), 'boxpaint', 'body', .004); box((x, q * .465, top + .008), (.68, .03, .022), 'boxpaint', 'body', .004)
    bags = [(sack(m_, (.36, .34, .34)), x, y) for m_, x, y in (('bag', -1.08, -.12), ('bag2', -.34, .08), ('bag', -.98, .16), ('bag', -.28, -.16))]
    def pose_(t, i, n):
        pose((-2.42 - .3 * glide(0, 1, t), .36, 7.7, .98, 0, 0, 0, 0, 0, 0, 0))
        a = glide(0, .22, t) - glide(.8, 1, t)
        for k, h_ in enumerate(hs): h_.rotation_euler = (1.75 * a, 0, 0)
        for k, (e, x, y) in enumerate(bags):
            t0 = .2 + k * .12; q = min(1, max(0, (t - t0) / .22)); e.location = (x, y, 2.75 - (2.75 - .9) * q ** 1.6); e.rotation_euler = (q * 1.2, .4 * k, k)
            for o in e.children: o.hide_render = not 0 < q < 1
    return pose_

# name: (build, point looked at, camera distance, height angle, side angle, loops?)
PROPS = {
    'battery': (s_battery, (0, 0, .125), 1.72, .36, .5), 'motor': (s_motor, (-.03, 0, .1), 1.42, .3, .55), 'wheel': (s_wheel, (0, 0, .23), 1.6, .13, .45),
    'axle': (s_axle, (0, 0, .24), 2.75, .26, .5), 'set4': (lambda: packs(4), (0, 0, .15), 2.55, .44, 0), 'set5': (lambda: packs(5), (0, 0, .14), 2.85, .46, 0),
    'lithium': (s_lithium, (.03, -.05, .12), 1.75, .32, 0), 'phone': (s_phone, (0, 0, .088), .56, .12, 0), 'loader': (s_loader,), 'garbage': (s_garbage,),
}
LOOPS = ('battery', 'motor', 'wheel', 'axle', 'phone')

def prop(name, n, step=1):
    v = name in ('loader', 'garbage')
    if not v:
        for e in PARTS.values():
            for o in e.children_recursive: o.hide_render = True
    before = set(bpy.data.objects)
    build = PROPS[name][0]; pose_ = build()
    if not v:
        _, c_, d, el, az = PROPS[name]; r.resolution_y = A.w; cam.data.clip_start = .02; k = d / 1.7; t_ = Vector(c_)
        cam.location = t_ + Vector((d * math.sin(az) * math.cos(el), -d * math.cos(az) * math.cos(el), d * math.sin(el))); cam.rotation_euler = (t_ - cam.location).to_track_quat('-Z', 'Y').to_euler()
        for at, size, pw, c2 in (((1.1, .9, .8), (.25, 1.1), 13, (1, .95, .86)), ((-1.2, .5, .9), (.3, 1.1), 12, (.9, .95, 1)), ((-.5, -1.3, 1.2), (.9, .5), 7, (1, 1, 1)), ((1.2, -1.0, .35), (.2, .9), 5, (1, .97, .92))):
            light(tuple(t_ + Vector(at) * k), c_, tuple(q * k for q in size), pw * k * k, c2)
        cam.data.dof.use_dof = name != 'axle'; cam.data.dof.focus_distance = d * .93; cam.data.dof.aperture_fstop = {'phone': 11}.get(name, 5.6)
    for i in range(0, n, step): pose_(i / n if name in LOOPS else i / (n - 1), i, n); render(f'{name}-{i:02d}')