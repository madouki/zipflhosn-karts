"""Zipflhosn Karts R97: Karosserien Fass, Keil und Tourer neu, dazu neue Raeder. Eigene Entwuerfe, keine Markenmerkmale.
Koordinaten wie create_drivers.py (y oben, +z vorn). Raeder bei x +-1/1.05, z +1/-0.9; Fahrer sitzt bei (0, .95, -.35), Lenkrad (0, 1.36, .32).
"BodyPaint" faerbt das Spiel. Aufruf: python3 art/r97/create_karts.py [Zielordner]"""
import os, sys, math
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')).read(); exec(src[:src.index('HY = 1.24')]); F = Q / .78 # zweites Argument .5 = leichte Fassung fuer assets/lo
def mats():
    mat('BodyPaint', (.85, .06, .04), .25, .1); mat('Dark', (.035, .035, .045), .55); mat('Carbon', (.06, .06, .075), .4, .2); mat('Seat', (.22, .085, .03), .6); mat('Glass', (.45, .72, .9), .06); mat('Rim', (.78, .8, .84), .22, .9)
    mat('Gold', (1, .62, .14), .28, .9); mat('Brass', (.95, .62, .2), .28, .88); mat('White', (.96, .95, .92), .4); mat('RautBlue', (.05, .27, .78), .4); mat('Wood', (.20, .085, .025), .6); mat('WoodL', (.30, .135, .042), .6); mat('WoodD', (.085, .032, .01), .7)
    mat('KartLight', (1, .95, .82), .2, 0, (1, .93, .75), 2.6); mat('TailLight', (1, .06, .04), .3, 0, (1, .04, .02), 2.4); mat('Schaum', (.98, .97, .92), .8); mat('Brez', (.42, .15, .03), .4); mat('Tire', (.03, .03, .035), .8)
def cr(P, t): # Catmull-Rom ueber Zahlentupel
    n = len(P) - 1; i = min(n - 1, int(t * n)); u = t * n - i; a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(n, i + 2)]
    return [.5 * (2 * q + (r - p) * u + (2 * p - 5 * q + 4 * r - s) * u * u + (3 * q - p - 3 * r + s) * u ** 3) for p, q, r, s in zip(a, b, c, d)]
