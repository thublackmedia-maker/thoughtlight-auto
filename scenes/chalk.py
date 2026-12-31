from kit import *

# THE PROGRAMMER'S CHALK – a city programmer keeps staring at one photo of a mountain village with no
# teacher. He quits, carries a box of chalk up the mountain and turns code into stars on a cracked
# blackboard. Year after year his kids walk down the mountain and his chalk runs out. In 2040 his last
# stub breaks – and the girl from his first class climbs back up with a new box, and others behind her.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ck', 15.0)

FL = 1320
S_ROAD = 6.2       # mountain road
S_CLASS = 10.2     # crooked classroom
S_YEARS = 17.2     # one by one they leave
S_RET = 21.2       # 2040
BREAK = 21.95      # last chalk breaks
DOOR = 22.55       # door opens
GIVE = 24.35       # new box handed over
HUG = 25.0
THESIS = 25.6
CUTS = [S_ROAD, S_CLASS, S_YEARS, S_RET]

TEACH_C = hexc('#4a7fa8'); TEACH_H = hexc('#2a1a10'); TEACH_OLD = hexc('#5f7690')
GIRL_C = hexc('#e8b23a'); GIRL_H = hexc('#7a2a1a')
CHALK = hexc('#f2f0e4'); GOLD = hexc('#ffd27a')

SIT = dict(lean=0.0, head=0.0, bl=(1.57, 1.57), fl=(1.45, 1.45), ba=(-0.12, 0.2), fa=(0.6, 0.9))

