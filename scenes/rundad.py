from kit import *

# HE RAN PAST HER WINDOW – his little girl needs a piece of his liver, but he isn't healthy enough to give
# it yet. Every morning at 5 AM he runs past her hospital window; she cheers him on with paper signs.
# Day 112 the needle hits green. Two beds, two hands, two matching hearts. One year later they run together.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'dl', 15.0)

FL = 1350
DADC = hexc('#5b6b8a'); DAD_RUN = hexc('#d1342f'); DAD_H = hexc('#2a1a10')
GIRLC = hexc('#9cc9e8'); GIRL_H = hexc('#5a3020'); GIRL_RUN = hexc('#e9a23b')
GOLD = hexc('#ffd23f')

S_RUN = 7.0          # street montage
PASS = [(7.0, 'MARCH', 'GO DAD!', 1.0, 'bare'), (9.7, 'JUNE', '-9 KG!', 0.72, 'green'), (12.35, 'SEPTEMBER', 'ALMOST!', 0.48, 'gold')]
PDUR = 2.65
S_SCALE = 15.0       # day 112, the scale
NEEDLE = (15.5, 17.1)
JUMP = 17.15
S_BEDS = 19.5        # two beds, night
S_END = 25.0         # one year later
THESIS = 25.3
CUTS = [S_RUN, PASS[1][0], PASS[2][0], S_SCALE, S_BEDS, S_END]

def fig(x, u, f, coat, hair, ground=FL, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def fit(ctx, s, size, maxw=990):
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    return size if w <= maxw else size * maxw / w

def ftext(ctx, s, y, size, col, a):
    atext(ctx, s, FW / 2, y, fit(ctx, s, size), hexc(col) if isinstance(col, str) else col, a)

def belly(b, col):
    def f_(ctx, sk):
        if b <= 0.05: return
        u = sk['u']; f = sk['f']; p = lerp2(sk['hip'], sk['sh'], 0.38)
        ctx.new_path(); ctx.save(); ctx.translate(p[0] + f * 0.16 * u * b, p[1]); ctx.scale(0.36 * u * (0.6 + 0.4 * b), 0.42 * u * (0.7 + 0.3 * b))
        ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col); ctx.fill()
    return f_

def crown(ctx, sk, a=1.0, tilt=0.0):
    hx, hy = sk['head']; hr = sk['hr']
    ctx.save(); ctx.translate(hx, hy - hr * 0.82); ctx.rotate(tilt)
    w = hr * 0.95; h = hr * 0.7
    ctx.new_path(); ctx.move_to(-w, 0)
    for i in range(5):
        x0 = -w + i * 2 * w / 4
        ctx.line_to(x0, -h if i % 2 == 0 else -h * 0.45)
    ctx.line_to(w, 0); ctx.close_path(); setc(ctx, GOLD, a); ctx.fill_preserve(); ctx.set_line_width(hr * 0.08); setc(ctx, hexc('#c48a1a'), a); ctx.stroke()
    for i in (0, 2, 4): circle(ctx, -w + i * 2 * w / 4, -h, hr * 0.1, hexc('#ff6b8b'), a)
    ctx.restore()

def headband(ctx, sk, col):
    hx, hy = sk['head']; hr = sk['hr']
    ctx.save(); ctx.new_path(); ctx.arc(hx, hy, hr * 1.02, 0, 6.3); ctx.clip()
    rect(ctx, hx - hr * 1.2, hy - hr * 0.62, hr * 2.4, hr * 0.26, col); ctx.restore()
    line(ctx, [(hx - sk['f'] * hr * 0.95, hy - hr * 0.5), (hx - sk['f'] * hr * 1.5, hy - hr * 0.3)], hr * 0.14, col)

def patch(ctx, x, y, s, a=1.0):
    heart(ctx, x, y, s, hexc('#ffffff'), a)
    for k in (-0.35, 0, 0.35): line(ctx, [(x + k * s - 0.12 * s, y - 0.35 * s), (x + k * s + 0.12 * s, y - 0.2 * s)], max(1.5, s * 0.1), hexc('#e2475e'), a)

