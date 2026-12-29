"""TUSAS ANKA-S insansiz hava araci - 1:100 basilabilir maket.
Olculer: aciklik 17.5 m, boy 8.6 m, yukseklik 3.25 m (TUSAS). Oranlar basin ve Wikimedia
fotograflarindan goz karari alindi. s: burun ucundan geriye metre, y: merkezden sola, z: yerden yukari.
Calistirma: python anka.py <klasor>"""
import os, sys
import numpy as np
from ortak import *

S = 10.0                                    # 1:100, metre -> mm
X = lambda s: (4.3 - s) * S
m_ = lambda v: v * S
P_ = lambda pts: [(X(s), z*S) for s, z in pts]
BUYUK = 200.0

ZB = 1.76                                   # kanat alt yuzu


def yan(pts, y0, y1):                       # yandan gorunus (s,z) -> kati, y mm
    return prism_xz(P_(pts), y0, y1)


def cizgi(pts, en=0.4):
    kare = lambda p: CrossSection.square([en, en]).translate([p[0] - en/2, p[1] - en/2])
    c = [CrossSection.batch_hull([kare(a), kare(b)]) for a, b in zip(pts, pts[1:])]
    out = c[0]
    for q in c[1:]:
        out = out + q
    return out


def yan_cizgi(pts, en=0.4):                 # (s,z) cizgisi, iki yuze
    return cizgi(P_(pts), en).extrude(120).rotate([90, 0, 0]).translate([0, 60, 0])


def ust_cizgi(pts, en=0.4):                 # (s,y) metre
    return cizgi([(X(s), y*S) for s, y in pts], en).extrude(60)


def daire_sy(s, y, rs, ry, n=20):
    return [(s + rs*np.cos(t), y + ry*np.sin(t)) for t in np.linspace(0, 2*np.pi, n)]


# ------------------------------------------------------------ govde
ST = [(0.00, .06, 1.36, 1.54, 2.0), (0.12, .22, 1.20, 1.74, 2.2), (0.40, .36, 1.07, 2.03, 2.2),
      (0.80, .44, 1.00, 2.31, 2.3), (1.30, .47, 0.98, 2.43, 2.3), (1.90, .46, 0.98, 2.31, 2.4),
      (2.50, .43, 0.99, 2.05, 2.6), (3.00, .43, 1.00, 1.98, 2.8), (5.00, .43, 1.02, 1.98, 2.8),
      (6.00, .43, 1.04, 2.00, 2.6), (6.80, .43, 1.09, 2.02, 2.5), (7.50, .39, 1.17, 1.98, 2.3),
      (8.15, .28, 1.30, 1.85, 2.0)]


def loft(tablo, d=0.0, n=150, seg=72):
    """d: yuzeyden iceri (mm)"""
    return govde([(X(s), w*S - d, a*S + d, b*S - d, e) for s, w, a, b, e in tablo], n, seg)


GOV = loft(ST)
kabuk = GOV - loft(ST, 0.25)

# burun altindaki EO/IR taret
XK, ZK, RK = X(0.62), m_(0.78), m_(0.25)
KAMERA = ball((XK, 0, ZK), RK, 48) + cyl((XK, 0, ZK), (XK, 0, m_(1.12)), m_(0.17))
LENS = [(np.array((XK + RK*np.cos(a)*np.cos(b), RK*np.cos(a)*np.sin(b), ZK + RK*np.sin(a))), r)
        for a, b, r in ((-0.1, 0.5, .9), (-0.1, -0.5, .9), (-0.6, 0.0, .5))]
# burun ucunda kisa prob
PROB = cyl((X(0.05), 0, m_(1.45)), (X(-0.22), 0, m_(1.45)), 0.65, 0.55, 24)
# karin altinda SAR radar kubbesi
SAR = loft([(2.05, .06, .93, 1.05, 2.0), (2.35, .29, .70, 1.10, 2.6), (2.75, .31, .67, 1.10, 2.8),
            (3.20, .29, .70, 1.10, 2.6), (3.50, .06, .93, 1.08, 2.0)], 0, 60, 48)
# arkada mantar anten ve alt hava agzi
KUBBE = yan([(6.20, 1.15), (6.40, 1.15), (6.38, .86), (6.22, .86)], -0.8, 0.8)
KUBBE += yan([(6.04, .84), (6.16, .93), (6.46, .93), (6.60, .84), (6.48, .71), (6.14, .71)], -1.5, 1.5)
CENE = loft([(6.85, .17, .90, 1.20, 2.6), (7.25, .20, .93, 1.25, 2.6), (7.75, .08, 1.15, 1.32, 2.2)], 0, 40, 40)
CENE -= box([X(6.95), -1.2, m_(.96)], [X(6.70), 1.2, m_(1.08)])
# ustte, kuyrugun onunde sisman hava girisi
SIRT = loft([(5.85, .14, 1.85, 2.17, 2.4), (6.25, .21, 1.80, 2.27, 2.4), (6.90, .17, 1.80, 2.20, 2.3),
             (7.60, .05, 1.82, 1.98, 2.0)], 0, 50, 40)
