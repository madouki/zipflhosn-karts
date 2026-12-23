"""Zipflhosn Karts R100: neue Almkuh aus einem Guss (Metaball-Koerper, gemaltes Fell als Vertexfarbe). Eigener Entwurf.
Drehpunkte wie bisher: CW_Body, CW_Head (0,1.8,1.0), CW_Leg (0,1.1,0), CW_Tail (0,1.98,-1.32); y oben, Blick +z.
Aufruf: python3 art/r100/create_kuh.py assets/cow.glb"""
import os, sys, math, random
import bpy
from mathutils import Vector, noise
out = sys.argv[1]; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')).read()
exec(src[:src.index('HY = 1.24')]); reset(); PARTS = []
def meta(name, balls, res, col): # balls: (Mitte, Radien, Staerke)
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = .35; o = bpy.data.objects.new(name, mb); bpy.context.scene.collection.objects.link(o)
    for c, r, st in balls:
        e = mb.elements.new(type='ELLIPSOID'); e.co = (c[0], -c[2], c[1]); k = max(r); e.radius = k * 1.55; e.size_x = r[0] / k; e.size_y = r[2] / k; e.size_z = r[1] / k; e.stiffness = st
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); [setattr(p, 'use_smooth', True) for p in me.polygons]
    s = ob.modifiers.new('s', 'SMOOTH'); s.iterations = 3; bpy.context.view_layer.update(); m2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); ob.modifiers.clear(); ob.data = m2; paint(ob, col); ob.data.materials.clear(); ob.data.materials.append(FELL); return ob
def paint(ob, col):
    me = ob.data; a = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): p = Vector((v.co.x, v.co.z, -v.co.y)); a.data[i].color = (*col(p), 1)
    me.color_attributes.active_color = a
FELL = bpy.data.materials.new('CowFell'); FELL.use_nodes = True; bs = FELL.node_tree.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = .72; vc = FELL.node_tree.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Col'; FELL.node_tree.links.new(vc.outputs['Color'], bs.inputs['Base Color'])
mat('CowPink', (.95, .42, .42), .5); mat('CowPinkD', (.42, .10, .12), .6); mat('CowDark', (.035, .028, .03), .25); mat('EyeW', (1, 1, 1), .15); mat('Iris', (.17, .07, .02), .2); mat('CowHorn', (.93, .84, .62), .4); mat('HornT', (.20, .15, .10), .45); mat('Huf', (.13, .09, .07), .55); mat('BellBrass', (1, .62, .13), .22, .85); mat('Strap', (.05, .16, .50), .6); mat('Stitch', (1, .93, .75), .6)
mat('BlumeR', (.92, .04, .08), .55); mat('BlumeW', (1, .98, .95), .55); mat('BlumeB', (.12, .3, .95), .55); mat('BlumeG', (1, .72, .05), .5); mat('Laub', (.07, .34, .06), .75); mat('Lid', (.30, .10, .035), .7)
W = (.93, .87, .78); R = (.34, .105, .035)
mix = lambda a, b, t: tuple(x + (y - x) * min(1, max(0, t)) for x, y in zip(a, b)); st = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
def fell(p): # Fleckvieh: breiter roter Mantel mit unregelmaessigem Rand, Bauch und Beine weiss
    n = noise.noise(p * 1.55 + Vector((3.1, 7.7, 1.9))) + .45 * noise.noise(p * 3.4); m = st(.03, .09, n + (p.y - 1.62) * .42); s = 1 - .22 * st(1.35, .85, p.y)
    c = mix(W, mix(R, (.44, .15, .05), .5 + noise.noise(p * 5) * .7), m); return tuple(x * s for x in c)
def join(name, org):
    bpy.context.view_layer.update(); obs = [o for o in bpy.data.objects if o.type == 'MESH' and o not in PARTS]; dg = bpy.context.evaluated_depsgraph_get()
    for o in obs:
        if o.modifiers: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
        if 'Col' not in o.data.color_attributes: paint(o, lambda p: (1, 1, 1))
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs]; bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = name; g = Vector((org[0], -org[2], org[1]))
    for v in o.data.vertices: v.co -= g
    o.location = g; PARTS.append(o); print(name, len(o.data.polygons))
# Rumpf
meta('b', [((0, 1.55, -.05), (.60, .56, .95), 2), ((0, 1.62, .66), (.55, .60, .50), 2), ((0, 1.66, -.80), (.57, .56, .48), 2), ((0, 1.82, 1.02), (.34, .42, .36), 2), ((-.36, 1.25, .7), (.2, .34, .2), 1.4), ((.36, 1.25, .7), (.2, .34, .2), 1.4), ((-.36, 1.25, -.76), (.22, .36, .24), 1.4), ((.36, 1.25, -.76), (.22, .36, .24), 1.4)], .055, fell)
ball('CowPink', (0, .98, -.42), (.30, .24, .32), 14, 9); [tube('CowPink', [(x, .82, z), (x * 1.15, .66, z)], [.055, .035], 7, 1) for x in (-.12, .12) for z in (-.54, -.3)]
torus('Strap', (0, 1.66, 1.12), .47, .06, (1.02, 0, 0), 26, 6, ); [ball('Stitch', (math.cos(a) * .475, 1.60 + math.sin(a) * .40, 1.20 + math.sin(a) * -.26 - .0), .042, 7, 5) for a in [math.pi + i * math.pi / 9 for i in range(1, 9)]] if False else None
lathe('BellBrass', [(0, .50), (.10, .50), (.155, .44), (.18, .30), (.21, .12), (.285, .02), (.30, -.02), (.26, -.01), (.17, .12), (0, .2)], (0, .74, 1.42), 20); torus('BellBrass', (0, 1.27, 1.42), .07, .022, (math.pi / 2, 0, 0), 12, 5); torus('Strap', (0, .92, 1.42), .215, .02, None, 20, 4); ball('CowDark', (0, .74, 1.42), .075, 8, 6)
join('CW_Body', (0, 0, 0))
# Kopf: breite Stirn, weiches Maul, Schlupflider
def hcol(p):
    n = noise.noise(p * 2.6 + Vector((9, 2, 4))); m = st(.18, .30, abs(p.x) + n * .10) * st(2.02, 1.80, p.z) * st(1.62, 1.78, p.y); return mix(W, R, m)
