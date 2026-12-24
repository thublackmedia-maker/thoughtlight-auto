from kit import *

# HEADLIGHTS AT 5 AM – a young runner trains in the dark every morning; two old headlights always follow
# her at walking pace and light her path. Rain, leaves, snow: the car never misses one. Twist: 2012, the
# same dad ran behind her wobbling bike with his arms out. Race day she never looks back – until the finish
# line, where the old car is parked with a hand-made sign: STILL BEHIND YOU. She hangs her medal on him.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'hl', 15.0)
WALK = 1322           # sidewalk (runner, dad standing)
ROADG = 1418          # car wheels
RU = 56               # runner size
DU = 58               # dad size
RX = 720              # runner screen x while the street scrolls
CARX = 330            # car screen x while following
RUNC = hexc('#e0476a'); DADC = hexc('#4f7fc0'); CARC = hexc('#5b6f8f')
FLASH1 = 13.15        # into the 2012 memory
FLASH2 = 17.45        # back to race day
STOPT = 20.2          # street stops scrolling
TURN = 21.0           # she turns and sees him
HUG = 22.55
MEDAL = 23.3
THESIS_T = 25.2
Z = 1.25
SEASONS = [(6.8, 'APRIL', 'rain'), (8.9, 'OCTOBER', 'leaves'), (11.0, 'JANUARY', 'snow')]

def speed(t):
    if t < FLASH1: return 300.0
    if t < FLASH2: return 260.0
    return 330.0 * (1 - sstep(STOPT - 1.3, STOPT, t))
_TS = np.arange(0, TOTAL + 1.0, 1 / 240.0)
_S = np.concatenate([[0], np.cumsum([speed(x) / 240.0 for x in _TS[:-1]])])
def S(t): return float(np.interp(t, _TS, _S))
SEND = S(TOTAL)
# race-day props, placed so they come to rest at these screen x when the street stops
ARCHW = SEND + 880
PARKW = SEND + 200
DADW = SEND + 440

def season(t):
    if t < SEASONS[0][0] or t >= FLASH1: return None
    s = None
    for (a, nm, kind) in SEASONS:
        if t >= a: s = (a, nm, kind)
    return s

def night(t):
    if t < FLASH1: return 1.0
    if t < FLASH2: return 0.0
    return 0.0

def her_x(t):
    if t < FLASH2: return RX
    return kf(t, [(FLASH2, 600), (STOPT - 1.2, 640), (STOPT, 800), (TURN - 0.2, 895), (TURN + 0.3, 897), (HUG - 0.05, 533), (30, 533)])

def fit(ctx, s, y, size, col, a, maxw=990):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, FW / 2, y, size * min(1.0, maxw / max(1, w)), col, a)

# ------------------------------------------------------------------ car (old sedan, faces right)
CS = 1.4
BODY_PTS = [(-130, -28), (130, -28), (133, -62), (96, -71), (60, -73), (30, -113), (-96, -115), (-126, -76)]
WIN_F = [(52, -76), (27, -107), (-22, -108), (-22, -76)]
WIN_B = [(-31, -76), (-31, -108), (-90, -110), (-114, -78)]
def car_path(ctx, x, g, pts, s=CS):
    ctx.move_to(x + pts[0][0] * s, g + pts[0][1] * s)
    for (px, py) in pts[1:]: ctx.line_to(x + px * s, g + py * s)
    ctx.close_path()

def wheel(ctx, x, y, r, rot):
    circle(ctx, x, y, r, hexc('#15171f')); circle(ctx, x, y, r * 0.55, hexc('#9aa3b5'))
    for k in range(5):
        a = rot + k * 1.2566
        line(ctx, [(x, y), (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5)], 3, hexc('#5a6070'))

