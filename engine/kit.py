import math, random, os
import numpy as np
import cairocffi as cairo
from rig import *

FW, FH = 1080, 1920
ANTON = "Anton"
BROWN = hexc('#3a2418'); GREY = hexc('#e3e4ea')

def make_chunks(total, prefix, size=9.5):
    DUR = {}; ORDER = []; OFF = {}
    a = 0.0; k = 0
    while a < total - 1e-6:
        nm = '%s%d' % (prefix, k); d = min(size, total - a); DUR[nm] = d; ORDER.append(nm); OFF[nm] = a; a += d; k += 1
    return DUR, ORDER, OFF

def kf(t, keys):
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1: return lerp(v0, v1, eio((t - t0) / (t1 - t0)))
    return keys[-1][1]

def rect(ctx, x, y, w, h, c, a=1.0):
    ctx.new_path(); ctx.rectangle(x, y, w, h); setc(ctx, c, a); ctx.fill()

def rrect(ctx, x, y, w, h, r, c, a=1.0):
    r = min(r, w / 2, h / 2)
    ctx.new_path(); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); ctx.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi); ctx.close_path(); setc(ctx, c, a); ctx.fill()

def star(ctx, x, y, r, col, a=1.0):
    if r <= 0 or a <= 0: return
    ctx.new_path(); ctx.move_to(x, y - r); ctx.line_to(x + r * 0.25, y - r * 0.25); ctx.line_to(x + r, y); ctx.line_to(x + r * 0.25, y + r * 0.25)
    ctx.line_to(x, y + r); ctx.line_to(x - r * 0.25, y + r * 0.25); ctx.line_to(x - r, y); ctx.line_to(x - r * 0.25, y - r * 0.25); ctx.close_path(); setc(ctx, col, a); ctx.fill()