# ------------------------------------------------------------------ hospital room
def room(ctx, t, night=False):
    top, bot = ('#0f1830', '#1b2a4a') if night else ('#cfe0e6', '#e8f0ef')
    vgrad(ctx, 560, FL, hexc(top), hexc(bot), -200, 1300)
    rect(ctx, -200, FL - 30, 1500, 30, hexc('#7f9aa6') if not night else hexc('#22324f'))
    vgrad(ctx, FL, 2100, hexc('#b9c7cc') if not night else hexc('#1a2236'), hexc('#8e9fa6') if not night else hexc('#0d1220'), -200, 1300)
    for i in range(10): rect(ctx, -200 + i * 160, FL, 3, 800, hexc('#000000'), 0.06)

def window_l(ctx, t, x0, y0, w, h, night=False, dawn=0.0):
    rect(ctx, x0 - 14, y0 - 14, w + 28, h + 28, hexc('#f4f4f0') if not night else hexc('#3a4660'))
    if night:
        vgrad(ctx, y0, y0 + h, hexc('#060a1c'), hexc('#18244a'), x0, x0 + w)
        rnd = random.Random(3)
        for i in range(14): circle(ctx, x0 + rnd.uniform(10, w - 10), y0 + rnd.uniform(10, h * 0.7), rnd.uniform(1.5, 3), hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 2 + i))
        circle(ctx, x0 + w * 0.72, y0 + h * 0.28, 26, hexc('#f6f0d0')); circle(ctx, x0 + w * 0.72 + 12, y0 + h * 0.28 - 6, 24, hexc('#060a1c'))
    else:
        vgrad(ctx, y0, y0 + h, hexc('#8fc3ea'), hexc('#f6e2c8'), x0, x0 + w)
        for k in range(5):
            bx = x0 + 10 + k * w / 5; bh = 60 + (k * 37) % 70
            rect(ctx, bx, y0 + h - bh, w / 5 - 12, bh, hexc('#7d94b0'), 0.8)
        cloud(ctx, x0 + w * 0.3 + 10 * math.sin(t * 0.3), y0 + h * 0.25, 26, 0.9)
    rect(ctx, x0 + w / 2 - 5, y0, 10, h, hexc('#f4f4f0') if not night else hexc('#3a4660'))
    rect(ctx, x0, y0 + h / 2 - 5, w, 10, hexc('#f4f4f0') if not night else hexc('#3a4660'))

def chart(ctx, t, val, ok=0.0):
    x0, y0, w, h = 480, 760, 250, 160
    rect(ctx, x0 + 6, y0 + 8, w, h, hexc('#000000'), 0.15)
    rect(ctx, x0, y0, w, h, hexc('#ffffff'))
    rect(ctx, x0, y0, w, 44, hexc('#3d7cc4'))
    text_center(ctx, "LIVER DONOR: DAD", x0 + w / 2, y0 + 31, 24, (1, 1, 1, 1), shadow=False)
    bx, by, bw = x0 + 22, y0 + 82, w - 44
    for i in range(40):
        c = mixc(hexc('#e2475e'), hexc('#3ddc84'), sstep(0.55, 0.85, i / 40))
        rect(ctx, bx + i * bw / 40, by, bw / 40 + 1, 22, c)
    nx = bx + bw * val
    ctx.new_path(); ctx.move_to(nx, by - 4); ctx.line_to(nx - 11, by - 22); ctx.line_to(nx + 11, by - 22); ctx.close_path(); setc(ctx, hexc('#1b2133')); ctx.fill()
    s = "READY" if ok > 0.5 else "NOT YET"
    text_center(ctx, s, x0 + w / 2, y0 + 142, 28, hexc('#2aa866') if ok > 0.5 else hexc('#e2475e'), shadow=False)

