"""Zipflhosn Karts R104: Leuchtwald fuer Strecke 3 - Glockenpilz-Riesen, Schirmpilze, Pilzgruppen, Knorrenbaeume, Pilzhaeuser, Farn, Bluetenlaternen,
Wurzelbogen zum Durchfahren, Huepfkappe und die Grillenkapelle auf ihrer Pilzbuehne. Eigene Entwuerfe.
y oben, +z zur Strasse. "Glut..." pulsiert im Spiel im Takt. Aufruf: python3 art/r104/create_leuchtwald.py [Ziel] [Rundung]"""
import os, sys, math, random
H = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(H, '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(H, '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .62 * F; LOW = F < .8; rnd = random.Random(5); pi = math.pi; sin = math.sin; cos = math.cos
reset()
mat('Stiel', (.62, .55, .74), .8); mat('StielD', (.30, .24, .46), .85); mat('KappeT', (.03, .30, .36), .45); mat('KappeV', (.24, .08, .46), .45); mat('KappeA', (.62, .20, .10), .45); mat('Saum', (.80, .74, .92), .6)
mat('Rinde', (.17, .12, .22), .95); mat('RindeH', (.30, .21, .33), .9); mat('Moos', (.05, .30, .22), .95); mat('Laub', (.04, .34, .34), .9); mat('LaubV', (.17, .14, .46), .9); mat('Holz', (.33, .18, .12), .85); mat('Dunkel', (.03, .02, .06), .9)
mat('GlutT', (.10, .85, .80), .4, 0, (.05, .80, .72), 1.3); mat('GlutV', (.75, .35, 1), .4, 0, (.55, .16, .95), 1.4); mat('GlutA', (1, .66, .25), .4, 0, (1, .46, .10), 1.5); mat('Fenster', (1, .80, .42), .3, 0, (1, .60, .18), 1.5)
mat('Grille', (.20, .42, .16), .5); mat('GrilleH', (.52, .66, .26), .55); mat('Auge', (.95, .95, .92), .2); mat('Pup', (.015, .01, .03), .15); mat('Blech', (.95, .60, .18), .3, .85); mat('Fell', (.88, .82, .70), .7); mat('Rot', (.62, .06, .10), .5)
def stem(m, pts, r, ring=None):
    tube(m, pts, r, 14, 4)
def cap(m, glut, c, R, hgt, droop=.35, waves=0, tilt=None, spots=0, gills=24, rim=.07):
    """Hut: gewoelbt mit eingerolltem Saum, darunter leuchtende Lamellen (Scheibe plus Rippen)."""
    w = lambda b, r, y: (r * (1 + (.05 * sin(b * waves) if waves else 0) * (r / R) ** 3), y + (.09 * hgt * sin(b * waves + 1) * (r / R) ** 3 if waves else 0))
    N = 44 if R > 2 else 18; K = 13 if R > 2 else 7; fw = w if waves else None; rs = 40 if R > 2 else 16
    P = [(R * sin(t), hgt * (cos(t) ** .85 if t < 1.55 else 0) - droop * hgt * max(0, t - 1.05) ** 2) for t in [1.56 * k / K for k in range(K + 1)]]
    e = P[-1]; lathe(m, [(0, P[0][1])] + P[1:] + [(e[0] * .985, e[1] - rim * R), (e[0] * .9, e[1] - rim * R * .6)], c, N, ro=tilt, fn=fw)
    torus('Saum', Vector(c) + rot((0, e[1] - rim * R * .55, 0), tilt), R * .965, R * .028, tilt, rs, 6 if R > 2 else 4)
    yb = e[1] - rim * R * .6; lathe(glut, [(e[0] * .93, yb), (R * .55, yb + hgt * .20), (R * .16, yb + hgt * .16), (0, yb + hgt * .16)], c, rs, ro=tilt, fn=fw)
    g = gills if not LOW else gills // 2
    for i in range(g):
        a = 2 * pi * i / g; q = [(R * k, yb + hgt * h) for k, h in ((.16, .04), (.5, .06), (.9, -.01))]
        v = [rot((cos(a) * r, y + d, sin(a) * r), tilt) + Vector(c) for r, y in q for d in (0, hgt * .12)]; mesh(v, [(0, 2, 3, 1), (2, 4, 5, 3)], 'Saum', False)
    for i in range(spots): # leuchtende Tupfen in Spiralen statt Punkten
        t = .35 + .95 * ((i * .618) % 1); a = i * 2.4; r = R * sin(t); y = hgt * cos(t) ** .85 - droop * hgt * max(0, t - 1.05) ** 2
        s = R * (.045 + .035 * ((i * 7) % 5) / 5); ball(glut, rot((cos(a) * r, y + .01 * R, sin(a) * r), tilt) + Vector(c), (s, s * .45, s), 8, 5)
def threads(glut, c, R, y, n, l): # leuchtende Faeden mit Tropfen unter dem Saum
    for i in range(n):
        a = 2 * pi * i / n + .2; L = l * (.6 + .4 * sin(i * 2.7)); x, z = c[0] + cos(a) * R, c[2] + sin(a) * R; tube('Saum', [(x, y, z), (x, y - L, z)], .035, 4, 1, False); ball(glut, (x, y - L, z), (.13, .2, .13), 7, 5)
# ---- Riese: hoher Glockenpilz mit Stielring, 17 m
stem('Stiel', [(0, -.4, 0), (.5, 3, .1), (.3, 7.5, -.2), (-.2, 12.5, 0)], [2.0, 1.15, .9, .75]); [tube('StielD', [(cos(a) * 1.9, .0, sin(a) * 1.9), (cos(a) * 1.15 + .4, 2.4, sin(a) * 1.15), (cos(a) * .9 + .35, 7.5, sin(a) * .9 - .2)], [.22, .12, .04], 6, 4) for a in [k * 1.05 for k in range(6)]]
lathe('Saum', [(.85, 8.7), (1.9, 7.9), (2.0, 7.75), (.9, 8.4)], (.25, 0, -.15), 40, fn=lambda b, r, y: (r, y + .14 * sin(b * 7) * (r > 1)))
cap('KappeT', 'GlutT', (-.2, 11.6, 0), 6.4, 5.2, .85, 7, (.05, 0, .06), 26, 30); threads('GlutT', (-.2, 0, 0), 5.3, 10.6, 12, 2.0); [ball('Moos', (cos(a) * 2.2, .1, sin(a) * 2.0), (.9, .5, .8), 8, 5) for a in (.4, 2.2, 4.1, 5.3)]; finish('LW_Riese')
# ---- Schirm: flacher Hut mit gewelltem Rand, 9 m
stem('Stiel', [(0, -.3, 0), (-.5, 2.5, 0), (-.1, 5.5, .15), (.3, 7.6, 0)], [1.0, .55, .45, .42]); cap('KappeV', 'GlutV', (.3, 7.2, 0), 5.0, 1.9, .5, 9, (-.08, 0, -.05), 20, 26); threads('GlutV', (.3, 0, 0), 4.0, 6.7, 9, 1.3); [ball('Moos', (cos(a) * 1.2, .05, sin(a) * 1.1), (.6, .35, .5), 7, 5) for a in (.9, 3.3, 5.0)]; finish('LW_Schirm')
# ---- Gruppe: fuenf schlanke Pilze am Stubben
for i, (x, z, h, R, k) in enumerate([(0, 0, 3.6, 1.25, 'A'), (-1.3, .5, 2.4, .95, 'A'), (1.2, .5, 2.7, .9, 'T'), (.6, -1.0, 1.9, .8, 'A'), (-.7, -1.0, 3.0, .85, 'T')]): stem('Stiel', [(x * .4, -.2, z * .4), (x * .8, h * .45, z * .9), (x, h, z)], [.24, .17, .14]); cap('Kappe' + k, 'Glut' + k, (x, h - .25, z), R, R * 1.05, .8, 0, (z * .16, 0, -x * .13), 7, 14)
[ball('Moos', (cos(a) * 1.0, 0, sin(a) * .9), (.7, .32, .6), 7, 5) for a in (.2, 1.9, 3.4, 5.1)]; finish('LW_Gruppe')
# ---- Knorrenbaum: gedrehter Stamm, Baumpilz-Stufen, Laubkissen
def twist(m, r0, r1, h, bx, n=5):
    for i in range(n): a = 2 * pi * i / n; tube(m if i % 2 else 'RindeH', [(cos(a + t * 1.6) * (r0 + (r1 - r0) * t ** .5) + bx * t * t, h * t - .3, sin(a + t * 1.6) * (r0 + (r1 - r0) * t ** .5)) for t in (0, .12, .35, .65, 1)], [.55, .5, .42, .36, .22], 8, 3)
twist('Rinde', 1.7, .35, 8.5, .8); tube('Rinde', [(0, 0, 0), (.1, 4, 0), (.8, 8.4, 0)], [1.1, .6, .4], 9, 4)
for p in ([(.4, 6, 0), (2.4, 8, .6), (4.0, 9.2, 1.0)], [(.3, 6.4, 0), (-1.6, 8.6, -.5), (-3.2, 9.8, -.4)], [(.7, 8, 0), (.9, 10, -.8), (.4, 11.4, -1.2)]): tube('Rinde', p, [.42, .3, .14], 7, 4)
wob = lambda x, y, z: (x * (1 + .10 * sin(y * 7 + z * 5)), y * (1 if y > 0 else .55), z * (1 + .10 * sin(x * 6 + y * 4)))
for i, (c, r) in enumerate([((4.1, 9.9, 1.0), 2.5), ((-3.3, 10.6, -.4), 2.6), ((.4, 12.4, -1.2), 2.9), ((1.6, 10.9, 1.7), 2.1), ((-1.2, 10.2, 1.9), 1.8)]): ball('Laub' if i % 2 else 'LaubV', c, (r, r * .72, r * .95), 16, 10, fn=wob); [ball('GlutT' if i % 2 else 'GlutV', (c[0] + cos(a) * r * .95, c[1] - r * .12 + .5 * sin(a * 3), c[2] + sin(a) * r * .9), .16, 6, 4) for a in [i + k * 1.25 for k in range(5)]]
for y, a, R in ((2.0, 1.2, 1.0), (3.0, 1.9, .85), (3.9, 1.35, .7), (5.0, -.6, .8)): x, z = cos(a) * .75, sin(a) * .75; lathe('KappeA', [(0, .22), (R * .6, .18), (R, 0), (R * .95, -.07)], (x, y, z), 18); lathe('GlutA', [(R * .92, -.08), (0, -.16)], (x, y, z), 18)
finish('LW_Baum')
# ---- Pilzhaus: bewohnter Dickstiel mit Doppelhut, runder Tuer, Balkon, Ofenrohr
lathe('Fell', [(3.1, -.3), (2.9, .6), (2.45, 2.4), (2.3, 4.2), (2.1, 5.6)], (0, 0, 0), 40, fn=lambda b, r, y: (r * (1 + .025 * sin(b * 9)), y)); cap('KappeA', 'GlutA', (0, 4.7, 0), 4.6, 2.6, .75, 8, None, 16, 26); lathe('Fell', [(1.35, 6.8), (1.25, 8.4)], (.2, 0, 0), 24); cap('KappeT', 'GlutT', (.2, 7.9, 0), 2.5, 2.2, .8, 6, (0, 0, -.08), 9, 18)
lathe('Holz', [(0, -.14), (.95, -.14), (.95, .1), (0, .1)], (0, 1.3, 2.84), 22, ro=(pi / 2 - .1, 0, 0)); torus('RindeH', (0, 1.3, 2.92), 1.0, .14, (pi / 2 - .1, 0, 0), 24, 6); ball('Blech', (.55, 1.25, 3.05), .1, 7, 5); [box('RindeH', (0, .1 + k * .0, 3.4 + k * .55), (1.9 - k * .3, .22, .6), None, .05) for k in (0, 1)]
for x, y, z, r, ry in ((-1.7, 2.9, 1.75, .5, -.75), (1.7, 2.9, 1.75, .5, .75), (.2, 7.5, 1.32, .38, 0)): c = Vector((x, y, z)); o = rot((0, 0, .06), (0, ry, 0)); lathe('Fenster', [(0, -.05), (r, -.05), (r, .05), (0, .05)], c + o, 18, ro=None if 0 else (pi / 2, 0, -ry) if 0 else (pi / 2, ry, 0)); torus('RindeH', c + o, r, .1, (pi / 2, ry, 0), 18, 5)
tube('Blech', [(1.6, 6.4, -.8), (1.6, 7.6, -.8), (2.0, 8.0, -.8)], .22, 8, 3); finish('LW_Haus')
# ---- Farn mit Leuchtspitzen
for i in range(8):
    a = i * .785 + (i % 2) * .2; l = 1.5 + (i % 3) * .35; P = [Vector((cos(a) * l * t, 1.5 * sin(t * 2.2) * (.9 + (i % 2) * .25), sin(a) * l * t)) for t in (0, .3, .6, .85, 1)]; tube('Moos', P, [.06, .05, .04, .03, .02], 4, 2, False); n = Vector((-sin(a), 0, cos(a)))
    for k in range(1, 5): w = .42 * (1 - k * .16); q = P[k - 1].lerp(P[k], .6); d = (P[k] - P[k - 1]).normalized(); mesh([q - d * .16, q + n * w + d * .12, q + d * .22, q - n * w + d * .12], [(0, 1, 2, 3)], 'Laub', False)
    ball('GlutT', P[-1], .09, 6, 4)
finish('LW_Farn')
# ---- Bluetenlaterne: gebogener Stiel, haengende Glockenbluete zur Strasse (+z)
tube('Moos', [(0, -.2, 0), (.1, 2.5, -.25), (0, 4.7, .3), (0, 5.4, 1.4), (0, 4.95, 2.2)], [.2, .15, .12, .09, .06], 8, 5); [mesh([(0, .6, 0), (s * .5, 1.2, .2), (s * 1.25, 1.35, .35), (s * .6, .85, .3)], [(0, 1, 2, 3)], 'Laub', False) for s in (-1, 1)]
lathe('KappeV', [(.05, .5), (.28, .38), (.42, 0), (.55, -.42), (.78, -.62), (.70, -.6), (.34, 0), (0, .3)], (0, 4.6, 2.25), 40, fn=lambda b, r, y: (r * (1 + .13 * (y < -.3) * cos(b * 5)), y)); ball('GlutA', (0, 4.35, 2.25), (.27, .42, .27), 10, 7); finish('LW_Laterne')
# ---- Wurzelbogen: zwei verschlungene Wurzelstraenge ueber der Strasse (Oeffnung 24 m), Laternen und Schild
for s in (-1, 1):
    for k in range(4):
        o = k * 1.57; P = []
        for i in range(8): t = i / 7; a = pi * (.5 - .5 * t) if s > 0 else pi * (.5 + .5 * t); a = a; R = 14.2 + sin(o + t * 7) * .85; P.append((cos(a) * R, sin(a) * 12.2 + 1.0 + cos(o + t * 7) * .3, cos(o + t * 7) * .95))
        tube('Rinde' if k % 2 else 'RindeH', P[::-1], [1.05, .85, .72, .66, .6, .55, .5, .45], 8, 5)
    for j, (x, y, r) in enumerate([(15.6, 1.1, 1.7), (13.4, .6, 1.1), (17.0, .5, 1.2)]): ball('Moos', (s * x, y * .3, .6 - j * .7), (r, r * .55, r), 9, 6)
    for a, R, k in ((.35, 1.3, 'T'), (.62, 1.0, 'V'), (.95, .8, 'T')): x, y = cos(a) * 15.0, sin(a) * 13.0 + 1.0; lathe('Kappe' + k, [(0, .4), (R * .6, .32), (R, 0), (R * .95, -.1)], (s * x, y, 1.1), 20, ro=(0, 0, -s * .25)); lathe('Glut' + k, [(R * .92, -.12), (0, -.22)], (s * x, y, 1.1), 20, ro=(0, 0, -s * .25))
for i in range(9): a = pi * (.16 + .68 * i / 8); x, y = cos(a) * 13.3, sin(a) * 11.4 + 1; l = .8 + (i % 3) * .5; tube('Moos', [(x, y + .3, 0), (x, y - l, 0)], .05, 4, 1, False); ball('GlutA' if i % 2 else 'GlutV', (x, y - l - .25, 0), (.34, .42, .34), 9, 6)
finish('LW_Bogen')
# ---- Huepfkappe (flach, r 2) statt Sprungpilz
lathe('Stiel', [(.8, 0), (.62, .3)], (0, 0, 0), 14); lathe('KappeA', [(0, .62), (.8, .58), (1.5, .42), (1.95, .16), (1.9, .06), (1.5, .1)], (0, 0, 0), 30); torus('GlutA', (0, .18, 0), 1.88, .07, None, 30, 5); [torus('GlutA', (0, .60 - k * .09, 0), .45 + k * .52, .05, None, 26, 4) for k in (0, 1)]; finish('LW_Huepf')
# ---- Grillenkapelle: Buehne ist ein liegender Schirmpilz; vier Grillen (einzeln, damit sie im Takt wippen)
lathe('Stiel', [(2.6, -.3), (1.9, .5), (2.2, 1.1)], (0, 0, 0), 26); lathe('KappeV', [(0, 1.5), (4.4, 1.5), (5.0, 1.35), (5.2, 1.0), (4.9, .85), (2.0, 1.0)], (0, 0, 0), 44, fn=lambda b, r, y: (r * (1 + .03 * sin(b * 11) * (r > 4)), y)); lathe('GlutV', [(4.85, .84), (2.1, .98)], (0, 0, 0), 40); [ball('GlutA', (cos(a) * 4.9, 1.45, sin(a) * 4.9), .17, 7, 5) for a in [k * .449 for k in range(14)]]
tube('RindeH', [(-4.6, .5, -2.4), (-4.4, 4.5, -2.7), (0, 7.2, -3.0), (4.4, 4.5, -2.7), (4.6, .5, -2.4)], [.42, .3, .26, .3, .42], 9, 7); [(tube('Moos', [(x, y, -2.9), (x, y - .7, -2.8)], .04, 4, 1, False), ball('GlutT' if i % 2 else 'GlutA', (x, y - .95, -2.8), (.27, .34, .27), 8, 6)) for i, (x, y) in enumerate([(-3.4, 5.4), (-1.9, 6.4), (0, 7.0), (1.9, 6.4), (3.4, 5.4)])]; finish('LW_Buehne')
def grille(inst, hut):
    """Ursprung = Fuesse, Blick +z."""
    ball('Grille', (0, 1.0, -.1), (.48, .62, .44), 16, 11); ball('GrilleH', (0, .95, .14), (.36, .5, .28), 13, 9); [tube('GrilleH', [(0, .75 + k * .2, .43 - abs(k - 1) * .04), (.25, .75 + k * .2, .33)], .018, 4, 1) for k in range(3)]
    ball('Grille', (0, 1.95, .05), (.52, .46, .46), 18, 12)
    for s in (-1, 1):
        ball('Auge', (s * .26, 2.08, .36), (.2, .24, .13), 13, 9, (0, s * .35, 0)); ball('Pup', (s * .25, 2.07, .475), (.09, .13, .05), 9, 7); ball('Auge', (s * .25 + .035, 2.13, .52), .028, 6, 4)
        tube('Grille', [(s * .16, 2.35, .1), (s * .4, 2.85, -.1), (s * .75, 3.0, -.45)], [.045, .03, .02], 5, 4); ball('GlutT', (s * .75, 3.0, -.45), .075, 7, 5)
        tube('Grille', [(s * .3, .7, -.2), (s * .72, 1.25, -.45), (s * .42, .05, .05), (s * .46, .05, .35)], [.14, .1, .06, .07], 7, 4); lathe('LaubV', [(0, .0), (.2, .03), (.0, .06)], (s * .2, 1.0, -.55), 8)
        mesh([(s * .08, 1.5, -.42), (s * .5, 1.3, -.5), (s * .42, .3, -.95), (s * .1, .25, -.8)], [(0, 1, 2, 3)], 'Laub', False)
    tube('Pup', [(-.17, 1.76, .46), (0, 1.7, .5), (.17, 1.76, .46)], .025, 5, 3); hut(); inst()
def arms(l, r): [tube('Grille', [(s * .4, 1.35, .05), Vector((s * .62, 1.12, .3)), p], [.1, .08, .07], 7, 4) for s, p in ((-1, l), (1, r))]; [ball('GrilleH', p, .1, 7, 5) for p in (l, r)]
h1 = lambda: [ball('Rot' if k % 2 else 'Fell', (cos(k * 1.257) * .2 - .22, 2.46, sin(k * 1.257) * .2 + .05), (.15, .06, .15), 7, 4) for k in range(5)] + [ball('Blech', (-.22, 2.5, .05), .09, 7, 5)]; h2 = lambda: lathe('KappeA', [(0, .42), (.3, .32), (.46, .02), (.42, -.02)], (0, 2.3, 0), 18); h3 = lambda: (torus('Blech', (0, 2.38, .02), .3, .05, None, 18, 5), ball('GlutA', (0, 2.45, .32), .08, 7, 5)); h0 = lambda: None
def geige(): ball('Holz', (-.42, 1.55, .62), (.2, .08, .32), 12, 7, (.3, .5, 0)); tube('Holz', [(-.5, 1.6, .85), (-.68, 1.78, 1.3)], .04, 5, 1); tube('Fell', [(-.85, 1.72, .5), (.35, 1.75, .75)], .025, 4, 1); arms((-.66, 1.7, 1.15), (.35, 1.68, .75))
def bass(): ball('Holz', (.0, .85, .82), (.52, .72, .17), 16, 10, fn=lambda x, y, z: (x * (1 - .3 * math.exp(-(y / .3) ** 2)), y, z)); tube('Holz', [(0, 1.4, .82), (0, 2.75, .8)], .065, 6, 1); [tube('Saum', [(k * .04, .5, 1.02), (k * .04, 2.6, .88)], .012, 3, 1, False) for k in (-1, 0, 1)]; arms((-.1, 2.25, .85), (.22, 1.05, 1.05))
def horn(): tube('Blech', [(0, 1.72, .5), (0, 1.62, .95), (.35, 1.25, 1.0), (.1, .95, .95), (-.3, 1.25, 1.0), (0, 1.62, 1.15), (0, 1.7, 1.5)], [.05, .06, .065, .07, .075, .1, .15], 8, 5); lathe('Blech', [(.14, 0), (.24, .16), (.5, .3), (.46, .28), (.1, .05)], (0, 1.7, 1.45), 18, ro=(pi / 2 - .15, 0, 0)); arms((-.32, 1.3, .95), (.34, 1.35, .95))
def pauke(): lathe('KappeA', [(.2, .05), (.62, .3), (.72, .72), (.70, .76)], (0, 0, 1.05), 22); lathe('Fell', [(.70, .77), (0, .80)], (0, 0, 1.05), 22); torus('GlutA', (0, .74, 1.05), .72, .04, None, 22, 4); arms((-.45, 1.2, .85), (.45, 1.35, .85)); [(tube('Holz', [(s * .45, y, .85), (s * .25, y - .25, 1.2)], .03, 4, 1), ball('Fell', (s * .25, y - .25, 1.2), .08, 6, 5)) for s, y in ((-1, 1.2), (1, 1.35))]
for n, (i, h) in enumerate([(geige, h2), (bass, h1), (horn, h3), (pauke, h0)]): grille(i, h); finish('LW_Grille%d' % n)
# ---- Fernfassungen: gleiche Silhouette, wenige Flaechen
def fern(m, g, c, R, h, r0, r1, H):
    lathe('Stiel', [(r0, -.3), (r1 * 1.1, H * .35), (r1, H)], (0, 0, 0), 11); lathe(m, [(0, h), (R * .5, h * .9), (R * .85, h * .55), (R, 0), (R * .97, -h * .22), (R * .9, -h * .16)], c, 20); lathe(g, [(R * .92, -h * .17), (R * .2, -h * .02)], c, 20)
    [ball(g, (c[0] + cos(k * 2.4) * R * .8, c[1] + h * .62, c[2] + sin(k * 2.4) * R * .8), (R * .07, R * .035, R * .07), 5, 3) for k in range(9)]
fern('KappeT', 'GlutT', (-.1, 11.9, 0), 6.4, 4.9, 1.9, .85, 12.4); finish('LW_RieseF'); fern('KappeV', 'GlutV', (0, 7.3, 0), 5.0, 1.8, .9, .45, 7.8); finish('LW_SchirmF')
lathe('Rinde', [(1.9, -.3), (.9, 2.4), (.55, 9)], (0, 0, 0), 9); [ball('Laub' if i % 2 else 'LaubV', c, (r, r * .72, r * .95), 11, 7) for i, (c, r) in enumerate([((4.1, 9.9, 1.0), 2.5), ((-3.3, 10.6, -.4), 2.6), ((.4, 12.4, -1.2), 2.9), ((1.6, 10.9, 1.7), 2.1)])]; [tube('Rinde', q, [.4, .15], 5, 1) for q in ([(.2, 6, 0), (4, 9.4, 1)], [(-.2, 6.4, 0), (-3.2, 10, -.4)])]; finish('LW_BaumF')
export('leuchtwald.glb')
