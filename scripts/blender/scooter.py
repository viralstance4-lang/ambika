"""Generic electric scooter for the e-bike pages, until the client sends real photos."""
import os
_D = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_D, 'kit.py'), encoding='utf-8').read(), 'kit.py', 'exec'))


def loft(sec, material, part='body', n=56, p=.62, angle=70):
    """Skin through superellipse sections (x, z, half width, half height), interpolated smoothly."""
    def at(u, k):
        t = u * (len(sec) - 1); i = min(int(t), len(sec) - 2); f = t - i
        g = lambda j: sec[max(0, min(len(sec) - 1, j))][k]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
    def fn(u, v):
        a = 2 * pi * v; q = lambda w_: math.copysign(abs(w_) ** p, w_)
        return (at(u, 0), max(.001, at(u, 2)) * q(math.cos(a)), at(u, 1) + max(.001, at(u, 3)) * q(math.sin(a)))
    return grid(fn, 70, n, material, part, angle=angle)

RX, FX, WZ = -.62, .67, .216
for x, part in ((RX, 'rear'), (FX, 'front')):
    e = wheel((x, 0, WZ), part, 'silver', .095); e.scale = (.92, .92, .92)
cyl((RX, 0, WZ), .098, .085, 'y', 'alu', 'rear', 64)
# rear body, seat, lights
loft([(-1.0, .735, .012, .008), (-.95, .73, .06, .03), (-.82, .70, .115, .065), (-.6, .645, .15, .115), (-.4, .585, .165, .16), (-.2, .53, .165, .185), (-.1, .51, .158, .182), (-.075, .51, .14, .165), (-.065, .51, .09, .11), (-.062, .51, .002, .002)], 'paint')
loft([(-.93, .715, .062, .012), (-.7, .635, .152, .02), (-.45, .56, .1685, .022), (-.2, .5, .1665, .02)], 'black')
loft([(-.9, .788, .03, .012), (-.84, .79, .1, .036), (-.62, .785, .14, .05), (-.42, .758, .148, .048), (-.22, .74, .13, .042), (-.07, .735, .08, .026), (-.05, .733, .002, .002)], 'rexine', p=.5)
tube([(-.6, -.155, .775), (-.88, -.13, .8), (-1.03, -.09, .835), (-1.03, .09, .835), (-.88, .13, .8), (-.6, .155, .775)], .011, 'black', 'body', .06)
loft([(-1.005, .712, .035, .012), (-.98, .708, .062, .017), (-.94, .7, .078, .017)], 'red')
for s in sides:
    tube([(-.93, s * .09, .66), (-.97, s * .15, .655)], .006, 'plastic', 'body')
    lathe([(0, -.022), (.017, -.015), (.02, .0), (.012, .02), (0, .024)], (-.975, s * .16, .655), 'x', 'amber', 'body', 28)
box((-.965, 0, .52), (.006, .2, .1), 'plate', 'body', .004, (0, .2, 0)); tube([(-.9, 0, .66), (-.95, 0, .5)], .014, 'plastic', 'body')
# floorboard and skirts
box((.14, 0, .305), (.56, .3, .06), 'plastic', 'body', .02); box((.15, 0, .339), (.44, .27, .008), 'mat', 'body', .003)
for i in range(9): box((-.03 + i * .045, 0, .344), (.012, .25, .005), 'mat', 'body', .002)
for s in sides:
    grid(lambda u, v, s=s: (lerp(-.2, .46, u), s * (.158 + .02 * math.sin(pi * v)), .262 + .075 * v + .1 * smooth(.75, 1, u) * v + .1 * smooth(.25, 0, u) * v), 40, 10, 'paint', 'body', solid=.006)
    tube([(-.12, s * .13, .27), (-.17, s * .2, .245)], .01, 'black', 'body')
# front apron and inner panel
def apron(off, k=1):
    def fn(u, v):
        y = lerp(-1, 1, u); a = abs(y)
        w_ = .205 - .075 * v ** 1.6 - .03 * (1 - smooth(0, .3, v))
        return (.545 - .2 * v + .05 * math.sin(pi * v) - .1 * k * a ** 2.2 + .018 * smooth(.3, .5, a) * (1 - smooth(.7, .95, a)) + off, y * w_, .3 + .68 * v)
    return fn
grid(apron(0), 60, 60, 'paint', 'body', solid=.008, angle=70); grid(apron(-.05, .75), 40, 40, 'plastic', 'body', solid=.008, angle=70)
def nose(u, v):
    y = lerp(-1, 1, u); p = Vector(apron(.004)(.5 + y * .13, .35 + v * .45)); return p
