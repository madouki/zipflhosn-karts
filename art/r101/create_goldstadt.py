"""Zipflhosn Karts R101: Goldgraeberstadt fuer Strecke 2 - Saloon, Laden, Bank, Wasserturm, Windrad, Foerderturm, Goldmuehle zum Durchfahren, Goldlore, Fass, Geysir.
Eigene Entwuerfe. y oben, +z zur Strasse (Muehle: Strasse entlang z). Aufruf: python3 art/r101/create_goldstadt.py [Ziel] [Rundung]"""
import os, sys, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .6 * F; LOW = F < .8; rnd = random.Random(11); _box = box
def box(m, c, s, ro=None, bev=.04):
    o = _box(m, c, s, ro, bev)
    if LOW or max(s) < 1.6 or min(s) < .1: o.modifiers.clear()
    else: o.modifiers['b'].segments = 1
    return o
reset()
mat('Holz', (.36, .17, .07), .85); mat('HolzH', (.55, .31, .14), .85); mat('HolzD', (.15, .065, .03), .9); mat('Tuerkis', (.07, .36, .36), .75); mat('Rot', (.55, .07, .04), .75); mat('Creme', (.86, .70, .45), .85); mat('Senf', (.80, .47, .09), .8); mat('Blech', (.42, .36, .32), .5, .5); mat('Rost', (.36, .13, .05), .8, .2)
mat('Fenster', (1, .80, .42), .25, 0, (1, .58, .18), .6); mat('Lampe', (1, .85, .5), .3, 0, (1, .66, .22), 2.4); mat('Gold', (1, .60, .09), .25, .85); mat('Dunkel', (.035, .025, .02), .9); mat('Stein', (.52, .26, .14), .95); mat('SteinH', (.72, .42, .24), .95); mat('Wasser', (.10, .55, .62), .1); mat('Weiss', (.92, .88, .78), .8); mat('Kaktus', (.12, .33, .12), .8); mat('Bluete', (.95, .18, .40), .6); mat('Eisen', (.06, .055, .06), .5, .6)
def planks(m, w, y0, y1, z, d=.14, k=.5): # senkrechte Bretterwand
    n = int(w / k)
    for i in range(n): box(m[i % len(m)], (-w / 2 + (i + .5) * w / n, (y0 + y1) / 2, z), (w / n * .96, y1 - y0, d + (i * 7 % 3) * .03), None, .02)