def bed_side(ctx, t, x0=600, x1=975, front=True):
    """profile bed, headboard on the right. front=False draws only the back part"""
    my = 1185
    if not front:
        rect(ctx, x1 - 18, 1010, 26, FL - 1010, hexc('#c7d2d8')); rect(ctx, x1 - 18, 1010, 26, 10, hexc('#9fb0b8'))
        rrect(ctx, x1 - 120, my - 70, 110, 60, 22, hexc('#ffffff'))
        return
    rrect(ctx, x0, my - 40, x1 - x0, 62, 18, hexc('#f1f4f6'))
    rect(ctx, x0 + 10, my + 22, x1 - x0 - 20, 16, hexc('#9fb0b8'))
    for x in (x0 + 26, x1 - 40): rect(ctx, x, my + 38, 12, FL - my - 44, hexc('#7f9098')); circle(ctx, x + 6, FL - 8, 10, hexc('#3a4652'))
    rect(ctx, x0 - 8, 1110, 18, FL - 1110, hexc('#c7d2d8'))

def blanket_side(ctx, x0, x1, y):
    ctx.new_path(); ctx.move_to(x0, y + 50); ctx.curve_to(x0, y - 4, x0 + 60, y - 6, x0 + 120, y - 4)
    ctx.line_to(x1, y - 8); ctx.line_to(x1, y + 50); ctx.close_path(); setc(ctx, hexc('#f7c9d3')); ctx.fill()
    for k in range(6): line(ctx, [(x0 + 40 + k * 60, y + 4), (x0 + 40 + k * 60, y + 48)], 3, hexc('#e9a9b8'), 0.7)

def girl_in_bed(ctx, t, mood='sad', arms=None, cache=None):
    d = fig(0, 46, -1, GIRLC, ('pony', GIRL_H), hip=(872, 1186), headr=1.15, mouth='flat' if mood == 'sad' else 'smile',
            brow='sad' if mood == 'sad' else 'up')
    d['pose'] = dict(lean=-0.2, head=0.12 if mood == 'sad' else -0.05, bl=(1.57, 0.0), fl=(1.57, 0.0), ba=(0.2, 0.4), fa=(0.5, 0.9))
    if arms: d.update(arms)
    d['front_extra'] = lambda ctx, sk: blanket_side(ctx, 618, 955, 1172)
    sk = draw_figure(ctx, alive(d, t, 2))
    crown(ctx, sk, 1.0, 0.1)
    return sk

# ------------------------------------------------------------------ A: the news
def scene_news(ctx, t, cache):
    room(ctx, t)
    window_l(ctx, t, 140, 770, 260, 300)
    chart(ctx, t, 0.22 + 0.02 * math.sin(t * 1.4), 0)
    bed_side(ctx, t, front=False)
    # dad stands behind the bed, holds her hand
    look = sstep(0.8, 1.4, t) * (1 - sstep(3.4, 3.9, t))
    dd = fig(735, 64, 1, DADC, ('short', DAD_H), mouth='flat', brow='sad')
    dd['pose'] = dict(STAND, lean=0.04, head=-0.25 * look)
    if look > 0.5: dd['f'] = -1      # turns to read the chart
    dd['front_extra'] = belly(1.0, DADC)
    hold = (815, 1122)
    if dd['f'] == 1: dd['fa_t'] = (lambda sk: hold)
    sk = draw_figure(ctx, alive(dd, t, 1))
    cache['dad'] = sk
    bed_side(ctx, t)
    g = girl_in_bed(ctx, t, 'sad', arms=dict(fa_t=(lambda sk: (hold[0] + 6, hold[1] + 4))), cache=cache)
    cache['girl'] = g
    if 3.9 < t < 6.9:
        cache['bub'] = (sk['head'], ["I'll get there,", "kiddo. Promise."], sstep(3.9, 4.1, t) * (1 - sstep(6.7, 6.9, t)), False)