SIRT -= box([X(5.95), -1.0, m_(2.02)], [X(5.70), 1.0, m_(2.12)])
# T basli direk anten ve kucuk pala antenler
DIREK = yan([(2.62, 1.90), (2.86, 1.90), (2.70, 2.66), (2.56, 2.66)], -0.65, 0.65)
DIREK += yan([(2.40, 2.62), (2.86, 2.62), (2.86, 2.74), (2.40, 2.74)], -0.65, 0.65)
PALA = yan([(5.30, 1.90), (5.55, 1.90), (5.60, 2.24), (5.50, 2.24)], -0.55, 0.55)
PALA += yan([(3.75, 1.12), (3.98, 1.12), (4.08, .76), (3.96, .76)], -0.55, 0.55)

# panel cizgileri ve kapaklar
sil = lambda s0, s1, z0, z1: yan_cizgi([(s0, z0), (s1, z0), (s1, z1), (s0, z1), (s0, z0)])
oluk = union([
    yan_cizgi([(0.35, 1.55), (1.00, 1.63), (2.40, 1.68), (2.75, 1.66)]),          # radom eki
    yan_cizgi([(2.45, 2.20), (2.30, 1.68)]),
    yan_cizgi([(0.48, 1.12), (0.48, 1.95)]),
    sil(2.75, 3.30, 1.45, 1.90), sil(1.05, 1.55, 1.12, 1.42),
    sil(6.35, 6.75, 1.45, 1.80),
    yan_cizgi([(3.55, 1.10), (3.55, 1.72)]),
    yan_cizgi([(5.95, 1.10), (5.95, 1.95)]),
    yan_cizgi([(7.45, 1.20), (7.45, 1.95)]),
    yan_cizgi([(7.75, 1.28), (7.75, 1.92)]),
])
oluk ^= kabuk
# numara, kokart ve uyari yazilarinin altinda oluk acilmaz
for s0, s1, z0, z1 in ((1.55, 2.30, 1.20, 1.62), (5.28, 5.82, 1.27, 1.77), (6.62, 7.92, 1.30, 1.60)):
    oluk -= yan([(s0, z0), (s1, z0), (s1, z1), (s0, z1)], -60, 60)
# kare hava delikleri, arka govdede izgara
delik = union([yan([(s, z), (s + .12, z), (s + .12, z + .10), (s, z + .10)], -60, 60)
               for s, z in ((3.05, 1.62), (6.10, 1.45), (4.55, 1.45))])
delik += union([yan_cizgi([(s, 1.55), (s + .06, 1.78)], .45) for s in (6.90, 7.05, 7.20)])
oluk += delik ^ (GOV - loft(ST, 0.4))

GOVDE = GOV - oluk + KAMERA + PROB + SAR + KUBBE + CENE + SIRT + DIREK + PALA
for c, r in LENS:
    GOVDE -= ball(c, r, 24)


# ------------------------------------------------------------ kanat
def kesit(y, sle, veter, t):
    return (X(sle), veter*S, y*S, m_(ZB), t*S)


YU = 8.75
KANAT_K = [kesit(0, 3.60, 1.28, .23), kesit(1.0, 3.62, 1.22, .22), kesit(3.0, 3.70, 1.05, .19),
           kesit(YU, 3.98, .56, .12)]
SOL_K = kanat(KANAT_K)
KANAT = SOL_K + SOL_K.mirror([0, 1, 0])
kabuk_k = KANAT.translate([0, 0, .1]) - KANAT.translate([0, 0, -0.25])
ek = []


def le(y):
    return np.interp(y, [0, 1.0, 3.0, YU], [3.60, 3.62, 3.70, 3.98])


def te(y):
    return np.interp(y, [0, 1.0, 3.0, YU], [4.88, 4.84, 4.75, 4.54])


for k in (1, -1):
    u = lambda pts: ust_cizgi([(s, k*y) for s, y in pts])
    mt = lambda y, o: le(y) + (te(y) - le(y))*o
    for a, b in ((.60, 4.2), (4.4, 8.3)):                                    # flap ve kanatcik
        ek += [u([(mt(a, .72), a), (mt(b, .72), b)]), u([(mt(a, .72), a), (te(a) + .05, a)]),
               u([(mt(b, .72), b), (te(b) + .05, b)])]
    ek += [u([(le(y) + .05, y), (mt(y, .72), y)]) for y in (2.9, 6.0)]
    for y in (1.5, 2.4, 3.6, 5.0):                                           # yakit kapaklari, servis
        ek.append(u(daire_sy(mt(y, .30), y, .09, .11, 14)))
    ek.append(u([(mt(1.0, .2), .75), (mt(1.0, .55), .75), (mt(1.0, .55), 1.15), (mt(1.0, .2), 1.15), (mt(1.0, .2), .75)]))