def win(x, y, z, w=1.1, h=1.5, m='Creme'): box(m, (x, y, z + .05), (w + .3, h + .3, .12), None, .02); box('Fenster', (x, y, z + .1), (w, h, .08), None, .01); box(m, (x, y, z + .15), (.08, h, .05), None, .01); box(m, (x, y, z + .15), (w, .08, .05), None, .01); box(m, (x, y + h / 2 + .24, z + .12), (w + .6, .16, .3), None, .02)
def barrel(c, s=1., m='HolzH'): lathe(m, [(0, 0), (.42 * s, 0), (.53 * s, .35 * s), (.55 * s, .6 * s), (.53 * s, .85 * s), (.42 * s, 1.2 * s), (0, 1.2 * s)], c, 14); [torus('Eisen', (c[0], c[1] + y * s, c[2]), .53 * s, .035 * s, None, 16, 4) for y in (.3, .9)]
def lamp(x, y, z): tube('Eisen', [(x, y + .5, z - .3), (x, y + .5, z), (x, y + .25, z)], .035, 4, 1); lathe('Lampe', [(0, -.1), (.13, -.05), (.17, .2), (0, .22)], (x, y, z), 7); lathe('Eisen', [(.22, .2), (0, .38)], (x, y, z), 7)
def house(name, w, h, col, trim, front, sign):
    D_ = 8.5; box('HolzD', (0, .25, .8), (w + .6, .5, D_ + 2.6), None, .05); box(col, (0, h / 2 + .4, -.6), (w - .3, h, D_ - .6), None, .03); [box('HolzD', (s * (w / 2 - .1), 1.2 + i * .9, -.6), (.12, .06, D_ - .6), None, .01) for s in (-1, 1) for i in range(int(h / .9))]
    planks([col, col, col], w, .5, h + .4, D_ / 2 - .9); box('Holz', (0, h + .35, -.6), (w + .4, .25, D_ + .2), None, .03)
    n = len(front) # Scheinfassade: gestufte Silhouette
    for i, (x0, x1, top) in enumerate(front): box(col, ((x0 + x1) / 2, (h + top) / 2 + .2, D_ / 2 - .85), (x1 - x0, top - h + .3, .3), None, .03); box(trim, ((x0 + x1) / 2, top + .42, D_ / 2 - .8), (x1 - x0 + .35, .3, .62), None, .04)
    ph = 3.7; box('Holz', (0, ph, D_ / 2 + .6), (w + .5, .18, 2.9), (.09, 0, 0), .03) # Vordach mit Pfosten
    for i in range(5): x = -w / 2 + .3 + i * (w - .6) / 4; box(trim, (x, ph / 2 + .1, D_ / 2 + 1.75), (.22, ph - .5, .22), None, .03); [tube(trim, [(x, ph - .9, D_ / 2 + 1.75), (x + q * .55, ph - .15, D_ / 2 + 1.75)], .06, 5, 1) for q in (-1, 1)]
    for s in (-1, 1): [tube(trim, [(s * (w / 2 - .3), y, D_ / 2 + 1.75), (s * w * .23, y, D_ / 2 + 1.75)], .05, 5, 1) for y in (.95, 1.35)]
    lamp(-1.4, 2.8, D_ / 2 - .3); lamp(1.4, 2.8, D_ / 2 - .3)
    for i in range(3): box('HolzH', (0, .1 + i * .0, D_ / 2 + 2.3), (2.2, .24, .6), None, .03)
    sign(D_ / 2 - .6)
def s_saloon(z): # Schild: Masskrug zwischen Sternen
    box('HolzD', (0, 8.1, z), (6.4, 1.8, .16), None, .05); box('Creme', (0, 8.1, z + .05), (6.0, 1.45, .14), None, .04); lathe('Senf', [(0, -.5), (.38, -.5), (.38, .32), (0, .32)], (0, 8.05, z + .28), 12); [ball('Weiss', (x, 8.45, z + .3), .22, 8, 6) for x in (-.24, 0, .24)]; tube('Senf', [(.38, 8.3, z + .28), (.68, 8.25, z + .28), (.66, 7.8, z + .28), (.38, 7.75, z + .28)], .07, 6, 3)
    [ball('Gold', (s * 1.9, 8.1, z + .2), (.42, .32, .18), 8, 6) for s in (-1, 1)]
    [box('Holz', (s * .55, 1.75, z - .15), (1.0, 1.5, .1), (0, s * .5, 0), .03) for s in (-1, 1)]; box('Dunkel', (0, 1.8, z - .28), (2.3, 2.7, .1), None, .02); [win(x, 2.1, z - .3, 1.5, 1.7, 'Creme') for x in (-3.7, 3.7)]; [win(x, 5.5, z - .3, 1.1, 1.5, 'Creme') for x in (-3.6, 0, 3.6)]; [barrel((x, .5, z + .8), .95) for x in (-5.0, 5.0)]
