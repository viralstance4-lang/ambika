"""
Ambika GS-8000 style e-rickshaw, modelled from the public product photos.
Units are metres. X forward, Y left, Z up. Camera looks along +Y.

blender -b -P rickshaw.py -- --shots hero,motor --out DIR --w 960 --spp 48
  --shots   pose names, or  seq:START:END:STEP  for the scroll sequence, or drive:N
  --paint   a name from PAINTS in kit.py    --word  name on the visor
  --cargo   closed waste body               --load  open goods tray
"""
import os
_D = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_D, 'kit.py'), encoding='utf-8').read(), 'kit.py', 'exec'))

RW, FW = (-1.04, .235), (1.04, .235)
for s in sides: wheel((RW[0], s * .43, RW[1]), 'rear', 'orange')
wheel((FW[0], 0, FW[1]), 'front', 'silver', .09)

# ------------------------------------------------------------------ chassis
for s in sides:
    box((-.31, s * .29, .315), (2.14, .04, .06), 'black', 'chassis', .005)
    tube([(.74, s * .29, .32), (.84, s * .2, .4), (.89, s * .04, .62)], .02, 'black', 'chassis', .1)
    tube([(-.62, s * .5, .335), (.42, s * .5, .335), (.86, s * .4, .35)], .017, 'black', 'chassis', .15)
    for x in (-.4, .1, .45): box((x, s * .4, .325), (.035, .2, .03), 'black', 'chassis', .004)
    # leaf springs, shackles, clamps
    for i, hl in enumerate((.36, .29, .22, .15)):
        def lf(u, w_, hl=hl, i=i, s=s):
            x = lerp(-hl, hl, u); return (RW[0] + x, s * .31 + (w_ - .5) * .05, .205 - i * .0075 + .085 * (x / .36) ** 2)
        grid(lf, 24, 1, 'steel', 'rear', solid=.0065)
    for x in (-.36, .36): cyl((RW[0] + x, s * .31, .292), .016, .066, 'y', 'black', 'rear', 24)
    box((RW[0], s * .31, .2), (.085, .064, .012), 'black', 'rear', .003)
    for dx in (-.03, .03): tube([(RW[0] + dx, s * .31 - .03, .175), (RW[0] + dx, s * .31 - .03, .262), (RW[0] + dx, s * .31 + .03, .262), (RW[0] + dx, s * .31 + .03, .175)], .005, 'steel', 'rear', .02)
    tube([(RW[0] + .02, s * .25, .27), (RW[0] + .1, s * .25, .42)], .014, 'chrome', 'rear')
    cyl((RW[0], s * .365, .235), .088, .035, 'y', 'alu', 'rear')
for x in (-1.36, -.7, -.36, 0, .4, .74): box((x, 0, .315), (.04, .58, .04), 'black', 'chassis', .004)
cyl((RW[0], 0, .235), .027, .74, 'y', 'black', 'rear')
tube([(.905, 0, .55), (.875, 0, .82)], .03, 'black', 'chassis')
tube([(.7, .1, .33), (.2, .14, .29), (-.5, .12, .29), (-.8, .1, .3)], .008, 'plastic', 'chassis', smooth=True)
tube([(.7, .12, .33), (.2, .16, .29), (-.5, .15, .285), (-.8, .16, .3)], .006, 'casetop', 'chassis', smooth=True)

# ------------------------------------------------------------------ motor, differential, controller
MX, MZ = -.875, .285
lathe([(.0, -.15), (.03, -.15), (.045, -.13), (.05, -.1), (.082, -.085), (.105, -.05), (.112, 0), (.105, .05), (.082, .085), (.05, .1), (.045, .13), (.03, .15), (0, .15)], (RW[0], 0, .235), 'y', 'alu', 'motor', 64, 40)
for a in range(10):
    t = 2 * pi * a / 10; cyl((RW[0] + .098 * math.cos(t), .0, .235 + .098 * math.sin(t)), .007, .115, 'y', 'steel', 'motor', 6)
box((-.95, .0, .262), (.15, .075, .13), 'alu', 'motor', .025, seg=4)
lathe([(.1, -.012), (.122, -.012), (.122, .012), (.1, .012)], (RW[0], 0, .235), 'y', 'steel', 'motor', 64)
for a in range(12):  # cast ribs on the differential
    t = 2 * pi * a / 12
    for q in sides: box((RW[0] + .058 * math.cos(t), q * .07, .235 + .058 * math.sin(t)), (.055, .045, .008), 'alu', 'motor', .003, (0, -t, 0))
