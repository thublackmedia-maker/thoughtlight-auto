from kit import *

# SHE SOLD SMILES – a rainy red light. Every waiting car has its own little storm cloud on the roof.
# A small girl in a yellow raincoat walks car to car with a bucket of flowers; each flower clears that
# car's storm. The last window stays shut, her bucket is empty and now the rain is on HER. Then the window
# comes down: the man hands out his umbrella. The light turns green, the cars leave dry, the sky opens.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'sm', 15.0)
ROADY = 1400          # car wheels
CURB = 1440
GG = 1462             # girl's ground (front sidewalk)
GU = 40               # girl size
DU = 50               # driver size
C = [260, 700, 1140, 1580]
LIGHT_X = 1800
GIVE = [6.0, 8.6, 11.2]          # flower handed over
CLEAR = [6.3, 8.9, 11.5, 17.6]   # cloud over car i clears
OFFER3 = 13.2                    # offers the last flower to car 3
LEAVE3 = 14.4                    # leaves it on the window ledge
HERCLOUD = 14.9                  # a cloud forms over her
WINDOW = 16.3                    # car 3 window comes down
UMB = 16.9                       # umbrella over her
HERCLEAR = 18.4
GREEN = 20.0
DRIVE = 20.7
SUN = 21.2
THESIS_T = 25.2
CARC = ['#c94f4f', '#4f7fc9', '#6a9f5a', '#2b2f3a']
DRV = [dict(coat=hexc('#8a6a4a'), hair=('short', BROWN)), dict(coat=hexc('#a35d8f'), hair=('pony', hexc('#d9a441'))),
       dict(coat=hexc('#4a8a8a'), hair=('bun', GREY), glasses=True), dict(coat=hexc('#23252e'), hair=('short', hexc('#1c1c1c')))]
FLC = ['#ff5a6e', '#ffd34a', '#ff8fc8', '#ffffff']
RAINCOAT = hexc('#f2c230')

def fit(ctx, s, y, size, col, a, maxw=980):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, FW / 2, y, size * min(1.0, maxw / max(1, w)), col, a)

def rain_amt(t): return 1.0 - sstep(19.2, 21.0, t)
def sun_amt(t): return sstep(SUN - 0.6, SUN + 1.6, t)

def car_x(i, t):
    if t < DRIVE + i * 0.0: return C[i]
    k = t - (DRIVE + (3 - i) * 0.25)          # the front car leaves first
    return C[i] + (0 if k < 0 else 140 * k * k + 60 * k)

def girl_x(t):
    return kf(t, [(3.2, -80), (5.0, C[0] - 40), (6.7, C[0] - 40), (7.9, C[1] - 40), (9.3, C[1] - 40), (10.5, C[2] - 40),
                  (11.9, C[2] - 40), (13.0, C[3] - 40), (30, C[3] - 40)])

def flowers_left(t):
    n = 4 - sum(1 for g in GIVE if t > g)
    if t > LEAVE3 + 0.3: n -= 1
    return n