house('S', 12, 6.6, 'Tuerkis', 'Creme', [(-6, -3.6, 7.3), (-3.6, 3.6, 9.4), (3.6, 6, 7.3)], s_saloon); finish('GS_Saloon')
def s_laden(z):
    box('HolzD', (0, 6.35, z), (5.4, 1.4, .16), None, .05); box('Weiss', (0, 6.35, z + .05), (5.0, 1.1, .14), None, .04); tube('HolzH', [(-1.3, 6.0, z + .2), (.9, 6.75, z + .2)], .07, 6, 1); tube('Eisen', [(.45, 7.0, z + .2), (.95, 6.78, z + .2), (1.15, 6.25, z + .2)], [.03, .1, .03], 6, 4); ball('Gold', (-1.7, 6.3, z + .2), (.32, .24, .15), 7, 5); ball('Gold', (1.75, 6.25, z + .2), (.25, .28, .15), 7, 5)
    box('Holz', (0, 1.7, z - .2), (1.4, 2.5, .12), None, .03); [win(x, 2.1, z - .3, 1.9, 1.6, 'Weiss') for x in (-3.1, 3.1)]
    for x, m in ((-4.2, 'Senf'), (-3.6, 'Creme'), (-3.9, 'Rot')): ball(m, (x, .95 + (m == 'Rot') * .6, z + 1.0), (.42, .45, .36), 9, 6)
    [box('HolzH', (3.6 + q * .5, .95 + (q == 0) * .9, z + 1.0), (.9, .9, .9), (0, q * .2, 0), .04) for q in (-1, 0, 1)]
house('L', 10.4, 4.7, 'Senf', 'Weiss', [(-5.2, 5.2, 7.4)], s_laden); finish('GS_Laden')
def s_bank(z):
    lathe('Gold', [(0, -.1), (.85, -.1), (.95, 0), (.85, .1), (0, .1)], (0, 7.6, z + .1), 26, ro=(math.pi / 2, 0, 0)); torus('Creme', (0, 7.6, z + .22), .62, .05, (math.pi / 2, 0, 0), 22, 5); ball('Gold', (0, 7.6, z + .25), (.3, .22, .12), 7, 5)
    box('Dunkel', (0, 1.8, z - .25), (1.9, 2.8, .1), None, .02); lathe('Blech', [(0, -.1), (.95, -.1), (.95, .1), (0, .1)], (0, 1.85, z - .15), 22, ro=(math.pi / 2, 0, 0)); [tube('Gold', [(-math.cos(a) * .5, 1.85 - math.sin(a) * .5, z), (math.cos(a) * .5, 1.85 + math.sin(a) * .5, z)], .045, 5, 1) for a in (0, 1.05, 2.1)]; [win(x, 2.2, z - .3, 1.0, 1.9, 'Creme') for x in (-3.4, 3.4)]; [box('Eisen', (x + q * .25, 2.2, z - .05), (.05, 1.9, .05), None, .01) for x in (-3.4, 3.4) for q in (-1, 0, 1)]
house('B', 9.6, 5.2, 'Rot', 'Creme', [(-4.8, -2.4, 6.0), (-2.4, 2.4, 8.7), (2.4, 4.8, 6.0)], s_bank); finish('GS_Bank')
# ------------------------------------------------------------------ Wasserturm
for x in (-1, 1):
    for z in (-1, 1): tube('Holz', [(x * 2.6, 0, z * 2.6), (x * 1.7, 7.2, z * 1.7)], .2, 6, 1)
for y, r in ((2.2, 2.35), (4.8, 2.0)):
    for a in range(4): p = [(r, y, r), (-r, y, r), (-r, y, -r), (r, y, -r)]; tube('Holz', [p[a], p[(a + 1) % 4]], .12, 5, 1); q = p[(a + 1) % 4]; k = (r - .33) / r; tube('HolzD', [p[a], (q[0] * k, y + 2.3, q[2] * k)], .07, 4, 1)
box('HolzD', (0, 7.3, 0), (5.2, .3, 5.2), None, .04)
for i in range(22): a = i * math.tau / 22; box(('HolzH', 'Holz', 'HolzH')[i % 3], (math.cos(a) * 2.35, 9.2, math.sin(a) * 2.35), (.12, 3.6, .66), (0, -a, 0), .02)
[torus('Eisen', (0, y, 0), 2.44, .06, None, 26, 4) for y in (8.0, 9.3, 10.5)]; lathe('Rost', [(2.8, 0), (2.6, .12), (0, 1.9)], (0, 11.0, 0), 22); ball('Gold', (0, 13.0, 0), .22, 8, 6); tube('Eisen', [(0, 7.6, 2.3), (0, 7.0, 3.1), (0, 5.6, 3.3)], .16, 7, 3); finish('GS_Wasserturm')
# ------------------------------------------------------------------ Windrad: Turm und Rad einzeln (dreht im Spiel)
for x in (-1, 1):
    for z in (-1, 1): tube('Blech', [(x * 1.5, 0, z * 1.5), (x * .28, 10.6, z * .28)], .1, 5, 1)
