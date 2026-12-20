from kit import *

# HER FIRST PROM – at 17 she rocked a baby while her friends went to prom; the dress stayed in the
# closet through 18 years of night shifts. On his prom night, the son knocks with the dress.
# The lullaby she hummed to him in 2008 becomes the waltz they dance to.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'pm', 15.0)
W, H = FW, FH
FLOOR = 1360
CLOSE0, CLOSE1 = 5.3, 6.3          # she pushes the closet shut
MON = [7.6, 9.4, 11.2]             # night-shift years
YEARS = ['2011', '2016', '2021']
NOW = 13.0                         # 2026
KNOCK = 14.0
OPEN = 14.6
STANDUP = 15.3
OFFER = 18.6                       # he holds out his hand
CUT = 19.8                         # -> prom hall
TWIRL = 23.0
MOMC = hexc('#4fb39a'); TEENC = hexc('#c76b8a'); DRESS = hexc('#b48ee0'); SUIT = hexc('#1c1f2a')
MOM_HAIR = ('pony', hexc('#3a2418')); BOY_HAIR = ('short', hexc('#4a3020'))
SIT = dict(lean=0.08, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
UM = 54; US = 60

# ------------------------------------------------------------------ props
def dress(ctx, x, y, s, col, a=1.0, t=0.0, sparkle=0.0, sway=0.0):
    """dress on a hanger, hook at (x, y)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, -8, 8, math.pi, 2.2 * math.pi); ctx.set_line_width(3); setc(ctx, hexc('#c9ccd3'), a); ctx.stroke()
    line(ctx, [(-40, 18), (0, 0), (40, 18)], 4, hexc('#c9ccd3'), a)
    dk = mixc(col, hexc('#000000'), 0.18)
    line(ctx, [(-14, 16), (-12, 34)], 3, col, a); line(ctx, [(14, 16), (12, 34)], 3, col, a)
    ctx.new_path(); ctx.move_to(-18, 32); ctx.line_to(18, 32); ctx.line_to(14, 78); ctx.line_to(-14, 78); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    rect(ctx, -15, 74, 30, 7, dk, a)
    ctx.new_path(); ctx.move_to(-14, 80); ctx.curve_to(-30, 120, -52, 160, -60, 196)
    for k in range(7):
        x0 = -60 + k * 20; ctx.curve_to(x0 + 4, 202, x0 + 16, 202, x0 + 20, 196)
    ctx.curve_to(52, 160, 30, 120, 14, 80); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    for k in range(3): line(ctx, [(-6 + k * 6, 86), (-30 + k * 30, 192)], 2.5, dk, 0.6 * a)
    if sparkle > 0:
        rnd = random.Random(9)
        for k in range(14):
            px = rnd.uniform(-44, 44); py = rnd.uniform(90, 190)
            if abs(px) > 10 + (py - 80) * 0.42: continue
            tw = 0.5 + 0.5 * math.sin(t * 6 + k * 1.7)
            star(ctx, px, py, 5 + 4 * tw, hexc('#ffffff'), sparkle * a * tw)
    ctx.restore()

def corsage(ctx, x, y, s, a=1.0):
    for k in range(5):
        ang = k / 5 * 6.283
        circle(ctx, x + math.cos(ang) * 7 * s, y + math.sin(ang) * 7 * s, 6.5 * s, hexc('#ff8fb1'), a)
    circle(ctx, x, y, 5 * s, hexc('#ffe9b0'), a)
    for sd in (-1, 1): ctx.new_path(); ctx.save(); ctx.translate(x + sd * 12 * s, y + 9 * s); ctx.scale(8 * s, 4 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#5fae6a'), a); ctx.fill()

def baby(ctx, sk, a=1.0):
    u, f = sk['u'], sk['f']; sh = sk['sh']
    bx, by = sh[0] + f * 0.42 * u, sh[1] + 0.62 * u
    ctx.new_path(); ctx.save(); ctx.translate(bx, by); ctx.rotate(-0.25 * f); ctx.scale(0.62 * u, 0.3 * u); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f4ead2'), a); ctx.fill()
    for k in range(3): line(ctx, [(bx - f * (0.3 - k * 0.2) * u, by - 0.22 * u), (bx - f * (0.36 - k * 0.2) * u, by + 0.24 * u)], 0.04 * u, hexc('#d9c9a8'), a)
    hx, hy = bx + f * 0.48 * u, by - 0.2 * u
    circle(ctx, hx, hy, 0.22 * u, HEAD, a)
    ctx.new_path(); ctx.arc(hx, hy, 0.22 * u, 0, 6.3); ctx.set_line_width(0.04 * u); setc(ctx, HEAD_O, a); ctx.stroke()
    line(ctx, [(hx + f * 0.06 * u, hy - 0.02 * u), (hx + f * 0.14 * u, hy - 0.01 * u)], 0.035 * u, hexc('#0d1a33'), a)
    return (bx, by)

def bag(ctx, sk, a=1.0):
    u, f = sk['u'], sk['f']; sh = sk['sh']; hip = sk['hip']
    bx, by = hip[0] - f * 0.32 * u, hip[1] - 0.15 * u
    line(ctx, [(sh[0] + f * 0.05 * u, sh[1]), (bx, by - 0.2 * u)], 0.06 * u, hexc('#5a3e28'), a)
    rrect(ctx, bx - 0.28 * u, by - 0.22 * u, 0.56 * u, 0.44 * u, 0.1 * u, hexc('#7a5236'), a)

def badge(ctx, sk, a=1.0):
    sh = sk['sh']; hp = sk['hip']; u = sk['u']
    bx, by = lerp(sh[0], hp[0], 0.4) + sk['f'] * 0.12 * u, lerp(sh[1], hp[1], 0.4)
    line(ctx, [(sh[0], sh[1] + 0.05 * u), (bx, by)], 2, hexc('#ffd27a'), a); rect(ctx, bx - 0.14 * u, by, 0.28 * u, 0.36 * u, hexc('#ffffff'), a)

def suit_bits(ctx, sk, a=1.0):
    sh = sk['sh']; hp = sk['hip']; u = sk['u']; f = sk['f']
    line(ctx, [lerp2(sh, hp, 0.05), lerp2(sh, hp, 0.45)], 0.12 * u, hexc('#f4f4f4'), a)
    x, y = sh[0] + f * 0.04 * u, sh[1] + 0.1 * u
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 0.17 * u, y - 0.1 * u); ctx.line_to(x - 0.17 * u, y + 0.1 * u); ctx.close_path()
    ctx.move_to(x, y); ctx.line_to(x + 0.17 * u, y - 0.1 * u); ctx.line_to(x + 0.17 * u, y + 0.1 * u); ctx.close_path(); setc(ctx, hexc('#8a2a4a'), a); ctx.fill()
    p = lerp2(sh, hp, 0.2); circle(ctx, p[0] + f * 0.2 * u, p[1], 0.09 * u, hexc('#ff8fb1'), a)

def rocking_chair(ctx, x, f, a=1.0):
    c = hexc('#8a5a3a'); dk = hexc('#6a4228')
    ctx.new_path(); ctx.move_to(x - 95, FLOOR - 26); ctx.curve_to(x - 40, FLOOR + 4, x + 40, FLOOR + 4, x + 95, FLOOR - 26); ctx.set_line_width(9); setc(ctx, dk, a); ctx.stroke()
    for sx in (-50, 50): line(ctx, [(x + sx, FLOOR - 12), (x + sx, FLOOR - 118)], 9, dk, a)
    rrect(ctx, x - 62, FLOOR - 128, 124, 16, 6, c, a)
    bx = x - f * 58
    line(ctx, [(bx, FLOOR - 120), (bx - f * 14, FLOOR - 290)], 11, c, a)
    rrect(ctx, bx - f * 14 - 10, FLOOR - 300, 20, 20, 8, c, a)

# ------------------------------------------------------------------ her room
def window(ctx, t, now):
    wx0, wy0, wx1, wy1 = 100, 770, 360, 1060
    rect(ctx, wx0 - 18, wy0 - 18, wx1 - wx0 + 36, wy1 - wy0 + 36, hexc('#4a3a2e'))
    ctx.save(); ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); ctx.clip()
    vgrad(ctx, wy0, wy1, hexc('#0a1030'), hexc('#2a2f5e'), wx0, wx1)
    rnd = random.Random(2)
    for k in range(18): circle(ctx, rnd.uniform(wx0, wx1), rnd.uniform(wy0, wy0 + 150), rnd.uniform(1, 2.4), hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 2 + k))
    circle(ctx, 300, 820, 22, hexc('#f4ecd0')); circle(ctx, 310, 814, 20, hexc('#0d1332'))
    if t < 7.4:
        # the school gym far away, lit up for prom
        rect(ctx, 130, 950, 200, 110, hexc('#1a1d3a'))
        for k in range(5):
            rect(ctx, 145 + k * 38, 975, 22, 26, hexc('#ffd27a'), 0.8 + 0.2 * math.sin(t * 5 + k))
        for k in range(10):
            ph = k / 9; bx = 130 + ph * 200; by = 950 - 18 * math.sin(math.pi * ph)
            circle(ctx, bx, by, 3.2, hexc(['#ff8fb1', '#ffd27a', '#9fd3ff'][k % 3]), 0.7 + 0.3 * math.sin(t * 6 + k))
        glow(ctx, 230, 1000, 120, hexc('#ff8fb1'), 0.22 + 0.06 * math.sin(t * 3))
        # tiny couples walking to it
        for k in range(3):
            px = wx0 + ((t * 26 + k * 90) % 300) - 20
            for j, c in enumerate(('#b48ee0', '#1c1f2a')):
                x = px + j * 11; circle(ctx, x, 1033, 4.2, HEAD); line(ctx, [(x, 1038), (x, 1050)], 4, hexc(c)); line(ctx, [(x - 2, 1050), (x - 3, 1060)], 2, BODY); line(ctx, [(x + 2, 1050), (x + 3, 1060)], 2, BODY)
    else:
        for k in range(5):
            x = wx0 + k * 56; h = 40 + (k * 37) % 70
            rect(ctx, x, wy1 - h, 50, h, hexc('#0b1030')); rect(ctx, x + 18, wy1 - h + 14, 10, 12, hexc('#ffd27a'), 0.5)
    ctx.restore()
    rect(ctx, (wx0 + wx1) / 2 - 6, wy0, 12, wy1 - wy0, hexc('#4a3a2e')); rect(ctx, wx0, (wy0 + wy1) / 2 - 6, wx1 - wx0, 12, hexc('#4a3a2e'))
    rect(ctx, wx0 - 30, wy1 + 14, wx1 - wx0 + 60, 18, hexc('#6a5240'))

def closet(ctx, t, ang, fade):
    x0, x1, y0 = 470, 650, 880
    rect(ctx, x0 - 12, y0 - 12, x1 - x0 + 24, FLOOR - y0 + 12, hexc('#6a5240'))
    rect(ctx, x0, y0, x1 - x0, FLOOR - y0, hexc('#1a1410'))
    line(ctx, [(x0 + 8, y0 + 40), (x1 - 8, y0 + 40)], 5, hexc('#8a8f99'))
    col = mixc(DRESS, hexc('#8a8a92'), fade)
    dress(ctx, 560, y0 + 40, 1.0, col, 1.0, t, sparkle=0.6 * (1 - fade))
    # the door, hinge on the left edge
    c = math.cos(ang); s = math.sin(ang)
    xe = x0 + (x1 - x0) * c; grow = 1 + 0.12 * s
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(xe, y0 - 30 * s); ctx.line_to(xe, y0 + (FLOOR - y0) * grow - 30 * s); ctx.line_to(x0, FLOOR); ctx.close_path()
    setc(ctx, hexc('#c9a27a') if c > 0 else hexc('#a8825c')); ctx.fill()
    if c > 0.2:
        for (yy, hh) in ((y0 + 30, 170), (y0 + 240, 190)):
            rect(ctx, x0 + 20 * c, yy, (x1 - x0 - 40) * c, hh, hexc('#b8916a'))
        circle(ctx, x0 + (x1 - x0 - 22) * c, (y0 + FLOOR) / 2, 7, hexc('#d9a441'))
    return (x0 + (x1 - x0 - 22) * c, (y0 + FLOOR) / 2)

def room_door(ctx, t, o):
    x0, x1, y0 = 800, 960, 880
    rect(ctx, x0 - 12, y0 - 12, x1 - x0 + 24, FLOOR - y0 + 12, hexc('#6a5240'))
    vgrad(ctx, y0, FLOOR, hexc('#ffe2a8'), hexc('#e8b878'), x0, x1)
    glow(ctx, (x0 + x1) / 2, y0 + 120, 140, hexc('#fff0c8'), 0.4 * o)
    dw = (x1 - x0) * (1 - 0.82 * o)
    shake = 3 * math.sin(t * 60) if KNOCK < t < KNOCK + 0.5 else 0.0
    rect(ctx, x1 - dw + shake, y0, dw, FLOOR - y0, hexc('#9a6a46'))
    if dw > 60:
        rect(ctx, x1 - dw + 18 + shake, y0 + 30, dw - 36, 170, hexc('#8a5a3a')); rect(ctx, x1 - dw + 18 + shake, y0 + 240, dw - 36, 190, hexc('#8a5a3a'))
        circle(ctx, x1 - dw + 22 + shake, (y0 + FLOOR) / 2, 7, hexc('#d9a441'))
    if o > 0:   # warm light spilling into the room
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        gr = cairo.LinearGradient(x0, 0, 420, 0); gr.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.22 * o); gr.add_color_stop_rgba(1, 1, 0.85, 0.55, 0)
        ctx.new_path(); ctx.move_to(x0, FLOOR); ctx.line_to(x1, FLOOR); ctx.line_to(520, FLOOR + 220); ctx.line_to(330, FLOOR + 220); ctx.close_path(); ctx.set_source(gr); ctx.fill()
        ctx.restore()

def wall_clock(ctx, t):
    cx, cy = 720, 790
    circle(ctx, cx, cy, 34, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, 34, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    m = (t * 40) % 60 if MON[0] < t < NOW else 40 + t; hh = 10.5 if t < NOW else 11.6
    am = m / 60 * 6.283; ah = (hh + m / 60) / 12 * 6.283
    line(ctx, [(cx, cy), (cx + 25 * math.sin(am), cy - 25 * math.cos(am))], 3, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 16 * math.sin(ah), cy - 16 * math.cos(ah))], 5, hexc('#222222'))

def photo(ctx, t):
    if t < MON[0]: return
    px, py = 395, 760
    rrect(ctx, px, py, 60, 74, 5, hexc('#c9a24a')); rect(ctx, px + 6, py + 6, 48, 52, hexc('#f4ead6'))
    circle(ctx, px + 24, py + 22, 7, HEAD); line(ctx, [(px + 24, py + 30), (px + 24, py + 52)], 8, TEENC)
    ctx.new_path(); ctx.save(); ctx.translate(px + 34, py + 38); ctx.scale(9, 5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff')); ctx.fill()
    atext(ctx, "2008", px + 30, py + 70, 12, hexc('#7a5a2a'))

def person(x, f, u, pose, coat, hair, t, seed, **kw):
    d = dict(x=x, ground=FLOOR, u=u, f=f, pose=pose, coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

def stand_hip(x, u, f):
    return skeleton(dict(x=x, ground=FLOOR, u=u, f=f, pose=dict(STAND)))['hip']

def room(ctx, t, B):
    vgrad(ctx, 600, FLOOR, hexc('#2c2a48'), hexc('#3c3858'), -200, 1300)
    for k in range(-2, 14): rect(ctx, k * 90, 600, 3, FLOOR - 600, hexc('#ffffff'), 0.03)
    rect(ctx, -200, FLOOR - 40, 1500, 40, hexc('#2a2640'))
    lamp = 0.5 if t < NOW else 0.7
    window(ctx, t, t >= NOW)
    wall_clock(ctx, t); photo(ctx, t)
    # closet
    if t < CLOSE0: ang = 2.1
    else: ang = 2.1 * (1 - eio((t - CLOSE0) / (CLOSE1 - CLOSE0)))
    fade = 0.0 if t < MON[0] else (0.25 if t < MON[1] else (0.45 if t < MON[2] else 0.6))
    if t > NOW: fade = 0.6
    knob = closet(ctx, t, ang, fade)
    if MON[0] <= t < NOW:   # a corner of the dress caught in the door, fading every year
        col = mixc(DRESS, hexc('#8a8a92'), fade)
        ctx.new_path(); ctx.move_to(650, 1160); ctx.curve_to(668, 1172, 672, 1196, 662, 1214); ctx.line_to(650, 1206); ctx.close_path(); setc(ctx, col); ctx.fill()
    o = 0.0
    if MON[0] <= t < NOW: o = 1.0
    elif t >= OPEN: o = sstep(OPEN, OPEN + 0.45, t)
    room_door(ctx, t, o)
    # floor
    vgrad(ctx, FLOOR, 2300, hexc('#5a3e2e'), hexc('#2a1e18'), -200, 1300)
    for k in range(10): rect(ctx, -200 + k * 150, FLOOR, 4, 900, hexc('#2a1e18'), 0.6)
    ctx.new_path(); ctx.save(); ctx.translate(520, FLOOR + 110); ctx.scale(300, 50); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6a2e3a')); ctx.fill()
    warmglow(ctx, 540, 1050, 520, 0.06 * lamp)
    if t < MON[0]: flashback(ctx, t, knob, B)
    elif t < NOW: montage(ctx, t, B)
    else: now(ctx, t, B)

def flashback(ctx, t, knob, B):
    if t < 4.2:
        rk = 0.05 * math.sin(t * 2.2)
        ctx.save(); ctx.translate(250, FLOOR); ctx.rotate(rk); ctx.translate(-250, -FLOOR)
        rocking_chair(ctx, 250, -1)
        d = person(250, -1, UM, dict(SIT, head=-0.12 + 0.05 * math.sin(t * 1.1)), TEENC, MOM_HAIR, t, 1, hip=(250, FLOOR - 132), brow='sad', mouth='flat')
        if t > 2.6: d['pose']['head'] = 0.15; d['brow'] = 'sad'   # looks out at the lights
        d['front'] = (lambda ctx, sk: baby(ctx, sk))
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.85 * sk['u'], sk['sh'][1] + 0.62 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.25 * sk['u'], sk['sh'][1] + 0.85 * sk['u']))
        sk = draw_figure(ctx, d)
        ctx.restore()
        if 1.0 < t < 4.0:
            B.append(((sk['head'][0] + 40, sk['head'][1] - sk['hr'] * 1.3), ["Shh... it's okay."], sstep(1.0, 1.2, t) * (1 - sstep(3.8, 4.0, t)), False))
    else:
        k = t - 4.2
        x = kf(k, [(0.3, 250), (1.1, 395)])
        hs = stand_hip(x, UM, 1); hy = lerp(FLOOR - 132, hs[1], eio(k / 0.3))
        pose = lerp_pose(SIT, dict(STAND), eio(k / 0.3)) if k < 0.3 else (walk_pose(t * 7, amp=0.6) if k < 1.1 else dict(STAND, head=-0.12 if k > 2.2 else 0.0))
        d = person(x, 1, UM, pose, TEENC, MOM_HAIR, t, 1, brow='sad', mouth='flat')
        if k < 0.3: d['hip'] = (x, hy)
        d['front'] = (lambda ctx, sk: baby(ctx, sk))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.25 * sk['u'], sk['sh'][1] + 0.85 * sk['u']))
        if CLOSE0 - 0.15 < t < CLOSE1 + 0.1:
            d['fa_t'] = (lambda sk: (min(knob[0], sk['sh'][0] + 1.35 * sk['u']), knob[1] - 0.1 * sk['u']))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.85 * sk['u'], sk['sh'][1] + 0.62 * sk['u']))
        sk = draw_figure(ctx, d)
        if t > 6.4: tear_drops(ctx, sk, t - 6.4, rate=1.0)

def montage(ctx, t, B):
    i = 0 if t < MON[1] else (1 if t < MON[2] else 2)
    lt = t - MON[i]
    uk = [30, 40, 50][i]
    # her, leaving for the night shift
    x = kf(lt, [(1.1, 860), (1.7, 990)])
    d = person(x, -1, UM, walk_pose(t * 6, amp=0.5) if lt > 1.1 else dict(STAND), MOMC, MOM_HAIR, t, 1, brow='up')
    if lt > 1.1: d['f'] = 1
    if lt < 1.1: d['fa_t'] = (lambda sk: (sk['sh'][0] - (1.0 + 0.15 * math.sin(t * 9)) * sk['u'], sk['sh'][1] - 1.0 * sk['u']))
    d['back'] = (lambda ctx, sk: bag(ctx, sk))
    d['front'] = (lambda ctx, sk: badge(ctx, sk))
    d['alpha'] = 1 - sstep(1.45, 1.75, lt)
    msk = draw_figure(ctx, d)
    if lt < 1.1: sweat(ctx, msk, t, 0.6)
    # him, a little bigger each year
    kx = 400
    k = person(kx, 1, uk, dict(STAND), [hexc('#e9a23b'), hexc('#3d7cc4'), hexc('#2e7d5b')][i], BOY_HAIR, t, 2, headr=1.15 if i == 0 else 1.05, brow='up')
    k['fa_t'] = (lambda sk: (sk['sh'][0] + (0.5 + 0.2 * math.sin(t * 9 + 1)) * sk['u'], sk['sh'][1] - 1.25 * sk['u']))
    if i == 2: k['back'] = (lambda ctx, sk: bag(ctx, sk))
    sk = draw_figure(ctx, k)
    if i == 0:
        bt = sk['hand_b']; circle(ctx, bt[0] - 6, bt[1] + 4, 13, hexc('#a8703c')); circle(ctx, bt[0] - 6, bt[1] - 14, 10, hexc('#a8703c'))
    if lt < 1.0:
        B.append(((sk['head'][0], sk['head'][1] - sk['hr'] * 1.3), [["Night, Mom!", "Bye, Mom!", "Love you, Mom."][i]], sstep(0.15, 0.3, lt) * (1 - sstep(0.9, 1.05, lt)), False))

def now(ctx, t, B):
    lt = t - NOW
    # mom home from a night shift, still in scrubs
    if t < STANDUP:
        rocking_chair(ctx, 300, 1)
        d = person(300, 1, UM, dict(SIT, lean=0.18, head=-0.25), MOMC, MOM_HAIR, t, 1, hip=(300, FLOOR - 132), brow='sad', mouth='flat')
        d['fa_t'] = (lambda sk: (sk['head'][0] - 0.1 * sk['u'], sk['head'][1] + 0.55 * sk['u']))   # rubs her neck
        if t > KNOCK: d['pose'] = dict(SIT, lean=0.05, head=0.0); d['brow'] = 'up'; d['mouth'] = 'o'; d['fa_t'] = None
        d['front'] = (lambda ctx, sk: badge(ctx, sk))
        msk = draw_figure(ctx, d)
        if t < KNOCK: sweat(ctx, msk, t, 0.7)
    else:
        k = t - STANDUP
        rocking_chair(ctx, 300, 1)
        x = kf(k, [(0.35, 300), (1.2, 490)])
        hs = stand_hip(x, UM, 1); hy = lerp(FLOOR - 132, hs[1], eio(k / 0.35))
        pose = lerp_pose(SIT, dict(STAND), eio(k / 0.35)) if k < 0.35 else (walk_pose(t * 6, amp=0.5) if k < 1.2 else dict(STAND, head=0.12))
        d = person(x, 1, UM, pose, MOMC, MOM_HAIR, t, 1, brow='up', mouth='o')
        if k < 0.35: d['hip'] = (x, hy)
        d['front'] = (lambda ctx, sk: badge(ctx, sk))
        if 1.2 < k and t < OFFER + 0.3:   # both hands to her face
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.55 * sk['u'], sk['head'][1] + 0.45 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['head'][0] + 0.35 * sk['u'], sk['head'][1] + 0.6 * sk['u']))
            d['mouth'] = 'smile' if t > 17.6 else 'o'
        if t > OFFER + 0.3:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.25 * sk['u'], sk['sh'][1] + 0.35 * sk['u'])); d['mouth'] = 'smile'
        msk = draw_figure(ctx, d)
        if t > 16.8: tear_drops(ctx, msk, t - 16.8, rate=1.3)
        if t > OFFER + 0.6: glow(ctx, msk['head'][0], msk['head'][1], 90, hexc('#ffd27a'), 0.2)
    # the son, in a suit, with the dress
    if t > OPEN + 0.2:
        k = t - OPEN
        sx = kf(k, [(0.25, 900), (1.2, 660)])
        s = person(sx, -1, US, walk_pose(t * 6, amp=0.5) if 0.25 < k < 1.2 else dict(STAND, head=-0.05), SUIT, BOY_HAIR, t, 2, brow='up')
        s['front'] = (lambda ctx, sk: suit_bits(ctx, sk))
        s['ba_t'] = (lambda sk: (sk['sh'][0] + 1.15 * sk['u'], sk['sh'][1] - 0.95 * sk['u']))
        if t < OFFER: s['fa_t'] = (lambda sk: (sk['sh'][0] - 1.0 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
        else: s['fa_t'] = (lambda sk: (sk['sh'][0] - 1.35 * sk['u'], sk['sh'][1] + 0.35 * sk['u'])); s['mouth'] = 'smile'
        ssk = draw_figure(ctx, s)
        h = ssk['hand_b']
        dress(ctx, h[0], h[1] + 4, 0.85, DRESS, 1.0, t, sparkle=sstep(OPEN + 0.5, OPEN + 1.2, t), sway=0.04 * math.sin(t * 2))
        hf = ssk['hand_f']
        if t < OFFER: corsage(ctx, hf[0] - 6, hf[1] - 4, 1.2)
        if 15.6 < t < 17.4:
            B.append(((ssk['head'][0] - 20, ssk['head'][1] - ssk['hr'] * 1.3), ["You missed your", "prom for me."], sstep(15.6, 15.8, t) * (1 - sstep(17.2, 17.4, t)), False))
        if 17.6 < t < 19.6:
            B.append(((ssk['head'][0] - 20, ssk['head'][1] - ssk['hr'] * 1.3), ["So... come to mine?"], sstep(17.6, 17.8, t) * (1 - sstep(19.4, 19.6, t)), False))

# ------------------------------------------------------------------ prom hall
HF = 1330
def hall(ctx, t):
    vgrad(ctx, 500, HF, hexc('#140c2a'), hexc('#2a1a4a'), -300, 1400)
    # bunting of fairy lights
    for row, (y0, sag) in enumerate(((760, 70), (880, 60))):
        for k in range(26):
            ph = k / 25; x = -120 + ph * 1320; y = y0 + sag * math.sin(math.pi * ph)
            col = hexc(['#ffd27a', '#ff8fb1', '#9fd3ff', '#b48ee0'][(k + row) % 4])
            tw = 0.65 + 0.35 * math.sin(t * 4 + k * 1.3 + row)
            glow(ctx, x, y, 22, col, 0.3 * tw); circle(ctx, x, y, 5, col, tw)
    # moving disco dots on the back wall
    rnd = random.Random(5)
    for k in range(30):
        x = (rnd.uniform(-200, 1300) + t * 40) % 1500 - 200; y = rnd.uniform(950, HF - 30)
        circle(ctx, x, y, rnd.uniform(4, 8), hexc('#ffffff'), 0.12 + 0.08 * math.sin(t * 3 + k))
    label(ctx, "PROM 2026", 540, 1000, 46, '#ffe9b0', 1.0, bg='#5a1f4a')
    vgrad(ctx, HF, 2300, hexc('#2a2040'), hexc('#0e0a1a'), -300, 1400)
    for k in range(-3, 16): line(ctx, [(540 + (k - 6) * 60, HF), (540 + (k - 6) * 220, 2300)], 2, hexc('#ffffff'), 0.04)
    # spotlight on the couple
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(0, 600, 0, HF); gr.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.04); gr.add_color_stop_rgba(1, 1, 0.85, 0.6, 0.22)
    ctx.new_path(); ctx.move_to(520, 600); ctx.line_to(560, 600); ctx.line_to(700, HF); ctx.line_to(380, HF); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.save(); ctx.translate(540, HF + 8); ctx.scale(170, 24); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffe2a8'), 0.25); ctx.fill()

TEENS = [hexc(c) for c in ('#d1342f', '#2e7d5b', '#3d7cc4', '#e9a23b', '#8a5a3a', '#ff8fb1', '#5fae6a', '#7d5ba6', '#2a8fa0', '#c94a4a')]
def ring(ctx, t, ground, xs, u, seed0, alpha_t, arc=False):
    rnd = random.Random(seed0)
    for j, x in enumerate(xs):
        f = 1 if x < 540 else -1
        girl = rnd.random() < 0.5
        g = ground + (abs(x - 540) - 300) * 0.25 if arc else ground
        d = dict(x=x, ground=g, u=u, f=f, pose=dict(STAND), coat=TEENS[(j + seed0) % len(TEENS)], skirt=girl, skirt_len=0.4, buttons=(0, 0),
                 hair=('pony', hexc(['#3a2418', '#d9a441', '#7a4a2a'][j % 3])) if girl else ('short', hexc('#3a2418')), mouth='smile', brow='up',
                 alpha=sstep(alpha_t + j * 0.05, alpha_t + 0.4 + j * 0.05, t))
        if t > CUT + 1.0 and (j + seed0) % 3 != 0:   # quiet clapping / hands on hearts
            ph = math.sin(t * 7 + j)
            d['fa_t'] = (lambda sk, ph=ph: (sk['sh'][0] + sk['f'] * (0.55 + 0.15 * ph) * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
            d['ba_t'] = (lambda sk, ph=ph: (sk['sh'][0] + sk['f'] * (0.45 - 0.15 * ph) * sk['u'], sk['sh'][1] + 0.15 * sk['u']))
        elif t > CUT + 1.0:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.15 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
        draw_figure(ctx, alive(d, t, j + seed0))

def couple(ctx, t):
    k = t - CUT
    sway = math.sin(k * 1.9) * 10
    tw = clamp((t - TWIRL) / 0.9)
    mx = 500 + sway; sx = 590 + sway
    mf = 1
    if 0 < tw < 1: mf = 1 if (tw < 0.25 or tw > 0.75) else -1
    m = dict(x=mx, ground=HF, u=UM, f=mf, pose=dict(STAND, lean=0.04, head=0.12), coat=DRESS, skirt=True, skirt_len=0.6 + 0.25 * math.sin(math.pi * tw), buttons=(0, 0),
             hair=MOM_HAIR, mouth='smile', brow='up', eyes_closed=(k > 3.0 and int(k * 0.5) % 3 == 0 and tw in (0, 1)), blush=0.6)
    if mf == 1 and not (0 < tw < 1):
        m['fa_t'] = (lambda sk: (sx - 0.15 * US, sk['sh'][1] - 0.05 * sk['u']))
        m['ba_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    else:
        m['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] - 1.35 * sk['u']))
    s = dict(x=sx, ground=HF, u=US, f=-1, pose=dict(STAND, lean=0.04, head=-0.12), coat=SUIT, skirt=False, buttons=(0, 0), hair=BOY_HAIR, mouth='smile', brow='up')
    s['fa_t'] = (lambda sk: (mx + 0.3 * UM, sk['sh'][1] + 0.7 * sk['u']))
    s['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] - (1.15 if 0 < tw < 1 else 0.25) * sk['u']))
    s['front'] = (lambda ctx, sk: suit_bits(ctx, sk))
    ssk = draw_figure(ctx, alive(s, t, 2))
    msk = draw_figure(ctx, alive(m, t, 1))
    h = msk['hand_b'] if mf == 1 else msk['hand_f']
    corsage(ctx, h[0], h[1], 0.9)
    # sparkles on the dress
    hp = msk['hip']
    for j in range(8):
        tw_ = 0.5 + 0.5 * math.sin(t * 6 + j * 1.9)
        star(ctx, hp[0] + math.sin(j * 2.3) * 22, hp[1] + 10 + (j * 13) % 50, 4 + 3 * tw_, hexc('#ffffff'), 0.8 * tw_)
    if 0 < tw < 1:
        for j in range(10):
            a = j / 10 * 6.283 + t * 3
            star(ctx, hp[0] + math.cos(a) * 70, hp[1] + 30 + math.sin(a) * 18, 6 * (1 - tw), hexc('#fff3c4'), 1 - tw)
    for j in range(5):   # hearts rising
        ph = (k * 0.3 + j / 5) % 1
        heart(ctx, 545 + math.sin(ph * 6 + j) * 60, msk['head'][1] - 40 - ph * 260, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(CUT + 1.2, CUT + 2.0, t))

def dance(ctx, t):
    hall(ctx, t)
    ring(ctx, t, 1215, [150, 250, 345, 735, 830, 930], 40, 3, CUT + 0.6, arc=True)
    couple(ctx, t)
    ring(ctx, t, 1490, [175, 310, 770, 905], 54, 7, CUT + 1.2)

# ------------------------------------------------------------------ camera + frame
def cam(t):
    if t < MON[0]:
        k = sstep(0, 7.4, t); return lerp(1.5, 1.62, k), lerp(390, 380, k), 1025
    if t < NOW: return 1.52, 640, 1025
    if t < CUT:
        k = sstep(NOW, 16.5, t); return lerp(1.5, 1.62, k), lerp(590, 590, k), 1025
    k = sstep(CUT, 25.0, t); z = lerp(1.62, 1.22, k); return z, 545, 1330 - 360 / z

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    B = []
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < CUT: room(ctx, t, B)
    else: dance(ctx, t)
    ctx.restore()
    for (tip, lines, a, th) in B:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y, lines, a, fs=42, thought=th)
    for tc in (MON[0], NOW, CUT):   # dip to black between eras
        d = abs(t - tc)
        if d < 0.3: rect(ctx, 0, 0, FW, FH, hexc('#05060a'), 0.9 * (1 - d / 0.3))
    for tc in (MON[1], MON[2]):
        d = abs(t - tc)
        if d < 0.15: rect(ctx, 0, 0, FW, FH, hexc('#05060a'), 0.7 * (1 - d / 0.15))
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.75); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # year tags (below the caption band)
    yr = None
    if t < MON[0] - 0.3: yr, lt = '2008', t
    elif t < NOW - 0.3 and t > MON[0]:
        i = 0 if t < MON[1] else (1 if t < MON[2] else 2); yr, lt = YEARS[i], t - MON[i]
    elif NOW < t < CUT - 0.3: yr, lt = '2026', t - NOW
    if yr:
        pop = 0.8 + 0.2 * eout(clamp(lt / 0.35))
        label(ctx, yr, 540, 560, 50 * pop, '#ffffff', sstep(0.0, 0.25, lt) if t > 0.5 else 1.0, bg='#1b2440')
    # captions – top band only
    captions(ctx, t, "AT 17, HER FRIENDS WENT TO PROM...", "...SHE STAYED HOME WITH HIM.", 0.0, 1.6, 7.0)
    captions(ctx, t, "SHE WORKED NIGHTS FOR 18 YEARS.", "THE DRESS NEVER LEFT THE CLOSET.", MON[0] + 0.2, MON[0] + 1.6, 12.5, col2='#ff9a7a')
    captions(ctx, t, "THEN, ON HIS PROM NIGHT...", "...SOMEONE KNOCKED.", NOW + 0.2, KNOCK, 15.0)
    captions(ctx, t, "HE FOUND HER OLD DRESS...", "...AND ASKED HER TO HIS PROM.", 15.5, 16.6, 19.3)
    captions(ctx, t, "THE WHOLE ROOM STEPPED BACK.", "SHE GOT HER DANCE AT 35.", CUT + 0.4, CUT + 1.8, 24.3)
    if t > 24.9:
        thesis(ctx, t, 25.0, "SHE MISSED HER DANCE FOR YOU.", "GIVE HER", "THIS ONE.", "Tag a mom who deserves this dance.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