# ------------------------------------------------------------------ world
def city(ctx, t):
    s = sun_amt(t)
    # buildings
    rnd = random.Random(3)
    x = -700
    while x < 2900:
        w = rnd.uniform(150, 260); h = rnd.uniform(420, 820)
        col = mixc(mixc(hexc('#3b4253'), hexc('#4a5266'), rnd.random()), hexc('#c9a68a'), 0.35 * s)
        rect(ctx, x, 1330 - h, w - 8, h + 10, col)
        for wy in range(int(1330 - h + 30), 1300, 46):
            for wx in range(int(x + 18), int(x + w - 30), 36):
                if rnd.random() < 0.45: rect(ctx, wx, wy, 16, 24, hexc('#ffd88a'), 0.35 + 0.2 * rnd.random())
                else: rect(ctx, wx, wy, 16, 24, hexc('#2a3040'), 0.6)
        x += w
    # far sidewalk + road
    rect(ctx, -800, 1330, 3800, 18, hexc('#6a707c'))
    rect(ctx, -800, 1348, 3800, CURB - 1348, mixc(hexc('#2c3038'), hexc('#4a4744'), 0.4 * s))
    for k in range(-6, 30): rect(ctx, k * 160, 1352, 80, 5, hexc('#d8d2b8'), 0.35)
    # crosswalk beyond the light
    for k in range(6): rect(ctx, LIGHT_X + 120 + k * 46, 1350, 26, CURB - 1352, hexc('#e8e4d6'), 0.7)
    # front curb + sidewalk
    rect(ctx, -800, CURB, 3800, 12, hexc('#8a8f99'))
    rect(ctx, -800, CURB + 12, 3800, 1700, mixc(hexc('#3c4049'), hexc('#5e5a54'), 0.4 * s))
    for k in range(-8, 40): rect(ctx, k * 120, CURB + 12, 3, 80, hexc('#2a2d34'), 0.6)
    # wet reflections / puddles
    for k, (px, pw) in enumerate([(120, 160), (700, 220), (1300, 180), (1900, 240), (2400, 200)]):
        ctx.new_path(); ctx.save(); ctx.translate(px, CURB + 60); ctx.scale(pw / 2, 14); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
        setc(ctx, mixc(hexc('#6f7c95'), hexc('#ffd9a0'), s), 0.35); ctx.fill()
        if rain_amt(t) > 0.05:
            for j in range(2):
                ph = (t * 1.3 + k * 0.37 + j * 0.5) % 1
                rx = px + math.sin(k * 3 + j * 2 + int(t * 1.3 + k * 0.37 + j * 0.5)) * pw * 0.3
                ctx.new_path(); ctx.save(); ctx.translate(rx, CURB + 60); ctx.scale(6 + 30 * ph, 2 + 6 * ph); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
                ctx.set_line_width(0.15); setc(ctx, hexc('#c9d6ea'), 0.6 * (1 - ph) * rain_amt(t)); ctx.stroke()

def traffic_light(ctx, t):
    x = LIGHT_X
    rect(ctx, x - 7, 1020, 14, CURB - 1020 + 10, hexc('#2a2d34'))
    rrect(ctx, x - 34, 900, 68, 190, 14, hexc('#1b1d23'))
    g = t >= GREEN
    for k, (col, on) in enumerate([('#ff3b3b', not g), ('#ffb02e', False), ('#3bff7a', g)]):
        cy = 935 + k * 58
        circle(ctx, x, cy, 22, hexc(col) if on else hexc('#3a3c44'))
        if on: glow(ctx, x, cy, 90, hexc(col), 0.45)

def storm(ctx, cx, cy, t, t_clear, sc=1.0, seed=0, appear=None):
    """a small personal rain cloud; clears into a little sun at t_clear"""
    a_in = 1.0 if appear is None else sstep(appear, appear + 0.8, t)
    if a_in <= 0: return
    q = sstep(t_clear, t_clear + 0.9, t) if t_clear else 0.0
    rain = a_in * (1 - sstep(t_clear, t_clear + 0.35, t)) if t_clear else a_in
    y = cy - 40 * q + 3 * math.sin(t * 1.7 + seed)
    s = 62 * sc * (1 - 0.35 * q) * (0.6 + 0.4 * a_in)
    if rain > 0.02:
        rnd = random.Random(seed)
        for k in range(14):
            ph = (t * 2.4 + rnd.random()) % 1
            rx = cx + rnd.uniform(-1.2, 1.2) * s
            y0 = y + 0.5 * s + ph * 130 * sc
            line(ctx, [(rx, y0), (rx - 6 * sc, y0 + 22 * sc)], 3 * sc, hexc('#9fc3ff'), 0.8 * rain * (1 - ph * 0.6))
    col = mixc(hexc('#2c303b'), hexc('#ffffff'), q)
    ca = a_in * (1 - sstep(t_clear + 1.4, t_clear + 2.4, t)) if t_clear else a_in
    cloud(ctx, cx, y - 3, s * 1.07, ca * 0.55 * (1 - q), hexc('#a9b4c8'))
    cloud(ctx, cx, y, s, ca, col)
    if t_clear and q > 0:
        sa = q * (1 - sstep(t_clear + 2.2, t_clear + 3.0, t))
        sx, sy = cx + 0.7 * s, y - 0.35 * s
        for k in range(10):
            ang = k / 10 * 6.283 + t * 0.6
            line(ctx, [(sx + math.cos(ang) * 30 * sc, sy + math.sin(ang) * 30 * sc), (sx + math.cos(ang) * 44 * sc, sy + math.sin(ang) * 44 * sc)], 4 * sc, hexc('#ffd34a'), sa)
        circle(ctx, sx, sy, 22 * sc, hexc('#ffd34a'), sa)
        glow(ctx, sx, sy, 110 * sc, hexc('#ffe9a0'), 0.45 * sa)