for q in sides: cyl((RW[0], q * .2, .235), .024, .12, 'y', 'steel', 'motor'); cyl((RW[0], q * .255, .235), .045, .014, 'y', 'steel', 'motor')
cyl((RW[0] - .1, .03, .27), .012, .02, 'x', 'copper', 'motor', 6)
lathe([(0, .03), (.06, .03), (.09, .036), (.093, .05), (.093, .21), (.09, .225), (.07, .232), (.03, .236), (0, .236)], (MX, 0, MZ), 'y', 'alu', 'motor', 72)
for i in range(11): lathe([(.092, .062 + i * .0135), (.102, .0635 + i * .0135), (.102, .0675 + i * .0135), (.092, .069 + i * .0135)], (MX, 0, MZ), 'y', 'alu', 'motor', 72)
for a in range(6):
    t = 2 * pi * a / 6 + .3; cyl((MX + .078 * math.cos(t), .231, MZ + .078 * math.sin(t)), .006, .01, 'y', 'steel', 'motor', 6)
cyl((MX, .24, MZ), .026, .012, 'y', 'black', 'motor')
box((MX + .03, .13, MZ + .1), (.075, .09, .03), 'plastic', 'motor', .008)
box((MX + .001, .14, MZ - .0), (.19, .05, .03), 'silver', 'motor', .002)
for i, m_ in enumerate(('yellow', 'casetop', 'plastic')):
    tube([(MX + .06, .11 + i * .02, MZ + .1), (MX + .13, .1 + i * .02, MZ + .12), (MX + .17, .1 + i * .02, MZ + .06), (MX + .24, .11 + i * .016, MZ + .02)], .0065, m_, 'motor', smooth=True)

# ------------------------------------------------------------------ battery set
for i, (x, y) in enumerate(((-1.23, -.2), (-1.23, .2), (-1.03, -.2), (-1.03, .2))):
    box((x, y, .585), (.176, .385, .2), 'case', 'battery', .008)
    for k in range(9): box((x, y + (k - 4) * .04, .575), (.182, .008, .15), 'case', 'battery', .002)
    for q in sides: box((x + q * .0, y + q * .1935, .6), (.11, .004, .075), 'white', 'battery', .001); box((x, y + q * .196, .622), (.11, .003, .02), 'casetop', 'battery', .001)
    box((x, y, .697), (.18, .389, .028), 'casetop', 'battery', .007)
    for k in range(6): cyl((x + .028, y + (k - 2.5) * .052, .716), .013, .012, 'z', 'white', 'battery', 20)
    for q in sides:
        cyl((x - .045, y + q * .15, .722), .009, .03, 'z', 'steel', 'battery', 20)
        cyl((x - .045, y + q * .15, .722), .016, .01, 'z', 'steel', 'battery', 6)
        tube([(x - .07, y + q * .175, .708), (x - .07, y + q * .175, .728), (x + .07, y + q * .175, .728), (x + .07, y + q * .175, .708)], .004, 'plastic', 'battery', .01)
for x in (-1.275, -1.075): tube([(x, -.05, .733), (x, -.03, .76), (x, .03, .76), (x, .05, .733)], .008, 'plastic', 'battery', smooth=True)
tube([(-1.275, .35, .733), (-1.24, .37, .765), (-1.11, .37, .765), (-1.075, .35, .733)], .008, 'casetop', 'battery', smooth=True)

# ------------------------------------------------------------------ body
def rearside(s):
    def fn(u, v):
        xf = -.64 - .27 * v if not CARGO else -.64
        x = lerp(-1.41, xf, u); d = x - RW[0]; Ra = .268
        zb = .235 + math.sqrt(max(0, Ra * Ra - d * d)) if abs(d) < Ra else .235
        zb = max(zb, .345)
        z = lerp(zb, .78, v)
        rho = math.hypot(d, z - .235)
        o = .024 * (1 - smooth(.335, .35, rho)) + .012 * (1 - smooth(.405, .42, rho)) + .008 * (1 - smooth(.47, .485, rho))
        ph = (x + 1.27 - (z - .7) * .35) / .062
        if 0 < ph < 6 and .69 < z < .755: o += .007 * max(0, math.sin((ph % 1) * pi)) ** .7 * smooth(.69, .705, z) * (1 - smooth(.74, .755, z))
        return (x, s * (.488 + o), z)
    return fn
for s in sides:
    if not LOAD: grid(rearside(s), 150, 70, 'paintside' if s < 0 else 'paint', 'body', solid=.006 * 1, angle=70)
    # wheel tub
    def tub(u, v, s=s):
        a = lerp(.42, pi - .42, u); return (RW[0] + .266 * math.cos(a), s * lerp(.36, .505, v), .235 + .266 * math.sin(a))
    grid(tub, 30, 2, 'paint' if LOAD else 'plastic', 'body', solid=.004)
    if not CARGO:  # close the joint between the side panel and the riser behind the footwell, with a rolled edge
        def joint(u, v, s=s):
            x, y, z = rearside(s)(1, v); xi = lerp(-.632, -.917, max(0, min(1, (z - .36) / .425)))
            return (lerp(xi, x, u), lerp(s * .474, y, u), z)
        grid(joint, 6, 40, 'paintside' if s < 0 else 'paint', 'body', solid=.005)
        tube([rearside(s)(1, i / 24) for i in range(25)], .008, 'paintside' if s < 0 else 'paint', 'body', 0)
