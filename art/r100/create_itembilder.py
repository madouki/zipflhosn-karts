"""Zipflhosn Karts R100: Item-Bilder als kleine 3D-Szenen (Cycles), alle mit demselben Licht, derselben Kontur und Groesse. Eigene Entwuerfe.
Aufruf: python3 art/r100/create_itembilder.py assets/items [nur,diese]"""
import os, sys, math
OUTD = sys.argv[1]; ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None; sys.argv = [sys.argv[0], OUTD]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = 1.6
from PIL import Image, ImageFilter
import numpy as np
os.makedirs(OUTD, exist_ok=True)
def M():
    mat('Teig', (.42, .14, .025), .28); mat('Gruen', (.03, .42, .07), .22); mat('Rot', (.72, .02, .015), .22); mat('Blau', (.02, .12, .75), .18); mat('Salz', (1, .98, .92), .3); mat('Gold', (1, .60, .10), .2, .9); mat('Gelb', (1, .66, .02), .3); mat('GelbH', (1, .88, .35), .4); mat('Braun', (.16, .06, .02), .5); mat('Weiss', (.95, .93, .88), .4); mat('Creme', (.92, .78, .55), .5)
    mat('Flamme', (1, .16, .01), .3, 0, (1, .13, .0), .9); mat('FlammeG', (1, .62, .04), .3, 0, (1, .50, .02), 1.4); mat('FlammeW', (1, .95, .7), .3, 0, (1, .85, .4), 1.8); mat('Bier', (1, .50, .03), .08, 0, (1, .38, .0), .25); mat('Schaum', (1, .97, .90), .55); mat('Stahl', (.30, .36, .48), .22, .8); mat('Dunkel', (.03, .03, .04), .35); mat('Wolke', (.24, .20, .46), .7); mat('WolkeH', (.45, .40, .72), .7)
    mat('Blitz', (1, .80, .08), .2, 0, (1, .62, .02), 1.2); mat('Kappe', (.26, .085, .025), .4); mat('Tinte', (.07, .03, .18), .1); mat('TinteH', (.25, .12, .50), .15); mat('Lila', (.25, .05, .55), .35); mat('LilaH', (.45, .16, .80), .35); mat('Igel', (.13, .05, .02), .55); mat('IgelH', (.48, .24, .08), .5); mat('Haut', (.90, .55, .30), .45); mat('Auge', (.01, .01, .012), .05); mat('Rosa', (.95, .30, .35), .4)
def br(c, s, m, r=.0, salt=True): # Brezn, Oeffnung nach unten, leicht gekippt
    n = 40; P = [(-.42, -.50, .10), (-.12, -.10, .15), (.26, .10, .05), (.72, .28, 0), (.74, .74, -.02), (.30, .92, 0), (.0, .62, 0)]
    def pt(p, mir=1): x, y = p[0] * mir, p[1] - .25; return (c[0] + (x * math.cos(r) - y * math.sin(r)) * s, c[1] + (x * math.sin(r) + y * math.cos(r)) * s, c[2] + p[2] * mir * s)
    # geschlossener Bogen unten, zwei Arme gekreuzt
    L = [(-.40, .80, .16), (-.12, .30, .14), (.22, -.02, .10), (.62, -.10, .0), (.92, .30, 0), (.80, .86, 0), (.40, 1.10, .0), (0, .90, .0)]
    A = [pt((-p[0] * 1.0, 1.0 - p[1], p[2])) for p in L]; B = [pt((p[0] * 1.0, 1.0 - p[1], -p[2] * .2)) for p in L]
    tube(m, A, [.13 * s, .16 * s, .17 * s, .20 * s, .22 * s, .24 * s, .26 * s, .27 * s], 14, 8); tube(m, B, [.13 * s, .16 * s, .17 * s, .20 * s, .22 * s, .24 * s, .26 * s, .27 * s], 14, 8)
    if salt:
        for i, (x, y) in enumerate(((.05, .04), (-.3, -.08), (.38, -.1), (-.62, .08), (.7, .1), (-.86, .5), (.88, .55), (-.62, .98), (.6, 1.0), (.18, -.02))): q = pt((x, y, 0)); box('Salz', (q[0], q[1], q[2] + .235 * s), (.085 * s, .085 * s, .07 * s), (i, i * 2, i), .01)