def flower(ctx, x, y, col, s=1.0, a=1.0, stem=26):
    line(ctx, [(x, y), (x - 2 * s, y + stem * s)], 3 * s, hexc('#3f8f4a'), a)
    for k in range(5):
        ang = k / 5 * 6.283
        circle(ctx, x + math.cos(ang) * 7 * s, y + math.sin(ang) * 7 * s, 6 * s, hexc(col), a)
    circle(ctx, x, y, 4.5 * s, hexc('#ffb02e'), a)

def driver(ctx, i, t, x):
    d = DRV[i]; cleared = t > CLEAR[i]
    fig = dict(x=x + 18, ground=1412, u=DU, f=1, pose=dict(STAND, lean=-0.03), coat=d['coat'], skirt=False, buttons=(0, 0),
               hair=d['hair'], glasses=d.get('glasses', False), mouth='smile' if cleared else 'sad', brow='up' if cleared else 'sad', hide_fa=True, hide_ba=True)
    if i == 3:
        if t < WINDOW: fig['mouth'] = 'flat'; fig['brow'] = 'flat'
        elif t < CLEAR[3]: fig['mouth'] = 'flat'; fig['brow'] = 'up'; fig['f'] = -1
        else: fig['f'] = -1 if t < DRIVE - 0.2 else 1
    else:
        near = abs(girl_x(t) - (C[i] - 40)) < 30 and GIVE[i] - 1.0 < t < GIVE[i] + 1.4
        if near: fig['f'] = -1; fig['pose'] = dict(STAND, head=0.12)
        if t > DRIVE: fig['f'] = 1
    return draw_figure(ctx, alive(fig, t, i * 1.3))

