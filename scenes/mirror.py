from kit import *

# THE MIRROR IN HIS CAB – Christmas Eve, last ride. A blind passenger sits in grey while the city glows.
# He quietly asks if he is hard to look at. The driver looks in the rear-view mirror: there, the man is in
# full colour. He tells him what he sees, stops the meter and shares his cocoa – the grey drains off him.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'mc', 15.0)
ROAD = 1500            # wheels touch here
SILL = 1205            # window bottom / door line
ROOF = 948
U = 90
PX = 450               # passenger hip x
DX = 720               # driver hip x
HIPY = 1245
MIR = (905, 992)       # rear-view mirror
ASK1, ASK2 = 8.6, 10.8
MIR0, MIR1 = 13.0, 17.4        # mirror close-up shot
TELL1, TELL2 = 17.8, 19.7
METER = 21.25
TURN = 21.9
HAND0, HAND1 = 22.2, 23.0
LAUGH = 23.2
COL0, COL1 = 18.0, 24.0        # passenger colour returns
THESIS_T = 25.2
TAXI = hexc('#f2b632'); TAXI_D = hexc('#c98d1a')
DRVC = hexc('#2f6f9a'); PASC = hexc('#b2452f'); SCARF = hexc('#e8c547')
GREYC = hexc('#8a8f9c')

# ------------------------------------------------------------------ motion
_TS = np.arange(0, TOTAL + 0.05, 1 / 60.0)
def _v(t):
    if t < 20.6: return 250.0
    if t < 21.4: return 250.0 * (1 - eio((t - 20.6) / 0.8))
    if t < 25.6: return 0.0
    return 250.0 * eio((t - 25.6) / 1.6)
_S = np.concatenate([[0], np.cumsum([_v(x) / 60.0 for x in _TS[:-1]])])
def D(t): return float(np.interp(t, _TS, _S))
def moving(t): return _v(t) / 250.0

def colour(t):
    """0 = grey, 1 = full colour (passenger)"""
    return sstep(COL0, COL1, t)

def fit(ctx, s, y, size, col, a):
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, FW / 2, y, size * min(1.0, 980 / max(1, w)), col, a)

