from kit import *

# FOUR BIRTHDAYS AWAY – mom leaves to work abroad when her son is 7. Two worlds stacked on screen:
# her night kitchen far away, his sunny room at home, one ocean between them. Every year: a birthday
# on a phone screen, a paper star on his wall, coins in a jar "FOR HIS SCHOOL". Year four she doesn't
# tell him... and is standing at the school gate. The four missed birthdays come back as stars.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'aw', 15.0)
TF = 1040            # her floor (top panel)
HF = 1540            # his floor (home panel)
OC0, OC1 = 1040, 1150  # ocean band
MOMC = hexc('#c8607a'); BOYC = hexc('#3d7cc4'); PACKC = hexc('#e9a23b')
MOM_TX = 735         # mom's spot in the far kitchen
JAR = (812, 990)     # jar bottom centre on the counter
BOY_X = 330
TABLE_X = 560
YEARS = [(3.4, '2023', '8'), (6.0, '2024', '9'), (8.6, '2025', '10'), (11.2, '2026', '11')]
YLEN = 2.6
STAR_X = [150, 230, 310, 390]; STAR_Y = 1250
CUT = 15.0           # -> school gate
G2 = 1450            # school ground
MOM_GX = 230         # mom at the gate
SEE = 17.3; DROP = 18.05; RUN0 = 18.45; HUG = 19.45
KNEEL = dict(lean=0.16, head=0.05, bl=(-0.1, 1.5), fl=(1.3, 1.3), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def fit_text(ctx, s, x, y, size, col, a=1.0, maxw=980):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, x, y, size * min(1.0, maxw / max(1, w)), col, a)

def caps(ctx, t, q1, q2, t1, t2, tend, col2='#ffd27a'):
    a1 = sstep(t1, t1 + 0.4, t) * (1 - sstep(tend, tend + 0.5, t)); a2 = sstep(t2, t2 + 0.45, t) * (1 - sstep(tend, tend + 0.5, t))
    if q1: fit_text(ctx, q1, FW / 2, 330, 66, hexc('#ffffff'), a1)
    if q2: fit_text(ctx, q2, FW / 2, 425, 66, hexc(col2), a2)

def year_idx(t):
    k = -1
    for i, (y0, _, _) in enumerate(YEARS):
        if t >= y0: k = i
    return k

def boy_u(t):
    k = year_idx(t)
    if k < 0: return 38.0
    y0 = YEARS[k][0]
    return 38.0 + 3.0 * k + 3.0 * sstep(y0, y0 + 0.5, t)

def phone(ctx, x, y, s=1.0, a=1.0, lit=1.0):
    rrect(ctx, x - 9 * s, y - 15 * s, 18 * s, 30 * s, 4 * s, hexc('#1b2133'), a)
    rrect(ctx, x - 7 * s, y - 12 * s, 14 * s, 23 * s, 3 * s, hexc('#9fd3ff'), a * (0.4 + 0.6 * lit))
    if lit > 0: glow(ctx, x, y, 46 * s, hexc('#9fd3ff'), 0.35 * lit * a)

def suitcase(ctx, x, y, s=1.0, a=1.0):
    """suitcase standing on y, handle top"""
    if a <= 0: return
    rrect(ctx, x - 26 * s, y - 70 * s, 52 * s, 70 * s, 8 * s, hexc('#4a5a86'), a)
    rect(ctx, x - 26 * s, y - 40 * s, 52 * s, 5 * s, hexc('#3a4870'), a)
    line(ctx, [(x - 10 * s, y - 70 * s), (x - 10 * s, y - 84 * s), (x + 10 * s, y - 84 * s), (x + 10 * s, y - 70 * s)], 4 * s, hexc('#2a3456'), a)
    circle(ctx, x - 16 * s, y + 2 * s, 4 * s, hexc('#1a1d2a'), a); circle(ctx, x + 16 * s, y + 2 * s, 4 * s, hexc('#1a1d2a'), a)

def paper_star(ctx, x, y, r, lab, a=1.0, rot=0.0, glowk=0.0):
    if a <= 0 or r <= 0: return
    if glowk > 0: glow(ctx, x, y, r * 2.6, hexc('#ffe9a0'), 0.55 * glowk * a)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.new_path()
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        (ctx.move_to if k == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); setc(ctx, hexc('#ffd24a'), a); ctx.fill_preserve(); ctx.set_line_width(r * 0.08); setc(ctx, hexc('#c98a1a'), a); ctx.stroke()
    if lab:
        fs = r * 0.62
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(fs)
        ex = ctx.text_extents(lab); ctx.move_to(-ex[2] / 2 - ex[0], fs * 0.38); ctx.text_path(lab); setc(ctx, hexc('#7a3a10'), a); ctx.fill()
    ctx.restore()