class Hull:
    """Rumpf aus Querschnitten (z, unten, oben, halbe Breite, Kantigkeit 2..6), weich verbunden; hole = (z-Mitte, halbe Breite, halbe Laenge) schneidet das Cockpit aus."""
    def __init__(s, m, secs, hole=None, n=34, seg=36):
        n = max(18, int(n * min(1, F * 1.1))); seg = max(20, int(seg * min(1, F * 1.1)) // 2 * 2)
        s.S = [cr(secs, i / n) for i in range(n + 1)]; v = []; f = []
        for z, y0, y1, hw, e in s.S:
            for j in range(seg):
                a = 2 * math.pi * j / seg; c, q = math.cos(a), math.sin(a); p = 2 / e; v.append((hw * math.copysign(abs(c) ** p, c), (y0 + y1) / 2 + (y1 - y0) / 2 * math.copysign(abs(q) ** p, q), z))
        for i in range(n):
            for j in range(seg):
                I = (i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j); c = [sum(v[k][q] for k in I) / 4 for q in range(3)]
                if hole and c[1] > .6 and (c[0] / hole[1]) ** 2 + ((c[2] - hole[0]) / hole[2]) ** 2 < 1: continue
                f.append(I)
        f.append(tuple(range(seg))); f.append(tuple(n * seg + j for j in range(seg))); clean(mesh(v, f, m))
    def top(s, x, z):
        i = next((k for k in range(len(s.S) - 1) if s.S[k][0] >= z >= s.S[k + 1][0]), 0 if z > s.S[0][0] else len(s.S) - 2); A, B = s.S[i], s.S[i + 1]; u = max(0, min(1, (A[0] - z) / (A[0] - B[0]))); _, y0, y1, hw, e = [a + (b - a) * u for a, b in zip(A, B)]; return (y0 + y1) / 2 + (y1 - y0) / 2 * max(0, 1 - min(1, abs(x) / hw) ** e) ** (1 / e)
def cockpit(h, zc, hx, hz, rim='Seat', depth=.4):
    P = [(math.cos(a) * hx, h.top(math.cos(a) * hx, zc + math.sin(a) * hz) + .02, zc + math.sin(a) * hz) for a in [2 * math.pi * k / 28 for k in range(29)]]
    tube(rim, P, .075, 8, 1, False); y = min(p[1] for p in P); lathe('Dark', [(.99, y + .06), (.95, y - .1), (.8, y - depth), (.0, y - depth)], (0, 0, zc), 28, (hx, hz), None)
def controls(seat=True, back=.62, fuss=None): # fuss = Austritt der Lenksaeule (Oberkante Armaturenbrett, hinter der Scheibe)
    fuss = fuss or (0, globals()['h'].top(0, .58) - .02 if 'h' in globals() and globals()['h'] else 1.1, .58)
    if seat:
        box('Seat', (0, .8, -.4), (.74, .16, .7), None, .06); o = box('Seat', (0, 1.13, -.83), (.7, back, .13), (-.18, 0, 0), .06)
        for k in range(3): tube('Dark', [(-.3 + k * .3, .9, -.765), (-.3 + k * .3, 1.38, -.84)], .012, 5, 1)
    tube('Dark', [fuss, (0, 1.33, .36)], .035, 8, 1); torus('Dark', (0, 1.36, .32), .2, .034, (1.05, 0, 0), 26, 8); ball('Gold', (0, 1.365, .325), .055, 12, 8)
    for a in (0, 2.1, 4.2): tube('Rim', [(0, 1.36, .32), rot((math.cos(a) * .19, 0, math.sin(a) * .19), (1.05, 0, 0)) + Vector((0, 1.36, .32))], .016, 5, 1)
def fender(m, x, z, R, w, a0, a1, crown=.05, trim=None):
    """Kotfluegel: gewoelbte Schale um das Rad, zu den Enden schmaler."""
    v = []; f = []; n = 22; q = 9; s = 1 if x > 0 else -1; cy = .44
    for i in range(n + 1):
        t = i / n; a = math.radians(a0 + (a1 - a0) * t); k = math.sin(math.pi * min(1, max(0, t))) ** .5 * .28 + .72
        for j in range(q): u = j / (q - 1) * 2 - 1; r = R + crown * (1 - u * u) - .05 * max(0, s * u) ** 3; v.append((x + u * w * k, cy + math.sin(a) * r, z + math.cos(a) * r))
    for i in range(n):
        for j in range(q - 1): f.append((i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j))
    o = mesh(v, f, m); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .045; so.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 1; b.limit_method = 'ANGLE'
    if trim: tube(trim, [v[i * q + (q - 1 if s > 0 else 0)] for i in range(0, n + 1, 2)], .02, 6, 2)
def exhaust(x, y, z, r=.075, l=.3): lathe('Rim', [(r * .8, 0), (r, .02), (r * 1.05, l * .9), (r * 1.2, l), (r * .85, l), (r * .8, l * .4), (0, l * .4)], (x, y, z), 16, ro=(-1.5, 0, 0)); ball('Dark', (x, y + .02, z - l * .42), (r * .8, r * .8, .02), 12, 6)
def brezn(c, s, m='Brez', back=1):
    P = [(-.32, -.42), (-.1, -.16), (.2, .12), (.42, .22), (.52, 0), (.36, -.26), (0, -.4), (-.36, -.26), (-.52, 0), (-.42, .22), (-.2, .12), (.1, -.16), (.32, -.42)]
    P = [(.3, .36), (.12, .02), (-.18, -.26), (-.46, -.18), (-.54, .12), (-.36, .4), (0, .24), (.36, .4), (.54, .12), (.46, -.18), (.18, -.26), (-.12, .02), (-.3, .36)]
    P = [(x, -y) for x, y in P]; tube(m, [(c[0] + x * s, c[1] + y * s, c[2] + back * .05 * math.sin(i * 1.9)) for i, (x, y) in enumerate(P)], [.05 * s * 1.3] + [.085 * s * 1.25] * 11 + [.05 * s * 1.3], 9, 5)
    for x, y in ((-.5, .05), (.5, .05), (0, -.22), (.3, .28), (-.3, .28)): ball('White', (c[0] + x * s, c[1] + y * s, c[2] + .09 * s * (1 if c[2] > 0 else -1)), (.03, .022, .02), 7, 5)
def floor(w=1.5, l=3.5): box('Carbon', (0, .33, .05), (w, .1, l), None, .03); [tube('Rim', [(-1.0, .43, z), (1.0, .43, z)], .05, 8, 1) for z in (1, -.9)]
def band(m, z, a0=0, a1=360, w=.075, th=.03, riv='Brass', nr=0):
    """Flacher Fassreifen mit gefasten Kanten und Nieten."""
    v = []; f = []; n = 36; P = [(-w, .0), (-w * .8, th), (w * .8, th), (w, 0)]
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        for d, h in P: q = rad(z + d) + .018 + h; v.append((math.cos(a) * q, YC + math.sin(a) * q, z + d))
    for i in range(n):
        for j in range(3): f.append((i * 4 + j, i * 4 + j + 1, (i + 1) * 4 + j + 1, (i + 1) * 4 + j))
    clean(mesh(v, f, m))
    for i in range(nr): a = math.radians(a0 + (a1 - a0) * (i + .5) / nr); q = rad(z) + .05; ball(riv, (math.cos(a) * q, YC + math.sin(a) * q, z), .024, 7, 5)
def arm(m, x, z, y, xi, r=.028): # Halter/Querlenker vom Rumpf zum Kotfluegel bzw. Rad
    for dz in (-.17, .17): tube(m, [(xi, y, z + dz * 1.7), (x, y + .02, z + dz * .4)], r, 7, 1)
def plate(c, ry=0): # Nummernschild mit Raute
    s = 1 if c[2] > 0 else -1; box('White', c, (.42, .17, .025), None, .02); x, y, z = c; z += s * .016; x0 = x
    mesh([(x - .13 * s, y - .055, z), (x - .13 * s + .04, y, z), (x - .13 * s, y + .055, z), (x - .13 * s - .04, y, z)], [(0, 1, 2, 3)], 'RautBlue', False); mesh([(x - .13 * s, y - .055, z), (x - .13 * s - .04, y, z), (x - .13 * s, y + .055, z), (x - .13 * s + .04, y, z)], [(0, 1, 2, 3)], 'RautBlue', False)
    for a, b in (((-.03, .045), (.05, .045)), ((.05, .045), (-.03, -.045)), ((-.03, -.045), (.05, -.045)), ((.1, .045), (.1, -.045)), ((.1, 0), (.16, .045)), ((.1, 0), (.16, -.045))): tube('Dark', [(x + (a[0] + (0 if s > 0 else .02)) * s, y + a[1], z), (x + (b[0] + (0 if s > 0 else .02)) * s, y + b[1], z)], .011, 5, 1)   # "ZK"
OBJ = {}
def finish(name):
    bpy.context.view_layer.update(); obs = [o for o in bpy.data.objects if o.type == 'MESH' and o.name not in OBJ]; dg = bpy.context.evaluated_depsgraph_get()
    for o in obs: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = name; OBJ[name] = o; print(name, len(o.data.polygons), 'Flaechen')
def schatten(rays=30, reach=.75, wheels=True):
    """R105: Umgebungsschatten als Vertexfarbe einbacken (Fugen, Radkaesten, Unterseite) - kostet im Spiel nichts."""
    from mathutils.bvhtree import BVHTree
    D = [Vector((math.cos(i * 2.39996) * math.sqrt(1 - ((i + .5) / rays) ** 2), math.sin(i * 2.39996) * math.sqrt(1 - ((i + .5) / rays) ** 2), (i + .5) / rays)) for i in range(rays)]
    for name, o in OBJ.items():
        me = o.data; v = [w.co.copy() for w in me.vertices]; f = [tuple(q.vertices) for q in me.polygons]
        if wheels and 'Schlitten' not in name: # Raeder als grobe Scheiben mitrechnen
            for x, y, z in ((-1, .42, 1), (1, .42, 1), (-1.05, .48, -.9), (1.05, .48, -.9)):
                b = len(v); v += [G((x + d, y + math.cos(a) * .4, z + math.sin(a) * .4)) for d in (-.15, .15) for a in [k * math.pi / 6 for k in range(12)]]; f += [tuple(range(b, b + 12)), tuple(range(b + 12, b + 24))] + [(b + k, b + (k + 1) % 12, b + 12 + (k + 1) % 12, b + 12 + k) for k in range(12)]
        b = len(v); v += [Vector((x, y, 0)) for x, y in ((-9, -9), (9, -9), (9, 9), (-9, 9))]; f.append((b, b + 1, b + 2, b + 3)); T = BVHTree.FromPolygons(v, f)
        at = me.color_attributes.new('Schatten', 'FLOAT_COLOR', 'POINT'); C = []
        for w in me.vertices:
            n = w.normal; t = n.orthogonal().normalized(); u = n.cross(t); q = w.co + n * .012; occ = 0
            for d in D: h = T.ray_cast(q, t * d.x + u * d.y + n * d.z, reach); occ += (1 - .7 * h[3] / reach) if h[0] is not None else 0
            k = max(.3, 1 - .95 * occ / rays) ** 1.15; C += [k ** .92, k, min(1, k * 1.0 + .025 * (1 - k)), 1]
        at.data.foreach_set('color', C); me.color_attributes.active_color = at; me.color_attributes.render_color_index = me.color_attributes.find('Schatten')
def lenkprobe(): # Lenkrad und Lenksaeule duerfen das Glas nicht beruehren (Nutzerhinweis R105)
    from mathutils.bvhtree import BVHTree
    for n, o in OBJ.items():
        i = o.data.materials.find('Glass'); F = [tuple(q.vertices) for q in o.data.polygons if q.material_index == i] if i >= 0 else []
        if not F: continue
        T = BVHTree.FromPolygons([w.co for w in o.data.vertices], F); P = [G(rot((math.cos(a) * .2, 0, math.sin(a) * .2), (1.05, 0, 0)) + Vector((0, 1.36, .32))) for a in [k * .2617 for k in range(24)]] + [G((0, 1.33 - k * .036, .36 + k * .0275)) for k in range(9)]
        d = min(T.find_nearest(q)[3] for q in P); print(n, 'Abstand Lenkung-Glas %.3f m' % d); assert d > .045, n
def export(fn):
    lenkprobe(); schatten(wheels='wheel' not in fn, reach=.75 if 'wheel' not in fn else .25)
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, fn), export_format='GLB', use_selection=True, export_apply=True, export_texcoords=False, export_yup=True, export_vertex_color='ACTIVE')

