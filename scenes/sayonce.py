from kit import *

# SAY IT ONCE – a stepdad wears a name tag that only ever says "BEN". For twelve years he does every
# dad job anyway (first teddy, swimming, waiting in the rain, a night in the waiting room). On her
# graduation day he steps out of the family photo, like always – until she calls him back with one word,
# and the tag on his chest finally changes.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'dd', 15.0)
FLOOR = 1360
UB = 72                       # Ben
BENC = hexc('#3f6e9e'); MOMC = hexc('#c76b8a'); GIRLC = hexc('#f0a43a')
BEN_HAIR = ('short', hexc('#4a3020')); GIRL_HAIR = ('pony', hexc('#3a2418')); MOM_HAIR = ('bun', hexc('#5a3424'))
CUTS = [0.0, 4.4, 8.6, 12.6, 16.6, 30.01]
YEARS = ['2014', '2016', '2019', '2022', '2026']
SIT = dict(lean=0.05, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
KNEEL = dict(lean=0.06, head=0.12, bl=(0.0, 1.4), fl=(1.45, 1.45), ba=(-0.1, 0.3), fa=(0.3, 0.6))
CALL = 16.6 + 3.1             # "Get in here, DAD."
MORPH = 16.6 + 3.7
FLASH = 16.6 + 7.9
DY = 130

def seg(t):
    for i in range(5):
        if t < CUTS[i + 1]: return i, t - CUTS[i]
    return 4, t - CUTS[4]

# ------------------------------------------------------------------ props
def nametag(ctx, sk, morph=0.0, t=0.0):
    u, f = sk['u'], sk['f']
    p = lerp2(sk['hip'], sk['sh'], 0.6)
    w, h = 1.25 * u, 0.82 * u
    pop = 1 + 0.25 * math.sin(math.pi * clamp((morph - 0.0) / 0.5)) if 0 < morph < 0.5 else 1.0
    ctx.save(); ctx.translate(p[0] + f * 0.06 * u, p[1]); ctx.rotate(-0.05 * f); ctx.scale(pop, pop)
    if morph > 0: glow(ctx, 0, 0, 1.6 * u, hexc('#ffd27a'), 0.5 * morph)
    rrect(ctx, -w / 2, -h / 2, w, h, 0.1 * u, hexc('#ffffff'))
    rrect(ctx, -w / 2, -h / 2, w, 0.27 * h, 0.1 * u, hexc('#d1342f')); rect(ctx, -w / 2, -h / 2 + 0.15 * h, w, 0.12 * h, hexc('#d1342f'))
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(0.15 * u)
    ex = ctx.text_extents("HELLO"); ctx.move_to(-ex[2] / 2 - ex[0], -h / 2 + 0.2 * h); ctx.text_path("HELLO"); setc(ctx, hexc('#ffffff')); ctx.fill()
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    for s, a, col in (("BEN", 1 - sstep(0.0, 0.45, morph), '#1b2133'), ("DAD", sstep(0.25, 0.7, morph), '#c0262d')):
        if a <= 0: continue
        ctx.set_font_size(0.42 * u); ex = ctx.text_extents(s)
        ctx.move_to(-ex[2] / 2 - ex[0], h * 0.36); ctx.text_path(s); setc(ctx, hexc(col), a); ctx.fill()
    ctx.restore()

def ben(x, ground, f, pose, t, morph=0.0, **kw):
    d = dict(x=x, ground=ground, u=UB, f=f, pose=pose, coat=BENC, skirt=False, buttons=(0, 0), hair=BEN_HAIR, mouth='smile', brow='flat')
    d['front'] = (lambda ctx, sk: nametag(ctx, sk, morph, t))
    d.update(kw)
    return alive(d, t, 1.0)

def girl(x, ground, f, u, pose, t, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=GIRLC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=GIRL_HAIR, headr=1.1, mouth='smile', brow='up')
    d.update(kw)
    return alive(d, t, 2.0)

def mom(x, ground, f, pose, t, **kw):
    d = dict(x=x, ground=ground, u=66, f=f, pose=pose, coat=MOMC, skirt=True, skirt_len=0.25, buttons=(0, 0), hair=MOM_HAIR, mouth='smile', brow='up')
    d.update(kw)
    return alive(d, t, 3.0)

def teddy(ctx, x, y, s=1.0, a=1.0):
    c = hexc('#a8703c'); c2 = hexc('#d9a46a')
    circle(ctx, x - 13 * s, y - 34 * s, 8 * s, c, a); circle(ctx, x + 13 * s, y - 34 * s, 8 * s, c, a)
    circle(ctx, x, y + 6 * s, 20 * s, c, a); circle(ctx, x, y - 22 * s, 16 * s, c, a)
    circle(ctx, x, y - 17 * s, 6 * s, c2, a); circle(ctx, x, y + 8 * s, 10 * s, c2, a)
    circle(ctx, x - 6 * s, y - 25 * s, 2.2 * s, hexc('#1b1b1b'), a); circle(ctx, x + 6 * s, y - 25 * s, 2.2 * s, hexc('#1b1b1b'), a)
    circle(ctx, x - 20 * s, y + 2 * s, 7 * s, c, a); circle(ctx, x + 20 * s, y + 2 * s, 7 * s, c, a)

def umbrella(ctx, hx, hy, tilt, col, a=1.0, r=105):
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt)
    line(ctx, [(0, 24), (0, -120)], 5, hexc('#2a2a2a'), a)
    ctx.new_path(); ctx.arc(0, -110, r, math.pi, 2 * math.pi)
    ctx.close_path(); setc(ctx, col, a); ctx.fill()
    for k in range(1, 5):
        x0 = -r + k * r / 2.5
        line(ctx, [(0, -110 - r + 6), (x0, -110)], 2, mixc(col, hexc('#000000'), 0.3), a * 0.7)
    for k in range(5):
        x0 = -r + k * r / 2.5
        ctx.new_path(); ctx.arc(x0 + r / 5, -110, r / 5, 0, math.pi); setc(ctx, mixc(col, hexc('#000000'), 0.2), a); ctx.fill()
    ctx.restore()