def plane(ctx, x, y, ang, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(26, 0); ctx.curve_to(20, -5, -18, -5, -24, -3); ctx.line_to(-24, 3); ctx.curve_to(-18, 5, 20, 5, 26, 0); setc(ctx, hexc('#f4f6fb'), a); ctx.fill()
    ctx.new_path(); ctx.move_to(4, 0); ctx.line_to(-8, -20); ctx.line_to(-14, -20); ctx.line_to(-6, 0); ctx.line_to(-14, 20); ctx.line_to(-8, 20); ctx.close_path(); setc(ctx, hexc('#dfe5f2'), a); ctx.fill()
    ctx.new_path(); ctx.move_to(-18, 0); ctx.line_to(-26, -11); ctx.line_to(-22, 0); ctx.close_path(); setc(ctx, hexc('#c8607a'), a); ctx.fill()
    ctx.restore()

def fly(ctx, t, t0, t1, A, B, lift):
    if not (t0 < t < t1 + 0.3): return
    q = eio(clamp((t - t0) / (t1 - t0)))
    a = sstep(t0, t0 + 0.15, t) * (1 - sstep(t1, t1 + 0.3, t))
    for i in range(18):     # dotted trail
        s_ = q - i * 0.02
        if s_ < 0: break
        p = bez(A, B, s_, lift); circle(ctx, p[0], p[1], 3, hexc('#ffffff'), 0.5 * a * (1 - i / 18))
    p = bez(A, B, q, lift); p2 = bez(A, B, min(1, q + 0.01), lift)
    ang = math.atan2(p2[1] - p[1], p2[0] - p[0]) if q < 0.99 else math.atan2(B[1] - A[1], B[0] - A[0])
    plane(ctx, p[0], p[1], ang, 1.1, a)

# ------------------------------------------------ part 1: two worlds
def far_kitchen(ctx, t):
    vgrad(ctx, -200, 650, hexc('#05071a'), hexc('#0e1433'), -200, 1300)
    rnd = random.Random(7)
    for i in range(40):
        x = rnd.uniform(0, 1080); y = rnd.uniform(0, 640); circle(ctx, x, y, rnd.uniform(1, 2.6), hexc('#ffffff'), 0.25 + 0.25 * math.sin(t * 2 + i))
    vgrad(ctx, 650, TF, hexc('#1b2346'), hexc('#262f58'), 0, 1080)
    # window with moon
    rrect(ctx, 130, 720, 200, 190, 10, hexc('#0a0f28')); circle(ctx, 260, 775, 32, hexc('#f4efd8')); circle(ctx, 274, 767, 28, hexc('#0a0f28'))
    for i in range(6): circle(ctx, 150 + i * 30, 850 + 20 * math.sin(i * 2.1), 2, hexc('#ffffff'), 0.6)
    line(ctx, [(230, 720), (230, 910)], 6, hexc('#3a4470')); line(ctx, [(130, 815), (330, 815)], 6, hexc('#3a4470'))
    # hanging lamp
    line(ctx, [(560, 650), (560, 720)], 3, hexc('#555c80')); ctx.new_path(); ctx.arc(560, 740, 26, math.pi, 2 * math.pi); setc(ctx, hexc('#555c80')); ctx.fill()
    warmglow(ctx, 560, 760, 300, 0.12, col=(1.0, 0.8, 0.5))
    # wall clock: 2 AM
    cx, cy = 450, 760
    circle(ctx, cx, cy, 30, hexc('#e8e2d0')); line(ctx, [(cx, cy), (cx, cy - 22)], 3, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 11, cy - 7)], 4, hexc('#222222'))
    # counter, sink, plates
    rect(ctx, 600, 990, 480, 50, hexc('#4a3a5a')); rect(ctx, 600, 984, 480, 8, hexc('#8a7aa0'))
    for k in range(5): rrect(ctx, 880, 972 - k * 9, 80, 8, 4, hexc('#e6e9f2'))
    rect(ctx, -10, TF, 1100, 6, hexc('#121732'))
    label(ctx, "FAR AWAY", 470, 1012, 30, '#dfe6ff', 0.9, bg='#30386a')