# ================================================================== Fass: vorn volles Fass als Haube, hinten offener Zuber - der Fahrer ist auch von hinten ganz zu sehen
reset(); mats(); Q = .7 * F; YC = 1.0; NS = 18; CUT = 1.24
rad = lambda z: .74 + .13 * (1 - (z / 2) ** 2); floor(1.3, 3.5)
for k in range(NS): # Dauben, jede einzeln gewoelbt
    a = 2 * math.pi * (k + .5) / NS; top = YC + math.sin(a) * .85 > CUT
    for z0, z1 in (((.62, 2.0),) if top else ((-1.92, 2.0),)):
        v = []; f = []; n = 14; q = 5
        for i in range(n + 1):
            z = z0 + (z1 - z0) * i / n
            for j in range(q): u = (j / (q - 1) - .5) * .965; b = a + u * 2 * math.pi / NS; r = rad(z) + .022 * (1 - (2 * u) ** 4); v.append((math.cos(b) * r, YC + math.sin(b) * r, z))
        for i in range(n):
            for j in range(q - 1): f.append((i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j))
        o = mesh(v, f, ('Wood', 'WoodL', 'Wood')[k % 3]); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .07; so.offset = -1
def hoop(m, z, r, a0=0, a1=360, dz=.05): # Fassreifen als flaches Band
    for d in (-dz, 0, dz): tube(m, [(math.cos(math.radians(a)) * (rad(z + d) + .03), YC + math.sin(math.radians(a)) * (rad(z + d) + .03), z + d) for a in [a0 + (a1 - a0) * i / 30 for i in range(31)]], r, 6, 1, a1 - a0 < 360)
arc = math.degrees(math.asin((CUT - .06 - YC) / .86))
for z in (1.72, .82): band('BodyPaint', z, nr=0); band('Brass', z, w=.018, th=.038)
for z in (-.45, -1.62): band('BodyPaint', z, 180 - arc, 360 + arc); band('Brass', z, 180 - arc, 360 + arc, w=.018, th=.038)
for s in (-1, 1):
    arm('Brass', s * .98, 1.0, .72, s * .72); arm('Brass', s * 1.02, -.9, .74, s * .74)
    tube('Brass', [(s * .9, 1.18, .5), (s * .985, 1.2, .3), (s * .985, 1.2, -.2), (s * .985, 1.2, -.95), (s * .9, 1.18, -1.15)], .022, 7, 3)   # Handlauf
    box('WoodL', (s * .98, .36, .05), (.26, .07, .95), None, .025); [box('Brass', (s * .98, .4, -.28 + k * .22), (.24, .012, .03), None, .004) for k in range(4)]   # Trittbrett
R0 = rad(1.93) - .05 # Boeden: vorn mit Rautenschild und Zapfhahn
lathe('WoodD', [(0, 0), (R0, 0), (R0, .05), (0, .05)], (0, YC, 1.86), 36, ro=(1.5708, 0, 0)); torus('WoodD', (0, YC, 1.97), R0 + .02, .045, (1.5708, 0, 0), 40, 8)
for k in range(-3, 4): h = math.sqrt(max(.01, (R0 - .03) ** 2 - (k * .2) ** 2)); box('WoodL' if k % 2 else 'Wood', (k * .2, YC, 1.92), (.185, h * 2, .03), None, .008)
lathe('White', [(0, 0), (.4, 0), (.4, .05), (0, .05)], (0, YC + .16, 1.9), 34, ro=(1.5708, 0, 0)); torus('Brass', (0, YC + .16, 1.95), .4, .035, (1.5708, 0, 0), 36, 8)
for i in range(-2, 3): # Rautenmuster
    for j in range(-2, 3):
        x, y = i * .17, j * .25
        if math.hypot(x, y) < .32: k = .8 if math.hypot(x, y) > .24 else 1; mesh([(x, YC + .16 + y - .125 * k, 1.957), (x + .085 * k, YC + .16 + y, 1.957), (x, YC + .16 + y + .125 * k, 1.957), (x - .085 * k, YC + .16 + y, 1.957)], [(0, 1, 2, 3)], 'RautBlue', False)
tube('Brass', [(0, .52, 1.9), (0, .52, 2.12), (0, .5, 2.24), (0, .38, 2.26)], [.075, .07, .065, .055], 12, 5); torus('Brass', (0, .52, 1.96), .1, .025, (1.5708, 0, 0), 18, 6); tube('Brass', [(0, .55, 2.12), (0, .74, 2.12)], .032, 8, 1); tube('WoodL', [(-.13, .76, 2.12), (.13, .76, 2.12)], .04, 9, 1)
for s in (-1, 1): # Laternen als Scheinwerfer
    ball('KartLight', (s * .5, .72, 1.97), (.12, .12, .08), 16, 10); torus('Brass', (s * .5, .72, 1.98), .13, .028, (1.5708, 0, 0), 22, 7)
    fender('BodyPaint', s * 1.02, 1.0, .6, .2, 18, 165, trim='Brass'); fender('BodyPaint', s * 1.1, -.9, .66, .25, 10, 165, trim='Brass')
lathe('WoodD', [(.2, 0), (.2, .06), (.12, .07), (0, .07)], (0, YC + rad(1.27) - .02, 1.27), 20)   # Spundloch mit Schaum
for x, z, r in ((0, 0, .13), (.12, .06, .1), (-.12, .05, .1), (.05, -.12, .1), (-.07, -.1, .09), (.0, .14, .09), (.2, -.05, .07), (-.2, -.04, .065)): ball('Schaum', (x, YC + rad(1.27) + .05, 1.27 + z), (r, r * .62, r), 12, 8)
# Zuberkante gepolstert, Rueckwand mit Brezn
e = [(math.cos(math.radians(180 - arc)) * (rad(z) - .03), CUT - .03, z) for z in (.6, .1, -.5, -1.2, -1.75)]; w = -e[-1][0]
tube('Seat', e + [(-w * .8, CUT - .02, -1.95), (-w * .4, CUT, -2.0), (0, CUT, -2.01), (w * .4, CUT, -2.0), (w * .8, CUT - .02, -1.95)] + [(-x, y, z) for x, y, z in reversed(e)], .07, 9, 4)
tube('Seat', [(math.cos(math.radians(a)) * (rad(.6) - .02), YC + math.sin(math.radians(a)) * (rad(.6) - .02), .61) for a in range(int(arc), 181 - int(arc), 6)], .06, 8, 1)
v = [(math.cos(math.radians(a)) * (rad(-1.9) - .02), YC + math.sin(math.radians(a)) * (rad(-1.9) - .02), -1.86) for a in [180 - arc + (180 + 2 * arc) * i / 28 for i in range(29)]]
o = mesh(v, [tuple(range(29))], 'WoodD', False); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .08; so.offset = 0
for k in range(-3, 4): x = k * .2; h = math.sqrt(max(.01, (rad(-1.9) - .05) ** 2 - x * x)); box('Wood' if k % 2 else 'WoodL', (x, (CUT - .06 + YC - h) / 2, -1.915), (.185, CUT - .06 - YC + h, .03), None, .008)
lathe('White', [(0, 0), (.34, 0), (.34, .04), (0, .04)], (0, .82, -1.93), 30, (1, 1), (-1.5708, 0, 0)); torus('Brass', (0, .82, -1.96), .34, .03, (1.5708, 0, 0), 30, 7); brezn((0, .84, -2.0), .44, back=-1); plate((0, .42, -1.96))
for s in (-1, 1): ball('TailLight', (s * .52, .98, -1.94), (.1, .1, .05), 14, 8); torus('Brass', (s * .52, .98, -1.95), .108, .022, (1.5708, 0, 0), 18, 6); exhaust(s * .46, .4, -1.8, .085, .34)
for z, y in ((-1.2, .93), (-1.63, .93)): # Ladung: zwei kleine Fassl
    lathe('WoodL', [(0, -.5), (.17, -.5), (.225, 0), (.17, .5), (0, .5)], (0, y, z), 18, ro=(0, 0, 1.5708))
    for x, rr in ((-.32, .2), (.32, .2)): torus('Brass', (x, y, z), rr, .022, (0, 0, 1.5708), 22, 6)
