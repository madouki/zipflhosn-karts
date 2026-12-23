"""Zipflhosn Karts R100: Almdorf fuer Strecke 1 - Bauernhof, Stadel, Kirche, Festzelt zum Durchfahren, Heuballen, Pauke, Brunnen, Festwagen.
Eigene Entwuerfe. Koordinaten: y oben, +z zur Strasse (Festzelt: Strasse entlang z). Aufruf: python3 art/r100/create_almdorf.py [Ziel] [Rundung]"""
import os, sys, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .62 * F; LOW = F < .8; rnd = random.Random(7)
# Gebaeude brauchen keine zweistufigen Kanten: grosse Teile eine Fase, kleine gar keine (die leichte Fassung nie)
_box = box
def box(m, c, s, ro=None, bev=.02):
    o = _box(m, c, s, ro, bev)
    if LOW or max(s) < 1.6 or min(s) < .1: o.modifiers.clear()
    else: o.modifiers['b'].segments = 1
    return o
reset()
mat('Putz', (.88, .80, .66), .9); mat('Stein', (.36, .33, .30), .95); mat('SteinH', (.50, .47, .42), .95); mat('Holz', (.24, .105, .04), .75); mat('HolzH', (.42, .21, .085), .75); mat('HolzD', (.11, .045, .018), .8); mat('Dach', (.30, .115, .06), .85); mat('DachD', (.20, .07, .04), .9)
mat('Laden', (.05, .22, .10), .6); mat('Fenster', (1, .82, .48), .25, 0, (1, .62, .22), .55); mat('Weiss', (.93, .92, .88), .6); mat('Geranie', (.85, .03, .05), .7); mat('Rosa', (.95, .22, .42), .7); mat('Laub', (.07, .27, .05), .85); mat('Kupfer', (.10, .40, .30), .45, .35); mat('Gold', (1, .62, .14), .3, .8)
mat('Heu', (.80, .55, .15), .95); mat('HeuD', (.58, .36, .08), .95); mat('Blau', (.05, .24, .72), .6); mat('Fell', (.94, .88, .74), .55); mat('Wasser', (.14, .52, .66), .1); mat('Lampe', (1, .85, .5), .3, 0, (1, .68, .25), 2.2); mat('Rot', (.62, .03, .03), .5); mat('Dunkel', (.03, .025, .025), .8); mat('Plane', (.90, .90, .92), .7)

def prism(m, w, h, d, y, z=0, over=0): # Giebelwand
    v = [(-w / 2, y, z + s * d / 2) for s in (-1, 1)] + [(w / 2, y, z + s * d / 2) for s in (-1, 1)] + [(0, y + h, z + s * d / 2) for s in (-1, 1)]
    return clean(mesh(v, [(0, 2, 4), (1, 5, 3), (0, 4, 5, 1), (2, 3, 5, 4), (0, 1, 3, 2)], m, False))
def roof(w, h, d, y, z=0, th=.22, m='Dach', md='DachD', rows=7): # Satteldach aus Schindelreihen, Traufe steht ueber
    L = math.hypot(w / 2, h); a = math.atan2(h, w / 2)
    for s in (-1, 1):
        for i in range(rows):
            t = (i + .5) / rows; x = s * (w / 2) * (1 - t); box(m if i % 2 else md, (x, y + h * t + .06 + (.05 if i % 2 else 0), z), (L / rows * 1.16, th, d - (i % 2) * .08), (0, 0, -s * a), .03)
    tube(md, [(0, y + h + .16, z - d / 2 - .1), (0, y + h + .16, z + d / 2 + .1)], .17, 8, 1)
def window(x, y, z, w=1., h=1.2, flowers=True, side=0): # side: 0 vorn, +-1 Seitenwand
    r = (0, side * math.pi / 2, 0); T = lambda a, b, c: tuple(rot((a, b, c), r) + Vector((x, y, z)))
    box('Weiss', T(0, 0, .04), (w + .24, h + .24, .1), r, .03); box('Fenster', T(0, 0, .09), (w, h, .06), r, .01); box('Weiss', T(0, 0, .13), (.07, h, .04), r, .005); box('Weiss', T(0, .08, .13), (w, .07, .04), r, .005)
    for s in (-1, 1): box('Laden', T(s * (w * .5 + .36), 0, .08), (w * .5, h + .16, .08), r, .02); [box('Weiss', T(s * (w * .5 + .36), q, .13), (w * .3, .05, .02), r, .004) for q in (-.3, 0, .3)]
    if flowers: planter(T(0, -h / 2 - .22, .26), w + .3, r)
