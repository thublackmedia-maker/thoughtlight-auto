import math, random
import numpy as np
import cairocffi as cairo
from rig import *

FW, FH = 1080, 1920
U = 66
FLOOR = 1350
TOTAL = 38.0
DUR = {}; ORDER = []; OFF = {}
_a = 0.0; _k = 0
while _a < TOTAL - 1e-6:
    nm = 'cn%d' % _k; d = min(9.5, TOTAL - _a); DUR[nm] = d; ORDER.append(nm); OFF[nm] = _a; _a += d; _k += 1

ANTON = "Anton"
BROWN = hexc('#3a2418'); GREY = hexc('#e3e4ea')
MOMC = hexc('#c8607a'); SONC = hexc('#3d7cc4'); DAUC = hexc('#e9a23b'); GKC = hexc('#5fbf8f')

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

# ---------------- story timeline ----------------
RELIGHT = [(1.8, 'son'), (2.6, 'dau'), (5.0, 'son'), (7.4, 'dau'), (10.2, 'dau'), (13.0, 'son')]
OUT = [(4.0, 'son'), (6.5, 'dau'), (9.4, 'dau'), (12.1, 'son')]
GUSTS = [(3.5, 1, 'BULLIES', 'son'), (6.0, -1, 'EXAMS', 'dau'), (8.9, -1, 'HEARTBREAK', 'dau'), (11.6, 1, 'LOST JOB', 'son'), (19.3, 1, 'LONELY', 'mom')]
GROW = (5.5, 8.6, 11.4)
LIT0 = {'son': 1.8, 'dau': 2.6}
KX0 = {'son': 370, 'dau': 710}
LEAVE = {'son': 14.5, 'dau': 14.7}
RET = 24.9            # mom's flame relit by her children
DOOR_X = 120

def mom_height(t):
    h = 116.0
    for (tr, who) in RELIGHT:
        h -= (6 if tr < 3 else 18) * sstep(tr, tr + 0.7, t)
    h -= 10 * sstep(14.0, 18.5, t)
    h -= 6 * sstep(19.5, 21.2, t)
    h += 84 * sstep(25.0, 26.8, t)
    return h

def mom_flame(t):
    if t < 0.42: return 0.0
    f = sstep(0.42, 0.6, t) * (0.55 + 0.45 * clamp((mom_height(t) - 20) / 96))
    if t > 19.6: f *= 1 - 0.85 * sstep(19.6, 21.2, t)
    if t > RET: f = max(f, 1.35 * sstep(RET, RET + 0.15, t) - 0.25 * sstep(RET + 0.3, RET + 1.4, t))
    return f

def child_flame(who, t):
    lit = LIT0[who]
    if t < lit: return 0.0
    f = sstep(lit, lit + 0.15, t)
    for (to, w) in OUT:
        if w != who: continue
        relit = min([tr for (tr, ww) in RELIGHT if ww == who and tr > to], default=999)
        if to <= t < relit: f = 1 - sstep(to, to + 0.18, t)
        elif relit <= t < relit + 0.2: f = sstep(relit, relit + 0.15, t)
    return f

def kid_scale(who, t):
    if who == 'son': return kf(t, [(0, 0.46), (5.4, 0.46), (5.6, 0.62), (8.5, 0.62), (8.7, 0.8), (11.3, 0.8), (11.5, 1.0)])
    return kf(t, [(0, 0.44), (5.4, 0.44), (5.6, 0.6), (8.5, 0.6), (8.7, 0.78), (11.3, 0.78), (11.5, 0.95)])

MOMX = [(0, 520), (1.2, 520), (1.55, 463), (2.05, 463), (2.3, 617), (2.85, 617), (3.2, 540), (4.35, 540), (4.75, 463), (5.45, 463), (5.85, 540),
        (6.85, 540), (7.15, 611), (7.85, 611), (8.2, 540), (9.6, 540), (9.9, 604), (10.65, 604), (11.0, 540), (12.35, 540), (12.7, 485), (13.4, 485),
        (13.95, 560)]
def mom_x(t): return kf(t, MOMX)

def mom_face(t):
    if t < 1.2: return 1
    if t >= 13.95: return -1
    v = mom_x(t + 0.05) - mom_x(t - 0.05)
    if abs(v) > 1.0: return 1 if v > 0 else -1
    for (tr, who) in RELIGHT:
        if tr - 0.7 < t < tr + 0.6: return 1 if KX0[who] > mom_x(t) else -1
    return 1 if mom_x(t) >= 540 else -1

# ---------------- props ----------------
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

def bend_at(t):
    b = 0.0
    for (t0, dirn, lab, who) in GUSTS:
        dt = t - t0
        if 0 <= dt < 1.6: b += dirn * 0.9 * math.sin(math.pi * dt / 1.6)
    return b