def atext(ctx, s, x, y, size, col, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    ex = ctx.text_extents(s); ctx.move_to(-ex[2] / 2 - ex[0], 0)
    ctx.text_path(s); setc(ctx, hexc('#000000'), 0.5 * a); ctx.set_line_width(size * 0.12); ctx.stroke_preserve(); setc(ctx, col, a); ctx.fill()
    ctx.restore()

def mouthing(t): return 'o' if int(t * 7) % 2 else 'flat'

def candle(ctx, x, base_y, h, w=22, a=1.0, drips=3, rot=0.0, drip=None, seed=0):
    if h <= 1 or a <= 0.01: return (x + math.sin(rot) * (h + 8), base_y - math.cos(rot) * (h + 8))
    ctx.save(); ctx.translate(x, base_y); ctx.rotate(rot)
    rrect(ctx, -w / 2, -h, w, h, 4, hexc('#f4ead2'), a)
    rect(ctx, -w / 2 + 3, -h + 3, 4, h - 6, hexc('#ffffff'), 0.4 * a)
    rect(ctx, w / 2 - 5, -h + 3, 3, h - 6, hexc('#cdbd9c'), 0.45 * a)
    rnd = random.Random(seed)
    for k in range(drips):
        dx = rnd.uniform(-w / 2 + 3, w / 2 - 4); dl = rnd.uniform(5, max(6, min(26, h * 0.5)))
        rrect(ctx, dx - 2.5, -h + 2, 5, dl, 2.5, hexc('#fbf3e0'), a)
    if drip is not None and 0 <= drip < 1:
        dl = 4 + max(0, h - 12) * eout(drip)
        rrect(ctx, w / 2 - 8, -h + 1, 5.5, dl, 2.7, hexc('#fffdf5'), a)
        circle(ctx, w / 2 - 5.2, -h + 1 + dl, 3.6, hexc('#fffdf5'), a)
    ctx.new_path(); ctx.save(); ctx.translate(0, -h + 1); ctx.scale(w / 2, 4); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#fff8e8'), a); ctx.fill()
    line(ctx, [(0, -h), (1, -h - 8)], 2.5, hexc('#2a1a10'), a)
    ctx.restore()
    return (x + math.sin(rot) * (h + 8), base_y - math.cos(rot) * (h + 8))

def flame(ctx, x, y, s, t, seed=0.0, bend=0.0):
    if s <= 0.02: return
    fl = 1 + 0.08 * math.sin(t * 17 + seed) + 0.05 * math.sin(t * 31 + seed * 2)
    hgt = 34 * s * fl; wid = 11 * s
    tipx = x + bend * 26 * s + 3 * math.sin(t * 9 + seed) * s
    def tear(sc, col, a):
        ctx.new_path(); ctx.move_to(x, y + 4 * s)
        ctx.curve_to(x - wid * sc * 1.3, y, x - wid * sc, y - hgt * sc * 0.55, tipx, y - hgt * sc)
        ctx.curve_to(x + wid * sc, y - hgt * sc * 0.55, x + wid * sc * 1.3, y, x, y + 4 * s); ctx.close_path(); setc(ctx, hexc(col), a); ctx.fill()
    tear(1.0, '#ff8a3d', 0.95); tear(0.72, '#ffc24a', 1.0); tear(0.42, '#fff6d6', 1.0)
    circle(ctx, x, y + 1 * s, 3.2 * s, hexc('#6fa8ff'), 0.6)

def smoke(ctx, x, y, dt):
    if not (0 <= dt < 1.7): return
    for k in range(7):
        ph = dt - k * 0.12
        if ph < 0: continue
        yy = y - ph * 75; xx = x + 11 * math.sin(ph * 5 + k)
        circle(ctx, xx, yy, 4 + ph * 10, hexc('#c9ccd3'), 0.42 * max(0, 1 - ph / 1.45))

def bez(A, B, s, lift):
    mx_, my_ = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2 - lift
    return ((1 - s) ** 2 * A[0] + 2 * (1 - s) * s * mx_ + s * s * B[0], (1 - s) ** 2 * A[1] + 2 * (1 - s) * s * my_ + s * s * B[1])

def wisp(ctx, A, B, p, sc=1.0):
    if not (0 < p < 1): return None
    lift = 45 + 0.25 * math.hypot(B[0] - A[0], B[1] - A[1])
    q = eio(p)
    for i in range(16, 0, -1):
        s_ = q - i * 0.022
        if s_ < 0: continue
        x, y = bez(A, B, s_, lift); al = (1 - i / 17) ** 1.4
        circle(ctx, x, y, (1.8 + 5 * (1 - i / 17)) * sc, hexc('#ffb347'), 0.6 * al)
    x, y = bez(A, B, q, lift)
    glow(ctx, x, y, 30 * sc, hexc('#ffcf70'), 0.75)
    circle(ctx, x, y, 6 * sc, hexc('#fff6d6'), 1.0)
    return (x, y)

def burst(ctx, x, y, q, sc=1.0):
    if not (0 <= q < 1): return
    ctx.new_path(); ctx.arc(x, y, (8 + 48 * eout(q)) * sc, 0, 6.3); ctx.set_line_width(3.2 * sc); setc(ctx, hexc('#ffd27a'), 0.85 * (1 - q)); ctx.stroke()
    for i in range(8):
        ang = i / 8 * 6.283 + 0.4; r = (10 + 44 * eout(q)) * sc
        star(ctx, x + math.cos(ang) * r, y + math.sin(ang) * r, 5.5 * sc * (1 - q), hexc('#fff3c4'), 1 - q)

def wind_streaks(ctx, t, t0, dirn, label, yc):
    dt = t - t0
    if not (0 <= dt < 1.6): return
    k = dt / 1.6; env = math.sin(math.pi * k)
    rnd = random.Random(int(t0 * 10))
    for i in range(11):
        y = yc + rnd.uniform(-120, 120)
        xc = (lerp(-300, FW + 300, k) if dirn > 0 else lerp(FW + 300, -300, k)) + rnd.uniform(-170, 170)
        ln = rnd.uniform(180, 340)
        ctx.new_path(); ctx.move_to(xc - dirn * ln / 2, y)
        ctx.curve_to(xc - dirn * ln / 6, y - 26, xc + dirn * ln / 6, y + 26, xc + dirn * ln / 2, y - 8)
        ctx.set_line_width(rnd.uniform(2, 5)); setc(ctx, hexc('#cfe6ff'), 0.55 * env); ctx.stroke()
    for i in range(18):
        x = (lerp(-200, FW + 200, k) if dirn > 0 else lerp(FW + 200, -200, k)) + rnd.uniform(-300, 300)
        y = yc + rnd.uniform(-170, 170) + 16 * math.sin(t * 8 + i)
        circle(ctx, x, y, rnd.uniform(2.4, 4.8), hexc('#a9c2e2'), 0.6 * env)
    tx = lerp(FW * 0.22, FW * 0.78, k) if dirn > 0 else lerp(FW * 0.78, FW * 0.22, k)
    atext(ctx, label, tx, yc - 190, 66, hexc('#dcefff'), min(1, env * 1.6), rot=-0.04 * dirn)

def alive(d, t, seed=0.0):
    p = dict(d['pose']); p['lean'] = p.get('lean', 0) + 0.015 * math.sin(t * 2.4 + seed); d['pose'] = p
    if (t * 0.45 + seed * 0.37) % 1.0 < 0.035 and not d.get('eyes_closed'): d['eyes_closed'] = True
    return d


def cam_conv(CAM, t, floor):
    def conv(z, x, fy): return z, x, floor - (fy - FH / 2) / z
    if t <= CAM[0][0]: return conv(*CAM[0][1:])
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0))
            return conv(lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k))
    return conv(*CAM[-1][1:])

