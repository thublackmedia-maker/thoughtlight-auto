from kit import *

# KEYS WITH OUR NAMES – every night on the bus home from her second job, a tired mom draws the same little
# house on the fogged window (three windows, one per kid) while her kids sleep on her shoulder; it always
# fades by her stop (2021 / 2023 / 2025, the kids grow). Two jobs, one rented room, a jar that says HOME.
# 2026: "We're just looking." In front of a house she kneels and hands each kid a key on a ribbon; the
# FOR SALE sign turns around – it is hand-painted with their names – and the house is exactly the drawing
# from the bus window.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ky', 15.0)
W1 = (0.0, 2.0)          # wide, 2021
I1 = (2.0, 4.4)          # insert, 2021
W2 = (4.4, 6.6)          # wide, 2023
I3 = (6.6, 9.4)          # insert, 2025
B_START = 9.4            # one room
C_START = 15.0           # 2026, the house
ASK0, ASK1 = 16.9, 18.2
KNEEL = 19.6
KEYS = [20.25, 20.65, 21.05]
FLIP0, FLIP1 = 21.3, 21.75
OVER0, OVER1 = 23.0, 24.7
HUG = 23.5
THESIS_T = 25.2
FLOOR = 1330
SEAT = 1248
MOMC = hexc('#4f8a8a'); MOM2 = hexc('#d9822b')
KIDC = [hexc('#e0607e'), hexc('#3f9a5a'), hexc('#e9b23b')]
KIDH = [('pony', hexc('#3a2418')), ('short', hexc('#2a1a10')), ('short', hexc('#5a3020'))]
NAMES = "MIA · JO · BEN"

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

# ------------------------------------------------------------------ the house shape (shared by drawing + real house)
WINS = [(0.2, -0.6), (0.5, -0.6), (0.8, -0.6)]
WS = 0.075
STROKES = [
    [(0, 0), (1, 0), (1, -0.74), (0, -0.74), (0, 0)],
    [(-0.06, -0.74), (0.5, -1.16), (1.06, -0.74)],
    [(0.72, -0.995), (0.72, -1.12), (0.84, -1.12), (0.84, -0.905)],
] + [[(x - WS, y - WS), (x + WS, y - WS), (x + WS, y + WS), (x - WS, y + WS), (x - WS, y - WS)] for (x, y) in WINS] + [
    [(0.42, 0), (0.42, -0.3), (0.58, -0.3), (0.58, 0)],
]

def _len(pl): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pl, pl[1:]))
TOT_LEN = sum(_len(s) for s in STROKES)