def jar(ctx, t, fill, sparkle=0.0):
    x, y = JAR
    rrect(ctx, x - 40, y - 100, 80, 100, 14, hexc('#cfe8ff'), 0.35)
    h = 86 * fill
    if h > 2:
        rrect(ctx, x - 34, y - 6 - h, 68, h, 8, hexc('#e0a83a'), 0.95)
        rnd = random.Random(3)
        for k in range(int(fill * 14)):
            circle(ctx, x - 26 + rnd.uniform(0, 52), y - 8 - rnd.uniform(0, h - 4), 6, hexc('#ffd86a'), 0.9)
    rect(ctx, x - 30, y - 112, 60, 14, hexc('#8a7aa0'))
    ctx.new_path(); ctx.rectangle(x - 40, y - 100, 80, 100); ctx.set_line_width(3); setc(ctx, hexc('#ffffff'), 0.5); ctx.stroke()
    rect(ctx, x - 37, y - 62, 74, 24, hexc('#f6efe0'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(17)
    ex = ctx.text_extents("HIS SCHOOL"); ctx.move_to(x - ex[2] / 2 - ex[0], y - 43); ctx.text_path("HIS SCHOOL"); setc(ctx, hexc('#2a1d14')); ctx.fill()
    if sparkle > 0:
        glow(ctx, x, y - 50, 120, hexc('#ffe39a'), 0.5 * sparkle)
        for k in range(6):
            a = k / 6 * 6.283 + t * 1.5
            star(ctx, x + 70 * math.cos(a), y - 50 + 60 * math.sin(a), 8, hexc('#fff3c4'), sparkle)

def jar_fill(t):
    f = 0.0
    for i, (y0, _, _) in enumerate(YEARS):
        f += 0.22 * sstep(y0 + 1.75, y0 + 2.0, t)
    return min(1.0, 0.06 * sstep(3.6, 3.8, t) + f) if t > 3.0 else 0.0

def ocean(ctx, t):
    vgrad(ctx, OC0, OC1, hexc('#1d4f86'), hexc('#2e6fa8'), 0, 1080)
    for r in range(3):
        y = OC0 + 22 + r * 30
        ctx.new_path(); ctx.move_to(0, y)
        for x in range(0, 1100, 20): ctx.line_to(x, y + 6 * math.sin(x * 0.03 + t * 2.2 + r * 1.3))
        ctx.set_line_width(3); setc(ctx, hexc('#9fd0ff'), 0.45); ctx.stroke()
    k = year_idx(t)
    yr = '2022' if k < 0 else YEARS[k][1]
    pop = 1.0 if k < 0 else 1 + 0.25 * (1 - sstep(YEARS[k][0], YEARS[k][0] + 0.3, t))
    label(ctx, yr, 840, OC0 + 72, 46 * pop, '#ffffff', 1.0, bg='#0d2a4a')

def home_room(ctx, t):
    vgrad(ctx, OC1, HF, hexc('#f3dcb4'), hexc('#e8c896'), 0, 1080)
    # window with sun
    rrect(ctx, 640, 1210, 140, 150, 10, hexc('#8fd0ff')); circle(ctx, 745, 1245, 22, hexc('#ffe27a'))
    cloud(ctx, 680, 1305, 22, 0.9)
    line(ctx, [(710, 1210), (710, 1360)], 6, hexc('#a07a50')); line(ctx, [(640, 1285), (780, 1285)], 6, hexc('#a07a50'))
    # door (right)
    rect(ctx, 830, 1260, 110, HF - 1260, hexc('#8a5a32')); circle(ctx, 846, 1405, 6, hexc('#ffd27a'))
    # garland string
    ctx.new_path(); ctx.move_to(100, STAR_Y - 30); ctx.curve_to(200, STAR_Y - 5, 340, STAR_Y - 5, 440, STAR_Y - 30); ctx.set_line_width(2.5); setc(ctx, hexc('#7a5a3a')); ctx.stroke()
    # table + cupcake
    rect(ctx, TABLE_X - 60, HF - 92, 120, 12, hexc('#8a5a32')); rect(ctx, TABLE_X - 50, HF - 80, 10, 80, hexc('#7a4a2a')); rect(ctx, TABLE_X + 40, HF - 80, 10, 80, hexc('#7a4a2a'))
    rect(ctx, -10, HF, 1100, 12, hexc('#9a6a3a'))
    vgrad(ctx, HF + 12, 1960, hexc('#6a4526'), hexc('#2a1a10'), 0, 1080)
    for i in range(9): rect(ctx, i * 130, HF + 12, 3, 400, hexc('#4a2e18'), 0.5)
    label(ctx, "HOME", 870, 1205, 30, '#3a2418', 0.9, bg='#f6efe0')

def cupcake(ctx, t):
    k = year_idx(t)
    if k < 0: return
    y0 = YEARS[k][0]
    a = sstep(y0 - 0.05, y0 + 0.25, t)
    x, y = TABLE_X, HF - 92
    ctx.new_path(); ctx.move_to(x - 20, y - 26); ctx.line_to(x + 20, y - 26); ctx.line_to(x + 15, y); ctx.line_to(x - 15, y); ctx.close_path(); setc(ctx, hexc('#c8607a'), a); ctx.fill()
    ctx.new_path(); ctx.arc(x, y - 26, 22, math.pi, 2 * math.pi); setc(ctx, hexc('#fff2f6'), a); ctx.fill()
    tip = candle(ctx, x, y - 44, 22, w=7, a=a, drips=0, seed=k)
    lit = t < y0 + 1.45
    if lit: flame(ctx, tip[0], tip[1] + 6, 0.55 * a, t, seed=k)
    else: smoke(ctx, tip[0], tip[1], t - (y0 + 1.45))

def call_on(t):
    k = year_idx(t)
    if k < 0: return 0.0
    y0 = YEARS[k][0]
    return sstep(y0 + 0.1, y0 + 0.35, t) * (1 - sstep(y0 + 1.5, y0 + 1.7, t))

def call_beam(ctx, A, B, a, t):
    if a <= 0: return
    for i in range(30):
        s_ = i / 29; p = bez(A, B, s_, -60)
        circle(ctx, p[0], p[1], 2.6, hexc('#bfe4ff'), 0.55 * a)
    for k in range(3):
        ph = (t * 0.55 + k / 3) % 1
        p = bez(A, B, ph, -60); heart(ctx, p[0], p[1], 14, hexc('#ff6b8b'), a * math.sin(math.pi * ph))
        p = bez(B, A, (ph + 0.17) % 1, 60); heart(ctx, p[0], p[1], 11, hexc('#ffd27a'), a * 0.8 * math.sin(math.pi * ((ph + 0.17) % 1)))

def mom_far(ctx, t, cache):
    a = sstep(2.9, 3.4, t)
    if a <= 0: return None
    k = year_idx(t); y0 = YEARS[k][0] if k >= 0 else 3.4
    r = t - y0
    d = dict(x=MOM_TX, ground=TF, u=50, f=1, pose=dict(STAND), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0),
             hair=('bun', BROWN), mouth='flat', brow='sad', alpha=a)
    on = call_on(t)
    if t < 13.0:
        if on > 0.05:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] - 0.35 * sk['u']))
            d['mouth'] = mouthing(t) if (0.3 < r < 0.9) else 'smile'; d['brow'] = 'up'; d['pose'] = dict(STAND, head=0.12)
        elif 1.6 < r < 2.05:      # drops a coin in the jar
            d['fa_t'] = (lambda sk: (JAR[0] - 8, JAR[1] - 118)); d['pose'] = dict(STAND, lean=0.1)
        elif r >= 2.05 or k < 0:  # back to work: scrubbing plates, tired
            d['f'] = 1; d['pose'] = dict(STAND, lean=0.12, head=0.15)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.9 + 0.15 * math.sin(t * 12)) * sk['u'], TF - 62))
    else:
        # year four: jar is full. Coat on, suitcase, "shh".
        d['mouth'] = 'smile'; d['brow'] = 'up'; d['blush'] = sstep(13.3, 13.6, t)
        d['f'] = -1
        d['ba_t'] = (lambda sk: (MOM_TX - 66, TF - 84))
        if t > 13.4: d['fa_t'] = (lambda sk: (sk['head'][0] - 0.62 * sk['hr'] * 1.3, sk['head'][1] + 0.45 * sk['hr']))
        d['alpha'] = a * (1 - sstep(14.1, 14.4, t))
    sk = draw_figure(ctx, alive(d, t, 1.3))
    if t < 13.0 and on > 0.05: phone(ctx, sk['hand_f'][0], sk['hand_f'][1], 1.0, a * on, on)
    if t < 13.0 and 1.6 < r < 2.05:
        q = clamp((r - 1.75) / 0.25); circle(ctx, JAR[0] - 4, JAR[1] - 110 + 60 * q * q, 7, hexc('#ffd86a'), 1 - sstep(0.85, 1, q))
    if 2.05 < r < 2.6 and t < 13.0: sweat(ctx, sk, t, a)
    if t >= 13.0: suitcase(ctx, MOM_TX - 66, TF, 1.0, sstep(13.0, 13.3, t) * (1 - sstep(14.1, 14.4, t)))
    return sk