# ------------------------------------------------------------------ city
def city(ctx, t):
    vgrad(ctx, -600, 1450, hexc('#060818'), hexc('#1b1f45'), -800, 1900)
    rnd = random.Random(2)
    for i in range(70):   # stars
        x = rnd.uniform(-400, 1500); y = rnd.uniform(-300, 700)
        circle(ctx, x, y, rnd.uniform(1, 2.4), hexc('#dfe6ff'), 0.3 + 0.3 * math.sin(t * 2 + i))
    circle(ctx, 930, 770, 40, hexc('#f4f0dc'), 0.9); glow(ctx, 930, 770, 150, hexc('#f4f0dc'), 0.18)
    d = D(t)
    for layer, (par, base, hmin, hmax, colb, wl) in enumerate([(0.18, 1440, 320, 620, '#151935', 0.35), (0.45, 1440, 220, 520, '#20264a', 0.75)]):
        period = 2400; off = (d * par) % period
        rb = random.Random(10 + layer)
        x = -400
        blds = []
        while x < period:
            w = rb.uniform(120, 220); h = rb.uniform(hmin, hmax); blds.append((x, w, h, rb.random())); x += w + rb.uniform(6, 30)
        for rep in (0, 1):
            for (bx, w, h, r) in blds:
                X = bx - off + rep * period
                if X > 1500 or X + w < -400: continue
                rect(ctx, X, base - h, w, h, hexc(colb))
                rw = random.Random(int(bx * 7) + layer)
                for wy in range(int(base - h + 26), base - 40, 46):
                    for wx in range(int(X + 16), int(X + w - 24), 38):
                        if rw.random() < 0.55:
                            c = rw.choice(['#ffd27a', '#ffb35c', '#fff1c4', '#ff8a7a'])
                            rect(ctx, wx, wy, 18, 24, hexc(c), wl * (0.6 + 0.4 * rw.random()))
                if layer == 1 and r < 0.5:   # string of holiday lights on the roof edge
                    for k in range(int(w // 22)):
                        cc = ['#ff4d5a', '#4dd27a', '#ffd23a', '#5aa8ff'][k % 4]
                        lx = X + 10 + k * 22; ly = base - h + 8 + 6 * math.sin(k * 0.9)
                        circle(ctx, lx, ly, 4.5, hexc(cc), 0.95); glow(ctx, lx, ly, 16, hexc(cc), 0.35 + 0.2 * math.sin(t * 4 + k))
    # sidewalk + street lamps + trees behind the car (parallax 1)
    rect(ctx, -400, 1440, 1900, 30, hexc('#2c3150'))
    rect(ctx, -400, 1436, 1900, 6, hexc('#e9eef8'), 0.8)
    period = 900; off = d % period
    for rep in range(-1, 3):
        X = 300 + rep * period - off
        line(ctx, [(X, 1440), (X, 1060)], 9, hexc('#3a4060'))
        line(ctx, [(X, 1064), (X + 44, 1050)], 7, hexc('#3a4060'))
        circle(ctx, X + 46, 1058, 13, hexc('#fff1c4')); glow(ctx, X + 46, 1060, 150, hexc('#ffd27a'), 0.32)
        tx = X + 450   # small decorated tree on the sidewalk
        ctx.new_path(); ctx.move_to(tx, 1210); ctx.line_to(tx - 70, 1430); ctx.line_to(tx + 70, 1430); ctx.close_path(); setc(ctx, hexc('#1f5a3c')); ctx.fill()
        for k in range(9):
            a_ = k * 1.3; bx_ = tx + math.sin(a_) * (12 + k * 6); by_ = 1240 + k * 21
            cc = ['#ff4d5a', '#ffd23a', '#5aa8ff'][k % 3]
            circle(ctx, bx_, by_, 5, hexc(cc)); glow(ctx, bx_, by_, 18, hexc(cc), 0.4 + 0.3 * math.sin(t * 3 + k))
        star(ctx, tx, 1206, 16, hexc('#ffe27a'))

def road(ctx, t):
    vgrad(ctx, 1470, 1940, hexc('#1a1d2e'), hexc('#0c0e18'), -400, 1500)
    d = D(t)
    off = d % 260
    for k in range(-1, 8):
        X = k * 260 - off
        rrect(ctx, X, 1650, 130, 12, 6, hexc('#e8d27a'), 0.55)
    # wet reflections of the city lights
    rnd = random.Random(8); off2 = (d * 0.45) % 1600
    for i in range(30):
        x = rnd.uniform(0, 1600) - off2
        x = x if x > -100 else x + 1600
        c = rnd.choice(['#ffd27a', '#ff8a7a', '#5aa8ff', '#4dd27a'])
        rrect(ctx, x, 1700 + rnd.uniform(0, 160), 8, rnd.uniform(40, 110), 4, hexc(c), 0.13)
    rect(ctx, -400, 1880, 1900, 60, hexc('#e9eef8'), 0.75)   # snowy curb in front

def snow(ctx, t, a=1.0):
    rnd = random.Random(5)
    for i in range(90):
        x0 = rnd.uniform(-100, 1180); sp = rnd.uniform(60, 140); ph = rnd.uniform(0, 2000)
        y = (ph + t * sp) % 2100 - 100
        x = x0 + 18 * math.sin(t * 1.3 + i) - (D(t) * 0.25 * rnd.uniform(0.6, 1.2)) % 1280
        x = x % 1280 - 100
        circle(ctx, x, y, rnd.uniform(2, 5), hexc('#ffffff'), a * rnd.uniform(0.35, 0.8))

# ------------------------------------------------------------------ taxi
def body_path(ctx):
    ctx.move_to(40, 1420); ctx.line_to(40, 1250); ctx.curve_to(40, 1210, 70, 1196, 110, 1190)
    ctx.line_to(205, ROOF + 6); ctx.curve_to(215, ROOF - 10, 240, ROOF - 14, 270, ROOF - 14)
    ctx.line_to(830, ROOF - 14); ctx.curve_to(860, ROOF - 14, 875, ROOF - 6, 890, ROOF + 8)
    ctx.line_to(1000, 1180); ctx.curve_to(1040, 1188, 1050, 1215, 1050, 1250); ctx.line_to(1050, 1420); ctx.close_path()

def win_path(ctx):
    # rear window
    ctx.move_to(150, SILL); ctx.line_to(232, ROOF + 18); ctx.line_to(598, ROOF + 18); ctx.line_to(598, SILL); ctx.close_path()
    # front window + windshield
    ctx.move_to(624, SILL); ctx.line_to(624, ROOF + 18); ctx.line_to(850, ROOF + 18); ctx.line_to(968, SILL); ctx.close_path()

def taxi_back(ctx, t):
    # interior seen through the glass (far side of the cab)
    ctx.save(); ctx.new_path(); win_path(ctx); ctx.clip()
    rect(ctx, 100, ROOF, 950, 300, hexc('#0b0d1a'), 0.22)
    warm = colour(t)
    warmglow(ctx, 585, 1110, 380, 0.06 + 0.16 * warm)
    ctx.restore()
    # seat backs (behind the people)
    rrect(ctx, PX - 112, 1085, 58, 160, 26, hexc('#4a3a32'))
    rrect(ctx, DX - 108, 1070, 54, 175, 24, hexc('#4a3a32'))
    rrect(ctx, DX - 106, 1040, 46, 34, 12, hexc('#5a483e'))     # headrest
    # steering wheel + dashboard
    line(ctx, [(850, 1190), (884, 1088)], 14, hexc('#20232e'))
    rrect(ctx, 880, 1168, 120, 40, 10, hexc('#2a2d3a'))

def meter(ctx, t):
    x, y = 634, 1160
    rrect(ctx, x - 6, y - 4, 90, 40, 8, hexc('#14161f'))
    off = t > METER
    fare = 14.20 + 0.10 * int(min(t, METER) * 1.6)
    s = '$0.00' if off else '$%.2f' % fare
    ctx.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(21)
    col = hexc('#5dff8a') if off else hexc('#ff5a4a')
    ctx.move_to(x + 1, y + 25); ctx.text_path(s); setc(ctx, col); ctx.fill()
    glow(ctx, x + 39, y + 16, 60, col, 0.25 + (0.35 * (1 - sstep(METER, METER + 1.2, t)) if off else 0))
    if off: burst(ctx, x + 39, y + 16, clamp((t - METER) / 0.8), 1.0)

def taxi_front(ctx, t):
    ctx.new_path(); body_path(ctx); win_path(ctx)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); setc(ctx, TAXI); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    # glass sheen
    ctx.save(); ctx.new_path(); win_path(ctx); ctx.clip()
    rect(ctx, 100, ROOF, 950, 300, hexc('#bfe0ff'), 0.08)
    for k, x0 in enumerate((260, 700)):
        ctx.new_path(); ctx.move_to(x0, ROOF + 18); ctx.line_to(x0 + 60, ROOF + 18); ctx.line_to(x0 - 30, SILL); ctx.line_to(x0 - 90, SILL); ctx.close_path()
        setc(ctx, hexc('#ffffff'), 0.05); ctx.fill()
    ctx.restore()
    # checker stripe, door lines, handles
    for k in range(24):
        for r in range(2):
            if (k + r) % 2 == 0: rect(ctx, 48 + k * 41.6, 1262 + r * 18, 41.6, 18, hexc('#1a1a1a'))
    line(ctx, [(611, SILL), (611, 1420)], 3, TAXI_D)
    line(ctx, [(160, SILL + 4), (160, 1420)], 3, TAXI_D, 0.6)
    line(ctx, [(980, 1200), (980, 1420)], 3, TAXI_D, 0.6)
    for hx in (520, 870): rrect(ctx, hx, 1226, 46, 10, 5, TAXI_D)
    rect(ctx, 40, 1395, 1010, 25, TAXI_D)
    # roof sign
    rrect(ctx, 470, ROOF - 54, 140, 42, 10, hexc('#fff4cf'))
    glow(ctx, 540, ROOF - 34, 110, hexc('#fff1c4'), 0.35)
    for k in range(6):
        for r in range(2):
            if (k + r) % 2 == 0: rect(ctx, 488 + k * 17.3, ROOF - 44 + r * 13, 17.3, 13, hexc('#2a2210'), 0.85)
    # lights
    rrect(ctx, 1036, 1230, 16, 26, 6, hexc('#fff3c4')); glow(ctx, 1052, 1243, 70, hexc('#fff3c4'), 0.5)
    rrect(ctx, 36, 1230, 14, 26, 6, hexc('#e0303a')); glow(ctx, 36, 1243, 50, hexc('#ff3b3b'), 0.35)
    # wheels
    rot = D(t) / 70.0
    for wx in (245, 850):
        circle(ctx, wx, 1428, 86, hexc('#0d0f16'))
        circle(ctx, wx, 1430, 68, hexc('#15171f')); circle(ctx, wx, 1430, 38, hexc('#9aa3b5'))
        for k in range(5):
            a = rot + k * 1.2566
            line(ctx, [(wx, 1430), (wx + math.cos(a) * 34, 1430 + math.sin(a) * 34)], 5, hexc('#5a6070'))
    # rear-view mirror
    mx, my = MIR
    line(ctx, [(mx, ROOF + 14), (mx, my - 10)], 5, hexc('#20232e'))
    rrect(ctx, mx - 40, my - 12, 80, 26, 9, hexc('#20232e'))
    rrect(ctx, mx - 34, my - 7, 68, 16, 6, hexc('#9fb6d8'))
    if MIR0 - 1.2 < t < MIR0 + 0.2 or t > COL0:
        glow(ctx, mx, my, 40, hexc('#ffd27a'), 0.5 * (sstep(MIR0 - 1.2, MIR0 - 0.4, t) if t < MIR0 + 0.3 else 0.5))

# ------------------------------------------------------------------ people
SIT = dict(lean=0.04, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.4, 0.5), fa=(0.6, 0.8))

