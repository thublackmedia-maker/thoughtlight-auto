from kit import *

# SHE PINNED IT ANYWAY – every school morning a mom pins a paper star on her boy's shirt ("Be brave
# today"), from 2008 until he is a teenager who rolls his eyes but still bends down. 2025: her right
# hand stops; he kneels and helps her learn to stand again. 2026, fire-academy badge day: five steps up
# to the stage. She leaves the cane at the bottom, climbs with his hand, and pins the badge with her
# shaking left hand. Then he opens his pocket: the faded paper star from 2008.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'pn', 15.0)
FLOOR = 1340
BEATS = [(0.0, '2008', 34, '#f2c14e', 0.34), (3.0, '2013', 46, '#4a9a6a', 0.16), (4.9, '2019', 58, '#6a7a8a', -0.04)]
T_ILL = 6.8
RISE0, RISE1 = 8.7, 9.9
T_STAGE = 11.6
CLIMB0 = 13.5
STEP_DT = 0.68
CLIMB1 = CLIMB0 + 5 * STEP_DT        # 16.9
PIN0 = 17.1
PINNED = 18.7
T_STAR = 19.5
STAR_UP = 20.2
HUG = 22.0
THESIS_T = 25.1
MOMY = hexc('#e0806a'); MOMO = hexc('#9a6fb0'); CADET = hexc('#1f2d4f')
HAIRM = hexc('#4a2a1a'); HAIRS = hexc('#2a1a12')
STARC = hexc('#ffd84a'); STARO = hexc('#e8dcb0')

# ---------------------------------------------------------------- props
def chest(sk, k=0.74, off=0.22):
    hip, sh, f, u = sk['hip'], sk['sh'], sk['f'], sk['u']
    p = lerp2(hip, sh, k)
    return (p[0] + f * off * u, p[1])

def pstar(ctx, x, y, r, a=1.0, old=0.0, rot=0.0):
    if a <= 0 or r <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        (ctx.move_to if i == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path()
    setc(ctx, mixc(STARC, STARO, old), a); ctx.fill_preserve()
    ctx.set_line_width(max(1.2, r * 0.1)); setc(ctx, mixc(hexc('#c98a1a'), hexc('#a89a70'), old), a); ctx.stroke()
    if old > 0.3:   # folds / creases of an old paper star
        line(ctx, [(-r * 0.6, -r * 0.1), (r * 0.5, r * 0.2)], max(1, r * 0.05), hexc('#a89a70'), 0.7 * a)
        line(ctx, [(0, -r * 0.8), (-r * 0.1, r * 0.4)], max(1, r * 0.05), hexc('#a89a70'), 0.5 * a)
    circle(ctx, 0, -r * 0.05, max(1.5, r * 0.09), hexc('#c0c4d0'), a)   # pin head
    ctx.restore()

def badge(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, -1.0); ctx.curve_to(0.5, -0.8, 0.8, -0.9, 0.85, -0.75)
    ctx.curve_to(0.85, 0.1, 0.5, 0.7, 0, 1.0); ctx.curve_to(-0.5, 0.7, -0.85, 0.1, -0.85, -0.75)
    ctx.curve_to(-0.8, -0.9, -0.5, -0.8, 0, -1.0); ctx.close_path()
    setc(ctx, hexc('#e3b23c'), a); ctx.fill_preserve(); ctx.set_line_width(0.12); setc(ctx, hexc('#8a6418'), a); ctx.stroke()
    circle(ctx, 0, -0.05, 0.38, hexc('#b8862a'), a)
    star(ctx, 0, -0.05, 0.3, hexc('#fff3c4'), a)
    ctx.restore()

def cane(ctx, top, bot, a=1.0):
    line(ctx, [top, bot], 6, hexc('#6a4a2a'), a)
    ctx.new_path(); ctx.arc(top[0] + 10, top[1], 10, math.pi, 2 * math.pi); ctx.set_line_width(6); setc(ctx, hexc('#6a4a2a'), a); ctx.stroke()

def backpack(col):
    def f_(ctx, sk):
        u, f = sk['u'], sk['f']; sh, hip = sk['sh'], sk['hip']
        p = lerp2(hip, sh, 0.55)
        rrect(ctx, p[0] - f * 0.55 * u - 0.28 * u, p[1] - 0.45 * u, 0.56 * u, 0.8 * u, 0.15 * u, hexc(col))
    return f_

def fig(x, g, u, f, coat, hair, **kw):
    d = dict(x=x, ground=g, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='up')
    d.update(kw); return d

def still_arm(d):
    # her right arm rests curled against her body (she faces right, so it is the far arm)
    d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.3 * sk['u'], sk['sh'][1] + 0.62 * sk['u']))
    d['ba_bend'] = 0
    return d