grid(nose, 16, 30, 'black', 'body', solid=.004)
emblem(.032, lambda u, v, d: Vector(apron(.0095 + d)(.5 + u * 3.2, .66 + v * 1.5)), 'yellow', 'body')
# head: cowl, lamp, handlebar
loft([(.2, 1.03, .03, .02), (.235, 1.035, .09, .045), (.32, 1.045, .125, .07), (.4, 1.03, .115, .07), (.45, 1.005, .085, .058), (.462, 1.0, .05, .035), (.464, 1.0, .002, .002)], 'paint', 'front')
lathe([(0, .03), (.03, .027), (.055, .016), (.066, 0), (.066, -.02)], (.462, 0, 1.0), 'x', 'lens', 'front', 56); lathe([(0, .012), (.05, .004), (.058, -.02)], (.462, 0, 1.0), 'x', 'silver', 'front', 56)
lathe([(0, .024), (.02, .02), (.022, .01)], (.462, 0, 1.0), 'x', 'bulb', 'front', 24)
lathe([(.066, -.02), (.073, -.012), (.073, .004), (.066, .008)], (.462, 0, 1.0), 'x', 'chrome', 'front', 56)
box((.262, 0, 1.098), (.1, .13, .02), 'plastic', 'front', .01, (0, -.35, 0)); box((.256, 0, 1.11), (.07, .095, .004), 'case', 'front', .002, (0, -.35, 0))
tube([(.2, -.345, 1.06), (.29, -.13, 1.07), (.29, .13, 1.07), (.2, .345, 1.06)], .011, 'chrome', 'front', .06)
for s in sides:
    tube([(.196, s * .355, 1.0595), (.238, s * .245, 1.065)], .0168, 'rubber', 'front')
    box((.252, s * .215, 1.067), (.04, .045, .034), 'plastic', 'front', .008)
    tube([(.27, s * .21, 1.067), (.29, s * .25, 1.06), (.25, s * .36, 1.052)], .005, 'alu', 'front', .03)
    tube([(.262, s * .2, 1.08), (.27, s * .23, 1.19), (.255, s * .29, 1.25)], .005, 'black', 'front', .04)
    lathe([(0, .012), (.026, .01), (.043, .002), (.047, -.008), (0, -.011)], (.25, s * .3, 1.29), 'x', 'plastic', 'front', 40); lathe([(0, -.0118), (.041, -.0118)], (.25, s * .3, 1.29), 'x', 'chrome', 'front', 40)
    # telescopic fork, rear arm, shock
    tube([(FX, s * .07, WZ), (.56, s * .07, .5)], .02, 'black', 'front'); tube([(.57, s * .07, .47), (.47, s * .07, .72)], .014, 'chrome', 'front')
    tube([(RX, s * .085, WZ), (-.25, s * .09, .3)], .018, 'black', 'rear')
    a, b = Vector((RX, s * .112, .26)), Vector((-.68, s * .118, .62)); tube([a, b], .009, 'chrome', 'rear')
    tube([a.lerp(b, .15 + .7 * i / 160) + Vector((math.cos(i / 20 * 2 * pi), math.sin(i / 20 * 2 * pi), 0)) * .021 for i in range(161)], .0045, 'chrome', 'rear', 0, res=3)
    lathe([(0, .02), (.018, .014), (.022, 0), (.018, -.01)], tuple(apron(.0)(.5 + s * .34, .86)), 'x', 'amber', 'body', 28)
box((.52, 0, .66), (.05, .17, .05), 'black', 'front', .01, (0, -.3, 0))
def fender(u, v):
    a = lerp(.25, 2.5, u); w_ = lerp(-1, 1, v); r_ = .25 - .03 * abs(w_) ** 3; return (FX + r_ * math.cos(a), w_ * .062 * min(1, .45 + 2.2 * u, .45 + 2.2 * (1 - u)), WZ + r_ * math.sin(a))
grid(fender, 50, 16, 'paint', 'front', solid=.003, angle=80)
def rfender(u, v):
    a = lerp(.9, 2.75, u); w_ = lerp(-1, 1, v); r_ = .25 - .02 * abs(w_) ** 3; return (RX + r_ * math.cos(a), w_ * .055, WZ + r_ * math.sin(a))
grid(rfender, 40, 12, 'plastic', 'rear', solid=.003, angle=80)
tube([(-.3, -.12, .27), (-.42, -.19, .02), (-.36, -.2, .012)], .009, 'black', 'rear', .03)
exec(compile(open(os.path.join(_D, 'studio.py'), encoding='utf-8').read(), 'studio.py', 'exec'))