def boy_home(ctx, t, cache):
    u = boy_u(t)
    k = year_idx(t)
    d = dict(x=BOY_X, ground=HF, u=u, f=1, pose=dict(STAND), coat=BOYC, skirt=False, buttons=(0, 0), hair=('short', BROWN),
             headr=1.1 - 0.1 * clamp((u - 38) / 12), mouth='flat', brow='flat')
    on = call_on(t)
    if t < 3.2:
        d['brow'] = 'sad'; d['mouth'] = 'sad' if t > 1.3 else 'flat'
        if t < 1.25: d['pose'] = dict(STAND, head=-0.08)
        else:   # waves goodbye
            w = math.sin(t * 9)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.55 + 0.2 * w) * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
    else:
        r = t - YEARS[k][0] if k >= 0 else 0
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
        if on > 0.05:
            d['mouth'] = 'o' if (0.4 < r < 1.0 and int(t * 6) % 2) else 'smile'; d['brow'] = 'up'
            if 1.2 < r < 1.5: d['pose'] = dict(STAND, lean=0.1, head=0.12)
        else:
            d['mouth'] = 'flat'; d['brow'] = 'sad'; d['pose'] = dict(STAND, head=-0.1)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 0.4))
    if t >= 3.2:
        h = sk['hand_f']; phone(ctx, h[0] + 4, h[1] - 8, 0.95, 1.0, on)
    return sk

