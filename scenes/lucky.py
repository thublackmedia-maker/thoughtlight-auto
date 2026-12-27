from kit import *

# THE SEA LIKES YOU – every summer a little girl digs up something "lucky" on the beach (a shell, a coin,
# a heart stone) and her dad just shrugs: "The sea likes you." We see him at dawn, alone, burying her luck.
# Summers pass, she grows up and moves away, he grows old. 2026, dawn: he walks the beach alone out of
# habit and finds a heart stone painted DAD – small footprints lead to it from the dune, where his grown
# daughter waves with her own little girl, who is already digging up a glowing shell.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'lk', 15.0)

GIRLC = hexc('#ffc93c'); GIRL_H = hexc('#3a2418')
DADC = hexc('#3d7cc4'); DAD_H = hexc('#4a2e1c')
KIDC = hexc('#ff7a6b'); KID_H = hexc('#3a2418')
FL = 1440                       # sand floor where people stand
HOR = 1100                      # horizon
HOOK_END = 5.2
DAWN = 5.2
MONT = [(9.6, '2003', 'coin', 40), (11.6, '2009', 'heart', 50), (13.6, '2015', 'shell', 55)]
MSEG = 2.0
OLD = 15.6                      # 2026 dawn
STOP = 17.6                     # he sees the stone
PICK = 18.2                     # bends down
HOLD = 19.0                     # stone in his hand
DAU = 20.2                      # daughter on the dune
KID_RUN = 21.0
KID_FIND = 22.7
DAU_WALK = 23.0
HUG = 24.0
THESIS = 25.2
STONE_X = 560