KANAT -= union(ek) ^ kabuk_k


def ust_z(y, o):                            # kanat ust yuzu (mm)
    t = np.interp(abs(y), [0, 1.0, 3.0, YU], [.23, .22, .19, .12])
    f = np.interp(o, [0, .02, .07, .15, .27, .38, .52, .68, .84, .95, 1.0],
                  [.30, .50, .72, .89, .99, 1.0, .93, .74, .46, .22, .10])
    return m_(ZB) + max(f*t*S, .5)


# govdenin oturma yuzunun ustu kanada eklenir: yuzey kesintisiz olur
OTUR = box([X(5.0), -BUYUK, m_(ZB)], [X(3.45), BUYUK, 60])
KANAT += GOVDE ^ OTUR
# kanatcik kumanda cikintilari ve uc isiklari
for k in (1, -1):
    for y in (1.9, 3.7, 5.2, 7.4):
        o = .72
        s0 = le(y) + (te(y) - le(y))*.58
        s1 = le(y) + (te(y) - le(y))*.88
        KANAT += hull_pts([(X(s), k*m_(y) + dy, zz) for s, zz, in ((s0, ust_z(y, .58) - .15),
                           (s1, ust_z(y, .88) - .15), ((s0 + s1)/2 + .05, ust_z(y, o) + .5)) for dy in (-.35, .35)])
    KANAT += hull_pts([(X(s), k*(m_(YU) + dy), m_(ZB) + z) for s in (4.05, 4.40)
                       for dy, z in ((-.6, 0), (.0, 0), (-.6, 1.3), (0, .9))])

# ------------------------------------------------------------ V kuyruk
ACI = 40.0
C40, S40 = np.cos(np.radians(ACI)), np.sin(np.radians(ACI))
OY, OZ = 2.6, 17.8                          # kuyruk duzleminin baslangici (mm)
RT = (32.5 - OZ)/S40                        # uc, yukseklik 3.25 m
M_K = [[1, 0, 0, 0], [0, C40, -S40, OY], [0, S40, C40, OZ]]     # (x, r, n) -> dunya
TK = lambda r: np.interp(r, [0, RT], [2.0, 1.3])                # dis yuz n = -TK


def yerel(m):
    return xf(m, M_K)


def plaka():
    pts = []
    for s, r in ((6.45, -4.0), (7.60, -4.0), (6.45, 0.0), (7.60, 0.0), (6.90, RT), (7.55, RT)):
        pts += [(X(s), r, 0.0), (X(s), r, -TK(max(r, 0)))]
    return yerel(hull_pts(pts))


# kok dili: solda uzun ve ince, sagda kisa ve kalin; (s0, s1, kalinlik)
# L bicimli: on yari derine iner, arka yari kisa kalir, ters yuz takilinca omuza oturur
KDIL = {1: (6.72, 7.36, 1.5), -1: (6.60, 7.02, 2.0)}
KD_B = 3.0
KD_K = 1.6                                  # dilin kisa yarisinin boyu
R0 = 1.4                                    # kuyrugun oturdugu duz kaide yuzu


def kdil_pts(k):
    """dilin (x, r) kesiti"""
    s0, s1, _ = KDIL[k]
    x0, x1 = X(s1), X(s0)
    xm, r1 = (x0 + x1)/2, R0 + .8
    return [(x0, R0 - KD_K), (xm, R0 - KD_K), (xm, R0 - KD_B), (x1, R0 - KD_B), (x1, r1), (x0, r1)]


def kuyruk_prizma(pts, n0, n1):
    return yerel(prism_xy(pts, n0, n1))


def kuyruk(k):
    m = plaka() ^ yerel(box([-90, R0, -9], [90, 60, 9]))
    kab = m - m.translate((np.array(M_K)[:, :3] @ (0, 0, .3)).tolist())
    dumen = [(X(7.22), 4.5), (X(7.28), RT - 1.4)]
    lines = (cizgi(dumen) + cizgi([(X(7.22), 4.5), (X(7.62), 4.5)])
             + cizgi([(X(7.28), RT - 1.4), (X(7.62), RT - 1.4)]))
    m -= yerel(lines.extrude(3).translate([0, 0, -3.0])) ^ kab
    # kumanda kaportalari (dis yuzde)
    for r in (7.0, 11.5):
        pts = [(X(s), r + dr, n) for s, dr, n in ((6.98, 0, -TK(r) + .2), (7.45, 0, -TK(r) + .2))
               for dr in (-.45, .45)]
        pts += [(X(7.20), r + dr, -TK(r) - .55) for dr in (-.3, .3)]
        m += yerel(hull_pts(pts))
    # uc anteni
    m += yerel(prism_xy([(X(7.40), RT - .4), (X(7.20), RT - .4), (X(7.24), RT + .7), (X(7.36), RT + .7)], -1.2, 0.0))
    if k < 0:
        m = m.mirror([0, 1, 0])
    dil = kuyruk_prizma(kdil_pts(k), -KDIL[k][2], 0.0)
    if k < 0:
        dil = dil.mirror([0, 1, 0])
    return m + dil