def mom_leaving(ctx, t):
    if t > 2.5: return
    x = kf(t, [(0, 440), (1.2, 440), (2.4, 885)])
    walking = 1.2 < t < 2.4
    d = dict(x=x, ground=HF, u=50, f=-1 if t < 1.2 else 1, pose=walk_pose(t * 5, amp=0.5) if walking else lerp_pose(KNEEL, dict(STAND), sstep(0.9, 1.2, t)),
             coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', BROWN), mouth='sad', brow='sad', alpha=1 - sstep(2.1, 2.45, t))
    if t < 1.1: d['fa_t'] = (lambda sk: (BOY_X + 6, HF - 4.0 * 38 - 4)); d['mouth'] = 'smile'
    if walking: d['ba_t'] = (lambda sk: (sk['hip'][0] - 0.5 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 2))
    if t < 1.2: suitcase(ctx, 540, HF, 1.0, 1.0)
    else:
        h = sk['hand_b']; suitcase(ctx, h[0] - 4, h[1] + 84, 1.0, d['alpha'])
    if 0.3 < t < 1.2: tear_drops(ctx, sk, t - 0.3, rate=1.2)

def stars_wall(ctx, t):
    for i, (y0, _, lab) in enumerate(YEARS):
        ts = y0 + 1.7
        if t < ts: continue
        q = sstep(ts, ts + 0.35, t)
        x = STAR_X[i]; y = STAR_Y - 6 + 8 * math.sin(i * 1.3)
        line(ctx, [(x, y - 40), (x, y - 26)], 2, hexc('#7a5a3a'), q)
        paper_star(ctx, x, y, 30 * (0.6 + 0.4 * eout(q)), lab, q, 0.12 * math.sin(t * 1.5 + i), glowk=1 - sstep(ts + 0.2, ts + 1.0, t))
        if t < ts + 0.6: burst(ctx, x, y, (t - ts) / 0.6, 0.6)

def part1(ctx, t, cache):
    ctx.save(); ctx.translate(540, 650); ctx.scale(1.2, 1.2); ctx.translate(-540, -650)
    far_kitchen(ctx, t)
    jar(ctx, t, jar_fill(t), sparkle=sstep(12.9, 13.3, t))
    msk = mom_far(ctx, t, cache)
    ocean(ctx, t)
    home_room(ctx, t)
    stars_wall(ctx, t)
    cupcake(ctx, t)
    mom_leaving(ctx, t)
    bsk = boy_home(ctx, t, cache)
    on = call_on(t)
    if msk is not None and on > 0 and t < 13.0:
        call_beam(ctx, (msk['hand_f'][0], msk['hand_f'][1] + 18), (bsk['hand_f'][0] + 4, bsk['hand_f'][1] - 26), on, t)
    fly(ctx, t, 2.2, 3.3, (880, 1200), (640, 960), 150)
    fly(ctx, t, 14.0, 14.95, (640, 960), (885, 1240), 130)
    if 13.4 < t < 14.4:
        pass
    ctx.restore()
    if 13.4 < t < 14.4:
        bubble(ctx, 540 + (MOM_TX - 40 - 540) * 1.2, 650 + (TF - 250 - 650) * 1.2, ["Shh... don't tell him."], sstep(13.4, 13.55, t) * (1 - sstep(14.1, 14.3, t)), fs=36)

# ------------------------------------------------ part 2: the school gate
def school(ctx, t):
    vgrad(ctx, -400, G2 + 5, hexc('#6fb0e8'), hexc('#d8eef8'), -600, 1700)
    cloud(ctx, 300 + 6 * t, 960, 44, 0.9)
    # school building
    rect(ctx, 470, 880, 700, G2 - 880, hexc('#c86a4a'))
    for r in range(14): rect(ctx, 470, 900 + r * 40, 700, 2, hexc('#a8553a'), 0.5)
    rect(ctx, 460, 866, 720, 22, hexc('#8a3a2a'))
    for (wx, wy) in [(520, 930), (650, 930), (920, 930), (1040, 930), (520, 1100), (1040, 1100)]:
        rrect(ctx, wx, wy, 90, 110, 6, hexc('#ffe9b8')); line(ctx, [(wx + 45, wy), (wx + 45, wy + 110)], 4, hexc('#8a5a3a'))
    rect(ctx, 760, 1230, 150, G2 - 1230, hexc('#3a2a24')); rect(ctx, 770, 1240, 60, G2 - 1240, hexc('#5a3e30')); rect(ctx, 840, 1240, 60, G2 - 1240, hexc('#5a3e30'))
    label(ctx, "SCHOOL", 835, 1180, 40, '#ffffff', 1.0, bg='#2e4a7a')
    # tree left
    rect(ctx, 52, 1150, 26, G2 - 1150, hexc('#6a4526'))
    for (dx, dy, r) in [(-50, -40, 70), (40, -60, 80), (0, -120, 80), (-20, 0, 60), (60, 10, 55)]:
        circle(ctx, 65 + dx, 1110 + dy, r, hexc('#4f9a5a'))
    # ground, sidewalk
    rect(ctx, -400, G2, 1900, 12, hexc('#9aa0a8'))
    vgrad(ctx, G2 + 12, 2300, hexc('#c9ccd2'), hexc('#8a8e96'), -400, 1500)
    for i in range(-3, 12): rect(ctx, i * 140, G2 + 12, 3, 140, hexc('#a0a4ac'))
    rect(ctx, -400, G2 + 150, 1900, 14, hexc('#7a7e86'))
    vgrad(ctx, G2 + 164, 2400, hexc('#4a4e58'), hexc('#2a2c33'), -400, 1500)

def fence(ctx, t):
    for x in range(-300, 460, 34): line(ctx, [(x, G2 - 110), (x, G2)], 5, hexc('#2d3a4a'))
    line(ctx, [(-300, G2 - 100), (110, G2 - 100)], 5, hexc('#2d3a4a')); line(ctx, [(-300, G2 - 30), (110, G2 - 30)], 5, hexc('#2d3a4a'))
    line(ctx, [(370, G2 - 100), (460, G2 - 100)], 5, hexc('#2d3a4a')); line(ctx, [(370, G2 - 30), (460, G2 - 30)], 5, hexc('#2d3a4a'))
    for px in (110, 370):
        rect(ctx, px - 18, G2 - 170, 36, 170, hexc('#8a8e98')); rect(ctx, px - 24, G2 - 182, 48, 16, hexc('#6a6e78'))

def other_kids(ctx, t):
    if t > 23.5: return
    specs = [(CUT - 0.2, 820, 1200, '#2e7d5b', ('pony', hexc('#3a2418')), 1.6), (CUT + 0.6, 830, 1250, '#e05a4a', ('short', BROWN), 1.9),
             (CUT + 1.3, 810, -150, '#7d5ba6', ('pony', hexc('#d9a441')), 4.8)]
    for i, (t0, x0, x1, c, hair, dur) in enumerate(specs):
        if t < t0: continue
        k = (t - t0) / dur
        if k > 1: continue
        x = lerp(x0, x1, k)
        d = dict(x=x, ground=G2, u=40, f=1 if x1 > x0 else -1, pose=walk_pose(t * 5 + i, amp=0.6), coat=hexc(c), skirt=hair[0] == 'pony', skirt_len=0.15,
                 buttons=(0, 0), hair=hair, mouth='smile', brow='up', alpha=sstep(t0, t0 + 0.25, t))
        draw_figure(ctx, alive(d, t, i + 5))

def backpack_on(sk, a=1.0):
    def f(ctx, s):
        u = s['u']; m = lerp2(s['hip'], s['sh'], 0.55)
        rrect(ctx, m[0] - s['f'] * 0.62 * u - 0.32 * u, m[1] - 0.5 * u, 0.64 * u, 0.95 * u, 0.18 * u, PACKC, a)
        rect(ctx, m[0] - s['f'] * 0.62 * u - 0.24 * u, m[1] - 0.02 * u, 0.48 * u, 0.08 * u, hexc('#b8741a'), a)
    return f

def hug_k(t): return sstep(HUG - 0.1, HUG + 0.25, t)

def mom_gate(ctx, t, cache):
    UM = 52
    kn = sstep(SEE + 0.3, SEE + 0.9, t)
    d = dict(x=MOM_GX, ground=G2, u=UM, f=1, pose=lerp_pose(dict(STAND), KNEEL, kn), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0),
             hair=('bun', BROWN), mouth='smile', brow='up', alpha=sstep(CUT + 0.2, CUT + 0.6, t))
    if t < SEE + 0.3:
        d['ba_t'] = (lambda sk: (MOM_GX - 62, G2 - 84))
        d['mouth'] = 'flat'
    elif t < HUG:   # open arms
        o = sstep(SEE + 0.4, SEE + 1.0, t)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + lerp(0.3, 0.9, o) * UM, sk['sh'][1] - lerp(-0.6, 0.55, o) * UM))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + lerp(-0.2, 0.45, o) * UM, sk['sh'][1] - lerp(-0.7, 0.85, o) * UM))
        d['mouth'] = 'o' if t < SEE + 1.2 else 'smile'
    else:
        h = hug_k(t)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + lerp(0.9, 0.75, h) * UM, sk['sh'][1] - lerp(0.55, -0.15, h) * UM))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + lerp(0.45, 0.85, h) * UM, sk['sh'][1] - lerp(0.85, 0.1, h) * UM))
        d['eyes_closed'] = t > HUG + 0.6; d['mouth'] = 'smile'
        d['pose'] = dict(KNEEL, head=0.12)
    d['hide_fa'] = t >= HUG
    sk = draw_figure(ctx, alive(d, t, 1.1))
    suitcase(ctx, MOM_GX - 62, G2, 1.05, d['alpha'])
    cache['mom'] = sk; cache['mom_d'] = d
    if SEE + 0.6 < t < 24.5: tear_drops(ctx, sk, t - (SEE + 0.6), rate=1.1)
    return sk

