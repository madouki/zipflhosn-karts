"""R122 Kuckucksuhr-Flug: grosses und kleines Zahnrad, Uhrenhaeusl, Querbalken mit Tannenzapfen-Gewichten, Pendel, Kuckuck.
Eigene Entwuerfe. y oben. Aufruf: python3 art/r122/create_uhr.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); P9 = os.path.join(H9, '../r108/create_spuk.py'); s9 = open(P9).read(); __file__ = P9; exec(s9[:s9.index('# ---- Ballvilla')])
if LOW: # Handy-Fassung: Kanten ohne Fase, Rohre mit weniger Seiten
    box0, tube0, ball0 = box, tube, ball
    def box(m, c, s, ro=None, b=.08): o = box0(m, c, s, ro); o.modifiers.clear(); [setattr(f, 'use_smooth', False) for f in o.data.polygons]; return o
    def tube(m, p, r, n=6, sub=3, *a, **k): return tube0(m, p, r, 3 if n < 6 else 4, 1 if len(p) > 6 else min(sub, 2), False)
    def ball(m, c, s, n=10, h=7, *a, **k): return ball0(m, c, s, max(5, int(n * .7)), max(4, int(h * .7)), *a, **k)
KK = lambda n: max(4, int(round(n * (1 if not LOW else .6)))); klotz = lambda m, c, s, ro=None, b=.08: box(m, c, s, ro, b)
mat('Nuss', (.36, .18, .08), .7, 0, (.36, .18, .08), .10); mat('NussH', (.58, .32, .14), .65, 0, (.58, .32, .14), .10); mat('Messing', (.95, .66, .20), .32, .55, (.95, .60, .16), .16); mat('Bronze', (.66, .36, .14), .4, .5, (.66, .34, .12), .12); mat('Gruen', (.16, .42, .16), .8); mat('GruenH', (.30, .60, .22), .8); mat('Rot', (.80, .10, .10), .5); mat('Weiss', (.97, .94, .86), .6, 0, (.97, .92, .8), .12); mat('Dunkel', (.08, .05, .04), .8); mat('Dach', (.62, .20, .12), .75); mat('Gelb', (1, .74, .16), .5); mat('Blau', (.16, .40, .78), .55); mat('GlutF', (1, .74, .34), .4, 0, (1, .52, .14), 1.5)
def rad(R, zn, dick, m, mh, sp):
    n = KK(40); lathe(m, [(R * .78, -dick / 2), (R * .78, dick / 2), (R * .92, dick / 2), (R * .92, -dick / 2), (R * .78, -dick / 2)], (0, 0, 0), n)
    for k in range(zn): q = 2 * pi * k / zn; klotz(m, (cos(q) * R * .97, 0, sin(q) * R * .97), (R * .17, dick * .9, R * 3.0 / zn), (0, -q, 0), .03)
    for k in range(sp): q = 2 * pi * k / sp; tube(mh, [(cos(q) * R * .16, 0, sin(q) * R * .16), (cos(q + .16) * R * .48, 0, sin(q + .16) * R * .48), (cos(q) * R * .82, 0, sin(q) * R * .82)], R * .055, 6, 2)
    lathe(mh, [(R * .24, -dick * .8), (R * .24, dick * .5), (R * .16, dick * .9), (R * .10, dick * 1.1), (0, dick * 1.15)], (0, 0, 0), KK(18)); tube('Weiss' if False else mh, [(cos(2 * pi * k / n) * R * .85, dick * .52, sin(2 * pi * k / n) * R * .85) for k in range(n + 1)], R * .022, 4, 1)
rad(5, 24, .8, 'Messing', 'Bronze', 5); finish('UH_RadA')
rad(2.7, 14, .7, 'Bronze', 'Messing', 4); finish('UH_RadB')
# ---- Uhrenhaeusl, 9 breit, 15 hoch, Blick nach +z
klotz('NussH', (0, 4.6, 0), (7.4, 8.4, 5.4), None, .15); [klotz('Nuss', (s * 3.7, 4.6, 2.7), (.7, 8.8, .7), None, .1) for s in (-1, 1)]; klotz('Nuss', (0, .4, 0), (8.6, .9, 6.6), None, .15); [klotz('Nuss', (0, y, 2.75), (7.6, .4, .4), None, .06) for y in (1.4, 8.6)]
mesh([(-3.7, 8.7, 2.7), (3.7, 8.7, 2.7), (0, 12.6, 2.7), (-3.7, 8.7, -2.7), (3.7, 8.7, -2.7), (0, 12.6, -2.7)], [(0, 1, 2), (5, 4, 3)], 'NussH', False)
for s in (-1, 1):
    klotz('Dach', (s * 2.7, 10.6, .2), (6.9, .5, 7.6), (0, 0, -s * .82), .12); [tube('Weiss', [(s * (.2 + 1.18 * k), 13.1 - 1.24 * k, 4.05), (s * (.8 + 1.18 * k), 12.2 - 1.24 * k, 4.1), (s * (1.38 + 1.18 * k), 11.9 - 1.24 * k, 4.05)], .13, 5, 2) for k in range(4)]
    [ball('Gruen' if k % 2 else 'GruenH', (s * (1.0 + .95 * k), 13.0 - .95 * k, 3.8), (.85, .42, .3), 9, 6) for k in range(4)]; [ball('Rot', (s * (1.5 + 1.0 * k), 12.75 - .95 * k, 4.05), (.24,) * 3, 7, 5) for k in range(3)]
def scheibe(m, c, R, n=30, s=1): V = [c] + [(c[0] + cos(2 * pi * k / KK(n)) * R, c[1] + sin(2 * pi * k / KK(n)) * R, c[2]) for k in range(KK(n))]; q = KK(n); mesh(V, [(0, k + 1, (k + 1) % q + 1) for k in range(q)], m, False)
def reif(m, c, R, w, n=30): tube(m, [(c[0] + cos(2 * pi * k / KK(n)) * R, c[1] + sin(2 * pi * k / KK(n)) * R, c[2]) for k in range(KK(n) + 1)], w, 6, 1)
def zeiger(m, c, a, l, w): x, y = -sin(a), cos(a); mesh([(c[0] - y * w - x * l * .15, c[1] + x * w - y * l * .15, c[2]), (c[0] + y * w - x * l * .15, c[1] - x * w - y * l * .15, c[2]), (c[0] + x * l, c[1] + y * l, c[2])], [(0, 1, 2), (2, 1, 0)], m, False)
def blatt(p, a, l): # Schnitzblatt: Oval mit Rippe, Winkel a
    x, y, z = p; ball('Gruen', (x + cos(a) * l * .5, y + sin(a) * l * .5, z), (l * .55, l * .26, .18), 9, 6, ) if False else [ball(m, (x + cos(a) * l * u, y + sin(a) * l * u, z + .04 * k), (l * r, l * r, .16), 8, 6) for k, (u, r, m) in enumerate(((.25, .24, 'Gruen'), (.52, .27, 'GruenH'), (.82, .17, 'Gruen')))]
# Zifferblatt
scheibe('Weiss', (0, 6.0, 2.86), 2.1); reif('Messing', (0, 6.0, 2.9), 2.15, .2); reif('Nuss', (0, 6.0, 2.88), 1.35, .05); [klotz('Dunkel', (sin(q) * 1.72, 6.0 + cos(q) * 1.72, 2.9), (.14, .42, .06), (0, 0, -q), 0) for q in [2 * pi * k / 12 for k in range(12)]]
zeiger('Dunkel', (0, 6.0, 2.98), -.9, 1.2, .14); zeiger('Dunkel', (0, 6.0, 3.02), .7, 1.75, .1); ball('Messing', (0, 6.0, 3.02), (.2, .2, .12), 8, 6)
klotz('Dunkel', (0, 10.0, 2.66), (1.7, 1.7, .2), None, 0); reif('Messing', (0, 10.0, 2.8), 1.15, .14, 20); klotz('Gelb', (0, 9.85, 2.85), (.6, .6, .3), None, .1); ball('Gelb', (0, 10.35, 2.95), (.34,) * 3, 9, 7); mesh([(-.14, 10.35, 3.2), (.14, 10.35, 3.2), (0, 10.3, 3.6), (0, 10.48, 3.2)], [(0, 1, 2), (1, 3, 2), (3, 0, 2)], 'Rot', False)
[(klotz('GlutF', (s * 2.7, 3.0, 2.72), (1.0, 1.5, .1), None, 0), klotz('Weiss', (s * 2.7, 3.0, 2.8), (.1, 1.5, .1), None, 0), klotz('Weiss', (s * 2.7, 3.0, 2.8), (1.0, .1, .1), None, 0), klotz('Rot', (s * 2.7, 2.05, 3.0), (1.4, .4, .5), None, .08)) for s in (-1, 1)]; klotz('Nuss', (0, 2.4, 2.75), (1.7, 3.0, .2), None, .05); ball('Messing', (.5, 2.4, 2.95), (.13,) * 3, 7, 5)
[blatt((s * 3.9, 8.4, 3.1), pi / 2 + s * (.5 + 1.9 * k), 1.9) for s in (-1, 1) for k in (0, 1)]; finish('UH_Haus')
# ---- Querbalken ueber dem Graben (Spannweite 25, Oberkante y=2.4) mit Blattschnitzerei, Zifferblatt, zwei Zapfen an Ketten
klotz('Nuss', (0, 1.0, 0), (30, 1.6, 2.6), None, .2); klotz('Messing', (0, 1.95, 0), (30.4, .3, 3.0), None, .06); klotz('Messing', (0, .1, 0), (30.2, .22, 2.8), None, .05)
for s in (-1, 1):
    klotz('NussH', (s * 14.4, .2, 0), (3.6, 4.6, 4.0), None, .25); ball('Messing', (s * 14.4, 3.2, 0), (1.0, 1.0, 1.0), 12, 9); tube('Nuss', [(s * 12.6, -2.0, 0), (s * 10.8, -.9, 0), (s * 8.4, .2, 0)], .5, 7, 3)
    for z in (-1, 1): [ball(m, (s * (3.6 + 1.5 * k), 1.0 + .3 * sin(k * 2.1), z * 1.35), (.9, .45, .22), 9, 6) for k, m in enumerate(('Gruen', 'GruenH', 'Gruen', 'GruenH', 'Gruen'))]; [ball('Rot', (s * (4.3 + 1.6 * k), 1.35, z * 1.5), (.26,) * 3, 7, 5) for k in range(3)]
    x = s * 9.6; L = 5.5 + (1.6 if s > 0 else 0); [ball('Messing', (x, -.3 - .42 * k, 0), (.16 if k % 2 else .10, .24, .10 if k % 2 else .16), 6, 5) for k in range(int(L / .42))]; y0 = -.3 - L
    lathe('Nuss', [(0, 0), (.45, -.2), (.95, -.9), (1.05, -1.9), (.8, -3.0), (.35, -3.8), (0, -4.0)], (x, y0, 0), KK(14)); [ball('NussH', (x + cos(q) * r, y0 - y, sin(q) * r), (.34, .26, .34), 6, 4) for y, r, w, m9 in ((.6, .72, 7, 0), (1.2, .95, 8, .4), (1.8, 1.02, 8, 0), (2.4, .92, 8, .4), (3.0, .72, 7, 0), (3.5, .42, 5, .3)) for q in [2 * pi * (k + m9) / w for k in range(w)]]; torus('Messing', (x, y0 - .05, 0), .3, .1)
for z in (-1, 1):
    scheibe('Weiss', (0, 1.2, z * 1.55), 2.3) if z > 0 else mesh([(0, 1.2, -1.55)] + [(cos(-2 * pi * k / 24) * 2.3, 1.2 + sin(-2 * pi * k / 24) * 2.3, -1.55) for k in range(24)], [(0, k + 1, (k + 1) % 24 + 1) for k in range(24)], 'Weiss', False); reif('Messing', (0, 1.2, z * 1.6), 2.35, .26); [klotz('Dunkel', (sin(q) * 1.85, 1.2 + cos(q) * 1.85, z * 1.6), (.16, .5, .06), (0, 0, -q), 0) for q in [2 * pi * k / 12 for k in range(12)]]; zeiger('Dunkel', (0, 1.2, z * 1.68), -.95, 1.3, .16); zeiger('Dunkel', (0, 1.2, z * 1.72), .8, 1.9, .11); ball('Messing', (0, 1.2, z * 1.7), (.22, .22, .12), 8, 6)
finish('UH_Bogen')
tube('Messing', [(0, 0, 0), (0, -6.2, 0)], .14, 6, 1); [mesh([(0, -7.4, z * .3)] + [(cos(z * 2 * pi * k / 24) * 1.45, -7.4 + sin(z * 2 * pi * k / 24) * 1.45, z * .06) for k in range(24)], [(0, k + 1, (k + 1) % 24 + 1) for k in range(24)], 'Messing', True) for z in (-1, 1)]; reif('Bronze', (0, -7.4, 0), 1.45, .13, 24); [ball('Rot', (cos(q) * .0, -7.4, z * .3), (.4, .4, .1), 8, 6) for q in (0,) for z in (-1, 1)]; finish('UH_Pendel')
# ---- Kuckuck, etwa 2.6 hoch, Blick nach +z
lathe('Gelb', [(0, 0), (.62, .15), (.85, .7), (.72, 1.35), (.42, 1.7)], (0, 0, 0), KK(16)); ball('Gelb', (0, 1.95, .1), (.62, .58, .6), 14, 10); [ball('Weiss', (s * .27, 2.1, .56), (.2, .23, .14), 9, 7) for s in (-1, 1)]; [ball('Dunkel', (s * .25, 2.1, .68), (.1, .13, .07), 8, 6) for s in (-1, 1)]; mesh([(-.2, 1.92, .6), (.2, 1.92, .6), (0, 2.02, .62), (0, 1.86, 1.35), (0, 1.74, .6), (0, 1.66, 1.1)], [(0, 3, 2), (2, 3, 1), (0, 4, 5), (4, 1, 5), (0, 1, 3), (0, 5, 3), (3, 5, 1)], 'Rot', False)
[tube('Blau', [(s * .7, 1.2, 0), (s * 1.15, 1.0 - .12 * k, -.1 - .12 * k), (s * (1.45 - .1 * k), 1.35 - .4 * k, -.15 - .15 * k)], .16, 6, 2) for s in (-1, 1) for k in range(3)]; [tube('Blau', [(.1 * k, .6, -.6), (.16 * k, .9, -1.5)], .14, 5, 1) for k in (-1, 0, 1)]; [tube('Rot', [(.08 * k, 2.4, .05), (.16 * k, 2.85, -.1)], .1, 5, 1) for k in (-1, 0, 1)]; klotz('Nuss', (0, -.12, 0), (1.6, .24, 1.6), None, .06); finish('UH_Kuckuck')
export('uhr.glb')