def fig(x, u, f, coat, hair, ground=FL, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def fit(ctx, s, size, maxw=990):
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    return size if w <= maxw else size * maxw / w

def ftext(ctx, s, y, size, col, a):
    atext(ctx, s, FW / 2, y, fit(ctx, s, size), hexc(col) if isinstance(col, str) else col, a)

def partial(ctx, pts, frac, w, col, a=1.0):
    if frac <= 0: return None
    segs = [math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(pts, pts[1:])]
    L = clamp(frac) * sum(segs); out = [pts[0]]
    for (p, q), s in zip(zip(pts, pts[1:]), segs):
        if L >= s: out.append(q); L -= s
        else:
            out.append(lerp2(p, q, L / s if s else 0)); break
    line(ctx, out, w, col, a); return out[-1]

def chalkbox(ctx, x, y, s=1.0, a=1.0, sticks=6, gl=0.0):
    """box standing on (x, y) bottom-centre"""
    if a <= 0: return
    if gl > 0: glow(ctx, x, y - 22 * s, 90 * s, GOLD, 0.45 * gl * a)
    for i in range(sticks):
        rrect(ctx, x - 24 * s + i * 8.5 * s, y - 50 * s - (i % 2) * 4 * s, 6 * s, 20 * s, 2.5 * s, [CHALK, hexc('#ffd0d8'), hexc('#cfe6ff'), hexc('#fff0a8')][i % 4], a)
    rrect(ctx, x - 30 * s, y - 36 * s, 60 * s, 36 * s, 5 * s, hexc('#3d7cc4'), a)
    rect(ctx, x - 30 * s, y - 36 * s, 60 * s, 7 * s, hexc('#2c5d96'), a)
    rrect(ctx, x - 18 * s, y - 25 * s, 36 * s, 16 * s, 3 * s, hexc('#ffffff'), 0.92 * a)
    for j in range(3): rect(ctx, x - 13 * s + j * 9 * s, y - 20 * s, 6 * s, 6 * s, [hexc('#e23b3b'), hexc('#2e7d5b'), hexc('#e8b23a')][j], a)

def polaroid(ctx, x, y, s, rot, a=1.0, gl=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if gl > 0: glow(ctx, 0, 0, 70, GOLD, 0.55 * gl * a)
    rect(ctx, -27, -30, 54, 62, hexc('#fbf8ef'), a)
    vgrad(ctx, -25, 18, hexc('#8fd0f0'), hexc('#fff1c8'), -24, 24)
    ctx.new_path(); ctx.move_to(-24, 18); ctx.line_to(-6, -12); ctx.line_to(6, 2); ctx.line_to(14, -6); ctx.line_to(24, 18); ctx.close_path(); setc(ctx, hexc('#5f8f5a'), a); ctx.fill()
    rect(ctx, -6, 4, 14, 10, hexc('#8a6440'), a); ctx.new_path(); ctx.move_to(-8, 4); ctx.line_to(1, -3); ctx.line_to(10, 4); ctx.close_path(); setc(ctx, hexc('#6a3a2a'), a); ctx.fill()
    for i in range(4): circle(ctx, -16 + i * 10, 14, 2.6, HEAD, a)
    ctx.restore()

def stars_sky(ctx, n, seed, x0, x1, y0, y1, t, a=1.0):
    rnd = random.Random(seed)
    for i in range(n): circle(ctx, rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1.2, 2.8), hexc('#ffffff'), a * (0.35 + 0.35 * math.sin(t * 2 + i)))

# ------------------------------------------------------------------ A: 2026, the office at night
def office(ctx, t):
    vgrad(ctx, 300, FL, hexc('#0b1124'), hexc('#162040'), -300, 1400)
    rect(ctx, 150, 670, 780, 470, hexc('#1d2742'))
    vgrad(ctx, 682, 1128, hexc('#060a1c'), hexc('#1c2552'), 162, 918)
    stars_sky(ctx, 22, 2, 170, 910, 690, 860, t, 0.6)
    rnd = random.Random(3); x = 162
    while x < 918:
        w = rnd.randint(54, 100); h = rnd.randint(170, 380)
        rect(ctx, x, 1128 - h, min(w - 6, 918 - x), h, hexc('#0f1630'))
        for wy in range(int(1128 - h + 14), 1116, 26):
            for wx in range(x + 8, min(x + w - 14, 906), 16):
                r_ = rnd.random()
                if r_ < 0.33: rect(ctx, wx, wy, 7, 10, hexc('#ffd98a') if r_ < 0.24 else hexc('#9fd3ff'), 0.65)
        x += w
    for mx in (412, 668): rect(ctx, mx - 5, 682, 10, 446, hexc('#1d2742'))
    rect(ctx, 150, 1128, 780, 14, hexc('#262f4e'))
    # empty desks of colleagues who went home (monitors off)
    for dx in (150, 830):
        rect(ctx, dx, 1215, 120, 10, hexc('#232a40')); rect(ctx, dx + 8, 1225, 8, FL - 1225, hexc('#1b2133')); rect(ctx, dx + 104, 1225, 8, FL - 1225, hexc('#1b2133'))
        rrect(ctx, dx + 20, 1120, 90, 66, 6, hexc('#1b2133')); rect(ctx, dx + 60, 1186, 10, 29, hexc('#1b2133'))
    rect(ctx, -200, FL - 4, 1500, 6, hexc('#2a3150'))
    vgrad(ctx, FL, 1900, hexc('#1a2033'), hexc('#0c0f1a'), -200, 1300)

SCREEN_OFF = 5.0
def monitor(ctx, t):
    rect(ctx, 470, 1188, 330, 12, hexc('#3a3f52')); rect(ctx, 482, 1200, 10, FL - 1200, hexc('#2a2f40')); rect(ctx, 778, 1200, 10, FL - 1200, hexc('#2a2f40'))
    rect(ctx, 636, 1150, 12, 38, hexc('#2a2f40')); rect(ctx, 606, 1182, 72, 7, hexc('#2a2f40'))
    rrect(ctx, 548, 1022, 188, 132, 8, hexc('#1b1f2a'))
    off = sstep(SCREEN_OFF, SCREEN_OFF + 0.25, t)
    if off < 1:
        glow(ctx, 642, 1088, 190, hexc('#6fb6ff'), 0.22 * (1 - off))
        rect(ctx, 556, 1030, 172, 116, hexc('#0d2233'))
        ctx.save(); ctx.new_path(); ctx.rectangle(556, 1030, 172, 116); ctx.clip()
        rnd = random.Random(9)
        for i in range(12):
            y = 1036 + ((i * 13 - t * 34) % 156) - 10
            ind = rnd.choice([0, 0, 14, 14, 28]); w_ = rnd.randint(30, 110)
            rect(ctx, 562 + ind, y, w_, 6, rnd.choice([hexc('#7fd18a'), hexc('#6fb6ff'), hexc('#ffb86c'), hexc('#d9e2f0')]), 0.85)
        ctx.restore()
        rect(ctx, 556, 1030, 172, 116, hexc('#05070c'), off)
    else:
        rect(ctx, 556, 1030, 172, 116, hexc('#05070c'))
    rrect(ctx, 540, 1178, 112, 10, 3, hexc('#cfd5e2'))
    for i, cx_ in enumerate((700, 726, 752)):   # cold coffee cups
        rrect(ctx, cx_, 1160 - (i == 1) * 0, 20, 28, 4, hexc('#e8e2d6')); rect(ctx, cx_ + 3, 1170, 14, 5, hexc('#8a5a32'))
    rrect(ctx, 556, 1010, 32, 30, 3, hexc('#ffe27a'))   # sticky note (no text)
    line(ctx, [(562, 1020), (582, 1020)], 2, hexc('#8a6a2a')); line(ctx, [(562, 1028), (576, 1028)], 2, hexc('#8a6a2a'))

def office_chair(ctx, x, hy):
    rect(ctx, x - 70, hy - 96, 12, 104, hexc('#2c3246')); rrect(ctx, x - 76, hy - 110, 26, 70, 8, hexc('#343b54'))
    rrect(ctx, x - 52, hy + 4, 92, 14, 5, hexc('#343b54'))
    rect(ctx, x - 12, hy + 18, 10, FL - hy - 30, hexc('#2c3246'))
    line(ctx, [(x - 48, FL - 8), (x + 38, FL - 8)], 6, hexc('#2c3246'))
    for wx in (x - 46, x + 36): circle(ctx, wx, FL - 4, 5, hexc('#111522'))

def scene_office(ctx, t, cache):
    office(ctx, t)
    u = 52; seat = FL - 0.95 * u
    office_chair(ctx, 432, seat)
    monitor(ctx, t)
    st = sstep(5.25, 5.9, t)
    d = fig(0, u, 1, TEACH_C, ('short', TEACH_H), hip=(432, lerp(seat, FL - 1.889 * u, st)), mouth='flat', brow='sad')
    d['pose'] = lerp_pose(dict(SIT, head=0.12, lean=0.06), dict(STAND, head=0.02), st)
    look = sstep(2.5, 3.0, t)
    if t < 2.6:
        d['fa_t'] = (lambda sk: (600 + 10 * math.sin(t * 23), 1176 + 4 * abs(math.sin(t * 17))))
        d['ba_t'] = (lambda sk: (566 + 8 * math.sin(t * 19 + 1), 1178 + 4 * abs(math.sin(t * 13))))
    else:
        d['pose']['head'] = lerp(0.12, -0.2, look) if t < 3.6 else lerp(-0.05, 0.02, st)
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.1 * sk['u'], sk['sh'][1] + 1.3 * sk['u']))
        if t < 3.6:
            d['fa_t'] = (lambda sk: (600, 1176))
        else:
            reach = sstep(3.6, 4.0, t); hold = sstep(4.0, 4.5, t)
            d['fa_t'] = (lambda sk: lerp2(lerp2((600, 1176), (712, 1012), reach), (sk['head'][0] + 0.95 * sk['u'], sk['head'][1] + 0.35 * sk['u']), hold))
            d['brow'] = 'up' if t > 4.4 else 'flat'
            d['mouth'] = 'smile' if t > 5.2 else 'flat'
    ds = draw_figure(ctx, alive(d, t, 1))
    gl = sstep(2.5, 2.9, t) * (0.6 + 0.4 * math.sin(t * 5))
    if t < 4.0:
        polaroid(ctx, 718, 1014, 1.0, 0.12, 1.0, gl)
        line(ctx, [(716, 986), (716, 990)], 4, hexc('#e23b3b'))
    else:
        h = ds['hand_f']; polaroid(ctx, h[0] + 6, h[1] - 22, 1.05, 0.05, 1.0, 0.6 + 0.3 * math.sin(t * 5))
    if 3.9 < t < 5.7:
        cache['bub'] = (ds['head'], ["Those kids still", "have no teacher..."], sstep(3.9, 4.1, t) * (1 - sstep(5.5, 5.7, t)), True)

