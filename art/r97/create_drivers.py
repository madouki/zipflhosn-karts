"""Zipflhosn Karts R97: Sepp, Vroni, Lebi und Finster neu modelliert (vorher R56: kleine Koepfe, Stabglieder, starre Gesichter).
Grosse Koepfe, grosse Augen mit Iris und Glanz, richtige Haende, Kleidung mit Schichten - auch von hinten erkennbar, denn
im Rennen sieht man die Figur fast nur von dort. Spielkoordinaten: y oben, +z vorn, Ursprung auf der Sitzflaeche, Lenkrad ~(0,.35,.6).
Material "CapPaint" faerbt das Spiel in der Kartfarbe. Aufruf: python3 art/r97/create_drivers.py [Zielordner]  (pip install bpy)"""
import bpy, math, sys, os
from mathutils import Vector, Matrix
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets'
G = lambda v: Vector((v[0], -v[2], v[1]))            # Spiel (y oben) -> Blender (z oben); der glTF-Export dreht zurueck
S = {}; Q = float(sys.argv[2]) if len(sys.argv) > 2 else .78   # Q = Rundungsaufwand (0.78 normal, 0.5 fuer assets/lo)
q_ = lambda n, lo=5: max(lo, int(round(n * Q)))
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); S.clear()
def mat(n, c, r=.6, m=0., e=None, es=0):
    x = bpy.data.materials.new(n); x.use_nodes = True; b = x.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m
    if e: b.inputs['Emission Color'].default_value = (*e, 1); b.inputs['Emission Strength'].default_value = es
    S[n] = x
PD = [None]                                          # Koerperteil fuer Mimik/Gestik (mimik.mjs): 0 Rumpf, 1 Kopf, 2/3 Brauen, 4 Mund, 5/6 Augen, 7/8 Arme (links = x<0); None = nach Hoehe
def pd(k): PD[0] = k
def obj(me, m, smooth=True):
    o = bpy.data.objects.new('p', me); o['pid'] = -1 if PD[0] is None else PD[0]; bpy.context.scene.collection.objects.link(o); me.materials.clear(); me.materials.append(S[m])
    for f in me.polygons: f.use_smooth = smooth
    return o
def mesh(v, f, m, smooth=True):
    seen = set(); f = [q for q in f if frozenset(q) not in seen and not seen.add(frozenset(q))]   # keine doppelten Flaechen (Material ist beidseitig): sonst flackern sie gegeneinander
    me = bpy.data.meshes.new('m'); me.from_pydata([G(p) for p in v], [], f); me.update(); return obj(me, m, smooth)
def rot(p, r):
    if not r: return Vector(p)
    return Matrix.Rotation(r[2], 3, 'Z') @ Matrix.Rotation(r[1], 3, 'Y') @ Matrix.Rotation(r[0], 3, 'X') @ Vector(p)
def ball(m, c, r, seg=18, ring=12, ro=None, fn=None):
    seg = q_(seg); ring = q_(ring, 4); r = (r, r, r) if isinstance(r, (int, float)) else r; v = []; f = []
    for i in range(ring + 1):
        a = math.pi * i / ring
        for j in range(seg):
            b = 2 * math.pi * j / seg; p = (math.sin(a) * math.cos(b), math.cos(a), math.sin(a) * math.sin(b)); q = fn(*p) if fn else p
            v.append(rot((q[0] * r[0], q[1] * r[1], q[2] * r[2]), ro) + Vector(c))
    for i in range(ring):
        for j in range(seg):
            a, b, c2, d = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j
            f.append((a, b, c2, d))
    return clean(mesh(v, f, m))
def clean(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def lathe(m, prof, c=(0, 0, 0), seg=24, sc=(1, 1), ro=None, fn=None, smooth=True):
    """Drehkoerper: prof = [(radius, y)...]; fn(winkel, radius, y) verformt."""
    seg = q_(seg, 8) if fn is None or seg < 40 else seg; v = []; f = []
    for r, y in prof:
        for j in range(seg):
            b = 2 * math.pi * j / seg; rr, yy = fn(b, r, y) if fn else (r, y); v.append(rot((rr * math.cos(b) * sc[0], yy, rr * math.sin(b) * sc[1]), ro) + Vector(c))
    for i in range(len(prof) - 1):
        for j in range(seg): f.append((i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j))
    f.append(tuple(range(seg))); f.append(tuple((len(prof) - 1) * seg + j for j in range(seg)))
    return clean(mesh(v, f, m, smooth))
def tube(m, pts, r, seg=10, sub=5, cap=True):
    """Schlauch durch Punkte (Catmull-Rom), r = Zahl oder Liste je Punkt."""
    seg = q_(seg, 4); sub = max(1, q_(sub, 1)); P = [Vector(p) for p in pts]; R = r if isinstance(r, (list, tuple)) else [r] * len(P); Q = []; W = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(sub):
            t = k / sub; Q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)); W.append(R[i] + (R[i + 1] - R[i]) * t)
    Q.append(P[-1]); W.append(R[-1]); v = []; f = []; up = Vector((.13, 1, .21)).normalized()
    if cap: 
        d0 = (Q[0] - Q[1]).normalized(); d1 = (Q[-1] - Q[-2]).normalized(); Q = [Q[0] + d0 * W[0] * .8, Q[0] + d0 * W[0] * .5] + Q + [Q[-1] + d1 * W[-1] * .5, Q[-1] + d1 * W[-1] * .8]; W = [W[0] * .35, W[0] * .8] + W + [W[-1] * .8, W[-1] * .35]
    for i, q in enumerate(Q):
        t = (Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]).normalized(); x = t.cross(up).normalized(); y = x.cross(t)
        for j in range(seg): a = 2 * math.pi * j / seg; v.append(q + (x * math.cos(a) + y * math.sin(a)) * W[i])
    for i in range(len(Q) - 1):
        for j in range(seg): f.append((i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j))
    f.append(tuple(range(seg))); f.append(tuple((len(Q) - 1) * seg + j for j in range(seg))); return clean(mesh(v, f, m))
def torus(m, c, R, r, ro=None, seg=22, s2=7, sc=(1, 1)):
    seg = q_(seg, 8); s2 = q_(s2, 4); v = []; f = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(s2): b = 2 * math.pi * j / s2; q = R + r * math.cos(b); v.append(rot((q * math.cos(a) * sc[0], r * math.sin(b), q * math.sin(a) * sc[1]), ro) + Vector(c))
    for i in range(seg):
        for j in range(s2): f.append((i * s2 + j, i * s2 + (j + 1) % s2, (i + 1) % seg * s2 + (j + 1) % s2, (i + 1) % seg * s2 + j))
    return clean(mesh(v, f, m))
def box(m, c, s, ro=None, bev=.02):
    x, y, z = (q / 2 for q in s); v = [rot((a * x, b * y, d * z), ro) + Vector(c) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]
    o = clean(mesh(v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m)); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 2; return o
def schatten_figur(o, rays=26, reach=.42): # R106: Umgebungsschatten als Vertexfarbe (Halsfalten, unter Hut und Armen); bewegliche Gesichtsteile bleiben hell
    from mathutils.bvhtree import BVHTree
    me = o.data; T = BVHTree.FromPolygons([w.co for w in me.vertices], [tuple(q.vertices) for q in me.polygons]); pid = me.attributes['_PID'].data; C = []
    D = [Vector((math.cos(i * 2.39996) * math.sqrt(1 - ((i + .5) / rays) ** 2), math.sin(i * 2.39996) * math.sqrt(1 - ((i + .5) / rays) ** 2), (i + .5) / rays)) for i in range(rays)]
    for i, w in enumerate(me.vertices):
        n = w.normal; t = n.orthogonal().normalized(); u = n.cross(t); q = w.co + n * .014; occ = 0
        for d in D: h = T.ray_cast(q, t * d.x + u * d.y + n * d.z, reach); occ += (1 - .75 * h[3] / reach) if h[0] is not None else 0
        f = .35 if 1.5 < pid[i].value < 6.5 else .85; k = max(.42, 1 - f * occ / rays); C += [k ** .8, k, k ** 1.02, 1]   # Rotanteil bleibt waermer: Haut wirkt durchblutet statt grau
    at = me.color_attributes.new('Schatten', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', C); me.color_attributes.active_color = at; me.color_attributes.render_color_index = me.color_attributes.find('Schatten')
def save(name, cut=.9):
    bpy.context.view_layer.update(); obs = [o for o in bpy.data.objects if o.type == 'MESH']; dg = bpy.context.evaluated_depsgraph_get()
    for o in obs: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    for o in obs:
        k = o['pid']; n = len(o.data.vertices)
        if k < 0: k = 1 if sum(v.co.z for v in o.data.vertices) / max(1, n) > cut else 0
        o.data.attributes.new('_PID', 'FLOAT', 'POINT').data.foreach_set('value', [float(k)] * n)
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = name
    ao = name not in ('Penguin',)
    if ao: schatten_figur(o)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'driver.glb' if name == 'Xaverl' else f'driver_{name.lower()}.glb'), export_format='GLB', use_selection=True, export_apply=True, export_texcoords=False, export_attributes=True, export_yup=True, export_vertex_color='ACTIVE' if ao else 'NONE')
    print(name, len(o.data.polygons), 'Flaechen', len(o.data.materials), 'Materialien')