def kneel(x, u, f, **kw):
    d = fig(x, FLOOR, u, f, CADET, ('short', HAIRS), hip=(x, FLOOR - 1.05 * u),
            pose=dict(lean=0.05, head=0.0, bl=(-0.1, -1.45), fl=(1.5, 1.5), ba=(-0.1, 0.3), fa=(0.3, 0.5)), **kw)
    return d

# ---------------------------------------------------------------- home 2008 / 2013 / 2019
def kitchen(ctx, t, year):
    vgrad(ctx, -500, FLOOR, hexc('#f3d9a8'), hexc('#e8b878'), -300, 1400)
    # window with morning sun
    rect(ctx, 300, 780, 230, 230, hexc('#fff4de')); vgrad(ctx, 792, 998, hexc('#ffd59a'), hexc('#ffefc8'), 312, 518)
    circle(ctx, 470, 900, 34, hexc('#fff8e0')); glow(ctx, 470, 900, 140, hexc('#fff0c0'), 0.4)
    rect(ctx, 410, 792, 8, 206, hexc('#fff4de')); rect(ctx, 312, 890, 206, 8, hexc('#fff4de'))
    # fridge with drawings (left)
    rrect(ctx, 120, FLOOR - 420, 150, 420, 16, hexc('#f4f6f8')); rect(ctx, 120, FLOOR - 280, 150, 4, hexc('#c8ccd4'))
    rect(ctx, 250, FLOOR - 400, 8, 90, hexc('#c8ccd4')); rect(ctx, 250, FLOOR - 250, 8, 110, hexc('#c8ccd4'))
    for k, (dx, dy, c) in enumerate([(140, FLOOR - 400, '#9fd3ff'), (190, FLOOR - 380, '#ffb3c6'), (150, FLOOR - 250, '#b8e6a0')]):
        rect(ctx, dx, dy, 44, 54, hexc(c)); pstar(ctx, dx + 22, dy + 27, 12)
    # door (right)
    rect(ctx, 780, FLOOR - 310, 170, 310, hexc('#fff4de')); rect(ctx, 792, FLOOR - 300, 146, 300, hexc('#8a5a3a'))
    circle(ctx, 808, FLOOR - 150, 7, hexc('#e8d2a8'))
    # year on a small wall calendar
    rect(ctx, 600, 820, 110, 120, hexc('#ffffff')); rect(ctx, 600, 820, 110, 30, hexc('#d1342f'))
    text_center(ctx, year, 655, 912, 36, hexc('#1b2133'), 1.0, shadow=False)
    # floor tiles
    vgrad(ctx, FLOOR, FLOOR + 700, hexc('#c98a5a'), hexc('#8a5a3a'), -300, 1400)
    for i in range(16): rect(ctx, -300 + i * 110, FLOOR, 3, 700, hexc('#7a4a2a'), 0.35)