def car(ctx, t, x, g, rot, driver, snow=0.0, wiper=False):
    s = CS
    if driver:
        d = dict(x=0, ground=0, u=38, f=1, coat=DADC, skirt=False, buttons=(0, 0), hair=('short', hexc('#9aa0aa')), mouth='smile', brow='flat',
                 pose=dict(lean=0.05, head=0.0, bl=(1.5, 0.15), fl=(1.55, 0.1), ba=(0.5, 0.6), fa=(1.2, 0.5)))
        d['hip'] = (x + 2 * s, g - 64 * s)
        draw_figure(ctx, alive(d, t, 2.0))
    ctx.new_path(); car_path(ctx, x, g, BODY_PTS); car_path(ctx, x, g, WIN_F); car_path(ctx, x, g, WIN_B)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); setc(ctx, CARC); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    for pts in (WIN_F, WIN_B):
        ctx.new_path(); car_path(ctx, x, g, pts); setc(ctx, hexc('#bfe0ff'), 0.14); ctx.fill()
    rect(ctx, x - 128 * s, g - 50 * s, 258 * s, 4, hexc('#ffffff'), 0.22)
    line(ctx, [(x - 26 * s, g - 74 * s), (x - 26 * s, g - 32 * s)], 3, hexc('#000000'), 0.25)
    rrect(ctx, x - 14 * s, g - 58 * s, 16, 6, 3, hexc('#d9dee8'))
    rect(ctx, x + 40 * s, g - 42 * s, 22 * s, 8, hexc('#c8a050'), 0.8)        # a dent of rust: an old car
    for wx in (-82, 84): circle(ctx, x + wx * s, g - 22 * s, 30 * s, hexc('#0d0f16'))
    for wx in (-82, 84): wheel(ctx, x + wx * s, g - 22 * s, 22 * s, rot)
    rrect(ctx, x + 124 * s, g - 60 * s, 12, 14, 4, hexc('#fff3c4'))
    rrect(ctx, x - 136 * s, g - 60 * s, 10, 14, 4, hexc('#e0303a'))
    if wiper:
        ang = -0.4 - 0.9 * abs(math.sin(t * 3.2))
        bx, by = x + 50 * s, g - 77 * s
        line(ctx, [(bx, by), (bx + math.cos(ang) * 44, by + math.sin(ang) * 44)], 3, hexc('#20242e'))
    if snow > 0:
        ctx.new_path(); ctx.move_to(x - 96 * s, g - 115 * s - 2); ctx.curve_to(x - 60 * s, g - 128 * s, x + 0 * s, g - 126 * s, x + 30 * s, g - 113 * s - 2)
        ctx.close_path(); setc(ctx, hexc('#f4f8ff'), snow); ctx.fill()
        rrect(ctx, x + 62 * s, g - 78 * s, 66 * s, 8, 4, hexc('#f4f8ff'), snow)
    return (x + 136 * s, g - 53 * s)

def beam(ctx, hp, tx, a, warm=0.0):
    """additive headlight cone from hp to a pool around ground x=tx"""
    if a <= 0: return
    col = mixc(hexc('#fff2c8'), hexc('#ffd27a'), warm)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(hp[0], 0, tx + 200, 0)
    gr.add_color_stop_rgba(0, col[0], col[1], col[2], 0.42 * a); gr.add_color_stop_rgba(1, col[0], col[1], col[2], 0.03 * a)
    ctx.new_path(); ctx.move_to(hp[0], hp[1] - 6); ctx.line_to(tx + 230, WALK - 330); ctx.line_to(tx + 260, ROADG + 30); ctx.line_to(hp[0], hp[1] + 8)
    ctx.close_path(); ctx.set_source(gr); ctx.fill()
    gr2 = cairo.RadialGradient(tx, WALK, 0, tx, WALK, 220); gr2.add_color_stop_rgba(0, col[0], col[1], col[2], 0.34 * a); gr2.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.save(); ctx.translate(0, WALK); ctx.scale(1, 0.32); ctx.translate(0, -WALK); ctx.set_source(gr2); ctx.paint(); ctx.restore()
    ctx.restore()
    glow(ctx, hp[0] + 4, hp[1], 46, col, 0.9 * a); circle(ctx, hp[0] + 2, hp[1], 9, hexc('#ffffff'), a)

# ------------------------------------------------------------------ street
def palette(t):
    if t < FLASH1:   # night
        return hexc('#05081a'), hexc('#141a3a'), hexc('#1a2036'), hexc('#2a3046'), hexc('#20242f')
    if t < FLASH2:   # 2012 warm afternoon
        return hexc('#f2c98a'), hexc('#fde6b8'), hexc('#c9905a'), hexc('#d8b48a'), hexc('#8a7058')
    k = sstep(FLASH2, FLASH2 + 2.5, t)   # race day dawn -> sunrise
    return (mixc(hexc('#2a3470'), hexc('#5d7cc6'), k), mixc(hexc('#e0856a'), hexc('#ffd59a'), k), hexc('#6a5a7a'), hexc('#9b8f9e'), hexc('#4a4652'))

