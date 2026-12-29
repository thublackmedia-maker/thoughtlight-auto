from kit import *

# HE BUILT HER A WINTER – 1975 she spins on a frozen pond while he falls and laughs. 50 years later the
# pond is too far for her knees and her white skates hang dusty on a nail. One night he drags a hose into
# the yard and floods it again and again (11 PM -> 2 AM -> 5 AM, frost on his hat). At sunrise she opens
# the curtain to a shining rink; he holds up her old skates. They glide, very slowly, hand in hand – and
# the ice reflects the young couple from 1975.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'rk', 15.0)
B_START = 6.6            # 2026 living room
C_START = 11.6           # the night
D_START = 17.4           # sunrise
NIGHT = [(C_START, '11 PM'), (13.6, '2 AM'), (15.6, '5 AM')]
SPIN0, SPIN1 = 2.3, 3.3
WOB0, FALL = 3.4, 4.25
UP0, UP1 = 5.5, 6.1
CURT0, CURT1 = 17.7, 18.3
OUT0, OUT1 = 19.0, 20.1
SKATES_ON = 20.2
GLIDE = 20.45
REFL = 20.8
THESIS_T = 24.8
FLOOR = 1330
RINK_X0, RINK_X1 = 380, 1060
BAND0, BAND1 = 1282, 1575
HER_Y = hexc('#d8414a'); HIM_Y = hexc('#3f7d5a')
HER_O = hexc('#8a5aa8'); HIM_O = hexc('#7a4b3a')
SIT = dict(lean=0.06, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
SITICE = dict(lean=-0.2, head=0.15, bl=(1.45, 0.15), fl=(1.3, 0.35), ba=(-0.7, 0.2), fa=(0.6, 0.6))

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

def nidx(t):
    i = 0
    for k, (t0, _) in enumerate(NIGHT):
        if t >= t0: i = k
    return i

# ------------------------------------------------------------------ props
def skate_on(ctx, sk, boot, a=1.0):
    u, f = sk['u'], sk['f']
    for k in ('bl', 'fl'):
        fp = sk[k][1]
        rrect(ctx, fp[0] - f * 0.08 * u - (0.34 * u if f < 0 else 0), fp[1] - 0.22 * u, 0.42 * u, 0.36 * u, 0.1 * u, boot, a)
        x0, x1 = fp[0] - f * 0.12 * u, fp[0] + f * 0.42 * u; y = fp[1] + 0.22 * u
        line(ctx, [(x0, y), (x1, y), (x1 + f * 0.06 * u, y - 0.07 * u)], 0.06 * u, hexc('#cfd6e0'), a)
        line(ctx, [(fp[0], fp[1] + 0.12 * u), (fp[0], y)], 0.04 * u, hexc('#9aa3b0'), a)
        line(ctx, [(fp[0] + f * 0.28 * u, fp[1] + 0.12 * u), (fp[0] + f * 0.28 * u, y)], 0.04 * u, hexc('#9aa3b0'), a)

def hung_skates(ctx, x, y, s, dust=0.0, a=1.0):
    """two white skates hanging by their laces from a nail at (x, y)"""
    boot = mixc(hexc('#f6f3ea'), hexc('#a9a49a'), dust)
    circle(ctx, x, y, 4, hexc('#3a3a3a'), a)
    for j, dx in enumerate((-0.32, 0.3)):
        bx = x + dx * s; by = y + 0.9 * s + j * 0.08 * s
        line(ctx, [(x, y), (bx, by - 0.2 * s)], 2.4, hexc('#efe8d8'), a)
        ctx.save(); ctx.translate(bx, by); ctx.rotate(0.12 if j else -0.1)
        rrect(ctx, -0.16 * s, -0.25 * s, 0.32 * s, 0.62 * s, 0.1 * s, boot, a)
        rrect(ctx, -0.16 * s, 0.22 * s, 0.5 * s, 0.17 * s, 0.07 * s, boot, a)
        for k in range(3): line(ctx, [(-0.06 * s, -0.12 * s + k * 0.1 * s), (0.08 * s, -0.12 * s + k * 0.1 * s)], 1.6, hexc('#9a9488'), a)
        line(ctx, [(-0.2 * s, 0.5 * s), (0.42 * s, 0.5 * s), (0.5 * s, 0.42 * s)], 0.05 * s, hexc('#cfd6e0'), a)
        ctx.restore()
    if dust > 0.2:
        for k in range(8): circle(ctx, x - 0.4 * s + (k * 37 % 80) / 80 * 0.9 * s, y + 0.75 * s + (k * 23 % 50) / 50 * 0.5 * s, 2.2, hexc('#8c877c'), a * dust)

def held_skates(ctx, x, y, s, a=1.0):
    for j, dx in enumerate((-0.25, 0.25)):
        ctx.save(); ctx.translate(x + dx * s, y + 0.2 * s); ctx.rotate(-0.1 + 0.2 * j)
        rrect(ctx, -0.16 * s, -0.25 * s, 0.32 * s, 0.62 * s, 0.1 * s, hexc('#f6f3ea'), a)
        rrect(ctx, -0.16 * s, 0.22 * s, 0.5 * s, 0.17 * s, 0.07 * s, hexc('#f6f3ea'), a)
        line(ctx, [(-0.2 * s, 0.5 * s), (0.42 * s, 0.5 * s), (0.5 * s, 0.42 * s)], 0.05 * s, hexc('#cfd6e0'), a)
        ctx.restore()
    line(ctx, [(x - 0.25 * s, y - 0.05 * s), (x, y - 0.2 * s), (x + 0.25 * s, y - 0.05 * s)], 2.4, hexc('#efe8d8'), a)

def scarf(col):
    def f_(ctx, sk):
        u, f = sk['u'], sk['f']; s = sk['sh']
        line(ctx, [(s[0] - f * 0.2 * u, s[1] - 0.02 * u), (s[0] + f * 0.22 * u, s[1] - 0.02 * u)], 0.2 * u, col)
        line(ctx, [(s[0] - f * 0.12 * u, s[1]), (s[0] - f * 0.45 * u, s[1] + 0.5 * u)], 0.15 * u, col)
    return f_

def pine(ctx, x, base, h, col, a=1.0, snow=None):
    for k in range(3):
        w = h * (0.42 - k * 0.1); y0 = base - h * 0.15 - k * h * 0.26
        ctx.new_path(); ctx.move_to(x - w, y0); ctx.line_to(x, y0 - h * 0.42); ctx.line_to(x + w, y0); ctx.close_path(); setc(ctx, col, a); ctx.fill()
        if snow:
            ctx.new_path(); ctx.move_to(x - w * 0.35, y0 - h * 0.27); ctx.line_to(x, y0 - h * 0.42); ctx.line_to(x + w * 0.35, y0 - h * 0.27); ctx.close_path(); setc(ctx, snow, a * 0.8); ctx.fill()
    rect(ctx, x - h * 0.03, base - h * 0.16, h * 0.06, h * 0.16, hexc('#2a1c14'), a)

def flakes(ctx, t, n, a=0.8, seed=2, x0=-200, x1=1300, y0=300, y1=1900):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1) + 18 * math.sin(t * 0.8 + i); sp = rnd.uniform(40, 90)
        y = y0 + (rnd.uniform(0, 1) * (y1 - y0) + t * sp) % (y1 - y0)
        circle(ctx, x, y, rnd.uniform(2.5, 5.5), hexc('#ffffff'), a * rnd.uniform(0.5, 1))