def flame(c, s):
    for m, k, z, h in (('Flamme', 1, 0, 1), ('FlammeG', .66, .34, .74), ('FlammeW', .36, .60, .46)): lathe(m, [(0, -.62), (.34, -.58), (.56, -.34), (.60, -.04), (.50, .26), (.32, .56), (.15, .84), (0, 1.12)], (c[0], c[1] - (1 - h) * .28 * s, c[2] + z * s), 28, sc=(1, .7), fn=lambda a, r, y, k=k, h=h: (r * k * s * (1 + .10 * math.sin(3 * a + y * 4)), y * s * h)) if False else lathe(m, [(0, -.62 * h * s), (.34 * k * s, -.58 * h * s), (.56 * k * s, -.34 * h * s), (.60 * k * s, -.04 * h * s), (.50 * k * s, .26 * h * s), (.32 * k * s, .56 * h * s), (.15 * k * s, .84 * h * s), (0, 1.12 * h * s)], (c[0], c[1] - (1 - h) * .30 * s, c[2] + z * s), 28)
    for q in (-1, 1): lathe('Flamme', [(0, -.4 * s), (.22 * s, -.3 * s), (.26 * s, -.05 * s), (.16 * s, .25 * s), (0, .62 * s)], (c[0] + q * .48 * s, c[1] - .12 * s, c[2]), 20, ro=(0, 0, -q * .30))
def coin(c, r, ro): lathe('Gold', [(0, -.09 * r / .4), (r * .9, -.09 * r / .4), (r, -.05), (r, .05), (r * .9, .09 * r / .4), (r * .84, .05 * r / .4), (0, .05 * r / .4)], c, 40, ro=ro)
def face(y, z, s, d=.24):
    for q in (-1, 1): ball('Auge', (q * d, y, z), (.075 * s, .12 * s, .05 * s)); ball('Weiss', (q * d - .025, y + .05 * s, z + .045 * s), .028 * s)
