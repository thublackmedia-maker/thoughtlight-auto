from kit import *

# SHE KEPT THE OTHER SHOE – moving-out morning. While her son packs 18 years into one car,
# mom secretly slips in one tiny box: ONE of his first baby shoes + a note. She keeps the other.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'pk', 15.0)
G = 1420            # ground line (driveway / floors)
SU = 60             # son size
MU = 54             # mom size
DOOR_X = 190        # house door centre
MOM_X = 160         # where mom stands on the porch
TRUNK = 600         # where boxes are put down
CUT1 = 14.8         # driveway -> dorm
CUT2 = 22.0         # dorm -> split screen
SONC = hexc('#3d7cc4'); MOMC = hexc('#c9577a')
SHOEC = hexc('#8cc6ef')
# (t_start_carry, label, w, h, colour)
TRIPS = [(0.4, "BIKE '12", 1.15, 0.9, '#c9a06a'), (3.3, "SOCCER '15", 1.1, 0.85, '#b88d5a'), (9.0, "GUITAR '20", 0.55, 1.9, '#3a2c2a')]

def fit_text(ctx, s, x, y, size, col, a=1.0, maxw=960):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, x, y, size * min(1.0, maxw / max(1, w)), col, a)

def caps(ctx, t, q1, q2, t1, t2, tend, col2='#ffd27a'):
    a1 = sstep(t1, t1 + 0.4, t) * (1 - sstep(tend, tend + 0.5, t)); a2 = sstep(t2, t2 + 0.45, t) * (1 - sstep(tend, tend + 0.5, t))
    if q1: fit_text(ctx, q1, FW / 2, 330, 66, hexc('#ffffff'), a1)
    if q2: fit_text(ctx, q2, FW / 2, 425, 66, hexc(col2), a2)

def shoe(ctx, x, y, s, a=1.0, f=1, glowk=0.0):
    """tiny baby shoe, toe pointing f, sole at y"""
    if a <= 0: return
    if glowk > 0: glow(ctx, x, y - s * 0.5, s * 3.0, hexc('#fff0b0'), 0.55 * glowk * a)
    ctx.save(); ctx.translate(x, y); ctx.scale(f, 1)
    ctx.new_path(); ctx.move_to(-s * 0.95, 0); ctx.line_to(-s * 0.95, -s * 0.95); ctx.curve_to(-s * 0.6, -s * 1.15, -s * 0.15, -s * 1.05, 0, -s * 0.7)
    ctx.curve_to(s * 0.4, -s * 0.75, s * 1.05, -s * 0.6, s * 1.05, -s * 0.15); ctx.line_to(s * 1.05, 0); ctx.close_path(); setc(ctx, SHOEC, a); ctx.fill()
    rrect(ctx, -s * 1.02, -s * 0.16, s * 2.12, s * 0.22, s * 0.1, hexc('#f6f3ea'), a)
    for k in range(3): line(ctx, [(-s * 0.28 + k * s * 0.2, -s * 0.85 + k * s * 0.06), (-s * 0.02 + k * s * 0.2, -s * 0.66 + k * s * 0.06)], s * 0.08, hexc('#ffffff'), a)
    circle(ctx, s * 0.55, -s * 0.42, s * 0.14, hexc('#ffffff'), 0.5 * a)
    ctx.restore()

def box(ctx, cx, cy, w, h, col, lab, a=1.0, fs=None):
    if a <= 0: return
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 6, hexc(col), a)
    rect(ctx, cx - w / 2, cy - h / 2, w, h * 0.12, mixc(hexc(col), hexc('#000000'), 0.18), a)
    if lab:
        fs = fs or min(30, w * 0.24)
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(fs)
        ex = ctx.text_extents(lab)
        rect(ctx, cx - ex[2] / 2 - 8, cy - fs * 0.55, ex[2] + 16, fs * 1.25, hexc('#f6efe0'), a)
        ctx.move_to(cx - ex[2] / 2 - ex[0], cy + fs * 0.45); ctx.text_path(lab); setc(ctx, hexc('#2a1d14'), a); ctx.fill()

