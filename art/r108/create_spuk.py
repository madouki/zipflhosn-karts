"""Zipflhosn Karts R108: Spukschloss Schauerstein (Strecke 4) - krumme Ballvilla zum Durchfahren, Kuerbistor, Herbstbaeume, Knorrenbaeume, schiefe
Haeuser, Gruft, Graeber, Kuerbisse, Laternen, tanzende Gspenster-Paare, Irrlichter und die Burg am Horizont. Eigene Entwuerfe.
y oben, +z zur Strasse. "Glut..." flackert im Spiel. Aufruf: python3 art/r108/create_spuk.py [Ziel] [Rundung]"""
import os, sys, math, random
H = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(H, '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(H, '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .62 * F; LOW = F < .8; rnd = random.Random(8); pi = math.pi; sin = math.sin; cos = math.cos
reset()
mat('Putz', (.36, .32, .50), .9); mat('PutzD', (.20, .17, .33), .9); mat('Stein', (.40, .42, .54), .9); mat('SteinD', (.20, .21, .32), .95); mat('Dach', (.10, .09, .22), .7); mat('DachK', (.22, .16, .40), .6)
mat('Holz', (.16, .09, .07), .85); mat('HolzH', (.34, .20, .13), .8); mat('Eisen', (.04, .04, .07), .45, .5); mat('Gold', (.95, .62, .2), .35, .8); mat('Stoff', (.45, .05, .14), .8)
mat('Rinde', (.17, .13, .20), .95); mat('RindeH', (.29, .23, .33), .9); mat('LaubO', (.72, .24, .05), .9); mat('LaubR', (.50, .09, .07), .9); mat('LaubG', (.80, .45, .08), .9); mat('Moos', (.10, .26, .20), .95)
mat('Kuerbis', (.85, .29, .04), .5); mat('KuerbisD', (.60, .16, .02), .6); mat('Stengel', (.14, .22, .08), .8)
mat('GlutF', (.9, .48, .12), .4, 0, (1, .40, .06), 1.05); mat('GlutG', (.10, .75, .45), .4, 0, (.03, .80, .42), 1.0); mat('GlutK', (1, .55, .10), .4, 0, (1, .40, .03), 1.5)
mat('Geist', (.80, .92, 1), .5, 0, (.30, .52, .72), .55); mat('GeistD', (.03, .04, .12), .4); mat('Hut', (.05, .24, .12), .7); mat('Band', (.72, .08, .16), .6); mat('Bluete', (.98, .72, .86), .6)
W = lambda k: (rnd.random() - .5) * k
mat('Gewoelbe', (.42, .24, .20), .8, 0, (.30, .12, .05), .55)
def quad(m, a, b, c, d): mesh([a, b, c, d], [(0, 1, 2, 3)], m, False)
def fenster(c, w, h, ry=0, tilt=0, glut='GlutF', rahmen='HolzH', bogen=True, kreuz=True):
    """Spitzbogenfenster: leuchtende Scheibe, Rahmen, Sprossen, Bank. c = Mitte unten, Blick +z (ry dreht)."""
    P = lambda x, y, z=0: Vector(c) + rot((x * cos(tilt) - y * sin(tilt), x * sin(tilt) + y * cos(tilt), z), (0, ry, 0))
    k = [(-w, 0), (w, 0), (w, h * .62)] + ([(w * .82, h * .8), (w * .45, h * .93), (0, h), (-w * .45, h * .93), (-w * .82, h * .8)] if bogen else [(w, h), (-w, h)]) + [(-w, h * .62)]
    mesh([P(x, y, .04) for x, y in k], [tuple(range(len(k)))], glut, False); tube(rahmen, [P(x, y, .08) for x, y in k + k[:1]], .09 + w * .05, 6, 1, False)
    if kreuz: tube(rahmen, [P(0, 0, .1), P(0, h * (1 if bogen else 1), .1)], .05, 5, 1, False); tube(rahmen, [P(-w, h * .5, .1), P(w, h * .5, .1)], .05, 5, 1, False)
    box('Stein', P(0, -.12, .14), (w * 2.5, .2, .4), (0, ry, tilt), .04)
def spitz(m, c, r, h, lean=(0, 0), n=8, kr=1.25, up=.45): # geschwungenes Hexenhut-Dach mit eckigem Grundriss und geknickter Spitze
    N = 9; v = []; f = []
    for i in range(N + 1):
        t = i / N; q = r * (kr * (1 - t) ** 1.9 + .28 * (1 - t) ** .7) / (kr + .28) * kr
        for j in range(n): a = 2 * pi * (j + .5) / n; v.append((c[0] + cos(a) * q + lean[0] * t ** 2.2, c[1] + h * t, c[2] + sin(a) * q + lean[1] * t ** 2.2))
    for i in range(N):
        for j in range(n): f.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    f.append(tuple(range(n))); mesh(v, f, m, False); ball('Gold', (c[0] + lean[0], c[1] + h + .15, c[2] + lean[1]), .22 + r * .03, 8, 6)
def turm(c, r, h, dr=1.35, dh=7, lean=(.8, 0), fen=((0, .55), (pi, .55)), n=8, m='Putz', g='GlutF'):
    v = [(r * 1.12, -.4), (r * 1.02, .8), (r * .94, h * .5), (r, h * .86), (r * 1.18, h * .93), (r * 1.18, h)]; lathe(m, v + [(0, h)], c, n, ro=(0, pi / n, 0)); torus('Stein', (c[0], c[1] + h * .9, c[2]), r * 1.12, .16, None, n * 3, 5)
    spitz('Dach', (c[0], c[1] + h - .05, c[2]), r * dr, dh, lean, n); [fenster((c[0] + sin(a) * r * .93, c[1] + h * y, c[2] + cos(a) * r * .93), r * .22, r * .8, a, W(.1), g) for a, y in fen]
def giebel(m, x0, x1, y0, y1, z0, z1, over=.9, knick=.22, lean=0): # Satteldach laengs z, durchhaengend, Ueberstand
    xm = (x0 + x1) / 2 + lean; N = 7; v = []; f = []; K = [(x0 - over, y0 - .5), (x0 + (xm - x0) * .35, y0 + (y1 - y0) * (.35 - knick * .6)), (x0 + (xm - x0) * .72, y0 + (y1 - y0) * .62), (xm, y1), (x1 + (xm - x1) * .72, y0 + (y1 - y0) * .62), (x1 + (xm - x1) * .35, y0 + (y1 - y0) * (.35 - knick * .6)), (x1 + over, y0 - .5)]
    for i in range(N + 1):
        t = i / N; z = z0 - over + (z1 - z0 + 2 * over) * t; s = -.7 * sin(pi * t)
        for x, y in K: v.append((x, y + s * (y - y0) / max(.1, y1 - y0), z))
        for x, y in K: v.append((x, y - .38 + s * (y - y0) / max(.1, y1 - y0), z))
    k = len(K); st = 2 * k
    for i in range(N):
        for j in range(k - 1): a = i * st + j; f.append((a, a + 1, a + 1 + st, a + st)); b = a + k; f.append((b, b + st, b + 1 + st, b + 1))
        for j in (0, k - 1): a = i * st + j; f.append((a, a + st, a + st + k, a + k))
    for i in (0, N): f += [(i * st + j, i * st + j + k, i * st + j + 1 + k, i * st + j + 1) for j in range(k - 1)]
    mesh(v, f, m, False)
    tube('DachK', [(xm, y1 + .1 - .7 * sin(pi * t / 6), z0 - over + (z1 - z0 + 2 * over) * t / 6) for t in range(7)], .2, 6, 1)
def fachwerk(pts, z, r=.17): [tube('Holz', [(a[0], a[1], z), (b[0], b[1], z)], r, 4, 1) for a, b in pts]
# ---- Ballvilla: Durchfahrt 23 m breit, Halle 30 m lang; rundum gleich schoen (Vorder- und Rueckseite)
for s in (-1, 1):
    v = [(s * x, y, z) for z in (-15, 15) for x, y in ((11.9, -.3), (20.5, -.3), (21.2, 8.5), (20.6, 14.5), (11.3, 14.5), (11.9, 8.5))]; mesh(v, [tuple(range(6)), tuple(range(6, 12))] + [(i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6)], 'Putz', False)
    for z in (-15.1, 15.1): box('Stein', (s * 16.2, .6, z), (9.4, 1.9, .7), None, .12); fachwerk([((s * 12, 8.6), (s * 21, 8.6)), ((s * 12.1, 2), (s * 11.6, 14.4)), ((s * 20.6, 2), (s * 21, 14.4)), ((s * 16.3, 8.6), (s * 16.3, 14.4)), ((s * 12, 8.6), (s * 16.3, 12.6)), ((s * 21, 8.6), (s * 16.3, 12.6))], z)
    for z, ry in ((-15.05, pi), (15.05, 0)): fenster((s * 16.2, 3.0, z), 1.15, 4.2, ry, .04 * s); [fenster((s * (16.3 + d), 9.7, z), .8, 2.7, ry, -.05 * s * d) for d in (-2.3, 2.4)]
    for z in (-10, -3.4, 3.4, 10): fenster((s * 11.72, 3.0, z), 1.2, 4.6, -s * pi / 2, 0, 'GlutF', 'Gold'); fenster((s * 21.0, 4.2, z), 1.0, 3.2, s * pi / 2, 0)
    for z in (-13.4, -6.7, 0, 6.7, 13.4): lathe('Stein', [(.75, 0), (.6, .5), (.42, .8), (.36, 6.6), (.62, 7.2), (.7, 7.6)], (s * 11.35, 0, z), 14); ball('GlutF', (s * 10.95, 5.4, z), (.16, .3, .16), 7, 5); tube('Gold', [(s * 11.3, 4.8, z), (s * 10.95, 4.75, z), (s * 10.95, 5.15, z)], .06, 5, 1)
    for z in (-10, -3.4, 3.4, 10): [tube('Stoff', [(s * 11.5, 7.9, z + k * 1.75), (s * 11.35, 5.6, z + k * 1.65), (s * 11.5, 3.6, z + k * 2.0), (s * 11.5, 2.4, z + k * 1.7)], [.5, .42, .2, .4], 7, 3) for k in (-1, 1)]
# Obergeschoss ueber der Strasse, Gewoelbe
A = [(11.6 * cos(a), 8.0 + 4.0 * sin(a)) for a in [pi * i / 14 for i in range(15)]]
for z in (-15, 15):
    v = [(x, y, z) for x, y in A] + [(-11.6, 18.5, z), (11.6, 18.5, z)]; mesh(v, [(i, i + 1, 15 if i >= 7 else 16) for i in range(14)] + [(7, 15, 16)], 'Putz', False); tube('Stein', [(x, y, z) for x, y in A], .55, 7, 1); [box('Stein', (x * 1.02, y * 1.01, z), (1.1, .9, 1.3), (0, 0, a - pi / 2), .1) for (x, y), a in zip(A, [pi * i / 14 for i in range(15)]) if abs(a % (pi / 7)) < .01]
    fachwerk([((-11.6, 13.3), (11.6, 13.3)), ((-11.6, 18.3), (11.6, 18.3)), ((-7, 13.3), (-7, 18.3)), ((7, 13.3), (7, 18.3)), ((-11.6, 18.3), (-7, 13.3)), ((11.6, 18.3), (7, 13.3))], z * 1.008)
    ry = 0 if z > 0 else pi; fenster((0, 13.7, z * 1.004), 1.7, 4.0, ry); [fenster((x, 14.1, z * 1.004), .95, 3.0, ry, -x * .01) for x in (-4.3, 4.3)]
mesh([(x, y, z) for z in (-15, 15) for x, y in A], [(i, i + 1, i + 16, i + 15) for i in range(14)], 'Gewoelbe', False); [tube('HolzH', [(x * .985, y * .985, z) for x, y in A], .3, 5, 1) for z in (-10, -5, 0, 5, 10)]
quad('PutzD', (-11.6, 14, -15), (-11.6, 18.5, -15), (-11.6, 18.5, 15), (-11.6, 14, 15)); quad('PutzD', (11.6, 14, -15), (11.6, 14, 15), (11.6, 18.5, 15), (11.6, 18.5, -15))
giebel('Dach', -12, 12, 18.6, 28.5, -15, 15, 1.2, .3, 1.2)
for z in (-15, 15): mesh([(-12, 18.4, z), (12, 18.4, z), (4.6, 24.2, z), (1.2, 27.8, z), (-2.6, 24.2, z)], [(0, 1, 2, 3, 4)], 'Putz', False); lathe('GlutF', [(0, -.08), (1.35, -.08), (1.35, .08), (0, .08)], (1, 21.6, z), 24, ro=(pi / 2, 0, 0)); torus('Gold', (1, 21.6, z * 1.01), 1.4, .16, (pi / 2, 0, 0), 26, 6); [tube('Eisen', [(1, 21.6, z * 1.015), (1 + sin(a) * l * (1 if z > 0 else -1), 21.6 + cos(a) * l, z * 1.015)], .07, 5, 1) for a, l in ((0, 1.1), (.55, .75))]
giebel('DachK', 11, 21.5, 14.4, 21.5, -15, 15, .8, .25, -.8); giebel('DachK', -21.5, -11, 14.4, 20.2, -15, 15, .8, .25, .9)
turm((-20.5, 0, -14), 3.2, 23, 1.45, 11, (1.6, .4), ((pi, .3), (pi, .62), (0, .72), (-pi / 2, .5))); turm((20.8, 0, 14), 2.8, 19, 1.5, 10, (-1.4, .5), ((0, .3), (0, .66), (pi, .72), (pi / 2, .5))); turm((-13.5, 18, 10), 1.7, 8, 1.5, 7, (-1.2, 0), ((0, .3), (pi, .3), (-pi / 2, .3)))
for z in (-7.5, 7.5): # Kronleuchter
    tube('Eisen', [(0, 11.9, z), (0, 9.7, z)], .07, 5, 1); torus('Gold', (0, 9.2, z), 2.0, .1, None, 28, 6); torus('Gold', (0, 9.75, z), 1.0, .08, None, 20, 6); [(tube('Gold', [(0, 10.2, z), (cos(a) * 1.3, 9.0, z + sin(a) * 1.3), (cos(a) * 2, 9.2, z + sin(a) * 2)], .06, 5, 3), ball('GlutF', (cos(a) * 2, 9.65, z + sin(a) * 2), (.16, .3, .16), 7, 5)) for a in [2 * pi * k / 8 for k in range(8)]]
finish('SP_Villa')
# ---- Kuerbis: gerippt, geschnitztes Gesicht aus leuchtenden Flaechen
def kuerbis(c, r, ry=0, face=0, glow=True):
    rip = lambda b, q, y: (q * (1 + .075 * abs(sin(b * 5)) - .03), y); lathe('Kuerbis', [(0, -.72 * r), (r * .55, -.72 * r), (r * .9, -.42 * r), (r, 0), (r * .88, .46 * r), (r * .5, .70 * r), (r * .14, .66 * r), (0, .60 * r)], (c[0], c[1] + .72 * r, c[2]), 40 if r > 1 else 20, fn=rip)
    tube('Stengel', [(c[0], c[1] + 1.3 * r, c[2]), (c[0] + .05 * r, c[1] + 1.55 * r, c[2]), (c[0] + .3 * r, c[1] + 1.75 * r, c[2] + .1 * r)], [.17 * r, .10 * r, .08 * r], 7, 3)
    if not glow: return
    def patch(pts):
        v = []
        for x, y in pts: q = max(0, 1 - (y / .78) ** 2) ** .5; z = max(.05, q * q - x * x) ** .5 * 1.05; v.append(Vector((c[0], c[1] + .72 * r, c[2])) + rot((x * r, y * r, z * r), (0, ry, 0)))
        mesh(v, [tuple(range(len(v)))], 'GlutK', False)
    if face == 0: [patch([(s * .16, .12), (s * .52, .20), (s * .46, .44), (s * .22, .30)][::s]) for s in (-1, 1)]; [patch(p) for p in ([(-.58, -.06), (-.3, -.18), (-.3, -.40), (-.44, -.30)], [(-.28, -.18), (-.1, -.23), (-.14, -.44), (-.28, -.41)], [(-.02, -.23), (.2, -.21), (.2, -.43), (0, -.46)], [(.24, -.20), (.6, -.04), (.44, -.30), (.24, -.41)])]
    else: [patch([(s * .34 + cos(a) * .15, .22 + sin(a) * .19) for a in [k * pi / 4 for k in range(8)]]) for s in (-1, 1)]; patch([(cos(a) * .24, -.2 + sin(a) * .2) for a in [k * pi / 5 for k in range(10)]])
kuerbis((0, -.1, 0), 1.5, 0, 0); kuerbis((1.9, -.05, .3), .75, .35, 1); kuerbis((-1.5, -.05, .9), .55, -.3, 0, False); [tube('Stengel', [(-1.2, .1, .4), (-.4, .12, 1.7), (1.0, .06, 1.6), (1.6, .3, 1.1)], .05, 5, 5)]; [mesh([(x, .1, z), (x + .3, .28, z + .1), (x + .35, .16, z + .45), (x - .05, .24, z + .4)], [(0, 1, 2, 3)], 'Moos', False) for x, z in ((-.7, 1.6), (.4, 1.7), (1.2, 1.4))]; finish('SP_Kuerbis')
# ---- Kuerbistor: krumme Steinpfeiler mit Riesenkuerbissen, geschmiedeter Bogen mit Laternen
for s in (-1, 1):
    for k in range(6): q = 2.6 - k * .13; box('Stein' if k % 2 else 'SteinD', (s * (14 + .12 * sin(k * 1.7)), k * 1.55 + .7, .1 * cos(k * 2)), (q * 1.5, 1.6, q * 1.35), (0, .06 * sin(k * 3), .03 * sin(k * 2.3)), .16)
    box('Stein', (s * 14, 9.9, 0), (4.6, .7, 4.0), None, .14); kuerbis((s * 14, 10.2, 0), 2.1, pi if 0 else 0, 0 if s > 0 else 1)
    kk = [(s * 14 - s * 2.4, 6.5, 0), (s * 11.2, 5.4, 0), (s * 10.9, 4.2, 0)]; tube('Eisen', kk, [.13, .1, .07], 6, 4); ball('GlutF', (s * 10.9, 3.5, 0), (.34, .46, .34), 9, 7); [box('Eisen', (s * 10.9, y, 0), (.8, .1, .8), None, .02) for y in (3.0, 4.05)]
    [tube('Moos', [(s * 14 + W(3), .1, 1.4), (s * 14 + W(2), 3 + k, 1.9), (s * 14 + W(2.4), 5.5 + k, 1.75)], [.16, .1, .05], 5, 4) for k in range(3)]
O = [(-13.2 * cos(pi * k / 12), 10.4 + 5.6 * sin(pi * k / 12) ** .8 + (.9 if k == 6 else 0)) for k in range(13)]; tube('Eisen', [(x, y, 0) for x, y in O], .2, 7, 5); tube('Eisen', [(x * .94, y - 1.4, 0) for x, y in O], .14, 6, 5)
for i in range(1, 12): t = i / 12 * 12; a = min(11, int(t)); u = t - a; x = O[a][0] + (O[a + 1][0] - O[a][0]) * u; y = O[a][1] + (O[a + 1][1] - O[a][1]) * u; torus('Eisen', (x * .97, y - .65, 0), .5, .075, (pi / 2, 0, 0), 14, 5); lathe('Gold', [(.16, 0), (.22, .25), (0, .95)], (x, y + .1, 0), 6)
tube('Eisen', [(0, 15, 0), (0, 13.2, 0)], .06, 4, 1); lathe('Eisen', [(0, 1.5), (.25, 1.2), (.95, .85), (1.0, .72)], (0, 12.0, 0), 8); lathe('GlutF', [(.72, .72), (.8, 0), (.5, -.7), (0, -.7)], (0, 12.0, 0), 8); [tube('Eisen', [(cos(a) * .82, 12.75, sin(a) * .82), (cos(a) * .86, 12, sin(a) * .86), (cos(a) * .55, 11.3, sin(a) * .55)], .05, 4, 1) for a in [pi * k / 4 + .39 for k in range(8)]]
finish('SP_Tor')
# ---- Baeume
def stamm(h, r0, r1, bx, tw=1.8, n=5, m2='RindeH'):
    for i in range(n): a = 2 * pi * i / n; tube('Rinde' if i % 2 else m2, [(cos(a + t * tw) * (r0 + (r1 - r0) * t ** .45) + bx * t * t, h * t - .3, sin(a + t * tw) * (r0 + (r1 - r0) * t ** .45)) for t in (0, .1, .35, .65, 1)], [r1 * 1.5, r1 * 1.35, r1 * 1.1, r1 * .95, r1 * .6], 7, 3)
    tube('Rinde', [(0, 0, 0), (bx * .2, h * .45, 0), (bx, h, 0)], [r0 * .6, r1 * 1.3, r1 * .9], 8, 3)
stamm(6.2, 1.5, .34, .7)
for a, l, u in ((.2, 4.6, 3.2), (1.7, 3.6, 4.4), (2.9, 4.8, 2.6), (4.2, 3.8, 3.9), (5.3, 3.2, 5.0)): # Aeste, die sich an der Spitze einrollen
    d = Vector((cos(a), 0, sin(a))); b = Vector((.65, 5.6, 0)); P = [b, b + d * l * .35 + Vector((0, u * .3, 0)), b + d * l * .75 + Vector((0, u * .55, 0)), b + d * l + Vector((0, u, 0)), b + d * l * .92 + Vector((0, u + .75, 0)), b + d * l * .72 + Vector((0, u + .7, 0)), b + d * l * .74 + Vector((0, u + .35, 0))]; tube('Rinde', P, [.36, .27, .19, .13, .1, .07, .04], 7, 4)
    e = P[2]; tube('RindeH', [P[1], e + Vector((-d.z * 1.2, .9, d.x * 1.2)), e + Vector((-d.z * 2.0, 1.9, d.x * 2.0)), e + Vector((-d.z * 1.7, 2.5, d.x * 1.7))], [.16, .11, .07, .04], 5, 3)
[tube('Rinde', [(cos(a) * .9, .5, sin(a) * .9), (cos(a) * 2, .1, sin(a) * 2), (cos(a + .3) * 2.9, -.2, sin(a + .3) * 2.9)], [.36, .24, .1], 6, 3) for a in (.5, 1.9, 3.4, 4.9)]; finish('SP_Knorre')
wob = lambda x, y, z: (x * (1 + .11 * sin(y * 7 + z * 5)), y * (1 if y > 0 else .6), z * (1 + .11 * sin(x * 6 + y * 4)))
stamm(5.6, 1.15, .36, -.5); [tube('Rinde', [(-.4, 5, 0), p, q], [.32, .2, .1], 6, 3) for p, q in (((1.2, 6.4, .5), (2.2, 7.4, .8)), ((-1.8, 6.6, -.4), (-2.6, 7.8, -.5)), ((-.3, 6.9, -1), (0, 8.4, -1.2)))]
for i, (c, r) in enumerate([((2.3, 7.7, .8), 2.3), ((-2.7, 8.1, -.4), 2.4), ((-.2, 9.8, -.7), 2.7), ((.4, 7.7, 2.0), 1.9), ((-.6, 7.5, -2.3), 1.9), ((.9, 9.0, 1.2), 1.8)]): ball(('LaubO', 'LaubR', 'LaubG')[i % 3], c, (r, r * .76, r * .95), 16, 10, fn=wob)
for i in range(16): a = i * 2.4; r = .9 + .19 * i; mesh([(cos(a) * r + x, .08, sin(a) * r + z) for x, z in ((0, -.22), (.17, 0), (0, .22), (-.17, 0))], [(0, 1, 2, 3)], ('LaubO', 'LaubG')[i % 2], False)
finish('SP_Ahorn')
# ---- Schiefes Haus
v = [(x + (y > 1) * .5 * (y / 6), y, z) for y, x0, x1, z0 in ((-.3, -3, 3, 2.6), (3.4, -2.9, 2.9, 2.5), (3.4, -3.6, 3.5, 3.1), (7.4, -3.3, 3.9, 3.0)) for x, z in ((x0, -z0), (x1, -z0), (x1, z0), (x0, z0))]; mesh(v, [(k * 4 + i, k * 4 + (i + 1) % 4, k * 4 + (i + 1) % 4 + 4, k * 4 + i + 4) for k in range(3) for i in range(4)], 'Putz', False)
giebel('Dach', -3.0, 4.6, 7.4, 13.4, -3, 3, .8, .3, .9); [mesh([(-3.0, 7.3, z), (4.6, 7.3, z), (2.6, 10.6, z), (1.7, 12.9, z), (-.1, 10.6, z)], [(0, 1, 2, 3, 4)], 'PutzD', False) for z in (-3, 3)]
for z in (-3.08, 3.12): fachwerk([((-3.2, 3.5), (4, 3.5)), ((-3.1, 3.5), (-2.9, 7.4)), ((3.9, 3.5), (4.4, 7.4)), ((-3, 7.3), (4.5, 7.3)), ((-3.1, 3.5), (-1.2, 7.3)), ((3.9, 3.5), (2.4, 7.3))], z, .14)
fenster((.4, 4.3, 3.12), .8, 2.3, 0, -.07); fenster((1.4, 8.6, 3.05), .55, 1.5, 0, .08); fenster((-1.4, 1.2, 2.62), .6, 1.6, 0, .05); fenster((4.0, 4.4, 0), .7, 2.0, pi / 2); fenster((-3.35, 4.4, 0), .7, 2.0, -pi / 2)
mesh([(.5, 0, 2.7), (1.9, 0, 2.7), (2.0, 2.0, 2.68), (1.3, 2.7, 2.66), (.6, 2.0, 2.68)], [(0, 1, 2, 3, 4)], 'Holz', False); tube('HolzH', [(.45, 0, 2.72), (.55, 2.0, 2.72), (1.3, 2.85, 2.72), (2.05, 2.0, 2.72), (1.95, 0, 2.72)], .12, 5, 1); ball('Gold', (1.7, 1.1, 2.8), .09, 6, 4)
box('SteinD', (3.4, 11.4, -.8), (1.0, 4.2, 1.0), (0, .1, -.1), .08); lathe('Eisen', [(.42, 0), (.36, .7), (.46, .75)], (3.6, 13.4, -.8), 8); kuerbis((-2.2, -.05, 3.7), .62, 0, 1); finish('SP_Haus')
# ---- Gruft mit gruenem Licht
box('SteinD', (0, .25, 0), (8.2, .7, 7.0), None, .1); box('SteinD', (0, .55, 3.2), (4.4, .5, 1.6), None, .08); box('Stein', (0, 3.2, -.5), (6.4, 5.4, 5.0), None, .12)
for x in (-2.7, -1.75, 1.75, 2.7): lathe('Stein', [(.44, 0), (.3, .35), (.27, 4.0), (.46, 4.5), (.5, 4.7)], (x, .7, 2.6), 12)
box('Stein', (0, 5.75, .2), (7.4, .7, 6.4), None, .1); mesh([(-3.9, 6.1, z) for z in (3.4, -3.0)] + [(3.9, 6.1, z) for z in (3.4, -3.0)] + [(0, 8.3, z) for z in (3.4, -3.0)], [(0, 2, 4), (1, 5, 3), (0, 4, 5, 1), (2, 3, 5, 4), (0, 1, 3, 2)], 'Dach', False); fenster((0, .8, 2.05), 1.15, 4.0, 0, 0, 'GlutG', 'Eisen'); lathe('GlutG', [(0, -.05), (.5, -.05), (.5, .05), (0, .05)], (0, 6.95, 3.42), 16, ro=(pi / 2, 0, 0)); torus('Stein', (0, 6.95, 3.45), .56, .1, (pi / 2, 0, 0), 18, 5)
[(lathe('SteinD', [(.5, .6), (.2, .9), (.55, 1.5), (.6, 1.6), (0, 1.5)], (x, 0, 3.6), 10), ball('GlutG', (x, 1.75, 3.6), (.26, .42, .26), 8, 6)) for x in (-3.5, 3.5)]; [tube('Moos', [(x, .3, 2.2), (x + W(.6), 3, 2.3), (x + W(1), 5.6, 3.3)], [.14, .1, .05], 5, 4) for x in (-3.3, 3.2)]; finish('SP_Gruft')
# ---- Graebergruppe
def stein(c, w, h, art, tz=0, tx=0):
    k = {0: [(-w, 0), (w, 0), (w, h * .7)] + [(cos(a) * w, h * .7 + sin(a) * h * .3) for a in (.6, 1.1, 1.57, 2.04, 2.54)] + [(-w, h * .7)], 1: [(-w, 0), (w, 0), (w * .85, h * .75), (0, h), (-w * .85, h * .75)], 2: [(-w * .32, 0), (w * .32, 0), (w * .32, h * .55), (w, h * .55), (w, h * .78), (w * .32, h * .78), (w * .32, h), (-w * .32, h), (-w * .32, h * .78), (-w, h * .78), (-w, h * .55), (-w * .32, h * .55)]}[art]
    n = len(k); mesh([Vector(c) + rot((x, y, z), (tx, 0, tz)) for z in (-.17, .17) for x, y in k], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], 'Stein', False); box('SteinD', (c[0], .1, c[2] + .1), (w * 2.6, .35, .9), None, .06); ball('Moos', (c[0], .05, c[2] + 1.1), (w * .9, .22, .9), 8, 5)