def base():
    mat('Skin', (.95, .60, .43), .55); mat('Cheek', (.95, .30, .27), .65); mat('Eye', (.012, .012, .02), .12); mat('White', (.97, .97, .96), .3); mat('Dark', (.10, .035, .03), .5)
    mat('CapPaint', (.85, .06, .04), .42); mat('Gold', (1, .62, .14), .28, .9); mat('Lip', (.72, .13, .13), .5)

HY = 1.24; HR = .47                                   # Kopfmitte und -radius: rund ein Viertel groesser als zuvor
def head(skin='Skin', iris='IrisB', smile=.5, lash=False, brow='Hair', by=0, bang=0):
    """Kopf mit Backen, Augen (Weiss, Iris, Pupille, zwei Glanzlichter), Brauen, Nase, offenem Lachen, Ohren."""
    def shape(x, y, z):
        k = 1 + .10 * math.exp(-((y + .38) / .32) ** 2) * (.4 + .6 * abs(x)) - .06 * max(0, y) ** 2
        return x * k, y * .96, z * (.97 + .03 * max(0, z))
    ball(skin, (0, HY, 0), HR, 28, 20, fn=shape)
    for s in (-1, 1):
        ex, ey, ez = s * .168, HY + .045, .385
        pd(5 if s < 0 else 6); ball('White', (ex, ey, ez), (.115, .142, .066), 16, 12, (0, s * .36, 0)); ball(iris, (ex - s * .012, ey - .006, ez + .038), (.074, .096, .042), 14, 10, (0, s * .3, 0))
        ball('Eye', (ex - s * .016, ey - .004, ez + .058), (.046, .064, .032), 12, 8, (0, s * .28, 0)); ball('White', (ex - s * .016 + .026, ey + .038, ez + .083), (.022, .026, .013), 8, 6); ball('White', (ex - s * .016 - .02, ey - .036, ez + .083), (.011, .013, .008), 6, 5)
        pd(2 if s < 0 else 3); tube(brow, [(s * .27, ey + .165 + by - bang * .05, .345), (s * .175, ey + .2 + by, .405), (s * .08, ey + .175 + by - bang * .0 + (-.07 if bang else 0), .43)], [.018, .03, .022], 7, 4)
        pd(1); ball('Cheek', (s * .285, HY - .115, .335), (.075, .05, .028), 12, 8, (0, s * .7, 0))
        ball(skin, (s * .475, HY - .01, -.01), (.06, .105, .085), 12, 9); ball('Cheek', (s * .505, HY - .015, .015), (.03, .055, .045), 8, 6)
        if lash:
            pd(5 if s < 0 else 6)
            for k in (-1, 0, 1): tube('Eye', [(ex + s * (.06 + .035 * (k + 1)), ey + .1 - .035 * (k + 1), ez + .02 - .015 * (k + 1)), (ex + s * (.1 + .045 * (k + 1)), ey + .15 - .045 * (k + 1), ez + .012 - .02 * (k + 1))], [.012, .004], 5, 2)
    pd(1); ball(skin, (0, HY - .06, .475), (.07, .06, .065), 14, 10)
    if smile: # offenes Lachen: dunkle Mundhoehle, Zahnreihe, Zunge
        w = .15 * smile * 2
        def mouth(x, y, z): return x, (y if y < 0 else y * .18), z
        pd(4); ball('Dark', (0, HY - .165, .418), (w, .115 * smile * 2, .05), 16, 10, (.16, 0, 0), mouth); ball('White', (0, HY - .168, .44), (w * .8, .032, .034), 12, 6, (.16, 0, 0), mouth); ball('Lip', (0, HY - .165 - .075 * smile * 2, .428), (w * .5, .035, .034), 10, 6)
    pd(None)
def hand(m, c, s): # Faust am Lenkrad mit Daumen und vier Knoecheln
    ball(m, c, (.105, .095, .11), 14, 10); ball(m, (c[0] - s * .07, c[1] + .06, c[2] - .01), (.04, .065, .045), 8, 6, (0, 0, s * .5))
    for k in range(4): ball(m, (c[0] + s * .06, c[1] + .055 - k * .036, c[2] + .065), (.038, .026, .038), 8, 5)
def arms(sleeve, skin='Skin', r=.115, glove=None, cuff=None):
    for s in (-1, 1):
        pd(7 if s < 0 else 8); tube(sleeve, [(s * .3, .72, -.02), (s * .43, .62, .1), (s * .4, .5, .3)], [r * 1.15, r * 1.08, r * .92], 12, 5); tube(skin, [(s * .4, .5, .29), (s * .33, .46, .43), (s * .24, .45, .54)], [.078, .074, .068], 10, 4); hand(glove or skin, (s * .21, .45, .6), s)
        if cuff: torus(cuff, (s * .4, .5, .3), .088, .03, (1.1, s * .5, 0), 14, 6)
    pd(None)
def legs(up, low, shoe, sole='Sole', r=.165, knee=None):
    for s in (-1, 1):
        tube(up, [(s * .17, .1, -.02), (s * .21, .15, .3), (s * .22, .1, .53)], [r, r * 1.02, r * .86], 12, 5); tube(low, [(s * .22, .08, .55), (s * .225, -.15, .62), (s * .225, -.4, .64)], [.11, .125, .09], 12, 5)
        if knee: torus(knee, (s * .22, .07, .55), .125, .035, (.35, 0, 0), 16, 6)
        ball(shoe, (s * .225, -.5, .74), (.125, .105, .215), 16, 10, None, lambda x, y, z: (x, max(y, -.62), z)); box(sole, (s * .225, -.562, .745), (.19, .045, .35), None, .02); ball(shoe, (s * .225, -.42, .64), (.105, .1, .11), 12, 8)
        for k in (0, 1): tube('White', [(s * .225 - .06, -.41 - k * .035, .8 + k * .05), (s * .225 + .06, -.4 - k * .035, .8 + k * .05)], .011, 5, 2)

# ------------------------------------------------------------------ Sepp
reset(); base(); mat('IrisB', (.05, .24, .62), .25); mat('Hair', (.33, .13, .04), .7); mat('Leather', (.27, .11, .035), .68); mat('Sole', (.06, .03, .02), .8); mat('Shirt', (.95, .94, .9), .65); mat('Check', (.70, .07, .07), .65); mat('Felt', (.07, .19, .08), .9); mat('FeltD', (.035, .1, .045), .9); mat('Sock', (.86, .82, .70), .85); mat('Stitch', (.93, .68, .28), .6)
lathe('Shirt', [(.0, .0), (.33, .02), (.4, .18), (.415, .38), (.385, .6), (.3, .76), (.17, .83), (.0, .84)], seg=26, sc=(1, .88)); lathe('Leather', [(.0, -.06), (.35, -.05), (.425, .1), (.432, .32), (.428, .35), (.0, .35)], seg=26, sc=(1, .9))
torus('Stitch', (0, .335, 0), .432, .012, None, 28, 5, (1, .9))
for s in (-1, 1):
    tube('Leather', [(s * .23, .34, .35), (s * .21, .58, .335), (s * .19, .77, .16), (s * .15, .79, -.1), (s * .09, .58, -.33), (s * .19, .34, -.35)], .036, 7, 5); ball('Gold', (s * .23, .37, .385), (.032, .032, .018), 10, 6)
    tube('Shirt', [(s * .02, .79, .22), (s * .13, .8, .2), (s * .2, .85, .03)], [.045, .06, .04], 7, 4); tube('Check', [(s * .02, .75, .27), (s * .1, .73, .3), (s * .13, .66, .325)], [.045, .055, .02], 7, 4)