def kuyruk_yuva(k):
    pts = cs(kdil_pts(k)).offset(BOSLUK, JoinType.Miter, 4.0).to_polygons()[0]
    y = kuyruk_prizma(pts, -KDIL[k][2] - BOSLUK, BOSLUK)
    return y if k > 0 else y.mirror([0, 1, 0])


def kaide(k):
    f = lambda s0, s1, r, n0, n1: [(X(s), r, n) for s in (s0, s1) for n in (n0, n1)]
    q = yerel(hull_pts(f(6.48, 7.50, R0, -2.95, .8) + f(6.40, 7.62, .2, -2.95, .8) + f(6.55, 7.45, -2.3, -2.3, .2)))
    return q if k > 0 else q.mirror([0, 1, 0])


KUY = {k: kuyruk(k) for k in (1, -1)}

# ------------------------------------------------------------ pervane (3 pala) ve arka pim
XP0, ZP = X(8.15), m_(1.575)
PL, RS, RP, TP = 1.4, m_(.27), m_(.86), 1.0


def pim_pts():
    wy = 1.2
    return [(XP0 + .4, -wy), (XP0, -wy), (XP0 - PL, -wy), (XP0 - PL, wy - 1.3), (XP0 - PL + 1.3, wy), (XP0 + .4, wy)]


PIM_W = 0.85
PIM = prism_xy(pim_pts(), ZP - PIM_W, ZP + PIM_W)
PIM_Y = yuva(pim_pts(), ZP - PIM_W, ZP + PIM_W, "xy")
PIM_Y += box([XP0 - PL - .35, -1.2 - BOSLUK, ZP - PIM_W - BOSLUK], [XP0 - PL + .01, -.1 + BOSLUK, ZP + PIM_W + BOSLUK])


def pervane():
    hub = cyl((XP0 - .001, 0, ZP), (X(8.35), 0, ZP), RS, seg=64)
    sp = union([cyl((X(a), 0, ZP), (X(b), 0, ZP), m_(ra), m_(rb), 48)
                for a, b, ra, rb in ((8.35, 8.46, .27, .215), (8.46, 8.55, .215, .13), (8.55, 8.62, .13, .045))])
    iz = [(0.0, 1.8, 1.2), (.10, 3.2, 1.65), (.15, 4.8, 1.7), (.05, 6.4, 1.45), (-.2, 7.8, 1.15), (-.35, RP, .65)]
    pala = [(c - w/2, q) for c, q, w in iz] + [(c + w/2, q) for c, q, w in iz[::-1]]
    b = Manifold()
    for i in range(3):
        a = np.radians(120*i)
        q = [(v*np.cos(a) + q_*np.sin(a), ZP - v*np.sin(a) + q_*np.cos(a)) for v, q_ in pala]
        b += prism_yz(q, XP0 - TP, XP0 - .001)
    return hub + sp + b - PIM_Y


PERV = pervane()

# ------------------------------------------------------------ bos askilar
ASKI_Y = 1.95


def serit_poly(k):
    pts = [(3.80, -.12), (4.02, -.12), (4.02, -.22), (4.40, -.22), (4.40, .22), (4.02, .22), (4.02, .12), (3.80, .12)]
    return [(X(s), k*m_(ASKI_Y) + m_(dy)) for s, dy in pts]


SER_D = 0.8


def aski(k):
    z, y = m_(ZB), k*m_(ASKI_Y)
    m = prism_xy(serit_poly(k), z, z + SER_D)
    m += prism_xz(P_([(3.86, ZB + .01), (4.34, ZB + .01), (4.47, ZB - .20), (3.73, ZB - .20)]), y - .6, y + .6)
    m += prism_xz(P_([(3.72, ZB - .18), (4.48, ZB - .18), (4.53, ZB - .24), (4.46, ZB - .33), (3.73, ZB - .33),
                      (3.67, ZB - .25)]), y - 1.0, y + 1.0)
    for s in (3.85, 4.25):                  # kanca disleri
        m += cyl((X(s), y, m_(ZB - .32)), (X(s), y, m_(ZB - .42)), .6, .5, 20)
    return m


ASKI = {k: aski(k) for k in (1, -1)}