box('Dark', (0, .62, -.6), (1.3, .06, 2.4), None, .02); controls(fuss=(0, 1.12, .6)); finish('KB_Fass')

# ================================================================== Keil: flacher Renner mit Hutze, Seitenkaesten und grossem Fluegel
Q = .8 * F
h = Hull('BodyPaint', [(2.12, .34, .44, .3, 2.6), (1.95, .3, .52, .52, 2.8), (1.45, .28, .68, .62, 3), (.8, .28, .84, .68, 3.2), (.2, .28, .94, .8, 3.4), (-.5, .28, .98, .86, 3.6), (-1.2, .3, 1.0, .84, 3.4), (-1.75, .36, .92, .74, 3), (-2.0, .44, .8, .58, 2.6)], (-.3, .5, .82)); floor(1.4, 3.6)
cockpit(h, -.3, .5, .82, depth=.3); controls()
def strip(m, w, z0, z1, off=.012, x0=0): # Zierstreifen auf der Haube
    v = []; f = []; n = 22
    for i in range(n + 1):
        z = z0 + (z1 - z0) * i / n
        for u in (-1, 0, 1): v.append((x0 + u * w, h.top(x0 + u * w, z) + off, z))
    for i in range(n):
        for j in (0, 1): f.append((i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3))
    o = mesh(v, f, m); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .014
strip('White', .13, 2.02, .62); strip('Gold', .014, 2.0, .62, x0=.17); strip('Gold', .014, 2.0, .62, x0=-.17)
lathe('White', [(0, 0), (.21, 0), (.2, .03), (0, .035)], (0, h.top(0, 1.2) + .005, 1.2), 26, ro=(.17, 0, 0)); brezn_z = None
y0 = h.top(0, 1.2); mesh([(0, y0 + .075, 1.05), (.12, y0 + .045, 1.2), (0, y0 + .02, 1.36), (-.12, y0 + .045, 1.2)], [(0, 1, 2, 3)], 'RautBlue', False); mesh([(0, y0 + .075, 1.05), (-.12, y0 + .045, 1.2), (0, y0 + .02, 1.36), (.12, y0 + .045, 1.2)], [(0, 1, 2, 3)], 'RautBlue', False)
v = []; f = [] # Panorama-Windschott
for i in range(17):
    a = math.radians(20 + 140 * i / 16)
    for j in range(5): t = j / 4; v.append((math.cos(a) * (.56 - .1 * t), h.top(math.cos(a) * .52, .45) - .03 + t * .34 * math.sin(a) ** .5, -.28 + math.sin(a) * (1.13 - .20 * t)))
for i in range(16):
    for j in range(4): f.append((i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j))