def dark_glasses(ctx, sk, a=1.0):
    ex, ey = sk['eye']; hr = sk['hr']; f = sk['f']
    rrect(ctx, ex - hr * 0.26, ey - hr * 0.17, hr * 0.52, hr * 0.34, hr * 0.14, hexc('#14161c'), a)
    line(ctx, [(ex - f * hr * 0.26, ey - hr * 0.05), (ex - f * hr * 0.75, ey - hr * 0.12)], hr * 0.06, hexc('#14161c'), a)
    circle(ctx, ex + f * hr * 0.08, ey - hr * 0.06, hr * 0.05, hexc('#ffffff'), 0.5 * a)

def scarf_fn(c, ac=1.0):
    def fn(ctx, sk):
        sh = sk['sh']; u = sk['u']; f = sk['f']
        line(ctx, [(sh[0] - f * 0.2 * u, sh[1] - 0.04 * u), (sh[0] + f * 0.22 * u, sh[1] - 0.02 * u)], 0.2 * u, c, ac)
        line(ctx, [(sh[0] + f * 0.12 * u, sh[1]), (sh[0] + f * 0.2 * u, sh[1] + 0.5 * u)], 0.14 * u, c, ac)
    return fn

def cup(ctx, x, y, s=1.0, steam_t=None, a=1.0):
    ctx.new_path(); ctx.move_to(x - 13 * s, y - 30 * s); ctx.line_to(x + 13 * s, y - 30 * s); ctx.line_to(x + 10 * s, y); ctx.line_to(x - 10 * s, y); ctx.close_path()
    setc(ctx, hexc('#f4efe6'), a); ctx.fill()
    rect(ctx, x - 12 * s, y - 20 * s, 24 * s, 9 * s, hexc('#b2452f'), a)
    rrect(ctx, x - 15 * s, y - 36 * s, 30 * s, 7 * s, 3, hexc('#e0d8ca'), a)
    if steam_t is not None:
        for k in range(3):
            ph = (steam_t * 0.6 + k / 3) % 1
            circle(ctx, x + 6 * math.sin(ph * 6 + k), y - 40 * s - ph * 50 * s, (3 + ph * 6) * s, hexc('#ffffff'), 0.35 * (1 - ph) * a)