def home_scene(ctx, t, cache):
    bi = 0
    for i, b in enumerate(BEATS):
        if t >= b[0]: bi = i
    t0, year, bu, bc, lean = BEATS[bi]
    kitchen(ctx, t, year)
    k = t - t0
    bubbles = []
    teen = bi == 2
    # the boy (faces left, toward mom)
    bx = 600
    bd = fig(bx, FLOOR, bu, -1, hexc(bc), ('short', HAIRS), mouth='smile', brow='up', pose=dict(STAND, head=0.25 if bi == 0 else (0.1 if bi == 1 else 0.3)))
    if bi < 2: bd['back'] = backpack('#d1342f' if bi == 0 else '#3d7cc4')
    if teen:
        bd['back'] = backpack('#2a2e3a')
        bend = sstep(0.2, 0.8, k) * (1 - sstep(1.9, 2.2, k)) if k < 2.2 else 0
        bd['pose'] = dict(STAND, lean=0.22 * bend, head=0.2 + 0.2 * bend)
        bd['mouth'] = 'flat' if k < 1.4 else 'smile'
        bd['brow'] = 'flat'
        bd['fa_t'] = (lambda sk: (sk['hip'][0] - 0.1 * sk['u'], sk['hip'][1] + 0.1 * sk['u']))
    if bi == 0 and k > 1.6:   # the little one marches off proudly
        bd['pose'] = dict(STAND, head=0.2, lean=-0.05)
        bd['ba_t'] = (lambda sk: (sk['head'][0] + 0.3 * sk['u'], sk['head'][1] - 0.1 * sk['u']))   # salute
    bsk = draw_figure(ctx, alive(bd, t, 3))
    cp = chest(bsk)
    # mom (faces right), bends down to his height and pins the star
    reach = sstep(0.15, 0.6, k) * (1 - sstep(1.25, 1.6, k))
    md = fig(470, FLOOR, 54, 1, MOMY, ('bun', HAIRM), skirt=True, skirt_len=0.35, mouth='smile', brow='up',
             pose=dict(STAND, lean=lean * (0.3 + 0.7 * reach), head=-0.25 * reach if bi < 2 else 0.1))
    if reach > 0.02:
        rest = (470 + 0.3 * 54, FLOOR - 120)
        md['fa_t'] = (lambda sk: lerp2((sk['hip'][0] + 0.35 * sk['u'], sk['hip'][1] - 0.1 * sk['u']), (cp[0] + 6, cp[1]), reach))
    msk = draw_figure(ctx, alive(md, t, 1))
    on = k > 0.95
    if on:
        pstar(ctx, cp[0], cp[1], bu * 0.28, 1.0, 0.0, -0.15)
        q = (k - 0.95) / 0.6
        if q < 1:
            for j in range(8):
                ang = j / 8 * 6.283
                star(ctx, cp[0] + math.cos(ang) * 40 * eout(q), cp[1] + math.sin(ang) * 40 * eout(q), 6 * (1 - q), hexc('#fff3c4'), 1 - q)
    else:
        hf = msk['hand_f']
        if reach > 0.02: pstar(ctx, hf[0], hf[1] - 4, bu * 0.28, 1.0, 0.0, 0.2)
    if bi == 0 and 0.6 < t < 2.7:
        bubbles.append((msk['head'], ["Be brave today."], sstep(0.6, 0.8, t) * (1 - sstep(2.5, 2.7, t)), False))
    if bi == 1 and 3.6 < t < 4.7:
        bubbles.append((msk['head'], ["Be brave today."], sstep(3.6, 3.8, t) * (1 - sstep(4.5, 4.7, t)), False))
    if teen and 5.1 < t < 5.95:
        bubbles.append((bsk['head'], ["Mom... I'm 16."], sstep(5.1, 5.25, t) * (1 - sstep(5.8, 5.95, t)), False))
    if teen and 5.95 < t < 6.75:
        bubbles.append((msk['head'], ["Brave anyway."], sstep(5.95, 6.1, t) * (1 - sstep(6.6, 6.75, t)), False))
    return bubbles

# ---------------------------------------------------------------- 2025 living room
CHAIR_X = 400
SEAT_Y = FLOOR - 70