# ------------------------------------------------------------ inis takimlari
# burun takimi: sag yarida, duz yuzu kesim duzleminde
XBT, RBT = X(1.30), m_(0.23)
BT = yan([(1.18, 1.10), (1.32, 1.10), (1.35, .23), (1.25, .23)], -1.4, 0.0)
BT += yan([(1.40, 1.10), (1.52, 1.10), (1.40, .55), (1.30, .55)], -1.2, 0.0)
for a_, b_ in (((1.32, .80), (1.56, .62)), ((1.56, .62), (1.32, .40))):              # makas
    BT += yan([(a_[0], a_[1] + .05), (b_[0], b_[1] + .05), (b_[0], b_[1] - .05), (a_[0], a_[1] - .05)], -1.1, 0.0)
BT += yan([(1.16, .72), (1.40, .72), (1.40, .60), (1.16, .60)], -1.6, 0.0)
BT += cyl((XBT, -1.7, RBT), (XBT, 0, RBT), RBT, seg=48)
BT_GOBEK = cyl((XBT, -2.0, RBT), (XBT, .1, RBT), RBT*.55, seg=48)
BT -= cyl((XBT, -2.6, RBT), (XBT, -1.4, RBT), RBT*.55, seg=48) - cyl((XBT, -3, RBT), (XBT, -1, RBT), RBT*.25, seg=32)

# ana takim: tek parca, y-z duzleminde yatik basilir
SM = 4.62
XM = X(SM)
RM, WY0, WT = 2.6, 9.4, 2.4                 # teker yaricapi, ic yuzu, kalinligi
ZG = 10.35                                  # govde oturma duzlemi (mm)
AX, AZ, AL = 2.0, 1.7, 1.2                  # aks kesiti (x, z) ve boyu
DIL_G = [(-2.2, ZG - .3), (2.2, ZG - .3), (2.2, ZG + 1.3), (1.6, ZG + 1.9), (-1.6, ZG + 1.9), (-2.2, ZG + 1.3)]


def yz(pts, t=2.0):
    return prism_yz(pts, XM - t/2, XM + t/2)


def bacak(k):
    f = lambda pts: yz([(k*y, z) for y, z in pts])
    b = f([(1.0, ZG), (3.4, ZG), (9.3, 3.6), (9.3, 1.75), (7.6, 1.75), (7.6, 3.4), (1.0, ZG - 1.6)])
    b += f([(2.6, ZG - .5), (3.4, ZG - .5), (6.2, 6.3), (5.4, 6.3)])
    b += f([(8.0, RM - AZ/2), (WY0, RM - AZ/2), (WY0, RM + AZ/2), (8.0, RM + AZ/2)])
    b += f([(WY0 - .01, RM - AZ/2), (WY0 + AL, RM - AZ/2), (WY0 + AL, RM + AZ/2), (WY0 - .01, RM + AZ/2)])
    return b


TAKIM = yz([(-3.2, ZG - 1.6), (3.2, ZG - 1.6), (3.2, ZG), (-3.2, ZG)]) + bacak(1) + bacak(-1)
DIL_GM = prism_yz(DIL_G, XM - 1.0, XM + 1.0)
TAKIM += DIL_GM


def teker(k):
    a, b = sorted((k*WY0, k*(WY0 + WT)))
    t = cyl((XM, k*WY0, RM), (XM, k*(WY0 + WT - .4), RM), RM, seg=64)
    t += cyl((XM, k*(WY0 + WT - .4), RM), (XM, k*(WY0 + WT), RM), RM, RM - .35, 64)
    d = k*(WY0 + WT)                        # dis yuzde jant halkasi
    t -= cyl((XM, d - k*.25, RM), (XM, d + k, RM), RM*.60, seg=48) - cyl((XM, d - k, RM), (XM, d + 2*k, RM), RM*.30, seg=32)
    h, v, dp = AX/2 + BOSLUK, AZ/2 + BOSLUK, AL + .3
    t -= box([XM - h, k*(WY0 - 1), RM - v], [XM + h, k*(WY0 + dp), RM + v])
    t -= hull(box([XM - h - .25, k*(WY0 - .5), RM - v - .25], [XM + h + .25, k*WY0, RM + v + .25]),
              box([XM - h, k*WY0, RM - v], [XM + h, k*(WY0 + .25), RM + v]))
    return t


TEKER = {k: teker(k) for k in (1, -1)}

# ------------------------------------------------------------ govdedeki yuvalar
DIL = [[(3.72, ZB - .05), (4.22, ZB - .05), (4.22, ZB + .08), (4.18, ZB + .12), (3.72, ZB + .12)],
       [(4.46, ZB - .05), (4.72, ZB - .05), (4.72, ZB + .12), (4.46, ZB + .12)]]
DIL_M = union([yan(p, -1.1, 1.1) for p in DIL])
GOVDE -= box([X(5.02), -BUYUK, m_(ZB)], [X(3.43), BUYUK, 60])        # kanat oturma yuzu
GOVDE += DIL_M
# ana takim: karinda duz oturma ve yuva
GOVDE -= box([XM - 1.0 - .1, -3.2 - BOSLUK, 0], [XM + 1.0 + .1, 3.2 + BOSLUK, ZG])
GOVDE -= yuva([(y, z) for y, z in DIL_G], XM - 1.0, XM + 1.0, "yz", agiz=(2, ZG, 1))
for k in (1, -1):
    GOVDE += kaide(k)