meta('h', [((0, 2.10, 1.46), (.40, .40, .38), 2), ((0, 1.92, 1.72), (.29, .28, .34), 2), ((0, 1.80, 1.98), (.30, .22, .22), 2), ((0, 1.92, 1.16), (.27, .30, .26), 2)], .05, hcol)
ball('CowPink', (0, 1.80, 2.10), (.325, .225, .185), 20, 12)
for s in (-1, 1):
    ball('CowPinkD', (s * .125, 1.87, 2.262), (.05, .065, .03), 9, 6, (0, s * .3, s * .25)); q = Vector((s * .235, 2.16, 1.775)); ball('EyeW', q, (.128, .155, .085), 16, 10, (0, s * .42, 0)); f = lambda d, u=0: tuple(q + Vector((math.sin(s * .42) * d, u, math.cos(.42) * d)))
    ball('Iris', f(.050), (.088, .112, .052), 14, 9, (0, s * .42, 0)); ball('CowDark', f(.070), (.060, .082, .042), 12, 8, (0, s * .42, 0)); ball('EyeW', tuple(Vector(f(.108, .05)) + Vector((-.022, 0, 0))), .024, 7, 5); ball('EyeW', tuple(Vector(f(.106, -.035)) + Vector((.025, 0, 0))), .012, 6, 4)
    ball('Lid', f(-.010, .085), (.140, .115, .100), 14, 8, (-.35, s * .42, 0))
    [tube('CowDark', [Vector(f(.075, .085)) + Vector((s * k * .045, 0, -k * .012)), Vector(f(.13, .125)) + Vector((s * (k * .07 + .015), .02, -k * .02))], [.014, .005], 5, 1) for k in (0, 1, 2)]
    P_ = [(s * .30, 2.20, 1.36), (s * .52, 2.22, 1.32), (s * .74, 2.12, 1.33), (s * .86, 2.02, 1.36)]
    ball('Lid', (s * .60, 2.15, 1.33), (.30, .105, .16), 16, 9, (.25, 0, -s * .30)); ball('CowPink', (s * .61, 2.125, 1.425), (.225, .070, .125), 12, 7, (.25, 0, -s * .30))
    tube('CowHorn', [(s * .19, 2.38, 1.36), (s * .36, 2.47, 1.36), (s * .49, 2.62, 1.38), (s * .50, 2.80, 1.42)], [.085, .078, .058, .03], 10, 5); tube('HornT', [(s * .503, 2.76, 1.412), (s * .495, 2.86, 1.435)], [.037, .012], 9, 2)
[tube('Lid', [(x, 2.44, 1.52), (x * 1.5, 2.42, 1.70), (x * 2.2, 2.30 - abs(x), 1.80)], [.07, .055, .015], 7, 4) for x in (-.09, 0, .08)] # Stirnlocke
tube('CowPinkD', [(-.17, 1.715, 2.235), (0, 1.675, 2.275), (.17, 1.715, 2.235)], [.008, .013, .008], 6, 5)
rnd = random.Random(4)
for i in range(8): # Blumenkranz
    a = (i / 7 - .5) * 2.7; c = Vector((math.sin(a) * .31, 2.40 + math.cos(a) * .12, 1.33)); m = ('BlumeR', 'BlumeW', 'BlumeB')[i % 3]; ball('Laub', c + Vector((0, -.03, -.02)), (.10, .05, .09), 8, 5, (0, a, -a * .5))
    for k in range(5): w = k * math.tau / 5; d = Vector((math.cos(w) * .07, math.sin(w) * .07, 0)); ball(m, c + d + Vector((0, .05, .07)), (.052, .052, .03), 7, 5)
    ball('BlumeG', c + Vector((0, .05, .10)), .032, 7, 5)
join('CW_Head', (0, 1.8, 1.0))
# Bein und Schwanz
o = lathe('CowHorn', [(0, .20), (.125, .20), (.120, .30), (.112, .46), (.142, .60), (.138, .70), (.175, .90), (.215, 1.10), (.20, 1.24), (0, 1.32)], (0, 0, 0), 14); paint(o, lambda p: tuple(x * (.82 + .18 * st(.2, .7, p.y)) for x in W)); o.data.materials.clear(); o.data.materials.append(FELL)
[ball('Huf', (s * .062, .115, .035), (.080, .125, .125), 10, 7) for s in (-1, 1)]; torus('CowHorn', (0, .225, .01), .118, .028, None, 14, 5); join('CW_Leg', (0, 1.1, 0))
o = tube('CowHorn', [(0, 1.98, -1.20), (0, 1.90, -1.42), (0, 1.55, -1.52), (0, 1.15, -1.50)], [.075, .055, .045, .04], 8, 5); paint(o, lambda p: W); o.data.materials.clear(); o.data.materials.append(FELL); [tube('Lid', [(0, 1.18, -1.50), (x, .98, -1.52 + z), (x * .5, .74, -1.50)], [.05, .075, .012], 7, 4) for x, z in ((-.05, 0), (.05, .02), (0, -.05))]; join('CW_Tail', (0, 1.98, -1.32))
for o in bpy.data.objects: o.select_set(o in PARTS)
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_apply=True, export_yup=True, export_texcoords=False, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_animations=False)