# ------------------------------------------------------------------ B: 5 AM runs
def tree(ctx, x, y, kind, t):
    line(ctx, [(x, y), (x - 6, y - 220)], 22, hexc('#4a3020'))
    for (a, l) in [(-0.7, 110), (0.6, 120), (-0.2, 90), (1.0, 80)]:
        line(ctx, [(x - 6, y - 170), (x - 6 + math.sin(a) * l, y - 170 - math.cos(a) * l)], 9, hexc('#4a3020'))
    if kind == 'bare': return
    col = {'green': '#3f9a5a', 'gold': '#e08a2a', 'pink': '#f4a6c0'}[kind]
    rnd = random.Random(7)
    for i in range(26):
        circle(ctx, x - 6 + rnd.uniform(-130, 130), y - 250 + rnd.uniform(-90, 70), rnd.uniform(34, 52), mixc(hexc(col), hexc('#ffffff'), rnd.uniform(0, 0.15)), 0.95)
    if kind == 'gold':
        for i in range(9):
            ph = (t * 0.35 + i / 9) % 1
            lx = x - 120 + i * 30 + 40 * math.sin(t * 2 + i); ly = y - 220 + ph * 260
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(t * 3 + i); ctx.scale(1, 0.5); circle(ctx, 0, 0, 9, hexc('#e08a2a'), 1 - ph); ctx.restore()

