"""Zipflhosn Karts R100: Innenausbau der Schloss-Durchfahrt (Aufsatz auf assets/schloss.glb, gleiche Koordinaten: z entlang der Strasse, frei |x| < 10,4).
Torhalle z -24..-16, Innenhof z -16..6, Halle z 6..22. Eigener Entwurf. Aufruf: python3 art/r100/create_schlosshalle.py [Ziel] [Rundung]"""
import os, sys, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .6 * F; LOW = F < .8; rnd = random.Random(3); _box = box
def box(m, c, s, ro=None, bev=.03):
    o = _box(m, c, s, ro, bev)
    if LOW or max(s) < 1.2 or min(s) < .1: o.modifiers.clear()
    else: o.modifiers['b'].segments = 1
    return o
reset()
mat('Putz', (.86, .74, .55), .9); mat('PutzR', (.72, .42, .27), .9); mat('Quader', (.50, .46, .40), .95); mat('QuaderH', (.62, .57, .49), .95); mat('Balken', (.17, .07, .03), .8); mat('Holz', (.30, .14, .06), .75); mat('Eisen', (.05, .05, .06), .5, .6); mat('Gold', (1, .62, .14), .28, .85); mat('Dunkel', (.05, .035, .03), .9)
mat('Licht', (1, .80, .45), .3, 0, (1, .60, .22), .9); mat('Kerze', (1, .9, .6), .3, 0, (1, .70, .28), 3); mat('Wachs', (.95, .90, .78), .5); mat('Blau', (.03, .16, .55), .7); mat('Weiss', (.93, .91, .85), .7); mat('Rot', (.55, .025, .03), .7); mat('Geranie', (.85, .03, .05), .7); mat('Rosa', (.95, .25, .42), .7); mat('Laub', (.06, .25, .05), .9); mat('Stahl', (.55, .60, .68), .3, .85)
for n, c in (('GlasR', (.9, .06, .05)), ('GlasB', (.05, .25, .95)), ('GlasG', (.08, .62, .20)), ('GlasY', (1, .66, .06))): mat(n, c, .2, 0, c, .9)
def T(s, u, y, z): return (s * (11.05 - u), y, z) # u = Abstand von der Hofwand zur Strasse hin (max .6)
def arch(s, z, w, y0, y1, m, u, n=9, r=.2): # Bogenprofil an der Wand
    pts = [T(s, u, y0, z - w / 2), T(s, u, y1 - w / 2, z - w / 2)] + [T(s, u, y1 - w / 2 + math.sin(a) * w / 2, z - math.cos(a) * w / 2) for a in [math.pi * i / n for i in range(1, n)]] + [T(s, u, y1 - w / 2, z + w / 2), T(s, u, y0, z + w / 2)]; tube(m, pts, r, 6, 1)
def field(s, z, w, y0, y1, m, u, n=10): # Bogenfeld als Flaeche
    v = [T(s, u, y0, z - w / 2), T(s, u, y0, z + w / 2)] + [T(s, u, y1 - w / 2 + math.sin(a) * w / 2, z + math.cos(a) * w / 2) for a in [math.pi * i / n for i in range(n + 1)]]; f = tuple(range(len(v))); return mesh(v, [f if s < 0 else f[::-1]], m, False)
def lantern(s, y, z, u=.55): tube('Eisen', [T(s, 0, y + .7, z), T(s, u, y + .8, z), T(s, u, y + .45, z)], .05, 5, 3); lathe('Kerze', [(.0, 0), (.14, .02), (.2, .5), (0, .52)], T(s, u, y - .1, z), 6); lathe('Eisen', [(.27, 0), (.0, .3)], T(s, u, y + .4, z), 6); lathe('Eisen', [(0, -.08), (.18, -.05), (.18, 0), (0, .02)], T(s, u, y - .1, z), 6)
def flowers(s, y, z, w, u=.35):
    box('Balken', T(s, u, y, z), (.36, .3, w), None, .03)
    for i in range(int(w / .3)): p = T(s, u + (i % 2) * .1 - .02, y + .24 + rnd.random() * .1, z - w / 2 + .15 + i * .3); ball(('Geranie', 'Rosa', 'Geranie')[i % 3], p, .17, 6, 4); ball('Laub', (p[0], p[1] - .14, p[2]), .16, 5, 4)