# ------------------------------------------------------------------ B: up the mountain
P0, P1, P2 = (90, 1402), (860, 1236), (545, 1096)
def hut(ctx, x0, gy, w=140, h=86, door_open=0.0, warm=0.0):
    rect(ctx, x0, gy - h, w, h, hexc('#8a6440'))
    for i in range(int(w / 22)): rect(ctx, x0 + i * 22, gy - h, 2, h, hexc('#5a3a22'), 0.5)
    ctx.save(); ctx.translate(x0 + w / 2, gy - h); ctx.rotate(-0.07)
    ctx.new_path(); ctx.move_to(-w / 2 - 20, 8); ctx.line_to(-6, -h * 0.62); ctx.line_to(w / 2 + 18, 4); ctx.close_path(); setc(ctx, hexc('#6a3a2a')); ctx.fill()
    line(ctx, [(-w / 2 - 20, 8), (-6, -h * 0.62), (w / 2 + 18, 4)], 4, hexc('#4a2418'))
    ctx.restore()
    dx = x0 + w * 0.32
    rect(ctx, dx, gy - h * 0.62, w * 0.24, h * 0.62, mixc(hexc('#2a1a10'), hexc('#ffd9a0'), warm))
    wx = x0 + w * 0.68
    rect(ctx, wx, gy - h * 0.72, w * 0.2, h * 0.28, mixc(hexc('#1d2a3a'), hexc('#ffd9a0'), warm))
    if warm > 0: glow(ctx, wx + w * 0.1, gy - h * 0.58, w * 0.5, GOLD, 0.35 * warm)
    line(ctx, [(x0 + w - 10, gy - h - 4), (x0 + w - 10, gy - h - 60)], 3, hexc('#3a2a1a'))
    ctx.new_path(); ctx.move_to(x0 + w - 10, gy - h - 60); ctx.line_to(x0 + w + 18, gy - h - 52); ctx.line_to(x0 + w - 10, gy - h - 44); ctx.close_path(); setc(ctx, hexc('#e23b3b')); ctx.fill()

def mountain_bg(ctx, t, sky0, sky1, seed=1):
    vgrad(ctx, 200, 1500, hexc(sky0), hexc(sky1), -300, 1400)
    glow(ctx, 840, 860, 260, hexc('#ffe2a8'), 0.45); circle(ctx, 840, 860, 38, hexc('#fff1c8'), 0.9)
    for i in range(3): cloud(ctx, (180 + i * 330 + t * 14) % 1300 - 120, 820 + i * 46, 34 + i * 6, 0.35)
    mountains(ctx, 1260, hexc('#5a6496'), [(-20, 1260), (110, 930), (290, 1080), (470, 840), (650, 1010), (830, 790), (1010, 990), (1100, 920)], snow=True)
    mountains(ctx, 1300, hexc('#46527e'), [(-20, 1300), (200, 1050), (380, 1160), (560, 1000), (760, 1150), (940, 1040), (1100, 1120)], snow=False)

def scene_road(ctx, t, cache):
    k = t - S_ROAD
    mountain_bg(ctx, t, '#2c3a70', '#f4ae86')
    ctx.new_path(); ctx.move_to(-200, 1320); ctx.line_to(260, 1112); ctx.line_to(P2[0], P2[1]); ctx.line_to(P1[0] + 30, P1[1] + 6); ctx.line_to(1300, 1262); ctx.line_to(1300, 1900); ctx.line_to(-200, 1900); ctx.close_path(); setc(ctx, hexc('#3d5a4a')); ctx.fill()
    line(ctx, [P1, P2], 13, hexc('#c9b48a'))
    hut(ctx, 405, 1100, warm=0.5 + 0.5 * sstep(3.4, 3.8, k))
    ctx.new_path(); ctx.move_to(-200, P0[1] + 4); ctx.line_to(P0[0], P0[1]); ctx.line_to(P1[0], P1[1]); ctx.line_to(1300, 1300); ctx.line_to(1300, 1900); ctx.line_to(-200, 1900); ctx.close_path(); setc(ctx, hexc('#4f7258')); ctx.fill()
    line(ctx, [(-200, P0[1] + 4), P0, P1], 13, hexc('#d6c296'))
    rnd = random.Random(5)
    for i in range(14):   # grass tufts + small pines
        gx = rnd.uniform(-50, 1100); gy = 1460 + rnd.uniform(0, 200)
        ctx.new_path(); ctx.move_to(gx - 16, gy); ctx.line_to(gx, gy - 46); ctx.line_to(gx + 16, gy); ctx.close_path(); setc(ctx, hexc('#2f4a3a')); ctx.fill()
    # little faces peek from the hut when he arrives
    if k > 3.4:
        for i in range(3):
            a = sstep(3.4 + i * 0.12, 3.6 + i * 0.12, k)
            circle(ctx, 450 + i * 12, 1062 - i * 3, 7, HEAD, a)
    # him
    u = 40
    if k < 2.4:
        q = clamp((k - 0.15) / 2.25); x = lerp(P0[0], P1[0], q); gy = lerp(P0[1], P1[1], q); f = 1; slope = (P1[1] - P0[1]) / (P1[0] - P0[0])
    else:
        q = clamp((k - 2.45) / 1.25); x = lerp(P1[0], P2[0] + 50, q); gy = lerp(P1[1], P1[1] + (P2[1] - P1[1]) * (1 - 50 / (P1[0] - P2[0])), q); f = -1; slope = (P2[1] - P1[1]) / (P2[0] - P1[0])
    walking = (0.15 < k < 2.4) or (2.45 < k < 3.7)
    d = fig(x, u, f, TEACH_C, ('short', TEACH_H), ground=gy, slope=slope, mouth='smile', brow='up', pose=walk_pose(t * 7, amp=0.8, climb=0.4) if walking else dict(STAND))
    d['back'] = lambda ctx, sk: rrect(ctx, sk['sh'][0] - sk['f'] * 0.55 * sk['u'], sk['sh'][1] - 0.1 * sk['u'], 0.5 * sk['u'], 0.85 * sk['u'], 6, hexc('#7a4a2a'))
    d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.55 * sk['u'], sk['sh'][1] + 0.85 * sk['u']))
    ds = draw_figure(ctx, alive(d, t, 2))
    h = ds['hand_f']; chalkbox(ctx, h[0], h[1] + 16, 0.55, 1.0, gl=0.6)
    if walking and k < 2.4: sweat(ctx, ds, t, 0.8)