def guitar(ctx, cx, cy, s, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.15)
    rrect(ctx, -s * 0.28, -s * 1.0, s * 0.56, s * 2.0, s * 0.26, hexc('#2d2224'), a)
    circle(ctx, 0, s * 0.55, s * 0.42, hexc('#2d2224'), a); circle(ctx, 0, -s * 0.05, s * 0.34, hexc('#2d2224'), a)
    ctx.restore()
    label_small(ctx, "GUITAR '20", cx, cy + s * 0.2, 26, a)

def label_small(ctx, s, x, y, fs, a=1.0):
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(fs)
    ex = ctx.text_extents(s)
    rect(ctx, x - ex[2] / 2 - 8, y - fs * 0.55, ex[2] + 16, fs * 1.25, hexc('#f6efe0'), a)
    ctx.move_to(x - ex[2] / 2 - ex[0], y + fs * 0.45); ctx.text_path(s); setc(ctx, hexc('#2a1d14'), a); ctx.fill()

# ---------------- scene A: driveway at dawn ----------------
def car_x(t): return kf(t, [(13.1, 0), (14.6, 760)])

def driveway(ctx, t):
    vgrad(ctx, 600, G, hexc('#3b4f86'), hexc('#f2b27a'), 0, FW)
    glow(ctx, 900, G - 160, 260, hexc('#ffd59a'), 0.55); circle(ctx, 900, G - 120, 60, hexc('#ffe2b0'), 0.95)
    for i in range(7):   # far houses
        x = 380 + i * 110; h = 90 + (i * 37) % 60
        rect(ctx, x, G - 150 - h * 0.3, 90, 150 + h * 0.3, hexc('#6a5a7a'), 0.55)
    # tree
    rect(ctx, 470, G - 330, 22, 330, hexc('#5a3e2c'))
    for (dx, dy, r) in ((0, -360, 80), (-60, -320, 60), (60, -320, 62), (0, -290, 64)): circle(ctx, 481 + dx, G + dy, r, hexc('#3f6a4a'))
    # house (left)
    rect(ctx, -20, G - 470, 420, 470, hexc('#e9dcc6'))
    ctx.new_path(); ctx.move_to(-50, G - 460); ctx.line_to(170, G - 640); ctx.line_to(430, G - 460); ctx.close_path(); setc(ctx, hexc('#7a3b33')); ctx.fill()
    rrect(ctx, 260, G - 400, 110, 90, 6, hexc('#ffd88a')); line(ctx, [(315, G - 400), (315, G - 310)], 5, hexc('#e9dcc6')); line(ctx, [(260, G - 355), (370, G - 355)], 5, hexc('#e9dcc6'))
    rect(ctx, DOOR_X - 62, G - 280, 124, 280, hexc('#ffe7b5'))         # open door, warm inside
    rect(ctx, DOOR_X - 62, G - 280, 26, 280, hexc('#5a3a2a'))
    rect(ctx, -20, G - 14, 440, 14, hexc('#b9a68a'))                   # porch step
    # driveway + lawn
    rect(ctx, -20, G, FW + 40, FH - G, hexc('#4e6a46'))
    ctx.new_path(); ctx.move_to(380, G); ctx.line_to(1100, G); ctx.line_to(1100, FH); ctx.line_to(250, FH); ctx.close_path(); setc(ctx, hexc('#8a8a94')); ctx.fill()
    for i in range(6): rect(ctx, 300 + i * 150, G + 120 + i * 40, 90, 8, hexc('#9c9ca6'), 0.6)
    for i in range(9):
        fx_, fy_ = 20 + i * 30, G + 60 + (i % 3) * 26
        line(ctx, [(fx_, fy_ + 30), (fx_, fy_)], 3, hexc('#2f5a36')); circle(ctx, fx_, fy_, 9, hexc(['#f2c14e', '#e86a7a', '#ffffff'][i % 3]))