stein((-2, .1, .3), .62, 1.9, 0, .12, -.06); stein((-.1, .1, -.4), .6, 2.3, 2, -.07); stein((1.9, .1, .4), .66, 1.7, 1, -.13, .05); stein((.8, .1, -2.3), .55, 1.6, 0, .1)
[(lathe('Bluete', [(.1, 0), (.1, h), (0, h)], (x, .1, z), 7), ball('GlutF', (x, h + .22, z), (.07, .14, .07), 6, 4)) for x, z, h in ((-1.3, 1.2, .4), (-1.05, 1.35, .28), (2.6, 1.3, .36))]; finish('SP_Grab')
# ---- Laterne
tube('Eisen', [(0, -.2, 0), (.12, 2, -.1), (-.05, 4.2, 0), (.1, 5.2, .5), (0, 5.35, 1.3), (0, 5.0, 1.75), (0, 4.75, 1.6)], [.17, .12, .1, .09, .08, .06, .05], 7, 5); lathe('Eisen', [(.42, 0), (.3, .22), (.16, .5)], (0, -.05, 0), 9); lathe('Eisen', [(0, .55), (.14, .42), (.44, .18), (.46, .1)], (0, 4.35, 1.62), 6); lathe('GlutF', [(.34, .1), (.27, -.52), (0, -.52)], (0, 4.35, 1.62), 6); [tube('Eisen', [(cos(a) * .4, 4.45, 1.62 + sin(a) * .4), (cos(a) * .31, 3.8, 1.62 + sin(a) * .31)], .035, 4, 1) for a in [pi * k / 3 for k in range(6)]]; lathe('Eisen', [(.34, 0), (.2, -.12), (0, -.3)], (0, 3.83, 1.62), 6); finish('SP_Laterne')
# ---- Gspenster-Paar im Walzer (Ursprung zwischen beiden, Fuesse schweben .2 ueber dem Boden)
def gspenst(z, flip, hut):
    s = -1 if flip else 1; fn = lambda b, r, y: (r * (1 + (.13 * sin(b * 6 + y) * max(0, 1 - y / 1.5))), y + (.13 * sin(b * 6 + 1) if y < .4 else 0))
    lathe('Geist', [(1.05, .25), (.86, .7), (.66, 1.35), (.58, 1.95), (.62, 2.4), (.5, 2.85), (.28, 3.08), (0, 3.15)], (0, 0, z), 40, fn=fn)
    for x in (-1, 1): ball('GeistD', (x * .2, 2.52, z + s * .53), (.1, .17, .07), 9, 7); ball('Bluete', (x * .37, 2.3, z + s * .5), (.1, .06, .04), 7, 4)
    tube('GeistD', [(-.12, 2.22, z + s * .59), (0, 2.14, z + s * .62), (.12, 2.22, z + s * .59)], .03, 5, 3)
    tube('Geist', [(.5, 1.95, z), (1.0, 2.05, z + s * .5), (1.15, 2.2, z + s * 1.0)], [.2, .16, .15], 8, 4); tube('Geist', [(-.5, 1.85, z), (-.72, 1.7, z + s * .5), (-.4, 1.7, z + s * .95)], [.2, .15, .14], 8, 4)
    if hut: lathe('Hut', [(.78, 0), (.74, .07), (.42, .1), (.38, .42), (.2, .56), (0, .5)], (0, 2.86, z), 22, ro=(-.12 * s, 0, .1)); torus('Band', (0, 2.99, z), .42, .055, (-.12 * s, 0, .1), 20, 5); tube('Bluete', [(-.36, 3.05, z), (-.55, 3.5, z - s * .15), (-.45, 3.85, z - s * .35)], [.04, .09, .02], 6, 3)
    else: [ball('Bluete' if k % 3 else 'GlutF', (cos(a) * .5, 2.9, z + sin(a) * .5), .13, 7, 5) for k, a in enumerate([2 * pi * k / 11 for k in range(11)])]; [ball('Band', (x * .24, 1.95, z + s * .58), (.2, .14, .07), 8, 5, (0, 0, x * .4)) for x in (-1, 1)]