def car(ctx, i, t, cache):
    x = car_x(i, t); col = hexc(CARC[i])
    by = ROADY - 34
    # cabin (behind) with interior
    ctx.new_path(); ctx.move_to(x - 130, by - 92); ctx.line_to(x - 98, by - 178); ctx.line_to(x + 62, by - 178); ctx.line_to(x + 118, by - 92); ctx.close_path()
    setc(ctx, mixc(col, hexc('#000000'), 0.15)); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 112, by - 98); ctx.line_to(x - 88, by - 166); ctx.line_to(x + 56, by - 166); ctx.line_to(x + 100, by - 98); ctx.close_path()
    setc(ctx, hexc('#1a2130')); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.rectangle(x - 300, 0, 600, by - 8); ctx.clip()
    sk = driver(ctx, i, t, x)
    ctx.restore()
    cache['drv%d' % i] = sk
    # body
    rrect(ctx, x - 175, by - 100, 350, 96, 28, col)
    rect(ctx, x - 175, by - 60, 350, 6, mixc(col, hexc('#000000'), 0.3))
    rrect(ctx, x + 150, by - 82, 24, 16, 6, hexc('#ffe9b0'), 0.9)
    rrect(ctx, x - 176, by - 82, 16, 18, 5, hexc('#ff3b3b'), 0.9)
    if t < GREEN: glow(ctx, x - 168, by - 74, 50, hexc('#ff3b3b'), 0.35)
    rect(ctx, x - 6, by - 92, 2, 70, mixc(col, hexc('#000000'), 0.35))
    rrect(ctx, x + 30, by - 74, 26, 6, 3, hexc('#d8d8d8'), 0.8)
    for wx in (x - 112, x + 112):
        circle(ctx, wx, by + 0, 34, hexc('#15161a')); circle(ctx, wx, by, 15, hexc('#9a9ea8'))
        ang = (car_x(i, t) - C[i]) / 34
        line(ctx, [(wx, by), (wx + 13 * math.cos(ang), by + 13 * math.sin(ang))], 3, hexc('#5a5e68'))
    # glass (front side window can come down for car 3)
    down = sstep(WINDOW, WINDOW + 0.8, t) if i == 3 else (sstep(GIVE[i] - 0.9, GIVE[i] - 0.5, t) * (1 - sstep(GIVE[i] + 0.9, GIVE[i] + 1.4, t)) if i < 3 else 0)
    ctx.new_path(); ctx.move_to(x - 112, by - 98); ctx.line_to(x - 88, by - 166); ctx.line_to(x - 10, by - 166); ctx.line_to(x - 10, by - 98); ctx.close_path()
    setc(ctx, hexc('#9fb8d8'), 0.32); ctx.fill()
    gtop = by - 166 + 68 * down
    if gtop < by - 99:
        ctx.new_path(); ctx.move_to(x - 4, gtop); ctx.line_to(x + 56 + (44 * (gtop - (by - 166)) / 68), gtop); ctx.line_to(x + 100, by - 98); ctx.line_to(x - 4, by - 98); ctx.close_path()
        setc(ctx, hexc('#9fb8d8'), 0.32); ctx.fill()
        # rain beads on the glass
        if rain_amt(t) > 0.1 and t < CLEAR[i]:
            rnd = random.Random(i)
            for k in range(6):
                bx = x + rnd.uniform(4, 80); byy = gtop + ((rnd.random() + t * 0.3) % 1) * (by - 98 - gtop)
                circle(ctx, bx, byy, 2.5, hexc('#e6f0ff'), 0.6)
    line(ctx, [(x - 130, by - 92), (x - 98, by - 178), (x + 62, by - 178), (x + 118, by - 92)], 7, mixc(col, hexc('#000000'), 0.25))
    # flower on the dashboard once given
    if (i < 3 and t > GIVE[i] + 0.3) or (i == 3 and t > WINDOW + 0.5):
        flower(ctx, x + 84, by - 120, FLC[i], 0.9, 1.0, stem=18)
    cache['car%d' % i] = (x, by)

def hood_up(ctx, sk, a=1.0):
    hx, hy = sk['head']; hr = sk['hr']
    ctx.new_path(); ctx.arc(hx - sk['f'] * hr * 0.12, hy - hr * 0.05, hr * 1.18, math.pi * 0.95, math.pi * 2.05); ctx.close_path()
    setc(ctx, RAINCOAT, a); ctx.fill()

