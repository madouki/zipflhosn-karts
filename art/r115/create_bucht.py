"""Zipflhosn Karts R115: Schildkroeten-Bucht - Riesenschildkroete (Trampolin), Korallengrotte zum Durchfahren, Karstfelsen im Meer, Palmen, Strandbar,
Fackeln, Korallen, Riesenmuschel, Fischerboot. Eigene Entwuerfe. y oben, +z zur Strasse. Aufruf: python3 art/r115/create_bucht.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); P9 = os.path.join(H9, '../r108/create_spuk.py'); s9 = open(P9).read(); __file__ = P9; exec(s9[:s9.index('# ---- Ballvilla')])
mat('Panzer', (.10, .46, .28), .45); mat('PanzerH', (.30, .68, .30), .45); mat('PanzerR', (.95, .74, .30), .5); mat('Haut', (.52, .78, .36), .6); mat('HautD', (.30, .58, .28), .65); mat('Bauch', (.98, .88, .58), .6); mat('Weiss', (1, 1, 1), .25); mat('Schwarz', (.02, .02, .04), .2); mat('Rosa', (1, .45, .50), .6)
mat('Fels', (.50, .41, .37), .95); mat('FelsH', (.62, .53, .45), .95); mat('FelsD', (.12, .13, .22), .95); mat('Gruen', (.14, .46, .16), .9); mat('GruenH', (.34, .66, .18), .9); mat('Moos', (.20, .55, .40), .9)
mat('KorR', (1, .28, .30), .7); mat('KorO', (1, .52, .16), .7); mat('KorL', (.46, .14, .72), .7); mat('KorP', (1, .30, .52), .7); mat('Sand', (.94, .82, .58), .95)
mat('Stamm', (.52, .36, .22), .95); mat('StammH', (.68, .50, .32), .95); mat('Blatt1', (.13, .52, .20), .75); mat('Blatt2', (.30, .70, .22), .75); mat('Nuss', (.30, .17, .08), .8)
mat('HolzT', (.50, .30, .15), .85); mat('HolzT2', (.70, .46, .24), .85); mat('Stroh', (.86, .66, .30), .95); mat('StrohD', (.68, .48, .20), .95); mat('Tuerk', (.05, .66, .66), .45); mat('Koral', (1, .36, .26), .45); mat('Gelb', (1, .74, .14), .45); mat('Creme', (1, .94, .82), .55)
mat('GlutF', (1, .62, .18), .4, 0, (1, .42, .06), 1.7); mat('GlutT', (.05, .75, .72), .4, 0, (.0, .80, .74), 1.1); mat('GlutP', (1, .96, .98), .15, 0, (.6, .5, .6), .45)
KK = lambda n: max(4, int(round(n * (1 if not LOW else .62))))
klotz = lambda m, c, s, ro=None, b=.08: box(m, c, s, ro, b)
# ---- Riesenschildkroete: Panzer 6 m lang, Oberkante 2.35; Flossen extra
NP, MP = KK(30), KK(9); v = [(cos(2 * pi * j / NP) * 2.75 * cos(.5 * pi * i / MP) ** .8, .75 + 1.62 * sin(.5 * pi * i / MP), sin(2 * pi * j / NP) * 3.15 * cos(.5 * pi * i / MP) ** .8) for i in range(MP + 1) for j in range(NP)]
mesh(v, [(i * NP + j, (i + 1) * NP + j, (i + 1) * NP + (j + 1) % NP, i * NP + (j + 1) % NP) for i in range(MP) for j in range(NP)], 'Panzer', True)
def schild(a, r, q, m, n=6): # Panzerplatte: gewoelbtes Sechseck auf der Kuppel
    P = lambda x, z, d: Vector((x * 2.75, .75 + 1.62 * math.sqrt(max(0, 1 - min(1, (x * x + z * z) ** 1.25))) + d, z * 3.15)); cx, cz = cos(a) * r, sin(a) * r; k = [(cx + cos(a + pi * (2 * i + 1) / n) * q, cz + sin(a + pi * (2 * i + 1) / n) * q) for i in range(n)]; k2 = [(cx + (x - cx) * .72, cz + (z - cz) * .72) for x, z in k]
    vv = [P(x, z, -.05) for x, z in k] + [P(x, z, .16) for x, z in k2] + [P(cx, cz, .2)]; mesh(vv, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)] + [(n + i, 2 * n, n + (i + 1) % n) for i in range(n)], m, False)
schild(0, 0, .33, 'PanzerH'); [schild(pi / 6 + pi * k / 3, .54, .27, 'PanzerH' if k % 2 else 'Moos') for k in range(6)]

tube('PanzerR', [(cos(2 * pi * k / KK(34)) * 2.86, .76, sin(2 * pi * k / KK(34)) * 3.28) for k in range(KK(34) + 1)], .3, 8, 1); ball('Bauch', (0, .66, 0), (2.6, .42, 3.0), 20, 9)
ball('Haut', (0, 1.05, 3.55), (.72, .62, .95), 12, 9); ball('Haut', (0, 1.55, 4.55), (.98, .86, .98), 18, 13); ball('Haut', (0, 1.28, 5.05), (.74, .5, .62), 14, 9); ball('Bauch', (0, 1.08, 5.02), (.62, .34, .56), 12, 7)
for s in (-1, 1): ball('Weiss', (s * .58, 1.98, 5.02), (.34, .42, .28), 12, 9); ball('Schwarz', (s * .60, 1.98, 5.24), (.18, .26, .12), 10, 7); ball('Weiss', (s * .55, 2.09, 5.34), (.07, .08, .05), 6, 5); ball('HautD', (s * .58, 2.32, 4.95), (.36, .14, .3), 9, 6, (0, 0, -s * .25)); ball('Rosa', (s * .82, 1.36, 5.08), (.18, .12, .12), 8, 5); ball('Schwarz', (s * .16, 1.48, 5.63), (.05,) * 3, 5, 4)
tube('Schwarz', [(-.42, 1.22, 5.55), (-.2, 1.1, 5.66), (.2, 1.1, 5.66), (.42, 1.22, 5.55)], .035, 5, 5); [ball('HautD', (x, 2.34, z), (.2, .07, .2), 8, 5) for x, z in ((0, 4.4), (.35, 4.1), (-.32, 4.05))]; ball('Haut', (0, .75, -3.5), (.26, .2, .55), 9, 6)
lathe('Stroh', [(1.35, 0), (1.38, .06), (.72, .14), (.66, .55), (.4, .72), (0, .74)], (0, 2.36, 4.3), KK(22), ro=(.12, 0, 0)); torus('Koral', (0, 2.58, 4.31), .7, .09, (.12, 0, 0), KK(20), 6); finish('BU_Kroete')
ball('Haut', (.95, 0, 0), (1.25, .2, .62), 14, 8, (0, .25, -.1)); [ball('HautD', (.6 + .42 * k, .14 - .03 * k, -.12 * k), (.2, .08, .18), 7, 5) for k in range(4)]; ball('Haut', (.15, .1, 0), (.5, .34, .5), 10, 7); finish('BU_Flosse')
# ---- Fels-Helfer: kantiger Brocken, aus Ringen mit Rauschen
def fels(c, R, H, seed, m='Fels', m2='FelsH', n=11, k=6, taille=.18, kopf=.75):
    r = random.Random(seed); V = []; ph = [r.uniform(0, 6) for _ in range(4)]
    for i in range(k + 1):
        t = i / k; q = R * (1 - taille * sin(pi * t) * 1.2 - (1 - kopf) * t) * (1 if i < k else .72)
        for j in range(n): a = 2 * pi * j / n; w = 1 + .13 * sin(3 * a + ph[0]) + .08 * sin(5 * a + ph[1] + t * 3) + r.uniform(-.07, .07); V.append((c[0] + cos(a) * q * w, c[1] + H * t + (r.uniform(-.03, .03) * H if 0 < i < k else 0), c[2] + sin(a) * q * w))
    V.append((c[0], c[1] + H * 1.04, c[2])); A = [], []
    for i in range(k):
        for j in range(n): A[(i + (j * 7 + seed) % 11 // 9) % 3 == 1].append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    A[1].extend([(k * n + j, len(V) - 1, k * n + (j + 1) % n) for j in range(n)]); [mesh(V, f, q, False) for f, q in zip(A, (m, m2))]
def busch(c, q, seed): r = random.Random(seed); [ball(('Gruen', 'GruenH')[k % 3 == 1], (c[0] + r.uniform(-.8, .8) * q, c[1] + r.uniform(-.1, .35) * q, c[2] + r.uniform(-.8, .8) * q), (q * r.uniform(.55, .8), q * .5, q * r.uniform(.55, .8)), 9, 6) for k in range(6)]
def palme(o, h, bieg, seed, blaetter=9, L=4.2):
    r = random.Random(seed); O = Vector(o); pts = [O + Vector((bieg * (t ** 1.8), h * t, bieg * .15 * sin(t * 3))) for t in [i / 8 for i in range(9)]]; tube('Stamm', pts, [.46 - .22 * i / 8 for i in range(9)], KK(9), 1)
    for i in range(1, 9): torus('StammH', pts[i] - Vector((0, .3, 0)), .44 - .22 * i / 8, .055, None, KK(10), 4)
    T = pts[-1]; [ball('Nuss', T + Vector((cos(a) * .42, -.32, sin(a) * .42)), (.29, .32, .29), 8, 6) for a in (.3, 2.4, 4.5)]
    for k in range(blaetter): # gefiederte Wedel: Mittelrippe mit gezackten Haelften
        a = 2 * pi * k / blaetter + r.uniform(-.12, .12); l = L * r.uniform(.88, 1.1); st = 7; auf = .95 if k % 2 else .55; m = 'Blatt2' if k % 3 == 0 else 'Blatt1'; V = []; F = []
        for i in range(st + 1):
            u = i / st; x = l * (u - .16 * u * u); y = auf * u * 1.7 - 3.1 * u * u; w = .98 * (sin(pi * min(1, u * .9 + .1)) ** .7) * (1 if i < st else .05); z = .28 * w
            for s in (-1, 0, 1): zx = x + (.38 if s else 0) * (i % 2); V.append(T + Vector((cos(a) * zx - sin(a) * s * w, y + (.16 if s == 0 else -.28 * w), sin(a) * zx + cos(a) * s * w)))
        for i in range(st):
            for s in (0, 1): q = (i * 3 + s, i * 3 + s + 1, i * 3 + s + 4, i * 3 + s + 3); F += [q, q[::-1]]
        mesh(V, F, m, False)
palme((0, -.3, 0), 9.2, 1.9, 1); finish('BU_PalmeA'); palme((0, -.3, 0), 7.2, -2.4, 2, 9, 3.9); finish('BU_PalmeB')
# ---- Karstfelsen im Meer (zwei Formen), etwa 40 m hoch
fels((0, -3, 0), 11, 34, 3, n=13, k=8); fels((9, -3, 4), 7, 19, 5); fels((-8, -3, -3), 6.5, 23, 8); fels((-3, -3, 9), 5, 8, 11)
for c, q, s in (((0, 31.5, 0), 7.2, 1), ((9, 16.6, 4), 4.8, 2), ((-8, 20.6, -3), 4.5, 3), ((5, 22, 7), 2.6, 4), ((-3, 5.6, 9), 3.2, 5)): busch(c, q, s)
lathe('Creme', [(17.4, 0), (15.6, .25), (12, .25)], (0, -.1, 0), KK(28)); finish('BU_KarstA')
fels((-10, -3, 0), 8, 27, 21, n=12, k=7); fels((11, -3, 0), 7, 24, 22, n=12, k=7) # Felsentor
B = [(-10 + 21 * k / 12, 18 + 6.0 * sin(pi * k / 12), 0) for k in range(13)]; tube('Fels', B, [4.6 - 1.3 * sin(pi * k / 12) for k in range(13)], 8, 1); [ball('FelsH', (x, y + 1.7, 0), (2.6, 1.5, 3), 7, 5) for x, y, _ in B[2:-2:3]]
for c, q, s in (((-10, 23, 0), 5.8, 6), ((11, 20, 0), 5, 7), ((0, 25.8, 0), 4.4, 8), ((6, 24, 0), 3, 9)): busch(c, q, s)
lathe('Creme', [(11, 0), (9.6, .25), (6, .25)], (-10, -.1, 0), KK(24)); lathe('Creme', [(10, 0), (8.6, .25), (5, .25)], (11, -.1, 0), KK(24)); finish('BU_KarstB')
# ---- Korallen
def ast(o, d, l, w, m, tief, r):
    e = Vector(o) + Vector(d) * l; tube(m, [o, (Vector(o) + e) / 2 + Vector((r.uniform(-.1, .1) * l, 0, r.uniform(-.1, .1) * l)), e], [w, w * .85, w * .7], 6, 1); ball(m, e, (w * .85,) * 3, 7, 5)
    if tief: [ast(e, (Vector(d) + Vector((r.uniform(-.75, .75), r.uniform(.0, .3), r.uniform(-.75, .75)))).normalized(), l * .72, w * .72, m, tief - 1, r) for _ in range(2)]
def koralle(o, q, art, seed):
    r = random.Random(seed); O = Vector(o)
    if art == 0: [ast(O, Vector((sin(a) * .5, 1, cos(a) * .5)).normalized(), .95 * q, .2 * q, ('KorR', 'KorP')[seed % 2], 2, r) for a in (0, 2.1, 4.2)]
    elif art == 1: [tube('KorO', [O + Vector((cos(a) * w * q, 0, sin(a) * w * q)), O + Vector((cos(a) * w * 1.35 * q, h * q, sin(a) * w * 1.35 * q))], [.24 * q, .34 * q], KK(10), 1, True) or torus('Gelb', O + Vector((cos(a) * w * 1.35 * q, h * q, sin(a) * w * 1.35 * q)), .32 * q, .07 * q, None, KK(12), 5) for a, w, h in ((0, 0, 1.9), (1.2, .55, 1.3), (2.9, .6, 1.6), (4.6, .55, 1.0))]
    else: ball('KorL', O + Vector((0, .42 * q, 0)), (1.05 * q, .72 * q, .95 * q), 14, 9); [torus('KorP', O + Vector((0, (.35 + .2 * k) * q, 0)), (1.03 - .16 * k * k * .7) * q, .07 * q, (r.uniform(-.15, .15), 0, r.uniform(-.15, .15)), KK(18), 5) for k in range(3)]
koralle((0, 0, 0), 1.5, 0, 0); koralle((2.1, 0, .5), 1.2, 1, 1); koralle((-1.9, 0, .7), 1.1, 2, 2); ball('Sand', (0, -.35, .2), (3.6, .6, 2.2), 14, 6); finish('BU_Koralle')
# ---- Korallengrotte: Durchfahrt 23 m breit, 12 m hoch, 30 m lang; innen leuchtende Korallen und Quallenlichter
W0, HB, L0 = 11.8, 4.6, 15.0; r = random.Random(77); NB, NL = KK(22), 7
inn = lambda a, k: (-cos(a) * (W0 + .6 * sin(a * 5 + k)), HB + sin(a) * (7.6 + .5 * sin(a * 7 + k * 1.7)))
for aus in (0, 1):
    VG = []; F0 = []; F1 = []; pf = [0] + [HB * .5] ; KG = NB + 3
    for k in range(NL + 1):
        z = -L0 + 2 * L0 * k / NL; RZ = random.Random(100 + k * 3 + aus)
        ring = [(-W0, -.5)] + [inn(pi * j / NB, k) for j in range(NB + 1)] + [(W0, -.5)] if not aus else [(-W0 - 9, -.8)] + [(-cos(pi * j / NB) * (W0 + 8.5 + RZ.uniform(-1.1, 1.1) + 1.5 * sin(k * 1.3)), HB - 1 + sin(pi * j / NB) * (14.2 + RZ.uniform(-1.3, 1.3) + 2.2 * sin(k * .9))) for j in range(NB + 1)] + [(W0 + 9, -.8)]
        zz = z if not aus else z * .96; VG += [(x, y, zz + (RZ.uniform(-.5, .5) if aus and 0 < k < NL else 0)) for x, y in ring]
    for k in range(NL):
        for j in range(KG - 1): q = (k * KG + j, k * KG + j + 1, (k + 1) * KG + j + 1, (k + 1) * KG + j); (F1 if ((j + (k * 5) % 7 // 6) % 6 == 2 if aus else j in (3, NB - 2)) else F0).append(q[::-1] if aus else q)
    mesh(VG, F0, 'Fels' if aus else 'FelsD', False); mesh(VG, F1, 'FelsH' if aus else 'KorL', False)
    if not aus: VI = VG
    else:
        for e, s in ((0, -1), (NL, 1)): # Stirnseiten schliessen
            vv = VI[e * KG:(e + 1) * KG] + VG[e * KG:(e + 1) * KG]; f = [(j, j + 1, KG + j + 1, KG + j) for j in range(KG - 1)]; mesh(vv, [q if s > 0 else q[::-1] for q in f], 'FelsH', False)
for s in (-1, 1): # Korallenkranz am Portal, Wasserfall-Moos, Felsfuesse
    for k in range(9):
        a = pi * (k + .5) / 9; x, y = -cos(a) * (W0 + 1.7), HB + sin(a) * 9.4; m = ('KorR', 'KorO', 'KorP', 'KorL')[k % 4]; rr = random.Random(k + 5 * s); d = Vector((-cos(a), sin(a) * .8 + .2, s * .55)).normalized(); [ast((x + rr.uniform(-.6, .6), y, s * (L0 - .3)), (d + Vector((rr.uniform(-.4, .4), rr.uniform(-.2, .4), 0))).normalized(), 1.25, .3, m, 1, rr) for _ in range(2)]
    for k in range(4): torus(('Creme', 'Rosa')[k % 2], (s * (14 + 1.6 * k), .5 + .1 * k, s * (L0 + .8 + .5 * k)), .55, .2, (pi / 2, 0, .3 * k), 12, 5)
    fels((s * 17.5, -.6, L0 - 1), 4.2, 6.5, 40 + s); fels((s * 17.5, -.6, -L0 + 1), 4.2, 5.5, 44 + s); busch((s * 17, 13.5, 3), 3.6, 50 + s); busch((s * 9, 17.8, -5), 3.4, 54 + s); koralle((s * 14.2, 0, L0 + 2.4), 1.5, 1 + (s > 0), 60 + s); koralle((s * 14.4, 0, -L0 - 2.4), 1.5, 0, 62 + s)
    for k in range(6): z = -12.5 + 5 * k; koralle((s * 11.4, .1, z), .85, k % 3, 70 + k); ball('GlutT', (s * 11.1, 5.4 + (k % 2) * 1.2, z + 1.4), (.45, .62, .62), 9, 7)
for k in range(5): x = (-5, 4.5, 0, -4, 5)[k]; z = -11 + 5.4 * k; y = 10.2 - abs(x) * .16; ball('GlutT', (x, y, z), (.85, .6, .85), 13, 8); torus('GlutP', (x, y - .2, z), .72, .1, None, 14, 5); [tube('GlutT', [(x + cos(a) * .45, y - .3, z + sin(a) * .45), (x + cos(a + .5) * .55, y - 1.2, z + sin(a + .5) * .55), (x + cos(a) * .35, y - 2.0, z + sin(a) * .35)], .05, 4, 3) for a in (0, 1.57, 3.14, 4.71)]
finish('BU_Grotte')
# ---- Strandbar mit Strohdach, Fackel, Riesenmuschel, Fischerboot
klotz('HolzT', (0, .35, 0), (9.6, .5, 6.4)); [tube('Stamm', [(s * 4.2, .4, z), (s * 4.2, 4.8, z)], .2, 8, 1) for s in (-1, 1) for z in (-2.6, 2.6)]; klotz('HolzT2', (0, 1.3, 2.3), (8, 1.5, .3)); klotz('Creme', (0, 2.15, 2.45), (8.6, .2, 1.2)); [klotz(('Koral', 'Tuerk', 'Gelb')[k % 3], (-3.5 + k, 1.3, 2.48), (.72, 1.2, .08), None, .03) for k in range(8)]; klotz('HolzT2', (0, 2.6, -2.7), (8.4, 4.2, .2)); [klotz('HolzT', (0, y, -2.35), (7.4, .12, .6)) for y in (2.4, 3.5)]
[lathe(('Koral', 'Tuerk', 'Gelb', 'Gruen')[k % 4], [(0, 0), (.16, 0), (.16, .42), (.06, .56), (.06, .74), (0, .74)], (-3.2 + .72 * k, 2.46 + 1.1 * (k % 2), -2.35), 8) for k in range(10)]
for i, (rw, y) in enumerate(((1.0, 4.6), (.72, 5.7), (.42, 6.8))): m = 'Stroh' if i % 2 == 0 else 'StrohD'; a, b = 6.2 * rw, 4.4 * rw; a2, b2 = 6.2 * (rw - .36), 4.4 * (rw - .36); v = [(-a, y, -b), (a, y, -b), (a, y, b), (-a, y, b), (-a2, y + 1.45, -b2), (a2, y + 1.45, -b2), (a2, y + 1.45, b2), (-a2, y + 1.45, b2)]; mesh(v, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 7, 6, 5), (0, 1, 2, 3)], m, False); [tube('StrohD' if m == 'Stroh' else 'Stroh', [(-a + 2 * a * (k + .5) / 14, y + .1, b), (-a + 2 * a * (k + .5) / 14, y - .38, b + .12)], .1, 4, 1) for k in range(14)]
lathe('Gelb', [(.2, 0), (.85, 1.5), (.8, 1.55), (0, 1.3)], (-1.2, 7.6, 0), 18, ro=(0, 0, .25)); ball('KorP', (-1.55, 9.2, 0), (.45,) * 3, 10, 7); tube('Koral', [(-1.3, 8.9, 0), (-.6, 10.2, 0)], .07, 5, 1)
for k in range(3): x = -2.6 + 2.6 * k; lathe('HolzT', [(0, 0), (.12, 0), (.12, 1.0), (.55, 1.05), (.55, 1.25), (0, 1.25)], (x, 0, 3.8), 12)
[ball('GlutF', (-3.6 + 1.8 * k, 4.35, 2.9), (.24, .3, .24), 8, 6) for k in range(5)]; finish('BU_Bar')
tube('HolzT', [(0, -.2, 0), (0, 3.0, 0)], .11, 7, 1); lathe('Stroh', [(.12, 0), (.36, .75), (.4, .8), (0, .8)], (0, 2.8, 0), 12); [torus('HolzT', (0, 2.8 + y, 0), .16 + y * .28, .035, None, 12, 4) for y in (.2, .5)]; ball('GlutF', (0, 3.95, 0), (.32, .62, .32), 10, 8, fn=lambda x, y, z: (x * (1 - max(0, y) * .8), y, z * (1 - max(0, y) * .8))); torus('Koral', (0, 1.3, 0), .13, .07, None, 10, 5); finish('BU_Fackel')
def schale(s): # Riesenmuschel-Haelfte mit Rippen
    n, k = KK(26), 6; V = []; F = []
    for i in range(k + 1):
        t = i / k
        for j in range(n + 1): a = pi * j / n; q = 3.2 * (1 + .09 * cos(j * pi * 2 * 6 / n * 1.0)) * sin(t * pi / 2); V.append((-cos(a) * q, s * 1.35 * sin(t * pi) * .8 + s * .05, sin(a) * q * .95 - 1.5))
    for i in range(k):
        for j in range(n): q = (i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j); F += [q]
    mesh(V, F, 'KorP', True); mesh([(x * .97, y - s * .14, z) for x, y, z in V], [q[::-1] for q in F], 'Creme', True)
schale(-1); ball('Rosa', (0, .0, .1), (1.9, .45, 1.2), 14, 8); ball('GlutP', (0, .72, .25), (.72,) * 3, 16, 11); finish('BU_MuschelU'); schale(1); finish('BU_MuschelO')
VB = []; SN = 10
for i in range(SN + 1): t = i / SN * 2 - 1; w = 1.55 * (1 - abs(t) ** 2.6); h = .55 + .75 * t * t; VB += [(-w, h + .55, t * 4.4), (-w * .72, -.15 + .35 * t * t, t * 4.0), (w * .72, -.15 + .35 * t * t, t * 4.0), (w, h + .55, t * 4.4)]
FB = lambda q: [(i * 4 + q, i * 4 + q + 1, i * 4 + q + 5, i * 4 + q + 4) for i in range(SN)]
[mesh(VB, FB(q) + [f[::-1] for f in FB(q)], m, False) for q, m in ((0, 'Tuerk'), (1, 'HolzT'), (2, 'Tuerk'))]; [tube('Creme', [VB[i * 4 + q] for i in range(SN + 1)], .12, 6, 1) for q in (0, 3)]; [klotz('HolzT2', (0, .95, z), (2.6, .14, .6)) for z in (-1.6, .4, 2.2)]; tube('HolzT', [(0, 0, .6), (0, 6.4, .6)], .13, 7, 1); mesh([(0, 6.1, .6), (0, 1.8, .6), (.5, 1.9, -3.2)], [(0, 1, 2), (2, 1, 0)], 'Creme', False); mesh([(0, 5.6, .7), (0, 1.8, .7), (.4, 1.9, 3.5)], [(0, 1, 2), (2, 1, 0)], 'Koral', False); finish('BU_Boot')
export('bucht.glb')
