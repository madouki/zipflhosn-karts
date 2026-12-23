"""Zipflhosn Karts R117: Schoko-Matsch - Konditorei-Landschaft: Torte, Cupcake-Berge, Eistueten, Macaron-Tuerme, Lollis, Donutbogen, Kakaotasse,
Schokobrunnen-Tor, Glasurhaube fuers Kart, Zuckerlaterne. Eigene Entwuerfe. y oben, +z zur Strasse. Aufruf: python3 art/r117/create_suess.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); P9 = os.path.join(H9, '../r108/create_spuk.py'); s9 = open(P9).read(); __file__ = P9; exec(s9[:s9.index('# ---- Ballvilla')])
mat('Schoko', (.17, .065, .03), .22); mat('SchokoH', (.36, .16, .07), .35); mat('Sahne', (1, .95, .86), .55); mat('Vanille', (1, .84, .50), .6); mat('Rosa', (.98, .38, .58), .4); mat('RosaH', (1, .66, .78), .5); mat('Mint', (.40, .88, .72), .45); mat('MintD', (.14, .62, .52), .45); mat('Flieder', (.66, .50, .95), .45); mat('Himmel', (.35, .68, 1), .45); mat('Gelb', (1, .78, .16), .45); mat('Orange', (1, .48, .14), .45); mat('Rot', (.86, .05, .11), .22); mat('Gruen', (.20, .62, .20), .6)
mat('Waffel', (.86, .53, .20), .75); mat('WaffelD', (.62, .33, .10), .8); mat('Teig', (.92, .66, .34), .75); mat('Biskuit', (.98, .80, .50), .8); mat('Weiss', (1, 1, 1), .4); mat('Porz', (.98, .98, 1), .18); mat('Gold', (.96, .68, .20), .28, .4)
mat('GlutF', (1, .74, .30), .4, 0, (1, .52, .12), 1.5); mat('GlutR', (1, .40, .62), .25, 0, (1, .16, .40), .8); mat('GlutM', (.40, 1, .80), .25, 0, (.10, .90, .60), .75); mat('GlutG', (1, .82, .30), .25, 0, (1, .62, .08), .8)
KK = lambda n: max(4, int(round(n * (1 if not LOW else .6)))); klotz = lambda m, c, s, ro=None, b=.08: box(m, c, s, ro, b); BUNT = ('Rosa', 'Mint', 'Gelb', 'Himmel', 'Flieder', 'Orange', 'Weiss')
def streusel(n, f, L, seed, dick=.09): # f(u,v)->Punkt, Normale
    r = random.Random(seed)
    for k in range(n if not LOW else n // 2): p, q = f(r.random(), r.random()); a = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))); q = Vector(q).normalized(); d = (a - q * a.dot(q)).normalized() * L / 2; p = Vector(p) + q * dick * .5; tube(BUNT[k % 7], [p - d, p + d], dick, 5, 1)
def guss(m, c, R, y0, tr, n, dicke=.35, seed=1): # Glasurkranz mit Tropfnasen: Deckel + wellige Schuerze
    r = random.Random(seed); K = KK(n * 6); H = [r.uniform(.45, 1) * tr for _ in range(n)]; V = [(c[0], c[1] + y0 + dicke, c[2])]; rows = 4
    for j in range(K): V.append((c[0] + cos(2 * pi * j / K) * R * .92, c[1] + y0 + dicke * .9, c[2] + sin(2 * pi * j / K) * R * .92))
    for i in range(1, rows + 1):
        for j in range(K): u = j / K * n; t = H[int(u) % n] * (max(0, math.sin(pi * (u % 1))) ** .7) + .12 * tr; q = i / rows; e = R + dicke * (.75 if i < rows else .1); V.append((c[0] + cos(2 * pi * j / K) * e, c[1] + y0 + dicke * .55 - t * q ** 1.3, c[2] + sin(2 * pi * j / K) * e))
    F9 = [(0, 1 + (j + 1) % K, 1 + j) for j in range(K)] + [(1 + i * K + j, 1 + i * K + (j + 1) % K, 1 + (i + 1) * K + (j + 1) % K, 1 + (i + 1) * K + j) for i in range(rows) for j in range(K)]; mesh(V, F9, m, True)
def tupfen(m, c, q, st=3): # Sahnetupfen
    for k in range(st): torus(m, (c[0], c[1] + q * (.22 + .42 * k), c[2]), q * (.52 - .17 * k), q * (.36 - .07 * k), None, KK(16), 8)
    ball(m, (c[0], c[1] + q * (.3 + .42 * st), c[2]), (q * .2, q * .42, q * .2), 9, 7)
def kirsche(c, q): ball('Rot', c, (q, q * .94, q), 14, 10); tube('Gruen', [Vector(c) + Vector((0, q * .8, 0)), Vector(c) + Vector((q * .3, q * 1.7, 0)), Vector(c) + Vector((q * 1.0, q * 2.3, 0))], q * .09, 5, 4); ball('Weiss', Vector(c) + Vector((-q * .4, q * .45, q * .7)), (q * .14,) * 3, 6, 4)
# ---- Hochzeitstorte (32 m): vier Etagen, Glasur, Tupfen, Kirschen, Kerzen
y = 0; lathe('Porz', [(0, 0), (15.5, 0), (16.5, .7), (16.2, 1.0), (0, 1.0)], (0, 0, 0), KK(48)); torus('Gold', (0, .85, 0), 16.3, .22, None, KK(48), 6); y = 1.0
for l, (R, h, a, b, g) in enumerate(((12.5, 7.2, 'Biskuit', 'Rosa', 'Schoko'), (9.4, 6.4, 'RosaH', 'Sahne', 'Sahne'), (6.5, 5.6, 'Biskuit', 'Mint', 'Schoko'), (3.9, 4.6, 'RosaH', 'Sahne', 'Sahne'))):
    lathe(a, [(R, 0), (R, h * .42)], (0, y, 0), KK(44)); lathe(b, [(R + .06, h * .42), (R + .16, h * .5), (R + .06, h * .58)], (0, y, 0), KK(44)); lathe(a, [(R, h * .58), (R, h)], (0, y, 0), KK(44)); guss(g, (0, y, 0), R, h, h * .44, int(R * 2.1), .5, l + 3)
    n = int(R * 1.5); [tupfen('Sahne' if g == 'Schoko' else 'Rosa', (cos(q) * (R - .9), y + h + .42, sin(q) * (R - .9)), .95, 2) for q in [2 * pi * k / n for k in range(n)]]
    [kirsche((cos(q) * (R - .9), y + h + 1.95, sin(q) * (R - .9)), .5) for q in [2 * pi * k / n for k in range(0, n, 3)]]; [ball(('Gelb', 'Himmel', 'Mint')[k % 3], (cos(q) * (R + .1), y + .5, sin(q) * (R + .1)), (.42,) * 3, 8, 6) for k, q in enumerate([2 * pi * k / (n * 2) for k in range(n * 2)])]; y += h + .4
for k in range(5): q = 2 * pi * k / 5; x, z = cos(q) * 1.9, sin(q) * 1.9; tube(('Himmel', 'Gelb', 'Mint', 'Flieder', 'Orange')[k], [(x, y, z), (x, y + 2.6, z)], .24, 8, 1); [torus('Weiss', (x, y + .5 + .6 * i, z), .24, .06, (.35, 0, 0), 10, 4) for i in range(4)]; ball('GlutF', (x, y + 3.25, z), (.3, .62, .3), 9, 7)
kirsche((0, y + 1.0, 0), 1.35); finish('SU_Torte')
# ---- Cupcake-Berge (Radius ~1 am Boden, wird gross skaliert)
def cupcake(name, creme, folie, folie2, seed, topp):
    n = 22 if not LOW else 14; V = []; F0 = []; F1 = []
    for j in range(2 * n): q = pi * j / n; w = 1 if j % 2 else .93; V += [(cos(q) * .74 * w, -.05, sin(q) * .74 * w), (cos(q) * 1.02 * w, .72, sin(q) * 1.02 * w)]
    for j in range(2 * n): (F0 if j % 2 else F1).append((2 * j, 2 * j + 1, (2 * j + 3) % (4 * n), (2 * j + 2) % (4 * n)))
    mesh(V, F0, folie, False); mesh(V, F1, folie2, False); torus('Teig', (0, .74, 0), .93, .12, None, KK(30), 7)
    K = KK(150); P = []; turns = 3.4
    for i in range(K + 1): t = i / K; q = 2 * pi * turns * t; R = .80 * (1 - t) ** .85; P.append((cos(q) * R, .86 + 1.02 * t ** .92, sin(q) * R))
    tube(creme, P, [.31 * (1 - .62 * (i / K)) for i in range(K + 1)], 10, 1); lathe(creme, [(.85, .7), (.7, 1.0), (.42, 1.35), (.12, 1.8), (0, 1.9)], (0, 0, 0), KK(22))
    def f(u, v): t = v * .7; q = 2 * pi * u; R = .80 * (1 - t) ** .85 + .27 * (1 - .62 * t); return (cos(q) * R, .92 + 1.02 * t ** .92, sin(q) * R), (cos(q), .5, sin(q))
    streusel(60, f, .13, seed, .026); kirsche((0, 1.98, 0), .17) if topp else lathe('Waffel', [(0, 0), (.09, 0), (.09, .9), (0, .9)], (.12, 1.55, 0), 10, ro=(0, 0, -.35)); finish(name)
cupcake('SU_CupA', 'RosaH', 'Schoko', 'SchokoH', 2, True); cupcake('SU_CupB', 'Sahne', 'MintD', 'Mint', 5, False); cupcake('SU_CupC', 'SchokoH', 'Rosa', 'Sahne', 8, True)
# ---- Eistueten-Baum: Tuete steckt im Boden
def waffel(c, R, h, unten=.12):
    lathe('Waffel', [(R * unten, 0), (R, h), (R * .86, h)], c, KK(18)); [tube('WaffelD', [(c[0] + cos(q + s * t * 2.2) * (R * unten + (R - R * unten) * t) * 1.01, c[1] + h * t, c[2] + sin(q + s * t * 2.2) * (R * unten + (R - R * unten) * t) * 1.01) for t in [i / 8 for i in range(9)]], .045 * R, 4, 1) for q in [2 * pi * k / 7 for k in range(7)] for s in (-1, 1)]; torus('WaffelD', (c[0], c[1] + h, c[2]), R, .09 * R, None, KK(18), 6)
def kugel(m, c, q): ball(m, c, (q, q * .92, q), 18, 12); [ball(m, (c[0] + cos(a) * q * .86, c[1] - q * .55, c[2] + sin(a) * q * .86), (q * .26, q * .2, q * .26), 8, 5) for a in [2 * pi * k / 9 for k in range(9)]]
waffel((0, -.6, 0), 1.35, 4.2); kugel('RosaH', (0, 4.5, 0), 1.62); kugel('Mint', (.12, 6.4, 0), 1.32); guss('Schoko', (.12, 0, 0), .95, 7.05, .8, 7, .28, 4); ball('Schoko', (.12, 7.2, 0), (.98, .5, .98), 14, 7); kirsche((.12, 7.9, 0), .36); lathe('Waffel', [(0, 0), (.16, 0), (.16, 2.4), (0, 2.4)], (.8, 6.6, -.3), 9, ro=(0, 0, -.45)); finish('SU_EisA')
waffel((0, -.6, 0), 1.35, 3.8); [torus('Sahne' if k % 2 else 'Vanille', (0, 3.7 + .72 * k, 0), 1.0 - .22 * k, .62 - .09 * k, None, KK(20), 10) for k in range(5)]; ball('Sahne', (0, 7.2, 0), (.24, .62, .24), 9, 7); streusel(34, lambda u, v: ((cos(2 * pi * u) * (1.55 - 1.0 * v), 3.9 + 2.6 * v, sin(2 * pi * u) * (1.55 - 1.0 * v)), (cos(2 * pi * u), .5, sin(2 * pi * u))), .34, 9, .06); finish('SU_EisB')
# ---- Lolli mit Spirale, Macaronturm
tube('Weiss', [(0, -.4, 0), (0, 5.2, 0)], .16, 8, 1); lathe('Rosa', [(0, -.42), (1.75, -.36), (1.95, 0), (1.75, .36), (0, .42)], (0, 6.4, 0), KK(30), ro=(pi / 2, 0, 0))
for s in (-1, 1): [tube('Weiss', [(cos(a + 3.0 * t) * 1.85 * t, 6.4 + sin(a + 3.0 * t) * 1.85 * t, s * (.42 - .08 * t)) for t in [i / 12 for i in range(1, 13)]], [.05 + .13 * i / 12 for i in range(1, 13)], 5, 1) for a in [2 * pi * k / 5 for k in range(5)]]
[tube('Mint', [(0, 4.55, .15), (x * .9, 4.95, .3), (x * 1.0, 4.2, .3), (0, 4.5, .2)], .15, 6, 5) for x in (-1, 1)]; ball('Mint', (0, 4.53, .25), (.24,) * 3, 8, 6); finish('SU_Lolli')
y = 0
for k, (m, x, z) in enumerate((('Mint', 0, 0), ('Rosa', .35, .1), ('Gelb', -.25, -.15), ('Flieder', .15, .1))): R = 2.7 - .12 * k; lathe(m, [(0, 0), (R * .86, .02), (R, .34), (R * .97, .62)], (x, y, z), KK(30)); [ball(m, (x + cos(q) * R * .96, y + .7, z + sin(q) * R * .96), (.24, .14, .24), 6, 4) for q in [2 * pi * i / KK(28) for i in range(KK(28))]]; lathe('Sahne', [(R * .9, .62), (R * .97, .85), (R * .9, 1.08)], (x, y, z), KK(26)); [ball(m, (x + cos(q) * R * .96, y + 1.0, z + sin(q) * R * .96), (.24, .14, .24), 6, 4) for q in [2 * pi * i / KK(28) for i in range(KK(28))]]; lathe(m, [(R * .97, 1.08), (R, 1.35), (R * .78, 1.72), (R * .4, 1.86), (0, 1.9)], (x, y, z), KK(30)); y += 1.86
kirsche((.15, y + .45, .1), .55); finish('SU_Macaron')
# ---- Donutbogen ueber die Bahn (Oeffnung 25 m), rosa Glasur, Streusel
R0 = 15.2; NB = KK(40); A = [(-cos(pi * k / NB) * R0, sin(pi * k / NB) * 12.2 - .6, 0) for k in range(NB + 1)]; tube('Teig', A, 2.5, 14, 1); G9 = [(x * 1.012, y * 1.02 + .35, 0) for x, y, _ in A]
tube('Rosa', [(x * 1.02, y * 1.03 + .3, 0) for x, y, _ in A[1:-1]], [2.42 + .22 * math.sin(k * 2.1) for k in range(NB - 1)], 14, 1)
def f(u, v): q = .12 + (pi - .24) * u; a = (v - .5) * 4.6; n = Vector((-cos(q) * cos(a), sin(q) * cos(a), sin(a))); return Vector((-cos(q) * R0 * 1.02, sin(q) * 12.2 * 1.03 - .3, 0)) + n * 2.55, n
streusel(120, f, 1.15, 12, .17); [(lathe('Waffel', [(0, 0), (3.5, 0), (3.5, 1.3), (3.0, 1.5), (0, 1.5)], (s * R0, -.3, 0), KK(20)), [tupfen('Sahne', (s * R0 + cos(q) * 2.9, 1.0, sin(q) * 2.9), .8, 2) for q in [2 * pi * k / 8 for k in range(8)]]) for s in (-1, 1)]; finish('SU_Donut')
# ---- Kakaotasse mit Marshmallows
lathe('Porz', [(0, 0), (6.6, .2), (7.4, .9), (7.2, 1.0), (0, .7)], (0, 0, 0), KK(36)); torus('Rosa', (0, .92, 0), 7.25, .16, None, KK(36), 5); lathe('Porz', [(2.4, .7), (3.0, 1.0), (4.4, 2.8), (4.9, 5.6), (5.0, 7.0), (4.7, 7.0), (4.5, 5.6)], (0, 0, 0), KK(36)); torus('Gold', (0, 7.0, 0), 4.86, .16, None, KK(36), 6); lathe('Schoko', [(4.62, 0), (0, .05)], (0, 6.5, 0), KK(30)); torus('Porz', (5.6, 4.2, 0), 1.75, .42, (pi / 2, 0, 0), KK(22), 9)
[klotz(m, (x, 6.75, z), (1.5, 1.1, 1.5), (a, b, .2), .32) for m, x, z, a, b in (('Weiss', -1.6, 1.2, .2, .4), ('RosaH', 1.5, 1.4, -.2, 1.0), ('Weiss', .3, -1.7, .25, 1.9), ('Weiss', 2.4, -.8, -.1, .3))]; tupfen('Sahne', (-1.2, 6.4, -.8), 1.7, 3); herzP = [(16 * sin(t) ** 3 / 16, (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) / 16) for t in [2 * pi * i / 22 for i in range(22)]]; mesh([(x * 1.5, 4.4 + y * 1.5, math.sqrt(max(0, 4.95 ** 2 - (x * 1.5) ** 2)) - .02 + (y * .12)) for x, y in herzP], [tuple(range(22)), tuple(range(22))[::-1]], 'Rosa', False); finish('SU_Tasse')
# ---- Schokobrunnen-Tor: Waffelpfeiler, Schokowanne oben; Vorhang selbst kommt aus dem Spiel
for s in (-1, 1):
    klotz('Waffel', (s * 13, 4.9, 0), (2.4, 10.4, 2.4), None, .2); [klotz('WaffelD', (s * 13 + (1.22 if w else 0) * e, .9 + 1.55 * k, 0 if w else 1.22 * e), (.08, .16, 2.3) if w else (2.3, .16, .08), None, .02) for k in range(6) for w in (0, 1) for e in (-1, 1)]; klotz('Schoko', (s * 13, .5, 0), (3.6, 1.2, 3.6), None, .3); [tupfen('Sahne', (s * 13 + x, 1.0, z), .7, 2) for x in (-1.4, 1.4) for z in (-1.4, 1.4)]; tupfen('Sahne', (s * 13, 11.2, 0), 1.9, 3); kirsche((s * 13, 14.4, 0), .75)
klotz('SchokoH', (0, 10.0, 0), (24, 1.1, 2.6), None, .3); klotz('Schoko', (0, 10.75, 0), (23.4, .8, 2.9), None, .35); [ball('Schoko', (-10.6 + 1.5 * k, 9.55 - .25 * (k % 3), 1.32), (.5, .62 + .28 * (k % 3), .2), 8, 7) for k in range(15)]; [ball(('GlutR', 'GlutG', 'GlutM')[k % 3], (-10 + 2.0 * k, 11.3, 1.0), (.42,) * 3, 9, 7) for k in range(11)]; tupfen('Rosa', (0, 11.0, 0), 1.6, 3); kirsche((0, 13.9, 0), .8); finish('SU_Tor')
# ---- Glasurhaube: legt sich ueber Motorhaube/Heck des Karts (Laenge ~2.6)
def haube(c, a, b, h, seed): # flacher Guss mit Nasen, laenglich
    r = random.Random(seed); n = 11; K = KK(66); H = [r.uniform(.5, 1) * h for _ in range(n)]; V = [(c[0], c[1] + .2, c[2])]
    for i, (e, d) in enumerate(((.7, .17), (1.0, .06), (1.05, None), (1.02, 1))):
        for j in range(K): q = 2 * pi * j / K; u = j / K * n; t = H[int(u) % n] * max(0, math.sin(pi * (u % 1))) ** .7; V.append((c[0] + cos(q) * a * e, c[1] + (d if d is not None and d < 1 else -.04 - t * (.5 if d is None else 1)), c[2] + sin(q) * b * e))
    mesh(V, [(0, 1 + (j + 1) % K, 1 + j) for j in range(K)] + [(1 + i * K + j, 1 + i * K + (j + 1) % K, 1 + (i + 1) * K + (j + 1) % K, 1 + (i + 1) * K + j) for i in range(3) for j in range(K)], 'Schoko', True)
haube((0, 1.06, 1.05), .68, .68, .4, 3); haube((0, 1.24, -1.05), .82, .5, .62, 6); [haube((s * 1.0, 1.12, z), .42, .56, .42, 9 + s) for s in (-1, 1) for z in (1.1, -1.0)]
tupfen('Sahne', (0, 1.26, -1.08), .46, 3); ball('Rot', (0, 2.12, -1.08), (.2,) * 3, 12, 8); [tube(BUNT[k % 6], [(x, 1.33 + abs(x) * -.12, z), (x + .14, 1.33 + abs(x) * -.12, z - .08)], .045, 5, 1) for k, (x, z) in enumerate(((-.55, -1.2), (.5, -1.25), (-.62, -.9), (.6, -.95), (-.38, -1.36), (.34, -1.4)))]; finish('SU_Glasur')
# ---- Laterne: Zuckerstange mit Geleedrops; Gras-Ersatz: Zuckerperlen
tube('Weiss', [(0, -.2, 0), (0, 3.4, 0), (.25, 4.1, 0), (.9, 4.35, 0), (1.45, 4.0, 0), (1.5, 3.6, 0)], .19, 9, 5); [torus('Rot', (0, .2 + .46 * k, 0), .19, .075, (.5, 0, 0), 10, 5) for k in range(7)]; ball('GlutG', (1.5, 3.1, 0), (.46, .5, .46), 12, 9); torus('Rosa', (1.5, 3.48, 0), .3, .1, None, 12, 5); ball('Sahne', (0, 0, 0), (.6, .24, .6), 10, 5); finish('SU_Laterne')
export('suess.glb')