# ------------------------------------------------------------------ C / E: the crooked classroom
BX, BY, BRT = 380, 1110, -0.025
def b2w(p):
    c, s = math.cos(BRT), math.sin(BRT)
    return (BX + p[0] * c - p[1] * s, BY + p[0] * s + p[1] * c)

ROCKET = [(90, -72), (114, -28), (114, 22), (66, 22), (66, -28), (90, -72)]
FINS = [(66, 0), (46, 34), (66, 22), (114, 22), (134, 34), (114, 0)]
CODE = [("{", (-120, -38)), ("}", (-76, -38)), ("</>", (-20, -38))]
STARS = [(-112, -48), (-70, -30), (-28, -52), (6, -28), (-50, -66)]
ABC = [("A", (-118, 44)), ("B", (-80, 44)), ("C", (-42, 44))]

def chalk_text(ctx, s, x, y, size, a):
    if a <= 0: return
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    ex = ctx.text_extents(s); ctx.move_to(x - ex[2] / 2 - ex[0], y + size * 0.35); ctx.text_path(s); setc(ctx, CHALK, a * 0.9); ctx.fill()

def room(ctx, t, old):
    base = hexc('#8a6440') if not old else hexc('#6a4c32')
    vgrad(ctx, 300, 640, hexc('#2a1a10'), hexc('#3a2616'), -300, 1400)
    for i in range(16):
        x = 60 + i * 64
        rect(ctx, x, 640, 62, FL - 640, mixc(base, hexc('#000000'), 0.07 * (i % 3)))
        rect(ctx, x + 62, 640, 2, FL - 640, hexc('#3a2416'), 0.7)
    if old:
        rect(ctx, 572, 760, 62, 90, hexc('#2a1a10'), 0.9)     # a missing plank
    for y in (700, 760): rect(ctx, -200, y, 1500, 18, hexc('#4a2e1a'))
    # crooked window with the mountains
    ctx.save(); ctx.translate(800, 905); ctx.rotate(0.06)
    rect(ctx, -78, -62, 156, 124, hexc('#5a3a22'))
    vgrad(ctx, -52, 52, hexc('#8fc8ec') if not old else hexc('#f0a070'), hexc('#fff1c8'), -68, 68)
    ctx.new_path(); ctx.move_to(-68, 52); ctx.line_to(-30, 0); ctx.line_to(4, 30); ctx.line_to(36, -10); ctx.line_to(68, 52); ctx.close_path(); setc(ctx, hexc('#6a8f9a')); ctx.fill()
    rect(ctx, -4, -52, 8, 104, hexc('#5a3a22')); rect(ctx, -68, -4, 136, 8, hexc('#5a3a22'))
    ctx.restore()
    # door on the right wall
    rect(ctx, 858, 1060, 104, FL - 1060, hexc('#3a2416'))
    # floor
    rect(ctx, -200, FL - 6, 1500, 8, hexc('#4a2e1a'))
    vgrad(ctx, FL, 1900, hexc('#7a5634'), hexc('#3e2a1a'), -200, 1300)
    for i in range(12): rect(ctx, -200 + i * 130, FL, 3, 600, hexc('#000000'), 0.12)

def board(ctx, t, mode, draw):
    ctx.save(); ctx.translate(BX, BY); ctx.rotate(BRT)
    rect(ctx, -172, -100, 344, 200, hexc('#6a4426'))
    rect(ctx, -162, -90, 324, 180, hexc('#2f4a3a') if mode == 'new' else hexc('#2b3d34'))
    for k in range(5): rect(ctx, -162, -90 + k * 36, 324, 18, hexc('#ffffff'), 0.015)
    crack = [(-30, -90), (-22, -50), (-40, -20), (-26, 14), (-34, 50), (-20, 90)]
    line(ctx, crack, 3.2, hexc('#0f1a14'))
    if mode == 'old':
        line(ctx, [(70, -90), (60, -60), (78, -40), (66, -4)], 2.6, hexc('#0f1a14'))
        line(ctx, [(-162, 40), (-120, 52), (-100, 30)], 2.6, hexc('#0f1a14'))
    rect(ctx, -165, 90, 330, 9, hexc('#5a3a22'))
    draw(ctx)
    ctx.restore()

def rocket(ctx, p1, p2, col=CHALK, a=1.0, w=4.5):
    tip = partial(ctx, ROCKET, p1, w, col, 0.9 * a)
    if p2 > 0: partial(ctx, FINS, p2, w, col, 0.9 * a)
    if p2 >= 1:
        ctx.new_path(); ctx.arc(90, -20, 11, 0, 6.3); ctx.set_line_width(w * 0.8); setc(ctx, col, 0.9 * a); ctx.stroke()
    return tip

def bench(ctx, x0, x1, seat_y, col='#6a4426'):
    rect(ctx, x0, seat_y, x1 - x0, 9, hexc(col)); rect(ctx, x0 + 8, seat_y + 9, 7, FL - seat_y - 9, mixc(hexc(col), hexc('#000000'), 0.2)); rect(ctx, x1 - 15, seat_y + 9, 7, FL - seat_y - 9, mixc(hexc(col), hexc('#000000'), 0.2))