if not LOAD: box((-1.405, 0, .565), (.02, .98, .44), 'paint', 'body', .008)
if not CARGO:
    plate([(-.93, .77), (-.915, .785), (-.63, .36), (-.65, .35)], 0, .965, 'paint', 'body')
    box((-.335, 0, .352), (.62, .985, .022), 'paintdark', 'body', .004)
    box((-.45, 0, .366), (.34, .92, .008), 'mat', 'body', .003)
    for i in range(12): box((-.45, 0 - .42 + i * .0765, .371), (.33, .012, .005), 'mat', 'body', .002)
    box((-.13, 0, .515), (.32, .995, .335), 'paint', 'body', .012)
    for s in sides:
        box((-.335, s * .496, .352), (.62, .014, .05), 'paint', 'body', .005)
        box((-.13, s * .4995, .515), (.27, .008, .285), 'paint', 'body', .004)
        emblem(.066, lambda u, v, d, s=s: (-.13 + u * -s, s * (.504 + d), .52 + v), 'yellow', 'body')
        wordmark(.045, lambda u, v, d, s=s: (-1.02 + u * -s, s * (.4895 + d), .0 + .748 + v) if False else (-.13 + u * -s * .8, s * (.504 + d), .405 + v * .8), 'yellow', 'body')
elif not LOAD:
    box((-.3, 0, .36), (.7, .98, .03), 'paint', 'body', .006)
    box((-.32, 0, .57), (.68, .97, .42), 'paint', 'body', .01)
# driver area
box((.22, 0, .45), (.36, .9, .23), 'plastic', 'body', .01)
box((.22, 0, .612), (.385, .985, .085), 'paint', 'body', .01)
for s in sides: plate([(.045, .345), (.395, .345), (.395, .565), (.045, .565)], s * .492, .004, 'blackperf', 'body', 0)
box((.62, 0, .372), (.46, .84, .018), 'black', 'body', .004)
box((.6, 0, .384), (.38, .74, .008), 'mat', 'body', .003)
for i in range(10): box((.6, -.33 + i * .0733, .389), (.36, .01, .005), 'mat', 'body', .002)
box((.7, .12, .41), (.05, .07, .02), 'plastic', 'body', .006, (0, -.5, 0))
# leg shield
def shield(off):
    def fn(u, v):
        y = lerp(-1, 1, u); z = lerp(.352, .93, v)
        wd = .43 - .1 * smooth(.6, 1, v) ** 2 - .05 * (1 - smooth(0, .25, v))
        a = abs(y)
        x = .83 - .15 * a ** 2.6 - .05 * v ** 2 + .035 * smooth(.16, .3, a) * (1 - smooth(.72, .95, a)) + .01 * smooth(.45, .5, v) * (1 - smooth(.9, .95, a))
        z -= .07 * a ** 5 * smooth(.6, 1, v)
        return (x + off, y * wd, z)
    return fn
grid(shield(0), 80, 40, 'paint', 'body', solid=.012, angle=70)
grid(shield(-.03), 40, 20, 'plastic', 'body', solid=.01, angle=70)
# rear lights, plate, bumper, flaps
for s in sides:
    for z, m_ in ((.68, 'red'), (.615, 'amber'), (.555, 'white')):
        lathe([(0, 0), (.029, 0), (.031, -.014), (.02, -.022), (0, -.025)], (-1.418, s * .4, z), 'x', m_, 'body', 32)
    box((-1.417, s * .4, .617), (.008, .085, .215), 'black', 'body', .01)
    box((-1.315, s * .43, .2), (.006, .15, .2), 'rubber', 'body', .003)
    tube([(-1.4, s * .3, .4), (-1.47, s * .3, .4)], .012, 'black', 'body')
