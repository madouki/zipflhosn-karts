"""Zipflhosn Karts R109: Zwergenschmiede (Strecke 5) - Schmiedehalle zum Durchfahren, Fallhaemmer, Zwergentor aus zwei Steinriesen, Kupferkuppel-Haeuser,
Basaltsaeulen, Vulkankiefern, Glutkristalle, Essen, Laternen, Blasebalg, Zahnraeder, Schmiedezwerge und der grosse Vulkan. Eigene Entwuerfe.
y oben, +z zur Strasse. "Glut..." pulsiert im Takt der Musik. Aufruf: python3 art/r109/create_schmiede.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); s9 = open(os.path.join(H9, '../r108/create_spuk.py')).read(); __file__ = os.path.join(H9, '../r108/create_spuk.py'); exec(s9[:s9.index('# ---- Ballvilla')])
mat('Basalt', (.23, .21, .30), .8); mat('BasaltH', (.36, .33, .45), .75); mat('Block', (.42, .36, .42), .85); mat('BlockD', (.26, .22, .29), .9); mat('Kupfer', (.80, .33, .14), .32, .75); mat('Patina', (.16, .50, .45), .6, .2); mat('EisenH', (.34, .35, .42), .38, .7)
mat('Kiefer', (.05, .30, .28), .85); mat('KieferH', (.10, .42, .34), .85); mat('Leder', (.38, .16, .07), .75); mat('Haut', (.88, .52, .36), .6); mat('BartR', (.75, .22, .05), .8); mat('BartW', (.88, .84, .78), .85); mat('Kittel', (.08, .28, .50), .75); mat('KittelR', (.55, .08, .08), .75)
mat('GlutL', (.30, .04, .0), .6, 0, (1, .20, .01), 1.25); mat('GlutH', (.35, .12, .02), .5, 0, (1, .42, .05), 1.45); mat('GlutV', (.70, .40, 1), .3, 0, (.45, .12, .9), 1.0)
def quader(m, c, s, ro=None, b=.12): box(m, c, s, ro, b)
def niete(pts, r=.13): [ball('Gold', p, r, 6, 4) for p in pts]
def zahnrad(R, t, n, c=(0, 0, 0), ro=(pi / 2, 0, 0), m='Kupfer'):
    lathe(m, [(R * .62, -t), (R * .9, -t), (R * .9, t), (R * .62, t), (R * .62, -t)], c, 28, ro=ro); lathe('EisenH', [(0, -t * 1.5), (R * .2, -t * 1.5), (R * .2, t * 1.5), (0, t * 1.5)], c, 14, ro=ro)
    for k in range(n): a = 2 * pi * k / n; quader(m, Vector(c) + rot((cos(a) * R * .97, 0, sin(a) * R * .97), ro), (R * .24, t * 1.9, R * .22), None if ro is None else tuple((ro[0], 0, 0)) if False else (0, 0, a) if ro == (pi / 2, 0, 0) else (a, 0, 0) if False else (0, 0, a), .03)
    for k in range(5): a = 2 * pi * k / 5; tube(m, [Vector(c) + rot((cos(a) * R * .15, 0, sin(a) * R * .15), ro), Vector(c) + rot((cos(a) * R * .7, 0, sin(a) * R * .7), ro)], R * .07, 6, 1)
# ---- Schmiedehalle: 36 m lang, Durchfahrt 24 m, Kupfertonne mit Rippen, Oefen an den Waenden, drei Essen
L = 18; B = [(12.4 * cos(pi * i / 16), 6.5 + 6.6 * sin(pi * i / 16)) for i in range(17)]; BO = [(14.6 * cos(pi * i / 16), 6.6 + 8.2 * sin(pi * i / 16)) for i in range(17)]
mesh([(x, y, z) for z in (-L, L) for x, y in B], [(i, i + 1, i + 18, i + 17) for i in range(16)], 'Gewoelbe', False)
v = [(x, y, z) for z in (-L, L) for x, y in BO]; mesh(v, [(i, i + 17, i + 18, i + 1) for i in range(16)], 'Kupfer', True)
for z in (-L, L): mesh([(x, y, z) for x, y in B] + [(x, y, z) for x, y in BO], [(i, i + 1, i + 18, i + 17) for i in range(16)], 'Block', False)
for z in (-L + .3, -9, 0, 9, L - .3): tube('Patina', [(x * 1.01, y + .05, z) for x, y in BO], .34, 7, 1); tube('EisenH', [(x * .985, y * .99, z) for x, y in B], .3, 6, 1); niete([(x * 1.03, y + .35, z) for x, y in BO[2:15:2]], .2)
for z in (-L - .25, L + .25): # Bogenrand aus Keilsteinen, Kupfergesicht der Feuerstelle ueber dem Tor
    for i in range(16): a = pi * (i + .5) / 16; quader('BlockD' if i % 2 else 'Block', (13.5 * cos(a), 6.55 + 7.4 * sin(a), z), (1.9, 2.45, 1.1), (0, 0, a - pi / 2), .14)
    s = 1 if z > 0 else -1; lathe('Kupfer', [(0, -.5), (2.7, -.5), (3.0, 0), (2.5, .45), (0, .55)], (0, 15.6, z), 30, ro=(pi / 2 * s, 0, 0)); [lathe('GlutH', [(0, -.1), (.52, -.1), (.42, .16), (0, .2)], (x, 16.3, z + s * .45), 16, ro=(pi / 2 * s, 0, 0)) for x in (-1.05, 1.05)]; tube('GlutH', [(-1.35, 15.1, z + s * .55), (-.7, 14.45, z + s * .6), (.7, 14.45, z + s * .6), (1.35, 15.1, z + s * .55)], .2, 7, 5); [tube('Eisen', [(x * 1.7, 17.35 + abs(x) * .0, z + s * .5), (x * .5, 17.0, z + s * .55)], .17, 6, 1) for x in (-1, 1)]; niete([(2.75 * cos(a), 15.6 + 2.75 * sin(a), z + s * .32) for a in [pi * k / 6 for k in range(12)]], .15)
for s in (-1, 1):
    quader('Block', (s * 15.4, 3.4, 0), (6.0, 7.6, 2 * L), None, .25); quader('BlockD', (s * 15.4, .5, 0), (6.6, 1.6, 2 * L + .6), None, .2); quader('Patina', (s * 15.6, 7.5, 0), (6.8, .6, 2 * L + .8), None, .15)
    for z in (-12.5, -4.2, 4.2, 12.5): # Oefen: Rundbogen mit Glut, Kupferhaube
        P = [(-1.9, .5), (1.9, .5), (1.9, 2.6)] + [(1.9 * cos(a), 2.6 + 1.9 * sin(a)) for a in (.5, 1.05, 1.57, 2.1, 2.64)] + [(-1.9, 2.6)]; mesh([(s * 12.33, y, z + x) for x, y in P], [tuple(range(len(P)))], 'GlutL', False); tube('Kupfer', [(s * 12.25, y, z + x) for x, y in P + P[:1]], .26, 7, 1); [tube('Eisen', [(s * 12.2, .6, z + x), (s * 12.2, 4.2 - abs(x) * .6, z + x)], .09, 5, 1) for x in (-1.2, -.4, .4, 1.2)]
        for zz in (z,): fenster((s * 18.42, 2.4, zz), .95, 3.0, s * pi / 2, 0, 'GlutF', 'Kupfer')
    for z in (-L - .1, L + .1): fenster((s * 15.6, 2.4, z), 1.1, 3.4, 0 if z > 0 else pi, 0, 'GlutF', 'Kupfer')
    [tube('Kupfer', [(s * 12.1, 7.0 + k * .7, -L + .5), (s * 12.0, 7.0 + k * .7, L - .5)], .22, 7, 1) for k in (0, 1)]
for x, z, h, r in ((-15.5, -11, 25, 2.1), (15.7, -3, 30, 2.5), (-15.4, 11, 21, 1.8)): # Essen mit Glutkranz
    lathe('Block', [(r * 1.35, 7), (r * 1.1, 9), (r * .82, h * .8), (r * .8, h - 1.2), (r * 1.08, h - .6), (r * 1.08, h), (r * .7, h), (r * .65, h - 1.5)], (x, 0, z), 14); lathe('GlutH', [(r * .7, h - .5), (0, h - .3)], (x, 0, z), 14); [torus('Kupfer', (x, y, z), r * q, .2, None, 20, 6) for y, q in ((h * .55, .98), (h * .8, .87))]
finish('SM_Halle')
# ---- Fallhammer: Ursprung = Drehpunkt, Arm nach +x (6 m bis Kopfmitte); Bock getrennt
tube('HolzH', [(-1.6, 0, 0), (6.2, .12, 0)], [.42, .36], 8, 1); [torus('Kupfer', (x, 0, 0), .46, .1, (0, 0, pi / 2), 16, 6) for x in (.7, 2.4, 4.2)]; lathe('EisenH', [(0, -1.35), (.34, -1.35), (.34, 1.35), (0, 1.35)], (0, 0, 0), 14, ro=(pi / 2, 0, 0))
quader('EisenH', (6.0, -.1, 0), (2.5, 2.3, 3.3), None, .28); quader('Kupfer', (6.0, .35, 0), (2.7, .42, 3.5), None, .08); quader('GlutL', (6.0, -1.3, 0), (2.2, .28, 3.0), None, .08); quader('EisenH', (-1.7, -.1, 0), (1.1, 1.3, 1.5), None, .15); niete([(6.0 + a, .35, s * 1.8) for a in (-.8, 0, .8) for s in (-1, 1)], .12); finish('SM_Hammer')
for s in (-1, 1): mesh([(-1.1, -2, s * 1.0 - .28), (1.1, -2, s * 1.0 - .28), (.4, .6, s * 1.0 - .28), (-.4, .6, s * 1.0 - .28), (-1.1, -2, s * 1.0 + .28), (1.1, -2, s * 1.0 + .28), (.4, .6, s * 1.0 + .28), (-.4, .6, s * 1.0 + .28)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'BlockD', False); lathe('Kupfer', [(0, -.2), (.5, -.2), (.5, .2), (0, .2)], (0, 0, s * 1.32), 14, ro=(pi / 2, 0, 0))
finish('SM_Bock')
# ---- Zwerg: gedrungen, Bart, Helm. Ursprung Fuesse; g = Massstab, stein = Statue
def zwerg(o, g, stein=False, bart='BartR', kit='Kittel', arme=None, dr=0):
    M = (lambda a: 'Block') if stein else (lambda a: a); D = (lambda a: 'BlockD') if stein else (lambda a: a); V = lambda x, y, z: Vector(o) + rot((x * g, y * g, z * g), (0, dr, 0)); q = 1
    for s in (-1, 1): ball(D('Leder'), V(s * .3, .16, .12), (.26 * g, .2 * g, .38 * g), 12, 7, (0, dr, 0)); tube(D('Dach'), [V(s * .28, .2, 0), V(s * .28, .7, 0)], .2 * g, 8, 1)
    lathe(M(kit), [(.0, .45 * g), (.56 * g, .5 * g), (.66 * g, .9 * g), (.6 * g, 1.4 * g), (.36 * g, 1.75 * g), (0, 1.8 * g)], o, 24); torus(D('Leder'), V(0, .86, 0), .665 * g, .075 * g, None, 24, 6); quader(M('Gold'), V(0, .86, .67), (.3 * g, .24 * g, .1 * g), (0, dr, 0), .02 * g)
    ball(M('Haut'), V(0, 2.02, .05), (.42 * g, .4 * g, .4 * g), 16, 11); ball(M('Haut'), V(0, 1.98, .47), (.13 * g, .12 * g, .14 * g), 9, 7)
    for s in (-1, 1): ball(D('Geist') if not stein else 'GlutH', V(s * .17, 2.12, .38), (.075 * g, .09 * g, .05 * g), 8, 6); (None if stein else ball('GeistD', V(s * .165, 2.12, .425), (.035 * g, .05 * g, .02 * g), 6, 5)); tube(M(bart), [V(s * .06, 2.25, .43), V(s * .3, 2.27, .32)], .055 * g, 6, 1)
    b = 'BlockD' if stein else bart; ball(b, V(0, 1.62, .34), (.45 * g, .42 * g, .28 * g), 16, 10); [ball(b, V(x, y, .4), (.17 * g, .34 * g, .15 * g), 10, 7, (0, dr, x * .5)) for x, y in ((-.28, 1.32), (0, 1.16), (.28, 1.32))]; [ball(b, V(s * .17, 1.84, .46), (.2 * g, .085 * g, .1 * g), 9, 6, (0, dr, -s * .35)) for s in (-1, 1)]; torus(M('Gold'), V(0, 1.2, .42), .13 * g, .04 * g, None, 12, 5)
    lathe(M('Kupfer') if stein else 'EisenH', [(.47 * g, 0), (.46 * g, .16 * g), (.34 * g, .36 * g), (0, .48 * g)], V(0, 2.2, .02), 20); torus(M('Gold'), V(0, 2.22, .02), .47 * g, .055 * g, None, 22, 6)
    [tube(M('BartW'), [V(s * .44, 2.38, 0), V(s * .72, 2.5, 0), V(s * .82, 2.86, 0)], [.1 * g, .08 * g, .02 * g], 7, 4) for s in (-1, 1)]
    for s, p in zip((-1, 1), arme or ((-.75, .95, .35), (.75, .95, .35))): e = ((s * .55 + p[0]) / 2 + s * .22, (1.42 + p[1]) / 2 - .05, p[2] * .5); tube(M(kit), [V(s * .48, 1.45, 0), V(*e)], [.2 * g, .17 * g], 8, 2); tube(M('Haut'), [V(*e), V(*p)], [.14 * g, .12 * g], 8, 2); ball(D('Leder'), V(*p), .17 * g, 10, 7)
    return V
def hammer(a, b, g, m='EisenH'): # Stiel a -> Kopf b
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); tube('HolzH' if m == 'EisenH' else 'BlockD', [a, b], .09 * g, 7, 1); n = d.cross(Vector((0, 0, 1))).normalized(); r = math.atan2(n.y, n.x); quader(m, b, (1.05 * g, .52 * g, .52 * g), (0, 0, r), .07 * g); [quader('Kupfer', b + n * s * .36 * g, (.1 * g, .58 * g, .58 * g), (0, 0, r), .02 * g) for s in (-1, 1)]
# Zwergentor: zwei Steinriesen, die ihre Haemmer ueber der Strasse kreuzen
for s in (-1, 1):
    quader('BlockD', (s * 16.4, .9, 0), (7.2, 2.4, 6.4), None, .25); quader('Kupfer', (s * 16.4, 2.0, 0), (7.4, .35, 6.6), None, .06); mesh([(s * 16.4 + x, .75 + y, 3.24) for x, y in ((-1.2, 0), (0, -.55), (1.2, 0), (0, .55))], [(0, 1, 2, 3)], 'GlutH', False)
    zwerg((s * 16.4, 2.1, 0), 4.6, True, arme=((-1.0, 1.75, .45), (1.0, 1.75, .45)) if 0 else (((.45, 1.35, .62), (-.05, 1.0, .72))[::1] if s > 0 else ((.05, 1.0, .72), (-.45, 1.35, .62)))); hammer((s * 17.4, 5.2, 3.2), (-s * 1.9, 17.6, 3.2 if s > 0 else 2.2), 3.6, 'EisenH')
finish('SM_Tor')
# ---- Schmiedezwerge (Koerper, dazu ein Amboss) - im Spiel wippen sie im Takt
zwerg((0, 0, 0), 1.15, False, 'BartR', 'Kittel', ((-.5, 1.0, .55), (.55, 1.9, .3))); hammer((.63, 2.18, .35), (.95, 3.1, .3), 1.05); finish('SM_Zwerg0')
zwerg((0, 0, 0), 1.15, False, 'BartW', 'KittelR', ((-.8, 2.35, .15), (.8, 2.35, .15))); [lathe('HolzH', [(.2, 0), (.24, .2), (.2, .45), (0, .45)], (s * .92, 2.75, .17), 12) for s in (-1, 1)]; [lathe('BartW', [(0, .16), (.21, .1), (.23, 0)], (s * .92, 3.18, .17), 12) for s in (-1, 1)]; finish('SM_Zwerg1')
quader('HolzH', (0, .45, 0), (1.3, .9, 1.1), None, .1); lathe('EisenH', [(.55, .85), (.38, 1.05), (.42, 1.3), (0, 1.3)], (0, 0, 0), 4, ro=(0, pi / 4, 0)); quader('EisenH', (0, 1.5, 0), (1.6, .42, .7), None, .06); lathe('EisenH', [(.3, 0), (.0, 1.0)], (.75, 1.52, 0), 10, ro=(0, 0, -pi / 2)); quader('GlutH', (-.2, 1.76, 0), (.7, .12, .2), None, .03); finish('SM_Amboss')
# ---- Haus: runder Steinsockel mit Kupferkuppel
lathe('Block', [(3.9, -.3), (3.7, .8), (3.45, 3.6), (3.6, 4.0)], (0, 0, 0), 20); lathe('BlockD', [(4.0, 0), (4.0, .8), (3.7, .9)], (0, 0, 0), 20); lathe('Kupfer', [(4.3, 3.7), (4.2, 4.2), (3.5, 5.7), (2.2, 6.9), (.8, 7.5), (0, 7.6)], (0, 0, 0), 28); torus('Patina', (0, 3.85, 0), 4.25, .2, None, 30, 6); [tube('Patina', [(cos(a) * r, y + .06, sin(a) * r) for r, y in ((4.2, 4.2), (3.5, 5.7), (2.2, 6.9), (.8, 7.5))], .13, 5, 3) for a in [2 * pi * k / 8 + .2 for k in range(8)]]
o = lambda a, x, y, z: rot((x, y, z), (0, a, 0))
for a, w in ((-.62, 1.0), (2.2, .9), (-2.0, .9)): K = [(cos(k * pi / 10) * w, 2.2 + sin(k * pi / 10) * w) for k in range(20)]; mesh([o(a, x, y, 3.72) for x, y in K], [tuple(range(20))], 'GlutF', False); tube('Kupfer', [o(a, x, y, 3.76) for x, y in K + K[:1]], .16, 6, 1); tube('Kupfer', [o(a, -w, 2.2, 3.8), o(a, w, 2.2, 3.8)], .06, 5, 1); tube('Kupfer', [o(a, 0, 2.2 - w, 3.8), o(a, 0, 2.2 + w, 3.8)], .06, 5, 1)
quader('Block', (.7, 1.5, 3.3), (3.0, 3.4, 1.4), None, .15); P = [(x - .65, y) for x, y in [(.35, .0), (2.35, .0), (2.35, 1.9), (2.05, 2.6), (1.35, 2.95), (.65, 2.6), (.35, 1.9)]]; mesh([(x, y, 4.03) for x, y in P], [tuple(range(7))], 'HolzH', False); tube('Kupfer', [(x, y, 4.06) for x, y in P], .16, 6, 1); ball('Gold', (.1, 1.3, 4.15), .11, 7, 5); [quader('BlockD', (.7, .1, 4.4 + k * .4), (2.8 - k * .3, .3 - k * .1, .7), None, .05) for k in range(2)]
lathe('Block', [(.75, 0), (.6, 2.6), (.8, 2.8), (.8, 3.2), (.5, 3.2)], (-1.6, 5.8, -1.2), 10); lathe('GlutH', [(.5, 3.1), (0, 3.15)], (-1.6, 5.8, -1.2), 10); finish('SM_Haus')
# ---- Basaltsaeulen (sechseckig) mit Glutadern
def basalt(n, R, hm, seed, glut=True):
    r = random.Random(seed); pts = [(0, 0)] + [(cos(k * pi / 3 + pi / 6) * R * 1.72, sin(k * pi / 3 + pi / 6) * R * 1.72) for k in range(6)] + [(cos(k * pi / 3) * R * 3, sin(k * pi / 3) * R * 3) for k in range(6)]
    for i, (x, z) in enumerate(pts[:n]): h = hm * (1 - .16 * math.hypot(x, z) / R + r.uniform(-.16, .12)); h = max(.8, h); mesh([(x + cos(k * pi / 3) * R * q, y, z + sin(k * pi / 3) * R * q) for y, q in ((-.4, .98), (h - .14, .96), (h, .84)) for k in range(6)], [(a * 6 + k, a * 6 + 6 + k, a * 6 + 6 + (k + 1) % 6, a * 6 + (k + 1) % 6) for a in (0, 1) for k in range(6)] + [tuple(range(17, 11, -1))], 'BasaltH' if (i + seed) % 3 == 0 else 'Basalt', False)
    if glut: [quader('GlutL', (cos(a) * R * 1.72, .5, sin(a) * R * 1.72), (.16, 1.1, .16), (0, a, 0), .02) for a in [k * pi / 3 + pi / 6 for k in range(6)]]
basalt(13, 1.25, 9.5, 3); finish('SM_Basalt'); basalt(10, 1.05, 4.2, 6); finish('SM_BasaltK')
# ---- Vulkankiefer: windschief, Etagen aus flachen Kissen
tube('Rinde', [(0, -.3, 0), (.3, 2, .1), (1.0, 4.6, 0), (1.1, 7.2, -.1), (1.9, 9.4, 0)], [.62, .46, .36, .27, .12], 9, 5); [tube('Rinde', [(cos(a) * .3, .5, sin(a) * .3), (cos(a) * 1.5, -.1, sin(a) * 1.5)], [.3, .12], 6, 1) for a in (.4, 2.4, 4.5)]
fl = lambda x, y, z: (x * (1 + .09 * sin(z * 6 + y * 3)), y * (1 if y > 0 else .35), z * (1 + .09 * sin(x * 7)))
for i, (c, r) in enumerate([((-1.3, 5.0, .9), 2.0), ((3.0, 5.7, -.6), 2.2), ((.2, 7.2, -1.3), 1.9), ((2.7, 8.1, .9), 2.0), ((.9, 9.0, .5), 1.7), ((2.3, 10.0, 0), 2.1)]): ball('KieferH' if i % 2 else 'Kiefer', c, (r, r * .5, r * .85), 15, 9, fn=fl); tube('Rinde', [(.9, c[1] - .9, 0), (c[0], c[1], c[2])], [.2, .1], 5, 2)
finish('SM_Kiefer'); lathe('Rinde', [(.6, -.3), (.4, 3), (.25, 9)], (.6, 0, 0), 6); [ball('KieferH' if i % 2 else 'Kiefer', c, (r, r * .5, r * .85), 9, 5) for i, (c, r) in enumerate([((-1.3, 5.0, .9), 2.0), ((3.0, 5.7, -.6), 2.2), ((.2, 7.2, -1.3), 1.9), ((2.7, 8.1, .9), 2.0), ((2.0, 9.8, 0), 2.1)])]; finish('SM_KieferF')
# ---- Kristalle, Laterne, Blasebalg, Zahnrad
for x, z, h, r, tx, tz, m in ((0, 0, 3.4, .62, 0, .08, 'GlutL'), (.9, .3, 2.2, .45, .15, -.4, 'GlutH'), (-.8, .4, 2.5, .48, .2, .38, 'GlutV'), (.2, -.8, 2.0, .4, -.4, -.1, 'GlutL'), (-.4, 1.0, 1.4, .34, .5, .2, 'GlutH')): lathe(m, [(r * .8, -.2), (r, h * .72), (0, h)], (x, 0, z), 6, ro=(tx, 0, tz))
basalt(7, .55, .8, 2, False); finish('SM_Kristall')
quader('BlockD', (0, .3, 0), (1.2, .9, 1.2), None, .12); tube('EisenH', [(0, .6, 0), (0, 4.6, 0), (0, 5.4, .5), (0, 5.5, 1.4)], [.17, .14, .12, .1], 7, 4); lathe('Kupfer', [(0, .75), (.2, .6), (.62, .2), (.62, .08)], (0, 4.55, 1.45), 8); lathe('GlutF', [(.48, .1), (.42, -.75), (0, -.75)], (0, 4.55, 1.45), 8); lathe('Kupfer', [(.52, 0), (.4, -.2), (0, -.35)], (0, 3.8, 1.45), 8); [tube('Kupfer', [(cos(a) * .52, 4.65, 1.45 + sin(a) * .52), (cos(a) * .46, 3.78, 1.45 + sin(a) * .46)], .04, 4, 1) for a in [pi * k / 4 for k in range(8)]]; finish('SM_Laterne')
[lathe('Leder', [(2.0 - .12 * (k % 2), k * .16), (2.18 - .1 * (k % 2), k * .16 + .08), (2.0 - .12 * (k % 2), k * .16 + .16)], (0, 0, 0), 30) for k in range(4)]; lathe('Kupfer', [(2.15, .62), (2.2, .78), (1.9, .86), (0, .88)], (0, 0, 0), 30); [torus('GlutH', (0, .88, 0), r, .07, None, 26, 5) for r in (.55, 1.1, 1.6)]; niete([(cos(a) * 1.98, .84, sin(a) * 1.98) for a in [2 * pi * k / 12 for k in range(12)]], .1); finish('SM_Balg')
zahnrad(2.6, .28, 14); finish('SM_Rad')
# ---- Grosser Vulkan am Horizont (Lavastroeme liegen als eigene Flaechen auf dem Hang)
RV = lambda t: 100 * (1 - t) ** 1.55 + 17; wv = lambda a, t: 1 + .07 * sin(a * 5 + t * 3) + .035 * sin(a * 13 + 1)
N, K = 56, 14; v = [(cos(2 * pi * j / N) * RV(i / K) * wv(2 * pi * j / N, i / K), 108 * i / K - 8 + (3.5 * sin(2 * pi * j / N * 3) if i == K else 0), sin(2 * pi * j / N) * RV(i / K) * wv(2 * pi * j / N, i / K)) for i in range(K + 1) for j in range(N)]; mesh(v, [(i * N + j, (i + 1) * N + j, (i + 1) * N + (j + 1) % N, i * N + (j + 1) % N) for i in range(K) for j in range(N)], 'Basalt', True); lathe('GlutH', [(17, 96), (0, 94)], (0, 0, 0), 30)
for a0, w, l, dr in ((1.45, .085, .02, .35), (1.95, .05, .3, -.2), (1.0, .06, .22, .1), (2.55, .05, .45, .2), (.45, .05, .5, -.2)):
    pt = []; n = 16
    for i in range(n + 1): t = 1 - (1 - l) * i / n; a = a0 + dr * (1 - t) ** 1.3 + .05 * sin(i * 1.1); q = w * (.6 + .9 * (1 - t)); R = RV(t) * 1.0; pt += [(cos(a + d) * R * wv(a + d, t) * 1.012, 108 * t - 7.4, sin(a + d) * R * wv(a + d, t) * 1.012) for d in (-q, 0, q)]
    mesh(pt, [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(n) for j in (0, 1)], 'GlutL', False)
finish('SM_Vulkan'); export('schmiede.glb')