def boy_gate(ctx, t, cache):
    if t < CUT + 0.9: return None
    UB = 48
    if t < SEE: x = kf(t, [(CUT + 0.9, 830), (SEE, 600)]); f = -1
    elif t < RUN0: x = 600; f = -1
    else: x = kf(t, [(RUN0, 600), (HUG, MOM_GX + 82)]); f = -1
    d = dict(x=x, ground=G2, u=UB, f=f, pose=dict(STAND), coat=BOYC, skirt=False, buttons=(0, 0), hair=('short', BROWN), headr=1.0,
             mouth='flat', brow='sad', alpha=sstep(CUT + 0.9, CUT + 1.2, t))
    if t < SEE:
        d['pose'] = walk_pose(t * 4.2, amp=0.45); d['pose']['head'] = 0.28
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.25 * UB, sk['sh'][1] + 0.4 * UB))   # holds backpack strap
    elif t < RUN0:
        d['mouth'] = 'o'; d['brow'] = 'up'; d['pose'] = dict(STAND, lean=-0.06, head=-0.05)
        if t > DROP: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.25 * UB, sk['sh'][1] + 0.95 * UB))
    elif t < HUG:
        d['pose'] = run_pose(t * 8); d['mouth'] = 'o'; d['brow'] = 'up'
    else:
        h = hug_k(t)
        d['pose'] = dict(STAND, lean=0.18 * h, head=0.1)
        d['fa_t'] = (lambda sk: (sk['sh'][0] - lerp(0.6, 0.9, h) * UB, sk['sh'][1] + lerp(-0.2, 0.45, h) * UB))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - lerp(0.5, 0.8, h) * UB, sk['sh'][1] + lerp(-0.1, 0.3, h) * UB))
        d['eyes_closed'] = t > HUG + 0.5; d['mouth'] = 'smile' if t > HUG + 1.2 else 'o'; d['brow'] = 'up'
    if t < DROP: d['back'] = backpack_on(None, d['alpha'])
    sk = draw_figure(ctx, alive(d, t, 0.2))
    cache['boy'] = sk
    return sk