tube([(-1.42, -.47, .47), (-1.47, -.44, .4), (-1.47, .44, .4), (-1.42, .47, .47)], .016, 'black', 'body', .05)
box((-1.421, 0, .52), (.006, .3, .075), 'plate', 'body', .003)
emblem(.075, lambda u, v, d: (-1.4155 - d, -u, .665 + v), 'yellow', 'body')
if LOAD:  # flat tray with ribbed sides and a low rail
    for o in PARTS['battery'].children_recursive: o.hide_render = True  # sits under the driver seat on this model
    for y in sides: box((-.7, y * .29, .44), (1.4, .045, .18), 'black', 'body', .005)
    box((-.71, 0, .55), (1.4, 1.12, .035), 'paint', 'body', .004)
    for i in range(14): box((-1.36 + i * .1, 0, .571), (.02, 1.08, .008), 'paint', 'body', .002)
    for s in sides:
        box((-.71, s * .55, .735), (1.4, .022, .36), 'paint', 'body', .005)
        for z in (.6, .735, .87): box((-.71, s * .566, z), (1.4, .018, .03), 'paint', 'body', .006)
        for i in range(5): tube([(-1.38 + i * .335, s * .55, .9), (-1.38 + i * .335, s * .55, 1.0)], .011, 'paint', 'body')
        tube([(-1.39, s * .55, 1.0), (-.03, s * .55, 1.0)], .013, 'paint', 'body')
        wordmark(.07, lambda u, v, d, s=s: (-.5 + u * -s, s * (.5625 + d), .803 + v), 'black', 'body')
    for x in (-1.4, -.02): box((x, 0, .735), (.022, 1.1, .36), 'paint', 'body', .005)
    tube([(-.03, -.55, 1.0), (-.03, .55, 1.0)], .013, 'paint', 'body')
elif CARGO:
    box((-.68, 0, 1.03), (1.45, 1.0, .52), 'boxpaint', 'body', .012)
    for s in sides:
        for i in range(8): box((-1.33 + i * .186, s * .505, 1.03), (.035, .02, .5), 'boxpaint', 'body', .006)
        for z in (.785, 1.28): box((-.68, s * .507, z), (1.47, .028, .035), 'black', 'body', .005)
        emblem(.1, lambda u, v, d, s=s: (-.68 + u * -s, s * (.518 + d), 1.03 + v), 'yellow', 'body', .004)
    for x in (-1.04, -.32):
        def lid(u, v, x=x): return (x - .345 + u * .69, lerp(-.5, .5, v), 1.3 + .07 * math.sin(pi * v) ** .6)
        grid(lid, 6, 40, 'boxpaint', 'body', solid=.02, angle=60)
        for y in (-.2, .2): tube([(x + .1, y * 2.35, 1.31), (x + .1, y * 2.45, 1.345), (x - .1, y * 2.45, 1.345), (x - .1, y * 2.35, 1.31)], .008, 'chrome', 'body', .02)

# ------------------------------------------------------------------ seats and guard rails
def cushion(c, s, part='seats', material='rexine', tilt=0, quilt=6, back=False):
    """Padded cushion: size s=(thickness/depth x, width y, height z), stitched channels across the width."""
    R = Matrix.Rotation(tilt, 3, 'Y')
    e = 6
    def fn(u, v):
        a, b = lerp(-pi, pi, u), lerp(-pi / 2, pi / 2, v)
        f = lambda w, p: math.copysign(abs(w) ** p, w)
        p = .28
        x, y, z = f(math.cos(b), p) * f(math.cos(a), p), f(math.sin(a), p) * f(math.cos(b), p), f(math.sin(b), p)
        q = abs(math.sin((y * .5 + .5) * quilt * pi)) ** .35
        puff = .9 + .1 * q
        if back: x *= puff
        else: z = z * puff if z > 0 else z
        return Vector(c) + R @ Vector((x * s[0] / 2, y * s[1] / 2, z * s[2] / 2))
    return grid(fn, 160, 48, material, part, angle=80)

def piping(c, s, part, tilt=0, back=False):
    R = Matrix.Rotation(tilt, 3, 'Y'); a, b = (s[2] if back else s[0]) / 2 * .97, s[1] / 2 * .985
    pts = []
    for i in range(65):
        t = 2 * pi * i / 64
        f = lambda w: math.copysign(abs(w) ** .28, w)
        p, q = f(math.cos(t)) * a, f(math.sin(t)) * b
        pts.append(Vector(c) + R @ (Vector((s[0] * .36, q, p)) if back else Vector((p, q, s[2] * .3))))
    tube(pts, .0035, 'piping', part, bend=0, res=2)

if not CARGO:
    for c, s in (((-1.13, 0, .845), (.44, .93, .125)), ((-.135, 0, .735), (.31, .95, .11))):
        cushion(c, s); piping(c, s, 'seats')
    # rear backrest: plain centre, patterned ends, headrest hump
    for y, w, m_, q in ((0, .42, 'rexine', 3), (-.325, .23, 'pattern', 2), (.325, .23, 'pattern', 2)):
        cushion((-1.335, y, 1.1), (.075, w, .4), 'seats', m_, -.1, q, True)
        cushion((.012, y, 1.02), (.07, w, .4), 'seats', m_, .06, q, True)
        cushion((.068, y * .8, 1.0), (.05, w * .8, .32), 'seats', 'rexine', .06, q, True)
    box((-1.375, 0, 1.1), (.012, .93, .42), 'black', 'seats', .005, (0, -.1, 0))