def street(ctx, t, glowk, season, sign, sign_a, final=False):
    sky = [hexc('#1a2350'), hexc('#e98a6a')] if not final else [hexc('#3a6ab0'), hexc('#ffd08a')]
    vgrad(ctx, 560, 1300, sky[0], sky[1], -200, 1300)
    circle(ctx, 300, 1230, 120 if final else 70, hexc('#ffd27a'), 0.5 if final else 0.35)
    rnd = random.Random(2)
    for i in range(12):
        bx = -40 + i * 100; bh = 120 + rnd.uniform(0, 160)
        rect(ctx, bx, 1300 - bh, 92, bh, hexc('#2b3358') if not final else hexc('#5f75a6'), 0.8)
    # hospital
    rect(ctx, 640, 740, 420, 560, hexc('#e9e4dc') if final else hexc('#b9b6c8'))
    rect(ctx, 640, 740, 420, 18, hexc('#9a98ad'))
    rect(ctx, 820, 690, 70, 50, hexc('#d1342f')); rect(ctx, 849, 698, 12, 34, hexc('#ffffff')); rect(ctx, 838, 709, 34, 12, hexc('#ffffff'))
    for r in range(4):
        for c in range(3):
            wx, wy = 670 + c * 130, 780 + r * 125
            if (r, c) == (1, 1): continue
            lit = (r * 3 + c) % 3 != 0 and not final
            rect(ctx, wx, wy, 100, 90, hexc('#ffd98a') if lit else hexc('#5a6380'), 0.85)
    # her window
    wx, wy, ww, wh = 790, 895, 170, 150
    rect(ctx, wx - 8, wy - 8, ww + 16, wh + 16, hexc('#f4f4f0'))
    rect(ctx, wx, wy, ww, wh, hexc('#ffe2a8') if not final else hexc('#cfe0e6'))
    rect(ctx, wx + ww / 2 - 4, wy, 8, wh, hexc('#f4f4f0'))
    if not final:
        warmglow(ctx, wx + ww / 2, wy + wh / 2, 160, 0.18)
        hop = abs(math.sin(t * 7)) * 6 * sign_a
        g = fig(0, 34, -1, GIRLC, ('pony', GIRL_H), hip=(wx + 128, wy + wh + 30 - hop), headr=1.15, mouth='smile', brow='up')
        sx, sy = wx + 62, wy + 62 - hop
        g['fa_t'] = (lambda sk: (sx + 40, sy + 18)); g['ba_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
        ctx.save(); ctx.new_path(); ctx.rectangle(wx, wy - 40, ww, wh + 40); ctx.clip()
        sk = draw_figure(ctx, g); crown(ctx, sk, 1.0, 0.1)
        ctx.restore()
        if sign_a > 0:
            rect(ctx, sx - 58, sy - 36, 116, 58, hexc('#ffffff'), sign_a)
            ctx.new_path(); ctx.rectangle(sx - 58, sy - 36, 116, 58); ctx.set_line_width(3); setc(ctx, hexc('#1b2133'), sign_a); ctx.stroke()
            atext(ctx, sign, sx, sy + 8, fit(ctx, sign, 36, 100), hexc('#e2475e'), sign_a)
        rect(ctx, wx, wy + wh - 22, ww, 22, hexc('#f4f4f0'))
    else:
        heart(ctx, wx + ww / 2, wy + wh / 2 + 10, 46, hexc('#ff6b8b'))
        rect(ctx, wx + ww / 2 - 26, wy + wh / 2 - 40, 52, 10, hexc('#f4f4f0'), 0.9)
    tree(ctx, 200, 1300, season, t)
    # lamp
    line(ctx, [(560, 1300), (560, 960), (520, 940)], 10, hexc('#2a2f40'))
    circle(ctx, 515, 948, 14, hexc('#fff3c4'), 0.9 if not final else 0.3)
    if not final: warmglow(ctx, 515, 1000, 260, 0.14)
    # pavement + road
    rect(ctx, -200, 1300, 1500, 60, hexc('#8a8f9c') if final else hexc('#4a5068'))
    for i in range(12): rect(ctx, -200 + i * 130, 1300, 3, 60, hexc('#000000'), 0.15)
    vgrad(ctx, 1360, 2100, hexc('#2c303c') if not final else hexc('#4a505e'), hexc('#15171e'), -200, 1300)
    for i in range(8): rect(ctx, -100 + i * 180, 1640, 100, 12, hexc('#e8e0c0'), 0.6)
    if season == 'bare' and not final:
        rnd = random.Random(9)
        for i in range(60):
            x = rnd.uniform(-50, 1130); y0 = rnd.uniform(560, 1360)
            y = 560 + ((y0 - 560 + t * 900) % 800)
            line(ctx, [(x, y), (x - 6, y + 26)], 2, hexc('#a9c2e2'), 0.45)

def runner_dad(x, t, b, ground=1330, wave=0.0, f=1):
    d = fig(x, 64, f, DAD_RUN, ('short', DAD_H), ground=ground, pose=run_pose(t * 9.5), mouth='o', brow='flat')
    d['front_extra'] = belly(b, DAD_RUN)
    if wave > 0:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - (1.1 + 0.15 * math.sin(t * 14)) * sk['u']))
        d['mouth'] = 'smile'; d['pose']['head'] = -0.3
    return d

def scene_run(ctx, t, cache):
    i = max(k for k in range(3) if PASS[k][0] <= t)
    t0, month, sign, b, season = PASS[i]
    k = (t - t0) / PDUR
    x = lerp(-120, 1200, k)
    under = sstep(560, 700, x) * (1 - sstep(920, 1060, x))
    sign_a = sstep(0.18, 0.32, k)
    street(ctx, t, 0, season, sign, sign_a)
    d = runner_dad(x, t, b, wave=under)
    sk = draw_figure(ctx, d); headband(ctx, sk, hexc('#ffffff'))
    sweat(ctx, sk, t, 0.9)
    cache['run'] = (month, sstep(t0 + 0.05, t0 + 0.3, t) * (1 - sstep(t0 + PDUR - 0.25, t0 + PDUR, t)))