def sparkle_ice(ctx, t, a, x0, x1, y0, y1, n=26, seed=9):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); ph = (t * rnd.uniform(0.6, 1.3) + rnd.uniform(0, 1)) % 1
        s = rnd.uniform(6, 13) * math.sin(math.pi * ph)
        star(ctx, x, y, s, hexc('#ffffff'), a * math.sin(math.pi * ph))

# ------------------------------------------------------------------ A: 1975 pond
def pond(ctx, t):
    vgrad(ctx, 200, 1200, hexc('#2c3f80'), hexc('#f1a98d'), -600, 1700)
    rnd = random.Random(1)
    for i in range(30): circle(ctx, rnd.uniform(-100, 1200), rnd.uniform(300, 800), rnd.uniform(1.5, 3), hexc('#ffffff'), 0.5 + 0.3 * math.sin(t * 2 + i))
    circle(ctx, 820, 1050, 54, hexc('#ffe1b0'), 0.9); glow(ctx, 820, 1050, 220, hexc('#ffd0a0'), 0.35)
    ctx.new_path(); ctx.move_to(-400, 1210)
    for i in range(14): ctx.line_to(-400 + i * 150, 1160 + 34 * math.sin(i * 1.3))
    ctx.line_to(1700, 1240); ctx.line_to(-400, 1240); ctx.close_path(); setc(ctx, hexc('#5b5f9a')); ctx.fill()
    for i in range(16): pine(ctx, -150 + i * 95 + 20 * math.sin(i * 2.1), 1250, 110 + 40 * abs(math.sin(i * 1.7)), hexc('#2a3560'), 1.0, hexc('#c9d6f0'))
    vgrad(ctx, 1235, 1290, hexc('#eef4ff'), hexc('#cfdcf2'), -600, 1700)
    # the ice
    vgrad(ctx, 1285, 1700, hexc('#cfe9f8'), hexc('#86b8da'), -600, 1700)
    for i in range(14):
        y = 1300 + i * 26; x = -50 + (i * 173) % 1100
        line(ctx, [(x, y), (x + 160, y + 6)], 2, hexc('#ffffff'), 0.35)
    rect(ctx, -600, 1283, 2300, 4, hexc('#ffffff'), 0.7)
    # front snowbank, a lantern on a post, a bench with boots
    ctx.new_path(); ctx.move_to(-600, 1720); ctx.curve_to(100, 1640, 600, 1690, 1700, 1650); ctx.line_to(1700, 2300); ctx.line_to(-600, 2300); ctx.close_path()
    setc(ctx, hexc('#eef3fb')); ctx.fill()
    rect(ctx, 905, 1530, 10, 160, hexc('#3a2a20')); rrect(ctx, 888, 1500, 44, 40, 8, hexc('#2a2a2a'))
    circle(ctx, 910, 1520, 12, hexc('#ffd27a')); glow(ctx, 910, 1520, 90, hexc('#ffd27a'), 0.4)
    rect(ctx, 150, 1630, 200, 14, hexc('#7a5434')); rect(ctx, 165, 1644, 10, 50, hexc('#5a3e28')); rect(ctx, 325, 1644, 10, 50, hexc('#5a3e28'))
    rrect(ctx, 200, 1600, 34, 30, 6, hexc('#4a3226')); rrect(ctx, 240, 1604, 34, 26, 6, hexc('#4a3226'))