cushion((.23, 0, .71), (.36, .84, .1), quilt=5); piping((.23, 0, .71), (.36, .84, .1), 'seats')
if CARGO: cushion((.045, 0, .98), (.07, .7, .36), 'seats', 'rexine', -.06, 5, True)
for s in sides:
    y = s * .505
    if not CARGO:
        for k in (0, 1):
            tube([(-1.385, y, 1.045 - k * .07), (-1.03 - k * .05, y, 1.04 - k * .07), (-.905 - k * .03, y, .775)], .0135 - k * .003, 'black', 'seats', .09)
        tube([(-.285, y, .69), (-.275, y, .945), (.03, y, .945)], .0135, 'black', 'seats', .07)
        tube([(-.275, y, .87), (.03, y, .87)], .009, 'black', 'seats')
    tube([(.03, y, .95), (.24, y, .94), (.405, y, .7), (.41, y, .34)], .0145, 'black', 'seats', .09)
    tube([(.05, y, .885), (.22, y, .875), (.355, y, .69)], .01, 'black', 'seats', .08)
    tube([(.05, y, .86), (.33, y, .565)], .009, 'black', 'seats')

# ------------------------------------------------------------------ roof, pillars, windscreen
RX0, RX1 = (-1.54 if not CARGO else -.12), .78
def rtop(x): return interp([(-1.54, 1.79), (-1.1, 1.795), (-.6, 1.785), (-.1, 1.765), (.3, 1.73), (.55, 1.685), (.7, 1.635), (.78, 1.585)], x)
def roofz(x, y):
    a = abs(y) / .56
    rib = .5 + .5 * math.cos(y / .56 * pi * 7)
    return rtop(x) - .05 * a ** 2.2 + .013 * smooth(.35, .75, rib) * (1 - smooth(.86, .93, a)) * smooth(RX0 + .02, RX0 + .1, x)
def roof(u, v):
    x = lerp(RX0, RX1, u); t = lerp(-1.22, 1.22, v); s = math.copysign(1, t)
    lip = .055 * smooth(.93, 1, u) ** 2
    if abs(t) <= 1:
        y = t * .56
        return (x, y, roofz(x, y) - lip * .4)
    d = (abs(t) - 1) / .22
    return (x, s * (.56 + .018 * math.sin(d * pi / 2)), roofz(x, .56) - .085 * d - lip * .4)
grid(roof, 110, 200, 'paint', 'roof', solid=.007, angle=60)
def liner(u, v):
    x = lerp(RX0 + .02, RX1 - .06, u); y = lerp(-.54, .54, v); return (x, y, rtop(x) - .07 - .03 * abs(v * 2 - 1) ** 3)
grid(liner, 30, 20, 'lining', 'roof', solid=.004)
def rail(x): return rtop(x) - .1
for s in sides:
    xs = [RX0 + .04 + i * (RX1 - .16 - RX0) / 10 for i in range(11)]
    tube([(x, s * .5, rail(x)) for x in xs], .014, 'black', 'roof', 0)
    if not CARGO:
        wordmark(.062, lambda u, v, d, s=s: (-.5 + u * -s, s * (.5785 + d), rtop(-.5) - .098 + v), 'yellow', 'roof')
for x in [RX0 + .05, -1.0, -.5, 0, .3, .55]:
    if x > RX0: tube([(x, -.5, rail(x)), (x, .5, rail(x))], .011, 'black', 'roof')
def bend(s, y, xs):  # one laser-cut infill panel with the emblem
    x0, x1 = xs
    for z in (1.29, 1.555): box(((x0 + x1) / 2, y, z), (x1 - x0, .008, .026), 'black', 'roof', .002)
    cx = (x0 + x1) / 2
    emblem(.086, lambda u, v, d: (cx - u * s, y - .003 + d * s, 1.4225 + v), 'black', 'roof', .006, .075)
    for a in sides: box((cx + a * (x1 - x0) * .46, y, 1.4225), (.012, .006, .26), 'black', 'roof', .001); box((cx + a * .088, y, 1.4225), (.03, .006, .014), 'black', 'roof', .001)
    for a in sides: box((cx, y, 1.4225 + a * .1), (.014, .006, .05), 'black', 'roof', .001)