box('Leather', (0, .56, .345), (.4, .105, .035), (-.08, 0, 0), .02); box('Leather', (0, .5, -.34), (.26, .08, .04), None, .02); box('Leather', (0, .2, .385), (.26, .2, .03), (.06, 0, 0), .02)
for k in range(6): a = k * math.pi / 3; ball('White', (math.cos(a) * .038, .56 + math.sin(a) * .038, .37), (.028, .02, .012), 8, 5, (0, 0, a))
ball('Stitch', (0, .56, .378), (.018, .018, .012), 8, 5); ball('Check', (0, .74, .3), .05, 10, 8)
arms('Shirt', cuff='Check'); legs('Leather', 'Sock', 'Leather', knee='Stitch'); head(brow='Hair')
for s in (-1, 1): tube('Hair', [(s * .02, HY - .115, .5), (s * .12, HY - .15, .475), (s * .23, HY - .115, .42), (s * .285, HY - .035, .4)], [.05, .06, .038, .012], 9, 5); tube('Hair', [(s * .45, HY + .16, .1), (s * .47, HY + .02, .1), (s * .45, HY - .11, .12)], [.06, .05, .015], 8, 4)
ball('Hair', (0, HY + .07, -.07), (.5, .46, .455), 24, 14, (-.25, 0, 0), lambda x, y, z: (x, max(y, -.42), z if z < .55 else .55))
T = (-.12, 0, .07); hc = (0, HY + .27, -.02)
lathe('Felt', [(.0, .02), (.44, .02), (.64, .045), (.66, .065), (.64, .085), (.43, .07), (.0, .07)], hc, 30, ro=T, fn=lambda a, r, y: (r, y + (.075 * abs(math.cos(a)) ** 3 if r > .5 else 0))); lathe('Felt', [(.4, .04), (.385, .2), (.34, .36), (.27, .42), (.13, .385), (.0, .37)], hc, 26, ro=T); lathe('CapPaint', [(.405, .055), (.42, .06), (.41, .145), (.395, .15)], hc, 26, ro=T); tube('FeltD', [rot((x, .4 - .012, z), T) + Vector(hc) for x, z in ((0, -.2), (0, 0), (0, .2))], .02, 6, 3)
ga = rot((.36, .14, -.12), T) + Vector(hc)
for k in range(9): a = (k - 4) * .13; tube('Hair' if k % 2 else 'Sock', [ga, ga + Vector((.03 + math.sin(a) * .14, .22, -.05 + math.sin(a) * .1)), ga + Vector((.06 + math.sin(a) * .3, .4 - abs(a) * .12, -.1 + math.sin(a) * .16))], [.016, .03, .006], 6, 3)
ball('Gold', ga, (.055, .06, .055), 12, 8); save('Sepp')

# ------------------------------------------------------------------ Vroni
reset(); base(); mat('IrisB', (.05, .38, .16), .25); mat('Hair', (.93, .55, .13), .55); mat('HairD', (.70, .35, .06), .6); mat('Blouse', (.97, .96, .94), .6); mat('Skirt', (.05, .16, .42), .75); mat('Hem', (.96, .82, .32), .6); mat('Apron', (.95, .62, .72), .65); mat('Sole', (.3, .03, .04), .7); mat('Shoe', (.62, .04, .06), .35); mat('Sock', (.97, .96, .94), .8); mat('Leaf', (.12, .4, .1), .7)
lathe('Blouse', [(.0, .5), (.33, .5), (.31, .66), (.26, .78), (.0, .79)], seg=24, sc=(1, .86)); lathe('CapPaint', [(.0, .2), (.3, .22), (.31, .34), (.345, .5), (.35, .64), (.325, .68), (.0, .66)], seg=24, sc=(1, .88))
lathe('Skirt', [(.0, .3), (.31, .3), (.42, .22), (.56, .06), (.66, -.12), (.67, -.15), (.6, -.14), (.0, .02)], (0, 0, .1), 40, (1, 1.02), None, lambda a, r, y: (r * (1 + (.045 * math.sin(a * 10) if r > .4 else 0)), y)); torus('Hem', (0, -.09, .1), .655, .018, None, 40, 5, (1, 1.02))
# Schuerze als gewoelbte Bahn vorn
v = []; f = []; n = 9; q = 7
for i in range(q):
    t = i / (q - 1); r = .325 + .36 * t ** .8; y = .3 - .4 * t ** 1.25
    for j in range(n): a = math.pi / 2 + (j / (n - 1) - .5) * 1.25; v.append((math.cos(a) * (r + .012), y, .1 * min(1, t * 2) + math.sin(a) * (r + .012)))
for i in range(q - 1):
    for j in range(n - 1): f.append((i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j))
ap = mesh(v, f, 'Apron'); so = ap.modifiers.new('s', 'SOLIDIFY'); so.thickness = .03; so.offset = 0
torus('Apron', (0, .3, 0), .315, .028, None, 26, 6, (1, .9))
for s in (-1, 1): ball('Apron', (s * .1, .33, -.315), (.1, .06, .045), 12, 8, (0, 0, s * .35)); tube('Apron', [(s * .03, .3, -.33), (s * .09, .12, -.42), (s * .13, -.02, -.54)], [.03, .042, .05], 7, 4); ball('Blouse', (s * .345, .73, 0), (.17, .15, .165), 16, 11); torus('Blouse', (s * .43, .615, .08), .105, .032, (.7, 0, s * .6), 16, 6)
ball('Apron', (0, .32, -.33), .05, 10, 7)
for k in range(3):
    y = .34 + k * .11
    for s in (-1, 1): ball('Gold', (s * .085, y, .29 + k * .012), (.02, .02, .014), 8, 5)
    tube('Gold', [(-.085, y, .3 + k * .012), (0, y + .05, .312 + k * .012), (.085, y, .3 + k * .012)], .008, 5, 3)
for s in (-1, 1):
    pd(7 if s < 0 else 8); tube('Skin', [(s * .42, .63, .07), (s * .42, .5, .28), (s * .24, .45, .54)], [.08, .078, .068], 10, 5); hand('Skin', (s * .21, .45, .6), s)
    pd(None); tube('Sock', [(s * .19, .02, .5), (s * .2, -.18, .62), (s * .2, -.4, .64)], [.1, .115, .085], 12, 5); torus('Blouse', (s * .2, -.32, .635), .1, .025, None, 14, 5); ball('Shoe', (s * .2, -.5, .73), (.11, .095, .19), 16, 10); box('Sole', (s * .2, -.56, .73), (.165, .04, .3), None, .018); tube('Shoe', [(s * .2 - .09, -.45, .68), (s * .2, -.395, .72), (s * .2 + .09, -.45, .68)], .02, 6, 4)
torus('Blouse', (0, .72, .03), .225, .035, (.25, 0, 0), 24, 6, (1, .9)); torus('Shoe', (0, .79, .02), .165, .016, (.1, 0, 0), 20, 5); ball('Gold', (0, .755, .185), (.035, .04, .02), 10, 7)
head(lash=True, brow='HairD', smile=.46)
ball('Hair', (0, HY + .085, -.075), (.505, .465, .46), 28, 16, (-.3, 0, 0), lambda x, y, z: (x, max(y, -.45), z if z < .62 else .62))
pd(1)
for s in (-1, 1): # Pony und Zoepfe
    tube('Hair', [(s * .02, HY + .42, .27), (s * .2, HY + .33, .39), (s * .37, HY + .16, .31), (s * .44, HY - .04, .19)], [.075, .1, .085, .03], 10, 6)
    P = [(s * .42, HY - .1, -.12), (s * .52, HY - .28, -.1), (s * .54, HY - .46, -.02), (s * .52, HY - .62, .06)]
    for k in range(7):
        t = k / 6 * 3; i = min(2, int(t)); u = t - i; c = Vector(P[i]).lerp(Vector(P[i + 1]), u); ball('Hair' if k % 2 else 'HairD', c + Vector(((-1) ** k * .022, 0, 0)), (.092 - k * .004, .078, .085 - k * .004), 12, 8, (0, 0, s * .4 * (-1) ** k))
    torus('CapPaint', (s * .52, HY - .66, .07), .05, .024, None, 12, 6); ball('Hair', (s * .52, HY - .75, .08), (.055, .09, .055), 10, 8)
for k in range(16): a = 2 * math.pi * k / 16; ball('Hair' if k % 2 else 'HairD', rot((math.cos(a) * .37, .36 + (.018 if k % 2 else -.018), math.sin(a) * .36), (-.2, 0, 0)) + Vector((0, HY, -.02)), (.092, .072, .082), 12, 8, (0, -a, .5))
for k, (a, m) in enumerate(((1.0, 'White'), (1.5, 'CapPaint'), (2.0, 'White'))): # Blumenkranz vorn
    c = rot((math.cos(a) * .4, .44, math.sin(a) * .4), (-.2, 0, 0)) + Vector((0, HY, -.02))
    for j in range(6): b = j * math.pi / 3; ball(m, c + Vector((math.cos(b) * .045, math.sin(b) * .045, .02)), (.034, .034, .02), 8, 5)
    ball('Hem', c + Vector((0, 0, .04)), .026, 8, 6); ball('Leaf', c + Vector((.07, -.03, -.01)), (.05, .022, .02), 8, 5, (0, 0, -.5))
pd(None); save('Vroni')