# ------------------------------------------------------------------ C: the scale
def scale_dial(ctx, t, v):
    x, y = 300, 1000
    line(ctx, [(x, y + 60), (x, FL - 20)], 10, hexc('#7f9098'))
    rrect(ctx, 290, FL - 30, 270, 26, 8, hexc('#e6ecef')); rect(ctx, 290, FL - 30, 270, 6, hexc('#9fb0b8'))
    circle(ctx, x, y, 72, hexc('#2a3242')); circle(ctx, x, y, 62, hexc('#ffffff'))
    for i in range(30):
        a0 = math.pi * (1.15 + 0.7 * i / 30); a1 = a0 + math.pi * 0.7 / 30
        c = mixc(hexc('#e2475e'), hexc('#3ddc84'), sstep(0.6, 0.8, i / 30))
        ctx.new_path(); ctx.arc(x, y, 50, a0, a1); ctx.set_line_width(14); setc(ctx, c); ctx.stroke()
    a = math.pi * (1.15 + 0.7 * v)
    line(ctx, [(x, y), (x + 46 * math.cos(a), y + 46 * math.sin(a))], 5, hexc('#1b2133')); circle(ctx, x, y, 7, hexc('#1b2133'))

def scene_scale(ctx, t, cache):
    room(ctx, t)
    window_l(ctx, t, 140, 770, 260, 300)
    v = kf(t, [(S_SCALE, 0.48), (NEEDLE[0], 0.52), (NEEDLE[0] + 0.5, 0.62), (NEEDLE[0] + 0.9, 0.58), (NEEDLE[1], 0.86)])
    ok = sstep(NEEDLE[1] - 0.05, NEEDLE[1], t)
    chart(ctx, t, lerp(0.5, 0.88, ok), ok)
    bed_side(ctx, t, front=False)
    scale_dial(ctx, t, v)
    k = t - JUMP
    dd = fig(470, 64, -1, DADC, ('short', DAD_H), ground=FL - 30, mouth='flat', brow='flat')
    dd['front_extra'] = belly(0.4, DADC)
    if k < 0:
        dd['pose'] = dict(STAND, head=0.35, lean=0.06); dd['mouth'] = 'o' if t > NEEDLE[0] + 0.4 else 'flat'
    else:
        hop = abs(math.sin(k * 6)) * 26 * (1 - sstep(1.6, 2.2, k))
        dd['ground'] = FL - 30 - hop; dd['f'] = 1; dd['mouth'] = 'o' if k < 0.9 else 'smile'; dd['brow'] = 'up'
        dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] - 1.25 * sk['u']))
        dd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.65 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
    sk = draw_figure(ctx, alive(dd, t, 1))
    if k >= 0: burst(ctx, sk['hand_f'][0], sk['hand_f'][1] - 10, clamp(k / 0.9), 1.6)
    bed_side(ctx, t)
    if k < 0: arms = None
    else:
        cl = math.sin(k * 14)
        arms = dict(fa_t=(lambda s_: (s_['sh'][0] - 0.95 * s_['u'], s_['sh'][1] - (0.9 + 0.3 * cl) * s_['u'])),
                    ba_t=(lambda s_: (s_['sh'][0] + 0.45 * s_['u'], s_['sh'][1] - (1.25 - 0.2 * cl) * s_['u'])))
    g = girl_in_bed(ctx, t, 'sad' if k < 0 else 'happy', arms=arms)
    if k >= 0.2:
        for j in range(8):
            ph = ((k - 0.2) * 0.5 + j / 8) % 1
            star(ctx, 700 + j * 40 + 20 * math.sin(j), 1100 - ph * 300, 9 * (1 - ph), hexc('#ffe9b0'), (1 - ph) * sstep(0.2, 0.6, k))
    if 17.4 < t < 19.4:
        cache['bub'] = ((sk['head'][0] + 90, sk['head'][1]), ["I'M READY, KIDDO!"], sstep(17.4, 17.6, t) * (1 - sstep(19.2, 19.4, t)), False)

