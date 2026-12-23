"""R111: Spielschrift "Zipfl" aus Lilita One und Logo-Schrift "Zipfl Logo" aus Titan One (beide SIL OFL 1.1, Lizenz liegt in assets/fonts).
Aenderungen: Ziffern gleich breit (Zeit und Tempo zappeln nicht), schraege Schnitte mit 9 Grad statt der 14-20 Grad des Browsers.
Aufruf: python3 art/r111/make_fonts.py <Lilita.woff2> <Titan.woff2>"""
import sys, math
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
def bau(src, out, name, grad, tab):
    f = TTFont(src); gs = f.getGlyphSet(); cm = f.getBestCmap(); k = math.tan(math.radians(grad)); hm = f['hmtx']; dz = [cm[ord(c)] for c in '0123456789']; W = max(hm[g][0] for g in dz); neu = {}
    for g in f.getGlyphOrder():
        dx = (W - hm[g][0]) / 2 if tab and g in dz else 0; rp = DecomposingRecordingPen(gs); gs[g].draw(rp); p = TTGlyphPen(None); rp.replay(TransformPen(p, (1, 0, k, 1, dx - k * 250 * bool(grad), 0))); neu[g] = p.glyph()
    for g, q in neu.items():
        f['glyf'][g] = q; q.recalcBounds(f['glyf']); hm[g] = (W if tab and g in dz else hm[g][0], getattr(q, 'xMin', 0) or 0)
    for t in ('fpgm', 'prep', 'cvt ', 'gasp', 'hdmx', 'LTSH', 'VDMX', 'DSIG'):
        if t in f: del f[t]
    for r in f['name'].names:
        if r.nameID in (1, 3, 4, 6, 16): r.string = name.replace(' ', '') if r.nameID == 6 else name
    f.flavor = 'woff2'; f.save(out); print(out, W, [hm[g][0] for g in dz][:3], len(cm))
L, T = sys.argv[1:3]
bau(L, 'assets/fonts/zipfl.woff2', 'Zipfl', 0, True); bau(L, 'assets/fonts/zipfl-schraeg.woff2', 'Zipfl Schraeg', 9, True); bau(T, 'assets/fonts/zipfl-logo.woff2', 'Zipfl Logo', 7, False)