for i in range(4): y = 1.2 + i * 2.5; r = 1.5 - y * .115; p = [(r, y, r), (-r, y, r), (-r, y, -r), (r, y, -r)]; [tube('Blech', [p[a], p[(a + 1) % 4]], .06, 4, 1) for a in range(4)]
box('Rost', (0, 11, -.3), (.6, .6, 1.4), None, .05); mesh([(0, 10.9, -1), (0, 12.2, -3.2), (0, 10.0, -3.2), (0, 11.1, -1)], [(0, 1, 2), (3, 2, 1)], 'Rot', False); lathe('Stein', [(0, 0), (1.5, 0), (1.5, .8), (1.3, .8), (1.3, .5), (0, .5)], (2.6, 0, 1), 16); lathe('Wasser', [(1.3, .62), (0, .62)], (2.6, 0, 1), 16); finish('GS_Windrad')
ball('Gold', (0, 0, .1), .3, 9, 6); torus('Eisen', (0, 0, 0), 1.9, .04, (math.pi / 2, 0, 0), 26, 4)
for i in range(14): a = i * math.tau / 14; c = lambda r, w, z: (math.cos(a + w) * r, math.sin(a + w) * r, z); mesh([c(.5, -.12, .0), c(2.5, -.13, -.12), c(2.5, .10, .12), c(.5, .1, .08)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'Weiss' if i % 2 else 'Rot', False)
finish('GS_Rad')
# ------------------------------------------------------------------ Foerderturm der Mine
for x in (-1, 1):
    for z, t in ((-3.2, -1.2), (3.2, 1.2)): tube('Holz', [(x * 3.4, 0, z), (x * 1.5, 14, t)], .3, 6, 1)
for i in range(4): y = 1.5 + i * 3.3; k = y / 14; rx = 3.4 - 1.9 * k; rz = 3.2 - 2.0 * k; p = [(rx, y, rz), (-rx, y, rz), (-rx, y, -rz), (rx, y, -rz)]; [tube('Holz', [p[a], p[(a + 1) % 4]], .17, 5, 1) for a in range(4)]; k2 = (y + 3.2) / 14; q = [(3.4 - 1.9 * k2, y + 3.2, 3.2 - 2 * k2), (-3.4 + 1.9 * k2, y + 3.2, 3.2 - 2 * k2)]; tube('HolzD', [p[0], q[1]], .1, 4, 1); tube('HolzD', [p[1], q[0]], .1, 4, 1)
[torus('Eisen', (x, 15, 0), 1.6, .13, (0, 0, math.pi / 2), 24, 5) for x in (-.5, .5)]; [tube('Eisen', [(0, 15 - math.cos(a) * 1.6, math.sin(a) * 1.6), (0, 15 + math.cos(a) * 1.6, -math.sin(a) * 1.6)], .06, 4, 1) for a in (0, .8, 1.57, 2.36)]; box('Rost', (0, 17.3, 0), (4.6, .18, 5), (0, 0, .0), .04); [box('Holz', (x * 1.8, 16, t), (.2, 2.6, .2), None, .02) for x in (-1, 1) for t in (-1.6, 1.6)]
planks(['Holz', 'HolzD', 'HolzH'], 7, 0, 4.6, -4.4); box('Holz', (0, 2.3, -7), (7, 4.6, 5), None, .04); box('Rost', (0, 5.0, -6.9), (7.8, .2, 6.4), (-.18, 0, 0), .04); box('Dunkel', (0, 1.8, -4.28), (2.4, 3.4, .1), None, .02); [ball('Gold' if i % 3 == 0 else 'Stein', (4.8 + rnd.random() * 2.4, .3 + rnd.random() * .7, -3 + rnd.random() * 3), .35 + rnd.random() * .5, 7, 5) for i in range(16)]; tube('Eisen', [(0, 16.6, 0), (0, .5, 0)], .05, 4, 1); finish('GS_Foerderturm')
# ------------------------------------------------------------------ Goldmuehle zum Durchfahren: Halle 24 m breit, 34 m lang mit Rinnen, Zahnraedern und Lampen
W, LZ = 12.2, 34
for s in (-1, 1):
    for i in range(18): z = -LZ / 2 + (i + .5) * LZ / 18; g = i % 6 in (2, 3); [box(('Holz', 'HolzH', 'HolzD')[i % 3], (s * W, y, z), (.16, h, LZ / 18 * .95), None, .02) for y, h in (((.9, 1.8), (6.6, 2.2)) if g else ((3.85, 7.7),))]
    for i in range(7): z = -LZ / 2 + i * LZ / 6; box('HolzD', (s * (W - .25), 4.2, z), (.45, 8.4, .5), None, .05); tube('HolzD', [(s * (W - .3), 6.0, z), (s * (W - 3.0), 9.0, z)], .16, 5, 1)
    for k in range(6): # Dach: Wellblechbahnen, jede dritte ein Oberlicht
        u0 = k / 6; u1 = (k + 1) / 6; xa, ya = s * (W + .8) * (1 - u0), 8.2 + 4.4 * u0; xb, yb = s * (W + .8) * (1 - u1), 8.2 + 4.4 * u1; [box(('Rost', 'Blech')[(k + j) % 2] if (k * 2 + j) % 5 else 'HolzH', ((xa + xb) / 2, (ya + yb) / 2 + (k % 2) * .06, -LZ / 2 + (j + .5) * LZ / 6), (math.hypot(xb - xa, yb - ya) * 1.05, .14, LZ / 6 * .98), (0, 0, -s * math.atan2(4.4, W + .8)), .02) for j in range(6)]
    # Waschrinne mit Wasser und Nuggets, Wasserrad, Zahnraeder an der Wand
    box('HolzH', (s * 11.3, 3.1, 0), (1.0, .14, 26), (.03, 0, 0), .02); [box('HolzH', (s * (11.3 + q * .5), 3.35, 0), (.1, .5, 26), (.03, 0, 0), .02) for q in (-1, 1)]; box('Wasser', (s * 11.3, 3.3, 0), (.86, .08, 25.8), (.03, 0, 0), .01); [ball('Gold', (s * 11.3 + rnd.random() * .5 - .25, 3.42, -12 + i * 1.6), .13, 6, 4) for i in range(16)]; [tube('Holz', [(s * 11.3, 0, z), (s * 11.3, 3.1, z)], .1, 5, 1) for z in (-11, -5.5, 0, 5.5, 11)]
    for z, r in ((-6.5, 1.5), (-3.7, 1.15), (7, 1.7)):
        torus('Gold' if r < 1.3 else 'Rost', (s * 11.75, 5.9, z), r, .18, (0, 0, math.pi / 2), 24, 5); n = int(r * 9); [box('Gold' if r < 1.3 else 'Rost', (s * 11.75, 5.9 + math.sin(a) * (r + .24), z + math.cos(a) * (r + .24)), (.3, .28, .24), (-a, 0, 0), .02) for a in [i * math.tau / n for i in range(n)]]; [tube('Eisen', [(s * 11.75, 5.9 + math.sin(a) * r, z + math.cos(a) * r), (s * 11.75, 5.9 - math.sin(a) * r, z - math.cos(a) * r)], .08, 4, 1) for a in (.3, 1.35, 2.4)]
for i in range(7): z = -LZ / 2 + i * LZ / 6; tube('HolzD', [(-W, 8.4, z), (0, 12.4, z), (W, 8.4, z)], .22, 5, 1); tube('HolzD', [(-W, 8.6, z), (W, 8.6, z)], .2, 5, 1); [tube('HolzD', [(0, 12.3, z), (x, 8.6, z)], .12, 4, 1) for x in (-4, 0, 4)] if i % 2 == 0 else [(tube('Eisen', [(x, 8.6, z), (x, 7.9, z)], .03, 4, 1), lathe('Rost', [(.6, 0), (.12, .4), (0, .42)], (x, 7.5, z), 12), ball('Lampe', (x, 7.5, z), .24, 8, 6)) for x in (-5, 0, 5)]
for s in (-1, 1): # Giebel mit Hauer-Schild
    zf = s * (LZ / 2 + .1); v = [(-W - .5, 8.3, zf), (W + .5, 8.3, zf), (0, 13.0, zf)]; f = (0, 1, 2); mesh(v + [(x, y, z - s * .25) for x, y, z in v], [f if s > 0 else f[::-1], (5, 4, 3) if s > 0 else (3, 4, 5), (0, 1, 4, 3)], 'Holz', False); box('Creme', (0, 9.8, zf + s * .15), (6.8, 1.9, .18), None, .06); box('HolzD', (0, 9.8, zf + s * .08), (7.2, 2.3, .18), None, .06)
    for q in (-1, 1): tube('HolzH', [(q * 1.5, 9.1, zf + s * .35), (-q * .9, 10.4, zf + s * .35)], .1, 6, 1); tube('Eisen', [(-q * .3, 10.75, zf + s * .36), (-q * .95, 10.42, zf + s * .36), (-q * 1.35, 9.75, zf + s * .36)], [.04, .15, .04], 6, 4); ball('Gold', (q * 2.4, 9.7, zf + s * .3), (.5, .38, .2), 8, 5)
    for i in range(9): x = -W + i * W / 4; y = 8.5 + 4.4 * (1 - abs(x) / W); ball('Lampe', (x, y + .15, zf + s * .25), .2, 7, 5)
    [barrel((q * (W + 1.1), 0, zf), 1.25) for q in (-1, 1)]
finish('GS_Muehle')
# ------------------------------------------------------------------ Goldlore (Fahrtrichtung +z), Fass, Geysirschlot
v = [(-.85, .7, -1.2), (.85, .7, -1.2), (.85, .7, 1.2), (-.85, .7, 1.2), (-1.15, 1.9, -1.6), (1.15, 1.9, -1.6), (1.15, 1.9, 1.6), (-1.15, 1.9, 1.6)]; mesh(v, [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'Rost', False); [tube('Eisen', [v[4 + i], v[4 + (i + 1) % 4]], .09, 6, 1) for i in range(4)]; [tube('Eisen', [v[i], v[4 + i]], .07, 5, 1) for i in range(4)]
[torus('Eisen', (s * .82, .42, z), .32, .11, (0, 0, math.pi / 2), 16, 6) for s in (-1, 1) for z in (-.8, .8)]; [box('Rost', (s * .82, .42, z), (.1, .5, .1), (a, 0, 0), .01) for s in (-1, 1) for z in (-.8, .8) for a in (0, 1.57)]
for i in range(26): a = i * 2.4; r = .95 * math.sqrt((i + .5) / 26); ball('Gold', (math.cos(a) * r, 1.95 + (1 - r) * .55 + rnd.random() * .1, math.sin(a) * r * 1.35), .24 + rnd.random() * .14, 6, 4)
box('HolzH', (0, 1.35, -1.62), (.9, .5, .1), (-.2, 0, 0), .02); lamp(0, 2.2, 1.75); finish('GS_Lore')
barrel((0, 0, 0), 1.35, 'HolzH'); finish('GS_Fass')
lathe('SteinH', [(2.7, 0), (2.3, .10), (1.8, .16), (1.45, .22), (1.2, .20), (1.05, .06), (0, .03)], (0, 0, 0), 22); lathe('Wasser', [(1.1, .10), (0, .12)], (0, 0, 0), 18); [torus('Senf', (0, .13 - i * .04, 0), 1.75 + i * .35, .06, None, 24, 4) for i in (0, 1)]; [ball('Stein', (math.cos(a) * 2.5, .05, math.sin(a) * 2.5), (.3, .14, .26), 6, 4) for a in [i * .9 for i in range(7)]]; finish('GS_Geysir')
export('goldstadt.glb')