for k in (1, -1):
    GOVDE -= kuyruk_yuva(k)
# arka yuz pimi
GOVDE += PIM

# ------------------------------------------------------------ kanat yuvalari
ALTTAN = (2, m_(ZB), 1)
for p in DIL:
    KANAT -= yuva(P_(p), -1.1, 1.1, agiz=ALTTAN)
for k in (1, -1):
    KANAT -= yuva(serit_poly(k), m_(ZB) - 1, m_(ZB) + SER_D, "xy")                # agiz pahsiz: omuz tam kalsin


# ------------------------------------------------------------ agirlik merkezi ve stand
def merkez(m):
    T = tris(m)
    a, b, c = T[:, 0], T[:, 1], T[:, 2]
    v = np.einsum("ij,ij->i", a, np.cross(b, c)) / 6
    return (v[:, None]*(a + b + c)/4).sum(0)/v.sum(), v.sum()


UCAK = [GOVDE, BT, KANAT, KUY[1], KUY[-1], PERV, ASKI[1], ASKI[-1], TAKIM, TEKER[1], TEKER[-1]]
tm = [merkez(m) for m in UCAK]
CG = sum(c*v for c, v in tm)/sum(v for _, v in tm)
S_CG = 4.3 - CG[0]/S

# ayak: ana takimin arkasinda, govdeye giren dil (kuyrugu da tasir)
AS = (5.12, 5.78)
ZA = 1.075
TAB_P = [(AS[0] + .07, .95), (AS[1] - .07, .95), (AS[1] - .07, 1.34), (AS[1] - .17, 1.44), (AS[0] + .07, 1.44)]
TAB_M = yan(TAB_P, -1.0, 1.0)
GOVDE -= box([X(AS[1]) - .1, -1.6, 0], [X(AS[0]) + .1, 1.6, m_(ZA)])
GOVDE -= yuva(P_(TAB_P), -1.0, 1.0, agiz=(2, m_(ZA), 1))

ZEM = 0.6                                   # taban ust yuzu (tekerler yuvaya oturur)
TL, TW, TH = 72.0, 38.0, 7.5
XT = X(3.4)
TAB = taban("ANKA", TL, TW, TH).translate([XT, 0, ZEM])
AYAK = yan([(AS[0], .05), (AS[1], .05), (AS[1], ZA), (AS[0], ZA)], -1.6, 1.6)
STAND = TAB + AYAK + TAB_M
for x, y0, y1, r in ((XBT, -1.7, 0.0, RBT), (XM, WY0, WY0 + WT, RM), (XM, -WY0 - WT, -WY0, RM)):
    h = float(np.sqrt(r*r - (r - ZEM)**2)) + BOSLUK
    STAND -= box([x - h, y0 - BOSLUK, 0.0], [x + h, y1 + BOSLUK, ZEM + 5])

# ------------------------------------------------------------ govde yarilari ve kamalar
GL = GOVDE ^ box([-BUYUK, 0, -BUYUK], [BUYUK, BUYUK, BUYUK])
GR = (GOVDE ^ box([-BUYUK, -BUYUK, -BUYUK], [BUYUK, 0, BUYUK])) + BT

KD = 1.5
KAMALAR, KAMA_P = [], []
# on kama yatik (3.2 x 1.8), arka kama dik (2.2 x 2.6): birbirinin yuvasina girmez
for s_, z_, w, h, yon in ((1.55, 1.75, 3.2, 1.8, 1), (6.15, 1.58, 2.2, 2.6, -1)):
    x, z, a, b = X(s_), m_(z_), w/2, h/2
    pts = [(x - a, z - b), (x + a, z - b), (x + a, z + b - .8), (x + a - .8, z + b), (x - a, z + b)]
    if yon < 0:
        pts = [(2*x - px, pz) for px, pz in pts]
    GL -= yuva(pts, 0, KD, agiz=(1, 0, 1))
    GR -= yuva(pts, -KD, 0, agiz=(1, 0, -1))
    KAMALAR.append(prism_xz(pts, -KD + .1, KD - .1))
    KAMA_P.append((x, z, pts))
KAMA = union(KAMALAR)

P = {"1_govde_sol": GL, "2_govde_sag": GR, "3_kanat": KANAT, "4_kuyruk_sol": KUY[1], "5_kuyruk_sag": KUY[-1],
     "6_pervane": PERV, "7_askilar": ASKI[1] + ASKI[-1], "8_ana_takim": TAKIM, "9_tekerler": TEKER[1] + TEKER[-1],
     "10_stand": STAND, "11_govde_kamalari": KAMA}