def planter(c, w, r=(0, 0, 0)):
    box('HolzD', c, (w, .24, .3), r, .03); n = int(w / .3)
    for i in range(n):
        p = rot(((i + .5) / n * w - w / 2, .2 + rnd.random() * .06, .04 + (i % 2) * .08), r) + Vector(c); ball(('Geranie', 'Geranie', 'Rosa')[i % 3], p, .15 + rnd.random() * .05, 7, 5); ball('Laub', p - Vector((0, .1, 0)), .14, 6, 4)

# ------------------------------------------------------------------ Bauernhof
box('Stein', (0, .3, 0), (11.4, .9, 9.4), None, .08); box('Putz', (0, 2.1, 0), (11, 3, 9), None, .06); box('HolzH', (0, 4.75, 0), (11.1, 2.4, 9.1), None, .04)
for i in range(9): box('Holz', (0, 3.72 + i * .27, 0), (11.24, .05, 9.24), None, .01)
prism('Holz', 11.1, 2.9, 9.1, 5.9); roof(14.4, 3.75, 11.6, 5.15)
for z in (-5.75, 5.75): # Ortgang mit geschnitzten Pferdekoepfen
    for s in (-1, 1): tube('HolzH', [(s * 7.25, 5.1, z), (0, 8.95, z)], .16, 6, 1)
    [tube('HolzH', [(0, 8.9, z), (s * .5, 9.5, z), (s * .95, 9.45, z)], [.14, .13, .07], 7, 3) for s in (-1, 1)]
box('Holz', (0, 3.62, 5.2), (11.6, .2, 1.6), None, .03) # Balkon mit Geranien
for i in range(23): box('HolzH', (-5.5 + i * .5, 4.15, 5.9), (.22, .82, .07), None, .03)
box('Holz', (0, 4.62, 5.92), (11.7, .14, .2), None, .03); planter((-2.9, 4.72, 6.05), 5.5); planter((2.9, 4.72, 6.05), 5.5)
for x in (-5.4, 5.4): tube('Holz', [(x, 3.6, 5.8), (x, 6.0, 5.8)], .1, 6, 1); tube('Holz', [(x, .4, 5.8), (x, 3.6, 5.8)], .13, 6, 1)
for x in (-3.7, 3.7): window(x, 2.2, 4.5); window(x, 5.05, 4.55, .9, 1.0, False)
window(0, 6.95, 4.55, .8, .8, False); box('HolzD', (0, 1.8, 4.52), (1.7, 2.7, .16), None, .04); box('Laden', (0, 1.75, 4.6), (1.35, 2.4, .1), None, .04); ball('Gold', (.5, 1.7, 4.7), .07, 6, 4); box('SteinH', (0, .5, 5.1), (2.4, .5, 1.1), None, .06)
for s in (-1, 1):
    for z in (-2.4, 1.6): window(s * 5.5, 2.2, z, 1, 1.1, True, s)