# ------------------------------------------------------------------ D: two beds
def bed_foot(ctx, x0, w):
    rect(ctx, x0 + 8, 1020, w - 16, 40, hexc('#c7d2d8')); rect(ctx, x0 + 8, 1020, w - 16, 8, hexc('#e6ecef'))
    rrect(ctx, x0 + 20, 1060, w - 40, 70, 26, hexc('#ffffff'))
    rect(ctx, x0, 1300, w, 18, hexc('#9fb0b8'))
    for xx in (x0 + 10, x0 + w - 22): rect(ctx, xx, 1318, 12, FL - 1318, hexc('#7f9098'))

def duvet(x0, w, col, cache=None):
    def f_(ctx, sk):
        ctx.new_path(); ctx.move_to(x0 + 6, 1310); ctx.line_to(x0 + 6, 1182)
        ctx.curve_to(x0 + w * 0.3, 1162, x0 + w * 0.7, 1162, x0 + w - 6, 1182); ctx.line_to(x0 + w - 6, 1310); ctx.close_path()
        setc(ctx, col); ctx.fill()
        rect(ctx, x0 + 6, 1176, w - 12, 20, hexc('#ffffff'), 0.85)
        patch(ctx, sk['sh'][0] + sk['f'] * 4, sk['sh'][1] + 0.38 * sk['u'], 0.2 * sk['u'])
    return f_