# ------------------------------------------------------------ boya
GRI, ACIK, KOYU, SIYAH, BEYAZ, KIRMIZI, ANTRASIT, CAM = "gri", "acik", "koyu", "siyah", "beyaz", "kirmizi", "antrasit", "cam"
renkler = {GRI: (0.36, 0.40, 0.43), ACIK: (0.45, 0.48, 0.51), KOYU: (0.085, 0.095, 0.11), SIYAH: (0.012, 0.012, 0.014),
           BEYAZ: (0.80, 0.81, 0.82), KIRMIZI: (0.55, 0.015, 0.012), ANTRASIT: (0.05, 0.055, 0.065),
           CAM: (0.006, 0.012, 0.022)}

dis_kabuk = loft(ST, -0.2) - loft(ST, 0.35)


def iki_yan(c, sm, z):
    """(0,0) ortali yazi; iki yanda (sm, z) noktasinda disaridan duz okunur"""
    q = lambda d: d.translate([X(sm), m_(z)]).extrude(30.0).rotate([90, 0, 0])
    x0, y0, x1, y1 = c.bounds()
    d = c.translate([-(x0 + x1)/2, -(y0 + y1)/2])
    sol = q(d.mirror([1, 0])).translate([0, 30 + m_(.2), 0])
    return sol + q(d).translate([0, -m_(.2), 0])


numara = iki_yan(yazi("016", 2.4, .15)[0], 1.95, 1.40) ^ dis_kabuk
uyari = Manifold()
for metin, z in (("TEHL\u0130KE / DANGER", 1.44),):
    uyari += iki_yan(yazi(metin, .7, .05)[0], 7.20, z)
uyari ^= dis_kabuk
ok_ = union([yan([(7.70, 1.44), (7.82, 1.52), (7.82, 1.36)], -60, 60)]) ^ dis_kabuk


def halka(r, sm=5.55, z=1.52):              # govde yaninda daire (metre)
    d = cyl((X(sm), -20, m_(z)), (X(sm), 20, m_(z)), m_(r), seg=48)
    return (d - box([-BUYUK, -m_(.2), -BUYUK], [BUYUK, m_(.2), BUYUK])) ^ dis_kabuk


lens_m = union([ball(c, r + .25, 24) for c, r in LENS])
taret_m = ball((XK, 0, ZK), RK + .3, 40) - box([-BUYUK, -BUYUK, m_(.99)], [BUYUK, BUYUK, BUYUK])
sar_m = SAR.translate([0, 0, -.05]) - loft(ST, -.05)
kubbe_m = box([X(6.65), -2, 0], [X(6.00), 2, m_(.99)])
govde_boya = [(GRI, None), (CAM, lens_m), (ACIK, taret_m), (KOYU, sar_m), (ACIK, kubbe_m),
              (SIYAH, numara), (KIRMIZI, uyari + ok_), (BEYAZ, halka(.135) - halka(.07)), (KIRMIZI, halka(.20))]
lastik_b = cyl((XBT, -3, RBT), (XBT, 3, RBT), RBT + .1) - cyl((XBT, -4, RBT), (XBT, 4, RBT), RBT*.55)
takim_b = box([X(1.75), -3, -1], [X(1.05), 3, m_(.95)])
P_boya = {"1_govde_sol": govde_boya,
          "2_govde_sag": govde_boya + [(SIYAH, lastik_b), (BEYAZ, BT_GOBEK), (KOYU, takim_b)]}
uc_k = box([-BUYUK, m_(YU) - .65, m_(ZB) + .4], [BUYUK, BUYUK, 60])
P_boya["3_kanat"] = [(GRI, None), (ACIK, uc_k + uc_k.mirror([0, 1, 0]))]


def bayrak(k):
    """ay yildiz iki yanda da gonder tarafi buruna bakar (fotograftaki gibi)"""
    r0, boy, en = 14.6, 2.6, 3.9
    cx, cr = X(7.035), r0 + boy/2
    alan = CrossSection.square([en, boy]).translate([cx - en/2, r0])
    R = boy*.33
    daire = lambda x, y, r: CrossSection.circle(r, 40).translate([x, y])
    a = cx + en*.12
    ay = daire(a, cr, R) - daire(a - R*.3, cr, R*.8)
    yld = cs([(a - R*1.35 + R*(.55 if i % 2 == 0 else .22)*np.cos(np.radians(36*i)),
               cr + R*(.55 if i % 2 == 0 else .22)*np.sin(np.radians(36*i))) for i in range(10)])
    f = lambda c: yerel(c.extrude(1.0).translate([0, 0, -TK(r0 + boy/2) - .75]))
    out = f(ay + yld), f(alan)
    return out if k > 0 else tuple(o.mirror([0, 1, 0]) for o in out)


for ad, k in (("4_kuyruk_sol", 1), ("5_kuyruk_sag", -1)):
    ay, al = bayrak(k)
    P_boya[ad] = [(GRI, None), (BEYAZ, ay), (KIRMIZI, al)]