def street(ctx, t, D):
    top, hor, bld, walk, road = palette(t)
    vgrad(ctx, -50, 1190, top, hor)
    N = night(t)
    if N > 0:
        rnd = random.Random(3)
        for i in range(60):
            circle(ctx, rnd.uniform(0, FW), rnd.uniform(620, 1050), rnd.uniform(1, 2.4), hexc('#ffffff'), 0.25 + 0.35 * abs(math.sin(t * 0.8 + i)))
        circle(ctx, 860, 760, 34, hexc('#f4f1e0'), 0.85); circle(ctx, 876, 750, 30, top, 1.0)
    elif t > FLASH2:
        k = sstep(FLASH2, FLASH2 + 3.0, t)
        warmglow(ctx, 880, 1150, 520, 0.4 * k, (1.0, 0.7, 0.4)); circle(ctx, 880, 1180 - 120 * k, 62, hexc('#ffe7b0'), 0.9)
    else:
        warmglow(ctx, 300, 760, 600, 0.35, (1.0, 0.8, 0.5))
    # far buildings (parallax 0.25)
    off = D * 0.25
    for k in range(-2, 60):
        x = k * 130 - off
        if x < -200 or x > 1260: continue
        r2 = random.Random(k * 17 + 3)
        h = r2.uniform(150, 330); w = r2.uniform(100, 128)
        col = mixc(bld, hexc('#000000'), r2.random() * 0.25)
        rect(ctx, x, 1180 - h, w, h + 10, col)
        for wy in range(int(1180 - h + 22), 1160, 36):
            for wx in range(int(x + 14), int(x + w - 14), 28):
                if r2.random() < (0.10 if N > 0 else 0.0): rect(ctx, wx, wy, 11, 15, hexc('#ffd88a'), 0.7)
                elif N == 0 and r2.random() < 0.3: rect(ctx, wx, wy, 11, 15, hexc('#ffffff'), 0.18)
    # houses / fences / trees (parallax 0.7)
    off2 = D * 0.7
    for k in range(-2, 80):
        x = k * 230 - off2
        if x < -260 or x > 1340: continue
        r2 = random.Random(k * 7 + 1)
        if k % 2 == 0:   # small house
            hc = mixc(bld, hexc('#ffffff'), 0.08 + 0.1 * r2.random())
            rect(ctx, x, 1150, 170, 140, hc)
            ctx.new_path(); ctx.move_to(x - 14, 1152); ctx.line_to(x + 85, 1082); ctx.line_to(x + 184, 1152); ctx.close_path(); setc(ctx, mixc(hc, hexc('#000000'), 0.3)); ctx.fill()
            lit = (N > 0 and r2.random() < 0.25)
            rect(ctx, x + 24, 1182, 40, 40, hexc('#ffd88a') if lit else mixc(hc, hexc('#000000'), 0.4), 0.9)
            rect(ctx, x + 104, 1200, 40, 90, mixc(hc, hexc('#000000'), 0.45))
        else:            # tree
            tc = hexc('#1a2a22') if N > 0 else (hexc('#5d8a3a') if t < FLASH2 else hexc('#4a6a4a'))
            sea = season(t)
            if sea and sea[2] == 'leaves': tc = hexc('#7a3a1a') if N > 0 else tc
            if sea and sea[2] == 'snow': tc = hexc('#2a3040')
            rect(ctx, x + 80, 1160, 16, 130, mixc(tc, hexc('#000000'), 0.4))
            for (dx, dy, rr) in [(88, 1130, 62), (50, 1160, 44), (126, 1160, 44)]: circle(ctx, x + dx, dy, rr, tc)
            if sea and sea[2] == 'snow':
                for (dx, dy, rr) in [(88, 1100, 40), (50, 1140, 26), (126, 1140, 26)]: circle(ctx, x + dx, dy - 10, rr * 0.8, hexc('#dfe7f5'), 0.6)
    rect(ctx, -10, 1288, FW + 20, 6, mixc(walk, hexc('#000000'), 0.3))   # back edge of sidewalk
    # sidewalk + curb + road
    rect(ctx, -10, 1290, FW + 20, 60, walk)
    for k in range(-1, 30):
        x = k * 120 - (D % 120)
        rect(ctx, x, 1290, 3, 60, mixc(walk, hexc('#000000'), 0.25))
    rect(ctx, -10, 1348, FW + 20, 16, mixc(walk, hexc('#ffffff'), 0.15))
    vgrad(ctx, 1364, 1930, road, mixc(road, hexc('#000000'), 0.4), -10, FW + 10)
    for k in range(-1, 12):
        x = k * 260 - (D % 260)
        rect(ctx, x, 1560, 130, 12, hexc('#e8d27a'), 0.5 if N == 0 else 0.25)
    # street lamps (parallax 1.0)
    for k in range(-1, 40):
        x = k * 520 + 260 - (D % 520) if True else 0
        lx = k * 520 + 260 - D % 520
    for k in range(-1, 4):
        lx = k * 520 + 260 - (D % 520)
        line(ctx, [(lx, 1350), (lx, 900), (lx + 50, 880)], 8, hexc('#14161c'))
        on = N > 0 and (int((D + 260) // 520) + k) % 3 == 0
        rrect(ctx, lx + 34, 874, 40, 16, 6, hexc('#2a2d36'))
        if on: glow(ctx, lx + 54, 895, 140, hexc('#ffd27a'), 0.25); circle(ctx, lx + 54, 892, 8, hexc('#ffe7b0'))
    sea = season(t)
    if sea and sea[2] == 'snow':
        rect(ctx, -10, 1284, FW + 20, 12, hexc('#eef3ff'), 0.85); rect(ctx, -10, 1346, FW + 20, 8, hexc('#eef3ff'), 0.7)
    if sea and sea[2] == 'leaves':
        rnd = random.Random(9)
        for i in range(40):
            x = (rnd.uniform(0, 3000) - D) % 1200 - 60
            circle(ctx, x, 1300 + rnd.uniform(0, 50), rnd.uniform(5, 9), hexc(rnd.choice(['#c8642a', '#e09a3a', '#a8402a'])), 0.8)
    if sea and sea[2] == 'rain':
        rnd = random.Random(5)
        for i in range(8):
            x = (rnd.uniform(0, 3000) - D) % 1200 - 60
            ctx.new_path(); ctx.save(); ctx.translate(x, 1322); ctx.scale(70, 8); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6a7fb0'), 0.35); ctx.fill()

def weather(ctx, t):
    sea = season(t)
    if not sea: return
    a0, nm, kind = sea
    a = sstep(a0, a0 + 0.25, t)
    rnd = random.Random(int(a0 * 10))
    if kind == 'rain':
        for i in range(150):
            x = (rnd.uniform(0, FW + 200) - t * 260) % (FW + 200) - 100; y = (rnd.uniform(0, 1500) + t * 1500 * rnd.uniform(0.8, 1.2)) % 1500 + 560
            line(ctx, [(x, y), (x - 8, y + 34)], 2, hexc('#aac4ff'), 0.45 * a)
    elif kind == 'leaves':
        for i in range(26):
            x = (rnd.uniform(0, FW + 200) - t * 220 * rnd.uniform(0.7, 1.3)) % (FW + 200) - 100; y = (rnd.uniform(0, 800) + t * 160) % 800 + 640
            ctx.save(); ctx.translate(x, y + 20 * math.sin(t * 3 + i)); ctx.rotate(t * 3 + i); ctx.scale(1, 0.55)
            circle(ctx, 0, 0, 9, hexc(rnd.choice(['#c8642a', '#e09a3a', '#a8402a'])), 0.9 * a); ctx.restore()
    else:
        for i in range(140):
            x = (rnd.uniform(0, FW + 200) - t * 90 + 12 * math.sin(t * 2 + i)) % (FW + 200) - 100; y = (rnd.uniform(0, 1500) + t * 170 * rnd.uniform(0.7, 1.3)) % 1500 + 560
            circle(ctx, x, y, rnd.uniform(2, 4.5), hexc('#ffffff'), 0.85 * a)

# ------------------------------------------------------------------ people
def runner(t, x):
    d = dict(x=x, ground=WALK, u=RU, f=1, coat=RUNC, skirt=False, buttons=(0, 0), hair=('pony', hexc('#5a3420')), mouth='flat', brow='flat')
    ph = t * 9.0
    moving = (t < STOPT) or (TURN + 0.3 < t < HUG - 0.05)
    if t < FLASH1:
        d['pose'] = run_pose(ph); d['ground'] = WALK - abs(math.sin(ph)) * 8
        d['mouth'] = 'o' if int(t * 3) % 2 else 'flat'
        if 3.3 < t < 5.9: d['mouth'] = 'smile'; d['brow'] = 'up'
    elif t < STOPT + 0.6:
        d['pose'] = run_pose(ph * 1.1); d['ground'] = WALK - abs(math.sin(ph * 1.1)) * 9; d['mouth'] = 'o'; d['brow'] = 'flat'
    elif t < TURN:
        d['pose'] = lerp_pose(run_pose(ph), dict(STAND, lean=0.25, head=0.25), sstep(STOPT, STOPT + 0.6, t)); d['mouth'] = 'o'
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))   # hands on knees-ish
    elif t < HUG - 0.05:
        d['f'] = -1; d['brow'] = 'up'; d['mouth'] = 'o'
        if t < TURN + 0.35: d['pose'] = dict(STAND, lean=-0.05, head=-0.1)
        else: d['pose'] = run_pose(ph * 0.9); d['ground'] = WALK - abs(math.sin(ph * 0.9)) * 6
    else:
        d['f'] = -1; d['pose'] = dict(STAND, lean=0.12, head=0.05); d['mouth'] = 'smile'; d['brow'] = 'up'; d['eyes_closed'] = t < MEDAL - 0.1
        if t < MEDAL:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.15 * sk['u'], sk['sh'][1] - 0.25 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] - 1.05 * sk['u'], sk['sh'][1] - 0.05 * sk['u']))
        elif t < MEDAL + 0.9:
            k = (t - MEDAL) / 0.9
            d['fa_t'] = (lambda sk: (sk['sh'][0] - (0.5 + 0.6 * k) * sk['u'], sk['sh'][1] - (0.5 - 0.3 * k) * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] - (0.4 + 0.6 * k) * sk['u'], sk['sh'][1] - (0.45 - 0.3 * k) * sk['u']))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.1 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    return alive(d, t, 1.0)