def GM(): mat('KrautD', (.05, .24, .035), .6); mat('Kraut', (.17, .46, .06), .5); mat('KrautH', (.44, .70, .20), .5); mat('Rippe', (.78, .90, .55), .5); mat('RadR', (.80, .015, .08), .25); mat('RadW', (.97, .94, .92), .35); mat('BlattG', (.06, .36, .05), .7)
def huelle(m, a, tilt, r, w, h): # gewoelbtes Kohlblatt auf der Kugel
    n, k = 7, 6; v = []; f = []
    for i in range(n + 1):
        t = i / n; el = -1.15 + t * h
        for j in range(k + 1): u = j / k * 2 - 1; ww = w * math.sin(math.pi * min(.97, .12 + t * .86)) ** .6; aa = a + u * ww; rr = r + .035 * u * u + (.09 * t ** 3) + .018 * math.sin(u * 9 + t * 6); v.append((math.cos(el) * math.cos(aa) * rr, math.sin(el + tilt * 0) * rr, math.cos(el) * math.sin(aa) * rr))
    for i in range(n):
        for j in range(k): q = i * (k + 1) + j; f += [(q, q + 1, q + k + 2, q + k + 1), (q + k + 1, q + k + 2, q + 1, q)]
    mesh(v, f, m); tube('Rippe', [v[i * (k + 1) + k // 2] for i in range(n)], [.05, .042, .034, .026, .018, .012, .006], 5, 2)
def I_kraut_(): ball('KrautH', (0, .03, 0), .50, 16, 11); [huelle('KrautH', i * 1.257 + .3, 0, .53, .75, 2.35) for i in range(5)]; [huelle('Kraut', i * 1.047, 0, .58, .70, 2.0) for i in range(6)]; [huelle('KrautD', i * 1.257 + .5, 0, .63, .72, 1.55) for i in range(5)]; lathe('Rippe', [(0, -.72), (.15, -.72), (.18, -.55), (0, -.5)], (0, 0, 0), 9)
def I_radi_():
    lathe('RadR', [(0, .50), (.18, .48), (.42, .34), (.55, .08), (.52, -.16), (.36, -.38)], (0, 0, 0), 24); lathe('RadW', [(.36, -.38), (.20, -.52), (.09, -.68), (.03, -.90), (0, -1.0)], (0, 0, 0), 16)
    for i in range(6): a = i * 1.047; c, s = math.cos(a), math.sin(a); tube('BlattG', [(c * .06, .46, s * .06), (c * .18, .72, s * .18), (c * .42, .96, s * .42), (c * .62, .92, s * .62)], [.05, .09, .15, .02], 7, 4)
def dreimal(fn, ro):
    alt = set(bpy.data.objects); fn(); neu = [o for o in bpy.data.objects if o not in alt]; sc = bpy.context.scene
    for k, (x, y, z, w) in enumerate(((0, .62, -.35, .1), (-.72, -.42, .15, .35), (.72, -.42, .3, -.35))):
        M_ = Matrix.Translation(G((x, y, z))) @ Matrix.Rotation(w, 4, 'Y') @ Matrix.Rotation(k * 2.1, 4, 'Z') @ Matrix.Scale(ro, 4)
        for o in neu: c = o.copy(); sc.collection.objects.link(c); c.matrix_world = M_ @ o.matrix_world
    for o in neu: bpy.data.objects.remove(o)
def I_boost(): flame((0, -.15, 0), 1.1)
def I_triple(): flame((-.55, -.32, -.3), .78); flame((.55, -.32, -.3), .78); flame((0, .05, .35), .86)
def I_shell(): br((0, -.15, 0), .92, 'Teig'); [tube('Rot', [(math.cos(a) * 1.16, math.sin(a) * 1.16, -.2), (math.cos(a) * .92, math.sin(a) * .92, .0)], [.10, .05], 10, 1) for a in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4)]
def trio(m): br((0, .36, -.15), .60, m); br((-.56, -.62, .1), .56, m, .14); br((.56, -.62, .25), .56, m, -.14)
def I_green3(): GM(); dreimal(I_kraut_, .95)
def I_red3(): GM(); dreimal(I_radi_, .98)
def I_blue():
    br((0, -.38, 0), .84, 'Blau'); lathe('Gold', [(.44, 0), (.47, .06), (.44, .12), (.42, .3), (.40, .3), (.41, 0)], (0, .56, .05), 30)
    for i in range(7): a = i * math.tau / 7 + math.pi / 2; lathe('Gold', [(.12, 0), (.05, .22), (0, .34)], (math.cos(a) * .40, .78, .05 + math.sin(a) * .40), 10); ball('Rot', (math.cos(a) * .40, 1.15, .05 + math.sin(a) * .40), .055)
def I_banana():
    for a, l in ((-1.05, 1), (1.05, 1), (0, .9)):
        P = [(0, .55, 0), (math.sin(a) * .42, .32, .25), (math.sin(a) * .85, -.25, .38 + (a == 0) * .3), (math.sin(a) * 1.18, -.70, .42 + (a == 0) * .3)]
        if a == 0: P = [(0, .55, 0), (0, .25, .45), (0, -.35, .72), (0, -.82, .80)]
        tube('Gelb', P, [.17, .27, .23, .06], 14, 8); tube('GelbH', [(x * .97, y - .05, z + .12) for x, y, z in P[1:]], [.17, .15, .03], 10, 8)
    tube('Gelb', [(0, .45, 0), (0, .80, -.03), (.05, 1.0, -.03)], [.18, .11, .08], 12, 4); ball('Braun', (.05, 1.04, -.03), (.085, .05, .085))
def I_shield():
    lathe('Bier', [(0, -.95), (.62, -.95), (.68, -.85), (.66, .42), (0, .42)], (-.14, 0, 0), 36); [torus('Weiss', (-.14, y, 0), .68, .05, None, 36, 8) for y in (-.92, .36)]
    for i in range(9): a = i * math.tau / 9; tube('Weiss', [(-.14 + math.cos(a) * .69, -.8, math.sin(a) * .69), (-.14 + math.cos(a) * .69, .26, math.sin(a) * .69)], .035, 8, 1)
    tube('Weiss', [(.50, .16, .1), (.95, .16, .1), (1.04, -.25, .1), (.92, -.66, .1), (.50, -.66, .1)], .10, 12, 8)
    for i in range(14): a = i * math.tau / 9 * 1.02; r = .46 if i < 9 else .18; ball('Schaum', (-.14 + math.cos(a) * r, .56 + (i % 3) * .06 + (i >= 9) * .18, math.sin(a) * r), .27 + (i % 2) * .04)
    ball('Schaum', (-.72, .30, .28), (.12, .24, .12)); ball('Schaum', (.02, .22, .66), (.13, .28, .1))
def I_bomb(): # Waldpilz mit Lunte
    lathe('Creme', [(0, -.95), (.40, -.92), (.50, -.70), (.44, -.35), (.36, 0), (0, .05)], (0, 0, 0), 30); lathe('Kappe', [(0, .82), (.35, .78), (.68, .58), (.92, .25), (.98, .0), (.90, -.10), (.55, -.06), (.3, 0), (0, 0)], (0, 0, 0), 40); [torus('Creme', (0, -.055, 0), r, .02, None, 36, 5) for r in (.45, .6, .75)]
    tube('Weiss', [(0, .78, 0), (.10, 1.0, .02), (.32, 1.06, .04)], .05, 10, 6); [ball('FlammeG', (.36 + math.cos(a) * .10, 1.08 + math.sin(a) * .10, .06), .06) for a in range(6)]; ball('FlammeW', (.36, 1.08, .1), .10); lathe('Creme', [(0, -.95), (.22, -.93), (.27, -.80), (.20, -.45), (0, -.42)], (.62, 0, .42), 22); lathe('Kappe', [(0, -.12), (.26, -.18), (.42, -.36), (.44, -.48), (.36, -.52), (0, -.46)], (.62, 0, .42), 28); [tube('Laub' if 'Laub' in S else 'Gruen', [(x, -.95, z), (x * 1.12, -.62, z + .1)], [.05, .008], 7, 2) for x, z in ((-.62, .3), (-.74, .1), (-.5, .45), (.95, .3))]
def I_storm():
    for x, y, z, r in ((-.62, .25, 0, .42), (0, .42, .05, .58), (.60, .28, 0, .44), (-.25, .10, .3, .42), (.28, .10, .3, .42), (0, .08, 0, .5)): ball('Wolke' if z < .2 else 'WolkeH', (x, y, z), r)
    v = [(.10, -.02), (-.34, -.56), (-.04, -.56), (-.22, -1.10), (.38, -.40), (.08, -.40), (.32, -.02)]; n = 7; mesh([(x, y, .45) for x, y in v] + [(x, y, .25) for x, y in v], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'Blitz', False); [ball('Blau', (x, -.62, .2), (.07, .13, .07)) for x in (-.62, .66)]
def I_mega(): # Riesenknoedel mit Pfeil nach oben
    ball('Creme', (0, -.38, 0), (.92, .74, .85), 40, 26, None); [ball('Gruen', (math.sin(i * 2.4) * .78, -.38 + math.cos(i * 1.7) * .5, .85 * math.sqrt(max(0, 1 - (math.sin(i * 2.4) * .78 / .92) ** 2 - (math.cos(i * 1.7) * .5 / .74) ** 2))), (.05, .035, .03)) for i in range(14)]
    v = [(0, 1.15), (.52, .62), (.22, .62), (.22, .22), (-.22, .22), (-.22, .62), (-.52, .62)]; n = 7; o = mesh([(x, y, .32) for x, y in v] + [(x, y, .02) for x, y in v], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'Rot', False); clean(o); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 3; face(-.30, .80, 1.2, .26)
def I_ink(): # Tintenfass mit Feder
    lathe('Tinte', [(0, -.92), (.70, -.92), (.80, -.80), (.78, -.25), (.50, .05), (.36, .12), (.36, .30), (.46, .34), (.46, .46), (.30, .46), (.28, .3), (0, .3)], (-.10, 0, 0), 40); lathe('Creme', [(.80, -.72), (.815, -.70), (.80, -.36), (.79, -.36)], (-.10, 0, 0), 40); ball('TinteH', (-.10, .32, 0), (.30, .06, .30))
    tube('Weiss', [(.0, .2, .1), (.30, .75, .12), (.72, 1.12, .1)], [.035, .035, .015], 8, 6); v = [(.18, .55, .11), (.30, .98, .1), (.62, 1.22, .1), (.86, 1.24, .1), (.84, .98, .1), (.62, .70, .11), (.36, .56, .11)]; o = mesh(v, [tuple(range(7))], 'WolkeH', False); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .06
    [ball('Tinte', (x, y, z), (r, r * .45, r)) for x, y, z, r in ((.72, -.92, .4, .26), (.98, -.93, .1, .13), (-.85, -.92, .5, .2))]
def I_fake(): # Ueberraschungskiste mit Fletschgrinsen
    box('Lila', (0, -.25, 0), (1.35, 1.15, 1.2), None, .10); box('LilaH', (0, .42, -.05), (1.5, .26, 1.34), (-.10, 0, 0), .08); [box('Gold', (x, -.25, .02), (.16, 1.18, 1.24), None, .03) for x in (-.55, .55)]; [ball('Auge' if k else 'Blitz', (q * .24, -.05, .60 + k * .05), (.13 - k * .06, .15 - k * .04, .05)) for q in (-1, 1) for k in (0, 1)]
    box('Dunkel', (0, -.48, .60), (.72, .28, .06), None, .02); [lathe('Weiss', [(.055, 0), (0, .15)], (-.29 + i * .115, -.36 if i % 2 else -.61, .645), 4, ro=(math.pi if i % 2 else 0, 0, 0)) for i in range(6)]; [lathe('Lila', [(.13, 0), (.10, .2), (0, .42)], (q * .52, .54, 0), 14, ro=(0, 0, -q * .4)) for q in (-1, 1)]
def I_spiky(): # Igel
    ball('Igel', (0, -.05, -.15), (.92, .82, .78), 30, 20)
    for i in range(150):
        y = 1 - 2 * (i + .5) / 150; a = i * 2.39996; r = math.sqrt(1 - y * y); d = Vector((math.cos(a) * r, y, math.sin(a) * r))
        if d.z > .55 and d.y < .45 or d.y < -.62: continue
        p = Vector((d.x * .88, -.05 + d.y * .78, -.15 + d.z * .74)); q = p + Vector((d.x, d.y + .18, d.z)) * .36; tube('IgelH', [p, q], [.075, .006], 7, 1)
    ball('Haut', (0, -.28, .46), (.56, .46, .30)); ball('Haut', (0, -.32, .80), (.22, .18, .22)); ball('Auge', (0, -.26, 1.02), .09); face(-.10, .74, 1.1, .24); [ball('Haut', (q * .52, .16, .42), (.15, .17, .08)) for q in (-1, 1)]; [ball('Haut', (q * .36, -.84, .35), (.18, .10, .24)) for q in (-1, 1)]; [ball('Rosa', (q * .38, -.32, .73), (.08, .055, .03)) for q in (-1, 1)]
def I_coins():
    for c, r, ro in (((-.42, -.52, 0), .56, (1.35, 0, .25)), ((.52, -.42, .15), .56, (1.35, 0, -.25)), ((0, .48, .1), .62, (1.45, 0, 0))): coin(c, r, ro)
    br((0, .40, .24), .34, 'Teig', salt=False); br((-.44, -.60, .22), .28, 'Teig', .2, False); br((.50, -.50, .36), .28, 'Teig', -.2, False)
def I_cannon(): # Boellerkanone
    d = Vector((.76, .62, .22)).normalized(); P = [Vector((-.55, -.42, 0)) + d * t for t in (0, .5, 1.0, 1.55)]; tube('Stahl', P, [.42, .40, .34, .32], 26, 4); [ball('Stahl', P[0] - d * .12, .40), ball('Gold', P[0] - d * .55, .12)]; [tube('Gold', [P[0] + d * (t - .05), P[0] + d * (t + .07)], r, 26, 1) for t, r in ((.25, .435), (.85, .385), (1.5, .39))]; tube('Dunkel', [P[3] + d * .001, P[3] + d * .012], .25, 22, 1)
    for z in (-.42, .50): torus('Holz' if 'Holz' in S else 'Braun', (-.28, -.55, z), .42, .085, (math.pi / 2, 0, 0), 30, 9); [tube('Teig', [(-.28 + math.cos(a) * .42, -.55 + math.sin(a) * .42, z), (-.28 - math.cos(a) * .42, -.55 - math.sin(a) * .42, z)], .045, 8, 1) for a in (0, math.pi / 3, 2 * math.pi / 3)]; ball('Gold', (-.28, -.55, z + (.06 if z > 0 else -.06)), .11)
    [ball(m, P[3] + d * t + Vector((x, y, 0)), r) for m, t, x, y, r in (('Flamme', .22, 0, 0, .20), ('FlammeG', .30, -.12, .16, .13), ('FlammeG', .32, .14, -.12, .12), ('Gelb', .52, .0, .05, .08))]
L = [n[2:] for n in dir() if n.startswith('I_') and not n.endswith('_')]
for n in L:
    if ONLY and n not in ONLY: continue
    reset(); M(); globals()['I_' + n](); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 40; sc.cycles.use_denoising = False; sc.render.resolution_x = sc.render.resolution_y = 384; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; sc.cycles.max_bounces = 5
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.80, .88, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    for loc, e, col, sz in (((-3.2, -4, 4.5), 420, (1, .96, .88), 2.2), ((4, -2.5, 1), 130, (.65, .8, 1), 3), ((1.5, 4, 3.5), 380, (1, .85, .7), 2)):
        l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'AREA')); l.data.energy = e; l.data.color = col; l.data.size = sz; l.location = loc; l.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(l)
    cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; bpy.context.view_layer.update()
    R_ = Vector((.28, -1, .34)).normalized(); cam.rotation_euler = (-R_).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); mi = cam.matrix_world.to_3x3().inverted(); pts = [mi @ (o.matrix_world @ v.co) for o in bpy.data.objects if o.type == 'MESH' for v in o.data.vertices]
    x0, x1, y0, y1 = min(p.x for p in pts), max(p.x for p in pts), min(p.y for p in pts), max(p.y for p in pts); cam.data.ortho_scale = max(x1 - x0, y1 - y0) * 1.14; cam.location = cam.matrix_world.to_3x3() @ Vector(((x0 + x1) / 2, (y0 + y1) / 2, 9))
    f = f'/tmp/it_{n}.png'; sc.render.filepath = f; bpy.ops.render.render(write_still=True)
    im = Image.open(f).convert('RGBA').filter(ImageFilter.MedianFilter(3)); a = im.split()[3]; o = a
    for _ in range(3): o = o.filter(ImageFilter.MaxFilter(5))
    o = o.filter(ImageFilter.GaussianBlur(1.2)); base = Image.new('RGBA', im.size, (24, 14, 52, 0)); base.putalpha(o); base.alpha_composite(im); base.resize((160, 160), Image.LANCZOS).save(f'{OUTD}/{n}.webp', quality=88, method=6)
