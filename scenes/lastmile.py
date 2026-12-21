from kit import *

# THE LAST MILE – a city marathon at sunrise. A runner carries a heavy grey backpack nobody else can see
# ("2 JOBS", "BILLS", "NO SLEEP"). At mile 25 she stops. A grey-haired stranger slows down, takes one strap
# and runs the last mile with her. Her three kids wait at the finish with a GO MOM! sign. She turns to thank
# him – he has already jogged back to take the strap of the next runner who is about to quit.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'lm', 15.0)
ROAD = 1300           # runners' feet
BAR = 1238            # far-side kerb (spectators / kids stand here)
NEAR = 1322           # lane of the next runner
HU, SU = 58, 60       # her / stranger size
HX0, SX0 = 470, 378   # screen x while the street scrolls
HERC = hexc('#d9475f'); STRC = hexc('#4f8a6e'); NEXTC = hexc('#d0803c')
STOP = 8.6            # she stops
JOIN0 = 9.7           # stranger runs in
GRAB = 12.0           # he takes one strap
GO = 12.8             # they run again
HOME = 21.4           # stranger turns back
TURN = 22.6           # she turns to thank him
THESIS_T = 25.8

SPD_D = [(0, 330), (5.0, 300), (6.6, 200), (STOP, 0), (GO, 0), (14.0, 330), (18.8, 330), (19.6, 0)]
SPD_H = SPD_D[:-1] + [(19.95, 330), (20.75, 0)]
SPD_S = SPD_D[:-1] + [(19.35, 330), (20.0, 0)]

def _integ(keys):
    dt = 1 / 120.0; out = [0.0]; v0 = kf(0, keys)
    for i in range(1, int(31 / dt) + 2):
        v1 = kf(i * dt, keys); out.append(out[-1] + (v0 + v1) / 2 * dt); v0 = v1
    return out
_DD, _DH, _DS = _integ(SPD_D), _integ(SPD_H), _integ(SPD_S)
def _at(arr, t):
    x = clamp(t, 0, 31) * 120; i = int(x); k = x - i
    return lerp(arr[i], arr[min(i + 1, len(arr) - 1)], k)
def Dist(t): return _at(_DD, t)
def her_x(t): return HX0 + _at(_DH, t) - Dist(t)
def str_run_x(t): return SX0 + _at(_DS, t) - Dist(t)
DEND = Dist(30)
ARCH_X = 640
ARCH_W = DEND + ARCH_X                     # world position of the finish line
def _first(fn, v):
    t = 18.0
    while fn(t) < v and t < 30: t += 1 / 120.0
    return t
CROSS = _first(her_x, ARCH_X)              # she crosses the line
DROP = _first(her_x, 770)                  # the backpack falls
HER_END = her_x(30); STR_END = str_run_x(30)
W25 = Dist(1.6) + HX0 + 60                 # mile 25 sign passes her ~3 s
W26 = Dist(16.2) + HX0
KIDS = [(885, '#3d7cc4', ('short', BROWN)), (945, '#e9a23b', ('pony', hexc('#3a2418'))), (1005, '#2e9d6b', ('short', hexc('#7a4a2a')))]

def fit(ctx, s, y, size, col, a, maxw=990):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, FW / 2, y, size * min(1.0, maxw / max(1, w)), col, a)