def car(ctx, t, stacked):
    ox = car_x(t)
    if ox > 700: return
    x0 = 560 + ox; y = G
    bounce = 2 * math.sin(t * 30) if ox > 1 else 0
    ctx.save(); ctx.translate(0, bounce)
    # boxes visible through the open hatch (drawn first)
    rrect(ctx, x0 + 10, y - 230, 460, 170, 40, hexc('#2f6aa8'))           # body
    ctx.new_path(); ctx.move_to(x0 + 70, y - 228); ctx.line_to(x0 + 150, y - 330); ctx.line_to(x0 + 360, y - 330); ctx.line_to(x0 + 430, y - 228); ctx.close_path(); setc(ctx, hexc('#2f6aa8')); ctx.fill()
    ctx.new_path(); ctx.move_to(x0 + 170, y - 238); ctx.line_to(x0 + 196, y - 316); ctx.line_to(x0 + 330, y - 316); ctx.line_to(x0 + 395, y - 238); ctx.close_path(); setc(ctx, hexc('#a9cbe8')); ctx.fill()
    line(ctx, [(x0 + 262, y - 316), (x0 + 262, y - 238)], 6, hexc('#2f6aa8'))
    # cargo (open rear)
    rrect(ctx, x0 + 10, y - 230, 150, 120, 14, hexc('#1e2c40'))
    for (bx, by, w, h, col, lab) in stacked: box(ctx, x0 + bx, y + by, w, h, col, lab, fs=22)
    # open hatch lid
    if ox <= 1:
        ctx.new_path(); ctx.move_to(x0 + 70, y - 330); ctx.line_to(x0 - 20, y - 420); ctx.line_to(x0 - 6, y - 432); ctx.line_to(x0 + 90, y - 334); ctx.close_path(); setc(ctx, hexc('#2a5d95')); ctx.fill()
    else:
        rrect(ctx, x0 + 6, y - 232, 30, 140, 12, hexc('#2a5d95'))
    rect(ctx, x0 + 470, y - 170, 18, 26, hexc('#ffe9a0'))               # headlight
    rect(ctx, x0 + 4, y - 180, 14, 26, hexc('#e04a3a'))                # tail light
    for wx in (x0 + 110, x0 + 380):
        circle(ctx, wx, y - 52, 52, hexc('#1a1a22')); circle(ctx, wx, y - 52, 22, hexc('#b8bcc6'))
        if ox > 1:
            a_ = t * 20; line(ctx, [(wx, y - 52), (wx + 20 * math.cos(a_), y - 52 + 20 * math.sin(a_))], 4, hexc('#6a6e78'))
    ctx.restore()
    if ox > 1:   # exhaust puffs
        for k in range(4):
            ph = (t * 2 + k / 4) % 1
            circle(ctx, x0 - 20 - ph * 80, y - 70 - ph * 30, 10 + ph * 22, hexc('#dfe3ea'), 0.35 * (1 - ph))

def son_drive(t):
    """returns (x, f, carrying-index or None, visible alpha, mode)"""
    # trip 0
    if t < 0.4: return 250, 1, 0, 1, 'stand'
    segs = []
    for i, (ts, lab, w, h, col) in enumerate(TRIPS):
        segs.append((ts, ts + 1.4, DOOR_X + 60, TRUNK - 70, 1, i))       # carry to car
    if t < 1.8: return lerp(DOOR_X + 60, TRUNK - 70, eio((t - 0.4) / 1.4)), 1, 0, 1, 'walk'
    if t < 2.1: return TRUNK - 70, 1, None, 1, 'place'
    if t < 3.3: return lerp(TRUNK - 70, DOOR_X + 60, eio((t - 2.1) / 1.2)), -1, None, 1, 'walk'
    if t < 4.7: return lerp(DOOR_X + 60, TRUNK - 70, eio((t - 3.3) / 1.4)), 1, 1, 1, 'walk'
    if t < 5.0: return TRUNK - 70, 1, None, 1, 'place'
    if t < 6.3: return lerp(TRUNK - 70, DOOR_X, eio((t - 5.0) / 1.3)), -1, None, 1 - sstep(6.0, 6.3, t), 'walk'
    if t < 9.0: return DOOR_X, -1, None, 0, 'stand'
    if t < 10.3: return lerp(DOOR_X, TRUNK - 70, eio((t - 9.0) / 1.3)), 1, 2, sstep(9.0, 9.3, t), 'walk'
    if t < 10.6: return TRUNK - 70, 1, None, 1, 'place'
    if t < 11.2: return lerp(TRUNK - 70, 450, eio((t - 10.6) / 0.6)), -1, None, 1, 'walk'
    if t < 12.4: return 450, -1, None, 1, 'hug'
    if t < 13.1: return lerp(450, 800, eio((t - 12.4) / 0.7)), 1, None, 1 - sstep(12.85, 13.1, t), 'walk'
    return 800, 1, None, 0, 'stand'