def headband(ctx, sk):
    hx, hy = sk['head']; hr = sk['hr']
    ctx.save(); ctx.new_path(); ctx.arc(hx, hy, hr * 1.02, 0, 6.3); ctx.clip()
    rect(ctx, hx - hr * 1.2, hy - hr * 0.55, hr * 2.4, hr * 0.24, hexc('#ffffff'), 0.9); ctx.restore()

def medal_at(ctx, sk, a=1.0, sc=1.0):
    sh, hip = sk['sh'], sk['hip']
    p = lerp2(sh, hip, 0.32); p = (p[0] + sk['f'] * 0.12 * sk['u'], p[1])
    line(ctx, [(sh[0] - 0.14 * sk['u'], sh[1] - 0.06 * sk['u']), p, (sh[0] + 0.16 * sk['u'], sh[1] - 0.06 * sk['u'])], 4 * sc, hexc('#2f6fd6'), a)
    circle(ctx, p[0], p[1] + 8 * sc, 13 * sc, hexc('#ffcf4a'), a); circle(ctx, p[0], p[1] + 8 * sc, 7 * sc, hexc('#e0a020'), a)
    glow(ctx, p[0], p[1] + 8 * sc, 34 * sc, hexc('#ffe7a0'), 0.5 * a)

def dad_race(ctx, t, x):
    d = dict(x=x, ground=WALK, u=DU, f=1, coat=DADC, skirt=False, buttons=(0, 0), hair=('short', hexc('#9aa0aa')), mouth='smile', brow='up', pose=dict(STAND))
    sign_up = t < HUG - 0.6
    if sign_up:
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.3 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        if t > TURN + 0.2:
            w = math.sin((t - TURN) * 11)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.05 * sk['u'], sk['sh'][1] - (0.35 + 0.2 * w) * sk['u']))
        d['mouth'] = 'smile' if t < TURN else 'o'
    else:
        d['pose'] = dict(STAND, lean=0.08, head=-0.05)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.05 * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
        d['eyes_closed'] = t > HUG + 0.3 and t < MEDAL
    sk = draw_figure(ctx, alive(d, t, 4.0))
    if sign_up:
        hb = sk['hand_b']
        top = sk['sh'][1] - 1.75 * sk['u']
        line(ctx, [(hb[0], hb[1] + 18), (hb[0], top)], 7, hexc('#8a6a3a'))
        circle(ctx, hb[0], hb[1], 0.14 * sk['u'], hexc('#30354a'))
        cx = hb[0] + 30; cy = top - 42
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.04 + 0.03 * math.sin(t * 2))
        rrect(ctx, -130, -78, 260, 118, 8, hexc('#f4ead2'))
        ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        for i, (s, col) in enumerate([("STILL", '#c23b4b'), ("BEHIND YOU", '#1f2a5a')]):
            ctx.set_font_size(40 if i == 0 else 36); ex = ctx.text_extents(s)
            setc(ctx, hexc(col)); ctx.move_to(-ex[2] / 2 - ex[0], -30 + i * 50); ctx.show_text(s)
        heart(ctx, 104, -48, 14, hexc('#e0476a'))
        ctx.restore()
    return sk

