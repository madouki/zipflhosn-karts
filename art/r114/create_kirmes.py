"""Zipflhosn Karts R114: Magnet-Kirmes - Buden, Kettenkarussell, Freifallturm, Hau den Lukas, Hufeisenmagnet, Lichterbogen, Zuckerwattebaeume,
Festzelt, Laterne. Eigene Entwuerfe. y oben, +z zur Strasse; "Glut..." leuchtet im Spiel. Aufruf: python3 art/r114/create_kirmes.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); P9 = os.path.join(H9, '../r108/create_spuk.py'); s9 = open(P9).read(); __file__ = P9; exec(s9[:s9.index('# ---- Ballvilla')])
mat('Rot', (.80, .05, .09), .4); mat('RotD', (.45, .03, .08), .5); mat('Creme', (1, .90, .74), .55); mat('Pink', (.95, .22, .48), .45); mat('Tuerkis', (.06, .60, .62), .4); mat('Gelb', (1, .66, .08), .45); mat('Blau', (.08, .18, .62), .4); mat('Lila', (.38, .16, .66), .45)
mat('Holz', (.44, .23, .10), .75); mat('HolzH', (.66, .40, .19), .75); mat('Stahl', (.78, .81, .90), .3, .2); mat('Eisen', (.13, .13, .22), .45, .5); mat('Messing', (.95, .66, .20), .25, .75); mat('Stein', (.42, .40, .52), .9); mat('Dunkel', (.13, .08, .18), .9)
mat('WatteR', (1, .50, .72), .95, 0, (.55, .16, .30), .35); mat('WatteB', (.52, .82, 1), .95, 0, (.14, .32, .5), .35); mat('WatteL', (.80, .62, 1), .95, 0, (.32, .2, .5), .35); mat('Teddy', (.62, .36, .18), .9); mat('Lebk', (.42, .19, .07), .8)
mat('GlutW', (1, .86, .52), .4, 0, (1, .72, .30), 1.7); mat('GlutR', (1, .20, .22), .4, 0, (1, .10, .14), 1.5); mat('GlutB', (.25, .72, 1), .4, 0, (.08, .52, 1), 1.5); mat('GlutG', (1, .80, .2), .4, 0, (1, .62, .08), 1.5); mat('GlutI', (1, .74, .42), .6, 0, (1, .52, .2), .55)
K = lambda n: max(3, int(round(n * (1 if not LOW else .6))))
klotz = lambda m, c, s, ro=None, b=.07: box(m, c, s, ro, b)
def birne(p, r=.16, m='GlutW'): ball(m, p, (r, r, r), 7, 5)
def markise(c1, c2, w, z0, y0, z1, y1, n, bauch=.35): # gestreifte Markise mit Bogensaum; Doppelflaeche
    S = K(6)
    for i in range(n):
        m = c1 if i % 2 == 0 else c2; a, b = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; v = []
        for j in range(S + 1): t = j / S; y = y0 + (y1 - y0) * t + bauch * sin(pi * t); z = z0 + (z1 - z0) * t; v += [(a, y, z), (b, y, z)]
        f = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(S)]; mesh(v, f + [q[::-1] for q in f], m, False)
        h = (b - a) / 2; k = [(a, y1 + .04, z1)] + [((a + b) / 2 - h * cos(pi * q / 6), y1 - .15 - .5 * sin(pi * q / 6), z1 + .02) for q in range(7)] + [(b, y1 + .04, z1)]; mesh(k, [tuple(range(9)), tuple(range(9))[::-1]], m, False)
def herz(c, s, m, d=.3, ro=0): # Lebkuchenherz
    pts = [(16 * sin(t) ** 3 / 16, (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) / 16) for t in [2 * pi * i / K(22) for i in range(K(22))]]; n = len(pts)
    P = lambda x, y, z: Vector(c) + rot((x * s, y * s, z), (0, ro, 0)); mesh([P(x, y, 0) for x, y in pts] + [P(x, y, d) for x, y in pts], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, False); return P, pts
def teddy(c, s, m='Teddy'):
    c = Vector(c); ball(m, c + Vector((0, .5, 0)) * s, (.42 * s, .5 * s, .38 * s), 10, 7); ball(m, c + Vector((0, 1.2, .05)) * s, (.38 * s,) * 3, 10, 7); [ball(m, c + Vector((x * .3, 1.5, 0)) * s, (.15 * s,) * 3, 7, 5) for x in (-1, 1)]; ball('Creme', c + Vector((0, 1.12, .34)) * s, (.17 * s, .13 * s, .12 * s), 7, 5); [ball(m, c + Vector((x * .42, .6, .2)) * s, (.14 * s, .3 * s, .14 * s), 7, 5, (0, 0, x * .5)) for x in (-1, 1)]
    [ball('Dunkel', c + Vector((x * .14, 1.28, .37)) * s, (.05 * s,) * 3, 5, 4) for x in (-1, 1)]
# ---- Buden: gleicher Korpus, drei Sorten
def bude(name, c1, c2, sorte):
    W0, D0 = 8.4, 4.2
    klotz('Holz', (0, .25, 0), (W0 + .5, .5, D0 + .5)); klotz(c1, (0, 1.15, D0 / 2 - .1), (W0, 1.6, .35)); klotz('Creme', (0, 2.05, D0 / 2 + .05), (W0 + .4, .2, 1.0)); [klotz(c2, (x, 1.15, D0 / 2 + .1), (.95, 1.15, .1), None, .04) for x in [-3.2 + 1.6 * i for i in range(5)]]
    klotz('GlutI', (0, 3.2, -D0 / 2 + .15), (W0 - .5, 3.4, .2)); klotz(c1, (0, 2.7, -D0 / 2), (W0, 5.0, .2)); [klotz('HolzH', (s * W0 / 2, 2.8, z), (.3, 5.2, .3)) for s in (-1, 1) for z in (-D0 / 2, D0 / 2)]; [klotz(c1, (s * (W0 / 2 - .02), 2.4, -.2), (.16, 4.2, D0 - .6)) for s in (-1, 1)]
    markise(c1, c2, W0 + 1.2, -D0 / 2 - .3, 6.3, D0 / 2 + 1.5, 4.75, 8)
    klotz(c1, (0, 6.5, .9), (W0 + .5, 1.5, .35), None, .1); klotz('Messing', (0, 7.3, .9), (W0 + .9, .2, .5)); klotz('Messing', (0, 5.72, .95), (W0 + .9, .2, .5))
    for i in range(K(12)): x = -W0 / 2 + W0 * (i + .5) / K(12); birne((x, 7.3, 1.24), .17); birne((x, 5.72, 1.28), .17)
    [klotz('Holz', (0, y, -D0 / 2 + .55), (W0 - .7, .12, .7)) for y in (2.55, 3.75)]
    if sorte == 'watte':
        for i in range(5): x = -3 + 1.5 * i; m = ('WatteR', 'WatteB', 'WatteL')[i % 3]; tube('Creme', [(x, 2.1, D0 / 2 + .1), (x, 3.0, D0 / 2 + .1)], .05, 5, 1); ball(m, (x, 3.35, D0 / 2 + .1), (.42, .52, .42), 9, 7); [ball(m, (x + q * .22, 3.2 + .28 * (q > 0), D0 / 2 + .2), (.28,) * 3, 7, 5) for q in (-1, 1)]
        tube('Creme', [(0, 7.2, .9), (0, 8.3, .9)], .16, 8, 1); [ball(m, p, (r, r * .92, r), 14, 10) for m, p, r in (('WatteR', (0, 9.5, .9), 1.25), ('WatteR', (-.85, 9.0, 1.0), .8), ('WatteR', (.85, 9.1, 1.0), .82), ('WatteR', (.1, 10.45, .9), .8), ('WatteL', (.35, 9.6, 1.75), .62))]
    elif sorte == 'herz':
        for i in range(6):
            x = -3.2 + 1.28 * i; q = .5 + .1 * (i % 2); P, pts = herz((x, 3.75 - .2 * (i % 2), D0 / 2 + .35), q, 'Lebk', .14); [ball('Creme' if i % 2 else 'WatteR', P(px * .86, py * .86, .16), (.05,) * 3, 5, 4) for px, py in pts[::2]]; tube(('Pink', 'Tuerkis', 'Gelb')[i % 3], [P(-.5, .7, .07), P(0, 1.7, .05), P(.5, .7, .07)], .03, 4, 1)
        P, pts = herz((0, 9.0, .7), 1.5, 'Lebk', .5); tube('Creme', [P(x * .87, y * .87, .52) for x, y in pts + pts[:1]], .11, 6, 1); [ball('Pink', P(x, y, .52), (.2, .2, .14), 8, 5) for x, y in ((-.42, .42), (.42, .42), (0, -.35))]; ball('GlutG', P(0, .15, .52), (.3, .3, .16), 9, 6)
    else:
        for i in range(5): teddy((-3 + 1.5 * i, 2.62 if i % 2 else 3.82, -D0 / 2 + .6), .72, ('Teddy', 'WatteR', 'WatteB', 'Gelb', 'WatteL')[i])
        for i in range(6): lathe('Stahl', [(0, 0), (.24, 0), (.24, .5), (0, .5)], (-.75 + (.5 * i if i < 3 else .25 + .5 * (i - 3) if i < 5 else .5), 2.15 + (0 if i < 3 else .52 if i < 5 else 1.04), D0 / 2 + .05), 9)
        n = 10; st = [(cos(pi / 2 + pi * i / 5) * (1.5 if i % 2 == 0 else .68), sin(pi / 2 + pi * i / 5) * (1.5 if i % 2 == 0 else .68)) for i in range(n)]; mesh([(x, 9.0 + y, .7) for x, y in st] + [(x, 9.0 + y, 1.1) for x, y in st], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'GlutG', False)
    finish(name)
bude('KM_BudeA', 'Pink', 'Creme', 'watte'); bude('KM_BudeB', 'Rot', 'Creme', 'herz'); bude('KM_BudeC', 'Tuerkis', 'Creme', 'los')
# ---- Kettenkarussell: fester Fuss, drehender Kopf mit nach aussen gestellten Sitzen
lathe('Holz', [(0, 0), (7.6, 0), (7.6, .5), (0, .55)], (0, 0, 0), 32); lathe('Rot', [(2.0, .5), (1.7, 1.6), (1.25, 2.6), (1.05, 12.5), (0, 12.5)], (0, 0, 0), 20)
for k in range(5): torus('Messing', (0, 2.6 + 2.4 * k, 0), 1.2 - .02 * k, .12, None, 20, 6)
for k in range(8): a = 2 * pi * k / 8; klotz('Creme' if k % 2 else 'Gelb', (cos(a) * 1.55, 1.5, sin(a) * 1.55), (.75, 1.3, .12), (0, pi / 2 - a, 0)); [birne((cos(a) * 7.6, .62, sin(a) * 7.6), .2, 'GlutW')]
finish('KM_KarFuss')
N = 24
for k in range(N): # Baldachin: Kegelsegmente
    a, b = 2 * pi * k / N, 2 * pi * (k + 1) / N; m = 'Rot' if k % 2 == 0 else 'Creme'; R = [(.6, 4.2), (3.4, 2.7), (7.0, 1.5), (7.2, .4)]; v = [(cos(q) * r, y, sin(q) * r) for r, y in R for q in (a, b)]; f = [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(3)]; mesh(v, f + [q[::-1] for q in f], m, False)
torus('Messing', (0, .4, 0), 7.2, .2, None, 40, 7); torus('Messing', (0, 1.5, 0), 7.05, .13, None, 40, 6); lathe('Messing', [(.7, 4.1), (.8, 4.7), (.3, 5.2), (0, 5.3)], (0, 0, 0), 14); ball('GlutG', (0, 5.9, 0), (.6, .6, .6), 12, 8)
for k in range(K(24)): a = 2 * pi * (k + .5) / K(24); birne((cos(a) * 7.28, .95, sin(a) * 7.28), .2, 'GlutW')
for k in range(12):
    a = 2 * pi * k / 12; r0, r1 = 6.3 if k % 2 else 5.2, 9.6 if k % 2 else 8.3; y1 = -5.6; t = Vector((-sin(a), 0, cos(a))); p0 = Vector((cos(a) * r0, .4, sin(a) * r0)); p1 = Vector((cos(a) * r1, y1, sin(a) * r1))
    [tube('Stahl', [p0 + t * s, p1 + t * s + Vector((0, .9, 0))], .035, 4, 1) for s in (-.42, .42)]; m = ('Pink', 'Tuerkis', 'Gelb', 'Lila')[k % 4]; klotz(m, p1, (.95, .14, .9), (0, -a, .5)); klotz(m, p1 + Vector((cos(a) * -.35, .5, sin(a) * -.35)), (.14, .95, .9), (0, -a, .5))
finish('KM_KarKopf')
# ---- Freifallturm (46 m) mit Gondelring
for s in (0, 1, 2, 3): a = pi / 4 + s * pi / 2; tube('Creme', [(cos(a) * 2.3, 0, sin(a) * 2.3), (cos(a) * 1.7, 42, sin(a) * 1.7)], .3, 7, 1)
for i in range(14):
    y = 1.5 + 2.95 * i; q = 2.3 - .6 * y / 42; q2 = 2.3 - .6 * (y + 2.9) / 42; c = [(cos(pi / 4 + s * pi / 2), sin(pi / 4 + s * pi / 2)) for s in range(5)]
    for s in range(4): m = 'Pink' if (i // 2) % 2 == 0 else 'Tuerkis'; tube(m, [(c[s][0] * q, y, c[s][1] * q), (c[s + 1][0] * q2, y + 2.9, c[s + 1][1] * q2)], .15, 5, 1); tube(m, [(c[s][0] * q, y, c[s][1] * q), (c[s + 1][0] * q, y, c[s + 1][1] * q)], .15, 5, 1)
    [birne((c[s][0] * (q + .35), y + 1.4, c[s][1] * (q + .35)), .3, ('GlutW', 'GlutG')[i % 2]) for s in range(4)]
lathe('Stein', [(0, 0), (6, 0), (6, 1.0), (5.2, 1.4), (0, 1.4)], (0, 0, 0), 28); lathe('Lila', [(2.2, 41.5), (4.0, 42.4), (4.0, 43.6), (2.6, 44.6), (0, 45)], (0, 0, 0), 24); torus('GlutR', (0, 43, 0), 4.05, .26, None, 30, 6); tube('Messing', [(0, 45, 0), (0, 49, 0)], .16, 6, 1); ball('GlutG', (0, 49.4, 0), (.75,) * 3, 12, 8); finish('KM_Turm')
torus('Lila', (0, 0, 0), 3.5, .75, None, 28, 9); torus('GlutG', (0, .9, 0), 3.5, .16, None, 28, 5)
for k in range(12): a = 2 * pi * k / 12; m = ('Gelb', 'Pink', 'Tuerkis')[k % 3]; klotz(m, (cos(a) * 4.5, -.4, sin(a) * 4.5), (.9, .2, .85), (0, -a, 0)); klotz(m, (cos(a) * 4.15, .4, sin(a) * 4.15), (.22, 1.5, .85), (0, -a, 0)); ball(('Creme', 'Teddy')[k % 2], (cos(a) * 4.55, .9, sin(a) * 4.55), (.32,) * 3, 7, 5)
finish('KM_Gondel')
# ---- Hau den Lukas: Turm am Rand (Skala, Glocke), Zeiger extra, Platte auf der Bahn mit Kissenrand
klotz('Holz', (0, .5, 0), (4.6, 1.0, 3.2), None, .15); klotz('Rot', (0, 9, 0), (2.7, 16.5, .9), None, .15); klotz('Creme', (0, 9, .47), (1.9, 15.8, .1)); [klotz('Messing', (s * 1.42, 9, .1), (.2, 16.7, 1.1)) for s in (-1, 1)]
for i in range(10): klotz(('GlutB', 'GlutB', 'GlutB', 'GlutG', 'GlutG', 'GlutG', 'GlutG', 'GlutR', 'GlutR', 'GlutR')[i], ((-1) ** i * 0 - .62, 2.2 + 1.42 * i, .56), (.42, .8, .1), None, .03); klotz('Dunkel', (.62, 2.2 + 1.42 * i, .54), (.5, .12, .08), None, .02)
klotz('Rot', (0, 17.6, 0), (4.0, .8, 1.5), None, .2); [birne((x, 17.6, .85), .22) for x in (-1.6, -.8, 0, .8, 1.6)]; tube('Messing', [(0, 18, 0), (0, 21.6, 0), (0, 21.8, 1.0)], .16, 7, 1); lathe('Messing', [(1.75, 0), (1.5, .35), (1.15, 1.3), (.8, 2.0), (0, 2.25)], (0, 19.0, 1.0), 24); ball('Messing', (0, 18.95, 1.0), (.36,) * 3, 9, 7)
for s in (-1, 1): ball('GlutR', (s * 2.1, 1.35, 1.0), (.36,) * 3, 9, 6); tube('Holz', [(s * 1.4, 4, -.3), (s * 2.2, 1, -1.2)], .2, 6, 1)
finish('KM_Lukas')
lathe('Messing', [(0, 0), (.62, 0), (.62, .42), (0, .42)], (0, 0, 0), 16, ro=(pi / 2, 0, 0)); ball('GlutG', (0, 0, .42), (.42, .42, .2), 12, 7); klotz('Messing', (0, 0, .1), (1.7, .24, .24)); finish('KM_Zeiger')
lathe('RotD', [(0, 0), (3.6, 0), (3.6, .22), (3.2, .34), (0, .34)], (0, 0, 0), 36); torus('Messing', (0, .22, 0), 3.55, .16, None, 40, 7); lathe('Creme', [(2.6, .35), (2.6, .39), (0, .39)], (0, 0, 0), 30); lathe('Rot', [(1.75, .4), (1.75, .44), (0, .44)], (0, 0, 0), 26); lathe('GlutG', [(.85, .45), (.85, .5), (0, .5)], (0, 0, 0), 20); [birne((cos(a) * 3.05, .38, sin(a) * 3.05), .15) for a in [2 * pi * k / 14 for k in range(14)]]; finish('KM_Platte')
# ---- Hufeisenmagnet auf Sockel: Bogen oben, Pole zeigen quer zur Strasse (+x); Sockelgelenk mit Kabeln
U = [Vector((2.6, 3.4, 0)), Vector((.4, 3.4, 0))] + [Vector((.4 - sin(pi * k / 12) * 3.0, 6.4 - cos(pi * k / 12) * 3.0, 0)) for k in range(1, 12)] + [Vector((.4, 9.4, 0)), Vector((2.6, 9.4, 0))]
tube('Rot', U, 1.05, 16, 2); [lathe('Stahl', [(1.12, 0), (1.12, 1.5), (0, 1.5)], (2.5, y, 0), 18, ro=(0, 0, -pi / 2)) for y in (3.4, 9.4)]; finish_y = None
for y, g in ((3.4, 'GlutB'), (9.4, 'GlutR')): torus(g, (2.55, y, 0), 1.14, .16, (0, 0, pi / 2), 20, 6)
klotz('Stein', (-.8, .5, 0), (5.2, 1.0, 4.2), None, .2); klotz('Eisen', (-1.0, 2.2, 0), (2.2, 2.8, 2.6), None, .2); [klotz('Gelb', (.2, 1.5, z), (.3, 1.2, .5), None, .05) for z in (-1.2, 1.2)]; torus('Gelb', (-1.45, 6.4, 0), 1.35, .3, (0, 0, pi / 2), 18, 7); [torus('Messing', (-2.6 + .0, 6.4 + d, 0), 1.18, .16, None, 18, 6) for d in (-.9, -.45, .45, .9)]
[tube('Dunkel', [(-1.6, 1.2, z), (-3.4, .5, z * 1.6), (-4.2, .15, z * 2.2)], .15, 5, 6) for z in (-.8, .8)]; finish('KM_Magnet')
# ---- Lichterbogen ueber die Bahn: zwei Mastfuesse, Sternkranz, dreifacher Bogen
for s in (-1, 1): lathe('Rot', [(0, 0), (1.5, 0), (1.5, .6), (.85, 1.1), (.6, 2.0), (.55, 9), (0, 9)], (s * 13, 0, 0), 16); torus('Messing', (s * 13, 2, 0), .72, .14, None, 16, 6); [torus('Creme', (s * 13, 3.0 + 1.5 * i, 0), .6, .16, None, 14, 5) for i in range(4)]; ball('GlutG', (s * 13, 9.6, 0), (.75,) * 3, 12, 8)
for d, m, g in ((0, 'Lila', 'GlutR'), (1.25, 'Messing', 'GlutW'), (2.5, 'Pink', 'GlutB')):
    A = [(-cos(pi * k / 30) * (13 - d * .0), 8.2 + sin(pi * k / 30) * (4.2 + d), 0) for k in range(31)]; tube(m, A, .2, 7, 1); [birne((x, y, .3 * z), .26, g) for x, y, _ in A[1:-1:1 if not LOW else 2] for z in (-1, 1)]
finish('KM_Bogen')
# ---- Zuckerwattebaeume (drei Sorten), Laterne, Festzelt
for n, m, sd in (('KM_WatteA', 'WatteR', 1), ('KM_WatteB', 'WatteB', 2), ('KM_WatteC', 'WatteL', 3)):
    r = random.Random(sd); tube('Creme', [(0, -.4, 0), (.08, 2, 0), (0, 4.2, 0)], [.34, .28, .22], 9, 3); tube('Pink', [(cos(q * 1.1) * (.36 - .012 * q), -.2 + q * .22, sin(q * 1.1) * (.36 - .012 * q)) for q in range(19)], .07, 5, 1)
    ball(m, (0, 5.7, 0), (1.95, 1.75, 1.95), 16, 11); ball(m, (.15, 7.3, .1), (1.25, 1.15, 1.25), 14, 9)
    for k in range(7): a = 2 * pi * k / 7; q = r.uniform(.85, 1.15); ball(m, (cos(a) * 1.45, 5.2 + r.uniform(-.2, .55), sin(a) * 1.45), (q, q * .88, q), 11, 8)
    finish(n)
lathe('Eisen', [(0, 0), (.42, 0), (.36, .5), (.15, .8), (.12, 4.4), (0, 4.4)], (0, 0, 0), 9); tube('Eisen', [(0, 4.3, 0), (0, 4.9, .25), (0, 4.95, .9), (0, 4.6, 1.1)], .08, 6, 5); lathe('GlutW', [(0, 0), (.34, .1), (.5, .5), (.34, .92), (0, 1.0)], (0, 3.5, 1.1), 12); [torus('Rot', (0, 3.5 + y, 1.1), .33, .07, None, 12, 5) for y in (.1, .92)]; klotz('Rot', (0, 3.4, .16), (.08, 1.0, .5), None, .02); finish('KM_Laterne')
N = 20 # Festzelt, 24 m breit, Eingang vorn
for k in range(N):
    a, b = 2 * pi * k / N, 2 * pi * (k + 1) / N; m = 'Rot' if k % 2 == 0 else 'Creme'; R = [(12, -.3), (12, 5.6), (13, 5.4), (9.4, 8.0), (5.0, 10.8), (1.6, 14.4), (.3, 17)]; v = [(sin(q) * r, y, cos(q) * r) for r, y in R for q in (a, b)]; f = [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(6)]
    if k in (0, N - 1): f = f[1:]
    mesh(v, f + [q[::-1] for q in f], m, False); birne((sin(a) * 13.05, 5.3, cos(a) * 13.05), .3, ('GlutW', 'GlutG')[k % 2])
lathe('GlutI', [(8, 0), (8, 5), (0, 5.2)], (0, 0, 0), 14); [tube('Messing', [(s * 3.8, 0, 11.7), (s * 3.8, 5.8, 11.9)], .28, 8, 1) for s in (-1, 1)]; torus('Messing', (0, 5.5, 0), 12.9, .2, None, 40, 6); tube('Messing', [(0, 16.6, 0), (0, 20.5, 0)], .12, 6, 1); mesh([(0, 20.4, 0), (0, 18.6, 0), (3.4, 19.6, .5)], [(0, 1, 2), (2, 1, 0)], 'Gelb', False); finish('KM_Zelt')
export('kirmes.glb')