# ---------------- characters ----------------
def alive(d, t, seed=0.0):
    p = dict(d['pose']); p['lean'] = p.get('lean', 0) + 0.015 * math.sin(t * 2.4 + seed); d['pose'] = p
    if (t * 0.45 + seed * 0.37) % 1.0 < 0.035 and not d.get('eyes_closed'): d['eyes_closed'] = True
    return d

def aging(t): return sstep(5.0, 16.0, t)

def mom_fig(t, x, **kw):
    g = aging(t)
    d = dict(x=x, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.04 + 0.12 * g), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0),
             hair=('bun', mixc(BROWN, GREY, g)), mouth='smile', brow='flat', glasses=g > 0.6)
    d.update(kw); return alive(d, t, 0.7)

def son_fig(t, x, **kw):
    s = kid_scale('son', t)
    d = dict(x=x, ground=FLOOR, u=U * s, f=1, pose=dict(STAND), coat=SONC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='flat',
             headr=1.12 if s < 0.7 else 1.0)
    d.update(kw); return alive(d, t, 1.9)

def dau_fig(t, x, **kw):
    s = kid_scale('dau', t)
    d = dict(x=x, ground=FLOOR, u=U * s, f=-1, pose=dict(STAND), coat=DAUC, skirt=True, skirt_len=0.15, buttons=(0, 0), hair=('pony', BROWN), mouth='smile', brow='flat',
             headr=1.12 if s < 0.7 else 1.0)
    d.update(kw); return alive(d, t, 3.1)

CROUCH = dict(lean=0.3, head=0.25, bl=(-0.25, 1.1), fl=(0.8, 1.6), ba=(-0.12, 0.2), fa=(0.12, 0.25))
KNEEL = dict(lean=0.22, head=0.1, bl=(-0.1, 1.5), fl=(1.3, 1.3), ba=(-0.12, 0.2), fa=(0.12, 0.25))
SEAT = dict(lean=0.25, head=0.35, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.4, 0.4), fa=(0.6, 0.5))
SEAT_HIP = (585, FLOOR - 69)

def kid_fig(who, t, x):
    s = kid_scale(who, t)
    lv = LEAVE[who]
    base = son_fig if who == 'son' else dau_fig
    f = (1 if who == 'son' else -1) if t < lv else -1
    d = base(t, x, f=f)
    out_now = child_flame(who, t) < 0.5 and t > LIT0[who]
    if t > lv and x > 111: d['pose'] = walk_pose(t * 5.2, amp=0.5)
    lift = 0.0
    for (tr, w) in RELIGHT:
        if w == who: lift = max(lift, sstep(tr - 0.6, tr - 0.35, t) * (1 - sstep(tr + 0.2, tr + 0.5, t)))
    low = 0.15 if out_now else 0.0
    d['fa_t'] = (lambda sk, lift=lift, low=low: (sk['sh'][0] + sk['f'] * lerp(0.8, 0.95, lift) * sk['u'], sk['sh'][1] + (lerp(0.95, 0.25, lift) + low) * sk['u']))
    if 13.9 < t < lv:
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.75 * sk['u'], sk['sh'][1] - 0.95 * sk['u'] + 8 * math.sin(t * 12)))
    if t > lv:
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] + 0.28 * sk['u']))
        d['mouth'] = 'flat'; d['pose'] = dict(d['pose'], head=0.3)
    if out_now:
        d['mouth'] = 'sad'; d['brow'] = 'sad'; d['pose'] = dict(d['pose'], head=0.4, lean=0.1)
    d['alpha'] = clamp((x - 110) / 60)
    return d, out_now

# ---------------- set ----------------
def chair(ctx, x0, facing):
    # seat from x0..x0+80; backrest on the side opposite to facing
    rect(ctx, x0, FLOOR - 72, 82, 10, hexc('#6b4a30'))
    bx = x0 + 72 if facing < 0 else x0
    rect(ctx, bx, FLOOR - 196, 10, 196, hexc('#4a3226'))
    rect(ctx, bx - 2, FLOOR - 196, 14, 10, hexc('#6b4a30'))
    ox = x0 if facing < 0 else x0 + 72
    rect(ctx, ox, FLOOR - 62, 10, 62, hexc('#4a3226'))