def passenger(ctx, t, cache):
    g = colour(t)
    head = mixc(GREYC, HEAD, g); coat = mixc(hexc('#6f7380'), PASC, g); sc = mixc(hexc('#a3a6ae'), SCARF, g)
    d = dict(x=PX, u=U, f=1, pose=dict(SIT), coat=coat, skirt=False, buttons=(0, 0), hair=('short', mixc(hexc('#5c5f68'), hexc('#3a2418'), g)),
             headc=head, mouth='flat', brow='flat', eyes=False, front_extra=scarf_fn(sc))
    d['hip'] = (PX, HIPY)
    d['body'] = mixc(hexc('#3a3d48'), BODY, g)
    cane = True
    if t < ASK1:
        d['pose'] = dict(SIT, head=-0.05 + 0.04 * math.sin(t * 1.1))
        d['mouth'] = 'smile' if 4.6 < t < 7.2 else 'flat'
        d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.95 * U, sk['sh'][1] + 0.35 * U))
    elif t < MIR0:
        d['pose'] = dict(SIT, head=0.22, lean=0.08); d['brow'] = 'sad'; d['mouth'] = 'sad' if int(t * 5) % 3 else 'flat'
        d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.95 * U, sk['sh'][1] + 0.35 * U))
    elif t < HAND0:
        k = sstep(TELL1, TELL1 + 0.6, t)
        d['pose'] = dict(SIT, head=lerp(0.22, -0.08, k), lean=0.06); d['brow'] = 'sad' if t < TELL2 + 0.5 else 'up'
        d['mouth'] = 'smile' if t > TELL2 + 0.6 else ('o' if TELL1 + 0.4 < t < TELL1 + 1.0 else 'flat')
        d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.95 * U, sk['sh'][1] + 0.35 * U))
        if t > TELL2 + 0.4: tear_glint = True
    else:
        # reaches forward, takes the cup, then laughs holding it
        k = sstep(HAND0 + 0.2, HAND1, t)
        reach = (lerp(PX + 0.9 * U, 590, k), lerp(1150, 1140, k))
        hold = (PX + 0.75 * U, 1135)
        tgt = reach if t < HAND1 + 0.15 else (lerp(590, hold[0], sstep(HAND1 + 0.15, HAND1 + 0.6, t)), lerp(1140, hold[1], sstep(HAND1 + 0.15, HAND1 + 0.6, t)))
        d['fa_t'] = tgt
        d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.95 * U, sk['sh'][1] + 0.4 * U))
        d['brow'] = 'up'; d['mouth'] = 'smile'
        if t > LAUGH:
            lk = t - LAUGH
            shake = math.sin(lk * 16) * (1 - sstep(1.6, 2.4, lk))
            d['mouth'] = 'o' if (lk < 1.8 and int(lk * 7) % 2) else 'smile'
            d['pose'] = dict(SIT, head=-0.22 + 0.06 * shake, lean=-0.02 + 0.04 * shake)
        else:
            d['pose'] = dict(SIT, head=0.0, lean=0.1 * k)
    sk = draw_figure(ctx, alive(d, t, 1.3))
    dark_glasses(ctx, sk)
    # white cane resting against him, the hand on it (before he takes the cup)
    ch = sk['hand_f'] if t < HAND0 else sk['hand_b']
    top = (ch[0] - 22, ch[1] - 150); bot = (ch[0] + 14, SILL + 40)
    line(ctx, [bot, top], 9, mixc(hexc('#c9ccd3'), hexc('#ffffff'), g))
    line(ctx, [top, (top[0] - 3, top[1] - 4)], 11, hexc('#1a1a1a'))
    circle(ctx, ch[0], ch[1], 0.13 * U, d['body'])
    if t > HAND1 + 0.05:
        h = sk['hand_f']; cup(ctx, h[0] + 4, h[1] + 14, 1.0, steam_t=t)
    if TELL2 + 0.4 < t < TELL2 + 2.4:
        tear_drops(ctx, sk, t - TELL2 - 0.4, rate=1.4, a=0.9)
    cache['pas'] = sk
    return sk