def dropped_pack(ctx, t, cache):
    if t < DROP: return
    q = clamp((t - DROP) / 0.35)
    x0, y0 = 600 + 0.62 * 48, G2 - 2.6 * 48
    x = x0 + 30 * q; y = lerp(y0, G2 - 22, q * q)
    if q >= 1: y = G2 - 22 + (-6 * math.sin(math.pi * clamp((t - DROP - 0.35) / 0.2)) if t < DROP + 0.55 else 0)
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.9 * q)
    rrect(ctx, -16, -22, 32, 46, 9, PACKC); rect(ctx, -12, 0, 24, 4, hexc('#b8741a')); ctx.restore()

def mom_front_arm(ctx, t, sk):
    """mom's front arm drawn over the boy's back during the hug"""
    if t < HUG: return
    u = sk['u']; sh = sk['sh']; h = hug_k(t)
    hand = (sh[0] + lerp(0.9, 1.05, h) * u, sh[1] + lerp(-0.55, 0.25, h) * u)
    el = (lerp(sh[0], hand[0], 0.5), max(sh[1], hand[1]) + 0.25 * u)
    line(ctx, [sh, el, hand], 0.22 * u * 0.95, BODY, sk.get('a', 1.0))
    circle(ctx, hand[0], hand[1], 0.13 * u, BODY)