box('SteinH', (2.7, 8.3, -1.6), (1.1, 2.8, 1.1), None, .05); box('Stein', (2.7, 9.75, -1.6), (1.35, .22, 1.35), None, .04)
for i in range(4 if LOW else 9): ball('SteinH', ((-1) ** i * (1.5 + (i * 1.7) % 5), 8.05 - (1.5 + (i * 1.7) % 5) * .52 + .3, -4.6 + i * 1.15), (.24, .16, .24), 7, 5) # Steine auf dem Dach
for i in range(12): # Holzstoss
    ball('HolzH', (5.95 + (i % 3) * .34, .3 + (i // 3) * .33, -1.2), (.17, .17, .6), 7, 4)
finish('AD_Hof')
# ------------------------------------------------------------------ Stadel
box('Stein', (0, .2, 0), (8.6, .6, 7.6), None, .06)
for i in range(17): x = -4 + i * .5; box(('Holz', 'HolzD', 'HolzH', 'Holz')[i % 4], (x, 2.25, 3.55), (.46, 3.7, .14), None, .02); box(('HolzD', 'Holz', 'Holz')[i % 3], (x, 2.25, -3.55), (.46, 3.7, .14), None, .02)
for s in (-1, 1):
    for i in range(15): box(('HolzD', 'Holz', 'HolzH')[i % 3], (s * 4.1, 2.25, -3.5 + i * .5), (.14, 3.7, .46), None, .02)
prism('HolzD', 8.4, 2.5, 7.1, 4.1); roof(10.6, 3.1, 9.2, 3.55, rows=6); box('Dunkel', (0, 1.9, 3.64), (2.7, 3.0, .08), None, .02)
for s in (-1, 1): box('HolzH', (s * 2.1, 1.9, 3.95), (1.5, 3.0, .12), (0, s * -.5, 0), .03); tube('Holz', [(s * 1.6, .6, 4.15), (s * 2.6, 3.2, 3.85)], .07, 5, 1)
ball('Heu', (0, 1.2, 3.4), (1.25, 1.15, .7), 12, 8); torus('Weiss', (0, 5.35, 3.65), .5, .07, (1.57, 0, 0), 16, 5)
for k in range(6): box('Weiss', (0, 5.35, 3.65), (.06, .95, .05), (0, 0, k * math.pi / 6), .01)
finish('AD_Stadel')
# ------------------------------------------------------------------ Kirche mit Zwiebelturm
box('Stein', (0, .3, 0), (7.4, .8, 13.4), None, .08); box('Weiss', (0, 3.4, 0), (7, 6, 13), None, .06); prism('Weiss', 7, 3.2, 13, 6.4); roof(8.6, 4.0, 14, 6.1, rows=7, m='Dach')
box('Weiss', (0, 7.5, 7.2), (4.1, 14.5, 4.1), None, .08); [box('Putz', (s * 1.98, 7.5, 7.2 + t * 1.98), (.34, 14.5, .34), None, .05) for s in (-1, 1) for t in (-1, 1)]; box('Putz', (0, 14.6, 7.2), (4.7, .4, 4.7), None, .08); box('Putz', (0, 9.6, 7.2), (4.4, .22, 4.4), None, .05)
lathe('Kupfer', [(2.0, 14.8), (2.25, 15.3), (2.5, 16.1), (2.35, 17.0), (1.7, 17.8), (1.0, 18.5), (.72, 19.2), (.85, 19.7), (.8, 20.2), (.4, 20.9), (.12, 21.8), (0, 22.4)], (0, 0, 7.2), 24); ball('Gold', (0, 22.5, 7.2), .3, 10, 7); tube('Gold', [(0, 22.5, 7.2), (0, 24, 7.2)], .07, 5, 1); tube('Gold', [(-.45, 23.5, 7.2), (.45, 23.5, 7.2)], .06, 5, 1)
for a in range(4):
    r = (0, a * math.pi / 2, 0); T = lambda x, y, z: tuple(rot((x, y, z), r) + Vector((0, 0, 7.2)))
    lathe('Weiss', [(0, 0), (1.25, 0), (1.25, .12), (0, .12)], T(0, 11.9, 2.03), 24, ro=(math.pi / 2, a * math.pi / 2, 0)) if False else box('Blau', T(0, 11.9, 2.06), (2.3, 2.3, .1), r, .05); torus('Gold', T(0, 11.9, 2.12), 1.0, .07, (math.pi / 2, 0, 0) if a % 2 == 0 else (0, 0, math.pi / 2), 22, 5)
    box('Gold', T(0, 12.2, 2.14), (.1, .72, .05), r, .02); box('Gold', T(.24, 11.9, 2.14), (.55, .09, .05), r, .02); box('Dunkel', T(0, 8.1, 2.04), (.95, 1.7, .08), r, .05)
for s in (-1, 1):
    for z in (-4.4, -1.6, 1.2, 4): box('Putz', (s * 3.5, 3.7, z), (.14, 2.7, 1.25), None, .1); box('Fenster', (s * 3.56, 3.7, z), (.1, 2.3, .85), None, .1)
box('HolzD', (0, 1.8, 9.28), (1.9, 2.9, .12), None, .08); box('Putz', (0, 3.5, 9.3), (2.4, .3, .2), None, .05); box('SteinH', (0, .35, 9.8), (2.8, .4, 1.2), None, .06)
finish('AD_Kirche')
# ------------------------------------------------------------------ Festzelt zum Durchfahren: 24 m breit, 44 m lang
W, LZ, H0, H1 = 12.4, 44, 5.2, 11.2; NB = 11
sec = lambda u: (u * W, H0 + (H1 - H0) * (1 - abs(u) ** 1.75))
for k in range(NB): # Dachbahnen weiss-blau
    z0 = -LZ / 2 + k * LZ / NB; z1 = z0 + LZ / NB; v = []; f = []; n = 16
    for i in range(n + 1):
        x, y = sec(i / n * 2 - 1); v += [(x, y, z0), (x, y - .12, (z0 + z1) / 2), (x, y, z1)]
    for i in range(n): a = i * 3; f += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    o = mesh(v, f, 'Plane' if k % 2 else 'Blau'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .1
    for s in (-1, 1): # Volant
        for q in range(4): zc = z0 + (q + .5) * LZ / NB / 4; box('Blau' if (k * 4 + q) % 2 else 'Weiss', (s * W, H0 - .42, zc), (.08, .8, LZ / NB / 4 * .98), None, .02)
    if k % 2 == 0:
        for s in (-1, 1): tube('HolzH', [(s * W, 0, z0 + 2), (s * W, H0, z0 + 2)], .17, 7, 1); tube('HolzH', [(s * W, H0 - 1.2, z0 + 2), (s * (W - 1.6), H0 + .7, z0 + 2)], .1, 5, 1)
        tube('HolzH', [(sec(u)[0], sec(u)[1] - .3, z0 + 2) for u in (-1, -.6, -.2, .2, .6, 1)], .13, 6, 2)
        torus('Laub', (0, 8.3, z0 + 2), 1.25, .2, None, 20, 7); [ball('Lampe', (math.cos(a) * 1.25, 8.1, z0 + 2 + math.sin(a) * 1.25), .17, 7, 5) for a in [i * math.pi / 4 for i in range(8)]]; [tube('Gold', [(math.cos(a) * 1.2, 8.4, z0 + 2 + math.sin(a) * 1.2), (0, 10.4, z0 + 2)], .025, 4, 1) for a in (0, 2.1, 4.2)]
for s in (-1, 1): # Girlanden und Lichter laengs
    pts = [(s * 6.5, sec(.52)[1] - .5 - (.7 if i % 2 else 0), -LZ / 2 + i * LZ / 14) for i in range(15)]; tube('Laub', pts, .13, 6, 3); [ball('Lampe', p, .15, 6, 4) for p in pts[1::2]]
    for i in range(6): # Biertische hinter der Bande
        z = -LZ / 2 + 5 + i * 6.7; box('HolzH', (s * 10.9, .95, z), (1.0, .1, 4.4), None, .03); [box('Holz', (s * (10.9 + q * .85), .55, z), (.36, .08, 4.4), None, .02) for q in (-1, 1)]; [box('HolzD', (s * 10.9, .45, z + t * 1.7), (1.7, .9, .08), None, .02) for t in (-1, 1)]
        for t in (-1.5, -.4, .7, 1.7): lathe('Heu', [(.15, 1.0), (.16, 1.32), (.0, 1.33)], (s * (10.7 + .3 * (t > 0)), 0, z + t), 8); ball('Weiss', (s * (10.7 + .3 * (t > 0)), 1.38, z + t), (.18, .1, .18), 7, 4)
for s in (-1, 1): # Schauseiten
    v = [(sec(u)[0] * 1.02, sec(u)[1] + .1, s * LZ / 2) for u in [i / 16 * 2 - 1 for i in range(17)]]; tube('Gold', v, .16, 7, 1); [ball('Lampe', p, .2, 7, 5) for p in v[1:-1:1]]
    for q in (-1, 1): lathe('Blau', [(.42, 0), (.42, 7.2), (.62, 7.3), (.62, 7.7), (.1, 8.6), (0, 8.8)], (q * (W + .1), 0, s * (LZ / 2 + .15)), 12); torus('Gold', (q * (W + .1), 3, s * (LZ / 2 + .15)), .46, .07, None, 14, 5); torus('Gold', (q * (W + .1), 5.6, s * (LZ / 2 + .15)), .46, .07, None, 14, 5); ball('Gold', (q * (W + .1), 8.9, s * (LZ / 2 + .15)), .25, 8, 6)
finish('AD_Zelt')
# ------------------------------------------------------------------ Heuballen, Pauke, Brunnen
lathe('Heu', [(0, -.8), (.98, -.8), (1.08, -.7), (1.1, 0), (1.08, .7), (.98, .8), (0, .8)], (0, 1.08, 0), 22, ro=(0, 0, math.pi / 2)); [torus('HeuD', (x, 1.08, 0), r, .035, (0, 0, math.pi / 2), 20, 4) for x, r in ((-.45, 1.1), (0, 1.115), (.45, 1.1), (-.8, .7), (.8, .7), (-.8, .38), (.8, .38))]; finish('AD_Heu')
lathe('Blau', [(1.9, .0), (1.98, .1), (1.98, .62), (1.9, .7)], (0, 0, 0), 30); [torus('Gold', (0, y, 0), 1.98, .1, None, 30, 7) for y in (.1, .66)]; lathe('Fell', [(0, .76), (1.1, .75), (1.8, .72), (1.9, .66)], (0, 0, 0), 30); torus('Rot', (0, .765, 0), 1.25, .06, None, 26, 4); ball('Rot', (0, .74, 0), (.42, .05, .42), 14, 6)
for i in range(12): a = i * math.pi / 6; box('Weiss', (math.cos(a) * 1.99, .38, math.sin(a) * 1.99), (.05, .36, .36), (math.pi / 4 if False else 0, -a, 0), .02) if i % 2 else tube('Weiss', [(math.cos(a) * 2.03, .1, math.sin(a) * 2.03), (math.cos(a + .26) * 2.03, .64, math.sin(a + .26) * 2.03)], .035, 5, 1)
finish('AD_Pauke')
box('Holz', (0, .55, 0), (3.6, .9, 1.4), None, .12); box('Wasser', (0, .97, 0), (3.2, .1, 1.05), None, .02); tube('Holz', [(-1.4, .3, -.8), (-1.4, 2.7, -.8)], .2, 8, 1); ball('HolzH', (-1.4, 2.8, -.8), .28, 8, 6); tube('Gold', [(-1.4, 2.1, -.7), (-1.35, 2.15, -.2), (-1.3, 1.95, 0)], .07, 6, 3); tube('Wasser', [(-1.3, 1.95, 0), (-1.25, 1.5, .06), (-1.24, 1.0, .08)], .06, 5, 2); planter((-1.4, 2.75, -.45), .9); planter((1.2, 1.15, -.75), 1.2); finish('AD_Brunnen')
# ------------------------------------------------------------------ Festwagen: hinten Rampe, Fahrtrichtung +z
box('Holz', (0, .82, .5), (2.7, .2, 4.4), None, .05)
v = [(-1.35, .06, -4.3), (1.35, .06, -4.3), (1.35, .93, -1.7), (-1.35, .93, -1.7), (-1.35, .0, -4.3), (1.35, .0, -4.3), (1.35, .7, -1.7), (-1.35, .7, -1.7)]; mesh(v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)], 'HolzH', False)
for i in range(3): z = -3.7 + i * .75; t = (z + 4.3) / 2.6; [tube('Gold', [(s * 1.0, .1 + t * .87, z), (0, .1 + (t + .17) * .87, z + .45)], .06, 5, 1) for s in (-1, 1)]
for s in (-1, 1):
    for z in (-.9, 2.0): torus('HolzD', (s * 1.5, .62, z), .54, .11, (0, 0, math.pi / 2), 18, 6); [box('Rot', (s * 1.5, .62, z), (.08, 1.0, .1), (k * math.pi / 4, 0, 0), .02) for k in range(4)]; ball('Gold', (s * 1.58, .62, z), .15, 8, 5)
    for z in (-1.5, .1, 1.7, 2.6): tube('HolzH', [(s * 1.28, .9, z), (s * 1.28, 1.6, z)], .06, 5, 1)
    tube('Laub', [(s * 1.32, 1.6 - (.2 if i % 2 else 0), -1.5 + i * .52) for i in range(9)], .11, 6, 2); [ball(('Geranie', 'Weiss', 'Rosa')[i % 3], (s * 1.4, 1.62 - (.2 if i % 2 else 0), -1.5 + i * .52), .12, 6, 4) for i in range(9)]
for x, y, z in ((-.62, 1.55, 1.1), (.62, 1.55, 1.1), (0, 2.6, 1.1)): # Faesser
    lathe('HolzH', [(0, -.8), (.5, -.8), (.6, -.4), (.63, 0), (.6, .4), (.5, .8), (0, .8)], (x, y, z), 18, ro=(math.pi / 2, 0, 0)); [torus('Gold', (x, y, z + q), .6, .045, (math.pi / 2, 0, 0), 18, 5) for q in (-.45, .45)]
box('Rot', (0, 1.25, 3.4), (1.7, .9, 1.5), None, .15); box('Rot', (0, 1.95, 3.0), (1.6, .8, .5), None, .12); [torus('HolzD', (s * .95, .55, 3.7), .45, .14, (0, 0, math.pi / 2), 16, 6) for s in (-1, 1)]; [ball('Lampe', (s * .5, 1.3, 4.17), .15, 8, 5) for s in (-1, 1)]; tube('Dunkel', [(.45, 1.6, 3.8), (.45, 2.5, 3.8)], .08, 6, 1)
finish('AD_Wagen'); export('almdorf.glb')