KIDS_BACK = [(652, 28, '#2e7d5b', ('short', BROWN)), (727, 28, '#d1342f', ('pony', hexc('#3a2418'))), (802, 28, '#8a5a3a', ('short', hexc('#1a1a1a'))), (877, 28, '#3d7cc4', ('pony', hexc('#d9a441')))]
KIDS_FRONT = [(612, 32, None, None), (688, 32, '#e07a3b', ('short', hexc('#3a2418'))), (764, 32, '#7d5ba6', ('pony', hexc('#1a1a1a'))), (840, 32, '#4fb39a', ('short', BROWN))]
RISER = FL - 30

def kid_row(ctx, t, kids, base_y, react, hands_up, seed0, cache=None):
    sks = []
    for i, (x, u, col, hair) in enumerate(kids):
        girl = col is None
        c = GIRL_C if girl else hexc(col); hr_ = ('pony', GIRL_H) if girl else hair
        d = fig(0, u, -1, c, hr_, hip=(x, base_y - 0.95 * u), headr=1.15, mouth='o' if react > 0.5 and (int(t * 2 + i) % 3) else ('smile' if react > 0.5 else 'flat'), brow='up' if react > 0.3 else 'flat')
        d['pose'] = dict(SIT, head=-0.08 * react + 0.03 * math.sin(t * 2 + i), fa=(0.35, 1.25))
        if (hands_up > 0 and (girl or i % 2 == 0)):
            wv = 0.12 * math.sin(t * 7 + i)
            d['ba_t'] = (lambda sk, h=hands_up, wv=wv: lerp2((sk['sh'][0] + 0.2 * sk['u'], sk['sh'][1] + 1.0 * sk['u']), (sk['sh'][0] - (0.25 + wv) * sk['u'], sk['sh'][1] - 1.45 * sk['u']), h))
        sk = draw_figure(ctx, alive(d, t, seed0 + i))
        sks.append(sk)
    return sks

def teacher_c(ctx, t, k):
    # board points (local) the hand follows while he writes
    if k < 1.8:
        q = clamp((k - 0.5) / 1.2); tgt = lerp2((-124, -38), (-8, -36), q); tgt = (tgt[0], tgt[1] + 6 * math.sin(k * 20))
    elif k < 2.35:
        tgt = (-8, -30)
    elif k < 3.25:
        q = clamp((k - 2.4) / 0.8); tgt = (lerp(-120, -40, q), 44 + 6 * math.sin(k * 22))
    elif k < 4.35:
        q = clamp((k - 3.3) / 1.0)
        tgt = None
    else:
        tgt = None
    return tgt

def scene_class(ctx, t, cache):
    k = t - S_CLASS
    room(ctx, t, False)
    # board with drawings
    q_code = [sstep(0.5 + i * 0.4, 0.7 + i * 0.4, k) for i in range(3)]
    morph = sstep(1.8, 2.3, k)
    q_abc = [sstep(2.45 + i * 0.27, 2.6 + i * 0.27, k) for i in range(3)]
    pr = clamp((k - 3.3) / 0.75); pf = clamp((k - 4.05) / 0.3)
    holder = {}
    def draw(c):
        for (s, (x, y)), q in zip(CODE, q_code): chalk_text(c, s, x, y, 46, q * (1 - morph))
        for i, (x, y) in enumerate(STARS):
            m = sstep(1.8 + i * 0.08, 2.15 + i * 0.08, k)
            if m > 0:
                star(c, x, y, 14 * eout(m) + 2 * math.sin(t * 4 + i) * m, CHALK, 0.95 * m)
                if m < 1: burst(c, x, y, m, 0.5)
        for (s, (x, y)), q in zip(ABC, q_abc): chalk_text(c, s, x, y, 42, q)
        tip = rocket(c, pr, pf)
        if tip: holder['tip'] = tip
        if k > 4.35:   # flame + dotted path to the stars
            fl = sstep(4.35, 4.6, k)
            for j in range(3): line(c, [(78 + j * 12, 26), (84 + j * 12 + 3 * math.sin(t * 20 + j), 44 + 8 * fl)], 4, hexc('#ffb86c'), 0.9 * fl)
            for j in range(7):
                p = bez((96, -78), (-12, -52), j / 7, 30); circle(c, p[0], p[1], 2.6, CHALK, 0.8 * sstep(4.4 + j * 0.06, 4.5 + j * 0.06, k))
            glow(c, 90, -20, 120, GOLD, 0.25 * fl * (0.8 + 0.2 * math.sin(t * 4)))
    board(ctx, t, 'new', draw)
    chalkbox(ctx, 240, BY + 96, 0.55, 1.0, sticks=6)
    # kids
    rect(ctx, 628, RISER, 300, FL - RISER, hexc('#5a3a22'))
    bench(ctx, 626, 912, RISER - 0.95 * 28 + 4)
    react = sstep(1.9, 2.3, k)
    hands = sstep(4.55, 4.85, k)
    kid_row(ctx, t, KIDS_BACK, RISER, react, hands * 0.0 + (hands if k > 4.6 else 0), 10)
    bench(ctx, 586, 870, FL - 0.95 * 32 + 4)
    fr = kid_row(ctx, t, KIDS_FRONT, FL, react, hands, 20)
    # teacher
    tgt = teacher_c(ctx, t, k)
    if tgt is None and k < 4.35 and 'tip' in holder: tgt = holder['tip']
    if tgt is not None:
        hw = b2w(tgt); tx = hw[0] + 62
    else:
        hw = None; tx = 505
    X = kf(k, [(0, 300), (0.45, 300), (1.75, 405), (2.35, 405), (2.45, 318), (3.2, 380), (3.3, 470), (4.3, 505), (4.6, 505)]) if k < 4.6 else 505
    vx = (kf(k + 0.05, [(0, 300), (0.45, 300), (1.75, 405), (2.35, 405), (2.45, 318), (3.2, 380), (3.3, 470), (4.3, 505), (4.6, 505)]) - X) if k < 4.55 else 0
    turned = k > 4.4
    d = fig(X, 56, 1 if turned else -1, TEACH_C, ('short', TEACH_H), mouth='smile', brow='up', pose=walk_pose(t * 7, amp=0.5) if abs(vx) > 2.5 else dict(STAND, head=-0.05))
    if hw is not None and not turned:
        d['fa_t'] = hw
    elif turned:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] - 1.2 * sk['u'])) if 5.8 < k < 7.0 else None   # points at the rocket
        d['pose'] = dict(STAND, head=0.1 if k < 5.8 else -0.05)
    ts = draw_figure(ctx, alive(d, t, 3))
    h = ts['hand_f']; rrect(ctx, h[0] - 4, h[1] - 9, 8, 16, 2, CHALK)
    girl = fr[0]
    if 4.55 < k < 5.75:
        cache['bub'] = (girl['head'], ["Can I fly", "that high?"], sstep(4.55, 4.75, k) * (1 - sstep(5.55, 5.75, k)), False, -60)
    if 5.85 < k < 6.95:
        cache['bub2'] = (ts['head'], ["Even higher."], sstep(5.85, 6.05, k) * (1 - sstep(6.75, 6.95, k)), False)