def young(ctx, t, bubbles, cache):
    # ---- her
    u = 50; G = FLOOR - 0.22 * u
    if t < SPIN0:
        x = kf(t, [(0, 230), (SPIN0, 560)]); f = 1; pose = walk_pose(t * 3.2, amp=0.55, lean=0.2)
    elif t < SPIN1:
        x = 560 + 20 * math.sin((t - SPIN0) * 3); f = 1 if int((t - SPIN0) / 0.11) % 2 == 0 else -1; pose = dict(STAND, lean=0.0)
    elif t < 4.6:
        x = 560; f = -1; pose = dict(STAND, head=-0.1)
    elif t < 5.2:
        x = kf(t, [(4.6, 560), (5.2, 500)]); f = -1; pose = walk_pose(t * 3, amp=0.45, lean=0.15)
    else:
        x = 500; f = -1; pose = dict(STAND, lean=0.08)
    d = fig(x, G, u, f, pose, t, 1, coat=HER_Y, skirt=True, skirt_len=0.3, hair=('pony', hexc('#5a3020')), headr=1.08, brow='up', mouth='smile')
    d['front_extra'] = scarf(hexc('#f4f0e6'))
    if SPIN0 <= t < SPIN1:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] - 1.4 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.25 * sk['u'], sk['sh'][1] - 1.4 * sk['u'])); d['mouth'] = 'o'
    if FALL < t < 5.2:
        d['mouth'] = 'o' if int(t * 8) % 2 else 'smile'   # laughing
        d['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.3 * sk['u'], sk['head'][1] + 0.5 * sk['u']))
    if t >= 5.0:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.1 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
    hsk = draw_figure(ctx, d); skate_on(ctx, hsk, hexc('#f6f3ea'))
    if SPIN0 <= t < SPIN1:
        q = (t - SPIN0) / (SPIN1 - SPIN0)
        for k in range(3):
            ctx.new_path(); ctx.save(); ctx.translate(x, FLOOR - 1.6 * u); ctx.scale(1.0, 0.32)
            ctx.arc(0, 0, 1.25 * u + k * 12, q * 12 + k, q * 12 + k + 2.2); ctx.restore(); ctx.set_line_width(4); setc(ctx, hexc('#ffffff'), 0.6 * math.sin(math.pi * q)); ctx.stroke()
    # ---- him
    if t < WOB0:
        x2 = kf(t, [(0, 120), (WOB0, 380)]); pose2 = walk_pose(t * 2.6, amp=0.4, lean=0.12)
    elif t < FALL:
        x2 = 380 + 10 * math.sin(t * 9); pose2 = dict(STAND, lean=0.35 * math.sin(t * 15), head=0.1 * math.sin(t * 11))
    else:
        x2 = 330; pose2 = dict(SITICE)
    d2 = fig(x2, G, u * 1.05, 1, pose2, t, 2, coat=HIM_Y, hat='beanie', hair=('short', hexc('#4a2a18')), brow='up', mouth='o' if WOB0 < t < 5.0 else 'smile')
    if WOB0 <= t < FALL:
        d2['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] - (0.9 + 0.4 * math.sin(t * 17)) * sk['u']))
        d2['ba_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] - (0.9 + 0.4 * math.cos(t * 17)) * sk['u']))
        d2['brow'] = 'sad'
    if t >= FALL:
        hip_y = FLOOR - 0.52 * u
        if t < UP0:
            d2['hip'] = (x2, hip_y)
            d2['ba_t'] = (lambda sk: (sk['hip'][0] - 0.55 * sk['u'], FLOOR - 0.05 * sk['u']))
            if t > 5.0: d2['fa_t'] = (lambda sk: (sk['sh'][0] + 1.1 * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
            d2['mouth'] = 'o' if t < 4.9 or int(t * 7) % 2 else 'smile'   # laughing too
        else:
            k = eio((t - UP0) / (UP1 - UP0))
            d2['pose'] = lerp_pose(SITICE, dict(STAND), k)
            hs = skeleton(dict(x=x2, ground=G, u=u * 1.05, f=1, pose=dict(STAND)))['hip']
            d2['hip'] = (x2, lerp(hip_y, hs[1], k))
            d2['fa_t'] = (lambda sk: (sk['sh'][0] + 1.0 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
            d2['mouth'] = 'smile'
    msk = draw_figure(ctx, d2); skate_on(ctx, msk, hexc('#3a2a22'))
    if FALL <= t < FALL + 0.5:
        q = (t - FALL) / 0.5
        for k in range(6): star(ctx, x2 + math.cos(k) * 60 * q, FLOOR - 30 - 40 * q * abs(math.sin(k)), 8 * (1 - q), hexc('#ffffff'), 1 - q)
    if 4.6 < t < 6.4:
        a = sstep(4.6, 4.75, t) * (1 - sstep(6.25, 6.4, t))
        bubbles.append((hsk['head'], ["Hold on to me!"], a, False))

# ------------------------------------------------------------------ B: 2026 living room
WIN_X0, WIN_X1, WIN_Y0, WIN_Y1 = 640, 930, 850, 1170
NAIL = (565, 905)
CHAIR_X = 330

def room(ctx, t):
    vgrad(ctx, 200, FLOOR, hexc('#7d6a74'), hexc('#a8909a'), -600, 1700)
    for k in range(14): rect(ctx, -200 + k * 110, 200, 4, FLOOR - 200, hexc('#6e5b66'), 0.35)
    rect(ctx, -600, FLOOR - 40, 2300, 40, hexc('#5a4652'))
    vgrad(ctx, FLOOR, 2300, hexc('#8a5f44'), hexc('#4a3020'), -600, 1700)
    for k in range(10): rect(ctx, -200 + k * 160, FLOOR, 3, 1000, hexc('#3a2418'), 0.4)
    # window with the snowy yard
    rect(ctx, WIN_X0 - 14, WIN_Y0 - 14, WIN_X1 - WIN_X0 + 28, WIN_Y1 - WIN_Y0 + 28, hexc('#efe6d8'))
    ctx.save(); ctx.new_path(); ctx.rectangle(WIN_X0, WIN_Y0, WIN_X1 - WIN_X0, WIN_Y1 - WIN_Y0); ctx.clip()
    vgrad(ctx, WIN_Y0, WIN_Y1, hexc('#8ea2c8'), hexc('#d6dff0'), WIN_X0, WIN_X1)
    for i in range(4): pine(ctx, WIN_X0 + 40 + i * 80, WIN_Y1 - 60, 90, hexc('#4a5a80'), 1.0, hexc('#eef3fb'))
    rect(ctx, WIN_X0, WIN_Y1 - 62, WIN_X1 - WIN_X0, 62, hexc('#eef3fb'))
    flakes(ctx, t, 30, 0.9, 5, WIN_X0, WIN_X1, WIN_Y0, WIN_Y1)
    ctx.restore()
    rect(ctx, (WIN_X0 + WIN_X1) / 2 - 5, WIN_Y0, 10, WIN_Y1 - WIN_Y0, hexc('#efe6d8')); rect(ctx, WIN_X0, (WIN_Y0 + WIN_Y1) / 2 - 5, WIN_X1 - WIN_X0, 10, hexc('#efe6d8'))
    rect(ctx, WIN_X0 - 20, WIN_Y1 + 12, WIN_X1 - WIN_X0 + 40, 16, hexc('#d8ccb8'))
    for s in (-1, 1):
        x = WIN_X0 - 70 if s < 0 else WIN_X1 + 20
        rect(ctx, x, WIN_Y0 - 40, 50, WIN_Y1 - WIN_Y0 + 110, hexc('#6a3a4a'))
    rect(ctx, WIN_X0 - 90, WIN_Y0 - 50, WIN_X1 - WIN_X0 + 180, 12, hexc('#3a2a20'))
    # photo: 1975, two little skaters
    px, py = 330, 860
    rect(ctx, px - 70, py - 52, 140, 104, hexc('#5a3e28')); rect(ctx, px - 60, py - 42, 120, 84, hexc('#e8d2b0'))
    rect(ctx, px - 60, py + 10, 120, 32, hexc('#b8d4e6'))
    for dx, c in ((-18, HIM_Y), (16, HER_Y)):
        circle(ctx, px + dx, py - 16, 8, hexc('#3d86f0')); line(ctx, [(px + dx, py - 8), (px + dx, py + 14)], 5, c); line(ctx, [(px + dx, py + 14), (px + dx - 6, py + 26)], 3, hexc('#15171e'))
    line(ctx, [(px - 12, py - 2), (px + 10, py - 2)], 3, hexc('#15171e'))
    text_center(ctx, "1975", px, py - 26, 16, (0.3, 0.2, 0.1, 1), 1.0, shadow=False)
    hung_skates(ctx, NAIL[0], NAIL[1], 110, dust=0.7)
    # lamp table
    rect(ctx, 110, FLOOR - 150, 90, 12, hexc('#5a3e28')); rect(ctx, 150, FLOOR - 138, 10, 138, hexc('#5a3e28'))
    ctx.new_path(); ctx.move_to(125, FLOOR - 250); ctx.line_to(185, FLOOR - 250); ctx.line_to(200, FLOOR - 200); ctx.line_to(110, FLOOR - 200); ctx.close_path(); setc(ctx, hexc('#f2d79a')); ctx.fill()
    rect(ctx, 152, FLOOR - 200, 6, 50, hexc('#3a2a20')); glow(ctx, 155, FLOOR - 220, 160, hexc('#ffd27a'), 0.35)
    # armchair (back part)
    rrect(ctx, CHAIR_X - 95, FLOOR - 270, 60, 230, 22, hexc('#4f6f6a'))
    rrect(ctx, CHAIR_X - 90, FLOOR - 120, 190, 60, 18, hexc('#5e807a'))
    rect(ctx, CHAIR_X - 85, FLOOR - 60, 14, 60, hexc('#3a2a20')); rect(ctx, CHAIR_X + 80, FLOOR - 60, 14, 60, hexc('#3a2a20'))

def chair_front(ctx):
    rrect(ctx, CHAIR_X - 105, FLOOR - 160, 40, 120, 16, hexc('#4f6f6a'))

def room_people(ctx, t, bubbles, cache):
    k = t - B_START
    # her in the armchair, facing the window
    d = fig(CHAIR_X, FLOOR, 48, 1, dict(SIT, head=-0.05 if k < 2.0 else 0.08), t, 3, hip=(CHAIR_X + 5, FLOOR - 128), coat=HER_O, skirt=True, skirt_len=0.3,
            hair=('bun', GREY), age=1.0, glasses=True, brow='up' if k > 1.4 else 'flat', mouth='sad' if k > 1.4 else 'flat')
    d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
    d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.55 * sk['u'], sk['hip'][1] - 0.05 * sk['u']))
    d['front_extra'] = scarf(hexc('#f4f0e6'))
    hsk = draw_figure(ctx, d)
    # knee wrap
    kp = hsk['fl'][0]; rrect(ctx, kp[0] - 14, kp[1] - 14, 28, 28, 8, hexc('#e8e0d0'))
    chair_front(ctx)
    line(ctx, [(CHAIR_X - 120, FLOOR), (CHAIR_X - 135, FLOOR - 160)], 7, hexc('#5a3e28')); ctx.new_path(); ctx.arc(CHAIR_X - 148, FLOOR - 160, 13, math.pi, 2 * math.pi); ctx.set_line_width(7); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    # him: walks in with tea, stops, sees her looking at the skates
    u = 52
    if k < 1.5:
        x = kf(k, [(0.3, -40), (1.5, 470)]); pose = walk_pose(t * 5, amp=0.45); f = 1
    else:
        x = 470; pose = dict(STAND, head=0.05 if k > 2.6 else -0.05); f = -1 if k < 2.6 else 1
    d2 = fig(x, FLOOR, u, f, pose, t, 4, coat=HIM_O, hair=('short', GREY), age=1.0, brow='flat', mouth='flat')
    d2['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.8 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    if k > 3.8: d2['brow'] = 'up'; d2['mouth'] = 'smile'
    msk = draw_figure(ctx, d2)
    h = msk['hand_f']
    rrect(ctx, h[0] - 12, h[1] - 24, 24, 28, 5, hexc('#f2ece0')); line(ctx, [(h[0] + msk['f'] * 12, h[1] - 18), (h[0] + msk['f'] * 20, h[1] - 10)], 3, hexc('#f2ece0'))
    for j in range(2):
        ph = (t * 0.6 + j * 0.5) % 1; circle(ctx, h[0] + 6 * math.sin(ph * 6 + j), h[1] - 34 - ph * 40, 5, hexc('#ffffff'), 0.4 * (1 - ph))
    if 1.8 < k < 3.6:
        a = sstep(1.8, 1.95, k) * (1 - sstep(3.45, 3.6, k))
        bubbles.append((hsk['head'], ["I miss the ice..."], a, True))
    if 3.9 < k < 4.9:   # an idea
        q = (k - 3.9) / 1.0
        hx, hy = msk['head']
        for j in range(8):
            ang = j / 8 * 6.283
            line(ctx, [(hx + math.cos(ang) * 50, hy - 30 + math.sin(ang) * 50), (hx + math.cos(ang) * (58 + 16 * q), hy - 30 + math.sin(ang) * (58 + 16 * q))], 4, hexc('#ffe9a8'), math.sin(math.pi * q))

# ------------------------------------------------------------------ C/D: the yard
HOUSE_X0, HOUSE_X1 = 40, 340
HWIN = (95, 1000, 205, 1110)     # x0, y0, x1, y1
DOOR = (250, 1150, 322, FLOOR)
SPIGOT = (330, 1265)

def ice_cover(t):
    if t < C_START: return 0.0
    if t >= D_START: return 1.0
    return clamp((t - C_START - 0.6) / (D_START - C_START - 1.0))

def yard(ctx, t, morning):
    if morning:
        vgrad(ctx, 200, 1240, hexc('#6f8ad0'), hexc('#ffc89a'), -600, 1700)
        sun = kf(t, [(D_START, 1180), (30, 1050)])
        circle(ctx, 930, sun, 64, hexc('#fff1c8')); glow(ctx, 930, sun, 320, hexc('#ffd8a0'), 0.5)
    else:
        vgrad(ctx, 200, 1240, hexc('#070b22'), hexc('#1e2a5a'), -600, 1700)
        rnd = random.Random(7)
        for i in range(40): circle(ctx, rnd.uniform(-100, 1300), rnd.uniform(300, 1050), rnd.uniform(1.5, 3.2), hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 2.5 + i))
        mx = kf(t, [(C_START, 700), (D_START, 980)]); my = kf(t, [(C_START, 760), (D_START, 980)])
        circle(ctx, mx, my, 46, hexc('#f4f1e0')); glow(ctx, mx, my, 160, hexc('#c9d6ff'), 0.3)
    far = hexc('#8a98c8') if morning else hexc('#232f5e')
    for i in range(14): pine(ctx, 300 + i * 90 + 25 * math.sin(i * 1.9), 1250, 120 + 50 * abs(math.sin(i * 2.3)), far, 1.0, hexc('#eef3fb') if morning else hexc('#6a78a8'))
    # fence
    for i in range(16):
        x = 360 + i * 60; rect(ctx, x, 1180, 12, 80, hexc('#a08a74') if morning else hexc('#3a3550'))
    rect(ctx, 360, 1200, 960, 8, hexc('#a08a74') if morning else hexc('#3a3550'))
    snow = hexc('#f4f6fb') if morning else hexc('#8a96c0')
    vgrad(ctx, 1245, 2300, snow, mixc(snow, hexc('#5a6a9a'), 0.35), -600, 1700)
    # the rink band, flooded from left to right
    p = ice_cover(t)
    xe = lerp(RINK_X0, RINK_X1, p)
    if p > 0:
        top = hexc('#d8f0ff') if morning else hexc('#6f8cc8'); bot = hexc('#8fc4e6') if morning else hexc('#3a4f8a')
        vgrad(ctx, BAND0, BAND1, top, bot, RINK_X0, xe)
        for i in range(10):
            y = BAND0 + 20 + i * 28; x = RINK_X0 + (i * 137) % max(1, int(xe - RINK_X0 + 1))
            line(ctx, [(x, y), (min(xe, x + 120), y + 4)], 2, hexc('#ffffff'), 0.35 if morning else 0.2)
        if not morning and p < 1:   # wet shining front edge
            line(ctx, [(xe, BAND0), (xe, BAND1)], 6, hexc('#a9c8ff'), 0.6)
        if morning: sparkle_ice(ctx, t, 1.0, RINK_X0 + 20, RINK_X1 - 20, BAND0 + 10, BAND1 - 10)
    # snowbanks around the rink
    bank = hexc('#ffffff') if morning else hexc('#a2acd2')
    for i in range(12):
        circle(ctx, RINK_X0 + i * 62, BAND1 + 18, 34, bank)
    ctx.new_path(); ctx.move_to(RINK_X0 - 30, BAND1 + 10); ctx.line_to(RINK_X0 - 30, BAND0 - 4); ctx.line_to(RINK_X0 - 6, BAND0 - 4); ctx.line_to(RINK_X0 - 6, BAND1 + 10); ctx.close_path(); setc(ctx, bank); ctx.fill()
    for i in range(14): circle(ctx, RINK_X0 - 40 + i * 52, BAND0 - 6, 16, bank, 0.9)
    # house
    wall = hexc('#c87c5a') if morning else hexc('#4a3448')
    rect(ctx, HOUSE_X0, 940, HOUSE_X1 - HOUSE_X0, FLOOR - 940 + 10, wall)
    ctx.new_path(); ctx.move_to(HOUSE_X0 - 40, 950); ctx.line_to((HOUSE_X0 + HOUSE_X1) / 2, 800); ctx.line_to(HOUSE_X1 + 40, 950); ctx.close_path(); setc(ctx, hexc('#6a3a32') if morning else hexc('#2a1e30')); ctx.fill()
    ctx.new_path(); ctx.move_to(HOUSE_X0 - 40, 950); ctx.line_to((HOUSE_X0 + HOUSE_X1) / 2, 800); ctx.line_to(HOUSE_X1 + 40, 950); ctx.set_line_width(14); setc(ctx, hexc('#ffffff'), 0.9 if morning else 0.6); ctx.stroke()
    x0, y0, x1, y1 = HWIN
    rect(ctx, x0 - 10, y0 - 10, x1 - x0 + 20, y1 - y0 + 20, hexc('#efe6d8'))
    rect(ctx, x0, y0, x1 - x0, y1 - y0, hexc('#ffd892') if morning else hexc('#20253f'))
    dx0, dy0, dx1, dy1 = DOOR
    rect(ctx, dx0 - 6, dy0 - 6, dx1 - dx0 + 12, dy1 - dy0 + 6, hexc('#efe6d8'))
    rect(ctx, dx0, dy0, dx1 - dx0, dy1 - dy0, hexc('#6a3a2a') if morning else hexc('#2c1e24'))
    circle(ctx, dx1 - 12, dy0 + 95, 5, hexc('#d9a441'))
    lamp = 1.0 if not morning else 0.3
    rect(ctx, dx1 + 6, dy0 - 10, 14, 22, hexc('#2a2a2a')); circle(ctx, dx1 + 13, dy0 + 4, 7, hexc('#ffd27a'), lamp); glow(ctx, dx1 + 13, dy0 + 4, 130, hexc('#ffd27a'), 0.35 * lamp)
    # spigot
    rect(ctx, SPIGOT[0] - 4, SPIGOT[1] - 8, 20, 12, hexc('#9aa3b0'))

def window_curtain(ctx, t, morning, cache):
    x0, y0, x1, y1 = HWIN
    w = (x1 - x0) / 2
    o = sstep(CURT0, CURT1, t) if morning else 0.0
    if morning and t > CURT0 + 0.15 and t < OUT0:   # her face at the window
        ctx.save(); ctx.new_path(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
        d = fig(150, 1215, 46, 1, dict(STAND, head=0.05), t, 3, coat=HER_O, skirt=True, hair=('bun', GREY), age=1.0, glasses=True, brow='up',
                mouth='o')
        if t > CURT1 + 0.2: d['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.45 * sk['u']))
        else: d['fa_t'] = (lambda sk: (x1 - 8, y0 + 50))
        sk = draw_figure(ctx, d); ctx.restore()
        cache['win'] = sk
    col = hexc('#c86a7a') if morning else hexc('#3a2a4a')
    rect(ctx, x0, y0, w * (1 - 0.8 * o), y1 - y0, col); rect(ctx, x1 - w * (1 - 0.8 * o), y0, w * (1 - 0.8 * o), y1 - y0, col)
    rect(ctx, (x0 + x1) / 2 - 3, y0, 6, y1 - y0, hexc('#efe6d8'), 1 - o)

def hose_and_water(ctx, t, sk):
    h = sk['hand_f']
    ctx.new_path(); ctx.move_to(*SPIGOT); ctx.curve_to(SPIGOT[0] + 30, FLOOR + 40, h[0] - 120, FLOOR + 30, h[0] - 20, FLOOR - 10)
    ctx.curve_to(h[0] - 10, h[1] + 40, h[0] - 6, h[1] + 10, h[0], h[1]); ctx.set_line_width(7); setc(ctx, hexc('#3f8a4a')); ctx.stroke()
    xe = lerp(RINK_X0, RINK_X1, ice_cover(t))
    tx = min(RINK_X1 - 10, xe + 40)
    for k in range(18):
        ph = (t * 2.2 + k / 18) % 1
        p = bez((h[0] + 10, h[1] - 6), (tx + 30 * math.sin(k), BAND0 + 90 + 30 * math.sin(k * 1.7)), ph, 120)
        circle(ctx, p[0], p[1], 4.5, hexc('#cfe6ff'), 0.85 * (1 - ph * 0.6))

def night_man(ctx, t, bubbles, cache):
    ni = nidx(t); t0 = NIGHT[ni][0]; k = t - t0
    u = 52
    xs = [(470, 520), (640, 690), (800, 830)][ni]
    x = lerp(xs[0], xs[1], clamp(k / 1.8))
    pose = dict(STAND, lean=0.06 + 0.04 * ni)
    look_back = ni == 2 and k > 0.9
    d = fig(x, FLOOR, u, -1 if look_back else 1, pose, t, 5, coat=HIM_O, hat='beanie', hair=('short', GREY), age=1.0, brow='sad' if ni == 1 else 'flat', mouth='flat')
    d['front_extra'] = scarf(hexc('#c8323c'))
    spraying = not (ni == 1 and 0.8 < k < 1.6) and not look_back
    if spraying:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.15 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    elif ni == 1:   # blows on his frozen hands
        d['fa_t'] = (lambda sk: (sk['head'][0] + 0.5 * sk['u'], sk['head'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['head'][0] + 0.38 * sk['u'], sk['head'][1] + 0.65 * sk['u']))
    else:   # looks back at her dark window and smiles
        d['mouth'] = 'smile'; d['brow'] = 'up'
        d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.1 * sk['u'], sk['hip'][1] + 0.1 * sk['u']))
    sk = draw_figure(ctx, d)
    if spraying: hose_and_water(ctx, t, sk)
    else:
        ctx.new_path(); ctx.move_to(*SPIGOT); ctx.curve_to(SPIGOT[0] + 30, FLOOR + 40, x - 140, FLOOR + 30, x + 40, FLOOR + 10); ctx.set_line_width(7); setc(ctx, hexc('#3f8a4a')); ctx.stroke()
    # frost on the beanie and shoulders
    nfz = [3, 12, 24][ni]; rnd = random.Random(4)
    hx, hy = sk['head']; hr = sk['hr']
    for i in range(nfz):
        a_ = rnd.uniform(math.pi * 1.05, math.pi * 1.95); r = hr * rnd.uniform(0.9, 1.05)
        circle(ctx, hx + math.cos(a_) * r, hy + math.sin(a_) * r - 0.1 * hr, rnd.uniform(2.2, 4), hexc('#ffffff'), 0.9)
    for i in range(nfz // 2):
        circle(ctx, sk['sh'][0] + rnd.uniform(-0.3, 0.3) * u, sk['sh'][1] + rnd.uniform(-0.08, 0.05) * u, rnd.uniform(2, 3.5), hexc('#ffffff'), 0.85)
    # breath
    mx = hx + sk['f'] * hr * 0.9; my = hy + hr * 0.35
    for j in range(3):
        ph = (t * 0.7 + j / 3) % 1
        circle(ctx, mx + sk['f'] * ph * 50, my - ph * 30, 6 + ph * 12, hexc('#ffffff'), 0.35 * (1 - ph))
    cache['man'] = sk

# ---- morning
def her_pos(t):
    if t < OUT0: return None
    if t < OUT1: return kf(t, [(OUT0, 285), (OUT1, 395)]), True
    if t < GLIDE: return 395, False
    return kf(t, [(GLIDE, 440), (30, 650)]), False

def him_pos(t):
    if t < GLIDE: return 500
    return kf(t, [(GLIDE, 530), (30, 740)])

def morning_people(ctx, t, bubbles, cache, refl=False):
    """draw the old couple (or, with refl=True, the young 1975 couple in the same poses)"""
    gliding = t >= GLIDE
    u_h = 48 if not refl else 50; u_m = 52 if not refl else 52.5
    sk_on = t >= SKATES_ON
    # him
    xm = him_pos(t)
    G = FLOOR - (0.22 * u_m if gliding or refl else 0)
    if gliding:
        pose = dict(STAND, lean=0.12 + 0.03 * math.sin(t * 1.6), bl=(-0.18, 0.2), fl=(0.12, 0.15))
    else:
        pose = dict(STAND, head=0.05)
    dm = fig(xm, G, u_m, -1, pose, t, 6, hat='beanie', mouth='smile', brow='up')
    if refl: dm.update(coat=HIM_Y, hair=('short', hexc('#4a2a18')), alpha=1.0)
    else:
        dm.update(coat=HIM_O, hair=('short', GREY), age=1.0)
        dm['front_extra'] = scarf(hexc('#c8323c'))
    if not gliding:
        if t < SKATES_ON:
            dm['fa_t'] = (lambda sk: (sk['sh'][0] - 1.05 * sk['u'], sk['sh'][1] - (0.3 + 0.08 * math.sin(t * 6)) * sk['u']))
        dm['ba_t'] = (lambda sk: (sk['sh'][0] + 0.2 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))
    # her
    hp = her_pos(t)
    dh = None
    if hp is not None:
        xh, walking = hp
        if gliding:
            hpose = dict(STAND, lean=0.08 + 0.03 * math.sin(t * 1.6 + 1), bl=(-0.12, 0.15), fl=(0.16, 0.2))
        elif walking:
            hpose = walk_pose(t * 3.2, amp=0.3, lean=0.15)
        else:
            hpose = dict(STAND, lean=0.06)
        Gh = FLOOR - (0.22 * u_h if (gliding or refl) else 0)
        dh = fig(xh, Gh, u_h, 1, hpose, t, 3, skirt=True, skirt_len=0.3, brow='up', mouth='smile')
        if refl: dh.update(coat=HER_Y, hair=('pony', hexc('#5a3020')), headr=1.08)
        else: dh.update(coat=HER_O, hair=('bun', GREY), age=1.0, glasses=True)
        dh['front_extra'] = scarf(hexc('#f4f0e6'))
        if not gliding and not refl:
            dh['fa_t'] = (lambda sk: (sk['sh'][0] + 0.45 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))   # cane hand
        if gliding:
            q = min(1.0, (t - GLIDE) / 0.3)
    # joined hands while gliding
    if gliding and dh is not None:
        ssk_h = skeleton(dh); ssk_m = skeleton(dm)
        mid = ((ssk_h['sh'][0] + ssk_m['sh'][0]) / 2, (ssk_h['sh'][1] + ssk_m['sh'][1]) / 2 + 0.75 * u_h)
        dh['fa_t'] = (lambda sk, m=mid: (m[0] - 4, m[1])); dh['ba_t'] = (lambda sk, m=mid: (m[0] - 10, m[1] + 8))
        dm['fa_t'] = (lambda sk, m=mid: (m[0] + 4, m[1])); dm['ba_t'] = (lambda sk, m=mid: (m[0] + 10, m[1] + 8))
        if not refl and 21.6 < t < 22.9: dh['eyes_closed'] = False
    msk = draw_figure(ctx, dm)
    if gliding or refl: skate_on(ctx, msk, hexc('#3a2a22'))
    if not refl and not gliding and t < SKATES_ON:
        h = msk['hand_f']; held_skates(ctx, h[0] - 10, h[1] + 8, 54)
    hsk = None
    if dh is not None:
        hsk = draw_figure(ctx, dh)
        if sk_on or refl: skate_on(ctx, hsk, hexc('#f6f3ea'))
        if not refl and not gliding:
            h = hsk['hand_f']; line(ctx, [(h[0], h[1]), (h[0] + 10, FLOOR)], 6, hexc('#5a3e28')); ctx.new_path(); ctx.arc(h[0] - 10, h[1], 10, math.pi, 2 * math.pi); ctx.set_line_width(6); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    if refl: return
    if t >= GLIDE:   # her cane left standing in the snowbank
        line(ctx, [(RINK_X0 - 20, BAND0 + 4), (RINK_X0 - 40, BAND0 - 150)], 6, hexc('#5a3e28'))
        ctx.new_path(); ctx.arc(RINK_X0 - 53, BAND0 - 150, 12, math.pi, 2 * math.pi); ctx.set_line_width(6); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    if SKATES_ON - 0.1 < t < SKATES_ON + 0.6 and hsk:
        burst(ctx, hsk['hip'][0], FLOOR - 10, (t - SKATES_ON + 0.1) / 0.7, 1.2)
    if OUT0 + 0.1 < t < SKATES_ON - 0.05:
        a = sstep(OUT0 + 0.1, OUT0 + 0.25, t) * (1 - sstep(SKATES_ON - 0.2, SKATES_ON - 0.05, t))
        bubbles.append((msk['head'], ["One more skate?"], a, False))
    if hsk and 21.5 < t < 22.8:
        a = sstep(21.5, 21.65, t) * (1 - sstep(22.65, 22.8, t))
        bubbles.append((hsk['head'], ["Don't let go."], a, False))
    if 23.0 < t < 24.5:
        a = sstep(23.0, 23.15, t) * (1 - sstep(24.35, 24.5, t))
        bubbles.append((msk['head'], ["I never did."], a, False))
    if gliding and t > 21.0:   # hearts drift up
        for j in range(5):
            ph = ((t - 21.0) * 0.3 + j / 5) % 1
            mx_ = (him_pos(t) + her_pos(t)[0]) / 2
            heart(ctx, mx_ + 30 * math.sin(j * 2 + ph * 4), FLOOR - 220 - ph * 220, 13, hexc('#ff7b95'), 0.8 * (1 - ph) * sstep(21.0, 21.6, t))

def reflection(ctx, t, cache):
    a = sstep(REFL, REFL + 1.0, t)
    if a <= 0: return
    ctx.save(); ctx.new_path(); ctx.rectangle(RINK_X0, FLOOR + 2, RINK_X1 - RINK_X0, BAND1 - FLOOR); ctx.clip()
    ctx.push_group()
    ctx.translate(0, 2 * FLOOR); ctx.scale(1, -1)
    morning_people(ctx, t, [], {}, refl=True)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(0.55 * a)
    # ice wash and a soft gold shimmer over the reflection
    gr = cairo.LinearGradient(0, FLOOR, 0, BAND1); gr.add_color_stop_rgba(0, 0.85, 0.94, 1.0, 0.15); gr.add_color_stop_rgba(1, 0.75, 0.88, 1.0, 0.55)
    ctx.new_path(); ctx.rectangle(RINK_X0, FLOOR, RINK_X1 - RINK_X0, BAND1 - FLOOR); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    mx_ = (him_pos(t) + her_pos(t)[0]) / 2
    warmglow(ctx, mx_, FLOOR + 120, 260, 0.18 * a, (1.0, 0.85, 0.5))

# ------------------------------------------------------------------ camera
CAM_A = [(0, 1.6, 400, 1200), (SPIN0, 1.7, 470, 1200), (FALL, 1.85, 450, 1205), (B_START, 1.85, 440, 1205)]
CAM_B = [(B_START, 1.5, 470, 1195), (9.0, 1.6, 480, 1185), (C_START, 1.7, 490, 1175)]
CAM_C = [(C_START, 1.35, 560, 1180), (NIGHT[1][0], 1.35, 700, 1180), (NIGHT[2][0], 1.4, 800, 1180), (D_START, 1.45, 760, 1180)]
CAM_D = [(D_START, 1.55, 300, 1120), (18.8, 1.55, 300, 1120), (19.4, 1.4, 420, 1170), (GLIDE, 1.4, 460, 1180), (24.6, 1.35, 590, 1190), (30, 1.25, 640, 1190)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    if t < B_START: z, cx, cy = cam(CAM_A, t)
    elif t < C_START: z, cx, cy = cam(CAM_B, t)
    elif t < D_START: z, cx, cy = cam(CAM_C, t)
    else: z, cx, cy = cam(CAM_D, t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    bubbles = []
    if t < B_START:
        pond(ctx, t)
        young(ctx, t, bubbles, cache)
        flakes(ctx, t, 26, 0.7, 3)
        warmglow(ctx, 820, 1050, 600, 0.12)
    elif t < C_START:
        room(ctx, t)
        room_people(ctx, t, bubbles, cache)
    else:
        morning = t >= D_START
        yard(ctx, t, morning)
        window_curtain(ctx, t, morning, cache)
        if morning:
            reflection(ctx, t, cache)
            morning_people(ctx, t, bubbles, cache)
            warmglow(ctx, 930, 1150, 700, 0.14)
        else:
            night_man(ctx, t, bubbles, cache)
            flakes(ctx, t, 18, 0.5, 6)
    ctx.restore()
    if t < B_START:   # warm old-film tint for 1975
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.95, 0.75, 0.45, 0.08); ctx.fill()
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    for tc in (B_START, C_START, D_START):
        d_ = abs(t - tc)
        if d_ < 0.3:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 0.6 * (1 - d_ / 0.3)); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # year / time labels
    if t < B_START:
        label(ctx, "1975", FW / 2, 560, 46, '#ffe9b0', sstep(0.0, 0.3, t) * (1 - sstep(B_START - 0.3, B_START, t)))
    elif t < C_START:
        label(ctx, "2026", FW / 2, 560, 46, '#ffe9b0', sstep(B_START, B_START + 0.3, t) * (1 - sstep(C_START - 0.3, C_START, t)))
    elif t < D_START:
        ni = nidx(t); t0 = NIGHT[ni][0]; t1 = NIGHT[ni + 1][0] if ni < 2 else D_START
        label(ctx, NIGHT[ni][1], FW / 2, 560, 46, '#cfe0ff', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)))
    # captions (top band)
    captions(ctx, t, "SHE LOVED THE ICE...", "...HE LOVED WATCHING HER.", 0.0, 1.3, 6.0)
    captions(ctx, t, "50 YEARS LATER.", "THE POND WAS TOO FAR NOW.", B_START + 0.2, B_START + 1.0, C_START - 0.5)
    captions(ctx, t, "THAT NIGHT HE DIDN'T SLEEP.", "HE FLOODED THE YARD. AGAIN.", C_START + 0.2, C_START + 1.0, D_START - 0.5)
    captions(ctx, t, "AT SUNRISE SHE OPENED", "THE CURTAIN...", D_START + 0.2, D_START + 0.2, 18.4)
    captions(ctx, t, "HE HAD BUILT HER", "A WINTER.", 19.0, 19.4, 20.2)
    captions(ctx, t, "SLOWLY. TOGETHER.", "THE ICE REMEMBERED THEM.", 20.8, 21.3, 24.2)
    if t > THESIS_T:
        k_ = sstep(THESIS_T, THESIS_T + 0.8, t)
        gr = cairo.LinearGradient(0, 0, 0, 790); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.5 * k_); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.55 * k_); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
        ctx.new_path(); ctx.rectangle(0, 0, FW, 790); ctx.set_source(gr); ctx.fill()
        thesis(ctx, t, THESIS_T, "LOVE STILL MAKES", "ROOM FOR", "YOUR JOY.", "Tag the one who'd build you a winter.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