def driver(ctx, t, cache):
    d = dict(x=DX, u=U, f=1, pose=dict(SIT, lean=0.06), coat=DRVC, skirt=False, buttons=(0, 0), hair=('short', hexc('#9aa0aa')),
             hat='work', mouth='smile', brow='flat', glasses=False)
    d['hip'] = (DX, HIPY)
    wheel = (872, 1112)
    if t < MIR0 - 1.4:
        d['fa_t'] = wheel; d['ba_t'] = (wheel[0] - 6, wheel[1] + 18)
        d['mouth'] = 'o' if 2.6 < t < 4.2 and int(t * 7) % 2 else 'smile'
        d['pose'] = dict(SIT, lean=0.06, head=0.02)
        if t > ASK1: d['mouth'] = 'flat'; d['brow'] = 'up'
    elif t < TELL1 - 0.3:
        # glances up into the mirror
        d['fa_t'] = wheel; d['ba_t'] = (wheel[0] - 6, wheel[1] + 18)
        d['pose'] = dict(SIT, lean=0.06, head=-0.32); d['mouth'] = 'flat'; d['brow'] = 'up'
    elif t < METER - 0.3:
        # turns round to him
        d['f'] = -1; d['pose'] = dict(SIT, lean=0.04, head=0.05); d['mouth'] = 'o' if int(t * 7) % 2 and (TELL1 < t < TELL1 + 1.6 or TELL2 < t < TELL2 + 1.4) else 'smile'
        d['brow'] = 'up'
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.5 * U, sk['sh'][1] + 0.55 * U)); d['ba_t'] = (wheel[0] - 10, wheel[1] + 20)
    elif t < TURN:
        # presses the meter
        d['pose'] = dict(SIT, lean=0.1, head=0.12); d['brow'] = 'up'
        k = sstep(METER - 0.3, METER, t)
        d['fa_t'] = (lerp(wheel[0], 690, k), lerp(wheel[1], 1172, k)); d['ba_t'] = (wheel[0] - 6, wheel[1] + 18)
    else:
        d['f'] = -1; d['brow'] = 'up'; d['mouth'] = 'smile'
        k = sstep(HAND0, HAND1, t)
        d['pose'] = dict(SIT, lean=0.05 + 0.05 * k, head=0.0)
        if t < HAND1 + 0.15:
            d['fa_t'] = (lerp(DX - 0.5 * U, 600, k), lerp(1150, 1140, k))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.55 * U, sk['sh'][1] + 0.5 * U))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.4 * U, sk['sh'][1] + 0.55 * U))
        if t > LAUGH + 0.3: d['mouth'] = 'o' if int(t * 6) % 2 and t < LAUGH + 2 else 'smile'
    sk = draw_figure(ctx, alive(d, t, 2.7))
    if t > TURN:
        hb = sk['hand_b']; cup(ctx, hb[0], hb[1] + 14, 1.0, steam_t=t + 0.4)
        if t < HAND1 + 0.05:
            h = sk['hand_f']; cup(ctx, h[0], h[1] + 14, 1.0, steam_t=t)
    cache['drv'] = sk
    return sk