def vignette(ctx, k=0.5):
    gr = cairo.RadialGradient(FW / 2, FH / 2, 520, FW / 2, FH / 2, 1200); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0.02, k)
    ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source(gr); ctx.fill()

def darkmask(ctx, M, z, dark, lights, t=0.0):
    s_ = 0.5
    mask = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(FW * s_), int(FH * s_))
    mc = cairo.Context(mask); mc.set_source_rgba(0.01, 0.01, 0.035, dark); mc.paint()
    mc.set_operator(cairo.OPERATOR_DEST_OUT)
    for (wx, wy, R, st) in lights:
        if st <= 0.01 or R <= 1: continue
        X, Y = M(wx, wy); r = R * z * s_
        gr = cairo.RadialGradient(X * s_, Y * s_, 0, X * s_, Y * s_, r)
        gr.add_color_stop_rgba(0, 0, 0, 0, 1); gr.add_color_stop_rgba(0.45, 0, 0, 0, 0.72); gr.add_color_stop_rgba(1, 0, 0, 0, 0)
        mc.set_source(gr); mc.paint_with_alpha(min(1, st))
    ctx.save(); ctx.scale(1 / s_, 1 / s_); ctx.set_source_surface(mask); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()

def warmglow(ctx, x, y, r, a, col=(1.0, 0.62, 0.25)):
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.RadialGradient(x, y, 0, x, y, r); gr.add_color_stop_rgba(0, col[0], col[1], col[2], a); gr.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(gr); ctx.paint(); ctx.restore()

def captions(ctx, t, q1, q2, t1, t2, tend, col2='#ffd27a'):
    a1 = sstep(t1, t1 + 0.4, t) * (1 - sstep(tend, tend + 0.6, t)); a2 = sstep(t2, t2 + 0.5, t) * (1 - sstep(tend, tend + 0.6, t))
    if q1: atext(ctx, q1, FW / 2, 330, 64, hexc('#ffffff'), a1)
    if q2: atext(ctx, q2, FW / 2, 420, 64, hexc(col2), a2)

def thesis(ctx, t, t0, l1, l2, l3, small):
    b1 = sstep(t0, t0 + 0.6, t); b2 = sstep(t0 + 1.2, t0 + 1.8, t); b3 = sstep(t0 + 2.4, t0 + 3.0, t)
    atext(ctx, l1, FW / 2, 330, 68, hexc('#ffffff'), b1)
    atext(ctx, l2, FW / 2, 450, 84, hexc('#ffd27a'), b2)
    if l3: atext(ctx, l3, FW / 2, 548, 84, hexc('#ffd27a'), b2)
    if small: text_center(ctx, small, FW / 2, 632 if l3 else 540, 38, (1, 1, 1, 0.92), b3, weight=cairo.FONT_WEIGHT_NORMAL)

def label(ctx, s, x, y, size, col, a=1.0, bg='#151a30'):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    ex = ctx.text_extents(s); w = ex[2] + size * 0.6; h = size * 1.25
    rrect(ctx, x - w / 2, y - h * 0.78, w, h, size * 0.3, hexc(bg), 0.85 * a)
    ctx.move_to(x - ex[2] / 2 - ex[0], y); ctx.text_path(s); setc(ctx, hexc(col), a); ctx.fill()

_grain = []
def grain(ctx, fr):
    if not _grain:
        rng = np.random.default_rng(5)
        for k in range(6):
            n = rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
            a = np.zeros((H // 2, W // 2, 4), np.uint8); a[..., 0] = n; a[..., 1] = n; a[..., 2] = n; a[..., 3] = 255
            buf = bytearray(a.tobytes()); _grain.append((cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W // 2, H // 2), buf))
    ctx.save(); ctx.scale(2, 2); ctx.set_source_surface(_grain[fr % 6][0]); ctx.paint_with_alpha(0.035); ctx.restore()

def fadeout(ctx, t, total):
    if t > total - 1.0: ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, (t - (total - 1.0)) / 1.0); ctx.fill()