# ------------------------------------------------------------------ Lebi
reset(); base(); mat('Ginger', (.42, .15, .035), .72); mat('GingerD', (.25, .075, .02), .8); mat('Icing', (.98, .95, .92), .35); mat('Pink', (.98, .22, .48), .35); mat('Blue', (.12, .48, .95), .35); mat('Yel', (1, .72, .1), .35); mat('IrisB', (.20, .07, .03), .25)
def heart(t, s): x = 16 * math.sin(t) ** 3; y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t); return x / 17 * s, y / 17 * s
pd(1); CY = 1.0; HS = .8; n = 56
def slab(m, s, prof): # Herz mit gewoelbten Flaechen und rundem Rand: prof = [(Skalierung, z)]
    v = []; f = []
    for k, z in prof:
        for i in range(n): x, y = heart(2 * math.pi * i / n, s * k); v.append((x, CY + y - .02 * (1 - k), z))
    for a in range(len(prof) - 1):
        for i in range(n): f.append((a * n + i, a * n + (i + 1) % n, (a + 1) * n + (i + 1) % n, (a + 1) * n + i))
    f += [tuple(range(n)), tuple((len(prof) - 1) * n + i for i in range(n))]; return clean(mesh(v, f, m))
slab('Ginger', HS, [(.3, -.2), (.7, -.185), (.92, -.14), (1, -.05), (1, .05), (.92, .14), (.7, .185), (.3, .2)])
for sd in (1, -1): # Zuckerguss-Girlande vorn und hinten
    for i in range(34): t = 2 * math.pi * (i + .5) / 34; x, y = heart(t, HS * .86); ball('Icing', (x, CY + y, sd * (.165)), (.052, .052, .034), 9, 6)
    P = [heart(2 * math.pi * i / 40, HS * .74) for i in range(41)]; tube('Pink', [(x, CY + y, sd * .183) for x, y in P], .016, 6, 1, False)
for i, (x, y) in enumerate(((-.36, .3), (.36, .3), (-.22, -.33), (.22, -.33), (0, -.56))): ball(('Blue', 'Yel', 'Yel', 'Blue', 'Pink')[i], (x, CY + y, -.2), (.055, .055, .03), 10, 7)
for s in (-1, 1): # Herzerl auf der Rueckseite
    tube('Icing', [(0, CY + .1, -.215), (s * .1, CY + .2, -.21), (s * .19, CY + .1, -.21), (s * .1, CY - .06, -.215), (0, CY - .16, -.215)], .028, 7, 5)
for s in (-1, 1):
    ex, ey, ez = s * .2, CY + .13, .19
    pd(5 if s < 0 else 6); ball('White', (ex, ey, ez), (.13, .16, .06), 16, 12); ball('IrisB', (ex - s * .02, ey - .005, ez + .036), (.08, .1, .04), 14, 10); ball('Eye', (ex - s * .024, ey - .003, ez + .054), (.05, .068, .032), 12, 8); ball('White', (ex - s * .024 + .028, ey + .04, ez + .08), (.024, .028, .014), 8, 6); ball('White', (ex - s * .024 - .02, ey - .035, ez + .08), (.012, .014, .008), 6, 5)
    pd(2 if s < 0 else 3); tube('Icing', [(s * .33, ey + .19, .2), (s * .21, ey + .235, .21), (s * .1, ey + .205, .215)], [.016, .026, .02], 7, 4); pd(1); ball('Pink', (s * .4, CY - .05, .175), (.08, .06, .03), 12, 8)
    pd(7 if s < 0 else 8); tube('Ginger', [(s * .62, CY - .06, 0), (s * .62, .66, .2), (s * .42, .5, .42), (s * .25, .45, .54)], [.09, .1, .09, .075], 12, 5); torus('Icing', (s * .34, .475, .485), .088, .026, (1.2, s * .8, 0), 14, 6); hand('Icing', (s * .21, .45, .6), s)
    pd(0); tube('Ginger', [(s * .17, .24, .02), (s * .21, .2, .3), (s * .22, .06, .53), (s * .22, -.2, .63), (s * .22, -.42, .65)], [.1, .115, .11, .105, .09], 12, 5); torus('Icing', (s * .22, -.3, .64), .108, .024, None, 14, 6); ball('Icing', (s * .22, -.5, .73), (.12, .1, .2), 14, 10); ball('Pink', (s * .22, -.45, .86), .036, 8, 6)
def mouth(x, y, z): return x, (y if y < 0 else y * .18), z
pd(4); ball('Dark', (0, CY - .1, .195), (.15, .13, .035), 16, 10, None, mouth); ball('Icing', (0, CY - .104, .215), (.12, .034, .026), 12, 6, None, mouth); ball('Pink', (0, CY - .19, .205), (.075, .04, .026), 10, 6)
pd(1); tube('CapPaint', [(-.3, CY + .58, -.02), (-.2, CY + .8, -.04), (0, CY + .9, -.05), (.2, CY + .8, -.04), (.3, CY + .58, -.02)], .03, 8, 6)
for s in (-1, 1): ball('CapPaint', (s * .12, CY + .55, .06), (.13, .085, .05), 12, 8, (0, 0, s * .4)); tube('CapPaint', [(s * .03, CY + .52, .1), (s * .09, CY + .4, .2), (s * .13, CY + .33, .21)], [.03, .04, .02], 7, 4)
ball('CapPaint', (0, CY + .54, .08), .055, 10, 8); pd(None); save('Lebi')

# ------------------------------------------------------------------ Braumeister Finster
reset(); base(); mat('Pale', (.72, .52, .46), .55); mat('Black', (.022, .02, .032), .5); mat('BlackH', (.05, .045, .07), .75); mat('Cape', (.035, .02, .05), .75); mat('CapeIn', (.42, .015, .03), .6); mat('Silver', (.75, .78, .84), .25, .95); mat('Hair', (.03, .025, .03), .6); mat('Grey', (.45, .44, .48), .7); mat('Sole', (.01, .01, .012), .8); mat('IrisB', (1, .10, .03), .3, 0, (1, .09, .02), 3.); mat('Glow', (1, .45, .08), .3, 0, (1, .36, .05), 2.6)
lathe('Black', [(.0, -.05), (.36, -.03), (.42, .14), (.425, .4), (.39, .62), (.28, .78), (.0, .84)], seg=26, sc=(1, .86)); lathe('CapPaint', [(.418, .3), (.436, .31), (.436, .39), (.42, .4)], seg=26, sc=(1, .88)); box('Silver', (0, .35, .385), (.13, .11, .03), None, .02)
for s in (-1, 1):
    tube('BlackH', [(s * .06, .3, .37), (s * .09, .58, .36), (s * .17, .76, .23)], [.03, .05, .06], 7, 5)
    for k in range(3): ball('Silver', (s * .055, .46 + k * .11, .365 - k * .025), (.026, .026, .016), 8, 5)
v = []; f = []; a0 = math.pi * 1.02; n = 25; q = 9 # Umhang: weiter Fall mit Falten, innen rot
for i in range(q):
    t = i / (q - 1)
    for j in range(n):
        u = j / (n - 1) - .5; a = -math.pi / 2 + u * 2.7; r = .4 + .3 * t + .05 * math.sin(u * 26) * t; v.append((math.cos(a) * r, .82 - .92 * t - (.05 * (j % 2) if i == q - 1 else 0), math.sin(a) * r * .8 - .05 - .08 * t))
for i in range(q - 1):
    for j in range(n - 1): f.append((i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j))
for m, k in (('Cape', 1.0), ('CapeIn', .955)):
    o = mesh([(x * k, y, (z + .05) * k - .05) for x, y, z in v], f, m); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .018; so.offset = 0
pd(0); v = []; f = [] # hochgestellter Kragen
for i in range(4):
    t = i / 3
    for j in range(17): u = j / 16 - .5; a = -math.pi / 2 + u * 4.1; r = .3 + .2 * t; v.append((math.cos(a) * r, .76 + .3 * t * (1 - .25 * math.cos(u * 6.28)), math.sin(a) * r * .9 - .02))
for i in range(3):
    for j in range(16): f.append((i * 17 + j, i * 17 + j + 1, (i + 1) * 17 + j + 1, (i + 1) * 17 + j))
for m, k in (('Cape', 1.03), ('CapeIn', .98)): o = mesh([(x * k, y, z * k) for x, y, z in v], f, m); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .018; so.offset = 0
pd(None); arms('Black', 'Black', glove='BlackH', cuff='Silver'); legs('Black', 'Black', 'BlackH'); head('Pale', smile=0, brow='Hair', by=-.035, bang=1)
for s in (-1, 1):
    tube('Hair', [(s * .01, HY - .13, .5), (s * .14, HY - .155, .47), (s * .27, HY - .1, .41), (s * .33, HY + .03, .4), (s * .27, HY + .07, .42)], [.04, .05, .034, .02, .008], 9, 5) # gezwirbelter Schnauzer
    tube('Grey', [(s * .45, HY + .17, .08), (s * .475, HY + .02, .08), (s * .45, HY - .13, .11)], [.06, .055, .02], 8, 4)
