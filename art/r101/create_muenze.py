"""Zipflhosn Karts R101: Brezn-Taler als Muenze (ein Netz, ein Material). Aufruf: python3 art/r101/create_muenze.py [Ziel] [Rundung]"""
import os, sys, math
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .8 * F
reset(); mat('CoinGold', (1, .60, .05), .28, .55)
lathe('CoinGold', [(0, -.055), (.47, -.055), (.50, -.10), (.58, -.10), (.62, -.06), (.62, .06), (.58, .10), (.50, .10), (.47, .055), (0, .055)], (0, 0, 0), 32, ro=(math.pi / 2, 0, 0))
L = [(-.40, .20, .5), (-.12, .70, .5), (.22, 1.02, .3), (.62, 1.10, 0), (.92, .70, 0), (.80, .14, 0), (.40, -.10, 0), (0, .10, 0)]
for s in (-1, 1):
    for q in (-1, 1): tube('CoinGold', [(-s * q * x * .36, (y - .52) * .36 * -1 * -1, s * (.075 + z * .03)) for x, y, z in L], .062, 6, 4)
finish('RC_Coin'); export('coin.glb')