def room(ctx, t, dopen, dcol):
    vgrad(ctx, -600, FLOOR, hexc('#151b36'), hexc('#20284c'), -700, 1800)
    for i in range(-6, 15):
        rect(ctx, i * 110, -600, 3, FLOOR + 600, hexc('#28305a'), 0.35)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#1a2040'))
    rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#33395e'))
    # window + moon
    rect(ctx, 690, 640, 230, 280, hexc('#0b1030')); glow(ctx, 805, 760, 240, hexc('#9fb8ff'), 0.14)
    circle(ctx, 840, 720, 34, hexc('#e8ecff'), 0.9); circle(ctx, 856, 712, 31, hexc('#0b1030'))
    for i in range(12):
        rnd = random.Random(i); circle(ctx, rnd.uniform(700, 910), rnd.uniform(650, 900), 1.5, hexc('#ffffff'), 0.6)
    rect(ctx, 800, 640, 8, 280, hexc('#3a2a40')); rect(ctx, 690, 776, 230, 8, hexc('#3a2a40'))
    rect(ctx, 680, 630, 250, 12, hexc('#3a2a40')); rect(ctx, 680, 918, 250, 14, hexc('#3a2a40'))
    # family frames
    for i, (x, y) in enumerate([(300, 760), (410, 700), (520, 770)]):
        rect(ctx, x - 44, y - 36, 88, 72, hexc('#6b4a30')); rect(ctx, x - 36, y - 28, 72, 56, hexc('#2a2f48'))
        for k in range(i + 2): circle(ctx, x - 20 + k * 14, y - 4, 6, hexc('#3d86f0'), 0.8)
    # door (left)
    rect(ctx, DOOR_X - 86, FLOOR - 304, 172, 304, hexc('#3a2a22'))
    rect(ctx, DOOR_X - 74, FLOOR - 292, 148, 292, hexc('#07080f'))
    if dopen > 0:
        g = cairo.LinearGradient(0, FLOOR - 292, 0, FLOOR)
        g.add_color_stop_rgba(0, dcol[0], dcol[1], dcol[2], 0.75 * dopen); g.add_color_stop_rgba(1, dcol[0], dcol[1], dcol[2], dopen)
        ctx.new_path(); ctx.rectangle(DOOR_X - 74, FLOOR - 292, 148, 292); ctx.set_source(g); ctx.fill()
    lw = 148 * (1 - 0.82 * dopen)
    rect(ctx, DOOR_X - 74, FLOOR - 292, lw, 292, hexc('#56392a'))
    if lw > 30:
        rect(ctx, DOOR_X - 74 + lw * 0.14, FLOOR - 270, lw * 0.72, 110, hexc('#4a3024')); rect(ctx, DOOR_X - 74 + lw * 0.14, FLOOR - 140, lw * 0.72, 110, hexc('#4a3024'))
    circle(ctx, DOOR_X - 74 + lw - 16, FLOOR - 140, 6, hexc('#c9a35a'))
    # floor
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800)
    rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    for i in range(18): line(ctx, [(-500 + i * 140, FLOOR + 4), (-900 + i * 200, 2200)], 2, hexc('#3a2e48'), 0.6)
    if dopen > 0:
        ctx.new_path(); ctx.move_to(DOOR_X - 74, FLOOR + 2); ctx.line_to(DOOR_X + 74, FLOOR + 2); ctx.line_to(DOOR_X + 520, FLOOR + 260); ctx.line_to(DOOR_X - 40, FLOOR + 260); ctx.close_path()
        g = cairo.LinearGradient(DOOR_X, FLOOR, DOOR_X + 200, FLOOR + 260)
        g.add_color_stop_rgba(0, dcol[0], dcol[1], dcol[2], 0.35 * dopen); g.add_color_stop_rgba(1, dcol[0], dcol[1], dcol[2], 0)
        ctx.set_source(g); ctx.fill()
    # table with plates, chairs
    rect(ctx, 670, FLOOR - 128, 220, 14, hexc('#6b4a30')); rect(ctx, 682, FLOOR - 114, 10, 114, hexc('#4a3226')); rect(ctx, 868, FLOOR - 114, 10, 114, hexc('#4a3226'))
    for px in (712, 780, 848):
        ctx.new_path(); ctx.save(); ctx.translate(px, FLOOR - 131); ctx.scale(24, 5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#e9e4da'), 0.95); ctx.fill()
        ctx.new_path(); ctx.save(); ctx.translate(px, FLOOR - 132); ctx.scale(13, 2.5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#cfc8b8'), 0.95); ctx.fill()
    chair(ctx, 545, -1)          # mom's chair, turned to face the door
    chair(ctx, 905, -1)

# ---------------- camera: (t, zoom, cx, floor_screen_y) ----------------
CAM = [(0, 2.0, 520, 1470), (1.1, 1.95, 520, 1460), (1.7, 1.25, 540, 1370), (3.3, 1.22, 540, 1370), (4.0, 1.22, 500, 1370), (5.5, 1.3, 470, 1380),
       (6.2, 1.22, 560, 1370), (8.0, 1.3, 610, 1380), (9.2, 1.22, 580, 1370), (11.0, 1.3, 600, 1380), (11.8, 1.18, 520, 1360), (13.6, 1.22, 480, 1360),
       (14.6, 1.12, 440, 1350), (17.0, 1.15, 420, 1350), (18.4, 1.3, 400, 1380), (21.4, 1.55, 470, 1420), (22.2, 1.28, 390, 1380), (24.2, 1.45, 440, 1400),
       (26.6, 1.45, 470, 1400), (27.6, 1.25, 470, 1370), (31.0, 1.12, 480, 1350), (38.0, 1.05, 490, 1340)]
def cam_params(t):
    def conv(z, x, fy): return z, x, FLOOR - (fy - FH / 2) / z
    if t <= CAM[0][0]: return conv(*CAM[0][1:])
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0))
            return conv(lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k))
    return conv(*CAM[-1][1:])