o = mesh(v, f, 'Glass'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .025; tube('Rim', [v[i * 5 + 4] for i in range(17)], .018, 6, 1)
ball('BodyPaint', (0, 1.02, -1.32), (.3, .3, .6), 22, 14, fn=lambda x, y, z: (x, max(y, -.4), z)); ball('Dark', (0, 1.17, -.86), (.17, .1, .06), 14, 8); torus('Gold', (0, 1.17, -.85), .15, .02, (1.4, 0, 0), 20, 6, (1.15, .7)) # Hutze mit Ansaugoeffnung
for s in (-1, 1):
    ball('BodyPaint', (s * .8, .56, .05), (.24, .25, .72), 20, 12); ball('Dark', (s * .84, .6, .68), (.14, .15, .07), 14, 8); torus('Rim', (s * .84, .6, .7), .135, .018, (1.4, 0, 0), 20, 6) # Seitenkasten mit Lufteinlass
    for k in range(3): box('Dark', (s * .99, .62, -.28 + k * .16), (.06, .16, .05), (.5, 0, 0), .015)
    tube('KartLight', [(s * .28, .585, 1.9), (s * .42, .6, 1.8), (s * .53, .6, 1.62)], [.035, .045, .025], 8, 5); tube('Dark', [(s * .24, .55, 1.93), (s * .44, .56, 1.82), (s * .58, .56, 1.6)], .045, 7, 4)
    fender('BodyPaint', s * 1.0, 1.0, .59, .2, 20, 160, trim='White'); fender('BodyPaint', s * 1.08, -.9, .66, .26, 12, 162, trim='White')
    box('Carbon', (s * .52, 1.12, -1.8), (.05, .5, .26), (-.3, 0, 0), .015); box('BodyPaint', (s * 1.0, 1.42, -1.9), (.05, .34, .56), None, .05); box('White', (s * 1.03, 1.42, -1.9), (.012, .1, .4), None, .01)
    arm('Rim', s * 1.0, 1.0, .5, s * .5, .03); arm('Rim', s * 1.02, -.9, .54, s * .72, .032); arm('Rim', s * 1.0, 1.0, .36, s * .5, .024)
    tube('White', [(s * (.8 + .243 * math.sqrt(max(0, 1 - ((z - .05) / .72) ** 2 - .16))), .66, z) for z in [-.52 + i * .1 for i in range(12)]], .02, 6, 1)   # Streifen am Seitenkasten
    ball('BodyPaint', (s * .74, 1.1, .36), (.1, .07, .06), 14, 8); ball('Glass', (s * .74, 1.1, .32), (.08, .052, .03), 12, 6); tube('Rim', [(s * .56, .96, .34), (s * .7, 1.07, .36)], .018, 6, 1)   # Spiegel
    exhaust(s * .24, .6, -1.86, .09, .34); torus('Gold', (s * .24, .615, -2.17), .108, .016, (1.5, 0, 0), 18, 6); tube('TailLight', [(s * .2, .8, -1.95), (s * .45, .82, -1.86), (s * .62, .8, -1.7)], [.035, .045, .025], 8, 4)
    box('Carbon', (s * .62, .36, 2.02), (.62, .04, .34), (.06, 0, s * .06), .015); box('BodyPaint', (s * .95, .44, 2.0), (.05, .22, .44), None, .03) # Frontfluegel
o = box('Carbon', (0, 1.42, -1.9), (2.0, .055, .46), (.16, 0, 0), .025); box('BodyPaint', (0, 1.5, -2.08), (2.0, .045, .16), (.5, 0, 0), .02)
for k in range(-3, 4): box('Carbon', (k * .16, .42, -1.95), (.025, .18, .3), None, .008)
box('Gold', (0, .4, 2.17), (.26, .03, .05), None, .01); plate((0, .4, -2.12)); tube('TailLight', [(-.4, .73, -2.03), (0, .75, -2.05), (.4, .73, -2.03)], .03, 8, 4)
for s in (-1, 1): ball('TailLight', (s * 1.08, .66, -1.6), (.09, .1, .06), 14, 8); torus('Rim', (s * 1.08, .66, -1.6), .105, .02, (1.5, 0, 0), 18, 6)
for k in range(4): box('Dark', (0, h.top(0, -1.62 - k * .07) + .012, -1.6 - k * .075), (.5, .02, .035), None, .006)
finish('KB_Keil')

# ================================================================== Tourer: rundlicher Alpen-Roadster mit Kuehlergrill, Holzkante, Gepaecktraeger und Koffer
h = Hull('BodyPaint', [(1.92, .36, .9, .36, 2.6), (1.7, .32, .98, .46, 2.6), (1.1, .3, 1.02, .54, 2.7), (.45, .3, 1.04, .72, 3), (-.35, .3, 1.02, .84, 3.2), (-1.0, .3, 1.0, .82, 3), (-1.6, .34, .94, .7, 2.6), (-1.98, .44, .8, .48, 2.3)], (-.32, .56, .84)); floor(1.4, 3.5)
cockpit(h, -.32, .56, .84, depth=.32); controls(); strip('White', .16, 1.78, .5); strip('Gold', .012, 1.78, .5, x0=.2); strip('Gold', .012, 1.78, .5, x0=-.2)
lathe('Rim', [(0, 0), (.33, 0), (.35, .04), (.31, .08), (.3, .05), (0, .05)], (0, .66, 1.86), 30, (1, 1), (1.5708, 0, 0)); lathe('Dark', [(0, 0), (.3, 0), (.3, .02), (0, .02)], (0, .66, 1.905), 28, ro=(1.5708, 0, 0)) # Grill
for k in range(-4, 5): hh = math.sqrt(.285 ** 2 - (k * .06) ** 2); tube('Rim', [(k * .06, .66 - hh, 1.93), (k * .06, .66 + hh, 1.93)], .013, 6, 1)
ball('Gold', (0, 1.06, 1.76), (.05, .07, .08), 12, 8); tube('Gold', [(0, 1.1, 1.76), (0, 1.2, 1.7)], [.03, .012], 7, 2)
box('Rim', (0, .4, 2.05), (1.5, .1, .09), None, .045); box('Rim', (0, .42, -2.08), (1.4, .1, .09), None, .045)
for s in (-1, 1):
    lathe('Rim', [(0, -.2), (.06, -.18), (.15, -.05), (.175, .06), (.165, .09), (0, .09)], (s * .56, .84, 1.62), 24, ro=(1.5708, 0, 0)); ball('KartLight', (s * .56, .84, 1.7), (.145, .145, .06), 18, 10); tube('Rim', [(s * .56, .7, 1.58), (s * .52, .5, 1.5)], .03, 7, 1) # Kugelscheinwerfer
    fender('BodyPaint', s * 1.02, 1.0, .61, .22, 5, 178, .08, 'Rim'); fender('BodyPaint', s * 1.09, -.9, .68, .27, 2, 176, .09, 'Rim')
    box('WoodL', (s * .98, .4, .05), (.24, .07, 1.05), None, .03); [box('Rim', (s * .98, .44, -.3 + k * .18), (.2, .015, .03), None, .005) for k in range(5)] # Trittbrett
    P = [(s * h.S[0][3], .7, 1.85)]; tube('White', [(s * (cr([(q[3],) for q in h.S], t)[0] + .008), .7, h.S[0][0] + (h.S[-1][0] - h.S[0][0]) * t) for t in [.05 + .9 * i / 24 for i in range(25)]], .018, 6, 1)
    box('Rim', (s * .74, 1.12, .3), (.05, .05, .05), None, .02); ball('Rim', (s * .84, 1.2, .34), (.1, .08, .04), 14, 8)
    ball('TailLight', (s * 1.09, .66, -1.62), (.09, .1, .06), 14, 8); torus('Rim', (s * 1.09, .66, -1.62), .105, .02, (1.5, 0, 0), 18, 6); exhaust(s * .3, .42, -1.9, .065, .32)
    arm('Rim', s * 1.0, 1.0, .5, s * .48, .03); arm('Rim', s * 1.02, -.9, .52, s * .66, .03)
    W = lambda z: cr([(q[3],) for q in h.S], (h.S[0][0] - z) / (h.S[0][0] - h.S[-1][0]))[0] + .006
    tube('Dark', [(s * W(z), y, z) for z, y in ((.42, .95), (.4, .55), (.05, .46), (-.3, .48), (-.36, .92))], .009, 5, 2); tube('Rim', [(s * (W(-.2) + .02), .84, -.12), (s * (W(-.2) + .02), .84, -.28)], .022, 7, 1)   # Tuerfuge, Griff
    for z in (1.45, .72): tube('Brez', [(s * (cr([(q[3],) for q in h.S], (h.S[0][0] - z) / (h.S[0][0] - h.S[-1][0]))[0] * math.sin(a)), h.top(cr([(q[3],) for q in h.S], (h.S[0][0] - z) / (h.S[0][0] - h.S[-1][0]))[0] * math.sin(a), z) + .012, z) for a in (0, .35, .7, 1.0, 1.25)], .022, 6, 2)   # Haubenriemen
v = []; f = [] # Windschutzscheibe mit Chromrahmen
for i in range(15):
    a = math.radians(25 + 130 * i / 14)
    for j in range(5): t = j / 4; v.append((math.cos(a) * .66, 1.0 + t * .45, .30 + math.sin(a) * .56 - t * .15))
for i in range(14):
    for j in range(4): f.append((i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j))
o = mesh(v, f, 'Glass'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .022; tube('Rim', [v[0]] + [v[i * 5 + 4] for i in range(15)] + [v[70]], .026, 7, 2)
for x in (-.36, -.12, .12, .36): tube('Rim', [(x, .98, -1.2), (x, 1.02, -1.75)], .018, 6, 1) # Gepaecktraeger, Lederkoffer, aufgerollte Decke
for z in (-1.22, -1.74): tube('Rim', [(-.42, 1.0, z), (.42, 1.0, z)], .02, 6, 1)
box('Seat', (0, 1.16, -1.46), (.74, .26, .42), None, .05); [box('Brez', (x, 1.16, -1.46), (.07, .28, .44), None, .02) for x in (-.2, .2)]; [ball('Gold', (x, 1.17, -1.7), (.035, .035, .02), 10, 6) for x in (-.2, .2)]
tube('Seat', [(-.1, 1.17, -1.69), (-.08, 1.12, -1.75), (.08, 1.12, -1.75), (.1, 1.17, -1.69)], .02, 6, 3); tube('RautBlue', [(-.33, 1.36, -1.46), (.33, 1.36, -1.46)], .1, 14, 1); [torus('White', (x, 1.36, -1.46), .1, .016, (0, 0, 1.5708), 18, 6) for x in (-.24, 0, .24)]
torus('Tire', (0, .8, -2.0), .29, .085, (1.32, 0, 0), 30, 9); torus('White', (0, .805, -2.075), .285, .018, (1.32, 0, 0), 30, 6); lathe('Rim', [(0, 0), (.21, 0), (.2, .05), (.1, .08), (0, .085)], (0, .8, -2.0), 24, ro=(-1.82, 0, 0)); ball('Gold', (0, .825, -2.095), (.05, .05, .03), 12, 7)   # Ersatzrad
for x in (-.13, .13): tube('Seat', [(x, 1.1, -1.9), (x, .98, -2.09), (x, .62, -2.11), (x, .5, -1.98)], .026, 7, 3)
plate((.0, .42, -2.14)); plate((0, .4, 2.1))
finish('KB_Tourer')

# ================================================================== Schlitten: geschwungene Wanne auf Kufen, Geschenkesack, Laterne, Schellen (faehrt ohne Raeder)
mat('Rot', (.62, .015, .02), .5); mat('Gruen', (.02, .26, .09), .5); mat('Sack', (.34, .20, .09), .85); mat('Lila', (.28, .08, .5), .5)
Q = .8 * F; n = 30
side = lambda t: cr([(2.0, 1.32), (1.72, .92), (1.2, .74), (.55, .78), (-.1, .92), (-.8, 1.08), (-1.4, 1.3), (-1.92, 1.72)], t)      # Oberkante (z, y)
for s in (-1, 1): # Seitenwand mit Goldkante
    v = []; f = []
    for i in range(n + 1):
        z, y = side(i / n); w = .5 + .28 * math.sin(math.pi * min(1, i / n * 1.05)) ** .6; yb = .5 + .32 * max(0, i / n - .8) / .2 * .6 + .5 * max(0, .12 - i / n) / .12
        for j in range(7): u = j / 6; v.append((s * (w - .1 * (1 - u) ** 2 + .05 * math.sin(u * math.pi)), yb + (y - yb) * u, z))
    for i in range(n):
        for j in range(6): f.append((i * 7 + j, i * 7 + j + 1, (i + 1) * 7 + j + 1, (i + 1) * 7 + j))
    o = mesh(v, f, 'BodyPaint'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .07; so.offset = 0
    tube('Gold', [v[i * 7 + 6] for i in range(0, n + 1)], .042, 8, 1); tube('White', [(s * (abs(v[i * 7 + 3][0]) + .045), v[i * 7 + 3][1] + .1, v[i * 7 + 3][2]) for i in range(3, n - 2)], .02, 6, 1)
    tube('Gold', [(s * .55, 1.32, 1.98), (s * .56, 1.52, 2.1), (s * .56, 1.62, 1.95), (s * .56, 1.52, 1.84), (s * .56, 1.45, 1.93)], [.05, .05, .045, .035, .02], 8, 5); tube('Gold', [(s * .56, 1.72, -1.9), (s * .57, 1.9, -2.08), (s * .57, 1.8, -2.26), (s * .57, 1.68, -2.16)], [.05, .045, .04, .02], 8, 5)
    # Kufe mit hochgezogener Spitze
    tube('Gold', [(s * .86, .1, -2.0), (s * .88, .06, -1.2), (s * .88, .06, .4), (s * .88, .09, 1.4), (s * .88, .3, 2.05), (s * .88, .72, 2.32), (s * .88, 1.0, 2.12), (s * .88, .92, 1.92), (s * .88, .8, 2.0)], [.06, .07, .07, .07, .065, .055, .05, .04, .022], 9, 6)
    for z in (-1.35, -.35, .75): tube('Gold', [(s * .88, .08, z), (s * .82, .3, z - .05), (s * .62, .52, z)], [.042, .038, .042], 8, 4)
    for k in range(5): ball('Gold', (s * (.795 - .02 * abs(k - 2)), .66 + .035 * k, .5 - k * .42), .07, 12, 8); tube('Dark', [(s * .86, .63 + .035 * k, .5 - k * .42), (s * .86, .6 + .035 * k, .5 - k * .42)], .014, 5, 1)   # Schellen
    ball('KartLight', (s * .62, 1.02, 1.74), (.09, .13, .09), 12, 9); [torus('Gold', (s * .62, y, 1.74), .085, .018, None, 16, 5) for y in (.9, 1.14)]; lathe('Gold', [(.09, 0), (.02, .09), (0, .1)], (s * .62, 1.15, 1.74), 12); tube('Gold', [(s * .52, 1.0, 1.72), (s * .56, .92, 1.74)], .02, 6, 1)
    ball('TailLight', (s * .5, .82, -1.86), (.09, .1, .05), 14, 8); torus('Gold', (s * .5, .82, -1.86), .105, .02, (1.4, 0, 0), 18, 6)
Hull('BodyPaint', [(1.98, .82, 1.16, .5, 3), (1.6, .48, .8, .56, 3), (.9, .42, .62, .66, 4), (0, .42, .58, .72, 4), (-1.0, .42, .6, .74, 4), (-1.7, .46, .66, .7, 4)], n=16, seg=24)   # Boden und Bug
v = []; f = [] # Rueckwand, nach hinten geschwungen
for i in range(9):
    t = i / 8; y = .6 + 1.12 * t; z = -1.62 - .32 * t ** 1.6
    for j in range(9): u = j / 8 * 2 - 1; v.append((u * (.7 - .12 * t), y + .16 * (1 - u * u) * t, z))
for i in range(8):
    for j in range(8): f.append((i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j))
o = mesh(v, f, 'BodyPaint'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .07; so.offset = 0; tube('Gold', [v[72 + j] for j in range(9)], .042, 8, 2)
torus('Gold', (0, 1.14, -1.84), .24, .026, (1.33, 0, 0), 28, 7); [tube('White', [Vector((0, 1.14, -1.86)) - rot((0, .2, 0), (.24, 0, a)), Vector((0, 1.14, -1.86)) + rot((0, .2, 0), (.24, 0, a))], .02, 6, 1) for a in (0, 1.047, 2.094)]   # Schneeflocke
# Sack und Pakete hinter dem Sitz
ball('Sack', (-.18, 1.08, -1.32), (.4, .44, .33), 20, 14, fn=lambda x, y, z: (x * (1 - .3 * max(0, y)), y, z)); tube('Gold', [(-.3, 1.44, -1.3), (-.16, 1.47, -1.2), (-.02, 1.44, -1.3), (-.16, 1.45, -1.42), (-.3, 1.44, -1.3)], .025, 6, 4); ball('Sack', (-.16, 1.56, -1.3), (.17, .11, .15), 12, 7)
def gift(c, s, a, b, r=0):
    box(a, c, s, (0, r, 0), .02); y = c[1] + s[1] / 2; box(b, c, (s[0] * 1.02, s[1] * 1.02, .07), (0, r, 0), .005); box(b, c, (.07, s[1] * 1.02, s[2] * 1.02), (0, r, 0), .005)
    for q in (-1, 1): torus(b, (c[0] + q * .06, y + .06, c[2]), .055, .02, (1.57, 0, q * .5), 12, 5)
gift((.36, .84, -1.36), (.36, .34, .36), 'Gruen', 'Gold', .2); gift((.32, 1.13, -1.33), (.28, .22, .28), 'White', 'Rot', -.3); gift((-.42, 1.5, -1.36), (.2, .18, .2), 'Lila', 'White', .4)
plate((0, .68, -1.75)); Z = 0; controls(fuss=(0, .72, .72)); finish('KB_Schlitten')

# ================================================================== Limo: kantige Sportlimousine ohne Dach, eigenes Gesicht (durchgehendes Leuchtband, Rautengitter)
Q = .8 * F; mat('Raute', (.9, .92, .95), .3, .6)
h = Hull('BodyPaint', [(2.04, .36, .72, .8, 6), (1.8, .3, .84, .86, 6), (1.1, .29, .9, .88, 7), (.55, .29, .95, .89, 7), (-.3, .29, .99, .9, 7), (-1.1, .3, 1.01, .9, 7), (-1.75, .33, 1.0, .87, 6), (-2.02, .4, .88, .82, 6)], (-.34, .62, .86)); floor(1.5, 3.6); cockpit(h, -.34, .62, .86, depth=.32); controls()
box('Dark', (0, .6, 2.03), (1.5, .24, .06), None, .02) # Rautengitter
for k in range(-6, 7): tube('Raute', [(k * .11 - .06, .49, 2.065), (k * .11 + .06, .71, 2.065)], .009, 5, 1); tube('Raute', [(k * .11 + .06, .49, 2.065), (k * .11 - .06, .71, 2.065)], .009, 5, 1)
tube('KartLight', [(-.84, .765, 1.84), (-.72, .775, 2.0), (0, .785, 2.04), (.72, .775, 2.0), (.84, .765, 1.84)], .034, 8, 5); box('Gold', (0, .6, 2.08), (.2, .2, .03), (0, 0, .7854), .02); box('RautBlue', (0, .6, 2.092), (.12, .12, .03), (0, 0, .7854), .01)
box('Carbon', (0, .34, 2.08), (1.72, .05, .3), (.05, 0, 0), .02); box('Carbon', (0, .42, -2.05), (1.6, .16, .14), None, .03)
for x in (-.36, .36): strip('White', .055, 1.9, .6, x0=x)
for z in (1.2, 1.36): box('Dark', (0, h.top(0, z) + .008, z), (.42, .02, .07), None, .008) # Haubenschlitze
for s in (-1, 1):
    W = lambda z: cr([(q[3],) for q in h.S], (h.S[0][0] - z) / (h.S[0][0] - h.S[-1][0]))[0] + .004
    fender('BodyPaint', s * 1.0, 1.0, .58, .2, 14, 166, .02, 'Dark'); fender('BodyPaint', s * 1.07, -.9, .65, .26, 10, 170, .02, 'Dark')
    box('Dark', (s * .97, .33, .05), (.16, .1, 1.0), None, .03); box('BodyPaint', (s * .93, .62, .05), (.07, .1, .95), None, .03) # Schweller, Sicke
    tube('Dark', [(s * W(.4), .94, .44), (s * W(.4), .42, .42), (s * W(-.3), .4, -.28), (s * W(-.4), .96, -.36)], .009, 5, 3); box('Rim', (s * (W(-.1) + .012), .82, -.18), (.03, .035, .18), None, .012)
    tube('BodyPaint', [(s * .68, .95, .90), (s * .6, 1.34, .63)], .034, 8, 1); box('BodyPaint', (s * .92, 1.06, .42), (.2, .12, .1), None, .04); box('Glass', (s * .92, 1.06, .365), (.15, .08, .02), None, .01)
    for k in range(3): box('TailLight', (s * (.42 + k * .15), .78, -2.02), (.12, .1, .05), (0, 0, 0), .015)
    exhaust(s * .52, .42, -1.92, .075, .3); box('Carbon', (s * .62, 1.14, -1.78), (.05, .3, .2), (-.2, 0, 0), .012)
v = []; f = []
for i in range(9):
    u = i / 8 * 2 - 1
    for j in range(4): t = j / 3; v.append((u * (.68 - .08 * t), (.94 if t == 0 else 1.0) + .34 * t, .92 + .05 * (1 - u * u) - .28 * t))
for i in range(8):
    for j in range(3): f.append((i * 4 + j, i * 4 + j + 1, (i + 1) * 4 + j + 1, (i + 1) * 4 + j))
o = mesh(v, f, 'Glass'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .022; tube('BodyPaint', [v[i * 4 + 3] for i in range(9)], .034, 8, 1)
box('BodyPaint', (0, 1.31, -1.84), (1.72, .05, .34), (.14, 0, 0), .025); box('Dark', (0, 1.35, -2.0), (1.72, .03, .06), (.5, 0, 0), .01); plate((0, .6, -2.05))
finish('KB_Limo')

# ================================================================== Haferlschuh (R105): ein Trachtenschuh als Kart - Ledersohle mit Rahmennaht, Fransenlasche, Seitenschnuerung, Strickbund ums Cockpit
Q = .8 * F; mat('Strick', (.86, .82, .70), .95); mat('Naht', (.95, .86, .62), .7)
SEC = [(2.12, .46, .70, .30, 2.3), (1.95, .40, .93, .56, 2.5), (1.55, .38, 1.04, .72, 2.6), (1.05, .38, 1.0, .70, 2.7), (.55, .38, 1.06, .66, 2.9), (0, .38, 1.14, .72, 3), (-.6, .38, 1.2, .76, 3), (-1.2, .38, 1.25, .72, 3), (-1.7, .39, 1.23, .62, 2.8), (-1.98, .44, 1.14, .42, 2.4)]
h = Hull('BodyPaint', SEC, (-.35, .55, .85)); cockpit(h, -.35, .55, .85, rim='Strick', depth=.42); controls()
W = lambda z: cr([(q[3],) for q in SEC], (SEC[0][0] - z) / (SEC[0][0] - SEC[-1][0]))[0]
def sole(m, y0, y1, out): # Sohle folgt dem Schuhumriss
    Hull(m, [(2.24 if i == 0 else -2.1 if i == len(SEC) - 1 else z, y0, y1, w + out, 6) for i, (z, a, b, w, e) in enumerate(SEC)], n=26, seg=22)
sole('Brez', .335, .43, .085); sole('Dark', .25, .345, .10); [box('Dark', (0, .235, z), (1.15, .07, .15), None, .015) for z in [1.7 - k * .3 for k in range(8)]]; box('Dark', (0, .25, -1.62), (1.28, .2, .78), None, .05); box('Brez', (0, .36, -1.62), (1.34, .07, .84), None, .03)
for s in (-1, 1):
    for i in range(27): z = 2.0 - i * .146; tube('Naht', [(s * (W(z) + .05), .437, z), (s * (W(z - .08) + .05), .437, z - .08)], .014, 4, 1) # Rahmennaht
    fender('BodyPaint', s * 1.02, 1.0, .6, .21, 14, 166, .07, 'Naht'); fender('BodyPaint', s * 1.09, -.9, .67, .26, 8, 168, .08, 'Naht'); arm('Brass', s * 1.0, 1.0, .52, s * .6, .03); arm('Brass', s * 1.02, -.9, .54, s * .66, .032)
    lathe('Brass', [(0, -.17), (.05, -.16), (.14, -.04), (.165, .06), (.155, .09), (0, .09)], (s * .5, 1.12, 1.66), 22, ro=(1.5708, 0, 0)); ball('KartLight', (s * .5, 1.12, 1.74), (.135, .135, .055), 16, 10); tube('Brass', [(s * .5, 1.0, 1.62), (s * .47, .86, 1.6)], .035, 7, 1)
    ball('TailLight', (s * .47, .82, -1.86), (.095, .1, .06), 14, 8); torus('Brass', (s * .47, .82, -1.87), .108, .02, (1.5, 0, 0), 18, 6); exhaust(s * .34, .5, -1.94, .075, .32)
    # Seitenschnuerung: Oesen, Kreuzschnuere, Schleife
    X = lambda y, z: s * (W(z) * max(.05, 1 - abs((y - .78) / .42) ** 3) ** (1 / 3) + .03)
    Z = [.52, .34, .16, -.02]
    for i, z in enumerate(Z):
        for y in (.92 + i * .015, .70): torus('Brass', (X(y, z), y, z), .036, .014, (0, 0, 1.5708), 12, 5)
        if i: a = Z[i - 1]; tube('Naht', [(X(.92, a), .92 + i * .015, a), (X(.81, (a + z) / 2) + s * .03, .81, (a + z) / 2), (X(.70, z), .70, z)], .017, 5, 3); tube('Naht', [(X(.70, a), .70, a), (X(.81, (a + z) / 2) + s * .015, .81, (a + z) / 2), (X(.92, z), .92 + i * .015, z)], .017, 5, 3)
    x = X(.95, .6) + s * .03
    for q in (-1, 1): tube('Naht', [(x, .97, .60), (x + s * .05, 1.05, .60 + q * .14), (x + s * .05, .98, .60 + q * .22), (x, .95, .60 + q * .05)], .02, 5, 3); tube('Naht', [(x, .96, .6), (x + s * .03, .84, .6 + q * .09)], .016, 5, 2)
    tube('Naht', [(s * W(z) * .985 + s * .012, .60 + .5 * max(0, (-z - 1.0)) * .9, z) for z in [-1.0 - .1 * k for k in range(9)]], .013, 4, 1)
N = 26 # Zehenkappe mit Lochmuster
for off in (0, .07): tube('Naht', [(math.cos(a) * (W(1.34 + off + .16 * math.sin(a)) - .02) * 1.0, h.top(math.cos(a) * W(1.34 + off + .16 * math.sin(a)) * .97, 1.34 + off + .16 * math.sin(a)) + .012, 1.34 + off + .16 * math.sin(a)) for a in [.25 + 2.64 * k / 22 for k in range(23)]], .012, 4, 1)
for k in range(9): a = .7 + 1.74 * k / 8; z = 1.62 + .10 * math.sin(a); x = math.cos(a) * .46; ball('Dark', (x, h.top(x, z) + .004, z), (.024, .012, .024), 7, 4)
v = []; f = [] # Fransenlasche mit Raute
for i in range(9):
    t = i / 8; z = .62 + .62 * t; w = .30 + .06 * math.sin(t * 3)
    for j in range(7): u = j / 6 * 2 - 1; v.append((u * w, h.top(u * w, z) + .05 + .10 * (1 - t) ** 2 - .02 * u * u, z))
for i in range(8):
    for j in range(6): f.append((i * 7 + j, i * 7 + j + 1, (i + 1) * 7 + j + 1, (i + 1) * 7 + j))
o = mesh(v, f, 'Seat'); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .03
for k in range(11): u = k / 10 * 2 - 1; x = u * .31; tube('Seat', [(x, h.top(x, 1.24) + .045, 1.22), (x * 1.06, h.top(x * 1.06, 1.38) + .03, 1.38), (x * 1.1, h.top(x * 1.1, 1.48) + .012, 1.48)], [.026, .024, .014], 5, 2)
y0 = h.top(0, .95) + .115; box('Brass', (0, y0, .95), (.17, .03, .17), (.02, .7854, 0), .015); box('RautBlue', (0, y0 + .018, .95), (.105, .02, .105), (.02, .7854, 0), .005)
P = [(math.cos(a) * .575, h.top(math.cos(a) * .56, -.35 + math.sin(a) * .87) + .03, -.35 + math.sin(a) * .87) for a in [2 * math.pi * k / 30 for k in range(31)]] # Strickbund in drei Wuelsten
for d, r, m in ((-.05, .075, 'Strick'), (.055, .068, 'RautBlue'), (.155, .072, 'Strick')): tube(m, [(x * (1.0 - .02 * d), y + d, z) for x, y, z in P], r, 8, 1, False)
for k in range(30): x, y, z = P[k]; ball('Strick', (x * 1.10, y + .155, -.35 + (z + .35) * 1.07), (.034, .06, .034), 6, 4)
for k in range(6): a = k * 1.047; ball('White', (.30 + math.cos(a) * .075, h.top(.3, -1.45) + .03, -1.45 + math.sin(a) * .075), (.055, .016, .055), 7, 4)
ball('Gold', (.30, h.top(.3, -1.45) + .045, -1.45), (.038, .025, .038), 9, 5); tube('Seat', [(-.09, 1.06, -2.0), (-.1, 1.34, -2.08), (.1, 1.34, -2.08), (.09, 1.06, -2.0)], .03, 6, 4); plate((0, .60, -2.06)); finish('KB_Schuh'); export('kartbodies.glb')

# ================================================================== Rad: runder Reifen mit Profil, Weisswandring, Felge mit sechs Speichen (Achse x, aussen = -x wie bisher)
reset(); mats(); OBJ.clear(); Q = .5 * F
lathe('Tire', [(.25, 0), (.27, -.17), (.36, -.185), (.41, -.15), (.43, -.07), (.43, .07), (.41, .15), (.36, .185), (.27, .17), (.25, 0)], (0, 0, 0), 40, ro=(0, 0, 1.5708))
NT = 16 if F > .8 else 0
for k in range(NT):
    a = 2 * math.pi * k / NT
    for s in (-1, 1): b = a + s * .1; box('Tire', (s * .085, math.cos(b) * .43, math.sin(b) * .43), (.13, .04, .07), (b, 0, 0), .0).modifiers.clear()
for s in (-1,): torus('White', (s * .176, 0, 0), .325, .021, (0, 0, 1.5708), 36, 6)
lathe('Dark', [(.0, -.035), (.245, -.035), (.245, .05), (.0, .05)], (0, 0, 0), 28, ro=(0, 0, 1.5708)); lathe('Rim', [(.238, -.04), (.262, -.17), (.29, -.186), (.29, .18), (.262, .17), (.238, .06)], (0, 0, 0), 32, ro=(0, 0, 1.5708)); torus('Gold', (-.172, 0, 0), .272, .011, (0, 0, 1.5708), 32, 5)
for s in (-1,):
    for k in range(6):
        a = 2 * math.pi * k / 6; d = Vector((0, math.cos(a), math.sin(a))); tube('Rim', [d * .05 + Vector((s * .13, 0, 0)), d * .16 + Vector((s * .125, 0, 0)), d * .255 + Vector((s * .15, 0, 0))], [.055, .042, .052], 7, 2)
    ball('Gold', (s * .15, 0, 0), (.055, .08, .08), 16, 9)
finish('Rad'); export('kartwheel.glb')