for s in sides:
    y = s * .5
    if not CARGO:
        for x in (-1.395, -1.175): tube([(x, y, .79), (x, y, rail(x))], .0165, 'black', 'roof')
        bend(s, y, (-1.38, -1.19))
        for z in (1.06, 1.27): tube([(-1.395, y, z), (-1.175, y, z)], .009, 'black', 'roof')
        for x in (-.165, .04): tube([(x, y, .69 if x < 0 else .66), (x, y, rail(x))], .0165, 'black', 'roof')
        plate([(-.155, 1.23), (.03, 1.23), (.03, 1.6), (-.155, 1.61)], y, .003, 'blackperf', 'roof', 0)
        for z in (1.23, 1.6): tube([(-.165, y, z), (.04, y, z)], .009, 'black', 'roof')
        # rolled rain curtains with straps
        for x0, x1 in ((-1.5, -.93), (-.5, .02)):
            zc = rtop((x0 + x1) / 2) - .152
            slope = (rtop(x1) - rtop(x0)) / (x1 - x0)
            v_ = []
            def roll(u, w_, x0=x0, x1=x1, zc=zc, slope=slope, s=s):
                x = lerp(x0, x1, u); a = 2 * pi * w_
                r = .034 + .0035 * math.sin(a * 2 + x * 6) + .0009 * math.sin(x * 60 + a) - .006 * sum(math.exp(-((x - xs_) / .014) ** 2) for xs_ in (lerp(x0, x1, .2), lerp(x0, x1, .8)))
                return (x, s * .545 + r * math.cos(a), zc + slope * (x - (x0 + x1) / 2) + r * math.sin(a))
            grid(roll, 80, 28, 'vinyl', 'roof', angle=80)
            for t in (.2, .8):
                x = lerp(x0, x1, t); z = zc + slope * (x - (x0 + x1) / 2)
                lathe([(.0285, -.012), (.0315, -.012), (.0315, .012), (.0285, .012)], (x, s * .545, z), 'x', 'plastic', 'roof', 28)
                box((x, s * .545, z + .05), (.022, .003, .05), 'plastic', 'roof', .001)
    else:
        tube([(.04, y, .66), (.04, y, rail(.04))], .0165, 'paint' if LOAD else 'black', 'roof')
        tube([(-.08, y, .62 if LOAD else 1.3), (-.08, y, rail(-.08))], .0165, 'paint' if LOAD else 'black', 'roof')
if not CARGO:
    # rear cross rails, name cut-out, inside fans, grab handles
    for z in (1.3, 1.6): tube([(-1.4, -.5, z), (-1.4, .5, z)], .011, 'black', 'roof')
    wordmark(.1, lambda u, v, d: (-1.4 - d, -u, 1.45 + v), 'black', 'roof', .006)
    for x, y in ((-.62, -.32), (-.62, .32)):
        lathe([(.05, -.02), (.054, -.02), (.054, .02), (.05, .02)], (x, y, 1.6), 'x', 'yellow', 'roof', 40)
        cyl((x, y, 1.6), .016, .045, 'x', 'plastic', 'roof', 24)
        for a in range(4): box((x, y + .026 * math.cos(a * pi / 2 + .4), 1.6 + .026 * math.sin(a * pi / 2 + .4)), (.004, .036, .018), 'plastic', 'roof', .001, (a * pi / 2 + .4, 0, 0))
        tube([(x, y, 1.65), (x, y, 1.72)], .006, 'plastic', 'roof')
    for x in (-.85, -.4):
        for y in (-.25, .25): tube([(x, y, 1.71), (x, y, 1.56), (x + .03, y - .03, 1.5), (x + .03, y + .03, 1.5), (x, y, 1.56)], .006, 'plastic', 'roof', .012)
# roof beacon pod
def pod(u, v):
    a, b = 2 * pi * u, pi / 2 * v; f = lambda w: math.copysign(abs(w) ** .55, w)
    return (.36 + .05 * f(math.cos(a)) * math.cos(b) ** .5, .13 * f(math.sin(a)) * math.cos(b) ** .5, rtop(.36) + .004 + .055 * math.sin(b))