# ------------------------------------------------------------------ mirror close-up
def mirror_shot(ctx, t):
    k = t - MIR0
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    rnd = random.Random(3)   # bokeh through the windshield
    for i in range(26):
        x = rnd.uniform(0, FW); y = rnd.uniform(640, 1700); r = rnd.uniform(30, 90)
        c = rnd.choice(['#ffd27a', '#ff8a7a', '#5aa8ff', '#4dd27a', '#fff1c4'])
        glow(ctx, x - k * 40 * rnd.uniform(0.5, 1.5), y, r, hexc(c), 0.22)
    snow(ctx, t, 0.6)
    # mount
    line(ctx, [(540, 640), (540, 800)], 26, hexc('#1a1c26'))
    x0, y0, w, h = 90, 790, 900, 450
    rrect(ctx, x0 - 26, y0 - 26, w + 52, h + 52, 70, hexc('#1a1c26'))
    ctx.save(); ctx.new_path(); ctx.arc(x0 + 60, y0 + 60, 60, math.pi, 1.5 * math.pi); ctx.arc(x0 + w - 60, y0 + 60, 60, 1.5 * math.pi, 0)
    ctx.arc(x0 + w - 60, y0 + h - 60, 60, 0, 0.5 * math.pi); ctx.arc(x0 + 60, y0 + h - 60, 60, 0.5 * math.pi, math.pi); ctx.close_path(); ctx.clip()
    g = sstep(0.8, 2.4, k)
    vgrad(ctx, y0, y0 + h, mixc(hexc('#2a2e3a'), hexc('#3a2a4a'), g), mixc(hexc('#1c1f2a'), hexc('#2b1d2e'), g), x0, x0 + w)
    warmglow(ctx, 540, 1010, 520, 0.35 * g)
    # rear window behind him in the reflection, with city lights
    for i in range(9):
        glow(ctx, 160 + i * 95 + 30 * math.sin(i), 860 + 40 * math.sin(i * 2), 40, hexc(['#ffd27a', '#ff8a7a', '#5aa8ff'][i % 3]), 0.25)
    u = 210
    head = mixc(GREYC, HEAD, g); coat = mixc(hexc('#6f7380'), PASC, g); sc = mixc(hexc('#a3a6ae'), SCARF, g)
    dd = dict(x=0, u=u, f=-1, pose=dict(SIT, head=0.12 - 0.14 * sstep(2.6, 3.4, k), lean=0.04), coat=coat, skirt=False, buttons=(0, 0),
              hair=('short', mixc(hexc('#5c5f68'), hexc('#3a2418'), g)), headc=head, mouth='flat' if k < 2.8 else 'smile', brow='flat' if k < 2.8 else 'up',
              eyes=False, front_extra=scarf_fn(sc), hide_fa=True, hide_ba=True)
    dd['hip'] = (560, 935 + 0.61 * u + 1.15 * u)
    dd['body'] = mixc(hexc('#3a3d48'), BODY, g)
    sk = draw_figure(ctx, alive(dd, t, 0.4))
    dark_glasses(ctx, sk)
    # golden sparkles as the colour blooms
    if 0.6 < k < 3.6:
        q = clamp((k - 0.6) / 3.0)
        for i in range(22):
            a = i / 22 * 6.283 + k * 0.6
            rr = 160 + 260 * eout(q)
            star(ctx, 540 + math.cos(a) * rr, 980 + math.sin(a) * rr * 0.55, 12 * (1 - q) + 3, hexc('#fff3c4'), (1 - q) * 0.9)
    # glass sheen
    ctx.new_path(); ctx.move_to(x0 + 120, y0); ctx.line_to(x0 + 260, y0); ctx.line_to(x0 + 120, y0 + h); ctx.line_to(x0 - 20, y0 + h); ctx.close_path()
    setc(ctx, hexc('#ffffff'), 0.06); ctx.fill()
    ctx.restore()
    # the driver's eyes in the lower corner looking up (his cap brim)
    ctx.new_path(); ctx.move_to(0, 1920); ctx.line_to(0, 1560); ctx.curve_to(300, 1480, 760, 1480, 1080, 1560); ctx.line_to(1080, 1920); ctx.close_path()
    setc(ctx, hexc('#0d0f16')); ctx.fill()
    rect(ctx, 0, 1700, 1080, 220, hexc('#090a10'))
    # dashboard meter + the driver's hands on the wheel, holding still
    ctx.new_path(); ctx.arc(480, 2050, 430, math.pi * 1.12, math.pi * 1.88); ctx.set_line_width(46); setc(ctx, hexc('#20232e')); ctx.stroke()
    grip = 0.6 + 0.4 * sstep(0.8, 1.4, k)
    for hx_ in (230, 730):
        circle(ctx, hx_, 1660 if hx_ == 230 else 1660, 40, BODY)
        line(ctx, [(hx_, 1700), (hx_ + (-40 if hx_ < 500 else 40), 1920)], 52, DRVC)
    return sk