# ---------------- frame ----------------
def frame(ctx, t, cache):
    z, cx, cy = cam_params(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    if t < 20: dopen = sstep(14.9, 15.2, t) * (1 - sstep(16.8, 17.1, t)); dcol = hexc('#a9c6ff')
    else: dopen = sstep(21.6, 21.95, t); dcol = hexc('#ffd59a')
    ctx.save(); world()
    room(ctx, t, dopen, dcol)
    flames = []      # (x, y, size, bend, seed)
    lights = []      # (x, y, radius, strength)
    post = []        # callables drawn after the lighting pass, in world space
    bubbles = []
    bnd = bend_at(t)
    W_ = {}          # wick positions this frame
    g = aging(t)

    # ================= MOM =================
    mx = mom_x(t); mf = mom_face(t)
    sit = sstep(17.0, 17.4, t) * (1 - sstep(26.0, 26.5, t))
    md = mom_fig(t, mx, f=mf)
    rel = None
    for (tr, who) in RELIGHT:
        if tr - 0.6 < t < tr + 0.5: rel = (tr, who)
    k_rel = 0.0
    if rel and sit == 0:
        tr, who = rel
        k_rel = sstep(tr - 0.55, tr - 0.3, t) * (1 - sstep(tr + 0.15, tr + 0.45, t))
        c = clamp(k_rel * (1 - kid_scale(who, t)) * 1.6)
        p = lerp_pose(dict(STAND, lean=0.04 + 0.12 * g), CROUCH, c); p['lean'] += 0.15 * k_rel
        md['pose'] = p
    moving = abs(mom_x(t + 0.04) - mom_x(t - 0.04)) > 0.6
    if moving and sit == 0: md['pose'] = walk_pose(t * 5, amp=0.45)
    md['fa_t'] = (lambda sk, k=k_rel: (sk['sh'][0] + sk['f'] * lerp(0.75, 0.95, k) * U, sk['sh'][1] + lerp(1.0, 0.7, k) * U))
    rot = 0.22 * k_rel * mf
    # notice the blown-out flame
    for (to, w) in OUT:
        if to + 0.1 < t < to + 1.2: md['brow'] = 'sad'; md['mouth'] = 'o' if t < to + 0.5 else 'flat'
    # hook: strike a match with the back hand
    match = None
    if t < 1.0:
        sk0 = skeleton(md); _e, h0 = arm_points(sk0, md['pose'], 'fa', md['fa_t'], md)
        mw0 = (h0[0] + 1, h0[1] + 6 - mom_height(t) - 8)
        q = eio(clamp(t / 0.38))
        head = (lerp(mw0[0] + 70, mw0[0] + 7, q), lerp(mw0[1] - 30, mw0[1] - 3, q))
        if t < 0.62: match = head
        rest = (sk0['sh'][0] - 0.15 * U, sk0['sh'][1] + 1.25 * U)
        hb = lerp2((head[0] + 22, head[1] + 30), rest, sstep(0.55, 0.95, t))
        md['ba_t'] = (lambda sk, hb=hb: hb)
        md['brow'] = 'up'
    # goodbye
    if 13.95 < t < 17.0:
        md['brow'] = 'sad' if t > 14.9 else 'flat'; md['mouth'] = 'smile' if t < 15.8 else 'flat'
        if 14.6 < t < 16.7:
            md['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.8 * U, sk['sh'][1] - 0.95 * U + 12 * math.sin(t * 11)))
    if sit > 0:
        st_hip = (mx, FLOOR - 125)
        md['hip'] = (lerp(st_hip[0], SEAT_HIP[0], sit), lerp(st_hip[1], SEAT_HIP[1], sit))
        seat = dict(SEAT, lean=0.25 + 0.14 * sstep(19.0, 21.0, t) - 0.3 * sstep(22.0, 22.6, t), head=0.35 + 0.1 * sstep(19, 21, t) - 0.55 * sstep(22.0, 22.6, t))
        md['pose'] = lerp_pose(dict(STAND, lean=0.16), seat, sit)
        md['f'] = -1
        md['fa_t'] = (lambda sk: (sk['sh'][0] - 0.72 * U, sk['sh'][1] + lerp(1.0, 0.8, sit) * U))
        md['mouth'] = 'flat'; md['brow'] = 'sad'
        cupk = sstep(20.1, 20.5, t) * (1 - sstep(22.1, 22.5, t))
        if cupk > 0:
            hh = mom_height(t)
            md['ba_t'] = (lambda sk, cupk=cupk, hh=hh: (lerp(sk['sh'][0] - 0.2 * U, sk['sh'][0] - 0.72 * U - 20, cupk), lerp(sk['sh'][1] + 0.6 * U, sk['sh'][1] + 0.8 * U + 6 - hh - 4, cupk)))
        if 21.2 < t < 22.05: md['eyes_closed'] = True
        if t > 22.05: md['brow'] = 'up'; md['mouth'] = 'o' if t < RET else 'smile'
    hs = 0.0
    if t > 26.0:
        md['f'] = -1; md['brow'] = 'up'; md['mouth'] = 'smile'
        if sit == 0: md['x'] = 560; md['pose'] = dict(STAND, lean=0.1 + 0.1 * sstep(27.8, 28.3, t), head=0.1 + 0.15 * sstep(27.8, 28.3, t))
        hs = sstep(26.5, 26.9, t); gk = sstep(27.75, 28.15, t)
        md['fa_t'] = (lambda sk, hs=hs, gk=gk: lerp2(lerp2((sk['sh'][0] - 0.72 * U, sk['sh'][1] + lerp(1.0, 0.8, sit) * U), (sk['sh'][0] - 0.25 * U, sk['sh'][1] + 1.25 * U), hs),
                                                       (516, FLOOR - 122), gk))
        md['ba_t'] = (lambda sk, hs=hs: lerp2((sk['sh'][0] + 0.1 * U, sk['sh'][1] + 1.25 * U), (sk['sh'][0] + 0.62 * U, sk['sh'][1] + 0.5 * U), hs))
    msk = draw_figure(ctx, md)
    hm = mom_height(t)
    drip = None
    for (tr, who) in RELIGHT:
        if tr <= t < tr + 1.0: drip = (t - tr) / 1.0
    hpos = lerp2(msk['hand_f'], msk['hand_b'], hs)
    mw = candle(ctx, hpos[0], hpos[1] + 6, hm, 28, 1.0, 4, rot=rot, drip=drip, seed=11)
    W_['mom'] = mw
    mfs = mom_flame(t)
    flames.append((mw[0], mw[1], mfs, bnd * (1.5 if sit > 0 else 0.6), 0.3))
    if 25.2 < t < 31.5: post.append(lambda: tear_drops(ctx, msk, t - 25.2, rate=1.0))
    if match is not None:
        hx, hy = match
        line(ctx, [(hx + 22, hy + 30), (hx, hy)], 3, hexc('#d9b26a'))
        circle(ctx, hx, hy, 4.2, hexc('#c1121f'))
        mfl = sstep(0.1, 0.16, t) * (1 - sstep(0.5, 0.62, t))
        if mfl > 0:
            flames.append((hx, hy - 2, 0.6 * mfl, 0.0, 7.0))
            post.append(lambda: burst(ctx, hx, hy - 6, (t - 0.1) / 0.3, 0.6))
    if 20.9 < t < 24.9:
        post.append(lambda: (glow(ctx, mw[0], mw[1], 16, hexc('#ff5a1a'), 0.8), circle(ctx, mw[0], mw[1] + 1, 3.2, hexc('#ff7a2a'), 1.0)))
    if 25.0 < t < 27.0:
        def regrow_sparkles():
            for k in range(10):
                ph = ((t * 1.4) + k / 10) % 1
                star(ctx, mw[0] - 20 + (k % 5) * 10, mw[1] + 24 + ph * max(10, hm - 24), 4.5, hexc('#fff3c4'), (1 - ph) * 0.9 * (1 - sstep(26.6, 27.0, t)))
        post.append(regrow_sparkles)
    if RET <= t < RET + 0.7:
        post.append(lambda: burst(ctx, mw[0], mw[1] - 14, (t - RET) / 0.7, 1.8))

    # ================= CHILDREN (growing up) =================
    if t < 17.2:
        sxp = 370 if t < LEAVE['son'] else kf(t, [(LEAVE['son'], 370), (15.5, 110)])
        dxp = 710 if t < LEAVE['dau'] else kf(t, [(LEAVE['dau'], 710), (16.7, 110)])
        for who, x in (('son', sxp), ('dau', dxp)):
            kd, out_now = kid_fig(who, t, x)
            if kd['alpha'] <= 0.01: continue
            sk = draw_figure(ctx, kd)
            a = kd['alpha']; s = kid_scale(who, t)
            if t > LEAVE[who]:
                h = sk['hand_b']
                rrect(ctx, h[0] - 7, h[1] - 20, 14, 23, 3, hexc('#14161f'), a)
                post.append(lambda h=h, a=a: (glow(ctx, h[0], h[1] - 8, 44, hexc('#9fd3ff'), 0.55 * a), rrect(ctx, h[0] - 5, h[1] - 18, 10, 18, 2, hexc('#bfe3ff'), 0.9 * a)))
                lights.append((h[0], h[1] - 8, 120, 0.35 * a))
            hk = 70 * s + 8
            wk = candle(ctx, sk['hand_f'][0], sk['hand_f'][1] + 4, hk, 16, a, 2, seed=3 if who == 'son' else 5)
            W_[who] = wk
            fs = child_flame(who, t) * (0.72 + 0.28 * s) * a
            flames.append((wk[0], wk[1], fs, bnd, 1.1 if who == 'son' else 2.2))
            if out_now: post.append(lambda sk=sk: tear_drops(ctx, sk, t, rate=1.2))
            for (to, w) in OUT:
                if w == who and 0 <= t - to < 1.7: post.append(lambda wk=wk, to=to: smoke(ctx, wk[0], wk[1], t - to))
            for (tr, w) in RELIGHT:
                if w != who: continue
                if tr - 0.42 < t < tr:
                    A = (mw[0] + math.sin(rot) * 14, mw[1] - 22 * max(0.4, mfs)); B = wk; pp = (t - (tr - 0.42)) / 0.42
                    lift = 45 + 0.25 * math.hypot(B[0] - A[0], B[1] - A[1]); lp = bez(A, B, eio(pp), lift)
                    post.append(lambda A=A, B=B, pp=pp: wisp(ctx, A, B, pp))
                    lights.append((lp[0], lp[1], 150, 0.6))
                if tr <= t < tr + 0.45: post.append(lambda wk=wk, tr=tr: burst(ctx, wk[0], wk[1] - 8, (t - tr) / 0.45, 0.9))
            for tp in GROW:
                if 0 <= t - tp < 0.6:
                    q = (t - tp) / 0.6
                    post.append(lambda sk=sk, q=q: (ctx.new_path(), ctx.arc(sk['sh'][0], sk['sh'][1] - 10, 20 + q * 150, 0, 6.3), ctx.set_line_width(4),
                                                    setc(ctx, hexc('#fff3c4'), 0.6 * (1 - q)), ctx.stroke(),
                                                    [star(ctx, sk['sh'][0] + math.cos(i * 1.26) * (30 + q * 110), sk['sh'][1] - 10 + math.sin(i * 1.26) * (30 + q * 110), 7 * (1 - q), hexc('#fff3c4'), 1 - q) for i in range(5)]))

    # ================= RETURN =================
    if t >= 21.9:
        rx = kf(t, [(21.9, 110), (22.9, 445)]) if t < 26.4 else kf(t, [(26.4, 445), (26.9, 460)])
        dd = dau_fig(t, rx, f=1, mouth='flat', brow='sad')
        dd['alpha'] = clamp((rx - 110) / 60)
        if t < 22.9: dd['pose'] = run_pose(t * 7.5)
        kn = sstep(22.85, 23.2, t) * (1 - sstep(26.0, 26.4, t))
        if kn > 0: dd['pose'] = lerp_pose(dict(STAND), KNEEL, kn)
        ext = sstep(24.0, 24.2, t) * (1 - sstep(25.1, 25.5, t))
        dd['fa_t'] = (lambda sk, e=ext: (sk['sh'][0] + lerp(0.8, 0.98, e) * sk['u'], sk['sh'][1] + lerp(0.95, 0.42, e) * sk['u']))
        if 23.3 < t < 24.4: dd['mouth'] = mouthing(t)
        if t > 25.0: dd['mouth'] = 'smile'; dd['brow'] = 'up'
        hd = sstep(26.4, 26.8, t)
        if hd > 0:
            dd['fa_t'] = (lambda sk, hd=hd: lerp2((sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.95 * sk['u']), (msk['sh'][0] - 6, msk['sh'][1] + 16), hd))
            dd['ba_t'] = (lambda sk, hd=hd: lerp2((sk['sh'][0] - 0.1 * sk['u'], sk['sh'][1] + 1.2 * sk['u']), (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 1.0 * sk['u']), hd))
            if 26.4 < t < 26.9: dd['pose'] = walk_pose(t * 5, amp=0.35)
        dsk = draw_figure(ctx, dd)
        dpos = lerp2(dsk['hand_f'], dsk['hand_b'], hd)
        dw = candle(ctx, dpos[0], dpos[1] + 4, 74, 16, dd['alpha'], 2, seed=5)
        flames.append((dw[0], dw[1], 0.95 * dd['alpha'], 0.0, 2.2))
        if 23.3 < t < 24.45: bubbles.append((dsk['head'], ["Mom...", "we're here."], sstep(23.3, 23.45, t) * (1 - sstep(24.3, 24.45, t))))
        if 23.4 < t < 31: post.append(lambda: tear_drops(ctx, dsk, t - 23.4, rate=0.9))
        if 24.15 < t < 24.75:
            A = (dw[0], dw[1] - 20); pp = (t - 24.15) / 0.6
            post.append(lambda A=A, pp=pp: wisp(ctx, A, mw, pp))
            lp = bez(A, mw, eio(pp), 45 + 0.25 * math.hypot(mw[0] - A[0], mw[1] - A[1])); lights.append((lp[0], lp[1], 150, 0.6))
    if t >= 22.8:
        sxr = kf(t, [(22.8, 110), (23.9, 350)])
        if t > 26.5: sxr = kf(t, [(26.5, 350), (27.0, 360)])
        sd = son_fig(t, sxr, f=1, mouth='flat', brow='sad')
        sd['alpha'] = clamp((sxr - 110) / 60)
        if t < 23.9 or 26.5 < t < 27.0: sd['pose'] = walk_pose(t * 5, amp=0.4)
        ext = sstep(24.1, 24.3, t) * (1 - sstep(25.1, 25.5, t))
        sd['fa_t'] = (lambda sk, e=ext: (sk['sh'][0] + lerp(0.8, 1.0, e) * sk['u'], sk['sh'][1] + lerp(0.95, 0.5, e) * sk['u']))
        if t > 25.0: sd['mouth'] = 'smile'; sd['brow'] = 'up'
        hsn = sstep(26.7, 27.1, t)
        if hsn > 0:
            sd['fa_t'] = (lambda sk, h_=hsn: lerp2((sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.95 * sk['u']), (dsk['sh'][0] - 6, dsk['sh'][1] + 14), h_))
            sd['ba_t'] = (lambda sk, h_=hsn: lerp2((sk['sh'][0] - 0.1 * sk['u'], sk['sh'][1] + 1.2 * sk['u']), (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 1.0 * sk['u']), h_))
        ssk = draw_figure(ctx, sd)
        spos = lerp2(ssk['hand_f'], ssk['hand_b'], hsn)
        sw = candle(ctx, spos[0], spos[1] + 4, 78, 16, sd['alpha'], 2, seed=3)
        flames.append((sw[0], sw[1], 0.95 * sd['alpha'], 0.0, 1.1))
        if 24.3 < t < 24.9:
            A = (sw[0], sw[1] - 20); pp = (t - 24.3) / 0.6
            post.append(lambda A=A, pp=pp: wisp(ctx, A, mw, pp))
            lp = bez(A, mw, eio(pp), 45 + 0.25 * math.hypot(mw[0] - A[0], mw[1] - A[1])); lights.append((lp[0], lp[1], 150, 0.6))
    if t >= 26.7:
        gx = kf(t, [(26.7, 110), (27.6, 512)])
        gd = dict(x=gx, ground=FLOOR, u=U * 0.42, f=1, pose=run_pose(t * 8) if t < 27.6 else dict(STAND), coat=GKC, skirt=False, buttons=(0, 0),
                  hair=('short', BROWN), mouth='o' if t < 28.0 else 'smile', brow='up', headr=1.15)
        gd['alpha'] = clamp((gx - 110) / 60)
        alive(gd, t, 4.4)
        up = sstep(27.8, 28.2, t)
        gd['ba_t'] = (lambda sk, up=up: (sk['sh'][0] + lerp(0.1, -0.45, up) * sk['u'], sk['sh'][1] + lerp(1.0, -0.85, up) * sk['u']))
        gsk = draw_figure(ctx, gd)
        gw = candle(ctx, gsk['hand_b'][0], gsk['hand_b'][1] + 4, 32, 12, gd['alpha'], 1, seed=9)
        flames.append((gw[0], gw[1], 0.72 * gd['alpha'], 0.0, 4.4))
    if t > 28.4:
        def hearts():
            for k in range(5):
                ph = ((t * 0.45) + k / 5) % 1
                heart(ctx, 400 + k * 45 + 10 * math.sin(t * 2 + k), FLOOR - 300 - ph * 180, 13, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(28.4, 29.0, t))
        post.append(hearts)
    ctx.restore()

    # ================= LIGHTING =================
    dark = (0.97 - 0.33 * sstep(0.35, 1.6, t))
    dark -= 0.3 * sstep(25.0, 29.0, t)
    for (wx, wy, fs, b, sd) in flames:
        if fs > 0.02: lights.append((wx, wy - 12, 300 + 260 * fs, min(1.0, fs)))
    if dopen > 0: lights.append((DOOR_X + 40, FLOOR - 150, 560 * dopen, 0.9 * dopen))
    lights.append((805, 780, 320, 0.32))
    if RET <= t < RET + 1.0: lights.append((mw[0], mw[1], 900 * (t - RET), 0.6 * (1 - (t - RET))))
    s_ = 0.5
    mask = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(FW * s_), int(FH * s_))
    mc = cairo.Context(mask); mc.set_source_rgba(0.01, 0.01, 0.035, dark); mc.paint()
    mc.set_operator(cairo.OPERATOR_DEST_OUT)
    for (wx, wy, R, st) in lights:
        if st <= 0.01 or R <= 1: continue
        X, Y = M(wx, wy)
        r = R * z * s_ * (0.96 + 0.04 * math.sin(t * 13 + wx))
        gr = cairo.RadialGradient(X * s_, Y * s_, 0, X * s_, Y * s_, r)
        gr.add_color_stop_rgba(0, 0, 0, 0, 1); gr.add_color_stop_rgba(0.45, 0, 0, 0, 0.72); gr.add_color_stop_rgba(1, 0, 0, 0, 0)
        mc.set_source(gr); mc.paint_with_alpha(st)
    ctx.save(); ctx.scale(1 / s_, 1 / s_); ctx.set_source_surface(mask); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()

    ctx.save(); world()
    ctx.set_operator(cairo.OPERATOR_ADD)
    for (wx, wy, fs, b, sd) in flames:
        if fs <= 0.02: continue
        ctx.save(); ctx.translate(wx, FLOOR + 8); ctx.scale(1.0, 0.2)
        gr = cairo.RadialGradient(0, 0, 0, 0, 0, 240)
        gr.add_color_stop_rgba(0, 1.0, 0.6, 0.25, 0.2 * min(1, fs)); gr.add_color_stop_rgba(1, 1.0, 0.5, 0.2, 0)
        ctx.set_source(gr); ctx.paint(); ctx.restore()
        gr = cairo.RadialGradient(wx, wy - 12, 0, wx, wy - 12, 150 * (0.6 + 0.4 * fs))
        gr.add_color_stop_rgba(0, 1.0, 0.62, 0.25, 0.3 * min(1.2, fs)); gr.add_color_stop_rgba(1, 1.0, 0.5, 0.2, 0)
        ctx.set_source(gr); ctx.paint()
    rnd = random.Random(3)
    lit = [f_ for f_ in flames if f_[2] > 0.3]
    for i in range(36):
        if not lit: break
        wx, wy, fs, b, sd = lit[i % len(lit)]
        px = wx + rnd.uniform(-150, 150) + 12 * math.sin(t * 0.7 + i)
        py = wy + rnd.uniform(-180, 110) - ((t * 11 + i * 7) % 60)
        circle(ctx, px, py, rnd.uniform(1.1, 2.3), hexc('#ffd9a0'), 0.3 * min(1, fs) * (0.5 + 0.5 * math.sin(t * 2 + i)))
    ctx.set_operator(cairo.OPERATOR_OVER)
    for (wx, wy, fs, b, sd) in flames:
        flame(ctx, wx, wy, fs, t, sd, b)
    for p in post: p()
    ctx.restore()
    if RET <= t < RET + 0.6:
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source_rgba(1.0, 0.6, 0.25, 0.16 * (1 - (t - RET) / 0.6)); ctx.paint(); ctx.restore()

    # ================= OVERLAYS =================
    for (t0, dirn, lab, who) in GUSTS:
        if 0 <= t - t0 < 1.6 and who in W_:
            wy = W_[who][1]; yc = M(0, wy - 10)[1]
            wind_streaks(ctx, t, t0, dirn, lab, yc)
    for (tip, lines, a) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 36 * z, lines, a, fs=44)
    a1 = sstep(0.8, 1.2, t) * (1 - sstep(30.6, 31.2, t)); a2 = sstep(16.3, 16.8, t) * (1 - sstep(30.6, 31.2, t))
    atext(ctx, "SHE LIT EVERYONE'S CANDLE...", FW / 2, 330, 64, hexc('#ffffff'), a1)
    atext(ctx, "...BUT WHO LIGHTS HERS?", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    gr = cairo.RadialGradient(FW / 2, FH / 2, 520, FW / 2, FH / 2, 1200); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0.02, 0.5)
    ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source(gr); ctx.fill()
    if t > 31.0:
        b1 = sstep(31.2, 31.9, t); b2 = sstep(32.6, 33.3, t); b3 = sstep(34.0, 34.6, t)
        atext(ctx, "SHE LIT EVERYONE'S CANDLE.", FW / 2, 330, 70, hexc('#ffffff'), b1)
        atext(ctx, "BE THE ONE", FW / 2, 450, 86, hexc('#ffd27a'), b2)
        atext(ctx, "WHO LIGHTS HERS.", FW / 2, 548, 86, hexc('#ffd27a'), b2)
        text_center(ctx, "Go see your mom this week.", FW / 2, 632, 38, (1, 1, 1, 0.92), b3, weight=cairo.FONT_WEIGHT_NORMAL)
    grain(ctx, int(t * 30))
    if t > TOTAL - 1.0: ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, (t - (TOTAL - 1.0)) / 1.0); ctx.fill()

_grain = []
def grain(ctx, fr):
    if not _grain:
        rng = np.random.default_rng(5)
        for k in range(6):
            n = rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
            a = np.zeros((H // 2, W // 2, 4), np.uint8); a[..., 0] = n; a[..., 1] = n; a[..., 2] = n; a[..., 3] = 255
            buf = bytearray(a.tobytes()); _grain.append((cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W // 2, H // 2), buf))
    ctx.save(); ctx.scale(2, 2); ctx.set_source_surface(_grain[fr % 6][0]); ctx.paint_with_alpha(0.035); ctx.restore()

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