tube('Hair', [(0, HY - .29, .4), (0, HY - .42, .43), (0, HY - .56, .5)], [.11, .08, .012], 10, 5); pd(4); tube('Lip', [(-.09, HY - .215, .435), (0, HY - .235, .45), (.12, HY - .195, .425)], .014, 6, 4); ball('White', (.075, HY - .222, .44), (.018, .024, .01), 6, 5)
pd(None); ball('Hair', (0, HY + .07, -.07), (.5, .46, .455), 24, 14, (-.25, 0, 0), lambda x, y, z: (x, max(y, -.45), z if z < .5 else .5))
hc = (0, HY + .27, -.02); T = (-.06, 0, -.08)
lathe('Black', [(.0, .0), (.44, .0), (.68, .03), (.7, .055), (.68, .08), (.44, .06), (.0, .06)], hc, 32, ro=T, fn=lambda a, r, y: (r, y + (.1 * abs(math.cos(a)) ** 3 if r > .5 else 0))); lathe('Black', [(.395, .03), (.37, .16), (.375, .42), (.41, .6), (.405, .635), (.0, .63)], hc, 28, ro=T); lathe('CapPaint', [(.4, .05), (.415, .06), (.392, .165), (.375, .17)], hc, 28, ro=T); box('Silver', rot((0, .11, .4), T) + Vector(hc), (.13, .11, .03), T, .02)
c = (.5, .2, .02) # gluehender Masskrug am Guertel
lathe('Silver', [(.0, -.14), (.12, -.14), (.125, -.11), (.11, -.1), (.0, -.1)], c, 16); lathe('Glow', [(.0, -.1), (.105, -.1), (.105, .1), (.0, .1)], c, 16); lathe('White', [(.0, .1), (.115, .1), (.12, .14), (.08, .185), (.0, .19)], c, 14); torus('Silver', (.64, .2, .02), .075, .02, (math.pi / 2, 0, 0), 14, 6)
for k in range(6): a = k * math.pi / 3; box('Silver', (c[0] + math.cos(a) * .112, .2, c[2] + math.sin(a) * .112), (.02, .22, .02), None, .005)
save('Finster')

# ------------------------------------------------------------------ Pinguin (eigener Entwurf fuer den Linux-Fan: Terminal-Plakette statt Logo)
reset(); base(); mat('IrisB', (.10, .42, .78), .25); mat('Navy', (.035, .055, .115), .42); mat('NavyL', (.075, .115, .215), .45); mat('Belly', (.96, .96, .93), .55); mat('BeakO', (1, .47, .05), .4); mat('BeakD', (.86, .30, .03), .5); mat('Glas', (.35, .80, .95), .08); mat('Term', (.02, .05, .05), .3); mat('Green', (.12, .95, .42), .4)
pd(0)
lathe('Navy', [(.0, -.09), (.25, -.08), (.42, .04), (.485, .22), (.46, .44), (.38, .63), (.27, .77), (.0, .82)], seg=28, sc=(1, .92))
ball('Belly', (0, .27, .12), (.385, .43, .36), 24, 16)                                   # Bauch waechst aus dem Frack
box('Term', (0, .37, .462), (.27, .18, .05), (-.2, 0, 0), .03); torus('Gold', (0, .37, .455), .165, .012, (1.37, 0, 0), 22, 5, (1, .68))
tube('Green', [(-.085, .41, .49), (-.03, .375, .497), (-.085, .34, .503)], .013, 6, 1); tube('Green', [(.005, .335, .505), (.08, .335, .505)], .013, 6, 1)   # >_
for s in (-1, 1): # Schwanzfedern und Schwimmfuesse
    tube('Navy', [(s * .05, .06, -.38), (s * .1, .03, -.58), (s * .15, .1, -.72)], [.12, .09, .025], 9, 4)
    tube('BeakO', [(s * .2, .02, .3), (s * .22, -.02, .5), (s * .225, -.22, .6), (s * .225, -.4, .64)], [.12, .115, .09, .08], 10, 5)
    ball('BeakO', (s * .225, -.5, .7), (.13, .07, .17), 16, 8)
    for k in (-1, 0, 1): tube('BeakO', [(s * .225 + k * .04, -.5, .74), (s * .225 + k * .115, -.52, .93)], [.07, .045], 8, 3); ball('BeakD', (s * .225 + k * .12, -.525, .97), (.026, .022, .035), 8, 5)
torus('CapPaint', (0, .77, .02), .29, .085, (.1, 0, 0), 28, 9, (1, .95)); torus('White', (0, .775, .02), .325, .024, (.1, 0, 0), 28, 5, (1, .95))   # Schal
ball('CapPaint', (.12, .74, -.28), (.1, .085, .08), 12, 8)
for d, y in ((.0, 0), (.13, -.1)):
    tube('CapPaint', [(.12 + d * .5, .74 + y * .3, -.31), (.2 + d, .74 + y, -.5), (.17 + d, .64 + y, -.68), (.28 + d, .68 + y, -.86)], [.055, .085, .09, .07], 8, 5)
    tube('White', [(.265 + d, .655 + y, -.82), (.3 + d, .69 + y, -.89)], [.075, .075], 8, 2)
for s in (-1, 1): # Fluegel: flach auslaufend, Spitze am Lenkrad
    pd(7 if s < 0 else 8)
    tube('Navy', [(s * .37, .66, -.02), (s * .53, .56, .1), (s * .47, .47, .33), (s * .29, .45, .54)], [.115, .135, .115, .085], 12, 5)
    tube('NavyL', [(s * .5, .665, .02), (s * .6, .56, .13), (s * .52, .5, .34)], [.03, .045, .03], 7, 4)
    ball('Navy', (s * .23, .45, .6), (.11, .085, .11), 14, 9); ball('Belly', (s * .23, .4, .6), (.085, .05, .085), 12, 7)
    for k in range(3): ball('Navy', (s * (.15 + k * .05), .5 - k * .005, .69 - k * .01), (.035, .05, .06), 8, 6)
pd(1); PY = 1.2                                                                           # Kopf
ball('Navy', (0, PY, 0), (.49, .465, .46), 30, 20, fn=lambda x, y, z: (x * (1 + .07 * math.exp(-((y + .4) / .35) ** 2)), y, z))
for s in (-1, 1): ball('Belly', (s * .165, PY + .045, .2), (.245, .285, .275), 20, 14, (0, s * .3, 0))    # Herzgesicht
ball('Belly', (0, PY - .16, .16), (.33, .235, .31), 20, 12)
for s in (-1, 1):
    ex, ey, ez = s * .16, PY + .05, .432
    pd(5 if s < 0 else 6); ball('White', (ex, ey, ez), (.112, .145, .06), 16, 12, (0, s * .3, 0)); ball('IrisB', (ex - s * .014, ey - .008, ez + .036), (.074, .1, .042), 14, 10, (0, s * .26, 0)); ball('Eye', (ex - s * .018, ey - .006, ez + .056), (.049, .072, .032), 12, 8, (0, s * .24, 0))
    ball('White', (ex - s * .018 + .026, ey + .042, ez + .083), (.023, .028, .013), 8, 6); ball('White', (ex - s * .018 - .02, ey - .035, ez + .083), (.012, .014, .008), 7, 5); torus('Navy', (ex, ey, ez - .012), .128, .013, (1.57, 0, s * -.3), 22, 5, (.9, 1.16))
    pd(2 if s < 0 else 3); tube('Navy', [(s * .25, ey + .185, .405), (s * .165, ey + .225, .44), (s * .075, ey + .195, .46)], [.017, .03, .02], 7, 4)
    pd(1); ball('Cheek', (s * .3, PY - .12, .38), (.07, .046, .03), 12, 8, (0, s * .7, 0))
# Schnabel: Oberteil am Kopf, Rachen und Unterschnabel gehen als Mund auf
pd(1); lathe('BeakO', [(.0, .25), (.045, .22), (.105, .1), (.14, .0), (.0, -.01)], (0, PY - .075, .43), 18, (1.25, .52), (1.45, 0, 0)); ball('BeakD', (.05, PY - .04, .5), (.013, .009, .012), 6, 4); ball('BeakD', (-.05, PY - .04, .5), (.013, .009, .012), 6, 4)
pd(4); ball('Dark', (0, PY - .125, .455), (.125, .055, .1), 14, 8); ball('Lip', (0, PY - .14, .5), (.07, .03, .075), 10, 6); ball('BeakD', (0, PY - .168, .475), (.115, .032, .13), 14, 7)
pd(1); T = (-.34, 0, 0) # Fliegerbrille auf der Stirn, Band in Kartfarbe
torus('CapPaint', (0, PY + .2, -.01), .455, .04, (-.3, 0, 0), 32, 6, (1, .95))
for s in (-1, 1): c = (s * .15, PY + .37, .315); torus('Gold', c, .115, .03, (1.0, 0, s * -.28), 22, 7, (1.1, .9)); ball('Glas', c, (.112, .098, .04), 16, 8, (-.57, s * .3, 0)); ball('White', (c[0] - .035, c[1] + .052, c[2] + .035), (.03, .014, .012), 7, 5, (0, 0, .5))
tube('Gold', [(-.045, PY + .375, .34), (.045, PY + .375, .34)], .02, 7, 2)
for k, (x, h) in enumerate(((-.05, .2), (.02, .27), (.09, .19))): tube('Navy' if k % 2 else 'NavyL', [(x * .4, PY + .43, -.05), (x, PY + .43 + h * .6, -.08), (x * 1.9 + .02, PY + .43 + h, -.02)], [.05, .036, .01], 8, 4)
pd(None); save('Penguin')