def living(ctx, t):
    vgrad(ctx, -500, FLOOR, hexc('#5a6a8a'), hexc('#7a8aa8'), -300, 1400)
    # window: grey rain
    rect(ctx, 150, 770, 220, 240, hexc('#e9e2d0')); vgrad(ctx, 782, 998, hexc('#8a96a8'), hexc('#b8c0cc'), 162, 358)
    for i in range(14):
        x = 170 + (i * 37) % 180; y = 790 + ((t * 300 + i * 61) % 200)
        line(ctx, [(x, y), (x - 4, y + 18)], 2, hexc('#e8eef6'), 0.6)
    rect(ctx, 262, 782, 8, 216, hexc('#e9e2d0'))
    # calendar with BADGE DAY circled
    rect(ctx, 600, 790, 170, 190, hexc('#ffffff')); rect(ctx, 600, 790, 170, 40, hexc('#1f2d4f'))
    text_center(ctx, "MAY 2026", 685, 822, 26, hexc('#ffffff'), 1.0, shadow=False)
    for r in range(4):
        for c in range(5): rect(ctx, 612 + c * 31, 842 + r * 32, 24, 24, hexc('#e3e6ee'))
    ctx.new_path(); ctx.arc(685, 905, 26, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#d1342f')); ctx.stroke()
    label(ctx, "BADGE DAY", 685, 1030, 26, '#ffffff', 1.0, bg='#d1342f')
    # framed photo: little boy with a star
    rect(ctx, 840, 820, 120, 140, hexc('#c9a26a')); rect(ctx, 850, 830, 100, 120, hexc('#ffe9b0'))
    circle(ctx, 900, 870, 16, HEAD); line(ctx, [(900, 886), (900, 925)], 10, hexc('#f2c14e')); pstar(ctx, 906, 904, 8)
    # floor + rug
    vgrad(ctx, FLOOR, FLOOR + 700, hexc('#6a5a4a'), hexc('#3a2e26'), -300, 1400)
    ctx.new_path(); ctx.save(); ctx.translate(560, FLOOR + 60); ctx.scale(380, 40); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8a4a4a'), 0.6); ctx.fill()

def armchair(ctx, x, front=False):
    c = hexc('#7a5a8a'); d = hexc('#5a3e6a')
    if not front:
        rrect(ctx, x - 110, SEAT_Y - 170, 70, 190, 24, d)          # back
        rrect(ctx, x - 100, SEAT_Y - 10, 190, 40, 14, c)          # seat
        rect(ctx, x - 90, SEAT_Y + 30, 12, 40, hexc('#3a2a20')); rect(ctx, x + 70, SEAT_Y + 30, 12, 40, hexc('#3a2a20'))
    else:
        rrect(ctx, x + 50, SEAT_Y - 60, 50, 80, 16, d)            # front arm rest

def living_scene(ctx, t, cache):
    living(ctx, t)
    armchair(ctx, CHAIR_X)
    bubbles = []
    rise = sstep(RISE0, RISE1, t)
    seat_pose = dict(lean=0.08, head=-0.15, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
    md = fig(CHAIR_X, FLOOR, 52, 1, MOMO, ('bun', GREY), skirt=True, skirt_len=0.35, glasses=True, mouth='flat', brow='sad')
    std = dict(STAND, lean=0.04, head=0.0)
    md['pose'] = lerp_pose(seat_pose, std, rise)
    stand_hip = skeleton(dict(md, pose=std, hip=None, x=CHAIR_X + 40))['hip']
    md['hip'] = lerp2((CHAIR_X, SEAT_Y - 4), stand_hip, rise)
    still_arm(md)
    has_cane = t > RISE1 + 0.35
    # son kneels in front of her, then rises with her
    sx = kf(t, [(T_ILL, 535), (RISE0, 535), (RISE1, 560), (RISE1 + 0.4, 580), (RISE1 + 0.9, 660)])
    if t < RISE0:
        sd = kneel(sx, 56, -1, mouth='smile', brow='up')
    else:
        sp = sstep(RISE0, RISE0 + 0.5, t)
        kp = kneel(sx, 56, -1)['pose']
        sd = fig(sx, FLOOR, 56, -1, CADET, ('short', HAIRS), pose=lerp_pose(kp, dict(STAND, lean=0.12, head=-0.05), sp), mouth='smile', brow='up')
        sd['hip'] = lerp2((sx, FLOOR - 1.05 * 56), skeleton(dict(sd, pose=dict(STAND, lean=0.12, head=-0.05)))['hip'], sp)
    ssk = skeleton(sd)
    msk0 = skeleton(md)
    hold = t < RISE1 + 0.35
    if hold:
        J = lerp2(msk0['sh'], ssk['sh'], 0.5); J = (J[0], J[1] + 0.75 * 52)
        md['fa_t'] = (lambda sk: J); sd['fa_t'] = (lambda sk: (J[0] + 6, J[1] + 2))
        if t > RISE0: sd['ba_t'] = (lambda sk: (J[0] + 4, J[1] - 10))
    else:
        md['fa_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], FLOOR - 1.35 * sk['u']))
        md['mouth'] = 'smile'; md['brow'] = 'up'
    if t > RISE1: md['mouth'] = 'smile'; md['brow'] = 'up'
    if not has_cane:
        cane(ctx, (CHAIR_X - 150, SEAT_Y - 60), (CHAIR_X - 130, FLOOR))
    ssk = draw_figure(ctx, alive(sd, t, 4))
    msk = draw_figure(ctx, alive(md, t, 1))
    if has_cane:
        h = msk['hand_f']; cane(ctx, (h[0] - 10, h[1]), (h[0] + 4, FLOOR))
    if RISE1 + 0.5 < t < T_STAGE - 0.1:
        bubbles.append((msk['head'], ["I'll be there.", "I promise."], sstep(RISE1 + 0.5, RISE1 + 0.65, t) * (1 - sstep(T_STAGE - 0.3, T_STAGE - 0.1, t)), False))
    cache['mom'] = msk
    return bubbles

# ---------------------------------------------------------------- 2026 badge day
STAGE_Y = FLOOR - 180
SX0 = 250          # first step starts here; stage starts at SX0 + 5*48 = 490
STEP_W, STEP_H = 48, 36
CADETS = [(735, '#3a2418'), (820, '#1a1410'), (905, '#5a3a22'), (990, '#2a1a12')]

def hall(ctx, t):
    vgrad(ctx, -500, FLOOR, hexc('#2a1420'), hexc('#4a1e2a'), -300, 1500)
    # curtain folds
    for i in range(20): rect(ctx, -300 + i * 90, 560, 30, STAGE_Y - 560, hexc('#3a1620'), 0.5)
    # banner + emblem
    label(ctx, "FIRE ACADEMY  ·  CLASS OF 2026", 700, 930, 28, '#ffe9b0', 1.0, bg='#8e1b2a')
    circle(ctx, 700, 830, 52, hexc('#e3b23c')); circle(ctx, 700, 830, 42, hexc('#8e1b2a'))
    ctx.new_path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; rr = 32 if i % 2 == 0 else 14
        (ctx.move_to if i == 0 else ctx.line_to)(700 + rr * math.cos(ang), 832 + rr * math.sin(ang))
    ctx.close_path(); setc(ctx, hexc('#e3b23c')); ctx.fill()
    # spotlights from above
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    for x in (560, 860):
        gr = cairo.LinearGradient(0, 560, 0, STAGE_Y); gr.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.05); gr.add_color_stop_rgba(1, 1, 0.9, 0.7, 0.16)
        ctx.new_path(); ctx.move_to(x - 15, 560); ctx.line_to(x + 15, 560); ctx.line_to(x + 160, STAGE_Y); ctx.line_to(x - 160, STAGE_Y); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    # stage
    rect(ctx, 490, STAGE_Y, 1100, 14, hexc('#c48a50')); rect(ctx, 490, STAGE_Y + 14, 1100, FLOOR - STAGE_Y - 14, hexc('#5a3a22'))
    for i in range(12): rect(ctx, 490 + i * 96, STAGE_Y, 3, 14, hexc('#8a5a32'), 0.6)
    # steps
    for k in range(1, 6):
        x0 = SX0 + STEP_W * (k - 1)
        rect(ctx, x0, FLOOR - STEP_H * k, 490 - x0, STEP_H, hexc('#6a4428'))
        rect(ctx, x0, FLOOR - STEP_H * k, 490 - x0, 7, hexc('#c48a50'))
    # hall floor
    vgrad(ctx, FLOOR, FLOOR + 700, hexc('#2a1a1e'), hexc('#120a0e'), -300, 1500)

def audience(ctx, t, clap):
    rnd = random.Random(7)
    for row, (y, r, dark) in enumerate([(1520, 34, '#2a2030'), (1650, 40, '#221a28')]):
        for k in range(12):
            x = -40 + k * 110 + (55 if row % 2 else 0) + rnd.uniform(-8, 8)
            yy = y - (12 * abs(math.sin(t * 9 + k)) * clap)
            rrect(ctx, x - r * 1.4, yy + 10, r * 2.8, 170, r, hexc(dark)); circle(ctx, x, yy, r, hexc(dark))
            ctx.new_path(); ctx.arc(x, yy, r, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#8a6a90'), 0.5); ctx.stroke()
            if clap > 0.2 and k % 2 == row % 2:
                c_ = abs(math.sin(t * 11 + k * 1.3))
                circle(ctx, x - 14 * c_ - 6, yy - r - 20, 9, hexc(dark)); circle(ctx, x + 14 * c_ + 6, yy - r - 20, 9, hexc(dark))

def climb_state(t):
    """continuous step count of mom (0 = floor, 5 = stage) and leg lift"""
    if t < CLIMB0: return 0.0, 0.0
    i = min(4, int((t - CLIMB0) / STEP_DT))
    p = clamp((t - CLIMB0 - i * STEP_DT) / (STEP_DT * 0.82))
    if t >= CLIMB1: return 5.0, 0.0
    return i + eio(p), math.sin(math.pi * p)

def cadet(x, g, f, **kw):
    return fig(x, g, 56, f, CADET, ('short', HAIRS), **kw)

def stage_scene(ctx, t, cache):
    hall(ctx, t)
    bubbles = []
    clap = sstep(PINNED + 0.2, PINNED + 0.8, t) * (1 - sstep(T_STAR - 0.1, T_STAR + 0.4, t)) + sstep(HUG + 0.3, HUG + 1.0, t)
    # other cadets in a row, already pinned, watching
    for j, (x, hc) in enumerate(CADETS):
        d = fig(x, STAGE_Y, 56, -1, CADET, ('short', hexc(hc)), pose=dict(STAND, head=-0.05), mouth='smile', brow='up')
        if clap > 0.05:
            c_ = 0.5 + 0.5 * math.sin(t * 12 + j)
            d['fa_t'] = (lambda sk, c_=c_: (sk['sh'][0] + sk['f'] * (0.55 + 0.15 * c_) * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
            d['ba_t'] = (lambda sk, c_=c_: (sk['sh'][0] + sk['f'] * (0.55 - 0.1 * c_) * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
        sk = draw_figure(ctx, alive(d, t, j + 5))
        badge(ctx, *chest(sk, 0.78, 0.2), 9)
    # the cane, left against the bottom step
    if t > CLIMB0 - 0.6:
        cane(ctx, (SX0 - 26, FLOOR - 120), (SX0 - 6, FLOOR), sstep(CLIMB0 - 0.6, CLIMB0 - 0.4, t))
    s, lift = climb_state(t)
    mx = 175 + (SX0 + STEP_W * 4.5 - 175) * clamp(s / 5) if s < 5 else SX0 + STEP_W * 4.5
    if t < CLIMB0 - 0.6: mx = 175
    if t >= CLIMB1:
        mx = kf(t, [(CLIMB1, SX0 + STEP_W * 4.5), (CLIMB1 + 0.5, 560), (HUG, 560), (HUG + 0.6, 572)])
    k_step = s
    mg = FLOOR - STEP_H * min(5.0, sstep(0.0, 0.55, k_step - int(k_step)) + int(k_step)) if s < 5 else STAGE_Y
    # son: one step ahead, facing her, holding her left hand
    if t < CLIMB0 - 0.4:
        sx = kf(t, [(T_STAGE, 240), (CLIMB0 - 0.4, 240)])
        sgs = 0.0
    else:
        ss = min(5.0, s + 1.0) if s < 5 else 5.0
        sgs = ss
        sx = SX0 + STEP_W * (ss - 0.5) + 6
        if s >= 5 or t >= CLIMB1:
            sx = kf(t, [(CLIMB1, SX0 + STEP_W * 4.5 + 70), (CLIMB1 + 0.5, 640), (HUG, 640), (HUG + 0.6, 626)])
    sg = FLOOR - STEP_H * sgs if sgs < 5 else STAGE_Y
    if t < CLIMB0 - 0.4: sg = FLOOR
    sd = cadet(sx, sg, -1, pose=dict(STAND, lean=0.08, head=0.08), mouth='smile', brow='up')
    md = fig(mx, mg, 50, 1, MOMO, ('bun', GREY), skirt=True, skirt_len=0.35, glasses=True, mouth='flat', brow='flat',
             pose=dict(STAND, lean=0.1 + 0.05 * lift, head=-0.05, fl=(0.08 + 0.55 * lift, 0.05 + 0.9 * lift)))
    still_arm(md)
    pre = t < CLIMB0 - 0.6
    if pre:
        # at the foot of the steps, the cane still in her hand; she looks up at the stage
        md['pose']['head'] = -0.25 * sstep(T_STAGE + 0.4, T_STAGE + 1.0, t)
        md['fa_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], FLOOR - 1.35 * sk['u']))
        sd['f'] = -1; sd['pose'] = dict(STAND, head=0.1)
        sd['x'] = 270
    climbing = (CLIMB0 - 0.6) <= t < CLIMB1 + 0.5
    if climbing:
        msk0 = skeleton(md); ssk0 = skeleton(sd)
        J = lerp2(msk0['sh'], ssk0['sh'], 0.5); J = (J[0], J[1] + 0.6 * 52)
        md['fa_t'] = (lambda sk: J); sd['fa_t'] = (lambda sk: (J[0] + 6, J[1] + 2)); sd['ba_t'] = (lambda sk: (J[0] + 10, J[1] - 8))
        md['brow'] = 'sad' if lift > 0.3 else 'flat'
        sd['pose'] = dict(STAND, lean=-0.05, head=-0.2)
    if t >= CLIMB1 + 0.5:
        sd['pose'] = dict(STAND, lean=0.02, head=-0.12)
        md['pose'] = dict(STAND, lean=0.05, head=0.12)
    # pinning: left hand, shaking
    ssk_pre = skeleton(sd)
    bp = chest(ssk_pre, 0.78, 0.2)
    pin = PIN0 <= t
    if pin:
        rp = sstep(PIN0, PIN0 + 0.6, t)
        shake = (1 - sstep(PINNED - 0.3, PINNED, t)) * rp
        tgt = (bp[0] - 4 + 6 * math.sin(t * 37) * shake, bp[1] + 5 * math.sin(t * 29) * shake)
        if t < T_STAR:
            md['fa_t'] = (lambda sk: lerp2((sk['hip'][0] + 0.4 * sk['u'], sk['hip'][1] - 0.2 * sk['u']), tgt, rp))
        md['mouth'] = 'flat' if t < PINNED else 'smile'
        md['brow'] = 'sad' if t < PINNED else 'up'
    # twist: he takes the old paper star from his breast pocket
    star_a = 0.0
    if t >= T_STAR:
        up = sstep(T_STAR, STAR_UP, t)
        reveal_p = (lambda sk: lerp2((sk['sh'][0] + sk['f'] * 0.12 * sk['u'], sk['sh'][1] + 0.4 * sk['u']), (sk['sh'][0] + sk['f'] * 0.75 * sk['u'], sk['sh'][1] - 0.3 * sk['u']), up))
        if t < HUG:
            sd['fa_t'] = reveal_p
            md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.15 * sk['u'] * (1 - sstep(STAR_UP + 0.6, STAR_UP + 1.2, t)) - 0.25 * sk['u'] * sstep(STAR_UP + 0.6, STAR_UP + 1.2, t)))
            md['mouth'] = 'o' if t > STAR_UP else 'smile'; md['brow'] = 'up'
            md['pose'] = dict(STAND, lean=0.05, head=0.2)
        star_a = 1.0
    if t >= HUG:
        h = sstep(HUG, HUG + 0.6, t)
        md['pose'] = dict(STAND, lean=0.12 * h + 0.05, head=0.15)
        sd['pose'] = dict(STAND, lean=0.18 * h, head=-0.3 * h)
        sd['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.8 * sk['u'], 560, h), lerp(sk['sh'][1] + 0.3 * sk['u'], sk['sh'][1] + 0.25 * sk['u'], h)))
        md['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.6 * sk['u'], 640, h), sk['sh'][1] + 0.2 * sk['u']))
        md['eyes_closed'] = h > 0.7; md['mouth'] = 'smile'
        sd['blush'] = 0.4
    ssk = draw_figure(ctx, alive(sd, t, 4))
    bp = chest(ssk, 0.78, 0.2)
    if t >= PINNED:
        badge(ctx, bp[0], bp[1], 11)
        q = (t - PINNED) / 0.7
        if q < 1:
            for j in range(10):
                ang = j / 10 * 6.283
                star(ctx, bp[0] + math.cos(ang) * 60 * eout(q), bp[1] + math.sin(ang) * 60 * eout(q), 9 * (1 - q), hexc('#fff3c4'), 1 - q)
    msk = draw_figure(ctx, alive(md, t, 1))
    if pin and t < PINNED:
        h = msk['hand_f']; badge(ctx, h[0] + 2, h[1] - 6, 11)
    if star_a > 0:
        if t < HUG:
            hf = ssk['hand_f']; pstar(ctx, hf[0] - 4, hf[1] - 16, 22 * (0.6 + 0.4 * sstep(T_STAR, STAR_UP, t)), 1.0, 1.0, -0.1)
            if t > STAR_UP:
                glow(ctx, hf[0] - 4, hf[1] - 16, 80, hexc('#fff0b0'), 0.35 * sstep(STAR_UP, STAR_UP + 0.5, t))
        else:
            # he pins the old star right under the new badge
            pstar(ctx, bp[0], bp[1] + 26, 12, 1.0, 1.0, -0.1)
    if t > STAR_UP + 0.4 and t < HUG + 3.0:
        tear_drops(ctx, msk, t - STAR_UP - 0.4, rate=1.1)
    if t > HUG + 0.4:
        for kk in range(7):
            ph = ((t - HUG) * 0.35 + kk / 7) % 1
            heart(ctx, 600 + 70 * math.sin(kk * 2.1 + ph * 3), STAGE_Y - 240 - ph * 200, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(HUG + 0.4, HUG + 1.0, t))
    audience(ctx, t, clap)
    if CLIMB0 + 2 * STEP_DT < t < CLIMB1 - 0.1:
        bubbles.append((ssk['head'], ["Two more, Mom."], sstep(CLIMB0 + 2 * STEP_DT, CLIMB0 + 2 * STEP_DT + 0.15, t) * (1 - sstep(CLIMB1 - 0.3, CLIMB1 - 0.1, t)), False))
    if STAR_UP < t < HUG - 0.1:
        bubbles.append((ssk['head'], ["You pinned", "this one first."], sstep(STAR_UP, STAR_UP + 0.15, t) * (1 - sstep(HUG - 0.3, HUG - 0.1, t)), False))
    cache['mom'] = msk; cache['son'] = ssk
    return bubbles

# ---------------------------------------------------------------- camera + frame
def cam_keys(t):
    if t < T_ILL:
        return [(0, 2.1, 540, 1225), (2.9, 2.15, 540, 1228), (3.0, 1.95, 540, 1215), (4.8, 1.97, 540, 1215), (4.9, 1.85, 540, 1200), (T_ILL, 1.9, 540, 1202)]
    if t < T_STAGE:
        return [(T_ILL, 1.85, 500, 1228), (RISE0, 2.0, 480, 1235), (RISE1, 2.0, 510, 1228), (T_STAGE, 2.05, 520, 1225)]
    s, _ = climb_state(t)
    return [(T_STAGE, 1.3, 560, 1180), (CLIMB0 - 0.4, 1.4, 360, 1200), (CLIMB0 + 1.5, 1.55, 380, 1170), (CLIMB1, 1.6, 520, 1110),
            (PIN0, 1.9, 600, 1075), (PINNED, 1.95, 600, 1070), (T_STAR, 2.0, 600, 1065), (HUG - 0.2, 2.05, 600, 1062),
            (HUG + 1.0, 1.95, 610, 1075), (THESIS_T, 1.7, 660, 1095), (30, 1.55, 690, 1105)]

def cam(t):
    K = cam_keys(t)
    if t <= K[0][0]: return K[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(K, K[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return K[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    SY = 1180
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < T_ILL: bubbles = home_scene(ctx, t, cache)
    elif t < T_STAGE: bubbles = living_scene(ctx, t, cache)
    else: bubbles = stage_scene(ctx, t, cache)
    if T_ILL <= t < T_STAGE:   # cooler, quieter year
        ctx.restore(); ctx.save()
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.1, 0.12, 0.2, 0.12); ctx.fill()
    ctx.restore()
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    th = sstep(THESIS_T - 0.4, THESIS_T + 0.4, t); BH = 700 + 120 * th
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72 + 0.18 * th); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    gr = cairo.LinearGradient(0, 1500, 0, FH); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0.6)
    ctx.new_path(); ctx.rectangle(0, 1500, FW, FH - 1500); ctx.set_source(gr); ctx.fill()
    for tc in (BEATS[1][0], BEATS[2][0], T_ILL, T_STAGE):
        q = 1 - abs(t - tc) / 0.18
        if q > 0: ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(1, 1, 1, 0.35 * q); ctx.fill()
    # year labels (top band, small)
    yl = [(0.0, 2.95, '2008'), (3.0, 4.85, '2013'), (4.9, T_ILL - 0.05, '2019'), (T_ILL, T_STAGE - 0.05, '2025'), (T_STAGE, CLIMB0, 'MAY 2026')]
    for (a0, a1, s_) in yl:
        if a0 <= t < a1:
            label(ctx, s_, FW / 2, 200, 40, '#ffe9b0', sstep(a0, a0 + 0.2, t) * (1 - sstep(a1 - 0.2, a1, t)), bg='#5a2a3a')
    # captions (top band only)
    captions(ctx, t, "EVERY MORNING, A PAPER STAR...", "...PINNED ON HIS SHIRT.", 0.0, 1.0, 2.75)
    captions(ctx, t, "SHE NEVER MISSED A DAY.", "EVEN WHEN HE GREW UP.", 3.15, 4.95, T_ILL - 0.5)
    captions(ctx, t, "THEN HER RIGHT HAND STOPPED.", "SHE LEARNED TO STAND AGAIN.", T_ILL + 0.2, RISE0 + 0.3, T_STAGE - 0.5)
    captions(ctx, t, "BADGE DAY. FIVE STEPS UP.", "SHE LEFT THE CANE BEHIND.", T_STAGE + 0.2, CLIMB0 - 0.5, CLIMB1 - 0.4)
    captions(ctx, t, "ONE HAND. SHAKING.", "SHE PINNED IT ANYWAY.", CLIMB1 - 0.1, PINNED - 0.4, T_STAR - 0.5)
    captions(ctx, t, "THEN HE OPENED HIS POCKET.", "HER FIRST STAR. 2008.", T_STAR - 0.1, STAR_UP + 0.2, THESIS_T - 0.6)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T + 0.1, "SHE TAUGHT YOU TO STAND.", "NOW HOLD", "HER UP.", "Call the one who made you brave.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