grid(pod, 48, 14, 'yellow', 'roof', angle=70)
# windscreen: curved sheet between bent tubes
WS = [(.56, 1.6), (.72, 1.545), (.85, 1.44), (.925, 1.3), (.955, 1.17), (.96, 1.05)]
def ws(t):
    k = t * (len(WS) - 1); i = min(int(k), len(WS) - 2); g = lambda j: WS[max(0, min(len(WS) - 1, j))]
    f = k - i; p0, p1, p2, p3 = (Vector(g(j)) for j in (i - 1, i, i + 1, i + 2))
    return .5 * ((2 * p1) + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
def glass(u, v, off=0):
    y = lerp(-1, 1, u); p = ws(v); return (p.x + .17 * (1 - y * y) * smooth(-.1, .8, v) + off, y * .47, p.y + .02 * (1 - y * y) * (1 - v))
grid(glass, 40, 40, 'glass', 'roof', angle=80)
for s in sides: tube([(ws(i / 16).x, s * .478, ws(i / 16).y) for i in range(17)], .0165, 'black', 'roof', 0)
tube([glass(i / 24, .0) for i in range(25)], .012, 'black', 'roof', 0)
def visor(u, v):
    y = lerp(-1, 1, u); e = 1 - .75 * smooth(.88, 1, abs(y)) ** 2
    z = 1.015 + (v - .5) * .15 * e
    return (.965 + .175 * (1 - y * y) + .028 * math.sin(pi * v) * e, y * .505, z)
grid(visor, 90, 14, 'black', 'roof', solid=.012, angle=60)
vis = lambda y: .965 + .175 * (1 - (y / .505) ** 2) + .029
wordmark(.056, lambda u, v, d: (vis(u + .035) + d - abs(v) * .12, u + .035, 1.015 + v), 'silver', 'roof', .0015)
emblem(.034, lambda u, v, d: (vis(u - .19) + d - abs(v) * .12, u - .19, 1.015 + v), 'silver', 'roof', .0015)
for s in sides:
    for i in range(4):
        for k in range(3): cyl((vis(.34 + i * .03) - .002 - abs(k - 1) * .004, s * (.34 + i * .03), .985 + k * .03), .0065, .01, 'x', 'plastic', 'roof', 14)
# wiper
w0, w1 = Vector(glass(.42, .96, .02)), Vector(glass(.7, .45, .02))
tube([w0, w0.lerp(w1, .5) + Vector((.02, 0, 0)), w1], .006, 'plastic', 'roof', .1)
tube([Vector(glass(.7 + .02 * (i - 4) / 4, .45 + .24 * (i - 4) / 4, .012)) for i in range(9)], .006, 'rubber', 'roof', 0)
cyl(w0, .018, .03, 'x', 'plastic', 'roof', 24)
# fire extinguisher on the driver-side pillar
ex = (.085, -.525, 1.36)
lathe([(0, -.09), (.026, -.09), (.031, -.08), (.031, .05), (.026, .07), (.012, .082), (.012, .1), (0, .1)], ex, 'z', 'extred', 'roof', 36)
lathe([(.0313, -.045), (.0316, -.044), (.0316, .02), (.0313, .021)], ex, 'z', 'white', 'roof', 36)
box((ex[0] + .012, ex[1], ex[2] + .115), (.06, .012, .014), 'plastic', 'roof', .003, (0, .25, 0)); cyl((ex[0], ex[1], ex[2] + .1), .011, .02, 'z', 'steel', 'roof', 20)
tube([(ex[0] - .012, ex[1], ex[2] + .1), (ex[0] - .045, ex[1], ex[2] + .08), (ex[0] - .042, ex[1], ex[2] - .03)], .005, 'plastic', 'roof', .03)
for z in (-.05, .035): lathe([(.0315, -.005), (.034, -.005), (.034, .005), (.0315, .005)], (ex[0], ex[1], ex[2] + z), 'z', 'black', 'roof', 32)

# ------------------------------------------------------------------ front end
ax0, ax1 = Vector((FW[0], 0, FW[1])), Vector((.885, 0, .98))
def fk(t, y): p = ax0.lerp(ax1, t); return (p.x, y, p.z)
for s in sides:
    y = s * .078
    tube([fk(-.03, y), fk(.38, y)], .023, 'black', 'front', res=8)
    tube([fk(.36, y), fk(.4, y)], .031, 'black', 'front', res=8)
    tube([fk(.38, y), fk(1.0, y)], .014, 'chrome', 'front', res=8)
    tube([fk(.76, y), fk(.8, y)], .031, 'chrome', 'front', res=8)
    n = 9 * 20; d = (ax1 - ax0).normalized(); e1 = Vector((0, 1, 0)); e2 = d.cross(e1)
    tube([Vector(fk(lerp(.405, .755, i / n), y)) + (e1 * math.cos(i / 20 * 2 * pi) + e2 * math.sin(i / 20 * 2 * pi)) * .027 for i in range(n + 1)], .0055, 'chrome', 'front', 0, res=3)
    cyl((FW[0], y * 1.28, FW[1]), .014, .02, 'y', 'chrome', 'front', 6)
cyl((FW[0], 0, FW[1]), .009, .2, 'y', 'steel', 'front', 20)
for t in (.82, .985):
    p = fk(t, 0); box(p, (.075, .215, .022), 'black', 'front', .008, (0, -.2, 0))
def guard(u, v):
    a = lerp(.35, 2.55, u); w_ = lerp(-1, 1, v); r = .268 - .022 * abs(w_) ** 3
    return (FW[0] + r * math.cos(a), w_ * .066, FW[1] + r * math.sin(a))
grid(guard, 50, 14, 'black', 'front', solid=.003, angle=80)
for s in sides: tube([(FW[0] + .02, s * .064, FW[1] + .245), fk(.34, s * .078)], .006, 'black', 'front')
# headlamp
HL = (1.0, 0, .855)
lathe([(0, -.11), (.03, -.108), (.07, -.085), (.095, -.04), (.103, 0), (.108, .004), (.108, .014), (.1, .018), (.097, .008)], HL, 'x', 'chrome', 'front', 72)
lathe([(.018, -.07), (.05, -.05), (.08, -.02), (.096, .008)], HL, 'x', 'silver', 'front', 64)
lathe([(0, .034), (.04, .031), (.075, .022), (.098, .011), (.098, .008), (.075, .018), (.04, .027), (0, .03)], HL, 'x', 'lens', 'front', 64, 70)
lathe([(0, -.075), (.012, -.07), (.014, -.045), (0, -.035)], HL, 'x', 'bulb', 'front', 24)
for s in sides: box((.965, s * .108, .855), (.05, .012, .035), 'black', 'front', .004)
box((1.105, 0, .728), (.006, .33, .062), 'plate', 'front', .003); box((1.09, 0, .735), (.02, .1, .03), 'black', 'front', .004)
lathe([(0, .02), (.02, .02), (.034, .03), (.036, .02), (.03, -.01), (0, -.02)], (1.06, 0, .655), 'x', 'plastic', 'front', 40)  # horn
lathe([(0, .026), (.014, .026), (.016, .02)], (1.065, 0, .655), 'x', 'chrome', 'front', 24)
# handlebar, levers, meter, mirrors, cables
tube([(.9, 0, .96), (.855, 0, 1.03)], .017, 'black', 'front')
tube([(.57, -.35, 1.01), (.69, -.335, 1.025), (.83, -.15, 1.05), (.855, 0, 1.035), (.83, .15, 1.05), (.69, .335, 1.025), (.57, .35, 1.01)], .0115, 'chrome', 'front', .08)
for s in sides:
    tube([(.565, s * .351, 1.009), (.685, s * .336, 1.0245)], .0172, 'rubber', 'front')
    for i in range(7): lathe([(.0165, -.002), (.019, 0), (.0165, .002)], (.578 + i * .015, s * (.3495 - i * .0019), 1.0105 + i * .0019), 'x', 'rubber', 'front', 20)
    box((.715, s * .322, 1.03), (.045, .03, .034), 'plastic', 'front', .007)
    tube([(.72, s * .322, 1.03), (.73, s * .37, 1.022), (.66, s * .385, 1.008), (.58, s * .388, 1.0)], .0055, 'alu', 'front', .03)
    tube([(.73, s * .315, 1.035), (.745, s * .33, 1.13), (.74, s * .4, 1.2)], .0055, 'chrome', 'front', .05)
    lathe([(0, .012), (.03, .01), (.05, .002), (.054, -.008), (.05, -.011), (0, -.011)], (.735, s * .405, 1.235), 'x', 'plastic', 'front', 40)
    lathe([(0, -.0118), (.047, -.0118)], (.735, s * .405, 1.235), 'x', 'chrome', 'front', 40)
    tube([(.72, s * .31, 1.02), (.82, s * .2, .96), (.93, s * .06, .93), (.93, s * .05, .75), (.9, s * .05, .5)], .0045, 'plastic', 'front', smooth=True)
lathe([(0, -.02), (.05, -.02), (.058, 0), (.058, .024), (.053, .028), (.05, .024), (0, .022)], (.86, 0, 1.075), 'z', 'plastic', 'front', 48)
lathe([(0, .0235), (.049, .0245)], (.86, 0, 1.075), 'z', 'white', 'front', 40)
# crash guard and indicators
for s in sides:
    tube([(1.115, s * .2, .94), (1.1, s * .2, .84), (.985, s * .235, .7), (.965, s * .235, .4), (.84, s * .3, .345)], .0135, 'black', 'body', .06)
    tube([(.98, s * .235, .69), (.95, s * .43, .69), (.92, s * .455, .6), (.92, s * .43, .47), (.965, s * .235, .47)], .0125, 'black', 'body', .055)
    tube([(.978, s * .235, .58), (.93, s * .45, .58)], .009, 'black', 'body')
    lathe([(0, -.03), (.03, -.028), (.036, 0), (.036, .006), (.03, .008)], (.975, s * .36, .632), 'x', 'black', 'body', 32)
    lathe([(.033, .006), (.03, .02), (.016, .03), (0, .033)], (.975, s * .36, .632), 'x', 'amber', 'body', 32)
tube([(.965, -.235, .42), (.965, .235, .42)], .011, 'black', 'body')

exec(compile(open(os.path.join(_D, 'studio.py'), encoding='utf-8').read(), 'studio.py', 'exec'))