def mom_drive(t):
    if t < 6.5: return MOM_X, 1, 'stand'
    if t < 7.5: return lerp(MOM_X, TRUNK - 60, eio((t - 6.5) / 1.0)), 1, 'walk'
    if t < 8.0: return TRUNK - 60, 1, 'place'
    if t < 8.9: return lerp(TRUNK - 60, MOM_X, eio((t - 8.0) / 0.9)), -1, 'walk'
    if t < 10.7: return MOM_X, 1, 'stand'
    if t < 11.2: return lerp(MOM_X, 380, eio((t - 10.7) / 0.5)), 1, 'walk'
    if t < 12.4: return 380, 1, 'hug'
    if t < 13.0: return 380, 1, 'stand'
    return 380, 1, 'wave'

def scene_a(ctx, t):
    driveway(ctx, t)
    stacked = []
    if t > 2.0: stacked.append((85, -158, 120, 90, TRIPS[0][4], "BIKE '12"))
    if t > 4.9: stacked.append((70, -205, 100, 70, TRIPS[1][4], "SOCCER '15"))
    if t > 7.9: stacked.append((132, -122, 34, 26, '#f3d7a6', None))
    car(ctx, t, stacked)
    if 10.5 < t and car_x(t) < 1: guitar(ctx, 640, G - 240, 70, 1)
    # mom
    mx, mf, mmode = mom_drive(t)
    m = dict(x=mx, ground=G, u=MU, f=mf, pose=dict(STAND), coat=MOMC, skirt=True, skirt_len=0.3, buttons=(0, 0), hair=('bun', hexc('#4a2e20')),
             mouth='smile', brow='up')
    if mmode == 'walk': m['pose'] = walk_pose(t * 8, amp=0.8)
    if mmode == 'stand' and t < 6.5:   # holds a mug to her chest
        m['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
        m['brow'] = 'sad' if 3.0 < t < 6.5 else 'up'
    if mmode == 'walk' and 6.5 <= t < 7.5:
        m['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] + 0.7 * sk['u'])); m['mouth'] = 'flat'
    if mmode == 'place':
        m['pose'] = dict(STAND, lean=0.35, head=0.1); m['fa_t'] = (lambda sk: (TRUNK + 72, G - 128)); m['mouth'] = 'flat'
    if mmode == 'hug':
        m['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.1 * sk['u'])); m['ba_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
        m['eyes_closed'] = True; m['brow'] = 'sad'
    if mmode in ('stand', 'wave') and t > 13.0:
        m['brow'] = 'sad'; m['mouth'] = 'smile'
        m['fa_t'] = (lambda sk: (sk['sh'][0] + (0.6 + 0.25 * math.sin(t * 8)) * sk['u'], sk['sh'][1] - 1.3 * sk['u'])) if t < 14.2 else (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
    s = son_drive(t)
    sx, sf, carry, sa, mode = s
    d = dict(x=sx, ground=G, u=SU, f=sf, pose=dict(STAND), coat=SONC, skirt=False, buttons=(0, 0), hair=('short', hexc('#2a1a12')), mouth='smile', brow='up', alpha=sa)
    if mode == 'walk': d['pose'] = walk_pose(t * 7.5, amp=0.9)
    if carry is not None:
        ts, lab, w, h, col = TRIPS[carry]
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * (0.7 if carry < 2 else 0.95) * sk['u'], sk['sh'][1] + (1.0 if carry < 2 else 0.55) * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.75 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        if carry == 2:
            d['front_extra'] = (lambda c_, sk: guitar(c_, sk['sh'][0] + sk['f'] * 0.95 * sk['u'], sk['sh'][1] + 0.2 * sk['u'], 66, sa))
        else:
            d['front_extra'] = (lambda c_, sk: box(c_, sk['sh'][0] + sk['f'] * 1.1 * sk['u'], sk['sh'][1] + 0.5 * sk['u'], w * SU, h * SU, col, lab, sa, fs=26))
    if mode == 'place':
        d['pose'] = dict(STAND, lean=0.3, head=0.1); d['fa_t'] = (lambda sk: (TRUNK + 40, G - 160))
    if mode == 'hug':
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.25 * sk['u'])); d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.85 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
        d['pose'] = dict(STAND, lean=0.12, head=0.25); d['eyes_closed'] = True
    if sa > 0.01:
        if mode == 'hug': msk = draw_figure(ctx, alive(m, t, 2)); ssk = draw_figure(ctx, alive(d, t, 1))
        else: ssk = draw_figure(ctx, alive(d, t, 1)); msk = draw_figure(ctx, alive(m, t, 2))
    else:
        msk = draw_figure(ctx, alive(m, t, 2))
    if t < 6.5:   # mug
        h = msk['hand_f']; rrect(ctx, h[0] - 4, h[1] - 22, 26, 30, 5, hexc('#f4f1ea')); line(ctx, [(h[0] + 22, h[1] - 16), (h[0] + 30, h[1] - 6)], 4, hexc('#f4f1ea'))
        for k in range(2):
            ph = (t * 0.8 + k * 0.5) % 1; circle(ctx, h[0] + 9 + 6 * math.sin(ph * 6), h[1] - 30 - ph * 40, 5 + ph * 5, hexc('#ffffff'), 0.3 * (1 - ph))
    if 6.5 <= t < 7.95:   # the tiny secret box in her hand
        h = msk['hand_f']; box(ctx, h[0] + 8, h[1] - 6, 34, 26, '#f3d7a6', None)
        heart(ctx, h[0] + 8, h[1] - 8, 7, hexc('#d1342f'))
    if 14.2 < t: tear_drops(ctx, msk, t - 14.2, rate=1.5)
    if 11.4 < t < 13.2:
        bubble(ctx, msk['head'][0] - 10, msk['head'][1] - 60, ["I'm fine. Go!"], sstep(11.4, 11.6, t) * (1 - sstep(13.0, 13.2, t)), fs=42)

# ---------------- scene B: dorm room, night ----------------
def dorm_bg(ctx, t, ox=0, pennant=True):
    vgrad(ctx, 600, G, hexc('#2a2f52'), hexc('#3a3a62'), -200, FW + 200)
    # window with night city
    wx, wy = 600 + ox, 700
    rrect(ctx, wx, wy, 330, 300, 8, hexc('#0c1430'))
    for i in range(14):
        bx = wx + 10 + (i * 47) % 310; bh = 60 + (i * 53) % 120
        rect(ctx, bx, wy + 300 - bh, 36, bh, hexc('#1c2448'))
        for j in range(3):
            if (i + j) % 2: rect(ctx, bx + 8, wy + 300 - bh + 12 + j * 26, 8, 10, hexc('#ffd88a'), 0.8)
    circle(ctx, wx + 260, wy + 60, 28, hexc('#f6f0d8'))
    for k in (wx, wx + 165 - 4, wx + 326): rect(ctx, k - 4 if k == wx else k, wy, 8, 300, hexc('#c8c0b0'))
    rect(ctx, wx, wy - 4, 330, 8, hexc('#c8c0b0')); rect(ctx, wx, wy + 296, 330, 10, hexc('#c8c0b0'))
    # pennant
    if pennant:
      ctx.new_path(); ctx.move_to(130 + ox, 840); ctx.line_to(470 + ox, 880); ctx.line_to(130 + ox, 920); ctx.close_path(); setc(ctx, hexc('#a3202f')); ctx.fill()
      ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(32)
      ctx.move_to(150 + ox, 892); ctx.text_path("FRESHMAN 2026"); setc(ctx, hexc('#fff3dc')); ctx.fill()
    # floor + bed
    rect(ctx, -200, G, FW + 400, FH - G, hexc('#4a3a32'))
    for i in range(10): rect(ctx, -200 + i * 150, G, 4, FH - G, hexc('#3a2c26'), 0.6)
    ctx.new_path(); ctx.save(); ctx.translate(560 + ox, G + 90); ctx.scale(380, 60); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a5a8a'), 0.7); ctx.fill()
    rrect(ctx, 20 + ox, G - 190, 500, 40, 10, hexc('#e9e4d8')); rect(ctx, 20 + ox, G - 150, 500, 150, hexc('#5a4a72'))
    rrect(ctx, 40 + ox, G - 230, 120, 50, 18, hexc('#ffffff'))
    # desk lamp glow
    warmglow(ctx, 900 + ox, G - 320, 380, 0.16)

def scene_b(ctx, t):
    dorm_bg(ctx, t)
    # unopened boxes on the floor
    box(ctx, 860, G - 60, 160, 120, '#c9a06a', "BIKE '12", fs=24)
    box(ctx, 880, G - 165, 130, 90, '#b88d5a', "SOCCER '15", fs=22)
    k = t - CUT1
    sx = kf(k, [(0, 700), (1.2, 560)])
    d = dict(x=sx, ground=G, u=SU, f=-1, pose=dict(STAND), coat=SONC, skirt=False, buttons=(0, 0), hair=('short', hexc('#2a1a12')), mouth='flat', brow='flat')
    if k < 1.2: d['pose'] = walk_pose(t * 7, amp=0.7)
    open_k = sstep(2.1, 2.5, k)
    if k >= 1.2:   # holds the small box in both hands, looks down at it
        d['pose'] = dict(STAND, head=0.35, lean=0.08)
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.15 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.85 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
        d['mouth'] = 'o' if open_k > 0.5 else 'flat'; d['brow'] = 'up' if open_k > 0.5 else 'flat'
    sk = draw_figure(ctx, alive(d, t, 1))
    if k >= 1.2:
        bx, by = sk['sh'][0] - 1.25 * SU, sk['sh'][1] + 1.0 * SU
        box(ctx, bx, by, 90, 64, '#f3d7a6', None)
        heart(ctx, bx, by - 4, 12, hexc('#d1342f'), 1 - open_k)
        if open_k > 0:
            ctx.save(); ctx.translate(bx - 45, by - 32); ctx.rotate(-1.2 * open_k); rect(ctx, 0, -8, 90, 10, hexc('#e8c690')); ctx.restore()
            rise = eout(sstep(2.3, 3.2, k))
            shoe(ctx, bx - 10, by - 30 - 40 * rise, 26, 1, -1, glowk=rise)
    if 0.0 < k < 2.2:   # label on the box while closed
        if k >= 1.2:
            label_small(ctx, "FROM MOM", sk['sh'][0] - 1.25 * SU - 130, sk['sh'][1] + 0.95 * SU, 30, sstep(1.3, 1.6, k) * (1 - sstep(2.0, 2.2, k)))

def note(ctx, t):
    k = t - CUT1
    na = sstep(3.4, 3.8, k) * (1 - sstep(7.0, 7.2, k))
    if na > 0:
        ctx.new_path(); ctx.rectangle(0, 600, FW, FH - 600); ctx.set_source_rgba(0.02, 0.02, 0.05, 0.6 * na); ctx.fill()
        ctx.save(); ctx.translate(FW / 2, 930); ctx.rotate(-0.025); ctx.scale(0.9 + 0.1 * na, 0.9 + 0.1 * na)
        rrect(ctx, -400, -250, 800, 500, 14, hexc('#fbf5e6'), na)
        for i in range(7): rect(ctx, -360, -160 + i * 62, 720, 2, hexc('#b9cde0'), 0.6 * na)
        lines = ["You took your first steps", "toward me.", "Now go walk toward your dreams.", "I kept the other shoe.", "Bring it home sometimes.", "- Mom"]
        ctx.select_font_face(FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL)
        for i, s in enumerate(lines):
            la = na * sstep(3.6 + i * 0.35, 3.9 + i * 0.35, k)
            ctx.set_font_size(40 if i < 5 else 44)
            ex = ctx.text_extents(s)
            x = -ex[2] / 2 - ex[0] if i < 5 else 360 - ex[2]
            ctx.move_to(x, -175 + i * 62); setc(ctx, hexc('#24305a') if i != 3 else hexc('#b0283a'), la); ctx.show_text(s)
        shoe(ctx, -300, 225, 30, na, 1)
        ctx.restore()

# ---------------- scene C: split screen ----------------
def home_bg(ctx, t):
    vgrad(ctx, 600, G, hexc('#5a3a3a'), hexc('#7a5040'), 0, FW)
    wx, wy = 600, 960
    rrect(ctx, wx, wy, 360, 330, 8, hexc('#10183a'))
    circle(ctx, wx + 280, wy + 70, 26, hexc('#f6f0d8'))
    for i in range(10): star(ctx, wx + 30 + (i * 71) % 300, wy + 40 + (i * 53) % 200, 4, hexc('#ffffff'), 0.7)
    rect(ctx, wx + 176, wy, 8, 330, hexc('#e9dcc6')); rect(ctx, wx, wy + 160, 360, 8, hexc('#e9dcc6'))
    ctx.new_path(); ctx.rectangle(wx, wy, 360, 330); ctx.set_line_width(12); setc(ctx, hexc('#e9dcc6')); ctx.stroke()
    # a photo frame on the wall: little boy
    rrect(ctx, 700, G - 260, 70, 86, 6, hexc('#d9a441')); rect(ctx, 708, G - 252, 54, 70, hexc('#9fd3ff'))
    circle(ctx, 735, G - 226, 10, HEAD); line(ctx, [(735, G - 216), (735, G - 194)], 5, BODY)
    rect(ctx, 0, G, FW, FH - G, hexc('#5a3e2c'))
    warmglow(ctx, 760, G - 300, 380, 0.14)

def scene_c(ctx, t):
    k = t - CUT2
    sep = 540
    # left: son on his dorm bed
    ctx.save(); ctx.new_path(); ctx.rectangle(0, 0, sep, FH); ctx.clip(); ctx.translate(270, G); ctx.scale(1.6, 1.6); ctx.translate(-290, -G)
    dorm_bg(ctx, t, ox=0, pennant=False)
    d = dict(x=300, ground=G, u=SU, f=1, pose=dict(STAND, bl=(1.5, 1.5), fl=(1.42, 1.42), lean=0.05, head=0.25), hip=(300, G - 150 - 0.3 * SU), coat=SONC,
             skirt=False, buttons=(0, 0), hair=('short', hexc('#2a1a12')), mouth='smile', brow='sad')
    d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
    d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
    ssk = draw_figure(ctx, alive(d, t, 1))
    tear_drops(ctx, ssk, k, rate=1.3)
    hs = ssk['hand_f']; shoe(ctx, hs[0] + 8, hs[1] + 6, 24, 1, 1, glowk=0.7 + 0.3 * math.sin(t * 3))
    hs = ctx.user_to_device(hs[0] + 8, hs[1] - 8)
    ctx.restore()
    # right: mom at her window
    ctx.save(); ctx.new_path(); ctx.rectangle(sep, 0, FW - sep, FH); ctx.clip(); ctx.translate(810, G); ctx.scale(1.6, 1.6); ctx.translate(-830, -G)
    home_bg(ctx, t)
    m = dict(x=870, ground=G, u=MU, f=-1, pose=dict(STAND, head=0.2), coat=MOMC, skirt=True, skirt_len=0.3, buttons=(0, 0), hair=('bun', hexc('#4a2e20')),
             mouth='smile', brow='sad')
    m['fa_t'] = (lambda sk: (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
    m['ba_t'] = (lambda sk: (sk['sh'][0] - 0.35 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
    msk = draw_figure(ctx, alive(m, t, 2))
    tear_drops(ctx, msk, k + 0.4, rate=1.1)
    hm = msk['hand_f']; shoe(ctx, hm[0] - 8, hm[1] + 6, 22, 1, -1, glowk=0.7 + 0.3 * math.sin(t * 3 + 1))
    hm = ctx.user_to_device(hm[0] - 8, hm[1] - 8)
    ctx.restore()
    line(ctx, [(sep, 720), (sep, FH)], 6, hexc('#f6efe0'), 0.9)
    # golden thread between the two shoes
    q = sstep(0.8, 2.2, k)
    if q > 0:
        A = hs; B = hm
        ctx.new_path(); n = 40
        for i in range(int(n * q) + 1):
            s_ = i / n; x, y = bez(A, B, s_, 140)
            y += 6 * math.sin(s_ * 12 + t * 3)
            (ctx.move_to if i == 0 else ctx.line_to)(x, y)
        ctx.set_line_width(5); setc(ctx, hexc('#ffd27a'), 0.9); ctx.stroke()
        for j in range(3):
            ph = (t * 0.4 + j / 3) % 1
            if ph < q: x, y = bez(A, B, ph, 140); heart(ctx, x, y - 4, 12, hexc('#ff8fa3'), 0.8)

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    # gentle push-in per scene
    if t < CUT1: z, fx, fy = lerp(1.15, 1.22, t / CUT1), 500, G + 60
    elif t < CUT2: z, fx, fy = lerp(1.28, 1.36, (t - CUT1) / (CUT2 - CUT1)), 560, G + 60
    else: z, fx, fy = 1.0, 540, G
    ctx.save(); ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx, -fy)
    if t < CUT1 + 0.3: scene_a(ctx, min(t, CUT1 + 0.3))
    if t >= CUT1 and t < CUT2 + 0.3:
        if t < CUT1 + 0.3:
            ctx.push_group(); scene_b(ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(sstep(CUT1, CUT1 + 0.3, t))
        else: scene_b(ctx, t)
    if t >= CUT2:
        ctx.push_group(); scene_c(ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(sstep(CUT2, CUT2 + 0.3, t))
    ctx.restore()
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.95); gr.add_color_stop_rgba(0.82, 0.02, 0.02, 0.05, 0.8); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    if CUT1 < t < CUT2: note(ctx, t)
    caps(ctx, t, "18 YEARS. ONE CAR.", "MOM JUST WATCHED.", 0.0, 1.2, 5.7)
    caps(ctx, t, "WHEN HE WENT BACK INSIDE...", "SHE HID ONE MORE BOX.", 6.3, 7.2, 10.2)
    caps(ctx, t, "SHE SAID SHE WAS FINE.", "SHE WASN'T.", 10.8, 12.9, 14.5, col2='#ff8a7a')
    caps(ctx, t, "THAT NIGHT. 300 MILES AWAY.", "A BOX HE DIDN'T PACK.", 15.1, 15.9, 17.9)
    a = sstep(18.2, 18.6, t) * (1 - sstep(21.6, 22.0, t))
    fit_text(ctx, "ONE BABY SHOE. AND A NOTE.", FW / 2, 380, 66, hexc('#ffffff'), a)
    caps(ctx, t, "HE HAS ONE.", "SHE KEPT THE OTHER.", 22.3, 23.0, 24.6)
    if t > 25.0:
        thesis(ctx, t, 25.1, "SHE TAUGHT YOU TO WALK...", "SO YOU COULD", "WALK AWAY.", "Call the one who let you go.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
W, H = FW, FH