def coat(s, y, z, u, k=1.): # Hauswappen: Berg mit Stern
    v = [T(s, u, y + a * k, z + b * k) for a, b in ((.8, -.65), (.8, .65), (-.1, .62), (-.6, .35), (-.95, 0), (-.6, -.35), (-.1, -.62))]; f = tuple(range(7)); mesh(v, [f if s < 0 else f[::-1]], 'Blau', False); tube('Gold', v + [v[0]], .06 * k, 5, 1)
    v = [T(s, u + .03, y + a * k, z + b * k) for a, b in ((-.42, -.42), (-.42, .42), (.02, .2), (-.12, .05), (.3, -.12))]; mesh(v, [(0, 1, 2), (0, 2, 3), (0, 3, 4)] if s < 0 else [(2, 1, 0), (3, 2, 0), (4, 3, 0)], 'Weiss', False); ball('Gold', T(s, u + .04, y + .5 * k, z + .3 * k), (.04, .12 * k, .12 * k), 5, 4)
for s in (-1, 1):
    # ---- Innenhof: Quadersockel, sechs Arkaden, Fachwerk-Obergeschoss
    box('Putz', (s * 11.32, 5.9, -5), (.5, 11.8, 21.8), None, .02); box('QuaderH', T(s, .05, .5, -5), (.8, 1.0, 21.8), None, .08)
    for k in range(7):
        z = -15.6 + k * 3.55; box('Quader', T(s, .12, 3.0, z), (.75, 5.2, .75), None, .08); box('QuaderH', T(s, .16, 5.7, z), (.95, .35, 1.0), None, .06); box('QuaderH', T(s, .16, 1.15, z), (.95, .4, 1.0), None, .06)
        if k == 6: break
        c = z + 1.775; field(s, c, 2.6, 1.0, 6.2, ('Dunkel', 'Licht', 'PutzR')[(k + (s > 0)) % 3], .02); arch(s, c, 2.7, 1.0, 6.3, 'QuaderH', .08)
        if (k + (s > 0)) % 3 == 0: [box('Holz', T(s, .08, 2.7, c + (i - 2) * .5), (.1, 3.4, .46), None, .02) for i in range(5)]; [box('Eisen', T(s, .15, y, c), (.05, .16, 2.4), None, .01) for y in (1.8, 3.7)]; ball('Gold', T(s, .2, 2.6, c + .3), .12, 7, 5)
        elif (k + (s > 0)) % 3 == 1: [box('Balken', T(s, .06, 3.6, c + t), (.08, 5.0, .08), None, .01) for t in (-.65, 0, .65)]; [box('Balken', T(s, .06, y, c), (.08, .08, 2.6), None, .01) for y in (2.0, 3.0, 4.0, 5.0)]; flowers(s, 1.35, c, 2.2, .45)
        else: coat(s, 4.0, c, .06, 1.15)
        # Fachwerk oben
        box('Balken', T(s, .02, 9.2, z + .0), (.3, 4.2, .34), None, .03); a = .62
        if k % 2: [box('Balken', T(s, 0, 8.0, c + q * .75), (.22, 2.0, .26), (q * a, 0, 0), .02) for q in (-1, 1)]; box('Balken', T(s, 0, 9.0, c), (.22, .24, 3.3), None, .02)
        else:
            box('Licht', T(s, .02, 9.3, c), (.16, 1.9, 1.5), None, .02); [box('Weiss', T(s, .08, 9.3, c + t), (.12, 2.0, .09), None, .01) for t in (-.75, 0, .75)]; [box('Weiss', T(s, .08, y, c), (.12, .09, 1.55), None, .01) for y in (8.35, 9.6, 10.25)]; [box('Blau', T(s, .1, 9.3, c + q * 1.15), (.1, 2.0, .62), None, .02) for q in (-1, 1)]; flowers(s, 8.1, c, 1.8)
    for y, h in ((7.0, .4), (11.2, .45)): box('Balken', T(s, .06, y, -5), (.46, h, 21.8), None, .04)
    [box('Balken', T(s, .3, 6.72, -15.3 + i * 1.07), (.7, .24, .26), None, .03) for i in range(20)]
    for k in (1, 3, 5): lantern(s, 6.0 - .7, -15.6 + k * 3.55)
    # Efeu an der Hofecke
    for i in range(16 if LOW else 34): t = rnd.random(); ball('Laub', T(s, .1 + rnd.random() * .25, 1 + t * 9, 4.9 - rnd.random() * 1.3 * (1.15 - t)), (.18, .30, .34), 6, 4)
    # ---- Torhalle: Quaderreihen, Fackeln, Schilde
    box('QuaderH', (s * 10.86, .55, -20), (.55, 1.1, 7.8), None, .06); box('Quader', (s * 10.8, 6.9, -20), (.55, .4, 7.8), None, .05)
    for r in range(5):
        for i in range(4): box(('Quader', 'QuaderH')[(r + i) % 2], (s * 10.74, 1.65 + r * 1.08, -23 + i * 2.0 + (r % 2) * .5), (.3, .98, 1.88 if i < 3 or not r % 2 else 1.2), None, .06)
    coat(s, 4.4, -20, .55, 1.3)
    for z in (-22.6, -17.4): tube('Eisen', [(s * 10.6, 3.6, z), (s * 10.25, 4.3, z)], .08, 6, 1); lathe('Eisen', [(.1, 0), (.24, .35), (.2, .36), (0, .2)], (s * 10.25, 4.25, z), 8); lathe('Kerze', [(.16, 0), (.2, .2), (.1, .5), (0, .85)], (s * 10.25, 4.5, z), 8)
    # ---- Halle: Holzvertaefelung, Buntglasfenster, Ritterruestungen, Wandteppiche
    box('Holz', (s * 10.64, 1.5, 14), (.35, 3.0, 15.6), None, .03); box('Balken', (s * 10.56, 3.1, 14), (.5, .28, 15.6), None, .04); box('Balken', (s * 10.56, .2, 14), (.5, .4, 15.6), None, .04)
    for i in range(14): box('Balken', (s * 10.46, 1.6, 6.9 + i * 1.09), (.12, 2.6, .16), None, .02)
    for z in (11.5, 16.5): # Buntglas: Rauten in vier Farben
        zz = z; box('QuaderH', (s * 10.6, 5.3, zz), (.3, 3.9, 2.9), None, .08); fz = ['GlasB', 'GlasR', 'GlasY', 'GlasG']
        for a in range(4):
            for b in range(3): box(fz[(a * 3 + b * 2 + (a * b) % 2) % 4], (s * 10.44, 3.98 + a * .88, zz - .78 + b * .78), (.08, .80, .70), None, .01)
        torus('Gold', (s * 10.40, 5.3, zz), .55, .06, (0, 0, math.pi / 2), 18, 5)
    for z in (7.6, 14, 20.4): # Ruestung auf Sockel
        X = s * 10.25; box('QuaderH', (X, .45, z), (.9, .9, .9), None, .06); [tube('Stahl', [(X, .9, z + q * .17), (X, 1.75, z + q * .15)], [.12, .15], 7, 1) for q in (-1, 1)]; lathe('Stahl', [(.24, 0), (.34, .25), (.42, .75), (.3, 1.0), (.12, 1.08)], (X, 1.7, z), 12); [ball('Stahl', (X, 2.6, z + q * .45), (.2, .2, .22), 9, 6) for q in (-1, 1)]; [tube('Stahl', [(X, 2.55, z + q * .5), (X - s * .12, 2.1, z + q * .55), (X - s * .3, 1.95, z + q * .2)], .09, 6, 2) for q in (-1, 1)]
        lathe('Stahl', [(.16, 0), (.25, .1), (.27, .32), (.16, .52), (0, .58)], (X, 2.78, z), 12); box('Dunkel', (X - s * .24, 3.03, z), (.08, .06, .32), None, .01); tube('Rot', [(X, 3.3, z), (X + s * .1, 3.65, z), (X + s * .3, 3.6, z)], [.05, .11, .04], 7, 3); tube('Holz', [(X - s * .3, .9, z + .28), (X - s * .3, 3.9, z + .28)], .04, 5, 1); lathe('Stahl', [(.1, 0), (0, .45)], (X - s * .3, 3.9, z + .28), 6)