KNEEL = dict(lean=0.35, head=0.25, bl=(-0.05, 1.55), fl=(1.35, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))
SQUAT = dict(lean=0.25, head=0.3, bl=(0.9, 1.9), fl=(1.1, 2.0), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def sand_y(x):
    """the floor rises into a dune on the right"""
    return FL - 120 * sstep(660, 1000, x)

def fig(x, u, f, coat, hair, ground=None, **kw):
    d = dict(x=x, ground=sand_y(x) if ground is None else ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0),
             hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def girl(x, u, f, **kw): return fig(x, u, f, GIRLC, ('pony', GIRL_H), skirt=True, skirt_len=0.15, headr=1.12, **kw)
def dad(x, u, f, grey=0.0, **kw): return fig(x, u, f, DADC, ('short', mixc(DAD_H, GREY, grey)), headr=1.02, **kw)
def kid(x, u, f, **kw): return fig(x, u, f, KIDC, ('pony', KID_H), skirt=True, skirt_len=0.15, headr=1.15, **kw)

# ------------------------------------------------------------------ props
def shell(ctx, x, y, s, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(0, s * 0.55)
    ctx.curve_to(-s * 1.1, s * 0.1, -s * 0.9, -s * 0.9, 0, -s * 0.85); ctx.curve_to(s * 0.9, -s * 0.9, s * 1.1, s * 0.1, 0, s * 0.55)
    ctx.close_path(); setc(ctx, hexc('#ffb4a2'), a); ctx.fill_preserve(); ctx.set_line_width(max(1.5, s * 0.08)); setc(ctx, hexc('#b8685a'), a); ctx.stroke()
    for k in (-2, -1, 0, 1, 2):
        line(ctx, [(0, s * 0.5), (k * s * 0.34, -s * 0.7)], max(1.2, s * 0.06), hexc('#d98b7a'), a)
    rrect(ctx, -s * 0.3, s * 0.45, s * 0.6, s * 0.22, s * 0.08, hexc('#e8907e'), a)
    ctx.restore()

def coin(ctx, x, y, s, a=1.0):
    circle(ctx, x, y, s * 0.7, hexc('#d9a441'), a); circle(ctx, x, y, s * 0.55, hexc('#ffd27a'), a)
    star(ctx, x, y, s * 0.35, hexc('#c08a2a'), a)

def heart_stone(ctx, x, y, s, a=1.0, painted=False, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(0, s * 0.75)
    ctx.curve_to(-s * 1.25, -s * 0.05, -s * 0.7, -s * 1.0, 0, -s * 0.45)
    ctx.curve_to(s * 0.7, -s * 1.0, s * 1.25, -s * 0.05, 0, s * 0.75); ctx.close_path()
    setc(ctx, hexc('#a3a8b4'), a); ctx.fill_preserve(); ctx.set_line_width(max(1.5, s * 0.07)); setc(ctx, hexc('#5f6472'), a); ctx.stroke()
    circle(ctx, -s * 0.42, -s * 0.38, s * 0.13, hexc('#e6e9f0'), 0.7 * a)
    if painted:
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(s * 0.62)
        ex = ctx.text_extents("DAD"); ctx.move_to(-ex[2] / 2 - ex[0], s * 0.2); ctx.text_path("DAD"); setc(ctx, hexc('#ffffff'), a); ctx.fill()
        heart(ctx, 0, s * 0.42, s * 0.16, hexc('#ff6b8b'), a)
    ctx.restore()

def treasure(ctx, kind, x, y, s, a=1.0, rot=0.0):
    if kind == 'shell': shell(ctx, x, y, s, a, rot)
    elif kind == 'coin': coin(ctx, x, y, s, a)
    elif kind == 'heart': heart_stone(ctx, x, y, s, a, rot=rot)
    elif kind == 'dad': heart_stone(ctx, x, y, s, a, painted=True, rot=rot)

def sparkle(ctx, x, y, q, r=110, n=10, col='#fff3c4'):
    if not (0 <= q < 1): return
    for j in range(n):
        ang = j / n * 6.283 + 0.3
        star(ctx, x + math.cos(ang) * r * eout(q), y + math.sin(ang) * r * 0.8 * eout(q), 11 * (1 - q), hexc(col), 1 - q)

def mound(ctx, x, s, a=1.0, glowing=0.0, t=0.0):
    y = sand_y(x)
    if glowing > 0: glow(ctx, x, y - 4, 46 * s, hexc('#ffd27a'), (0.35 + 0.15 * math.sin(t * 3)) * glowing)
    ctx.new_path(); ctx.save(); ctx.translate(x, y + 2); ctx.scale(30 * s, 9 * s); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
    setc(ctx, hexc('#e3c48e'), a); ctx.fill()

def footprints(ctx, x0, x1, step=34, a=0.5, small=False, y_off=0.0):
    n = int(abs(x1 - x0) / step)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / max(1, n)
        y = sand_y(x) + 8 + (6 if i % 2 else -2) + y_off
        ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(8 if small else 11, 3.4 if small else 4.4); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
        setc(ctx, hexc('#b8935a'), a); ctx.fill()

def umbrella(ctx, x, a=1.0):
    gy = sand_y(x)
    rrect(ctx, x - 150, gy - 6, 220, 24, 6, hexc('#3d9ec4'), a)            # towel
    for k in range(4): rect(ctx, x - 150 + 20 + k * 50, gy - 6, 18, 24, hexc('#f4ede0'), 0.8 * a)
    line(ctx, [(x, gy + 6), (x - 20, gy - 330)], 7, hexc('#e8e2d4'), a)
    cx, cy = x - 20, gy - 330
    for k in range(6):
        a0 = math.pi + k * math.pi / 6; a1 = a0 + math.pi / 6
        ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, 165, a0, a1); ctx.close_path()
        setc(ctx, hexc('#e0473a' if k % 2 == 0 else '#fff3e0'), a); ctx.fill()
    circle(ctx, cx, cy - 4, 8, hexc('#e8e2d4'), a)

def bucket(ctx, x, a=1.0):
    gy = sand_y(x)
    ctx.new_path(); ctx.move_to(x - 22, gy - 46); ctx.line_to(x + 22, gy - 46); ctx.line_to(x + 16, gy); ctx.line_to(x - 16, gy); ctx.close_path()
    setc(ctx, hexc('#2ec4b6'), a); ctx.fill()
    ctx.new_path(); ctx.arc(x, gy - 46, 22, math.pi, 2 * math.pi); ctx.set_line_width(3); setc(ctx, hexc('#1b8a80'), a); ctx.stroke()

def camper(ctx, x, t, a=1.0):
    gy = sand_y(x)
    rrect(ctx, x - 120, gy - 150, 240, 130, 30, hexc('#f4ede0'), a); rect(ctx, x - 120, gy - 80, 240, 26, hexc('#6fb5c9'), a)
    rrect(ctx, x - 90, gy - 132, 70, 46, 8, hexc('#2a3046'), a); rrect(ctx, x + 10, gy - 132, 70, 46, 8, hexc('#2a3046'), a)
    for wx in (x - 70, x + 70): circle(ctx, wx, gy - 18, 22, hexc('#22242c'), a); circle(ctx, wx, gy - 18, 9, hexc('#9aa3b5'), a)
    for k in range(3):     # she is still asleep
        ph = (t * 0.45 + k / 3) % 1
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(22 + 14 * ph)
        ctx.move_to(x - 55 + ph * 40, gy - 150 - ph * 90); setc(ctx, hexc('#ffffff'), a * (1 - ph) * 0.9); ctx.show_text('z')

# ------------------------------------------------------------------ the beach
PAL = {
    'day': dict(s0='#4fa8ea', s1='#cfeeff', sea0='#1f7fbf', sea1='#53b6de', sand='#f2d6a2', wet='#d8b47a', sun=(900, 900, 58, '#fff6d0')),
    'dawn': dict(s0='#3b3f7a', s1='#ffb38a', sea0='#3b4f86', sea1='#c98a8a', sand='#e6c39a', wet='#c9a27a', sun=(820, HOR + 6, 70, '#ffd9a0')),
}

def beach(ctx, t, pal, sunrise=0.0):
    P = PAL[pal]
    vgrad(ctx, -500, HOR, hexc(P['s0']), hexc(P['s1']), -600, 1700)
    sx, sy, sr, sc = P['sun']; sy = sy - sunrise
    if pal == 'dawn':
        glow(ctx, sx, sy, 420, hexc('#ffb36b'), 0.45 + 0.2 * clamp(sunrise / 150))
    else:
        glow(ctx, sx, sy, 260, hexc('#fff6d0'), 0.4)
    ctx.save(); ctx.new_path(); ctx.rectangle(-600, -600, 2400, HOR + 600); ctx.clip(); circle(ctx, sx, sy, sr, hexc(sc)); ctx.restore()
    if pal == 'day':
        cloud(ctx, 210, 820, 1.0, 0.9); cloud(ctx, 600, 900, 0.7, 0.75)
    else:
        for (cx_, cy_, w_) in ((180, 900, 260), (620, 960, 200), (1100, 880, 240)):
            rrect(ctx, cx_ - w_ / 2, cy_, w_, 18, 9, hexc('#ff9a7a'), 0.45)
    # sea
    vgrad(ctx, HOR, 1270, hexc(P['sea0']), hexc(P['sea1']), -600, 1700)
    if pal == 'dawn':   # sun path on the water
        for k in range(9):
            yy = HOR + 14 + k * 17; ww = 60 + k * 26
            rrect(ctx, sx - ww / 2 + 8 * math.sin(t * 2 + k), yy, ww, 6, 3, hexc('#ffd9a0'), 0.55 - k * 0.04)
    for k in range(6):
        yy = HOR + 30 + k * 28
        ctx.new_path()
        for xx in range(-600, 1720, 20):
            y_ = yy + 4 * math.sin(xx * 0.02 + t * (1.4 + 0.2 * k) + k)
            (ctx.move_to if xx == -600 else ctx.line_to)(xx, y_)
        ctx.set_line_width(3); setc(ctx, hexc('#ffffff'), 0.18 + 0.04 * k); ctx.stroke()
    # shore: wet sand + moving foam
    sw = 14 * math.sin(t * 0.9)
    rect(ctx, -600, 1262, 2400, 1400, hexc(P['wet']))
    ctx.new_path(); ctx.move_to(-600, 1262 + sw)
    for xx in range(-600, 1720, 30): ctx.line_to(xx, 1262 + sw + 7 * math.sin(xx * 0.015 + t * 1.3))
    ctx.line_to(1720, 1240); ctx.line_to(-600, 1240); ctx.close_path(); setc(ctx, hexc(P['sea1'])); ctx.fill()
    ctx.new_path(); ctx.move_to(-600, 1262 + sw)
    for xx in range(-600, 1720, 30): ctx.line_to(xx, 1262 + sw + 7 * math.sin(xx * 0.015 + t * 1.3))
    ctx.set_line_width(7); setc(ctx, hexc('#ffffff'), 0.75); ctx.stroke()
    # dry sand + dune
    ctx.new_path(); ctx.move_to(-600, 1312)
    for xx in range(-600, 1720, 40): ctx.line_to(xx, 1312 + 6 * math.sin(xx * 0.01))
    ctx.line_to(1720, 2600); ctx.line_to(-600, 2600); ctx.close_path(); setc(ctx, hexc(P['sand'])); ctx.fill()
    ctx.new_path(); ctx.move_to(600, FL + 4)
    for xx in range(600, 1720, 20): ctx.line_to(xx, sand_y(xx) + 4)
    ctx.line_to(1720, FL + 4); ctx.close_path(); setc(ctx, mixc(hexc(P['sand']), hexc('#000000'), 0.06)); ctx.fill()
    for gx in (930, 1010, 1100, 1180):    # dune grass
        gy = sand_y(gx)
        for j in range(5):
            line(ctx, [(gx + j * 6, gy), (gx + j * 6 + 10 * math.sin(t * 1.5 + j + gx), gy - 46 - 8 * j % 20)], 3, hexc('#8a9a5a'))
    rnd = random.Random(3)
    for i in range(60):   # sand speckles
        x = rnd.uniform(-300, 1400); y = rnd.uniform(1330, 1900)
        circle(ctx, x, y, rnd.uniform(1.5, 3), hexc('#c9a370'), 0.5)

def gull(ctx, x, y, s, t, a=1.0):
    fl = math.sin(t * 7) * 0.5
    ctx.new_path(); ctx.move_to(x - s, y - s * fl * 0.6); ctx.curve_to(x - s * 0.5, y - s * 0.5, x - s * 0.2, y - s * 0.2, x, y)
    ctx.curve_to(x + s * 0.2, y - s * 0.2, x + s * 0.5, y - s * 0.5, x + s, y - s * fl * 0.6)
    ctx.set_line_width(3.5); setc(ctx, hexc('#2a2a3a'), a); ctx.stroke()

# ------------------------------------------------------------------ 1. hook – 1998, the lucky kid
def shrug(d, t, k):
    q = 0.5 + 0.5 * math.sin(k * 6)
    d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.75 * sk['u'], sk['sh'][1] + (0.35 - 0.25 * q) * sk['u']))
    d['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.55 * sk['u'], sk['sh'][1] + (0.4 - 0.25 * q) * sk['u']))

def dig_find(ctx, t, k, x, u, kind, cache, key='girl', find=2.0, teen=False, adult=False, grey=0.0, dadx=720):
    """the girl digging at x; at k=find she pulls the treasure up. returns skeletons."""
    gy = sand_y(x)
    if k < find:
        d = girl(x, u, 1, pose=dict(KNEEL), mouth='flat', brow='flat')
        dg = math.sin(k * 10)
        d['fa_t'] = (x + 0.95 * u + 0.15 * u * dg, gy - 0.15 * u); d['ba_t'] = (x + 0.75 * u - 0.1 * u * dg, gy - 0.1 * u)
        if k > find - 0.6:
            q = sstep(find - 0.6, find, k); mound(ctx, x + 0.95 * u, 0.7 * u / 40, glowing=q, t=t)
    else:
        kk = k - find; hop = abs(math.sin(kk * 7)) * 0.35 * u if kk < 1.0 and not adult else 0
        d = girl(x, u, 1, pose=dict(STAND, head=-0.12), mouth='o' if kk < 0.7 else 'smile', brow='up', ground=gy - hop)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.05 * sk['u'], sk['sh'][1] - 0.8 * sk['u']))
    if teen:
        hair_c = GIRL_H
        def phones(ctx, sk):
            hx, hy = sk['head']; hr = sk['hr']
            ctx.new_path(); ctx.arc(hx, hy, hr * 1.08, math.pi * 1.05, math.pi * 1.95); ctx.set_line_width(hr * 0.16); setc(ctx, hexc('#2a2a3a')); ctx.stroke()
            circle(ctx, hx - sk['f'] * hr * 0.45, hy, hr * 0.3, hexc('#e0473a'))
        d['front'] = phones
    d = alive(d, t, 0.3)
    sk = draw_figure(ctx, d); cache[key] = sk
    if k >= find:
        h = sk['hand_f']; ts = 0.42 * u
        glow(ctx, h[0], h[1] - ts * 0.6, 3.2 * ts, hexc('#ffd27a'), 0.5)
        treasure(ctx, kind, h[0], h[1] - ts * 0.6, ts)
        sparkle(ctx, h[0], h[1] - ts * 0.6, (k - find) / 0.9, r=2.6 * ts)
    return sk