def girl(ctx, t, cache):
    x = girl_x(t)
    walking = any(a < t < b for a, b in [(3.2, 5.0), (6.7, 7.9), (9.3, 10.5), (11.9, 13.0)])
    fig = dict(x=x, ground=GG, u=GU, f=1, pose=walk_pose(t * 7.5, amp=0.7) if walking else dict(STAND), coat=RAINCOAT, skirt=True,
               skirt_len=0.3, buttons=(3, 3), hair=('pony', hexc('#3a2418')), headr=1.15, mouth='smile', brow='up')
    reach = None
    for g in GIVE:
        if g - 0.6 < t < g + 0.5: reach = sstep(g - 0.6, g - 0.2, t) * (1 - sstep(g + 0.2, g + 0.5, t))
    if OFFER3 < t < LEAVE3 + 0.5:
        reach = sstep(OFFER3, OFFER3 + 0.4, t) * (1 - sstep(LEAVE3 + 0.2, LEAVE3 + 0.5, t))
    if reach:
        fig['fa_t'] = (lambda sk, r=reach: (lerp(sk['sh'][0] + 0.3 * sk['u'], sk['sh'][0] + 1.25 * sk['u'], r), lerp(sk['sh'][1] + 0.9 * sk['u'], sk['sh'][1] - 1.1 * sk['u'], r)))
        fig['pose'] = dict(STAND, head=-0.2 * reach)
    # bucket in the back hand
    fig['ba_t'] = (lambda sk: (sk['sh'][0] - 0.35 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
    if OFFER3 + 0.4 < t < WINDOW:
        fig['mouth'] = 'flat'
    if t > LEAVE3 + 0.5:
        fig['brow'] = 'sad'; fig['mouth'] = 'sad'
        if t < UMB: fig['x'] = x + 2.2 * math.sin(t * 40) * sstep(HERCLOUD, HERCLOUD + 0.6, t)    # shivering
        fig['pose'] = dict(STAND, head=0.12, lean=-0.02)
    if t > UMB:
        fig['pose'] = dict(STAND, head=-0.22); fig['brow'] = 'up'; fig['mouth'] = 'o' if t < UMB + 0.8 else 'smile'
    if t > HERCLEAR:
        fig['mouth'] = 'smile'
    if t > DRIVE:
        k = t - DRIVE
        fig['pose'] = dict(STAND, head=-0.25 * sstep(SUN, SUN + 1, t))
        # waves goodbye with the free hand
        if k < 3.4: fig['fa_t'] = (lambda sk: (sk['sh'][0] + (0.7 + 0.25 * math.sin(t * 9)) * sk['u'], sk['sh'][1] - 1.25 * sk['u']))
    def back(ctx, sk):
        h = sk['hand_b']
        n = flowers_left(t)
        for k in range(n):
            flower(ctx, h[0] - 14 + k * 10, h[1] - 6 - (k % 2) * 8, FLC[3 - k] if k < 4 else '#fff', 0.85, 1.0, stem=22)
    fig['behind'] = back
    sk = draw_figure(ctx, alive(fig, t, 0.7))
    hood_up(ctx, sk, 0.9 if t < SUN + 0.5 else 0.9 * (1 - sstep(SUN + 0.5, SUN + 1.2, t)))
    # her eye/face stays visible: redraw a small eye over the hood edge if needed (hood sits behind the face line)
    hb = sk['hand_b']
    # bucket
    ctx.new_path(); ctx.move_to(hb[0] - 18, hb[1] + 4); ctx.line_to(hb[0] + 18, hb[1] + 4); ctx.line_to(hb[0] + 13, hb[1] + 36); ctx.line_to(hb[0] - 13, hb[1] + 36); ctx.close_path()
    setc(ctx, hexc('#a8b0bc')); ctx.fill()
    rect(ctx, hb[0] - 18, hb[1] + 4, 36, 4, hexc('#d8dee8'))
    # flower in the reaching hand
    if reach:
        hf = sk['hand_f']
        idx = [i for i, g in enumerate(GIVE) if g - 0.6 < t < g + 0.5]
        if (idx and t < GIVE[idx[0]]) or (OFFER3 < t < LEAVE3):
            flower(ctx, hf[0] + 4, hf[1] - 18, FLC[idx[0]] if idx else FLC[3], 1.0, 1.0, stem=20)
    if HERCLOUD - 0.2 < t < UMB + 0.6:
        tear = sstep(HERCLOUD + 0.8, HERCLOUD + 1.2, t)
        if tear > 0: tear_drops(ctx, sk, t - HERCLOUD - 0.8, rate=1.0, a=tear * (1 - sstep(UMB, UMB + 0.6, t)))
    cache['girl'] = sk
    return sk

def umbrella(ctx, t, cache):
    if t < UMB - 0.4: return
    g = cache['girl']; d = cache['drv3']
    o = sstep(UMB - 0.4, UMB + 0.3, t)
    hx, hy = g['head']
    if t < DRIVE - 0.3:
        # he holds it out of the window, over her
        hand = (d['sh'][0] - 70 * o, d['sh'][1] + 10)
        line(ctx, [d['sh'], (d['sh'][0] - 35 * o, d['sh'][1] + 18), hand], 0.21 * DU, d.get('coat', BODY) if False else hexc('#23252e'))
        circle(ctx, hand[0], hand[1], 0.13 * DU, hexc('#23252e'))
        top = (hx + 6, hy - 130)
        line(ctx, [hand, top], 4, hexc('#2a2a2a'))
    else:
        # now she holds it, resting on her shoulder
        k = sstep(DRIVE - 0.3, DRIVE + 0.3, t)
        h = g['hand_b'] if False else (g['sh'][0] - 6, g['sh'][1] + 30)
        top = (hx - 10 - 40 * sstep(SUN + 0.6, SUN + 1.6, t), hy - 120 + 10 * sstep(SUN + 0.6, SUN + 1.6, t))
        line(ctx, [h, top], 4, hexc('#2a2a2a'))
        circle(ctx, h[0], h[1], 0.13 * GU, hexc('#15171e'))
    r = 110 * o; tilt = -0.18 * sstep(SUN + 0.6, SUN + 1.6, t)
    ctx.save(); ctx.translate(*top); ctx.rotate(tilt)
    ctx.new_path(); ctx.arc(0, 18, r, math.pi, 2 * math.pi)
    for k in range(4):
        x0 = r - k * r / 2; ctx.curve_to(x0 - r / 8, 18 - 10, x0 - r * 3 / 8, 18 - 10, x0 - r / 2, 18)
    ctx.close_path(); setc(ctx, hexc('#1e2028')); ctx.fill()
    for k in (-0.5, 0, 0.5):
        line(ctx, [(0, 18 - r), (k * r, 18)], 2, hexc('#3a3d48'))
    ctx.new_path(); ctx.arc(0, 18, r, math.pi * 1.1, math.pi * 1.4); ctx.set_line_width(4); setc(ctx, hexc('#5a5e6c'), 0.6); ctx.stroke()
    ctx.restore()

def rainbow(ctx, t):
    a = sstep(SUN + 0.8, SUN + 2.6, t)
    if a <= 0: return
    cols = ['#ff5a5a', '#ffa64a', '#ffe24a', '#6ad46a', '#5aa8ff', '#9a7aff']
    for k, c in enumerate(cols):
        ctx.new_path(); ctx.arc(1560, 1440, 720 - k * 26, math.pi * 1.08, math.pi * 1.92); ctx.set_line_width(26); setc(ctx, hexc(c), 0.32 * a); ctx.stroke()

CAM = [(0, 0.66, 1050), (3.4, 0.66, 1050), (4.9, 1.5, C[0] + 40), (6.8, 1.5, C[0] + 40), (7.9, 1.5, C[1] + 40), (9.4, 1.5, C[1] + 40),
       (10.5, 1.5, C[2] + 40), (12.0, 1.5, C[2] + 40), (13.1, 1.5, C[3] + 30), (15.8, 1.5, C[3] + 30), (16.7, 1.75, C[3] + 10),
       (19.8, 1.75, C[3] + 10), (21.8, 1.0, C[3] + 120), (24.4, 1.15, C[3] + 20), (30, 1.3, C[3] - 20)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0), (t1, z1, x1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k)
    return CAM[-1][1:]

FY = 1250; SY = 1240

def screen_rain(ctx, t):
    r = rain_amt(t)
    if r <= 0.01: return
    rnd = random.Random(9)
    for k in range(110):
        x0 = rnd.uniform(-100, FW + 200); sp = rnd.uniform(1.6, 2.4); ph = (t * sp + rnd.random()) % 1
        y = 600 + ph * 1500; x = x0 - ph * 160
        line(ctx, [(x, y), (x - 9, y + 46)], 2.2, hexc('#c9d9f0'), 0.28 * r)

def frame(ctx, t, cache):
    z, cx = cam(t)
    s = sun_amt(t)
    top = mixc(hexc('#4a5262'), hexc('#6fb0ea'), s); bot = mixc(hexc('#7d8594'), hexc('#ffd6a0'), s)
    vgrad(ctx, 0, FH, top, bot)
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -FY)
    if s > 0:
        glow(ctx, 2300, 420, 900, hexc('#fff0c0'), 0.6 * s)
        for k in range(9):
            ang = 2.2 + k * 0.12
            ctx.new_path(); ctx.move_to(2300, 420); ctx.line_to(2300 + math.cos(ang) * 2600, 420 + math.sin(ang) * 2600); ctx.line_to(2300 + math.cos(ang + 0.04) * 2600, 420 + math.sin(ang + 0.04) * 2600); ctx.close_path()
            setc(ctx, hexc('#fff4d0'), 0.08 * s); ctx.fill()
    rainbow(ctx, t)
    city(ctx, t)
    traffic_light(ctx, t)
    for i in range(4): car(ctx, i, t, cache)
    # the flower she left on car 3's window ledge, then in his hand
    if LEAVE3 < t < CLEAR[3]:
        x3, by3 = cache['car3']
        if t < WINDOW + 0.5: flower(ctx, x3 + 40, by3 - 118 + 40 * sstep(WINDOW, WINDOW + 0.5, t), FLC[3], 1.0, sstep(LEAVE3, LEAVE3 + 0.2, t) * (1 - sstep(WINDOW + 0.3, WINDOW + 0.5, t)), stem=18)
    for i in range(4):
        x, by = cache['car%d' % i]
        storm(ctx, x - 10, by - 290, t, CLEAR[i], 1.0, seed=i * 7)
    girl(ctx, t, cache)
    storm(ctx, girl_x(t) - 95, GG - 300, t, HERCLEAR, 0.75, seed=31, appear=HERCLOUD)
    umbrella(ctx, t, cache)
    ctx.restore()
    screen_rain(ctx, t)
    gr = cairo.LinearGradient(0, 0, 0, 720); gr.add_color_stop_rgba(0, 0.03, 0.04, 0.07, 0.9); gr.add_color_stop_rgba(0.82, 0.03, 0.04, 0.07, 0.7); gr.add_color_stop_rgba(1, 0.03, 0.04, 0.07, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 720); ctx.set_source(gr); ctx.fill()
    # captions – top band only
    a1 = sstep(0.0, 0.25, t) * (1 - sstep(4.9, 5.4, t)); a2 = sstep(1.3, 1.8, t) * (1 - sstep(4.9, 5.4, t))
    fit(ctx, "EVERY CAR AT THE RED LIGHT", 330, 64, hexc('#ffffff'), a1)
    fit(ctx, "HAD ITS OWN STORM...", 420, 64, hexc("#9fc3ff"), a2)
    captions(ctx, t, "SHE HAD NO UMBRELLA.", "ONLY A BUCKET OF FLOWERS.", 5.5, 6.6, 12.3)
    captions(ctx, t, "ONE WINDOW STAYED SHUT.", "AND HER BUCKET WAS EMPTY.", 13.0, 14.6, 16.1, col2='#ff9a8a')
    captions(ctx, t, "THEN IT CAME DOWN.", "HE GAVE HER HIS UMBRELLA.", 16.5, 17.3, 20.3)
    captions(ctx, t, "THE LIGHT TURNED GREEN.", "NOBODY DROVE AWAY IN THE RAIN.", 20.6, 21.8, 24.7)
    if t > THESIS_T:
        b1 = sstep(THESIS_T, THESIS_T + 0.6, t); b2 = sstep(THESIS_T + 1.2, THESIS_T + 1.8, t); b3 = sstep(THESIS_T + 2.4, THESIS_T + 3.0, t)
        fit(ctx, "KINDNESS WON'T STOP THE RAIN.", 330, 66, hexc('#ffffff'), b1)
        fit(ctx, "BUT NOBODY HAS TO", 450, 84, hexc('#ffd27a'), b2)
        fit(ctx, "STAND IN IT ALONE.", 548, 84, hexc('#ffd27a'), b2)
        text_center(ctx, "Tag someone who was sunshine on your grey day.", FW / 2, 632, 36, (1, 1, 1, 0.92), b3, weight=cairo.FONT_WEIGHT_NORMAL)
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