gobek = cyl((-BUYUK, 0, ZP), (BUYUK, 0, ZP), RS + .02, seg=64)
uc = box([-BUYUK]*3, [BUYUK]*3) - cyl((-BUYUK, 0, ZP), (BUYUK, 0, ZP), RP - 1.1)
P_boya["6_pervane"] = [(SIYAH, None), (BEYAZ, uc)]
P_boya["7_askilar"] = [(GRI, None), (KOYU, box([-BUYUK, -BUYUK, -BUYUK], [BUYUK, BUYUK, m_(ZB) - 2.0]))]
P_boya["8_ana_takim"] = [(ACIK, None)]
jant = union([cyl((XM, -30, RM), (XM, 30, RM), RM*.60, seg=48)])
P_boya["9_tekerler"] = [(SIYAH, None), (BEYAZ, jant)]
P_boya["11_govde_kamalari"] = [(GRI, None)]
P_boya["10_stand"] = [(ANTRASIT, None),
                      (BEYAZ, box([-BUYUK, -BUYUK, ZEM - TH - 1], [BUYUK, -TW/2 - .02, ZEM - .2]))]

# ------------------------------------------------------------ baski yonleri ve gorunum
I = np.eye(3)
Rx, Ry = (lambda a: rot((1, 0, 0), a)), (lambda a: rot((0, 1, 0), a))
orient = {"1_govde_sol": Rx(90), "2_govde_sag": Rx(-90), "3_kanat": I, "4_kuyruk_sol": Rx(180 - ACI),
          "5_kuyruk_sag": Rx(ACI - 180), "6_pervane": Ry(90), "7_askilar": [Rx(180), Rx(180)],
          "8_ana_takim": Ry(90), "9_tekerler": [Rx(90), Rx(90)], "10_stand": I, "11_govde_kamalari": [I, I]}
patlat = {"1_govde_sol": [0, 14, -4], "2_govde_sag": [0, -14, -4], "3_kanat": [0, 0, 24],
          "4_kuyruk_sol": [-4, 30, 14], "5_kuyruk_sag": [-4, -30, 14], "6_pervane": [-22, 0, -4],
          "7_askilar": [0, 0, 8], "8_ana_takim": [0, 0, -20], "9_tekerler": [0, 0, -20], "10_stand": [0, 0, -40],
          "11_govde_kamalari": [0, 0, -4]}
ex, ey, ez = (1, 0, 0), (0, 1, 0), (0, 0, 1)
kesitler = [
    ("gövde kamaları (yan)", (X(1.55), 0.8, m_(1.75)), ey, ex, 5, ["11_govde_kamalari", "1_govde_sol"]),
    ("gövde dili - kanat (yan)", (X(4.2), .5, m_(ZB)), ey, ex, 9, ["1_govde_sol", "3_kanat"]),
    ("kuyruk dili (önden)", (X(6.85), 2.0, 18.5), ex, ey, 6, ["4_kuyruk_sol", "1_govde_sol"]),
    ("pervane pimi (üstten)", (XP0, 0.0, ZP), ez, ex, 5, ["1_govde_sol", "6_pervane", "2_govde_sag"]),
    ("ana takım dili (önden)", (XM, 0.0, ZG), ex, ey, 6, ["8_ana_takim", "1_govde_sol", "2_govde_sag"]),
    ("teker - aks (üstten)", (XM, WY0, RM), ez, ex, 5, ["8_ana_takim", "9_tekerler"]),
    ("askı şeridi - kanat", (X(4.1), m_(ASKI_Y), m_(ZB)), ex, ey, 6, ["7_askilar", "3_kanat"]),
    ("stand ayağı (yan)", (X(5.45), .5, m_(1.2)), ey, ex, 7, ["10_stand", "1_govde_sol"]),
]

if __name__ == "__main__":
    kok = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    aktar(kok, dict(model="anka", parts=P, orient=orient, boyalar=P_boya, renkler=renkler, patlat=patlat,
                    kesitler=kesitler,
                    gorunum=dict(ad="anka", merkez=[0.0, 0.0, 14.0], boy=175.0, stand=["10_stand"],
                                 dosya="0_anka_tamami")))
    sm, sa = X(SM), X(1.30)
    print(f"agirlik merkezi: s={S_CG:.2f} m, y={CG[1]:.2f} mm; burun tekeri s=1.30, ana tekerler s={SM}; "
          f"burun tekerine binen yuk %{100*(CG[0] - sm)/(sa - sm):.0f}")
    hepsi = union(UCAK).bounding_box()
    print(f"aciklik {hepsi[4]-hepsi[1]:.1f} mm, boy {hepsi[3]-hepsi[0]:.1f} mm, yukseklik {hepsi[5]-hepsi[2]:.1f} mm")