def scene_hook(ctx, t, cache):
    beach(ctx, t, 'day')
    gull(ctx, 300 + t * 30, 820, 22, t); gull(ctx, 380 + t * 26, 860, 16, t + 1)
    umbrella(ctx, 800)
    bucket(ctx, 360)
    for mx in (520, 610): mound(ctx, mx, 0.7)
    dig_find(ctx, t, t, 430, 34, 'shell', cache, find=2.0)
    d = dad(720, 56, -1, pose=dict(STAND), mouth='smile', brow='flat')
    if t > 2.9: shrug(d, t, t - 2.9); d['brow'] = 'up'
    cache['dad'] = draw_figure(ctx, alive(d, t, 1.1))

# ------------------------------------------------------------------ 2. the secret – dawn
def scene_dawn(ctx, t, cache):
    k = t - DAWN
    beach(ctx, t, 'dawn', sunrise=10 * k)
    camper(ctx, 960, t)
    x = kf(k, [(0, 120), (1.5, 400)])
    footprints(ctx, -100, x - 30, a=0.45)
    for mx in (520, 610): mound(ctx, mx, 0.7, glowing=1.0, t=t)
    hole_x = 470
    if k < 1.5:
        d = dad(x, 56, 1, pose=walk_pose(t * 4, amp=0.45), mouth='flat', brow='flat')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.15 * sk['u'], sk['sh'][1] + 0.95 * sk['u']))
    elif k < 3.3:
        d = dad(400, 56, 1, pose=dict(KNEEL), mouth='smile', brow='flat')
        kk = k - 1.5
        dg = math.sin(kk * 9) if kk < 1.1 else 0
        ty = FL - 0.25 * 56 if kk < 1.1 else FL - 0.2 * 56 - 6 * math.sin(kk * 12)
        d['fa_t'] = (hole_x + 4 * dg, ty); d['ba_t'] = (hole_x - 24 - 6 * dg, FL - 0.1 * 56)
    else:
        d = dad(400, 56, 1, pose=dict(STAND, head=-0.05), mouth='smile', brow='up')
        d['f'] = -1 if k > 3.6 else 1
        d['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.55 * sk['u'], sk['head'][1] + 0.4 * sk['u']))    # "shh"
    sk = draw_figure(ctx, alive(d, t, 0.6)); cache['dad'] = sk
    # cloth bag on his hip
    hp = sk['hip']; rrect(ctx, hp[0] - sk['f'] * 30 - 16, hp[1] - 8, 32, 34, 8, hexc('#c9a370')); line(ctx, [(hp[0] - sk['f'] * 30, hp[1] - 6), sk['sh']], 2.5, hexc('#8a6a3a'))
    # the heart stone goes into the sand
    if 1.5 <= k < 2.6:
        h = sk['hand_f']; heart_stone(ctx, h[0], h[1] - 10, 22)
    if k >= 2.4:
        mound(ctx, hole_x, 0.7, glowing=sstep(2.4, 2.9, k), t=t)

# ------------------------------------------------------------------ 3. the years
def scene_mont(ctx, t, i, cache):
    t0, year, kind, u = MONT[i]; k = t - t0
    beach(ctx, t, 'day')
    gull(ctx, 200 + k * 50, 800 + 30 * i, 20, t)
    umbrella(ctx, 820)
    grey = [0.25, 0.5, 0.75][i]
    gx = 420
    if i < 2:
        dig_find(ctx, t, k, gx, u, kind, cache, find=0.55, teen=(i == 1))
        d = dad(730, 56, -1, grey=grey, pose=dict(STAND), mouth='smile', brow='up')
        if k > 0.9: shrug(d, t, k)
        cache['dad'] = draw_figure(ctx, alive(d, t, 1.7))
    else:
        # 2015: she leaves – suitcase by the towel, one last shell, a hug
        rrect(ctx, 300, sand_y(300) - 92, 76, 92, 10, hexc('#8e3b5a')); rrect(ctx, 322, sand_y(300) - 108, 32, 20, 6, hexc('#5a2438'))
        hugq = sstep(0.5, 0.9, k)
        dx = 720 - 120 * hugq; gx2 = 470
        d = dad(dx, 56, -1, grey=grey, pose=dict(STAND, lean=0.08 * hugq), mouth='smile', brow='sad' if hugq > 0.5 else 'up', eyes_closed=hugq > 0.8)
        g = girl(gx2, u, 1, pose=dict(STAND, lean=0.1 * hugq), mouth='smile', brow='up', eyes_closed=hugq > 0.8)
        if hugq > 0.5:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
            g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
            g['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
        else:
            g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - 1.1 * sk['u']))
        gsk = draw_figure(ctx, alive(g, t, 0.4)); cache['girl'] = gsk
        cache['dad'] = draw_figure(ctx, alive(d, t, 1.7))
        if hugq < 0.5:
            h = gsk['hand_f']; shell(ctx, h[0], h[1] - 16, 22)
        else:
            h = gsk['hand_b']; shell(ctx, h[0], h[1] + 6, 20)
        if k > 1.0:
            for j in range(4):
                ph = ((k - 1.0) * 0.6 + j / 4) % 1
                heart(ctx, 560 + 26 * math.sin(j * 2 + ph * 4), 1150 - ph * 150, 14, hexc('#ff6b8b'), 1 - ph)