# ------------------------------------------------------------------ camera + frame
CAM = [(0, 1.0, 540, 1060), (6.5, 1.04, 540, 1060), (8.4, 1.22, 470, 1090), (12.0, 1.3, 470, 1095), (12.9, 1.45, 700, 1060),
       (MIR1, 1.25, 590, 1100), (21.0, 1.22, 600, 1100), (24.8, 1.25, 580, 1100), (27.5, 1.02, 540, 1070), (30, 1.0, 540, 1070)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def wide(ctx, t, cache):
    z, cx, cy = cam(t)
    if MIR1 <= t < MIR1 + 0.01: pass
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    city(ctx, t)
    road(ctx, t)
    bob = 2.5 * math.sin(t * 9) * moving(t)
    ctx.save(); ctx.translate(0, bob)
    taxi_back(ctx, t)
    psk = passenger(ctx, t, cache)
    dsk = driver(ctx, t, cache)
    meter(ctx, t)
    taxi_front(ctx, t)
    if t > TELL2 + 0.2:   # warm light filling the cab
        warmglow(ctx, 560, 1100, 420, 0.10 + 0.12 * colour(t))
    if t > LAUGH:
        for k in range(6):
            ph = ((t - LAUGH) * 0.4 + k / 6) % 1
            heart(ctx, 470 + 160 * math.sin(k * 2.1) + ph * 40, 1080 - ph * 220, 14, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(LAUGH, LAUGH + 0.6, t))
    ctx.restore()
    snow(ctx, t)
    ctx.restore()
    bubbles = []
    def bb(sk, lines, t0, t1, th=False):
        if t0 < t < t1:
            a = sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)); X, Y = M(*sk['head']); bubbles.append((X, Y + bob * z - 52 * z, lines, a, th))
    bb(dsk, ["Cold night, huh?"], 2.5, 4.5)
    bb(psk, ["Everyone sounds", "so happy tonight."], 4.6, 7.4)
    bb(psk, ["Can I ask you", "something?"], ASK1, ASK2 - 0.1)
    bb(psk, ["Am I...", "hard to look at?"], ASK2, 12.8)
    bb(dsk, ["No. Not at all."], TELL1, TELL2 - 0.1)
    bb(dsk, ["You've got kind eyes", "and a real good smile."], TELL2, 21.1)
    bb(psk, ["Really?"], 21.3, 22.1)
    bb(dsk, ["This ride's on me.", "Merry Christmas."], 22.2, 24.9)
    for (X, Y, lines, a, th) in bubbles:
        bubble(ctx, X, Y, lines, a, fs=40, thought=th)