# Lichterketten im Hof, Kronleuchter in der Halle
for z in (-12.5, -5.2, 2.1):
    P_ = [(-10.9 + 21.8 * i / 12, 11.0 - 2.0 * (1 - (i / 6 - 1) ** 2), z) for i in range(13)]; tube('Eisen', P_, .035, 4, 1)
    for i, p in enumerate(P_[1:-1]): ball('Kerze', (p[0], p[1] - .16, z), .16, 7, 5)
    for i in range(12): a, b = P_[i], P_[i + 1]; m = (a[0] + b[0]) / 2; y = (a[1] + b[1]) / 2; mesh([(m - .4, y, z), (m + .4, y, z), (m, y - .75, z)], [(0, 1, 2), (2, 1, 0)], ('Blau', 'Weiss')[i % 2], False)
for z in (10.2, 17.8):
    tube('Eisen', [(0, 10.8, z), (0, 9.4, z)], .05, 5, 1); torus('Gold', (0, 9.0, z), 1.7, .1, None, 26, 6); [tube('Gold', [(math.cos(a) * 1.7, 9.0, z + math.sin(a) * 1.7), (0, 9.6, z)], .035, 4, 1) for a in [i * math.pi / 3 for i in range(6)]]
    for i in range(12): a = i * math.pi / 6; q = (math.cos(a) * 1.7, 9.08, z + math.sin(a) * 1.7); lathe('Wachs', [(.075, 0), (.07, .32), (0, .33)], q, 7); lathe('Kerze', [(.05, .33), (.075, .43), (0, .62)], q, 6)
finish('SH_Halle'); export('schlosshalle.glb')