# ------------------------------------------------------------------ 4. 2026 – he comes alone
def scene_old(ctx, t, cache):
    k = t - OLD
    beach(ctx, t, 'dawn', sunrise=4 + 9 * k)
    gull(ctx, 900 - k * 40, 880, 20, t, 0.8)
    # her small footprints from the dune to the stone (already there)
    footprints(ctx, 1000, STONE_X + 30, step=30, a=0.5, small=True, y_off=14)
    # his footprints + cane dots behind him
    walk_end = 500
    x = kf(k, [(0, 200), (STOP - OLD, walk_end)])
    footprints(ctx, -100, x - 30, a=0.45, y_off=-4)
    for j in range(int((x + 100) / 60)): circle(ctx, -100 + j * 60 + 20, FL + 2, 3, hexc('#b8935a'), 0.6)
    # the stone in the sand, glowing
    if t < HOLD:
        glow(ctx, STONE_X, FL - 6, 70, hexc('#ffd27a'), 0.35 + 0.15 * math.sin(t * 3) + 0.3 * sstep(STOP, STOP + 0.4, t))
        heart_stone(ctx, STONE_X, FL - 12, 24, painted=True, rot=0.1)
    # dad
    u = 56; cane_top = None
    if t < STOP:
        d = dad(x, u, 1, grey=1.0, glasses=True, pose=walk_pose(t * 3.2, amp=0.35, lean=0.14), mouth='flat', brow='flat')
    elif t < PICK:
        d = dad(walk_end, u, 1, grey=1.0, glasses=True, pose=dict(STAND, lean=0.14, head=0.25), mouth='o', brow='up')
    elif t < HOLD:
        d = dad(walk_end, u, 1, grey=1.0, glasses=True, pose=dict(SQUAT), mouth='o', brow='up')
        d['fa_t'] = (STONE_X - 6, FL - 18)
    else:
        hug = sstep(HUG, HUG + 0.5, t)
        side = sstep(HUG + 1.4, HUG + 2.0, t)
        d = dad(walk_end + 40 * hug - 10 * side, u, 1, grey=1.0, glasses=True, pose=dict(STAND, lean=0.1 - 0.06 * hug, head=-0.08), mouth='smile', brow='up')
        if hug < 0.5:
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.75 * sk['u'], sk['head'][1] + 0.85 * sk['u']))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
            d['eyes_closed'] = HUG + 0.5 < t < HUG + 1.8
    if t > DAU + 0.3: d['f'] = 1
    if not (PICK <= t < HOLD):
        d['ba_t'] = (lambda sk: (sk['hip'][0] - 0.05 * sk['u'], sk['hip'][1] + 0.35 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 0.9)); cache['dad'] = sk
    # cane
    h = sk['hand_b']
    if PICK <= t < HOLD: line(ctx, [(walk_end - 60, FL - 4), (walk_end - 40, FL - 95)], 5, hexc('#6a4a2a'))
    else: line(ctx, [h, (h[0] + 8, FL + 2)], 5, hexc('#6a4a2a')); line(ctx, [(h[0] - 12, h[1] - 4), (h[0] + 4, h[1])], 5, hexc('#6a4a2a'))
    if t >= HOLD:
        hf = sk['hand_f']; hug = sstep(HUG, HUG + 0.5, t)
        glow(ctx, hf[0], hf[1] - 14, 70, hexc('#ffd27a'), 0.45)
        heart_stone(ctx, hf[0] + 8, hf[1] - 22, 36, painted=True, rot=-0.05)
        sparkle(ctx, hf[0], hf[1] - 16, (t - HOLD) / 1.0, r=90)
    if DAU + 0.2 < t < HUG + 0.2: tear_drops(ctx, sk, t - DAU, rate=1.4)
    # daughter on the dune with her girl
    if t > DAU:
        kd = t - DAU; a = sstep(0, 0.35, kd)
        gx = kf(t, [(DAU_WALK, 940), (HUG, 640)])
        walking = DAU_WALK < t < HUG
        g = girl(gx, 54, -1, pose=walk_pose(t * 5, amp=0.6) if walking else dict(STAND), mouth='smile', brow='up', alpha=a)
        if t < DAU_WALK:
            w = math.sin(kd * 9) * 0.3
            g['ba_t'] = (lambda sk: (sk['sh'][0] + (0.5 + 0.25 * w) * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
        elif t > HUG:
            g['pose'] = dict(STAND, lean=0.12 * (1 - sstep(HUG + 1.4, HUG + 2.0, t)))
            g['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
            g['eyes_closed'] = HUG + 0.5 < t < HUG + 1.8
        gsk = draw_figure(ctx, alive(g, t, 0.2)); cache['dau'] = gsk
        # her own little girl runs down and digs
        kx = kf(t, [(KID_RUN, 870), (KID_RUN + 1.2, 720)])
        if t < KID_RUN + 1.2:
            c = kid(kx, 32, -1, pose=run_pose(t * 8) if t > KID_RUN else dict(STAND), mouth='o', brow='up', alpha=a)
            c['ground'] = sand_y(kx)
            csk = draw_figure(ctx, alive(c, t, 0.7))
        else:
            kk = t - (KID_RUN + 1.2)
            cache_k = {}
            ctx.save(); ctx.translate(2 * 720, 0); ctx.scale(-1, 1)   # mirror: she digs facing left
            dig_find_kid(ctx, t, kk, cache_k)
            ctx.restore()
            csk = cache_k.get('kid')
            if csk: csk = dict(csk); csk['head'] = (2 * 720 - csk['head'][0], csk['head'][1])
        cache['kid'] = csk
    if t > HUG + 0.6:
        for j in range(6):
            ph = ((t - HUG) * 0.35 + j / 6) % 1
            heart(ctx, 590 + 40 * math.sin(j * 1.9 + ph * 3), 1170 - ph * 220, 15, hexc('#ff6b8b'), (1 - ph) * 0.9)

def dig_find_kid(ctx, t, kk, cache):
    """the grandchild (drawn in a mirrored frame, so she faces left on screen)"""
    x = 720; u = 32; find = KID_FIND - KID_RUN - 1.2
    if kk < find:
        d = kid(x, u, 1, pose=dict(KNEEL), mouth='flat', brow='up')
        dg = math.sin(kk * 11)
        d['fa_t'] = (x + 0.95 * u + 0.15 * u * dg, FL - 0.15 * u); d['ba_t'] = (x + 0.75 * u, FL - 0.1 * u)
        mound(ctx, x + 0.95 * u, 0.6, glowing=sstep(find - 0.4, find, kk), t=t)
    else:
        q = kk - find; hop = abs(math.sin(q * 7)) * 10 if q < 1.4 else 0
        d = kid(x, u, 1, pose=dict(STAND, head=-0.1), mouth='o' if q < 0.8 else 'smile', brow='up', ground=FL - hop)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] - 1.35 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 0.5)); cache['kid'] = sk
    if kk >= find:
        h = sk['hand_f']
        glow(ctx, h[0], h[1] - 10, 50, hexc('#ffd27a'), 0.5); shell(ctx, h[0], h[1] - 10, 15)
        sparkle(ctx, h[0], h[1] - 10, (kk - find) / 0.9, r=50)