def frame(ctx, t, cache):
    if MIR0 <= t < MIR1:
        mirror_shot(ctx, t)
    else:
        wide(ctx, t, cache)
    # flash cuts in/out of the mirror shot
    for tc in (MIR0, MIR1):
        if tc - 0.05 < t < tc + 0.3:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); setc(ctx, hexc('#fff3d6'), 0.55 * (1 - clamp((t - tc + 0.05) / 0.35))); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 700); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.06, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.06, 0.6); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.06, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 700); ctx.set_source(gr); ctx.fill()
    # captions – top band only
    def cap(s, y, col, t0, t1, size=64):
        a = sstep(t0, t0 + 0.4, t) * (1 - sstep(t1, t1 + 0.5, t))
        if a > 0: fit(ctx, s, y, size, hexc(col), a)
    cap("HE'D NEVER SEEN HIS OWN FACE.", 330, '#ffffff', -0.4, 7.8)
    cap("NOT ONCE.", 420, '#ffd27a', 1.4, 7.8)
    a = sstep(0.2, 0.6, t) * (1 - sstep(7.8, 8.2, t))
    label(ctx, "DEC 24 \u00b7 11:40 PM \u00b7 LAST RIDE", FW / 2, 530, 34, '#ffe9b0', a, bg='#6a1f2a')
    cap("THEN HE ASKED, VERY QUIETLY...", 360, '#ff8a7a', 8.4, 12.5)
    cap("THE DRIVER LOOKED IN THE MIRROR...", 330, '#ffffff', MIR0 + 0.2, MIR1 - 0.6)
    cap("...AND SAW HIM IN FULL COLOR.", 420, '#ffd27a', MIR0 + 1.4, MIR1 - 0.6)
    cap("SO HE TOLD HIM WHAT HE SAW.", 360, '#ffffff', MIR1 + 0.3, METER - 0.3)
    cap("HE TURNED OFF THE METER.", 330, '#5dff8a', METER - 0.1, THESIS_T - 0.6)
    cap("AND SHARED HIS LAST COCOA.", 420, '#ffd27a', TURN + 0.2, THESIS_T - 0.6)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "YOU CAN'T GIVE SOMEONE EYES.", "BUT YOU CAN BE", "THEIR MIRROR.", "Who made you feel seen? Tag them.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