def orbit_stars(ctx, t, cx, cy):
    if t < 22.4: return
    for i, (_, _, lab) in enumerate(YEARS):
        t0 = 22.4 + i * 0.3
        if t < t0: continue
        q = eout(clamp((t - t0) / 1.2))
        ang = -math.pi / 2 + i * math.pi / 2 + (t - 22.4) * 0.6
        tx, ty = cx + 235 * math.cos(ang), cy - 30 + 165 * math.sin(ang)
        sx, sy = cx + 420 - i * 120, cy - 520
        x, y = lerp(sx, tx, q), lerp(sy, ty, q)
        paper_star(ctx, x, y, 34, lab, sstep(t0, t0 + 0.3, t), 0.15 * math.sin(t * 2 + i), glowk=0.6 + 0.4 * math.sin(t * 3 + i))

CAM2 = [(CUT, 1.0, 540, 1060), (SEE - 0.5, 1.08, 500, 1080), (HUG - 0.3, 1.08, 470, 1080), (HUG + 1.2, 1.55, MOM_GX + 50, 1225),
        (24.8, 1.62, MOM_GX + 50, 1225), (30, 1.48, MOM_GX + 60, 1205)]

def cam(t, C):
    if t <= C[0][0]: return C[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(C, C[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return C[-1][1:]

def part2(ctx, t, cache):
    z, cx, cy = cam(t, CAM2)
    cx = max(cx, FW / 2 / z)    # never show past the left edge of the world
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    school(ctx, t)
    other_kids(ctx, t)
    fence(ctx, t)
    msk = mom_gate(ctx, t, cache)
    dropped_pack(ctx, t, cache)
    bsk = boy_gate(ctx, t, cache)
    if bsk is not None: mom_front_arm(ctx, t, msk)
    if t > HUG:
        warmglow(ctx, MOM_GX + 50, 1260, 360, 0.16 * sstep(HUG, HUG + 1.5, t))
        orbit_stars(ctx, t, MOM_GX + 45, 1250)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    if bsk is not None and SEE + 0.2 < t < RUN0 + 0.2:
        X, Y = M(*bsk['head']); bubble(ctx, X, Y - 40 * z, ["Mom...?"], sstep(SEE + 0.2, SEE + 0.35, t) * (1 - sstep(RUN0, RUN0 + 0.2, t)), fs=42)
    if HUG + 0.9 < t < 22.6:
        X, Y = M(*msk['head']); bubble(ctx, X - 30, Y - 50 * z, ["I'm home.", "Happy late birthdays."], sstep(HUG + 0.9, HUG + 1.05, t) * (1 - sstep(22.4, 22.6, t)), fs=38)

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    if t < CUT + 0.4:
        part1(ctx, t, cache)
    if t > CUT:
        k = sstep(CUT, CUT + 0.4, t)
        if k < 1:
            ctx.push_group(); part2(ctx, t, cache); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
        else:
            part2(ctx, t, cache)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.93); gr.add_color_stop_rgba(0.82, 0.02, 0.02, 0.05, 0.78); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    caps(ctx, t, "HIS MOM LEFT TO WORK ABROAD...", "HE WAS 7.", 0.0, 1.2, 4.9)
    caps(ctx, t, "4 BIRTHDAYS", "ON A PHONE SCREEN.", 5.2, 5.8, 8.9)
    caps(ctx, t, "EVERY COIN WENT IN ONE JAR.", "\"FOR HIS SCHOOL.\"", 9.2, 9.9, 12.9)
    a = sstep(13.2, 13.6, t) * (1 - sstep(14.8, 15.2, t))
    fit_text(ctx, "YEAR FOUR. SHE DIDN'T TELL HIM.", FW / 2, 380, 66, hexc('#ffffff'), a)
    caps(ctx, t, "ONE ORDINARY AFTERNOON...", "SOMEONE WAS AT THE GATE.", 15.4, SEE, 18.6)
    caps(ctx, t, "HE DROPPED EVERYTHING.", "AND RAN.", 18.9, HUG - 0.2, 22.6)
    caps(ctx, t, "SHE MISSED 4 BIRTHDAYS...", "...SO HE'D NEVER MISS SCHOOL.", 22.9, 23.6, 24.7)
    if t > 27.3:
        pa = sstep(27.4, 27.9, t); rrect(ctx, 150, 590, 780, 62, 31, hexc('#0b0e1c'), 0.72 * pa)
    if t > 25.0:
        thesis(ctx, t, 25.1, "SOME MOMS LOVE YOU", "FROM THE OTHER", "SIDE OF THE WORLD.", "Tag someone who worked far away for you.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