def year_tag(ctx, t, i, lt):
    pop = 0.8 + 0.2 * eout(clamp(lt / 0.35))
    label(ctx, YEARS[i], 150, 744 if i < 4 else 850, 50 * pop, '#ffffff', sstep(0.0, 0.25, lt), bg='#1b2440')

def zoom(ctx, z, cx=540, cy=1200):
    ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)

def head_tip(sk): return (sk['head'][0], sk['head'][1] - sk['hr'] * 1.3)

# ------------------------------------------------------------------ 2014: the new guy at the door
def set0(ctx, lt, t, B):
    vgrad(ctx, 0, FLOOR, hexc('#d9c29e'), hexc('#ecd9b8'), 0, FW)
    rect(ctx, 0, FLOOR - 70, FW, 10, hexc('#b89a72'))
    # family photo on the wall: only two people in it
    rrect(ctx, 210, 850, 170, 130, 8, hexc('#6a4a2a')); rect(ctx, 222, 862, 146, 106, hexc('#f4e9d2'))
    for (px, pr, c) in ((265, 20, MOMC), (322, 14, GIRLC)):
        circle(ctx, px, 920 - pr, pr, HEAD); rect(ctx, px - pr * 0.7, 920, pr * 1.4, 48, c)
    # open front door (evening outside)
    rect(ctx, 840, 830, 200, FLOOR - 830, hexc('#5a3a22'))
    vgrad(ctx, 850, FLOOR, hexc('#2a3a6a'), hexc('#5a6aa0'), 852, 1028)
    glow(ctx, 960, 900, 120, hexc('#ffe2a8'), 0.35)
    rect(ctx, 1028, 840, 52, FLOOR - 840, hexc('#7a5232'))
    # floor
    vgrad(ctx, FLOOR, FH, hexc('#9a6a42'), hexc('#5a3a22'), 0, FW)
    for i in range(8): rect(ctx, 0, FLOOR + 40 + i * 70, FW, 3, hexc('#7a5232'), 0.6)
    # suitcase by the door
    rrect(ctx, 800, FLOOR - 150, 120, 150, 14, hexc('#2e4a6e')); rrect(ctx, 838, FLOOR - 172, 44, 26, 8, hexc('#1c2e46'))
    rect(ctx, 800, FLOOR - 100, 120, 8, hexc('#1c2e46'))
    # girl: hides behind mom, then steps out for the teddy
    step = sstep(1.9, 2.7, lt)
    gx = lerp(330, 520, step)
    walking = 1.9 < lt < 2.7
    g = girl(gx, FLOOR, 1, 34, walk_pose(lt * 7, amp=0.6) if walking else dict(STAND, lean=0.08 if lt < 1.9 else 0.0), t,
             brow='sad' if lt < 2.4 else 'up', mouth='flat' if lt < 2.6 else 'smile')
    has_bear = lt > 2.75
    if has_bear:
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        g['ba_t'] = (lambda sk: (sk['sh'][0] + 0.45 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
    elif lt > 2.4:
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
    gsk = draw_figure(ctx, g)
    m = mom(400, FLOOR, 1, dict(STAND, head=0.05), t)
    m['ba_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.55 * sk['u'])) if lt < 1.9 else None
    draw_figure(ctx, m)
    b = ben(700, FLOOR, -1, dict(KNEEL), t, brow='up')
    if not has_bear: b['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * UB, sk['sh'][1] + 0.35 * UB))
    else: b['fa_t'] = (lambda sk: (sk['sh'][0] - 0.3 * UB, sk['sh'][1] + 1.0 * UB))
    bsk = draw_figure(ctx, b)
    if has_bear:
        h = gsk['hand_f']; teddy(ctx, h[0] + 4, h[1] - 4, 0.95)
    else:
        h = bsk['hand_f']; teddy(ctx, h[0] - 6, h[1] - 6, 1.05)
    B.append((head_tip(gsk), ["Thanks... Ben."], sstep(2.95, 3.1, lt) * (1 - sstep(4.15, 4.35, lt))))

# ------------------------------------------------------------------ 2016: swimming
WL = 1210
def set1(ctx, lt, t, B):
    vgrad(ctx, 0, WL, hexc('#cdeef7'), hexc('#a9dbea'), 0, FW)
    for i in range(0, FW, 60): rect(ctx, i, 640, 2, WL - 640, hexc('#ffffff'), 0.35)
    for j in range(640, WL, 60): rect(ctx, 0, j, FW, 2, hexc('#ffffff'), 0.35)
    for wx in (300, 780):    # high windows
        rrect(ctx, wx - 110, 720, 220, 160, 10, hexc('#fff8e0')); glow(ctx, wx, 800, 200, hexc('#fff3c4'), 0.3)
    # pool edge (left) + ladder
    rect(ctx, -200, WL - 20, 400, 40, hexc('#e8f4f8')); rect(ctx, -200, WL + 20, 400, FH, hexc('#5fb7d6'))
    line(ctx, [(170, WL - 110), (170, WL + 120)], 7, hexc('#c9ccd6')); line(ctx, [(200, WL - 110), (200, WL + 120)], 7, hexc('#c9ccd6'))
    for k in range(3): line(ctx, [(170, WL - 40 + k * 50), (200, WL - 40 + k * 50)], 5, hexc('#c9ccd6'))
    # Ben in the water
    b = ben(760, 1335, -1, dict(STAND, lean=0.08), t, brow='up', mouth='smile')
    sw = sstep(1.2, 3.0, lt)
    gx = lerp(620, 290, sw)
    if lt < 1.5:
        b['fa_t'] = (lambda sk: (gx + 20, WL + 18)); b['ba_t'] = (lambda sk: (gx + 60, WL + 26))
    elif lt > 3.0:
        k = lt - 3.0; cl = abs(math.sin(k * 9)) * 0.25
        b['fa_t'] = (lambda sk: (sk['sh'][0] - (0.35 + cl) * UB, sk['sh'][1] - 1.1 * UB)); b['ba_t'] = (lambda sk: (sk['sh'][0] - (0.05 - cl) * UB, sk['sh'][1] - 1.15 * UB))
        b['mouth'] = 'o' if k < 0.8 else 'smile'
    else:
        b['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * UB, sk['sh'][1] + 0.4 * UB))
    draw_figure(ctx, b)
    # girl with arm floats, paddling
    turned = lt > 3.05
    ph = lt * 10
    gd = girl(gx, 1306, 1 if turned else -1, 44, dict(STAND, lean=0.1 if turned else 0.55, head=-0.1 if not turned else 0.0), t,
              mouth='o' if 1.2 < lt < 3.0 else 'smile', brow='up')
    if not turned:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'] + 0.3 * sk['u'] * math.sin(ph), sk['sh'][1] + 0.35 * sk['u'] * math.cos(ph)))
        gd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'] - 0.3 * sk['u'] * math.sin(ph), sk['sh'][1] - 0.35 * sk['u'] * math.cos(ph)))
    else:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
    gsk = draw_figure(ctx, gd)
    for p in (lerp2(gsk['sh'], gsk['hand_f'], 0.35), lerp2(gsk['sh'], gsk['hand_b'], 0.35)):
        circle(ctx, p[0], p[1], 10, hexc('#ff8a3d')); circle(ctx, p[0], p[1], 4, hexc('#ffd2a8'))
    # water over the bodies
    gr = cairo.LinearGradient(0, WL, 0, FH); gr.add_color_stop_rgba(0, 0.25, 0.68, 0.85, 0.78); gr.add_color_stop_rgba(1, 0.08, 0.35, 0.6, 0.98)
    ctx.new_path(); ctx.move_to(200, WL)
    for xx in range(200, FW + 321, 20): ctx.line_to(xx, WL + 5 * math.sin(xx * 0.03 + t * 3))
    ctx.line_to(FW + 300, FH); ctx.line_to(200, FH); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    for i in range(14):    # lane rope
        circle(ctx, 180 + i * 66, WL + 300, 13, hexc('#d1342f') if i % 2 else hexc('#ffffff'))
    for k in range(7):
        y = WL + 80 + k * 90
        line(ctx, [(200 + (k * 130 + t * 40) % 700, y), (300 + (k * 130 + t * 40) % 700, y + 4)], 4, hexc('#ffffff'), 0.25)
    if 1.2 < lt < 3.1:     # splashes
        for k in range(6):
            q = (lt * 3 + k / 6) % 1
            circle(ctx, gx - 30 + math.cos(k * 1.3) * 50 * q, WL - 10 - 40 * q * (1 - q) * 4 * (k % 2 + 0.5), 6 * (1 - q), hexc('#ffffff'), 0.9 * (1 - q))
    B.append((head_tip(gsk), ["I did it, Ben!"], sstep(3.1, 3.25, lt) * (1 - sstep(4.0, 4.2, lt))))

# ------------------------------------------------------------------ 2019: waiting in the rain
def rain(ctx, t, x0, x1, y0, y1, skip=None, a=1.0, seed=3, n=90):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); ph = (t * 1.7 + rnd.random()) % 1; y = y0 + ph * (y1 - y0)
        if skip and skip[0] < x < skip[1] and y > skip[2]: continue
        line(ctx, [(x, y), (x - 6, y + 34)], 2.5, hexc('#b9d4ff'), 0.55 * a)

def set2(ctx, lt, t, B):
    vgrad(ctx, 0, FLOOR, hexc('#1c2440'), hexc('#3a4a72'), 0, FW)
    for (bx, bw, bh) in ((60, 220, 520), (300, 180, 420), (520, 260, 600), (820, 200, 480)):
        rect(ctx, bx, FLOOR - 60 - bh, bw, bh, hexc('#253054'))
        for j in range(5):
            for k in range(3):
                if (j * 3 + k + bx) % 4: rect(ctx, bx + 25 + k * (bw - 50) / 3, FLOOR - bh + 10 + j * 70, 30, 34, hexc('#ffd98a'), 0.35)
    # street lamp
    rect(ctx, 905, 760, 12, FLOOR - 760, hexc('#151a2e')); rrect(ctx, 880, 744, 70, 26, 10, hexc('#151a2e'))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(0, 770, 0, FLOOR); gr.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.3); gr.add_color_stop_rgba(1, 1, 0.85, 0.55, 0.06)
    ctx.new_path(); ctx.move_to(895, 770); ctx.line_to(935, 770); ctx.line_to(1060, FLOOR); ctx.line_to(770, FLOOR); ctx.close_path(); ctx.set_source(gr); ctx.fill(); ctx.restore()
    # bus shelter
    rect(ctx, 60, 940, 330, 20, hexc('#9aa3b8')); rect(ctx, 70, 960, 10, FLOOR - 960, hexc('#9aa3b8')); rect(ctx, 370, 960, 10, FLOOR - 960, hexc('#9aa3b8'))
    rect(ctx, 80, 980, 290, 260, hexc('#a9c4e8'), 0.18)
    rrect(ctx, 100, 1250, 250, 22, 6, hexc('#6a7390')); label(ctx, "BUS", 225, 912, 34, '#ffffff', 1.0, bg='#2e6f4a')
    # sidewalk
    vgrad(ctx, FLOOR, FH, hexc('#3a4058'), hexc('#1a1e2e'), 0, FW)
    for (px, pw) in ((300, 260), (720, 200)): ctx.new_path(); ctx.save(); ctx.translate(px, FLOOR + 90); ctx.scale(pw, 18); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffd98a'), 0.18); ctx.fill()
    rain(ctx, t, -40, FW + 40, 640, FLOOR, a=0.7, seed=5, n=70)
    # girl walks in from the right, soaked
    wk = sstep(0.8, 2.2, lt)
    gx = lerp(1150, 700, wk)
    g = girl(gx, FLOOR, -1, 48, walk_pose(lt * 7, amp=0.75) if 0.8 < lt < 2.2 else dict(STAND, head=-0.05), t, brow='sad' if lt < 2.3 else 'up',
             mouth='flat' if lt < 2.3 else 'smile')
    g['back'] = (lambda ctx, sk: rrect(ctx, sk['sh'][0] + 0.12 * sk['u'], sk['sh'][1] + 0.05 * sk['u'], 0.55 * sk['u'], 0.75 * sk['u'], 0.15 * sk['u'], hexc('#7a3a8a')))
    gsk = draw_figure(ctx, g)
    # Ben with umbrella; moves it over her
    share = sstep(2.0, 2.6, lt)
    bx = lerp(520, 585, share)
    b = ben(bx, FLOOR, 1, dict(STAND, head=0.06 if lt < 0.8 else 0.0), t, brow='up' if lt > 1.0 else 'flat', mouth='smile' if lt > 1.0 else 'flat')
    b['fa_t'] = (lambda sk: (sk['sh'][0] + (0.35 + 0.45 * share) * UB, sk['sh'][1] - 0.85 * UB))
    b['ba_t'] = (lambda sk: (sk['sh'][0] - 0.2 * UB, sk['sh'][1] + 0.9 * UB))
    bsk = draw_figure(ctx, b)
    hb = bsk['hand_b']; line(ctx, [(hb[0] - 6, hb[1] - 50), (hb[0] + 4, hb[1] + 60)], 9, hexc('#f2c23a')); line(ctx, [(hb[0] + 4, hb[1] + 60), (hb[0] + 16, hb[1] + 66)], 5, hexc('#2a2a2a'))
    h = bsk['hand_f']
    tilt = 0.35 * share
    umbrella(ctx, h[0], h[1], tilt, hexc('#26407a'), r=118)
    # rain in front, except under the umbrella
    cx = h[0] + math.sin(tilt) * 110
    rain(ctx, t, -40, FW + 40, 640, FLOOR + 60, skip=(cx - 125, cx + 125, h[1] - 110), a=0.9, seed=9, n=60)
    B.append((head_tip(gsk), ["You waited, Ben?"], sstep(2.5, 2.65, lt) * (1 - sstep(3.85, 4.0, lt))))

# ------------------------------------------------------------------ 2022: the waiting room
def set3(ctx, lt, t, B):
    vgrad(ctx, 0, FLOOR, hexc('#cfe2da'), hexc('#e2eee8'), 0, FW)
    rect(ctx, 0, FLOOR - 120, FW, 8, hexc('#a9c4b8'))
    # clock 3:05 -> 4:50 am
    cx, cy = 540, 830; m = 3 * 60 + 5 + 105 * sstep(0.0, 3.0, lt)
    circle(ctx, cx, cy, 52, hexc('#ffffff')); ctx.new_path(); ctx.arc(cx, cy, 52, 0, 6.3); ctx.set_line_width(7); setc(ctx, hexc('#3a4a5a')); ctx.stroke()
    for k in range(12): circle(ctx, cx + 42 * math.sin(k / 12 * 6.283), cy - 42 * math.cos(k / 12 * 6.283), 3, hexc('#3a4a5a'))
    am = (m % 60) / 60 * 6.283; ah = (m / 60) / 12 * 6.283
    line(ctx, [(cx, cy), (cx + 38 * math.sin(am), cy - 38 * math.cos(am))], 4, hexc('#1b2133'))
    line(ctx, [(cx, cy), (cx + 24 * math.sin(ah), cy - 24 * math.cos(ah))], 6, hexc('#1b2133'))
    # window: night
    rrect(ctx, 110, 760, 250, 190, 8, hexc('#8aa39a')); rect(ctx, 122, 772, 226, 166, hexc('#1a2240'))
    for k in range(9): circle(ctx, 140 + (k * 47) % 200, 790 + (k * 31) % 130, 2, hexc('#ffffff'), 0.7)
    # double doors (right)
    o = sstep(1.7, 2.0, lt)
    rect(ctx, 780, 880, 260, FLOOR - 880, hexc('#8aa39a'))
    if o > 0: rect(ctx, 790, 890, 240, FLOOR - 890, hexc('#fff6dc'), o)
    dw = 120 * (1 - 0.8 * o)
    for (dx, sgn) in ((790, 1), (1030, -1)):
        x0 = dx if sgn > 0 else dx - dw
        rect(ctx, x0, 890, dw, FLOOR - 890, hexc('#b9d0c6'))
        if dw > 60: circle(ctx, x0 + dw / 2, 990, 22, hexc('#e8f4f0')); ctx.new_path(); ctx.arc(x0 + dw / 2, 990, 22, 0, 6.3); ctx.set_line_width(4); setc(ctx, hexc('#7a948a')); ctx.stroke()
    # floor
    vgrad(ctx, FLOOR, FH, hexc('#b8c4c0'), hexc('#7a8884'), 0, FW)
    for i in range(10): rect(ctx, i * 120, FLOOR, 3, FH - FLOOR, hexc('#ffffff'), 0.25)
    # chairs
    SEAT = FLOOR - 80
    for x in (180, 300, 420, 540):
        rrect(ctx, x - 50, SEAT + 2, 100, 16, 6, hexc('#3d7c9a')); rrect(ctx, x - 50, SEAT - 110, 16, 120, 6, hexc('#3d7c9a'))
        line(ctx, [(x - 38, SEAT + 18), (x - 44, FLOOR)], 5, hexc('#5a6a74')); line(ctx, [(x + 38, SEAT + 18), (x + 44, FLOOR)], 5, hexc('#5a6a74'))
    for k, cxp in enumerate((262, 296, 330)):   # three empty coffee cups
        rrect(ctx, cxp - 12, SEAT - 34 + (6 if k == 1 else 0), 24, 34, 4, hexc('#f4ead8')); rect(ctx, cxp - 12, SEAT - 26 + (6 if k == 1 else 0), 24, 8, hexc('#8a5a3a'))
    # girl comes out with arm in a sling
    gk = sstep(1.9, 2.8, lt)
    gx = lerp(910, 720, gk)
    ga = sstep(1.8, 2.0, lt)
    if ga > 0:
        g = girl(gx, FLOOR, -1, 50, walk_pose(lt * 6, amp=0.55) if 1.9 < lt < 2.8 else dict(STAND), t, alpha=ga, brow='up', mouth='smile' if lt > 2.6 else 'flat')
        g['fa_t'] = (lambda sk: (sk['sh'][0] - 0.45 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
        def sling(ctx, sk):
            e = lerp2(sk['sh'], sk['hand_f'], 0.45); h = sk['hand_f']
            line(ctx, [e, h], 0.3 * sk['u'], hexc('#ffffff'), ga)
            line(ctx, [(sk['sh'][0] + 0.1 * sk['u'], sk['sh'][1] - 0.05 * sk['u']), h], 0.08 * sk['u'], hexc('#5a8ad0'), ga)
        g['front'] = sling
        gsk = draw_figure(ctx, g)
        B.append((head_tip(gsk), ["I'm okay, Ben."], sstep(2.7, 2.85, lt) * (1 - sstep(3.85, 4.0, lt))))
    # Ben: asleep in the chair, then up
    up = sstep(2.1, 2.5, lt)
    if up < 0.5:
        b = ben(420, FLOOR, 1, dict(SIT, head=0.55 if lt < 1.8 else 0.1), t, hip=(420, SEAT - 4), eyes_closed=lt < 1.85, brow='flat' if lt < 1.8 else 'up',
                mouth='flat' if lt < 1.8 else 'o')
        b['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * UB, sk['sh'][1] + 0.95 * UB))
    else:
        mv = sstep(2.4, 3.0, lt)
        b = ben(lerp(440, 580, mv), FLOOR, 1, walk_pose(lt * 6, amp=0.5) if 2.4 < lt < 3.0 else dict(STAND, lean=0.06), t, brow='up', mouth='o' if lt < 3.0 else 'smile')
        if lt > 3.0: b['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * UB, sk['sh'][1] + 0.1 * UB))
    draw_figure(ctx, b)
    if lt < 1.8:      # zzz
        for k in range(3):
            q = (lt * 0.8 + k / 3) % 1
            atext(ctx, "z", 470 + 40 * q, 1040 - 90 * q, 30 + 12 * q, hexc('#5a6a8a'), 0.7 * (1 - q))

# ------------------------------------------------------------------ 2026: graduation photo
GX0, BX0 = 410, 560
def bouquet(ctx, x, y, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for k in range(5): line(ctx, [(0, 30), (-14 + k * 7, -24)], 3, hexc('#3d7a3a'), a)
    ctx.new_path(); ctx.move_to(-20, -6); ctx.line_to(20, -6); ctx.line_to(6, 34); ctx.line_to(-6, 34); ctx.close_path(); setc(ctx, hexc('#f4e2ea'), a); ctx.fill()
    for (dx, dy, c) in ((-14, -26, '#ff6b8b'), (0, -34, '#ffd23f'), (14, -26, '#ff8a3d'), (-7, -16, '#ffffff'), (8, -18, '#ff6b8b')):
        circle(ctx, dx, dy, 10, hexc(c), a); circle(ctx, dx, dy, 3.5, hexc('#8a3a2a'), a)
    ctx.restore()

def set4(ctx, lt, t, B, cache):
    z = 1.0 + 0.12 * sstep(3.0, 8.0, lt)
    ctx.save(); zoom(ctx, z, 620, 1280)
    vgrad(ctx, -600, FLOOR, hexc('#f39a5f'), hexc('#f79d84'), -400, FW + 400)
    glow(ctx, 760, 1080, 360, hexc('#fff0c8'), 0.45)
    # campus hall silhouette
    rect(ctx, 80, 900, 920, 290, hexc('#b06a6a'), 0.55)
    ctx.new_path(); ctx.move_to(60, 905); ctx.line_to(540, 820); ctx.line_to(1020, 905); ctx.close_path(); setc(ctx, hexc('#a05e62'), 0.6); ctx.fill()
    for k in range(8): rect(ctx, 130 + k * 115, 920, 26, 260, hexc('#c98a80'), 0.6)
    # banner on a string
    line(ctx, [(-200, 760), (1300, 760)], 3, hexc('#7a4a3a'))
    for k in range(17):
        x = -160 + k * 85; ctx.new_path(); ctx.move_to(x, 762); ctx.line_to(x + 50, 762); ctx.line_to(x + 25, 800); ctx.close_path()
        setc(ctx, hexc(['#2e4a7a', '#ffd23f', '#d1342f'][k % 3])); ctx.fill()
    label(ctx, "CLASS OF 2026", 540, 870, 40, '#ffffff', 1.0, bg='#2e4a7a')
    # trees + grass
    for (x, r) in ((40, 120), (1040, 130)): rect(ctx, x - 14, 1100, 28, 260, hexc('#5a3a2a')); circle(ctx, x, 1060, r, hexc('#3e6a3a')); circle(ctx, x + 40, 1000, r * 0.7, hexc('#4a7a44'))
    vgrad(ctx, FLOOR - 10, FH + 200, hexc('#7cb85a'), hexc('#3e7a34'), -200, FW + 200)
    rnd = random.Random(2)
    for i in range(60): x = rnd.uniform(-100, FW + 100); y = rnd.uniform(FLOOR + 10, FH); line(ctx, [(x, y), (x + 4, y - 14)], 3, hexc('#9fd07a'), 0.5)
    # photographer + tripod (right)
    px = 925
    for dx in (-30, 0, 30): line(ctx, [(px - 75, FLOOR - 170), (px - 75 + dx, FLOOR)], 4, hexc('#2a2a2a'))
    rrect(ctx, px - 110, FLOOR - 205, 70, 46, 8, hexc('#1b1b1b')); circle(ctx, px - 112, FLOOR - 182, 16, hexc('#3a3a4a')); circle(ctx, px - 112, FLOOR - 182, 8, hexc('#9fd3ff'))
    if FLASH < t < FLASH + 0.4: glow(ctx, px - 112, FLOOR - 182, 160, hexc('#ffffff'), 0.9)
    ph = dict(x=px, ground=FLOOR, u=56, f=-1, pose=dict(STAND, lean=0.12, head=0.1), coat=hexc('#5a5a6a'), skirt=False, buttons=(0, 0), hair=('short', hexc('#1b1b1b')), mouth='smile', brow='flat')
    ph['fa_t'] = (lambda sk: (px - 60, FLOOR - 190)); ph['ba_t'] = (lambda sk: (px - 50, FLOOR - 170))
    if 1.4 < lt < 2.0: ph['ba_t'] = (lambda sk: (sk['sh'][0] - 0.5 * 56, sk['sh'][1] - 1.1 * 56))
    draw_figure(ctx, alive(ph, t, 5))
    # mom
    mjoin = sstep(6.6, 7.4, lt)
    mx = lerp(270, 520, mjoin)
    md = mom(mx, FLOOR, 1, walk_pose(lt * 6, amp=0.5) if 6.6 < lt < 7.4 else dict(STAND), t)
    if 4.0 < lt < 6.6:
        md['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.4 * sk['u'])); md['mouth'] = 'o'
    elif lt >= 7.4:
        md['fa_t'] = (lambda sk: (sk['sh'][0] + 1.05 * sk['u'], sk['sh'][1] + 0.15 * sk['u']))
    msk = draw_figure(ctx, md)
    if 4.6 < lt < 6.6: tear_drops(ctx, msk, lt - 4.6, rate=1.2)
    # Ben: steps out of the photo, then is called back
    out = sstep(0.3, 1.3, lt)
    bx = lerp(BX0, 735, out)
    walking = 0.3 < lt < 1.3
    morph = sstep(MORPH, MORPH + 0.8, t)
    b = ben(bx, FLOOR, 1 if lt < 1.3 else -1, walk_pose(lt * 6, amp=0.55) if walking else dict(STAND), t, morph=morph, brow='flat', mouth='smile')
    drop = sstep(4.5, 4.9, lt)
    if lt < 4.5:
        b['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.8 * UB, sk['sh'][1] + 1.0 * UB))
    if 3.3 < lt:
        b['brow'] = 'up'; b['mouth'] = 'o' if lt < 4.6 else 'sad'
    if 4.6 < lt < 6.2:
        b['fa_t'] = (lambda sk: (sk['head'][0] - 0.35 * UB, sk['head'][1] + 0.3 * UB)); b['ba_t'] = (lambda sk: (sk['head'][0] - 0.1 * UB, sk['head'][1] + 0.45 * UB))
        b['pose'] = dict(STAND, lean=0.12, head=0.2); b['eyes_closed'] = lt > 5.0
    elif lt >= 6.2:
        b['pose'] = dict(STAND, lean=0.05, head=0.15); b['eyes_closed'] = True; b['mouth'] = 'smile'
        b['fa_t'] = (lambda sk: (sk['sh'][0] - 1.3 * UB, sk['sh'][1] + 0.35 * UB))
        b['ba_t'] = (lambda sk: (sk['sh'][0] - 1.15 * UB, sk['sh'][1] + 0.15 * UB))
    # girl in cap and gown
    run = sstep(5.0, 5.8, lt)
    gx = lerp(GX0, 630, run)
    gd = dict(x=gx, ground=FLOOR, u=54, f=1, pose=run_pose(lt * 7) if 5.0 < lt < 5.8 else dict(STAND), coat=None, gown=True, skirt=False, buttons=(0, 0),
              hair=GIRL_HAIR, headr=1.05, hat='grad', mouth='smile', brow='up')
    if lt < 2.0:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * 54, sk['sh'][1] - 0.6 * 54))     # diploma up for the photo
    elif lt < 3.0:
        gd['mouth'] = 'flat'; gd['brow'] = 'flat'
    elif lt < 5.0:
        wv = math.sin(lt * 10) * 0.25
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + (0.9 + wv) * 54, sk['sh'][1] - 0.5 * 54)); gd['mouth'] = 'o' if lt < 4.4 else 'smile'
    elif lt >= 5.8:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 1.4 * 54, sk['sh'][1] - 0.2 * 54)); gd['ba_t'] = (lambda sk: (sk['sh'][0] + 1.3 * 54, sk['sh'][1] - 0.35 * 54))
        gd['eyes_closed'] = lt > 6.4; gd['pose'] = dict(STAND, lean=0.1, head=0.12)
    gsk = draw_figure(ctx, alive(gd, t, 2.0))
    if lt < 5.0:
        h = gsk['hand_f']; ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(-0.6); rrect(ctx, -8, -30, 16, 60, 6, hexc('#f4ead8')); rect(ctx, -9, -4, 18, 8, hexc('#d1342f')); ctx.restore()
    bsk = draw_figure(ctx, b)
    if lt < 4.5:
        h = bsk['hand_b']; bouquet(ctx, h[0], h[1] - 10)
    else:
        bouquet(ctx, lerp(bx + 35, bx + 80, drop), lerp(FLOOR - 160, FLOOR - 14, drop * drop), rot=1.4 * drop)
    if lt > 4.8: tear_drops(ctx, bsk, lt - 4.8, rate=1.6)
    if MORPH < t < MORPH + 1.0:
        p = lerp2(bsk['hip'], bsk['sh'], 0.6); burst(ctx, p[0], p[1], (t - MORPH) / 1.0, sc=2.2)
    if lt > 6.2:
        for k in range(6):
            ph_ = ((lt - 6.2) * 0.35 + k / 6) % 1
            heart(ctx, 700 + 90 * math.sin(k * 2.1 + ph_ * 3), 1060 - 260 * ph_, 16, hexc('#ff6b8b'), (1 - ph_) * 0.85 * sstep(6.2, 6.8, lt) * (1 - sstep(8.2, 8.6, lt)))
    ctx.restore()
    def S(p): return ((p[0] - 620) * z + 620, (p[1] - 1280) * z + 1280)
    tip = S(head_tip(gsk))
    B.append((tip, ["Wait..."], sstep(2.1, 2.25, lt) * (1 - sstep(2.85, 3.0, lt))))
    B.append((tip, ["Get in here, DAD."], sstep(3.1, 3.25, lt) * (1 - sstep(5.0, 5.2, lt))))

SETS = [set0, set1, set2, set3]

def frame(ctx, t, cache):
    i, lt = seg(t)
    ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.paint()
    B = []
    ZB = 1.3 if i < 4 else 1.22
    ctx.save(); ctx.translate(0, DY); zoom(ctx, ZB, 540, FLOOR)
    if i < 4:
        z = 1.0 + 0.05 * lt / (CUTS[i + 1] - CUTS[i])
        ctx.save(); zoom(ctx, z, 540, 1250)
        SETS[i](ctx, lt, t, B)
        ctx.restore()
        B = [(((p[0] - 540) * z + 540, (p[1] - 1250) * z + 1250), l, a) for (p, l, a) in B]
    else:
        set4(ctx, lt, t, B, cache)
    ctx.restore()
    B = [(((p[0] - 540) * ZB + 540, (p[1] - FLOOR) * ZB + FLOOR + DY), l, a) for (p, l, a) in B]
    if FLASH < t < FLASH + 0.6:
        rect(ctx, 0, 0, FW, FH, hexc('#ffffff'), 0.85 * (1 - (t - FLASH) / 0.6))
    for (tip, lines, a) in B:
        if a > 0: bubble(ctx, tip[0], tip[1], lines, a, fs=42)
    # dip between sets (never fully black)
    for c in CUTS[1:5]:
        d = abs(t - c)
        if d < 0.22: rect(ctx, 0, 0, FW, FH, hexc('#05060a'), 0.8 * (1 - d / 0.22))
    gr = cairo.LinearGradient(0, 0, 0, 680); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 680); ctx.set_source(gr); ctx.fill()
    if i < 4 or lt < 9.0:
        year_tag(ctx, t, i, lt)
    # captions – top band only
    a0 = clamp(1 - sstep(4.0, 4.3, t))
    atext(ctx, "SHE NEVER CALLED HIM DAD...", FW / 2, 330, 64, hexc('#ffffff'), a0)
    atext(ctx, "JUST \u201cBEN.\u201d", FW / 2, 430, 72, hexc('#ffd27a'), sstep(1.2, 1.6, t) * a0)
    captions(ctx, t, "HE TAUGHT HER TO SWIM.", "", 4.6, 4.6, 8.0)
    captions(ctx, t, "HE WAITED IN EVERY STORM.", "", 8.8, 8.8, 12.0)
    captions(ctx, t, "HE STAYED ALL NIGHT.", "STILL JUST \u201cBEN.\u201d", 12.8, 14.3, 16.0)
    captions(ctx, t, "GRADUATION DAY. FAMILY PHOTO.", "HE STEPPED OUT OF IT. LIKE ALWAYS.", 16.8, 17.8, 19.9)
    captions(ctx, t, "SHE'D NEVER SAID IT BEFORE.", "12 YEARS. ONE WORD.", 20.4, 22.2, 24.4)
    if t > 25.0:
        thesis(ctx, t, 25.1, "DAD ISN'T WHO MADE YOU.", "IT'S WHO", "STAYED.", "Tag the dad who chose you.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