# ------------------------------------------------------------------ Klaus, der Weihnachtsmann
def fluff(m, pts, r, n=9): # Pelzbesatz aus Flocken
    P = [Vector(p) for p in pts]
    for i in range(n):
        t = i / (n - 1) * (len(P) - 1); k = min(len(P) - 2, int(t)); ball(m, P[k].lerp(P[k + 1], t - k), (r, r * .92, r), 9, 6)
def ring(R, y, sc=.9, z=0, n=18, tilt=0): return [rot((math.cos(2 * math.pi * k / n) * R, 0, math.sin(2 * math.pi * k / n) * R * sc), (tilt, 0, 0)) + Vector((0, y, z)) for k in range(n + 1)]
reset(); base(); pd(None); mat('IrisB', (.05, .30, .62), .25); mat('Rot', (.62, .015, .02), .6); mat('RotD', (.36, .008, .014), .7); mat('Pelz', (.97, .96, .94), .9); mat('Bart', (.93, .93, .95), .8); mat('Sole', (.03, .02, .02), .8); mat('Boot', (.03, .025, .03), .35); mat('Hair', (.90, .90, .93), .75)
lathe('Rot', [(.0, -.08), (.34, -.07), (.47, .08), (.52, .27), (.49, .47), (.4, .64), (.28, .77), (.0, .83)], seg=28, sc=(1, .92))
lathe('Boot', [(.52, .2), (.545, .21), (.55, .32), (.535, .33)], seg=30, sc=(1, .93)); box('Gold', (0, .265, .5), (.2, .15, .05), None, .025); box('Boot', (0, .265, .522), (.11, .07, .03), None, .01)
tube('Pelz', [(0, .74, .27), (0, .58, .43), (0, .4, .485)], [.06, .066, .066], 9, 4); tube('Pelz', [(0, .13, .485), (0, .0, .43)], [.066, .06], 9, 3); [ball('Gold', (0, y, z), (.032, .032, .02), 8, 5) for y, z in ((.6, .47), (.46, .53))]
fluff('Pelz', ring(.33, .77), .085, 16)
for s in (-1, 1):
    pd(7 if s < 0 else 8); tube('Rot', [(s * .33, .7, -.02), (s * .5, .6, .1), (s * .45, .5, .31)], [.15, .15, .125], 12, 5); fluff('Pelz', [rot((math.cos(a) * .1, 0, math.sin(a) * .1), (1.1, s * .5, 0)) + Vector((s * .4, .485, .37)) for a in [2 * math.pi * k / 8 for k in range(9)]], .048, 9); tube('CapPaint', [(s * .4, .48, .37), (s * .3, .45, .5)], [.085, .08], 10, 3); hand('CapPaint', (s * .24, .45, .58), s)
    pd(None); tube('Rot', [(s * .18, .08, .0), (s * .23, .13, .3), (s * .24, .06, .5)], [.17, .18, .15], 12, 5); tube('Rot', [(s * .24, .05, .52), (s * .24, -.12, .6)], [.14, .13], 12, 3); fluff('Pelz', [(s * .24 + math.cos(a) * .115, -.16, .61 + math.sin(a) * .115) for a in [2 * math.pi * k / 10 for k in range(11)]], .05, 11)
    tube('Boot', [(s * .24, -.18, .61), (s * .24, -.42, .64)], [.115, .1], 12, 3); ball('Boot', (s * .24, -.5, .74), (.13, .11, .215), 16, 10, None, lambda x, y, z: (x, max(y, -.62), z))
head(brow='Bart', by=.01, smile=.42)
for s in (-1, 1): # Schnurrbart, Bart, Brille
    tube('Bart', [(s * .02, HY - .105, .5), (s * .13, HY - .15, .485), (s * .26, HY - .12, .43), (s * .33, HY - .05, .38)], [.06, .08, .052, .016], 10, 5)
    tube('Bart', [(s * .45, HY + .12, .08), (s * .465, HY - .06, .12), (s * .4, HY - .24, .22), (s * .26, HY - .36, .33)], [.07, .1, .13, .13], 10, 5)
    torus('Gold', (s * .168, HY + .035, .475), .14, .013, (1.5, 0, s * -.32), 24, 5)
tube('Gold', [(-.045, HY + .05, .515), (.045, HY + .05, .515)], .012, 6, 2)
for x, y, z, r in ((0, -.36, .41, .17), (-.15, -.38, .36, .15), (.15, -.38, .36, .15), (-.08, -.5, .38, .13), (.08, -.5, .38, .13), (0, -.6, .37, .1), (0, -.28, .44, .1)): ball('Bart', (x, HY + y, z), (r, r, r * .8), 14, 9)
ball('Hair', (0, HY - .02, -.09), (.485, .43, .43), 24, 14, (-.2, 0, 0), lambda x, y, z: (x, max(y, -.6), z if z < .45 else .45))
lathe('Rot', [(.0, .0), (.47, .0), (.45, .1), (.38, .22), (.27, .32), (.0, .36)], (0, HY + .22, -.02), 26, ro=(-.12, 0, .04)); tube('Rot', [(0, HY + .42, -.02), (.12, HY + .66, -.08), (.36, HY + .68, -.16), (.52, HY + .47, -.18)], [.33, .21, .12, .06], 14, 6)
fluff('Pelz', ring(.47, HY + .24, .96, -.02, 24, -.12), .1, 22); ball('Pelz', (.545, HY + .38, -.18), .12, 14, 10); save('Klaus')

# ------------------------------------------------------------------ Renate, das Rentier
reset(); base(); pd(None); mat('IrisB', (.22, .10, .03), .25); mat('Fell', (.36, .165, .06), .7); mat('FellD', (.17, .07, .025), .75); mat('FellL', (.80, .62, .42), .75); mat('Horn', (.30, .15, .055), .5); mat('Huf', (.035, .025, .02), .4); mat('Nase', (.02, .014, .014), .15); mat('Li1', (1, .06, .03), .3, 0, (1, .05, .02), .7); mat('Li2', (.04, .7, .1), .3, 0, (.03, .8, .08), .55); mat('Li3', (.05, .25, 1), .3, 0, (.04, .25, 1), .7); mat('Li4', (1, .55, .03), .3, 0, (1, .5, .02), .7); mat('Rot', (.62, .015, .02), .55)
lathe('Fell', [(.0, -.08), (.27, -.07), (.41, .06), (.44, .24), (.39, .46), (.29, .64), (.2, .8), (.0, .86)], seg=26, sc=(1, .9)); ball('FellL', (0, .28, .13), (.29, .37, .3), 20, 13)
ball('FellL', (0, .12, -.42), (.12, .14, .12), 12, 8); tube('Fell', [(0, .1, -.36), (0, .24, -.5)], [.1, .05], 9, 3)
torus('CapPaint', (0, .75, .02), .255, .08, (.1, 0, 0), 26, 9); tube('CapPaint', [(-.14, .7, .24), (-.2, .52, .36), (-.19, .34, .43)], [.075, .09, .1], 9, 4); [tube('White', [(-.27 + k * .04, .31, .46), (-.28 + k * .045, .22, .47)], .018, 5, 1) for k in range(5)]; torus('White', (0, .765, .02), .3, .02, (.1, 0, 0), 26, 5)
ball('Gold', (.02, .66, .3), (.085, .085, .08), 14, 10); torus('Gold', (.02, .655, .3), .088, .012, None, 16, 5); ball('Huf', (.02, .6, .355), (.02, .03, .02), 7, 5) # Gloeckchen
for s in (-1, 1):
    pd(7 if s < 0 else 8); tube('Fell', [(s * .3, .68, 0), (s * .45, .58, .12), (s * .41, .48, .32), (s * .28, .45, .5)], [.115, .115, .095, .085], 12, 5); ball('Huf', (s * .235, .45, .585), (.095, .1, .11), 14, 9); tube('FellL', [(s * .3, .455, .47), (s * .26, .45, .52)], [.1, .098], 10, 2)
    pd(None); tube('Fell', [(s * .17, .07, .0), (s * .21, .12, .3), (s * .22, .04, .52), (s * .22, -.18, .62), (s * .22, -.38, .65)], [.15, .16, .13, .1, .085], 12, 5); tube('FellL', [(s * .22, -.36, .65), (s * .22, -.42, .655)], [.1, .1], 10, 2); ball('Huf', (s * .22, -.5, .7), (.115, .1, .16), 14, 9, None, lambda x, y, z: (x, max(y, -.62), z)); box('FellL', (s * .22, -.5, .855), (.015, .1, .03), None, .0)
