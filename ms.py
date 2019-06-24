# -*- coding: utf-8 -*-

import math
import sys

def m(t, x, y, p, r=None):
  xm = x * p
  ym = y * p
  dm = math.sqrt(xm * xm + ym * ym)
  xi = xm / 25.4
  yi = ym / 25.4
  di = math.sqrt(xi * xi + yi * yi)
  z = 750
  if r is None:
    xvm = xm
    ω = -1
  else:
    ω = xm / r
    xvm = math.sin(ω / 2) * 2 * r

  θ = 2 * math.atan2(xvm / 2, z) * 180 / math.pi
  φ = 2 * math.atan2(ym / 2, z) * 180 / math.pi

  # | Monitor | Resolution | MP  | Aspect Ratio | Area | pitch    | dpi | Diagonal |
  print('| {} | {}×{} | {:.1f} | {:.1f} | {:.0f} | {} | {:.0f} | {:.1f}″<br/>{:.0f}㎜ | {:.0f}°×{:.0f}° | {} {} {}'.format(
    t,
    x, y,
    x * y / 1000000,
    x / y,
    xi * yi,
    p,
    25.4 / p,
    di, dm,
    θ, φ,
    xm, xvm, ω * 180 / math.pi))


#  print('{:.1f} {:.1f}'.format(xx, yy), file=sys.stderr)

m('2 × 24', 3840, 1200, 0.27)
m('30', 2560, 1600, 0.251)
m('2 × 30', 2560, 3200, 0.251)
m('34', 3440, 1440, 0.2325)
m('34', 3440, 1440, 0.2325, 1900)
m('34', 3440, 1440, 0.2325, 3800)
m('43', 3840, 2160, 0.2451)