gspenst(-1.05, False, True); gspenst(1.05, True, False); finish('SP_Paar')
# ---- Irrlicht: Flaemmchen mit Gesicht
lathe('GlutG', [(0, -.55), (.32, -.46), (.5, -.1), (.42, .25), (.22, .62), (.07, .98), (0, 1.12)], (0, 0, 0), 22, fn=lambda b, r, y: (r * (1 + .05 * sin(b * 4 + y * 5)), y)); [(ball('GeistD', (x * .17, .02, .44), (.07, .12, .05), 8, 6), ball('Geist', (x * .17 + .02, .06, .49), .025, 5, 3)) for x in (-1, 1)]; tube('GeistD', [(-.09, -.19, .45), (0, -.24, .46), (.09, -.19, .45)], .02, 4, 2); finish('SP_Licht')
# ---- Burg am Horizont (Silhouette mit warmen Fenstern) auf ihrem Felsen
lathe('SteinD', [(46, -6), (38, 5), (27, 13), (21, 24), (15, 31), (0, 32)], (0, 0, 0), 22, fn=lambda b, r, y: (r * (1 + .10 * sin(b * 5 + y * .2) + .06 * sin(b * 11)), y))
box('PutzD', (0, 38, 0), (18, 15, 13), None, .3); giebel('Dach', -9, 9, 45.5, 57, -6.5, 6.5, 1, .3, 1.5)
for x, z, r, h, dh, l in ((-11, 4, 3.4, 27, 15, -2.5), (11, 3, 2.9, 34, 17, 2.4), (3, -7, 4.0, 42, 20, 3), (-6, -7, 2.4, 33, 13, -2), (15, -4, 2.2, 22, 10, 2)): lathe('PutzD', [(r * 1.1, 0), (r, h * .85), (r * 1.25, h * .92), (r * 1.25, h), (0, h)], (x, 26, z), 8); spitz('Dach', (x, 26 + h, z), r * 1.5, dh, (l, 0)); [mesh([(x + d - .45, 26 + h * y, z + r * 1.02), (x + d + .45, 26 + h * y, z + r * 1.02), (x + d + .45, 28 + h * y, z + r * 1.02), (x + d, 28.8 + h * y, z + r * 1.02), (x + d - .45, 28 + h * y, z + r * 1.02)], [(0, 1, 2, 3, 4)], 'GlutF', False) for d, y in ((0, .74), (.5, .5), (-.6, .3))]
[mesh([(x - .7, y, 6.6), (x + .7, y, 6.6), (x + .7, y + 2.6, 6.6), (x, y + 3.6, 6.6), (x - .7, y + 2.6, 6.6)], [(0, 1, 2, 3, 4)], 'GlutF', False) for x in (-5.5, -1.8, 1.8, 5.5) for y in (33.5, 39.5)]; finish('SP_Burg')
# ---- Fernfassungen
lathe('Rinde', [(1.5, -.3), (.6, 1.6), (.4, 6.2)], (0, 0, 0), 7); [tube('Rinde', [(.4, 5.4, 0), (cos(a) * l * .7 + .4, 5.6 + u * .5, sin(a) * l * .7), (cos(a) * l + .4, 5.6 + u, sin(a) * l), (cos(a) * l * .8 + .4, 6.2 + u, sin(a) * l * .8)], [.34, .2, .12, .04], 4, 1) for a, l, u in ((.2, 4.6, 3.2), (1.7, 3.6, 4.4), (2.9, 4.8, 2.6), (4.2, 3.8, 3.9), (5.3, 3.2, 5.0))]; finish('SP_KnorreF')
lathe('Rinde', [(1.2, -.3), (.55, 1.8), (.4, 6)], (0, 0, 0), 7); [ball(('LaubO', 'LaubR', 'LaubG')[i % 3], c, (r, r * .76, r * .95), 9, 6) for i, (c, r) in enumerate([((2.3, 7.7, .8), 2.3), ((-2.7, 8.1, -.4), 2.4), ((-.2, 9.8, -.7), 2.7), ((.4, 7.7, 2.0), 1.9), ((-.6, 7.5, -2.3), 1.9)])]; finish('SP_AhornF')
export('spuk.glb')