def flashback(ctx, t, D):
    """2012: little girl on a wobbly bike, young dad running behind with his arms out"""
    k = t - FLASH1
    let_go = 2.2
    gx = 690 + 20 * math.sin(k * 2.3)
    wob = 0.06 * math.sin(k * 7.0) * (1 - 0.6 * sstep(let_go, let_go + 1.2, k))
    dx = 490 + (28 if k < let_go else 28 - 70 * sstep(let_go, let_go + 1.4, k))
    # dad
    ph = t * 7.5
    d = dict(x=dx, ground=WALK, u=DU, f=1, coat=DADC, skirt=False, buttons=(0, 0), hair=('short', hexc('#3a2418')), mouth='smile', brow='up',
             pose=walk_pose(ph, amp=1.1, lean=0.18))
    d['ground'] = WALK - abs(math.sin(ph)) * 5
    if k < let_go:
        d['fa_t'] = (lambda sk: (gx - 36, WALK - 112)); d['ba_t'] = (lambda sk: (gx - 44, WALK - 106))
    else:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.25 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 1.15 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        d['mouth'] = 'o' if k < let_go + 1.0 else 'smile'
    draw_figure(ctx, alive(d, t, 5.0))
    # bike + girl
    ctx.save(); ctx.translate(gx, WALK); ctx.rotate(wob); ctx.translate(-gx, -WALK)
    x, y = gx, WALK; rot = D * 0.03
    for wx in (-46, 46):
        ctx.new_path(); ctx.arc(x + wx, y - 30, 28, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#14161f')); ctx.stroke()
        for j in range(3):
            a = rot + j * 2.094; line(ctx, [(x + wx, y - 30), (x + wx + 24 * math.cos(a), y - 30 + 24 * math.sin(a))], 2, hexc('#9aa3b5'))
    # training-free little bike: frame
    line(ctx, [(x - 46, y - 30), (x - 8, y - 74), (x + 28, y - 74), (x + 46, y - 30), (x, y - 30), (x - 8, y - 74)], 5, hexc('#ff8a3d'))
    line(ctx, [(x + 28, y - 74), (x + 34, y - 92)], 4, hexc('#14161f')); line(ctx, [(x + 24, y - 94), (x + 44, y - 90)], 5, hexc('#14161f'))
    rrect(ctx, x - 22, y - 84, 26, 9, 4, hexc('#14161f'))
    # streamers on the handlebar
    for j in range(3):
        line(ctx, [(x + 44, y - 90), (x + 44 - 22 - 4 * j, y - 86 + 5 * j + 3 * math.sin(t * 12 + j))], 2.5, hexc(['#ff6b8b', '#ffd27a', '#6fc3ff'][j]))
    pp = t * 6
    g = dict(x=0, ground=0, u=32, f=1, coat=RUNC, skirt=False, buttons=(0, 0), hair=('pony', hexc('#5a3420')), headr=1.12,
             mouth='o' if k < let_go + 0.6 else 'smile', brow='up',
             pose=dict(lean=0.18, head=-0.05, bl=(1.0 + 0.45 * math.sin(pp), 1.3 + 0.4 * math.cos(pp)), fl=(1.0 + 0.45 * math.sin(pp + math.pi), 1.3 + 0.4 * math.cos(pp + math.pi)),
                       ba=(1.4, 0.2), fa=(1.4, 0.2)))
    g['hip'] = (x - 10, y - 92)
    g['fa_t'] = (x + 34, y - 92); g['ba_t'] = (x + 30, y - 90)
    gsk = draw_figure(ctx, alive(g, t, 6.0))
    # helmet
    hx, hy = gsk['head']; hr = gsk['hr']
    ctx.new_path(); ctx.arc(hx - 2, hy - 2, hr * 1.12, math.pi, 2 * math.pi); ctx.close_path(); setc(ctx, hexc('#6fc3ff')); ctx.fill()
    ctx.restore()
    return k, let_go

def spectators(ctx, t):
    if t < FLASH2: return
    D = S(t)
    rnd = random.Random(21)
    for i in range(5):
        wx = SEND + 700 + i * 62 + rnd.uniform(-10, 10)
        x = wx - D
        if x < -60 or x > 1140: continue
        col = mixc(hexc(rnd.choice(['#c86a5a', '#5a8ac8', '#6aa86a', '#c8a85a', '#8a6ac8'])), hexc('#6a6a80'), 0.45)
        d = dict(x=x, ground=1290, u=36, f=-1 if i % 2 else 1, coat=col, skirt=bool(i % 3 == 0), buttons=(0, 0), hair=('short', hexc('#3a2a24')),
                 mouth='smile', brow='up', pose=dict(STAND), alpha=0.6)
        if t > STOPT - 0.6 and i % 2 == 0:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
        draw_figure(ctx, alive(d, t, i))

def arch(ctx, t):
    if t < FLASH2: return
    x = ARCHW - S(t)
    if x < -300 or x > 1400: return
    for s in (-1, 1): rect(ctx, x + s * 230 - 12, 860, 24, WALK - 860, hexc('#e8e8ee'))
    rrect(ctx, x - 250, 840, 500, 92, 14, hexc('#c23b4b'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(66)
    ex = ctx.text_extents("FINISH"); ctx.move_to(x - ex[2] / 2 - ex[0], 912); ctx.text_path("FINISH"); setc(ctx, hexc('#ffffff')); ctx.fill()
    for j in range(5):
        bx = x - 240 + j * 120; by = 830 + 6 * math.sin(t * 2 + j)
        line(ctx, [(bx, by + 30), (bx + 4, by + 70)], 1.5, hexc('#ffffff'), 0.7)
        circle(ctx, bx, by, 22, hexc(['#ffd27a', '#6fc3ff', '#ff8aa2', '#8fe0a0', '#ffd27a'][j]))
    for j in range(12): rect(ctx, x - 230 + j * 40, WALK - 4, 20, 8, hexc('#ffffff') if j % 2 == 0 else hexc('#14161f'))

# ------------------------------------------------------------------ frame
def frame(ctx, t, cache):
    D = S(t)
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    ctx.save(); ctx.translate(540, 1180); ctx.scale(Z, Z); ctx.translate(-540, -1180)
    street(ctx, t, D)
    N = night(t)
    sea = season(t)
    hp = None
    if t < FLASH1:
        rsk = draw_figure(ctx, runner(t, RX)); headband(ctx, rsk)
        bob = 1.5 * math.sin(t * 9)
        hp = car(ctx, t, CARX, ROADG + bob * 0.3, D * 0.05, True, snow=(1.0 if sea and sea[2] == 'snow' else 0.0), wiper=bool(sea and sea[2] in ('rain', 'snow')))
        # darkness
        rect(ctx, 0, 0, FW, FH, hexc('#020414'), 0.55 * N)
        blink = 1.0
        for b0 in (5.15, 5.55):
            blink *= 1 - 0.85 * sstep(b0, b0 + 0.05, t) * (1 - sstep(b0 + 0.18, b0 + 0.23, t))
        beam(ctx, hp, RX, blink)
        if 3.4 < t < 6.2:
            a = sstep(3.4, 3.6, t) * (1 - sstep(6.0, 6.2, t))
            bubble(ctx, rsk['head'][0] + 30, rsk['head'][1] - 40, ["Dad, go back", "to bed!"], a, fs=40)
        if 0.4 < t < 6.7:
            label(ctx, "5:00 AM", 540, 760, 54, '#ffe7b0', sstep(0.4, 0.7, t) * (1 - sstep(6.4, 6.7, t)), bg='#151a30')
        if sea:
            a0, nm, kind = sea
            label(ctx, nm, 540, 760, 54, {'rain': '#bcd4ff', 'leaves': '#ffc58a', 'snow': '#ffffff'}[kind], sstep(a0, a0 + 0.25, t) * (1 - sstep(a0 + 1.8, a0 + 2.05, t) if a0 < 11 else 1 - sstep(12.8, 13.1, t)))
        weather(ctx, t)
    elif t < FLASH2:
        k, let_go = flashback(ctx, t, D)
        # warm memory tint
        ctx.save(); ctx.set_operator(cairo.OPERATOR_SOFT_LIGHT); rect(ctx, 0, 0, FW, FH, hexc('#ffb060'), 0.35); ctx.restore()
        label(ctx, "2012", 540, 760, 58, '#5a3a1a', sstep(FLASH1 + 0.3, FLASH1 + 0.6, t) * (1 - sstep(FLASH2 - 0.4, FLASH2 - 0.1, t)), bg='#ffe7b0')
        if let_go + 0.2 < k < let_go + 1.9:
            a = sstep(let_go + 0.2, let_go + 0.35, k) * (1 - sstep(let_go + 1.7, let_go + 1.9, k))
            bubble(ctx, 560, WALK - 300, ["I'm right", "behind you!"], a, fs=40)
    else:
        spectators(ctx, t)
        arch(ctx, t)
        px = PARKW - D; dxp = DADW - D
        dsk = dad_race(ctx, t, dxp)
        hx = her_x(t)
        rsk = draw_figure(ctx, runner(t, hx)); headband(ctx, rsk)
        crossed = t > STOPT - 0.35
        if crossed and t < MEDAL: medal_at(ctx, rsk, sstep(STOPT - 0.35, STOPT - 0.1, t))
        if t >= MEDAL:
            q = clamp((t - MEDAL) / 0.9)
            if q < 1:
                a_ = lerp2(rsk['sh'], dsk['sh'], eio(q))
                circle(ctx, a_[0], a_[1] + 30, 13, hexc('#ffcf4a')); glow(ctx, a_[0], a_[1] + 30, 34, hexc('#ffe7a0'), 0.5)
            else:
                medal_at(ctx, dsk, 1.0)
        if t > HUG + 0.5:
            tear_drops(ctx, dsk, t - HUG - 0.5, rate=1.3)
        hp = car(ctx, t, px, ROADG, (PARKW - D) * 0.0 + D * 0.0, False)
        flash = 0.45
        for b0 in (TURN + 0.5, TURN + 0.9):
            flash += 0.55 * sstep(b0, b0 + 0.05, t) * (1 - sstep(b0 + 0.18, b0 + 0.24, t))
        glow(ctx, hp[0] + 4, hp[1], 70, hexc('#fff2c8'), flash); circle(ctx, hp[0] + 2, hp[1], 9, hexc('#ffffff'), 1.0)
        if t > HUG + 0.3:
            for j in range(5):
                ph = ((t - HUG) * 0.4 + j / 5) % 1
                heart(ctx, 500 + 60 * math.sin(j * 2 + ph * 4), WALK - 260 - ph * 260, 14, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(HUG + 0.3, HUG + 0.8, t))
        if TURN + 0.2 < t < HUG - 0.2:
            a = sstep(TURN + 0.2, TURN + 0.35, t) * (1 - sstep(HUG - 0.4, HUG - 0.2, t))
            bubble(ctx, rsk['head'][0] - 20, rsk['head'][1] - 40, ["DAD?!"], a, fs=44)
    ctx.restore()
    # transition flashes (warm white, never black)
    for (tf, col) in ((FLASH1, (1.0, 0.93, 0.8)), (FLASH2, (1.0, 0.97, 0.9))):
        if abs(t - tf) < 0.22:
            a = 1 - abs(t - tf) / 0.22
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(col[0], col[1], col[2], 0.55 * a); ctx.fill()
    # caption band
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.06, 0.85); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.06, 0.55); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.06, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    a1 = sstep(0.0, 0.25, t) * (1 - sstep(6.5, 6.8, t)); a2 = sstep(1.4, 1.8, t) * (1 - sstep(6.5, 6.8, t))
    fit(ctx, "SHE RAN EVERY DAY AT 5 AM...", 330, 66, hexc('#ffffff'), max(a1, 1.0 if t < 0.2 else 0))
    fit(ctx, "...BUT SHE WAS NEVER ALONE.", 420, 66, hexc('#ffd27a'), a2)
    a1 = sstep(7.0, 7.4, t) * (1 - sstep(12.9, 13.1, t)); a2 = sstep(8.0, 8.4, t) * (1 - sstep(12.9, 13.1, t))
    fit(ctx, "RAIN. LEAVES. SNOW.", 330, 66, hexc('#ffffff'), a1)
    fit(ctx, "THE HEADLIGHTS NEVER MISSED ONE.", 420, 66, hexc('#ffd27a'), a2)
    a1 = sstep(13.4, 13.8, t) * (1 - sstep(17.1, 17.4, t)); a2 = sstep(14.6, 15.0, t) * (1 - sstep(17.1, 17.4, t))
    fit(ctx, "HE'D DONE THIS BEFORE.", 330, 66, hexc('#ffffff'), a1)
    fit(ctx, "ALWAYS ONE STEP BEHIND HER.", 420, 66, hexc('#ffd27a'), a2)
    a1 = sstep(17.7, 18.1, t) * (1 - sstep(20.6, 20.9, t)); a2 = sstep(18.6, 19.0, t) * (1 - sstep(20.6, 20.9, t))
    fit(ctx, "RACE DAY.", 330, 66, hexc('#ffffff'), a1)
    fit(ctx, "SHE NEVER LOOKED BACK...", 420, 66, hexc('#ffd27a'), a2)
    a1 = sstep(21.0, 21.4, t) * (1 - sstep(24.7, 25.0, t)); a2 = sstep(22.4, 22.8, t) * (1 - sstep(24.7, 25.0, t))
    fit(ctx, "...UNTIL THE FINISH LINE.", 330, 66, hexc('#ffffff'), a1)
    fit(ctx, "HE WAS STILL THERE.", 420, 66, hexc('#ffd27a'), a2)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "SOME PEOPLE ARE", "YOUR LIGHT", "IN THE DARK.", "Tag the one who always had your back.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