# ------------------------------------------------------------------ camera + text
OLD_CAM = [(OLD, 1.35, 400, 1250), (STOP, 1.4, 480, 1255), (PICK + 0.3, 1.75, 530, 1320), (HOLD + 1.0, 1.95, 540, 1300),
           (DAU, 1.95, 540, 1300), (DAU + 0.8, 1.3, 650, 1250), (HUG - 0.3, 1.32, 640, 1250), (HUG + 0.6, 1.5, 610, 1265),
           (THESIS + 0.4, 1.45, 620, 1262), (THESIS + 2.4, 1.12, 620, 1235), (TOTAL, 1.08, 620, 1232)]

def keycam(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t <= t1:
            q = eio((t - t0) / (t1 - t0)); return tuple(lerp(x, y, q) for x, y in zip(a, b))
    return keys[-1][1:]

def cam(t):
    if t < HOOK_END: return keycam([(0, 1.36, 560, 1250), (HOOK_END, 1.44, 560, 1252)], t)
    if t < MONT[0][0]: return keycam([(DAWN, 1.36, 430, 1250), (MONT[0][0], 1.46, 450, 1252)], t)
    if t < OLD:
        for (t0, *_r) in MONT:
            if t0 <= t < t0 + MSEG: return keycam([(t0, 1.38, 570, 1250), (t0 + MSEG, 1.46, 570, 1252)], t)
    return keycam(OLD_CAM, t)

SY = 1300

def texts(ctx, t, cache, M, z):
    # bubbles (screen space)
    def bub(key, lines, t0, t1, thought=False, fs=42, dx=0):
        if key in cache and cache[key] and t0 < t < t1:
            X, Y = M(*cache[key]['head']); hr = cache[key]['hr'] * z
            bubble(ctx, X + dx, Y - hr - 24, lines, sstep(t0, t0 + 0.15, t) * (1 - sstep(t1 - 0.2, t1, t)), fs=fs, thought=thought)
    if t < HOOK_END:
        bub('girl', ["LUCKY AGAIN!"], 2.2, 3.0, dx=-20)
        bub('dad', ["The sea likes you."], 3.1, HOOK_END - 0.1)
    elif t < MONT[0][0]:
        pass
    elif t < OLD:
        bub('girl', ["A REAL COIN!"], 10.2, 11.5)
        bub('girl', ["It's a rock, Dad."], 12.2, 13.5)
    else:
        bub('dad', ["Who...?"], STOP + 0.1, PICK + 0.4, thought=True)
        bub('dau', ["The sea likes you", "too, Dad."], DAU + 0.6, DAU_WALK + 0.4, fs=40)
        bub('kid', ["LUCKY!"], KID_FIND + 0.15, KID_FIND + 1.3, fs=38)
    # caption band
    BH = 640 + 110 * sstep(THESIS, THESIS + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.05, 0.68); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    if t < HOOK_END:
        label(ctx, "SUMMER 1998", FW / 2, 222, 42, '#fff3d0', sstep(0.1, 0.35, t) * (1 - sstep(HOOK_END - 0.3, HOOK_END, t)), bg='#2a5a8a')
        captions(ctx, t, "SHE WAS THE LUCKIEST KID", "ON THE WHOLE BEACH.", 0.15, 1.0, HOOK_END - 0.45)
    elif t < MONT[0][0]:
        label(ctx, "THAT MORNING, 5:40 AM", FW / 2, 222, 42, '#fff3d0', sstep(DAWN, DAWN + 0.25, t) * (1 - sstep(MONT[0][0] - 0.3, MONT[0][0], t)), bg='#5a3a6a')
        captions(ctx, t, "SHE NEVER SAW HIM AT DAWN...", "BURYING HER LUCK.", DAWN + 0.1, DAWN + 1.4, MONT[0][0] - 0.45)
    elif t < OLD:
        for (t0, year, *_r) in MONT:
            if t0 <= t < t0 + MSEG: label(ctx, year, FW / 2, 222, 44, '#fff3d0', sstep(t0, t0 + 0.15, t) * (1 - sstep(t0 + MSEG - 0.15, t0 + MSEG, t)), bg='#2a5a8a')
        captions(ctx, t, "EVERY SUMMER.", "EVERY DAWN. FOR YEARS.", 9.7, 10.3, 13.2)
        captions(ctx, t, "THEN SHE GREW UP...", "AND MOVED AWAY.", 13.7, 14.3, OLD - 0.5)
    else:
        label(ctx, "2026 · 5:40 AM", FW / 2, 222, 42, '#fff3d0', sstep(OLD, OLD + 0.25, t) * (1 - sstep(DAU - 0.3, DAU, t)), bg='#5a3a6a')
        captions(ctx, t, "THIS SUMMER, HE CAME ALONE.", "", OLD + 0.1, OLD + 0.1, STOP - 0.2)
        captions(ctx, t, "", "SOMEONE GOT THERE FIRST.", STOP, STOP, DAU - 0.4)
        captions(ctx, t, "SHE KNEW.", "SHE HAD ALWAYS KNOWN.", DAU + 0.2, DAU + 1.0, THESIS - 0.5)
        if t > THESIS - 0.1:
            thesis(ctx, t, THESIS, "YOU WEREN'T JUST LUCKY.", "SOMEONE WOKE UP", "BEFORE THE SUN.", "Tag the one who made you feel lucky.")

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < HOOK_END: scene_hook(ctx, t, cache)
    elif t < MONT[0][0]: scene_dawn(ctx, t, cache)
    elif t < OLD:
        for i, (t0, *_r) in enumerate(MONT):
            if t0 <= t < t0 + MSEG: scene_mont(ctx, t, i, cache)
    else: scene_old(ctx, t, cache)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    texts(ctx, t, cache, M, z)
    # soft dip at every cut
    for c in [DAWN, MONT[0][0], MONT[1][0], MONT[2][0], OLD]:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