# ------------------------------------------------------------------ street
def street(ctx, t, D):
    vgrad(ctx, -400, 760, hexc('#24305e'), hexc('#6d5a9a'), -400, 1600)
    vgrad(ctx, 760, 1180, hexc('#6d5a9a'), hexc('#ffb27a'), -400, 1600)
    warmglow(ctx, 860, 1050, 520, 0.35, (1.0, 0.75, 0.45))
    circle(ctx, 860, 1040, 70, hexc('#ffe3a8'), 0.9)
    # skyline (parallax)
    off = D * 0.22; rnd = random.Random(7)
    for k in range(-2, 40):
        x = k * 120 - off % 120 * 0 - off
        i = k
        r2 = random.Random(i * 13 + 5)
        if x < -260 or x > 1340: continue
        h = r2.uniform(180, 420); w = r2.uniform(90, 130)
        col = mixc(hexc('#3a3360'), hexc('#5a4a7a'), r2.random() * 0.5)
        rect(ctx, x, 1170 - h, w, h + 10, col)
        for wy in range(int(1170 - h + 24), 1150, 34):
            for wx in range(int(x + 14), int(x + w - 14), 26):
                if r2.random() < 0.35: rect(ctx, wx, wy, 10, 14, hexc('#ffd88a'), 0.55)
    # trees + lamp posts (closer parallax)
    off2 = D * 0.6
    for k in range(-2, 60):
        x = k * 260 + 80 - off2
        if x < -200 or x > 1300: continue
        line(ctx, [(x, 1172), (x, 1060)], 8, hexc('#3b2a3a'))
        circle(ctx, x, 1040, 46, hexc('#3f5a52')); circle(ctx, x - 30, 1062, 34, hexc('#466657')); circle(ctx, x + 32, 1060, 32, hexc('#3a5048'))
    # far kerb + spectators
    rect(ctx, -400, 1160, 1900, 82, hexc('#43405e'))
    for k in range(int((D - 300) // 64), int((D + 1500) // 64)):
        x = k * 64 - D; r2 = random.Random(k * 31 + 1)
        if abs(k * 64 - ARCH_W) < 230 or k * 64 > ARCH_W + 200: continue   # kids' space near the finish
        c = hexc(r2.choice(['#5b6fb5', '#b55b7a', '#6fa86a', '#c7a14a', '#8a6fb5', '#5aa3b0']))
        y0 = BAR - 4 - r2.uniform(0, 14); hr = 15
        rrect(ctx, x - 17, y0 - 70, 34, 74, 14, mixc(c, hexc('#000000'), 0.15))
        circle(ctx, x, y0 - 86, hr, hexc('#3d86f0') if r2.random() < 0.5 else hexc('#3a74d0'))
        if r2.random() < 0.4:
            wv = math.sin(t * 8 + k) * 0.25
            line(ctx, [(x + 12, y0 - 66), (x + 24 + 10 * wv, y0 - 108)], 6, mixc(c, hexc('#000000'), 0.15))
            circle(ctx, x + 24 + 10 * wv, y0 - 110, 6, hexc('#2a2a3a'))
        if r2.random() < 0.18:   # handmade signs with hearts (no text)
            rect(ctx, x - 26, y0 - 150, 52, 38, hexc('#fff6e8')); heart(ctx, x, y0 - 128, 11, hexc('#e0465a'))
    # barrier panels
    for k in range(int((D - 200) // 110), int((D + 1400) // 110)):
        x = k * 110 - D
        rect(ctx, x, 1188, 104, 46, hexc('#e9edf5') if k % 2 else hexc('#3c6fc2'))
        rect(ctx, x, 1188, 104, 5, hexc('#ffffff'), 0.6)
    rect(ctx, -400, 1234, 1900, 8, hexc('#2a2840'))
    # road
    vgrad(ctx, 1242, 1580, hexc('#5a5870'), hexc('#3b3a4e'), -400, 1600)
    for k in range(int((D - 300) // 180), int((D + 1500) // 180)):
        x = k * 180 - D; rect(ctx, x, 1452, 90, 10, hexc('#f2e6c0'), 0.7)
    # mile signs on the far kerb
    for wx, txt in ((W25, 'MILE 25'), (W26, 'MILE 26')):
        x = wx - D
        if -200 < x < 1300:
            line(ctx, [(x, 1236), (x, 1000)], 8, hexc('#2b2b3c'))
            label(ctx, txt, x, 990, 40, '#ffffff', 1.0, bg='#c23a4a')
    # finish line on the road
    x = ARCH_W - D
    if -300 < x < 1400:
        for r in range(6):
            for c in range(2):
                y = 1242 + r * 56; xx = x - 20 + c * 20 - (r * 6)
                rect(ctx, xx, y, 20, 56, hexc('#ffffff') if (r + c) % 2 == 0 else hexc('#1a1a22'), 0.9)
    # near kerb + foreground crowd (darker, bigger, faster parallax)
    rect(ctx, -400, 1580, 1900, 22, hexc('#9b98ad'))
    vgrad(ctx, 1602, 2300, hexc('#1c1a2c'), hexc('#0b0a14'), -400, 1600)
    off3 = D * 1.25
    for k in range(int((off3 - 300) // 150), int((off3 + 1500) // 150)):
        x = k * 150 - off3; r2 = random.Random(k * 7 + 3)
        y = 1700 + r2.uniform(0, 40)
        c = hexc('#2a2740'); rrect(ctx, x - 56, y + 40, 112, 260, 46, c); circle(ctx, x, y, 44, c)
        ctx.new_path(); ctx.arc(x, y, 44, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#ffb27a'), 0.35); ctx.stroke()
        if r2.random() < 0.45:
            wv = math.sin(t * 7 + k) * 0.3
            line(ctx, [(x + 40, y + 60), (x + 70 + 20 * wv, y - 70)], 22, c); circle(ctx, x + 70 + 20 * wv, y - 80, 18, c)

def arch_back(ctx, D):
    x = ARCH_W - D
    if not (-400 < x < 1500): return
    line(ctx, [(x + 40, 1236), (x + 40, 800)], 22, hexc('#2c3150'))

def arch_front(ctx, t, D):
    x = ARCH_W - D
    if not (-400 < x < 1500): return
    line(ctx, [(x - 40, 1592), (x - 40, 800)], 26, hexc('#3a4170'))
    line(ctx, [(x - 40, 800), (x + 40, 800)], 26, hexc('#3a4170'))
    rrect(ctx, x - 190, 742, 380, 106, 14, hexc('#c23a4a'))
    rrect(ctx, x - 182, 750, 364, 90, 10, hexc('#d9475f'))
    atext(ctx, 'FINISH', x, 826, 70, hexc('#ffffff'))
    for k in range(9):
        circle(ctx, x - 170 + k * 42.5, 740, 6, hexc('#ffd27a'), 0.6 + 0.4 * math.sin(t * 6 + k))

# ------------------------------------------------------------------ props
def backpack(ctx, sk, k, col, tags=True, a=1.0):
    u, f = sk['u'], sk['f']; sh, hip = sk['sh'], sk['hip']
    c = lerp2(hip, sh, 0.62); c = (c[0] - f * 0.72 * u * k, c[1] - 0.05 * u)
    w, h = 1.45 * u * k, 1.6 * u * k
    ang = math.atan2(sh[0] - hip[0], -(sh[1] - hip[1])) * 0.9
    ctx.save(); ctx.translate(*c); ctx.rotate(ang)
    rrect(ctx, -w / 2, -h / 2, w, h, w * 0.3, col, a)
    rrect(ctx, -w / 2 + 6, h * 0.05, w - 12, h * 0.4, 8, mixc(col, hexc('#000000'), 0.18), a)
    line(ctx, [(-w * 0.2, -h / 2 + 3), (0, -h / 2 - 12), (w * 0.2, -h / 2 + 3)], 5, mixc(col, hexc('#000000'), 0.3), a)
    if tags:
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        for i, s in enumerate(['2 JOBS', 'BILLS', 'NO SLEEP']):
            yy = -h / 2 + 14 + i * (h - 16) / 3.2; fs = 19 * k
            ctx.set_font_size(fs); ex = ctx.text_extents(s)
            if ex[2] > w * 0.66: fs *= w * 0.66 / ex[2]; ctx.set_font_size(fs); ex = ctx.text_extents(s)
            ox = -f * w * 0.14
            rrect(ctx, ox - ex[2] / 2 - 5, yy, ex[2] + 10, fs * 1.3, 4, hexc('#f4efe2'), a)
            ctx.move_to(ox - ex[2] / 2 - ex[0], yy + fs * 1.05); ctx.text_path(s); setc(ctx, hexc('#2a2633'), a); ctx.fill()
    ctx.restore()
    # strap over the shoulder
    line(ctx, [(c[0] + f * w * 0.3, c[1] - h * 0.42), (sh[0] + f * 0.14 * u, sh[1] + 0.05 * u), (lerp(sh[0], hip[0], 0.5) + f * 0.16 * u, lerp(sh[1], hip[1], 0.5))], 5, hexc('#2b2b3c'), a)
    return (c[0] - f * w * 0.42, c[1] - h * 0.38)    # the free strap handle (on the back side)

def bib(ctx, sk, a=1.0):
    p = lerp2(sk['hip'], sk['sh'], 0.5); f = sk['f']; u = sk['u']
    rrect(ctx, p[0] + f * 0.02 * u - 0.17 * u, p[1] - 0.14 * u, 0.34 * u, 0.28 * u, 3, hexc('#ffffff'), a)
    line(ctx, [(p[0] - 0.09 * u, p[1]), (p[0] + 0.1 * u, p[1])], 3, hexc('#c23a4a'), a)

def heavy_run(ph, heavy=1.0):
    p = run_pose(ph); p['lean'] += 0.1 * heavy; p['head'] = -0.12 * heavy
    return p

BENT = dict(lean=0.62, head=-0.42, bl=(-0.1, 0.4), fl=(0.28, 0.45), ba=(0.4, 0.3), fa=(0.6, 0.3))
HIPS = dict(lean=0.05, head=-0.05, bl=(-0.12, 0.05), fl=(0.12, 0.05), ba=(-0.3, 1.6), fa=(-0.3, 1.6))

def her_fig(t, D):
    x = her_x(t); ph = (_at(_DH, t)) * 0.027
    d = dict(x=x, ground=ROAD, u=HU, f=1, coat=HERC, skirt=False, buttons=(0, 0), hair=('pony', hexc('#3a2418')), brow='sad', mouth='o')
    if t < 6.4:
        d['pose'] = heavy_run(ph)
        d['ground'] = ROAD - abs(math.sin(ph)) * 6
    elif t < STOP:
        k = sstep(6.4, STOP - 0.3, t)
        d['pose'] = lerp_pose(heavy_run(ph), walk_pose(ph * 0.9, amp=0.6, lean=0.25), k)
        if t > STOP - 0.4: d['pose'] = lerp_pose(d['pose'], BENT, sstep(STOP - 0.4, STOP + 0.2, t))
    elif t < GO - 0.4:
        p = dict(BENT); br = 0.03 * math.sin(t * 6.5); up = 0.4 * sstep(GRAB, GRAB + 0.6, t)
        p['lean'] = BENT['lean'] - up + br; p['head'] = BENT['head'] + up * 0.8
        d['pose'] = p; d['mouth'] = 'o' if int(t * 3) % 2 else 'sad'
        if t < GRAB:
            d['fa_t'] = (lambda sk: (sk['fl'][0][0] + 4, sk['fl'][0][1] - 4)); d['ba_t'] = (lambda sk: (sk['bl'][0][0] + 10, sk['bl'][0][1] - 6))
        if t > GRAB + 0.3: d['brow'] = 'up'; d['mouth'] = 'flat'
    elif t < CROSS + 0.2:
        k = sstep(GO - 0.4, GO + 0.3, t)
        d['pose'] = lerp_pose(dict(BENT, lean=0.22, head=0.0), heavy_run(ph, 0.4), k)
        d['ground'] = ROAD - abs(math.sin(ph)) * 8 * k; d['brow'] = 'up'; d['mouth'] = 'flat' if t < 17 else 'o'
        if t > 18.6: d['mouth'] = 'smile'
    else:
        k = t - CROSS
        if t < 20.7:   # arms up through the line, slowing
            d['pose'] = lerp_pose(heavy_run(ph, 0.0), dict(STAND, lean=0.08), sstep(20.2, 20.7, t))
            d['ground'] = ROAD - abs(math.sin(ph)) * 8 * (1 - sstep(20.1, 20.6, t))
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] - 1.4 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.35 * sk['u'], sk['sh'][1] - 1.4 * sk['u']))
            d['mouth'] = 'o'; d['brow'] = 'up'
        else:            # hug across the barrier
            d['pose'] = dict(STAND, lean=0.18, head=-0.05); d['mouth'] = 'smile'; d['brow'] = 'up'
            kx, ky = KIDS[1][0], BAR - 30 * 3.2
            d['fa_t'] = (lambda sk: (kx + 6, ky + 8)); d['ba_t'] = (lambda sk: (kx - 16, ky + 22))
            if t > TURN:
                d['f'] = -1; d['pose'] = dict(STAND, lean=0.02, head=0.06); d['brow'] = 'up'
                d['ba_t'] = (lambda sk: (kx - 16, ky + 22))
                if t < 24.8:
                    w = math.sin((t - TURN) * 9) * 0.25
                    d['fa_t'] = (lambda sk: (sk['sh'][0] - (0.55 + 0.3 * w) * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
                else:
                    d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.05 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))   # hand on heart
    return alive(d, t, 1)

def str_fig(t):
    d = dict(u=SU, ground=ROAD - 6, f=1, coat=STRC, skirt=False, buttons=(0, 0), hair=('short', GREY), brow='up', mouth='smile', alpha=1.0)
    if t < JOIN0: return None
    if t < 10.9:
        x = kf(t, [(JOIN0, -120), (10.9, SX0)]); ph = t * 9.5
        d['pose'] = lerp_pose(run_pose(ph), dict(STAND, lean=0.08), sstep(10.5, 10.9, t))
    elif t < GO:
        x = SX0; d['pose'] = dict(STAND, lean=0.12, head=0.05)
        if t < GRAB - 0.5:   # hand on her shoulder-height, open palm
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
    elif t < HOME:
        x = str_run_x(t); ph = _at(_DS, t) * 0.027 + 1.7
        k = sstep(GO - 0.2, GO + 0.4, t) * (1 - sstep(20.0, 20.5, t))
        d['pose'] = lerp_pose(dict(STAND, lean=0.12), run_pose(ph), k) if t < 20.0 else lerp_pose(HIPS, run_pose(ph), k)
        d['ground'] = ROAD - 6 - abs(math.sin(ph)) * 8 * k
        if t > 20.4:
            d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.25 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['hip'][0] - 0.25 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
            d['mouth'] = 'o' if int(t * 3) % 2 else 'smile'
    else:   # jogs back for the next one
        x = kf(t, [(HOME, STR_END), (23.6, 105)]); d['f'] = -1
        if t < 23.6: d['pose'] = run_pose(t * 8.5); d['ground'] = ROAD - 6 - abs(math.sin(t * 8.5)) * 6
        elif t < 24.4: d['pose'] = dict(STAND, lean=0.1); d['f'] = 1 if t > 23.8 else -1
        else:
            x = kf(t, [(24.4, 105), (30, 300)]); d['f'] = 1; d['pose'] = walk_pose(t * 6, amp=0.8, lean=0.12)
    d['x'] = x
    return alive(d, t, 2)

def next_fig(t):
    if t < 21.2: return None
    x = kf(t, [(21.2, -110), (23.8, 205)]) if t < 24.4 else kf(t, [(24.4, 205), (30, 400)])
    d = dict(x=x, ground=NEAR, u=56, f=1, coat=NEXTC, skirt=False, buttons=(0, 0), hair=('short', hexc('#2a1a12')), brow='sad', mouth='o')
    if t < 24.4:
        d['pose'] = walk_pose(t * 5.0, amp=0.55 * (1 - sstep(23.5, 23.9, t)), lean=0.38); d['pose']['head'] = -0.25
    else:
        d['pose'] = walk_pose(t * 6, amp=0.8, lean=0.2); d['brow'] = 'up'; d['mouth'] = 'flat'
    return alive(d, t, 4)

def kid_figs(ctx, t, D, cache):
    base = ARCH_W - D - ARCH_X
    sk_l = []
    hug = t > 20.8
    for i, (kx, col, hair) in enumerate(KIDS):
        x = kx + base
        if x > 1300 or x < -100: return
        hop = abs(math.sin(t * 6 + i)) * 10 if t < 20.6 else 0
        d = dict(x=x, ground=BAR - hop, u=30, f=-1, coat=hexc(col), skirt=hair[0] == 'pony', skirt_len=0.1, buttons=(0, 0), hair=hair, headr=1.15,
                 mouth='o' if t < 21.5 else 'smile', brow='up', pose=dict(STAND))
        if i != 1 or not hug:
            sx = KIDS[1][0] + base
            if i == 0: d['fa_t'] = (lambda sk: (sx - 70, BAR - 30 * 3.7 - 52)); d['ba_t'] = (lambda sk: (sx - 60, BAR - 30 * 3.7 - 52))
            if i == 2: d['fa_t'] = (lambda sk: (sx + 70, BAR - 30 * 3.7 - 52)); d['ba_t'] = (lambda sk: (sx + 60, BAR - 30 * 3.7 - 52))
            if i == 1: d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] - 1.2 * sk['u'])); d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
        else:
            d['pose'] = dict(STAND, lean=0.25)
            hs = cache.get('her_sh')
            if hs: d['fa_t'] = (lambda sk: (hs[0] + 14, hs[1] + 4)); d['ba_t'] = (lambda sk: (hs[0] + 26, hs[1] + 16))
        sk_l.append(draw_figure(ctx, alive(d, t, 7 + i)))
    # GO MOM! sign held by the two outer kids
    sx = KIDS[1][0] + base; sy = BAR - 30 * 3.7 - 52 - hop
    rect(ctx, sx - 82, sy - 2, 4, 30, hexc('#7a5236')); rect(ctx, sx + 78, sy - 2, 4, 30, hexc('#7a5236'))
    rrect(ctx, sx - 92, sy - 64, 184, 64, 8, hexc('#fff6e8'))
    atext(ctx, 'GO MOM!', sx - 8, sy - 14, 42, hexc('#e0465a'))
    heart(ctx, sx + 72, sy - 36, 13, hexc('#e0465a'))

def confetti(ctx, t):
    if not (CROSS < t < CROSS + 3.2): return
    k = t - CROSS; rnd = random.Random(9)
    for i in range(70):
        x0 = ARCH_X + rnd.uniform(-200, 200); vx = rnd.uniform(-160, 160); vy = rnd.uniform(-520, -160)
        x = x0 + vx * k; y = 760 + vy * k + 300 * k * k
        if y > 1560: continue
        ctx.save(); ctx.translate(x, y); ctx.rotate(k * rnd.uniform(3, 9))
        rect(ctx, -6, -3, 12, 6, hexc(rnd.choice(['#ffd27a', '#ff6b8b', '#7ad0ff', '#9be37a', '#ffffff'])), 1 - sstep(2.4, 3.2, k)); ctx.restore()

CAM = [(0, 1.15, 500, 1035), (2.4, 1.15, 500, 1035), (4.2, 1.6, 430, 1080), (6.0, 1.6, 430, 1080), (7.2, 1.35, 470, 1060), (9.4, 1.35, 470, 1060),
       (10.8, 1.3, 420, 1055), (12.8, 1.3, 420, 1055), (14.4, 1.3, 440, 1055), (18.0, 1.25, 480, 1050), (19.6, 1.12, 640, 1030), (22.2, 1.12, 700, 1030),
       (23.6, 1.0, 540, 1010), (30, 1.0, 540, 1010)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t); D = Dist(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.05, 0.04, 0.1); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    street(ctx, t, D)
    arch_back(ctx, D)
    hd = her_fig(t, D)
    hsk0 = skeleton(hd); cache['her_sh'] = hsk0['sh']
    kid_figs(ctx, t, D, cache)
    # two runners overtake her at the start
    for j, (x0, col, hair) in enumerate([(200, '#5b6fb5', ('short', BROWN)), (10, '#8a6fb5', ('pony', hexc('#d9a441')))]):
        x = x0 + 200 * t
        if -100 < x < 1200 and t < 8:
            ph = t * 10 + j
            draw_figure(ctx, alive(dict(x=x, ground=ROAD - 10 - abs(math.sin(ph)) * 8, u=54, f=1, coat=hexc(col), skirt=False, buttons=(0, 0), hair=hair,
                                        pose=run_pose(ph), mouth='flat', brow='flat'), t, 5 + j))
    bagk = 1.0 - 0.12 * sstep(GRAB, GRAB + 0.8, t)
    bagc = mixc(hexc('#4d5060'), hexc('#7a6a5a'), sstep(GRAB, GRAB + 0.8, t))
    # stranger (behind her)
    sd = str_fig(t)
    holding = GRAB <= t < DROP
    handle = None
    if holding:
        # where her strap handle will be
        tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); handle = backpack(tmp, hsk0, bagk, bagc, tags=False)
        reach = sstep(GRAB - 0.5, GRAB, t)
        if sd is not None: sd['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.3 * sk['u']), handle, 1.0))
    if sd is not None:
        if GRAB - 0.5 <= t < GRAB and sd is not None:
            hs0 = skeleton(hd); tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); hh = backpack(tmp, hs0, bagk, bagc, tags=False)
            r = sstep(GRAB - 0.5, GRAB, t)
            sd['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.3 * sk['u']), hh, r))
        ssk = draw_figure(ctx, sd); bib(ctx, ssk)
        if holding and handle: line(ctx, [ssk['hand_f'], handle], 6, hexc('#2b2b3c'))
        cache['str'] = ssk
    # her
    if t < DROP:
        hd['back'] = (lambda c_, sk: backpack(c_, sk, bagk, bagc))
    hsk = draw_figure(ctx, hd); bib(ctx, hsk); cache['her'] = hsk; cache['her_sh'] = hsk['sh']
    if 3.5 < t < 12.4: sweat(ctx, hsk, t, sstep(3.5, 4.0, t))
    if 20.9 < t < 23.4: tear_drops(ctx, hsk, t - 20.9, rate=1.3)
    # the dropped backpack
    if t >= DROP:
        k = clamp((t - DROP) / 0.4)
        bx = her_x(DROP) - 40; by = lerp(ROAD - 110, ROAD - 26, k * k)
        ctx.save(); ctx.translate(bx, by); ctx.rotate(-1.3 * eout(k))
        rrect(ctx, -36, -46, 72, 92, 22, hexc('#7a6a5a')); rrect(ctx, -30, 2, 60, 36, 8, hexc('#5e5246'))
        ctx.restore()
    nd = next_fig(t)
    if nd is not None:
        nd['back'] = (lambda c_, sk: backpack(c_, sk, 0.78, hexc('#4d5060'), tags=False))
        nsk = draw_figure(ctx, nd); bib(ctx, nsk)
        if t > 23.9 and 'str' in cache:
            hnd = cache['str']['hand_f']
            line(ctx, [hnd, (nsk['sh'][0] - 0.75 * nsk['u'], nsk['sh'][1] + 0.1 * nsk['u'])], 6, hexc('#2b2b3c'))
    arch_front(ctx, t, D)
    confetti(ctx, t)
    ctx.restore()
    # bubbles (screen space)
    if 7.6 < t < 9.6:
        a = sstep(7.6, 7.8, t) * (1 - sstep(9.4, 9.6, t)); X, Y = M(*hsk['head']); bubble(ctx, X, Y - 40 * z, ["I can't..."], a, fs=42, thought=True)
    if 11.0 < t < 12.7 and 'str' in cache:
        a = sstep(11.0, 11.2, t) * (1 - sstep(12.5, 12.7, t)); X, Y = M(*cache['str']['head'])
        bubble(ctx, X, Y - 40 * z, ["Last mile.", "I'll carry half."], a, fs=40)
    gr = cairo.LinearGradient(0, 0, 0, 680); gr.add_color_stop_rgba(0, 0.03, 0.03, 0.08, 0.9); gr.add_color_stop_rgba(0.78, 0.03, 0.03, 0.08, 0.62); gr.add_color_stop_rgba(1, 0.03, 0.03, 0.08, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 680); ctx.set_source(gr); ctx.fill()
    # captions – top band only
    def cap(q1, q2, t1, t2, tend, c2='#ffd27a'):
        a1 = sstep(t1, t1 + 0.4, t) * (1 - sstep(tend, tend + 0.5, t)); a2 = sstep(t2, t2 + 0.45, t) * (1 - sstep(tend, tend + 0.5, t))
        if q1: fit(ctx, q1, 330, 64, hexc('#ffffff'), a1)
        if q2: fit(ctx, q2, 420, 64, hexc(c2), a2)
    cap("SHE ALMOST QUIT AT MILE 25...", "SHE WAS CARRYING MORE THAN MILES.", 0.0, 1.5, 6.1)
    fit(ctx, "HER LEGS SAID: STOP.", 380, 70, hexc('#ff8a7a'), sstep(6.5, 6.9, t) * (1 - sstep(9.3, 9.7, t)))
    cap("THEN A STRANGER SLOWED DOWN.", "AND TOOK ONE STRAP.", 9.8, 11.9, 13.6)
    cap("HE DIDN'T KNOW HER NAME.", "HE JUST WOULDN'T LET HER QUIT.", 14.0, 15.2, 19.2)
    fit(ctx, "HER REASONS WERE WAITING.", 380, 70, hexc('#ffd27a'), sstep(19.8, 20.2, t) * (1 - sstep(22.0, 22.4, t)))
    cap("SHE TURNED TO THANK HIM...", "HE'D GONE BACK FOR SOMEONE ELSE.", 22.6, 23.7, 25.3)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "YOU DON'T NEED THEIR NAME.", "BE THE STRANGER", "WHO RUNS THE LAST MILE.", "Tag someone who ran a mile with you.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