pd(1); RY = 1.2; ball('Fell', (0, RY, -.02), (.44, .45, .42), 28, 18)
ball('FellL', (0, RY - .17, .33), (.27, .2, .26), 22, 14); ball('Nase', (0, RY - .075, .575), (.105, .078, .07), 16, 10); ball('White', (-.035, RY - .045, .635), (.026, .014, .01), 7, 5)
for s in (-1, 1):
    ex, ey, ez = s * .175, RY + .1, .335
    ball('FellL', (ex, ey, ez - .05), (.15, .18, .08), 14, 9, (0, s * .36, 0))
    pd(5 if s < 0 else 6); ball('White', (ex, ey, ez), (.115, .145, .062), 16, 12, (0, s * .36, 0)); ball('IrisB', (ex - s * .012, ey - .006, ez + .036), (.08, .105, .042), 14, 10, (0, s * .3, 0)); ball('Eye', (ex - s * .016, ey - .004, ez + .054), (.055, .076, .033), 12, 8, (0, s * .28, 0)); ball('White', (ex - s * .016 + .027, ey + .042, ez + .08), (.025, .03, .013), 8, 6); ball('White', (ex - s * .036, ey - .035, ez + .08), (.012, .014, .008), 7, 5)
    for k in (-1, 0, 1): tube('Eye', [(ex + s * (.06 + .035 * (k + 1)), ey + .105 - .035 * (k + 1), ez + .015 - .015 * (k + 1)), (ex + s * (.105 + .045 * (k + 1)), ey + .165 - .045 * (k + 1), ez + .005 - .02 * (k + 1))], [.013, .005], 5, 2)
    pd(2 if s < 0 else 3); tube('FellD', [(s * .27, ey + .185, .3), (s * .175, ey + .22, .355), (s * .085, ey + .195, .385)], [.016, .028, .02], 7, 4)
    pd(1); ball('Cheek', (s * .33, RY - .08, .27), (.07, .05, .03), 12, 8, (0, s * .8, 0))
    ball('Fell', (s * .53, RY + .1, -.06), (.2, .1, .06), 14, 9, (0, s * -.3, s * .35)); ball('Cheek', (s * .54, RY + .1, -.02), (.13, .058, .035), 12, 7, (0, s * -.3, s * .35))
    A = [(s * .17, RY + .38, -.06), (s * .3, RY + .62, -.1), (s * .5, RY + .8, -.1), (s * .52, RY + 1.06, -.04)]; tube('Horn', A, [.085, .078, .066, .034], 9, 5)   # Geweih mit Lichterkette
    tube('Horn', [(s * .28, RY + .6, -.1), (s * .16, RY + .76, .0), (s * .17, RY + .92, .06)], [.066, .054, .026], 8, 4); tube('Horn', [(s * .49, RY + .79, -.1), (s * .68, RY + .86, -.04), (s * .73, RY + 1.02, .0)], [.06, .05, .024], 8, 4)
    for k, p in enumerate(((.21, .47, .0), (.33, .67, -.02), (.18, .82, .08), (.5, .85, -.02), (.66, .88, .03), (.53, 1.0, .02))): ball('Li%d' % ((k + (s > 0)) % 4 + 1), (s * p[0], RY + p[1], p[2]), (.062, .076, .062), 10, 7)
    tube('Huf', [(s * .19, RY + .42, .02), (s * .33, RY + .66, .0), (s * .5, RY + .83, .0), (s * .53, RY + 1.0, .03)], .01, 5, 3)
tube('Huf', [(-.19, RY + .42, -.02), (0, RY + .4, .1), (.19, RY + .42, -.02)], .009, 5, 5); [ball('Li%d' % (k + 1), (x, RY + .4 - abs(x) * .05, .1 - abs(x) * .3), (.036, .044, .036), 9, 6) for k, x in enumerate((-.1, .0, .1))]
for x, h in ((-.06, .09), (.02, .13), (.08, .08)): tube('FellD', [(x * .5, RY + .4, .02), (x, RY + .42 + h, .06)], [.05, .012], 7, 2)
pd(4); ball('Dark', (0, RY - .245, .49), (.12, .085, .06), 14, 9, (.35, 0, 0), lambda x, y, z: (x, y if y < 0 else y * .18, z)); ball('Lip', (0, RY - .295, .51), (.07, .035, .04), 10, 6)
pd(None); save('Renate')

def eyes(fm, RY, dx, dy, dz, w=.115, h=.145, iris='IrisB', yaw=.36):
    """Tieraugen mit Fellring, Iris, Pupille und zwei Glanzlichtern (Koerperteil 5/6)."""
    for s in (-1, 1):
        ex, ey, ez = s * dx, RY + dy, dz; pd(1); ball(fm, (ex, ey, ez - .05), (w * 1.28, h * 1.22, .08), 14, 9, (0, s * yaw, 0))
        pd(5 if s < 0 else 6); ball('White', (ex, ey, ez), (w, h, .062), 16, 12, (0, s * yaw, 0)); ball(iris, (ex - s * .012, ey - .006, ez + .036), (w * .7, h * .72, .042), 14, 10, (0, s * yaw * .83, 0)); ball('Eye', (ex - s * .016, ey - .004, ez + .054), (w * .48, h * .52, .033), 12, 8, (0, s * yaw * .78, 0)); ball('White', (ex - s * .016 + .027, ey + .042, ez + .08), (.025, .03, .013), 8, 6); ball('White', (ex - s * .036, ey - .035, ez + .08), (.012, .014, .008), 7, 5)

# ------------------------------------------------------------------ Liesl, die Almkuh
reset(); base(); pd(None); mat('IrisB', (.16, .09, .03), .25); mat('Kuh', (.46, .17, .05), .7); mat('Weiss', (.93, .90, .84), .75); mat('Maul', (.95, .62, .56), .6); mat('Horn', (.90, .82, .62), .45); mat('Huf', (.06, .045, .04), .45); mat('Leder', (.20, .08, .03), .6); mat('Blatt', (.10, .42, .10), .7); mat('Blau', (.10, .22, .85), .6); mat('Gelb', (1, .72, .05), .6); mat('Rot', (.80, .03, .05), .6)
lathe('Kuh', [(.0, -.08), (.32, -.07), (.46, .08), (.5, .27), (.45, .48), (.34, .66), (.22, .8), (.0, .86)], seg=26, sc=(1, .93)); ball('Weiss', (0, .3, .15), (.36, .4, .345), 20, 13); ball('Weiss', (.36, .5, -.12), (.17, .18, .22), 12, 8); ball('Weiss', (-.38, .2, -.16), (.16, .2, .2), 12, 8)
torus('CapPaint', (0, .74, .03), .29, .06, (.14, 0, 0), 26, 9); lathe('Gold', [(.0, .2), (.06, .2), (.09, .15), (.105, .04), (.15, -.04), (.14, -.05), (.0, -.03)], (0, .5, .47), 18, ro=(-.18, 0, 0)); ball('Leder', (0, .445, .49), (.04, .045, .04), 8, 6); tube('Leder', [(0, .7, .33), (0, .68, .42)], .04, 8, 2)
tube('Kuh', [(0, .12, -.4), (.1, .3, -.56), (.26, .2, -.66)], [.05, .04, .035], 8, 5); ball('Weiss', (.29, .16, -.68), (.08, .12, .08), 10, 7)
for s in (-1, 1):
    pd(7 if s < 0 else 8); tube('Kuh', [(s * .33, .68, 0), (s * .49, .58, .12), (s * .44, .48, .32), (s * .29, .45, .5)], [.13, .13, .11, .1], 12, 5); tube('Weiss', [(s * .33, .455, .46), (s * .27, .45, .52)], [.112, .11], 10, 2); ball('Huf', (s * .24, .45, .585), (.108, .11, .12), 14, 9)
    pd(None); tube('Kuh', [(s * .18, .07, 0), (s * .23, .12, .3), (s * .24, .04, .52), (s * .24, -.18, .62)], [.17, .18, .15, .12], 12, 5); tube('Weiss', [(s * .24, -.16, .615), (s * .24, -.4, .65)], [.122, .115], 12, 3); ball('Huf', (s * .24, -.5, .7), (.135, .11, .18), 14, 9, None, lambda x, y, z: (x, max(y, -.62), z)); box('Weiss', (s * .24, -.52, .875), (.014, .09, .03), None, 0)