def scene_beds(ctx, t, cache):
    room(ctx, t, night=True)
    window_l(ctx, t, 380, 700, 320, 260, night=True)
    warmglow(ctx, 540, 1180, 420, 0.12 + 0.06 * math.sin(t * 1.5))
    bed_foot(ctx, 290, 240); bed_foot(ctx, 550, 240)
    k = t - S_BEDS
    reach = sstep(0.5, 1.6, k)
    meet = (540, 1172)
    dd = fig(0, 58, 1, DADC, ('short', DAD_H), hip=(462, 1206), mouth='smile', brow='up', eyes_closed=(k < 0.6))
    dd['pose'] = dict(STAND, lean=0.0, head=0.15); dd['hide_fl'] = True; dd['hide_ba'] = True
    dd['front_extra'] = duvet(290, 240, hexc('#9ab6d6'))
    dd['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 10, sk['sh'][1] + 70), (meet[0] - 8, meet[1]), reach))
    sk = draw_figure(ctx, dd); crown(ctx, sk, 1.0, 0.15)
    gg = fig(0, 46, -1, GIRLC, ('pony', GIRL_H), hip=(612, 1197), headr=1.15, mouth='smile', brow='up')
    gg['pose'] = dict(STAND, lean=0.0, head=0.12); gg['hide_fl'] = True; gg['hide_ba'] = True
    gg['front_extra'] = duvet(550, 240, hexc('#f7c9d3'))
    gg['fa_t'] = (lambda s_: lerp2((s_['sh'][0] - 10, s_['sh'][1] + 60), (meet[0] + 8, meet[1] + 2), reach))
    g = draw_figure(ctx, alive(gg, t, 2))
    if reach > 0.95:
        glow(ctx, meet[0], meet[1], 60, hexc('#ffd27a'), 0.5)
        for j in range(6):
            ph = ((k - 1.6) * 0.4 + j / 6) % 1
            heart(ctx, meet[0] + 30 * math.sin(j * 2.1 + ph * 4), meet[1] - 30 - ph * 280, 16, hexc('#ff6b8b'), (1 - ph) * sstep(1.6, 2.2, k))
    if 21.6 < t < 24.8:
        cache['bub'] = (g['head'], ["Look, Dad.", "We match!"], sstep(21.6, 21.8, t) * (1 - sstep(24.6, 24.8, t)), False)

# ------------------------------------------------------------------ E: one year later
def scene_end(ctx, t, cache):
    street(ctx, t, 0, 'pink', '', 0, final=True)
    k = t - S_END
    x = lerp(150, 560, clamp(k / 5.0))
    d = runner_dad(x, t * 0.8, 0.12)
    d['mouth'] = 'smile'; d['brow'] = 'up'
    sk = draw_figure(ctx, d); headband(ctx, sk, hexc('#ffffff'))
    g = fig(x + 170, 46, -1 if (int(k * 0.6) % 2 == 1) else 1, GIRL_RUN, ('pony', GIRL_H), ground=1330, headr=1.15, pose=run_pose(t * 0.8 * 9.5 + 1.3), mouth='smile', brow='up')
    g['f'] = 1
    if k > 1.4:   # waves him on
        g['fa_t'] = (lambda s_: (s_['sh'][0] + 0.55 * s_['u'], s_['sh'][1] - (1.25 + 0.2 * math.sin(t * 12)) * s_['u']))
    gs = draw_figure(ctx, g); headband(ctx, gs, hexc('#ff6b8b'))
    if 26.6 < t < 29.0:
        cache['bub2'] = (gs['head'], ["Keep up, Dad!"], sstep(26.6, 26.8, t) * (1 - sstep(28.8, 29.0, t)), False)

CAM = [(0, 1.22, 555, 1000), (6.9, 1.32, 640, 1030), (7.0, 1.24, 560, 1000), (15.0, 1.26, 560, 1000), (19.4, 1.34, 560, 1030),
       (19.5, 1.42, 540, 1060), (24.9, 1.56, 540, 1080), (25.0, 1.24, 560, 1000), (30, 1.28, 560, 1005)]

def cam(t):
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / max(1e-3, t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1080)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1080); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < S_RUN: scene_news(ctx, t, cache)
    elif t < S_SCALE: scene_run(ctx, t, cache)
    elif t < S_BEDS: scene_scale(ctx, t, cache)
    elif t < S_END: scene_beds(ctx, t, cache)
    else: scene_end(ctx, t, cache)
    ctx.restore()
    for key in ('bub', 'bub2'):
        if key in cache:
            tip, lines, a, th = cache.pop(key)
            if a > 0:
                X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    # top caption band
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    def cap(q1, q2, t1, t2, tend, col2='#ffd27a'):
        a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.3, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.3, t))
        if q1: ftext(ctx, q1, 330, 64, '#ffffff', a1)
        if q2: ftext(ctx, q2, 420, 64, col2, a2)
    if t < S_RUN:
        a1 = 1.0 if t < 0.05 else 1.0
        ftext(ctx, "SHE NEEDED A PIECE OF DAD'S LIVER...", 330, 64, '#ffffff', 1 - sstep(6.6, 6.9, t))
        cap(None, "...BUT HE WASN'T HEALTHY ENOUGH.", 0, 1.3, 6.6, '#ff8a7a')
    elif t < S_SCALE:
        cap("SO EVERY MORNING AT 5 AM...", "HE RAN PAST HER WINDOW.", S_RUN + 0.15, S_RUN + 1.0, S_SCALE - 0.3)
        if 'run' in cache:
            month, a = cache.pop('run'); label(ctx, month + "  ·  5:00 AM", FW / 2, 545, 40, '#ffe9b0', a)
    elif t < S_BEDS:
        cap("DAY 112.", "THE NEEDLE HIT GREEN.", S_SCALE + 0.15, NEEDLE[1] - 0.1, S_BEDS - 0.3, '#7cf0a8')
    elif t < S_END:
        cap("SHE GOT A PIECE OF HIM.", "HE GOT HIS GIRL BACK.", S_BEDS + 0.2, S_BEDS + 1.4, S_END - 0.3)
        label(ctx, "SURGERY DAY", FW / 2, 545, 40, '#ffe9b0', sstep(S_BEDS + 0.1, S_BEDS + 0.4, t) * (1 - sstep(21.4, 21.8, t)))
    else:
        label(ctx, "ONE YEAR LATER", FW / 2, 560, 44, '#ffe9b0', sstep(S_END, S_END + 0.3, t) * (1 - sstep(26.0, 26.4, t)))
        thesis(ctx, t, THESIS, "SOME DADS GIVE YOU", "A PIECE OF", "THEMSELVES.", "Tag a dad who would run for you.")
    for c in CUTS:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