def house_partial(p):
    """polylines of the drawing at progress p (0..1), plus the pen tip (normalized coords)"""
    left = clamp(p) * TOT_LEN; out = []; tip = STROKES[0][0]
    for s in STROKES:
        if left <= 0: break
        pts = [s[0]]
        for a, b in zip(s, s[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            if left >= d: pts.append(b); left -= d
            else:
                q = left / d; pts.append((lerp(a[0], b[0], q), lerp(a[1], b[1], q))); left = 0; break
        out.append(pts); tip = pts[-1]
    return out, tip

def mapf(ox, oy, w):
    return lambda p: (ox + p[0] * w, oy + p[1] * w)

# ------------------------------------------------------------------ A: the night bus (wide)
MOM_X = 560
KID_X = [478, 412, 352]

def kid_u(t):
    if t < W2[0]: return [40, 34, 28]
    if t < I3[0]: return [44, 38, 33]
    return [48, 42, 37]

def bus_bg(ctx, t):
    vgrad(ctx, 600, FLOOR, hexc('#1d2a3a'), hexc('#22344a'), -600, 1700)
    rect(ctx, -600, 600, 2300, 90, hexc('#141c28'))
    for x in range(-100, 1300, 260):   # ceiling lights
        rrect(ctx, x, 690, 150, 18, 8, hexc('#f4ecd0'), 0.75); glow(ctx, x + 75, 700, 160, hexc('#fff1c8'), 0.12)
    # handrail + straps
    rect(ctx, -600, 760, 2300, 8, hexc('#9aa3b0'))
    for x in (180, 420, 660, 900):
        line(ctx, [(x, 768), (x, 830)], 4, hexc('#3a3f4a')); ctx.new_path(); ctx.arc(x, 846, 16, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#3a3f4a')); ctx.stroke()
    # window with night city passing
    x0, x1, y0, y1 = 100, 1000, 900, 1196
    ctx.save(); ctx.new_path(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    vgrad(ctx, y0, y1, hexc('#0b1024'), hexc('#1c2550'), x0, x1)
    off = (t * 140) % 260
    for i in range(7):
        bx = x1 + 40 - ((i * 260 + t * 140) % 1300)
        rect(ctx, bx, y0 + 60 + (i * 37) % 80, 150, 300, hexc('#141a36'))
        for k in range(6):
            if (i * 7 + k * 3) % 4: rect(ctx, bx + 18 + (k % 3) * 44, y0 + 90 + (i * 37) % 80 + (k // 3) * 60, 22, 26, hexc('#ffd27a'), 0.55)
    for i in range(9):
        bx = x1 + 60 - ((i * 170 + t * 420) % 1100)
        glow(ctx, bx, y0 + 70 + (i * 53) % 150, 46, hexc(['#ffcf70', '#ff8a6a', '#9fd3ff'][i % 3]), 0.5)
    # fog
    ctx.new_path(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); setc(ctx, hexc('#c9d6e6'), 0.42); ctx.fill()
    rnd = random.Random(3)
    for i in range(60): circle(ctx, rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1.5, 3.5), hexc('#ffffff'), 0.35)
    ctx.restore()
    rect(ctx, x0 - 10, y0 - 12, x1 - x0 + 20, 12, hexc('#0d1118')); rect(ctx, x0 - 10, y1, x1 - x0 + 20, 12, hexc('#0d1118'))
    for x in (x0 - 10, 550, x1):
        rect(ctx, x, y0 - 12, 12, y1 - y0 + 24, hexc('#0d1118'))
    # pole + stop button
    rect(ctx, 760, 690, 14, FLOOR - 690, hexc('#e6b93c'))
    rrect(ctx, 744, 1000, 46, 30, 8, hexc('#c8323c')); text_center(ctx, "STOP", 767, 1022, 16, (1, 1, 1, 1), 1.0, shadow=False)
    # seat back + cushion
    rrect(ctx, 260, 1150, 420, 110, 20, hexc('#2c4f7a'))
    for k in range(9): rect(ctx, 280 + k * 46, 1160, 4, 90, hexc('#244266'), 0.8)
    vgrad(ctx, FLOOR, 2300, hexc('#2a2f3a'), hexc('#15181f'), -600, 1700)
    rect(ctx, -600, FLOOR - 6, 2300, 6, hexc('#3a404c'))

def seat_front(ctx):
    rrect(ctx, 250, SEAT - 4, 440, 40, 14, hexc('#356090'))
    rect(ctx, 290, SEAT + 36, 14, FLOOR - SEAT - 36, hexc('#4a505c')); rect(ctx, 640, SEAT + 36, 14, FLOOR - SEAT - 36, hexc('#4a505c'))

SIT = dict(lean=0.04, head=0.0, bl=(1.5, 1.5), fl=(1.58, 1.5), ba=(0.4, 0.6), fa=(0.6, 0.9))

def draw_prog_wide(t):
    """(progress, alpha) of her tiny drawing in the wide shots"""
    if t < W1[1]:
        return clamp((t - 0.6) / 1.4) * 0.45, 1.0
    if W2[0] <= t < W2[1]:
        return clamp((t - 4.6) / 1.2), 1.0 - sstep(6.0, 6.45, t)
    return 0.0, 0.0

def bus_people(ctx, t, bubbles, cache):
    us = kid_u(t)
    mu = 60
    # mom: tired, uniform with a badge, bag on her lap, finger raised to the window
    seat_front(ctx)
    d = dict(x=MOM_X, ground=FLOOR, u=mu, f=1, pose=dict(SIT, lean=-0.06, head=-0.12), hip=(MOM_X, SEAT - 6), coat=MOMC, skirt=False, buttons=(0, 0),
             hair=('pony', hexc('#3a2418')), mouth='flat', brow='sad')
    sk0 = skeleton(d)
    sh = sk0['sh']
    p, a = draw_prog_wide(t)
    ox, oy, w = sh[0] + 0.5 * mu, sh[1] - 0.22 * mu, 0.6 * mu
    mp = mapf(ox, oy, w)
    raising = sstep(0.2, 0.7, t) if t < W1[1] else (sstep(4.45, 4.7, t) * (1 - sstep(6.0, 6.3, t)))
    if raising > 0.01:
        _, tip = house_partial(max(p, 0.001))
        tx, ty = mp(tip)
        rest = (sh[0] + 0.6 * mu, sh[1] + 0.9 * mu)
        d['fa_t'] = (lambda sk, q=raising, tx=tx, ty=ty, r=rest: (lerp(r[0], tx, q), lerp(r[1], ty, q)))
    else:
        d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.8 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
    d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.7 * sk['u'], sk['hip'][1] - 0.05 * sk['u']))
    # the drawing (behind her, on the glass)
    # kids asleep, leaning on her and on each other
    for i in range(3):
        u = us[i]; x = KID_X[i] + (40 - u) * 0.6
        kd = dict(x=x, ground=FLOOR, u=u, f=1, pose=dict(SIT, lean=-0.08, head=0.55 + 0.05 * i), hip=(x, SEAT - 6), coat=KIDC[i], skirt=False, buttons=(0, 0),
                  hair=KIDH[i], headr=1.12, mouth='flat', brow='flat', eyes_closed=True)
        if i == 0 and t >= I3[0]:
            pass
        kd['fa_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], sk['hip'][1] - 0.15 * sk['u']))
        kd['ba_t'] = (lambda sk: (sk['hip'][0] + 0.6 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
        draw_figure(ctx, kd)
        # tiny zzz
        hx, hy = skeleton(kd)['head']
        ph = (t * 0.5 + i * 0.33) % 1
        text_center(ctx, "z", hx - 10 + ph * 20, hy - 40 - ph * 40, 22, (0.85, 0.9, 1, 1), 0.7 * math.sin(math.pi * ph), shadow=False)
    msk = draw_figure(ctx, alive(d, t, 1))
    # badge + lanyard
    hp = msk['hip']
    bx, by = lerp(sh[0], hp[0], 0.45) + 6, lerp(sh[1], hp[1], 0.45)
    line(ctx, [(sh[0] - 6, sh[1] + 4), (bx, by)], 2, hexc('#ffd27a')); rect(ctx, bx - 8, by, 16, 20, hexc('#ffffff'))
    # bag on her lap
    rrect(ctx, MOM_X + 20, SEAT - 64, 70, 54, 10, hexc('#6a4a3a')); line(ctx, [(MOM_X + 30, SEAT - 64), (MOM_X + 55, SEAT - 92), (MOM_X + 80, SEAT - 64)], 4, hexc('#4a3226'))
    # the drawing on the glass, next to her face
    if p > 0 and a > 0:
        lines_, _ = house_partial(p)
        for pl in lines_:
            pts = [mp(q) for q in pl]
            line(ctx, pts, 7, hexc('#cfe6ff'), 0.3 * a); line(ctx, pts, 3.2, hexc('#ffffff'), 0.95 * a)
    cache['mom'] = msk

# ------------------------------------------------------------------ A: insert, finger on the fogged glass
IX, IY, IW = 350, 1290, 380   # drawing origin (bottom-left of house body) and width on screen

def insert_prog(t):
    if t < I1[1]:
        return 0.45 + 0.55 * clamp((t - 2.05) / 1.55), 1.0 - sstep(3.8, 4.35, t), 0.0
    p = clamp((t - 6.7) / 1.45)
    return p, 1.0 - sstep(8.95, 9.4, t), clamp((t - 8.2) / 0.55)

def insert(ctx, t):
    p, a, soon = insert_prog(t)
    # outside: the city sliding past
    vgrad(ctx, 0, FH, hexc('#070b1e'), hexc('#1a2350'))
    for i in range(6):
        bx = FW + 300 - ((i * 330 + t * 120) % 1980)
        rect(ctx, bx, 760 + (i * 61) % 160, 230, 900, hexc('#121836'))
        for k in range(8):
            if (i * 5 + k) % 3: rect(ctx, bx + 26 + (k % 3) * 66, 800 + (i * 61) % 160 + (k // 3) * 90, 32, 40, hexc('#ffd27a'), 0.5)
    for i in range(12):
        bx = FW + 200 - ((i * 160 + t * 600) % 1600)
        glow(ctx, bx, 900 + (i * 97) % 600, 90, hexc(['#ffcf70', '#ff8a6a', '#9fd3ff', '#ffe9b0'][i % 4]), 0.55)
    # fog, with the drawing wiped clear through it
    mp = mapf(IX, IY, IW)
    ctx.push_group()
    ctx.new_path(); ctx.rectangle(0, 0, FW, FH); setc(ctx, hexc('#c4d2e4'), 0.62); ctx.fill()
    rnd = random.Random(8)
    for i in range(160): circle(ctx, rnd.uniform(0, FW), rnd.uniform(600, 1600), rnd.uniform(2, 6), hexc('#ffffff'), 0.4)
    ctx.set_operator(cairo.OPERATOR_DEST_OUT)
    lines_, tip = house_partial(p)
    for pl in lines_:
        line(ctx, [mp(q) for q in pl], 15, hexc('#000000'), 0.92 * a)
    if soon > 0:
        ctx.save(); ctx.new_path(); ctx.rectangle(0, 0, 330 + 420 * soon, FH); ctx.clip()
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(96)
        ex = ctx.text_extents("SOON"); ctx.move_to(540 - ex[2] / 2 - ex[0], 1415); ctx.text_path("SOON"); ctx.set_line_width(5)
        setc(ctx, hexc('#000000'), 0.92 * a); ctx.stroke()
        ctx.restore()
    ctx.pop_group_to_source(); ctx.paint()
    # drips running down from the lines while it fades
    if a < 1:
        for pl in lines_[:1]:
            for k, q in enumerate(pl[:4]):
                X, Y = mp(q); circle(ctx, X, Y + (1 - a) * 90 + k * 6, 6, hexc('#e8f2ff'), 0.6 * (1 - a) * a * 4)
    # window seal at the bottom
    rect(ctx, 0, 1500, FW, 40, hexc('#0d1118')); vgrad(ctx, 1540, FH, hexc('#22344a'), hexc('#121a26'))
    # her hand and finger
    drawing = (p < 1 or soon > 0) and a > 0.85
    if t < I1[1]: out = sstep(3.55, 3.95, t)
    else: out = sstep(8.75, 9.1, t)
    if soon > 0 and soon < 1:
        T = (330 + 420 * soon, 1395 + 12 * math.sin(soon * 20))
    elif p >= 1 and soon <= 0:
        T = mp(STROKES[-1][-1])
    else:
        T = mp(tip)
    T = (T[0] + out * 260, T[1] + out * 600)
    wx, wy = T[0] + 54, T[1] + 70
    line(ctx, [(T[0] + 420, T[1] + 900), (wx + 10, wy + 20)], 46, BODY)
    line(ctx, [(T[0] + 430, T[1] + 920), (T[0] + 220, T[1] + 480)], 60, MOMC)
    circle(ctx, wx, wy, 36, BODY)
    line(ctx, [(wx, wy), (T[0], T[1])], 17, BODY)
    line(ctx, [(wx - 26, wy + 6), (wx - 34, wy + 30)], 15, BODY)

# ------------------------------------------------------------------ B: one rented room
JAR = (430, 1196)
def jar_fill(t): return 0.12 + 0.8 * clamp((t - B_START - 0.4) / 5.0)
CAL = [(B_START, '2021'), (10.6, '2022'), (11.6, '2023'), (12.6, '2024'), (13.6, '2025')]

def room(ctx, t, bubbles, cache):
    vgrad(ctx, 500, FLOOR, hexc('#4a4258'), hexc('#5e5468'), -600, 1700)
    for k in range(14): rect(ctx, -200 + k * 110, 500, 3, FLOOR - 500, hexc('#3e3750'), 0.5)
    # peeling patch + small window with rain
    rect(ctx, 530, 820, 170, 150, hexc('#efe6d8')); rect(ctx, 540, 830, 150, 130, hexc('#141a36'))
    for i in range(14):
        ph = (t * 1.6 + i * 0.37) % 1; x = 545 + (i * 23) % 140
        line(ctx, [(x, 830 + ph * 130), (x - 3, 845 + ph * 130)], 2, hexc('#9fb6e0'), 0.7)
    rect(ctx, 612, 830, 6, 130, hexc('#efe6d8'))
    # wall calendar (years flip)
    yr = CAL[0][1]; flip = 0.0
    for (t0, s) in CAL:
        if t >= t0: yr = s; flip = clamp((t - t0) / 0.25)
    rect(ctx, 760, 860, 120, 130, hexc('#f2ece0')); rect(ctx, 760, 860, 120, 30, hexc('#c8323c'))
    text_center(ctx, yr, 820, 952, 34, (0.15, 0.12, 0.1, 1), 1.0, shadow=False)
    if flip < 1 and t > B_START + 0.5:
        ctx.save(); ctx.translate(820, 890); ctx.scale(1, 1 - flip); rect(ctx, -60, 0, 120, 100, hexc('#e6dccb')); ctx.restore()
    # door with a note
    rect(ctx, 1010, 950, 150, FLOOR - 950, hexc('#5a4030')); circle(ctx, 1030, 1150, 7, hexc('#d9a441'))
    rect(ctx, 1040, 1010, 70, 46, hexc('#fff3a8')); text_center(ctx, "RENT", 1075, 1040, 18, (0.4, 0.1, 0.1, 1), 1.0, shadow=False)
    # second uniform on a nail
    circle(ctx, 120, 880, 4, hexc('#2a2a2a'))
    ctx.new_path(); ctx.move_to(120, 880); ctx.line_to(70, 930); ctx.line_to(170, 930); ctx.close_path(); ctx.set_line_width(3); setc(ctx, hexc('#9aa3b0')); ctx.stroke()
    rrect(ctx, 72, 930, 96, 150, 14, hexc('#e7e0d0')); rect(ctx, 100, 960, 40, 30, hexc('#c8323c'))
    # floor
    vgrad(ctx, FLOOR, 2300, hexc('#5a4636'), hexc('#2e2218'), -600, 1700)
    # mattress with three kids under one blanket
    rrect(ctx, 520, FLOOR - 60, 360, 60, 14, hexc('#d8d0c4'))
    rrect(ctx, 590, FLOOR - 100, 280, 74, 26, hexc('#8a5aa8'))
    for k in range(4): rect(ctx, 610 + k * 62, FLOOR - 96, 6, 66, hexc('#a374c0'), 0.7)
    for i, (x, r) in enumerate([(560, 30), (622, 27), (678, 24)]):
        circle(ctx, x, FLOOR - 104, r, HEAD); ctx.new_path(); ctx.arc(x, FLOOR - 104, r, 0, 6.3); ctx.set_line_width(3); setc(ctx, HEAD_O); ctx.stroke()
        ctx.save(); ctx.new_path(); ctx.arc(x, FLOOR - 104, r, 0, 6.3); ctx.clip(); circle(ctx, x - r * 0.55, FLOOR - 104 - r * 0.6, r * 0.9, KIDH[i][1]); ctx.restore()
        line(ctx, [(x + r * 0.2, FLOOR - 108), (x + r * 0.45, FLOOR - 107)], 3, hexc('#0d1a33'))
    # floor: a worn rug, three pairs of small shoes, a school bag
    ctx.new_path(); ctx.save(); ctx.translate(520, 1440); ctx.scale(330, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a4a5a')); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(520, 1440); ctx.scale(290, 34); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(4); setc(ctx, hexc('#a06a7a')); ctx.stroke()
    for k, (x, c) in enumerate([(600, '#e0607e'), (680, '#3f9a5a'), (760, '#e9b23b')]):
        rrect(ctx, x, 1500, 34, 16, 7, hexc(c)); rrect(ctx, x + 26, 1510, 34, 16, 7, hexc(c))
    rrect(ctx, 380, 1470, 90, 80, 16, hexc('#3d7cc4')); rrect(ctx, 395, 1490, 60, 30, 8, hexc('#2c5a92'))
    # bulb
    line(ctx, [(300, 500), (300, 900)], 3, hexc('#1a1a1a')); circle(ctx, 300, 912, 16, hexc('#ffe9a8')); glow(ctx, 300, 912, 300, hexc('#ffd27a'), 0.28)
    # table + chair
    rect(ctx, 330, 1210, 220, 14, hexc('#7a5434')); rect(ctx, 345, 1224, 10, FLOOR - 1224, hexc('#5a3e28')); rect(ctx, 525, 1224, 10, FLOOR - 1224, hexc('#5a3e28'))
    rect(ctx, 180, 1250, 110, 12, hexc('#6a4a30')); rect(ctx, 180, 1100, 12, 230, hexc('#6a4a30')); rect(ctx, 280, 1262, 10, FLOOR - 1262, hexc('#6a4a30'))
    # mom at the table, still in uniform, dropping savings into the jar
    k = t - B_START
    drop = (k % 1.0)
    d = fig(240, FLOOR, 56, 1, dict(SIT, head=0.12, lean=0.12), t, 2, hip=(240, 1246), coat=MOMC, hair=('pony', hexc('#3a2418')), mouth='flat', brow='sad')
    d['fa_t'] = (lambda sk: (JAR[0] - 6, JAR[1] - 90 - 14 * math.sin(math.pi * drop)))
    d['ba_t'] = (lambda sk: (JAR[0] - 110, 1204))
    if k > 4.2: d['mouth'] = 'smile'; d['brow'] = 'up'
    msk = draw_figure(ctx, d)
    # bills / coins on the table
    rect(ctx, 330, 1194, 54, 14, hexc('#7fb36a')); rect(ctx, 336, 1188, 54, 14, hexc('#8fc47a'))
    # jar
    jx, jy = JAR; fl = jar_fill(t)
    rrect(ctx, jx - 42, jy - 120, 84, 120, 14, hexc('#cfe6f2'), 0.35)
    rect(ctx, jx - 36, jy - 6 - 104 * fl, 72, 104 * fl, hexc('#e3b23c'))
    for i in range(int(fl * 14)): circle(ctx, jx - 28 + (i * 19) % 56, jy - 10 - (i * 7) % int(max(8, 100 * fl)), 7, hexc('#f6d57a'))
    rrect(ctx, jx - 42, jy - 120, 84, 120, 14, hexc('#ffffff'), 0.12)
    rect(ctx, jx - 46, jy - 132, 92, 16, hexc('#8a8f99'))
    rect(ctx, jx - 34, jy - 84, 68, 30, hexc('#fff8e8')); text_center(ctx, "HOME", jx, jy - 61, 22, (0.2, 0.12, 0.08, 1), 1.0, shadow=False)
    if drop < 0.5:
        cy = JAR[1] - 210 + drop * 2 * 75
        circle(ctx, JAR[0], cy, 8, hexc('#f6d57a'), 1 - drop * 1.6)
    cache['mom'] = msk

# ------------------------------------------------------------------ C: 2026, the house
HX0, HW = 450, 380          # house body bottom-left x, width (base on FLOOR)
GY = 1440                   # front path where the family stands
SIGN = (900, 1300)          # sign board centre

def house(ctx, t):
    vgrad(ctx, 500, FLOOR, hexc('#7fb6e8'), hexc('#ffe2b8'), -600, 1700)
    circle(ctx, 180, 860, 60, hexc('#fff3c8')); glow(ctx, 180, 860, 300, hexc('#ffe0a0'), 0.45)
    for (x, y, s) in [(820, 760, 60), (380, 700, 48), (1100, 820, 52)]: cloud(ctx, x + 10 * math.sin(t * 0.2), y, s, 0.85)
    # neighbours + trees
    for (x, w_, h_, c) in [(-80, 300, 230, '#c8a8a0'), (1000, 300, 250, '#a8b8c8')]:
        rect(ctx, x, FLOOR - h_, w_, h_, hexc(c)); ctx.new_path(); ctx.move_to(x - 20, FLOOR - h_); ctx.line_to(x + w_ / 2, FLOOR - h_ - 110); ctx.line_to(x + w_ + 20, FLOOR - h_); ctx.close_path(); setc(ctx, hexc('#7a6a7a')); ctx.fill()
    for (x, r) in [(300, 90), (1010, 80)]:
        rect(ctx, x - 10, FLOOR - 170, 20, 170, hexc('#5a3e28')); circle(ctx, x, FLOOR - 220, r, hexc('#5f9a5a')); circle(ctx, x - r * 0.5, FLOOR - 180, r * 0.7, hexc('#6fae66')); circle(ctx, x + r * 0.5, FLOOR - 190, r * 0.7, hexc('#6fae66'))
    # lawn + path
    vgrad(ctx, FLOOR - 4, 2300, hexc('#8cc46a'), hexc('#5f9a4a'), -600, 1700)
    ctx.new_path(); ctx.move_to(HX0 + 0.42 * HW, FLOOR); ctx.line_to(HX0 + 0.58 * HW, FLOOR); ctx.line_to(HX0 + 0.75 * HW, 2300); ctx.line_to(HX0 + 0.2 * HW, 2300); ctx.close_path(); setc(ctx, hexc('#d8c8a8')); ctx.fill()
    mp = mapf(HX0, FLOOR, HW)
    # body
    ctx.new_path(); [ctx.line_to(*mp(q)) for q in STROKES[0]]; ctx.close_path(); setc(ctx, hexc('#f2e4c6')); ctx.fill()
    for k in range(1, 9): line(ctx, [mp((0, -k * 0.082)), mp((1, -k * 0.082))], 2, hexc('#e2d0ae'))
    # chimney then roof
    ch = STROKES[2]; ctx.new_path(); ctx.move_to(*mp((0.72, -0.9))); [ctx.line_to(*mp(q)) for q in ch]; ctx.close_path(); setc(ctx, hexc('#a0523a')); ctx.fill()
    ctx.new_path(); [ctx.line_to(*mp(q)) for q in STROKES[1]]; ctx.close_path(); setc(ctx, hexc('#b4533a')); ctx.fill()
    line(ctx, [mp(q) for q in STROKES[1]], 10, hexc('#7a3424'))
    # windows
    for (x, y) in WINS:
        a, b = mp((x - WS, y - WS)), mp((x + WS, y + WS))
        rect(ctx, a[0] - 6, a[1] - 6, b[0] - a[0] + 12, b[1] - a[1] + 12, hexc('#ffffff'))
        rect(ctx, a[0], a[1], b[0] - a[0], b[1] - a[1], hexc('#8fc4e6'))
        rect(ctx, (a[0] + b[0]) / 2 - 2, a[1], 4, b[1] - a[1], hexc('#ffffff')); rect(ctx, a[0], (a[1] + b[1]) / 2 - 2, b[0] - a[0], 4, hexc('#ffffff'))
        rect(ctx, a[0] - 10, b[1] + 6, b[0] - a[0] + 20, 8, hexc('#ffffff'))
        for k in range(4): circle(ctx, a[0] + 6 + k * 13, b[1] + 18, 7, hexc(['#ff7b95', '#ffd27a', '#ff9a5a', '#ffb3c6'][k]))
    # door
    a, b = mp((0.42, -0.3)), mp((0.58, 0))
    rect(ctx, a[0] - 6, a[1] - 6, b[0] - a[0] + 12, b[1] - a[1] + 6, hexc('#ffffff'))
    rect(ctx, a[0], a[1], b[0] - a[0], b[1] - a[1], hexc('#3f7d5a'))
    circle(ctx, b[0] - 12, (a[1] + b[1]) / 2 + 6, 5, hexc('#d9a441'))
    # wreath of a heart on the door
    heart(ctx, (a[0] + b[0]) / 2, a[1] + 34, 16, hexc('#ff7b95'))

def foreground(ctx, t):
    rnd = random.Random(12)
    for i in range(26):
        x = -100 + i * 52 + rnd.uniform(-10, 10); y = 1560 + rnd.uniform(0, 60)
        if 470 < x < 760: continue
        circle(ctx, x, y, rnd.uniform(26, 40), hexc('#4f8a44'))
        for k in range(3):
            fx = x + rnd.uniform(-22, 22); fy = y - rnd.uniform(5, 30)
            circle(ctx, fx, fy, 7, hexc(['#ff7b95', '#ffd27a', '#ffffff', '#ff9a5a'][(i + k) % 4]))
    # a little mailbox by the path
    rect(ctx, 790, 1470, 10, 110, hexc('#6a4a30')); rrect(ctx, 760, 1440, 70, 40, 14, hexc('#3f7d5a')); rect(ctx, 822, 1424, 6, 26, hexc('#c8323c'))

def sign(ctx, t):
    x, y = SIGN
    rect(ctx, x - 6, y, 12, GY + 20 - y, hexc('#6a4a30'))
    rect(ctx, x - 120, y - 18, 240, 10, hexc('#6a4a30'))
    for s in (-1, 1): line(ctx, [(x + s * 100, y - 8), (x + s * 100, y + 6)], 3, hexc('#3a2a20'))
    f = sstep(FLIP0, FLIP1, t)
    sc = math.cos(math.pi * f)
    ctx.save(); ctx.translate(x, y + 56); ctx.scale(max(0.02, abs(sc)), 1)
    if sc >= 0:
        rect(ctx, -120, -50, 240, 100, hexc('#ffffff')); rect(ctx, -120, -50, 240, 28, hexc('#c8323c'))
        text_center(ctx, "FOR SALE", 0, -29, 22, (1, 1, 1, 1), 1.0, shadow=False)
        text_center(ctx, "SEE INSIDE", 0, 24, 26, (0.2, 0.2, 0.25, 1), 1.0, shadow=False)
    else:
        rrect(ctx, -124, -54, 248, 108, 12, hexc('#f6e7c8'))
        ctx.new_path(); ctx.rectangle(-124, -54, 248, 108); ctx.set_line_width(6); setc(ctx, hexc('#c88a4a')); ctx.stroke()
        text_center(ctx, NAMES, 0, -2, 30, hexc('#d8414a'), 1.0, shadow=False)
        text_center(ctx, "& MOM", 0, 36, 28, hexc('#3f7d5a'), 1.0, shadow=False)
        heart(ctx, -96, 26, 12, hexc('#ff7b95')); heart(ctx, 96, 26, 12, hexc('#ff7b95'))
    ctx.restore()
    if FLIP1 - 0.05 < t < FLIP1 + 0.7: burst(ctx, x, y + 56, (t - FLIP1 + 0.05) / 0.75, 1.6)

KU26 = [50, 44, 39]
def family(ctx, t, bubbles, cache):
    k = t - C_START
    # positions: walk in from the left, mom first
    mx = kf(t, [(C_START, -80), (C_START + 2.0, 440)])
    kx_end = [560, 645, 725]
    kxs = [kf(t, [(C_START + 0.2 + 0.15 * i, -200 - i * 70), (C_START + 2.4 + 0.15 * i, kx_end[i])]) for i in range(3)]
    if t > HUG:   # kids rush to hug her
        q = eio((t - HUG) / 0.6)
        tgt = [495, 545, 600]
        kxs = [lerp(kx_end[i], tgt[i], q) for i in range(3)]
    walking_m = t < C_START + 2.0
    # mom
    if walking_m:
        pose = walk_pose(t * 4.2, amp=0.5)
        hip = None
    elif t < KNEEL:
        pose = dict(STAND, head=0.05); hip = None
    else:
        q = eio((t - KNEEL) / 0.45)
        kneel = dict(lean=0.18, head=0.05, bl=(-0.5, 1.6), fl=(1.35, 1.45), ba=(0.2, 0.4), fa=(0.5, 0.5))
        pose = lerp_pose(dict(STAND), kneel, q); hip = None
    d = fig(mx, GY, 58, 1, pose, t, 1, coat=MOM2, skirt=True, skirt_len=0.2, hair=('pony', hexc('#3a2418')), mouth='smile', brow='flat')
    if t >= KNEEL:
        ss = skeleton(dict(d, pose=dict(STAND)))
        d['hip'] = (mx, lerp(ss['hip'][1], GY - 0.62 * 58, eio((t - KNEEL) / 0.45)))
    keys_given = sum(1 for kt in KEYS if t >= kt)
    if KNEEL + 0.3 < t < KEYS[-1] + 0.3:
        i = min(keys_given, 2)
        d['fa_t'] = (lambda sk, i=i: (lerp(sk['sh'][0] + 1.2 * sk['u'], kxs[i] - 30, 0.4), sk['sh'][1] + 0.2 * sk['u']))
    if t > HUG:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.2 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
        d['eyes_closed'] = True
    if 22.0 < t < HUG + 0.5: d['mouth'] = 'smile'; d['brow'] = 'up'
    # kids
    ksk = []
    for i in range(3):
        u = KU26[i]; x = kxs[i]
        walking = t < C_START + 2.4 + 0.15 * i or (HUG < t < HUG + 0.6)
        f = 1 if t < C_START + 2.5 + 0.15 * i else -1
        if walking: pz = walk_pose(t * 5 + i, amp=0.55)
        else: pz = dict(STAND, head=-0.05)
        jump = 0
        if KEYS[i] + 0.2 < t < HUG and t > FLIP1 + 0.1:
            jump = abs(math.sin((t - FLIP1) * 6 + i)) * 18
        kd = fig(x, GY - jump, u, f, pz, t, 3 + i, coat=KIDC[i], skirt=(i == 0), skirt_len=0.2, hair=KIDH[i], headr=1.12, mouth='smile', brow='flat')
        if ASK0 < t < FLIP1 and i == 2: kd['brow'] = 'up'; kd['mouth'] = 'o' if t < ASK1 else 'flat'
        if t >= KEYS[i]:
            kd['mouth'] = 'o' if t < KEYS[i] + 0.5 or t > FLIP1 else 'smile'; kd['brow'] = 'up'
            if t < HUG:
                kd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] - 1.0 * sk['u']))
        if t > HUG + 0.4:
            kd['f'] = -1; kd['mouth'] = 'smile'; kd['eyes_closed'] = True
            kd['fa_t'] = (lambda sk: (sk['sh'][0] - 1.0 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
            kd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
        ksk.append(kd)
    # draw kids back-to-front (biggest last), mom first so hugging kids overlap her
    msk = draw_figure(ctx, d)
    sks = [None, None, None]
    for i in (2, 1, 0):
        sks[i] = draw_figure(ctx, ksk[i])
        if t >= KEYS[i] and t < HUG + 0.4:
            h = sks[i]['hand_f']; key_on_ribbon(ctx, h[0], h[1], 1.0, t + i, KIDC[(i + 1) % 3])
        if KEYS[i] - 0.05 < t < KEYS[i] + 0.55:
            h = sks[i]['hand_f']; burst(ctx, h[0], h[1], (t - KEYS[i] + 0.05) / 0.6, 0.9)
    if KNEEL + 0.3 < t < KEYS[-1]:   # the next key in her hand
        h = msk['hand_f']; key_on_ribbon(ctx, h[0], h[1], 1.0, t, KIDC[(keys_given + 1) % 3])
    # bubbles
    if ASK0 < t < ASK1:
        bubbles.append((sks[2]['head'], ["Whose house is this?"], sstep(ASK0, ASK0 + 0.15, t) * (1 - sstep(ASK1 - 0.15, ASK1, t)), False))
    if 22.55 < t < HUG:
        bubbles.append((sks[0]['head'], ["Those are OUR names!"], sstep(22.55, 22.7, t) * (1 - sstep(HUG - 0.15, HUG, t)), False))
    if HUG + 0.5 < t < 25.1:
        bubbles.append((msk['head'], ["Welcome home."], sstep(HUG + 0.5, HUG + 0.65, t) * (1 - sstep(24.95, 25.1, t)), False))
    if t > HUG + 0.4:
        for j in range(6):
            ph = ((t - HUG) * 0.32 + j / 6) % 1
            heart(ctx, 540 + 50 * math.sin(j * 2.3 + ph * 4), GY - 230 - ph * 260, 14, hexc('#ff7b95'), 0.85 * (1 - ph) * sstep(HUG + 0.4, HUG + 1.0, t))
    cache['mom'] = msk

def key_on_ribbon(ctx, x, y, s, t, col):
    sw = 0.25 * math.sin(t * 5)
    ctx.save(); ctx.translate(x, y); ctx.rotate(sw)
    line(ctx, [(0, 0), (-4, 18), (0, 34)], 4 * s, col)
    kx, ky = 0, 34
    ctx.new_path(); ctx.arc(kx, ky + 10 * s, 10 * s, 0, 6.3); ctx.set_line_width(5 * s); setc(ctx, hexc('#e3b23c')); ctx.stroke()
    line(ctx, [(kx, ky + 20 * s), (kx, ky + 50 * s)], 5 * s, hexc('#e3b23c'))
    line(ctx, [(kx, ky + 42 * s), (kx + 8 * s, ky + 42 * s)], 4 * s, hexc('#e3b23c')); line(ctx, [(kx, ky + 49 * s), (kx + 10 * s, ky + 49 * s)], 4 * s, hexc('#e3b23c'))
    ctx.restore()
    glow(ctx, x, y + 50, 30, hexc('#ffe9a8'), 0.35)

def overlay(ctx, t, M, z):
    """the bus-window drawing laid over the real house"""
    a = sstep(OVER0, OVER0 + 0.4, t) * (1 - sstep(OVER1 - 0.5, OVER1, t))
    if a <= 0: return
    mp = mapf(HX0, FLOOR, HW)
    p = clamp((t - OVER0) / 0.9)
    lines_, _ = house_partial(p)
    for pl in lines_:
        pts = [M(*mp(q)) for q in pl]
        line(ctx, pts, 22 * z, hexc('#cfe6ff'), 0.35 * a)
        line(ctx, pts, 8 * z, hexc('#ffffff'), 0.95 * a)

# ------------------------------------------------------------------ camera
CAM_W = [(0, 2.0, 500, 1115), (2.0, 2.1, 510, 1115), (4.4, 2.05, 500, 1115), (6.6, 2.15, 510, 1115)]
CAM_B = [(B_START, 1.3, 530, 1085), (12.0, 1.34, 520, 1090), (C_START, 1.38, 500, 1090)]
CAM_C = [(C_START, 1.3, 560, 1155), (19.4, 1.33, 600, 1160), (21.2, 1.33, 640, 1160), (21.75, 1.9, 880, 1270), (22.35, 1.9, 880, 1270),
         (22.9, 1.33, 620, 1165), (30, 1.3, 620, 1155)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def in_insert(t): return I1[0] <= t < I1[1] or I3[0] <= t < I3[1]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    bubbles = []
    z, cx, cy = 1.0, 540, 1060
    if in_insert(t):
        insert(ctx, t)
    else:
        if t < B_START: z, cx, cy = cam(CAM_W, t)
        elif t < C_START: z, cx, cy = cam(CAM_B, t)
        else: z, cx, cy = cam(CAM_C, t)
        ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
        if t < B_START:
            bus_bg(ctx, t); bus_people(ctx, t, bubbles, cache)
        elif t < C_START:
            room(ctx, t, bubbles, cache)
        else:
            house(ctx, t); sign(ctx, t); family(ctx, t, bubbles, cache); foreground(ctx, t)
        ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    if t >= C_START: overlay(ctx, t, M, z)
    if t < B_START:   # cool night tint
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.2, 0.3, 0.6, 0.06); ctx.fill()
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    for tc in (I1[0], W2[0], I3[0], B_START, C_START):
        d_ = abs(t - tc)
        if d_ < 0.25:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 0.55 * (1 - d_ / 0.25)); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # year labels
    if t < W2[0]: label(ctx, "2021", FW / 2, 560, 46, '#cfe0ff', 1 - sstep(W2[0] - 0.25, W2[0], t))
    elif t < I3[0]: label(ctx, "2023", FW / 2, 560, 46, '#cfe0ff', sstep(W2[0], W2[0] + 0.25, t) * (1 - sstep(I3[0] - 0.25, I3[0], t)))
    elif t < B_START: label(ctx, "2025", FW / 2, 560, 46, '#cfe0ff', sstep(I3[0], I3[0] + 0.25, t) * (1 - sstep(B_START - 0.25, B_START, t)))
    elif t >= C_START: label(ctx, "2026", FW / 2, 560, 46, '#ffe9b0', sstep(C_START, C_START + 0.3, t) * (1 - sstep(19.6, 19.9, t)))
    # captions
    captions(ctx, t, "EVERY NIGHT ON THE BUS HOME...", "...SHE DREW THE SAME HOUSE.", 0.0, 1.0, 5.9)
    captions(ctx, t, "AND EVERY NIGHT", "IT FADED BY HER STOP.", 6.2, 6.8, 8.9, col2='#9fd3ff')
    captions(ctx, t, "TWO JOBS. ONE ROOM.", "AND A JAR THAT SAID HOME.", B_START + 0.2, B_START + 1.0, C_START - 0.5)
    captions(ctx, t, "FIVE YEARS LATER...", "\"WE'RE JUST LOOKING.\"", C_START + 0.3, ASK1 + 0.1, 19.9)
    captions(ctx, t, "THEN SHE HANDED THEM", "THE KEYS.", 20.2, 20.6, 22.5)
    captions(ctx, t, "IT WAS THE HOUSE", "FROM THE BUS WINDOW.", OVER0, OVER0 + 0.4, THESIS_T - 0.4)
    if t > THESIS_T:
        k_ = sstep(THESIS_T, THESIS_T + 0.8, t)
        gr = cairo.LinearGradient(0, 0, 0, 790); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.5 * k_); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.55 * k_); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
        ctx.new_path(); ctx.rectangle(0, 0, FW, 790); ctx.set_source(gr); ctx.fill()
        thesis(ctx, t, THESIS_T, "SHE DREW IT FOR YEARS", "BEFORE SHE", "COULD BUY IT.", "Tag a mom who built a home from nothing.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