# ------------------------------------------------------------------ D: one by one they leave
def path_y(x): return 1150 if x >= 620 else 1150 + (x - 620) * (-0.51)
LEAVERS = [(0.05, '#2e7d5b', ('short', BROWN), '#e23b3b'), (0.95, '#d1342f', ('pony', hexc('#3a2418')), '#3d7cc4'),
           (1.85, '#3d7cc4', ('short', hexc('#1a1a1a')), '#e8b23a'), (2.6, None, None, '#7d5ba6')]
def scene_years(ctx, t, cache):
    k = t - S_YEARS; ph = clamp(k / 4.0)
    vgrad(ctx, 200, 1500, mixc(hexc('#3a5a9a'), hexc('#4a3a7a'), ph), mixc(hexc('#f4c890'), hexc('#f09a7a'), ph), -300, 1400)
    glow(ctx, 300, 900, 240, hexc('#ffe2a8'), 0.4); circle(ctx, 300, 900 + 60 * ph, 34, hexc('#fff1c8'), 0.85)
    mountains(ctx, 1240, hexc('#5a6496'), [(-20, 1240), (140, 900), (330, 1060), (520, 860), (700, 1020), (880, 830), (1100, 1000)], snow=True)
    ctx.new_path(); ctx.move_to(-200, 1500); ctx.line_to(120, 1405); ctx.line_to(620, 1150); ctx.line_to(1300, 1150); ctx.line_to(1300, 1900); ctx.line_to(-200, 1900); ctx.close_path(); setc(ctx, hexc('#4f7258')); ctx.fill()
    line(ctx, [(-200, 1500), (120, 1405), (620, 1150), (700, 1150)], 12, hexc('#d6c296'))
    hut(ctx, 740, 1152, w=170, h=110, warm=0.7)
    # seasons passing: leaves -> snow -> blossoms
    rnd = random.Random(12)
    for i in range(26):
        x = (rnd.uniform(0, 1100) + t * 30) % 1150 - 40; y = (rnd.uniform(0, 700) + t * 90 + i * 13) % 700 + 760
        if k < 1.35: circle(ctx, x, y, 5, hexc('#e08a3a'), 0.8)
        elif k < 2.6: circle(ctx, x, y, 4.5, hexc('#ffffff'), 0.85)
        else: circle(ctx, x, y, 4.5, hexc('#ffb3c8'), 0.85)
    if 1.35 <= k < 2.6: rect(ctx, 740, 1030, 170, 8, hexc('#ffffff'), 0.9)    # snow on the roof edge
    # stump with the chalk box running out
    rect(ctx, 600, 1118, 44, 32, hexc('#6a4426'))
    chalkbox(ctx, 622, 1118, 0.5, 1.0, sticks=[5, 3, 1, 1][min(3, int(k / 1.0))])
    # the teacher at the door, greying year by year
    ag = ph
    d = fig(690, 50, -1, mixc(TEACH_C, TEACH_OLD, ag), ('short', mixc(TEACH_H, GREY, ag)), ground=1150, age=0.0, glasses=k > 2.6, mouth='smile', brow='sad')
    d['pose'] = dict(STAND, lean=0.03 + 0.06 * ag, head=0.05)
    wave_ = any(0.3 < k - s < 1.3 for (s, *_r) in LEAVERS)
    if wave_:
        d['fa_t'] = (lambda sk: (sk['sh'][0] - (0.55 + 0.2 * math.sin(t * 9)) * sk['u'], sk['sh'][1] - 1.25 * sk['u']))
    draw_figure(ctx, alive(d, t, 1))
    for j, (s0, col, hair, bag) in enumerate(LEAVERS):
        kk = k - s0
        if kk < 0: continue
        girl = col is None
        dur = 1.7
        q = clamp(kk / dur)
        if girl:   # she stops on the path, turns and waves back
            q = clamp(kk / 0.75) * 0.42
        x = lerp(640, 60, q)
        if not girl and q >= 1: continue
        a = sstep(0, 0.15, kk) * (1 - sstep(0.85, 1.0, q) if not girl else 1)
        stop = girl and kk > 0.8
        g = fig(x, 40 + 2 * j, 1 if stop else -1, GIRL_C if girl else hexc(col), ('pony', GIRL_H) if girl else hair, ground=path_y(x), slope=-0.51 if x < 620 else 0.0,
                mouth='smile', brow='up' if stop else 'flat', alpha=a, pose=walk_pose(t * 6.5 + j, amp=0.7) if not stop else dict(STAND))
        g['back'] = (lambda ctx, sk, bag=bag, a=a: rrect(ctx, sk['sh'][0] - sk['f'] * 0.6 * sk['u'], sk['sh'][1] - 0.05 * sk['u'], 0.5 * sk['u'], 0.8 * sk['u'], 6, hexc(bag), a))
        if stop:
            g['fa_t'] = (lambda sk: (sk['sh'][0] + (0.5 + 0.2 * math.sin(t * 9)) * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
        gs = draw_figure(ctx, alive(g, t, 4 + j))
        if girl and kk > 1.0:
            cache['bub'] = (gs['head'], ["I'll come back!"], sstep(1.0, 1.2, kk) * (1 - sstep(1.6, 1.75, kk)) if kk < 1.75 else 0.0, False)

# ------------------------------------------------------------------ E: 2040
KIDS_NEW_B = [(680, 26, '#e07a3b', ('pony', hexc('#1a1a1a'))), (750, 26, '#2e7d5b', ('short', BROWN)), (820, 26, '#d1342f', ('short', hexc('#3a2418')))]
KIDS_NEW_F = [(640, 30, '#7d5ba6', ('short', hexc('#1a1a1a'))), (712, 30, '#3d7cc4', ('pony', hexc('#d9a441'))), (784, 30, '#4fb39a', ('pony', BROWN))]
def scene_ret(ctx, t, cache):
    k = t - S_RET
    room(ctx, t, True)
    relight = sstep(GIVE + 0.25, GIVE + 0.9, t)
    def draw(c):
        for (s, (x, y)) in ABC: chalk_text(c, s, x, y, 42, 0.18)
        for (x, y) in STARS: star(c, x, y, 13, CHALK, 0.16 + 0.8 * relight)
        rocket(c, 1, 1, CHALK, 0.22)
        if relight > 0:
            glow(c, 90, -20, 150, GOLD, 0.35 * relight)
            rocket(c, 1, 1, GOLD, relight, w=5)
            for j in range(7):
                p = bez((96, -78), (-12, -52), j / 7, 30); circle(c, p[0], p[1], 2.8, GOLD, relight)
        # his shaky last line
        q = clamp((t - S_RET - 0.2) / 0.6)
        if q > 0: partial(c, [(-130, 0), (-118, -14), (-106, 2), (-94, -12), (-84, 0)], q, 4, CHALK, 0.85)
    board(ctx, t, 'old', draw)
    # door light
    o = sstep(DOOR, DOOR + 0.45, t)
    if o > 0:
        rect(ctx, 864, 1066, 92, FL - 1066, hexc('#ffe2a8'), o)
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        gr = cairo.LinearGradient(864, 0, 400, 0); gr.add_color_stop_rgba(0, 1, 0.88, 0.6, 0.26 * o); gr.add_color_stop_rgba(1, 1, 0.88, 0.6, 0)
        ctx.new_path(); ctx.move_to(864, 1066); ctx.line_to(420, 1180); ctx.line_to(420, FL + 90); ctx.line_to(864, FL); ctx.close_path(); ctx.set_source(gr); ctx.fill()
        ctx.restore()
    dw = 92 * (1 - 0.85 * o)
    rect(ctx, 864, 1066, dw, FL - 1066, hexc('#5a3a22'))
    if dw > 40: circle(ctx, 864 + 14, 1200, 6, hexc('#d9a441'))
    # the others in the doorway
    for j, (gx, col, hair) in enumerate([(885, '#2e7d5b', ('short', BROWN)), (925, '#d1342f', ('pony', hexc('#3a2418')))]):
        a = sstep(23.3 + j * 0.3, 23.7 + j * 0.3, t)
        if a <= 0: continue
        ex = kf(t, [(HUG, gx), (THESIS + 1.6, [855, 900][j])])
        o_ = fig(ex, 50, -1, hexc(col), hair, alpha=a, mouth='smile', brow='up', pose=walk_pose(t * 5, amp=0.4) if HUG < t < THESIS + 1.6 else dict(STAND))
        o_['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
        os_ = draw_figure(ctx, alive(o_, t, 30 + j))
        hh = os_['hand_f']; chalkbox(ctx, hh[0], hh[1] + 14, 0.5, a, gl=0.5)
    # kids
    rect(ctx, 656, RISER, 200, FL - RISER, hexc('#4a3020'))
    bench(ctx, 652, 852, RISER - 0.95 * 26 + 4, '#5a3a22')
    cheer = sstep(THESIS + 0.4, THESIS + 0.8, t)
    look = sstep(DOOR, DOOR + 0.5, t)
    kid_row(ctx, t, KIDS_NEW_B, RISER, look, cheer, 40)
    bench(ctx, 616, 820, FL - 0.95 * 30 + 4, '#5a3a22')
    kid_row(ctx, t, KIDS_NEW_F, FL, look, cheer, 50)
    # old teacher
    turned = t > DOOR + 0.2
    tx = 470 if t < GIVE - 0.6 else kf(t, [(GIVE - 0.6, 470), (GIVE, 490)])
    d = fig(tx, 54, 1 if turned else -1, TEACH_OLD, ('short', GREY), glasses=True, mouth='flat', brow='flat')
    d['pose'] = dict(STAND, lean=0.1, head=0.05)
    if not turned:
        if t < BREAK:
            d['fa_t'] = b2w((-130 + 46 * clamp((t - S_RET - 0.2) / 0.6), -6 + 6 * math.sin(t * 20)))
        else:   # looks at his empty fingers
            d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.85 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
            d['pose'] = dict(STAND, lean=0.12, head=0.28); d['brow'] = 'sad'; d['mouth'] = 'sad'
    else:
        d['mouth'] = 'o' if t < GIVE else 'smile'; d['brow'] = 'up'
        if t < GIVE - 0.1:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
    held = t >= GIVE + 0.15
    # her
    wx = kf(t, [(DOOR + 0.3, 905), (23.4, 905), (GIVE - 0.1, 575)])
    walking = 23.4 < t < GIVE - 0.1
    hugk = sstep(HUG, HUG + 0.7, t)
    w = fig(wx - 22 * hugk, 54, -1, GIRL_C, ('pony', GIRL_H), alpha=sstep(DOOR + 0.25, DOOR + 0.55, t), mouth='smile', brow='up',
            pose=walk_pose(t * 5.5, amp=0.55) if walking else dict(STAND, lean=0.16 * hugk, head=0.02))
    # teacher pose for holding / hug
    tsk0 = skeleton(dict(d))
    box_pos = None
    if not held:
        w['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
        w['ba_t'] = (lambda sk: (sk['sh'][0] - 0.55 * sk['u'], sk['sh'][1] + 0.85 * sk['u']))
        if t > GIVE - 0.35:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.8 * sk['u']))
    else:
        bp = (tsk0['sh'][0] + 0.55 * 54, tsk0['sh'][1] + 0.75 * 54)
        box_pos = bp
        d['fa_t'] = (bp[0] + 6, bp[1] - 10); d['ba_t'] = (bp[0] - 14, bp[1] - 8)
        if hugk > 0:
            w['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.8 * sk['u']), (tsk0['sh'][0] - 6, tsk0['sh'][1] + 2), hugk))
            w['ba_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.3 * sk['u'], sk['sh'][1] + 1.0 * sk['u']), (tsk0['sh'][0] + 20, tsk0['sh'][1] + 14), hugk))
    ts = draw_figure(ctx, alive(d, t, 7))
    if not turned and t < BREAK + 0.05:
        h = ts['hand_f']; rrect(ctx, h[0] - 3, h[1] - 4, 6, 7, 2, CHALK)   # tiny stub
    if BREAK < t < BREAK + 1.2:   # chalk crumbles
        h = ts['hand_f']; q = (t - BREAK) / 1.2
        for j in range(9):
            circle(ctx, h[0] + (j - 4) * 4 + 10 * q * math.sin(j), h[1] + 6 + 110 * q * q * (0.7 + 0.08 * j), 2.6, CHALK, 1 - q)
    if box_pos:
        chalkbox(ctx, box_pos[0], box_pos[1] + 14, 0.72, 1.0, gl=0.7)
    if t > HUG + 0.3: tear_drops(ctx, ts, t - HUG - 0.3, rate=1.3)
    wk = draw_figure(ctx, alive(w, t, 8))
    if not held and w['alpha'] > 0:
        hh = wk['hand_f']; chalkbox(ctx, hh[0] + 8, hh[1] + 16, 0.72, w['alpha'], gl=0.8)
    if t > HUG + 0.5:
        for j in range(7):
            ph = ((t - HUG) * 0.35 + j / 7) % 1
            heart(ctx, 540 + 120 * math.sin(j * 2.3) * 0.6, 1080 - ph * 260, 14, hexc('#ff6b8b'), (1 - ph) * sstep(HUG + 0.5, HUG + 1.0, t))
    if DOOR + 0.5 < t < 24.0:
        cache['bub'] = (wk['head'], ["You gave us", "all your chalk."], sstep(DOOR + 0.5, DOOR + 0.7, t) * (1 - sstep(23.8, 24.0, t)), False)
    if 24.1 < t < THESIS - 0.05:
        cache['bub'] = (wk['head'], ["Now it's our", "turn to teach."], sstep(24.1, 24.3, t) * (1 - sstep(THESIS - 0.25, THESIS - 0.05, t)), False)

# ------------------------------------------------------------------ camera + frame
CAM = [(0, 1.55, 560, 1110), (2.4, 1.6, 570, 1115), (3.4, 1.85, 545, 1130), (S_ROAD - 0.01, 1.88, 535, 1130),
       (S_ROAD, 1.22, 520, 1150), (S_CLASS - 0.01, 1.27, 530, 1150),
       (S_CLASS, 1.52, 565, 1080), (S_CLASS + 4.3, 1.56, 560, 1088), (S_YEARS - 0.01, 1.58, 570, 1090),
       (S_YEARS, 1.25, 520, 1150), (S_RET - 0.01, 1.28, 520, 1150),
       (S_RET, 1.5, 600, 1080), (HUG, 1.6, 600, 1095), (30, 1.62, 590, 1095)]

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
    if t < S_ROAD: scene_office(ctx, t, cache)
    elif t < S_CLASS: scene_road(ctx, t, cache)
    elif t < S_YEARS: scene_class(ctx, t, cache)
    elif t < S_RET: scene_years(ctx, t, cache)
    else: scene_ret(ctx, t, cache)
    ctx.restore()
    for key in ('bub', 'bub2'):
        if key in cache:
            b = cache.pop(key); tip, lines, a, th = b[:4]
            if a > 0:
                X, Y = M(*tip)
                if len(b) > 4: bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th, minx=X + b[4])
                else: bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    def cap(q1, q2, t1, t2, tend, col2='#ffd27a'):
        a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.3, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.3, t))
        if q1: ftext(ctx, q1, 330, 64, '#ffffff', a1)
        if q2: ftext(ctx, q2, 420, 64, col2, a2)
    if t < S_ROAD:
        ftext(ctx, "HE WROTE CODE 14 HOURS A DAY...", 330, 66, '#ffffff', 1 - sstep(S_ROAD - 0.4, S_ROAD - 0.1, t))
        cap(None, "...BUT ONE PHOTO KEPT CALLING HIM.", 0, 1.3, S_ROAD - 0.4)
        label(ctx, "2026", FW / 2, 545, 44, '#ffe9b0', 1 - sstep(S_ROAD - 0.4, S_ROAD - 0.1, t))
    elif t < S_CLASS:
        cap("HE QUIT HIS CITY JOB.", "AND CARRIED CHALK UP A MOUNTAIN.", S_ROAD + 0.1, S_ROAD + 1.0, S_CLASS - 0.35)
    elif t < S_YEARS:
        cap("8 KIDS. ONE CRACKED BOARD.", "HE TURNED CODE INTO STARS.", S_CLASS + 0.1, S_CLASS + 1.9, S_YEARS - 0.35)
    elif t < S_RET:
        cap("ONE BY ONE, THEY LEFT.", "HE STAYED. HIS CHALK RAN OUT.", S_YEARS + 0.1, S_YEARS + 1.4, S_RET - 0.3, '#ff8a7a')
        yl = ["2029", "2033", "2037"][min(2, int((t - S_YEARS) / 1.34))]
        label(ctx, yl, FW / 2, 545, 44, '#ffe9b0', sstep(S_YEARS, S_YEARS + 0.3, t) * (1 - sstep(S_RET - 0.35, S_RET - 0.1, t)))
    elif t < THESIS - 0.2:
        cap("2040. HIS LAST CHALK BROKE.", "THEN THE DOOR OPENED.", S_RET + 0.1, DOOR + 0.05, THESIS - 0.5)
    else:
        thesis(ctx, t, THESIS, "TEACH ONE CHILD.", "THEY'LL CLIMB BACK", "FOR TEN MORE.", "Tag the teacher who changed your life.")
    for c in CUTS:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