pd(1); RY = 1.2; ball('Kuh', (0, RY, -.02), (.45, .46, .42), 28, 18); ball('Weiss', (0, RY + .12, .1), (.13, .36, .335), 16, 12); ball('Maul', (0, RY - .19, .33), (.33, .21, .27), 24, 15)
for s in (-1, 1): ball('Dark', (s * .115, RY - .135, .575), (.036, .048, .026), 9, 6, (0, s * .3, 0)); ball('Cheek', (s * .36, RY - .02, .27), (.07, .05, .03), 12, 8, (0, s * .85, 0))
eyes('Kuh', RY, .185, .11, .335)
for s in (-1, 1):
    pd(5 if s < 0 else 6)
    for k in (-1, 0, 1): tube('Eye', [(s * (.245 + .03 * k), RY + .225 - .035 * (k + 1), .35 - .02 * (k + 1)), (s * (.29 + .045 * k), RY + .285 - .045 * (k + 1), .34 - .025 * (k + 1))], [.014, .005], 5, 2)
    pd(2 if s < 0 else 3); tube('Leder', [(s * .285, RY + .3, .29), (s * .185, RY + .34, .335), (s * .09, RY + .31, .36)], [.016, .028, .02], 7, 4)
    pd(1); ball('Kuh', (s * .56, RY + .1, -.06), (.23, .115, .065), 14, 9, (0, s * -.3, s * -.12)); ball('Maul', (s * .57, RY + .1, -.015), (.15, .066, .035), 12, 7, (0, s * -.3, s * -.12))
    tube('Horn', [(s * .24, RY + .34, -.06), (s * .42, RY + .46, -.06), (s * .5, RY + .64, -.02), (s * .44, RY + .8, .03)], [.075, .066, .046, .014], 10, 6)
for k in range(11): # Blumenkranz vom Almabtrieb
    a = math.pi * (k + .5) / 11 * 1.0; x = math.cos(a) * .3; z = .02 + math.sin(a) * .24; y = RY + .395 - abs(x) * .22 + (0 if k % 2 else .015); ball('Blatt', (x, y - .02, z), (.07, .03, .06), 7, 5, (0, a, 0)); m = ('Weiss', 'Blau', 'Rot')[k % 3]
    for j in range(5): b = 2 * math.pi * j / 5; ball(m, (x + math.cos(b) * .036, y + .03, z + math.sin(b) * .036), (.03, .018, .03), 7, 4)
    ball('Gelb', (x, y + .045, z), (.022, .018, .022), 7, 4)
pd(4); ball('Dark', (0, RY - .275, .5), (.14, .09, .07), 14, 9, (.35, 0, 0), lambda x, y, z: (x, y if y < 0 else y * .18, z)); ball('Lip', (.03, RY - .33, .55), (.075, .04, .06), 10, 6)
pd(None); save('Liesl')

# ------------------------------------------------------------------ Wolperl, der Wolpertinger: Hase mit Rehkrickerl, Fluegeln und Reisszahn
reset(); base(); pd(None); mat('IrisB', (.95, .55, .05), .25); mat('Fell', (.36, .31, .27), .8); mat('Hell', (.86, .79, .68), .8); mat('Innen', (.92, .55, .50), .7); mat('Horn', (.27, .13, .05), .5); mat('Spitze', (.85, .74, .52), .5); mat('Feder', (.10, .34, .36), .6); mat('Feder2', (.22, .62, .56), .6); mat('Feder3', (.95, .90, .78), .7); mat('Loden', (.10, .20, .09), .85); mat('Leder', (.33, .15, .05), .7); mat('Nase', (.55, .16, .16), .4)
lathe('Loden', [(.0, -.08), (.27, -.07), (.40, .06), (.43, .24), (.38, .46), (.29, .62), (.2, .72), (.0, .76)], seg=26, sc=(1, .9)); tube('Leder', [(0, .66, .24), (0, .4, .375), (0, .1, .385)], .02, 6, 5); [ball('Horn', (.07, y, z), (.028, .034, .02), 8, 5) for y, z in ((.56, .31), (.4, .37), (.24, .385))]
for s in (-1, 1): tube('Leder', [(s * .16, .64, .22), (s * .22, .44, .31), (s * .24, .2, .33)], .022, 6, 4)
torus('CapPaint', (0, .73, .02), .235, .075, (.1, 0, 0), 26, 9); ball('CapPaint', (0, .67, .28), (.075, .07, .06), 12, 8); [tube('CapPaint', [(0, .66, .3), (s * .1, .52, .39), (s * .12, .42, .4)], [.05, .06, .035], 8, 3) for s in (-1, 1)]; ball('Hell', (0, .06, -.44), (.17, .17, .17), 14, 9)
for s in (-1, 1):
    for k in range(6): # Fluegel: drei Reihen Federn, nach hinten geklappt
        a = .25 + k * .26; L = .62 - k * .055; b = (s * .2, .58 - k * .05, -.3); t = (s * (.2 + math.cos(a) * L), .58 - k * .05 + math.sin(a) * L * .85, -.42 - .05 * k); tube(('Feder', 'Feder2')[k % 2], [b, ((b[0] + t[0]) / 2, (b[1] + t[1]) / 2 + .03, -.4), t], [.05, .085, .02], 8, 4); ball('Feder3', t, (.035, .035, .025), 7, 5)
    pd(7 if s < 0 else 8); tube('Fell', [(s * .29, .62, 0), (s * .44, .55, .12), (s * .4, .47, .32), (s * .28, .45, .5)], [.11, .11, .09, .085], 12, 5); ball('Hell', (s * .235, .45, .585), (.1, .1, .12), 14, 9); [ball('Fell', (s * .235 + q * .045, .5, .655), (.028, .03, .04), 7, 5) for q in (-1, 0, 1)]
    pd(None); tube('Leder', [(s * .17, .06, 0), (s * .21, .11, .28), (s * .21, .05, .44)], [.17, .18, .16], 12, 5); tube('Fell', [(s * .21, .04, .44), (s * .22, -.16, .58), (s * .22, -.36, .62)], [.12, .1, .09], 11, 4); ball('Hell', (s * .22, -.49, .76), (.13, .11, .27), 16, 9, None, lambda x, y, z: (x, max(y, -.62), z))
pd(1); RY = 1.18; ball('Fell', (0, RY, -.02), (.44, .43, .42), 28, 18); ball('Hell', (0, RY - .16, .3), (.24, .17, .2), 20, 13); [ball('Hell', (s * .13, RY - .15, .4), (.15, .125, .13), 16, 10) for s in (-1, 1)]; ball('Nase', (0, RY - .055, .535), (.062, .045, .04), 12, 8)
for s in (-1, 1):
    ball('Cheek', (s * .33, RY - .07, .28), (.065, .045, .03), 12, 8, (0, s * .8, 0)); [tube('Hell', [(s * .2, RY - .13 + q * .035, .49), (s * .5, RY - .11 + q * .1, .44)], [.007, .002], 4, 2) for q in (-1, 0, 1)]
    tube('Fell', [(s * .2, RY + .33, -.08), (s * .34, RY + .62, -.14), (s * .46, RY + .88, -.12), (s * .5, RY + 1.06, -.05)], [.085, .14, .125, .03], 12, 7); tube('Innen', [(s * .22, RY + .4, .0), (s * .345, RY + .63, -.045), (s * .45, RY + .86, -.035)], [.03, .08, .03], 9, 5)
    tube('Horn', [(s * .1, RY + .38, .06), (s * .13, RY + .56, .07), (s * .11, RY + .74, .1)], [.05, .042, .02], 9, 4); tube('Horn', [(s * .13, RY + .55, .07), (s * .19, RY + .65, .16)], [.034, .014], 8, 3); ball('Spitze', (s * .11, RY + .75, .1), (.02, .034, .02), 7, 5); ball('Horn', (s * .1, RY + .4, .06), (.075, .04, .075), 10, 6)
eyes('Hell', RY, .175, .1, .335, .12, .15)
for s in (-1, 1): pd(2 if s < 0 else 3); tube('Horn', [(s * .3, RY + .33, .27), (s * .18, RY + .335, .335), (s * .075, RY + .285, .375)], [.02, .036, .024], 7, 4)
pd(1); [tube('White', [(s * .055, RY - .225, .505), (s * .06, RY - .33, .515)], [.034, .008], 7, 3) for s in (-1, 1)]
pd(4); ball('Dark', (0, RY - .235, .46), (.11, .085, .06), 14, 9, (.35, 0, 0), lambda x, y, z: (x, y if y < 0 else y * .18, z)); ball('Lip', (0, RY - .285, .48), (.06, .032, .04), 10, 6)
pd(None); save('Wolperl')
