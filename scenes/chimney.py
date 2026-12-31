from kit import *

# THE HOUSE WITHOUT SMOKE – every chimney on a snowy street smokes except one. A young worker drives
# past it three nights in a row; on the fourth he stops, stacks a whole wall of firewood in silence and
# leaves a matchbox with a note "From the street." She lights it – her smoke rises as a heart the whole
# street can see.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ch', 15.0)

FL = 1402            # sidewalk / house base
ROAD = 1560          # truck ground
NIGHTS = [(4.8, 'MONDAY'), (6.55, 'TUESDAY'), (8.3, 'WEDNESDAY')]
NSEG = 1.75
ZOOM = 10.05         # window close-up
THU = 12.6           # Thursday
STOP = 13.4
DROPS = [13.95, 14.75, 15.55]
NOTE_T = 16.1
TRUCK_GO = 17.5
DOOR = 17.85
FIRE = 21.1
HEART = 21.6
THESIS = 25.1

HX0, HX1 = 560, 880                    # her house
WIN = (700, 1215, 150, 120)            # x, y, w, h
DOORX = (600, 665); DOOR_TOP = 1262
CHIM = (795, 830, 1060)                # chimney x0, x1, top
RACK = (440, 556)
TRUCK_X = 560
WORKC = hexc('#c96a2b'); WIDC = hexc('#7d5ba6')

def snowfall(ctx, t, x0, x1, y0, y1, n=70, seed=1, a=0.85, sz=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        sx = rnd.uniform(x0, x1); sp = rnd.uniform(30, 70); ph = rnd.uniform(0, 1)
        y = y0 + ((ph * (y1 - y0) + t * sp) % (y1 - y0))
        x = sx + 12 * math.sin(t * 1.3 + i)
        circle(ctx, x, y, rnd.uniform(2, 4.5) * sz, hexc('#ffffff'), a * rnd.uniform(0.5, 1))

def smoke_stream(ctx, x, y, t, a=1.0, seed=0, h=190, col='#c9cfdc'):
    if a <= 0: return
    for k in range(9):
        ph = (t * 0.32 + k / 9 + seed * 0.13) % 1
        xx = x + 10 * math.sin(ph * 5 + k + seed) + ph * 50
        circle(ctx, xx, y - ph * h, 7 + ph * 24, hexc(col), 0.34 * a * (1 - ph) * sstep(0, 0.12, ph))

def house(ctx, x0, x1, base, wall_h, roof_h, wall, roofc, chim_x, wins, t, smoke=True, door=None, seed=0, heads=0.0):
    top = base - wall_h; cx = (x0 + x1) / 2
    # chimney behind roof
    rect(ctx, chim_x - 16, top - roof_h - 10, 32, roof_h + 20, hexc('#5a3a32'))
    rect(ctx, chim_x - 20, top - roof_h - 16, 40, 10, hexc('#4a2e28'))
    rect(ctx, chim_x - 20, top - roof_h - 20, 40, 6, hexc('#eef3ff'))
    if smoke: smoke_stream(ctx, chim_x, top - roof_h - 24, t, 1.0, seed)
    rect(ctx, x0, top, x1 - x0, wall_h, hexc(wall))
    for k in range(int(wall_h / 22)): rect(ctx, x0, top + 10 + k * 22, x1 - x0, 2, hexc('#000000'), 0.12)
    ctx.new_path(); ctx.move_to(x0 - 22, top + 4); ctx.line_to(cx, top - roof_h); ctx.line_to(x1 + 22, top + 4); ctx.close_path(); setc(ctx, hexc(roofc)); ctx.fill()
    line(ctx, [(x0 - 22, top + 2), (cx, top - roof_h - 2), (x1 + 22, top + 2)], 12, hexc('#f2f6ff'))
    for (wx, wy, ww, wh) in wins:
        rect(ctx, wx - 5, wy - 5, ww + 10, wh + 10, hexc('#2a1c18'))
        rect(ctx, wx, wy, ww, wh, hexc('#ffc46a'))
        glow(ctx, wx + ww / 2, wy + wh / 2, ww * 1.1, hexc('#ffb347'), 0.35)
        line(ctx, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 4, hexc('#2a1c18')); line(ctx, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], 4, hexc('#2a1c18'))
        if heads > 0:   # neighbours come to the window to look
            circle(ctx, wx + ww * 0.3, wy + wh * 0.55, wh * 0.26, hexc('#3a2418'), heads)
            rect(ctx, wx + ww * 0.3 - wh * 0.3, wy + wh * 0.75, wh * 0.6, wh * 0.3, hexc('#3a2418'), heads)
        rect(ctx, wx - 8, wy + wh + 4, ww + 16, 8, hexc('#f2f6ff'))
    if door:
        rect(ctx, door[0], base - door[1], 56, door[1], hexc('#3b2a22'))
        circle(ctx, door[0] + 46, base - door[1] / 2, 4, hexc('#d9a441'))

def backrow(ctx, t):
    ctx.new_path(); ctx.move_to(-300, 1120)
    for x in range(-300, 1400, 60): ctx.line_to(x, 1010 + 40 * math.sin(x * 0.004 + 1.0))
    ctx.line_to(1400, 1400); ctx.line_to(-300, 1400); ctx.close_path(); setc(ctx, hexc('#cfd8ea')); ctx.fill()
    for i, (x, b) in enumerate([(60, 1030), (300, 1010), (520, 1000), (760, 1010), (1000, 1035)]):
        s = 0.42
        house(ctx, x - 70, x + 70, b + 20, 230 * s, 120 * s, ['#4a5a7a', '#5a4a6a', '#4a6a6a', '#6a5a4a', '#4a4a6a'][i], '#2a2f45',
              x + 32, [(x - 40, b + 20 - 70, 26, 22), (x + 12, b + 20 - 70, 26, 22)], t, True, seed=i + 3)

def sky(ctx, t):
    vgrad(ctx, -900, 1050, hexc('#060a1c'), hexc('#2a3566'), -600, 1700)
    rnd = random.Random(9)
    for i in range(70):
        x = rnd.uniform(-300, 1400); y = rnd.uniform(-800, 900)
        circle(ctx, x, y, rnd.uniform(1, 2.6), hexc('#ffffff'), 0.4 + 0.4 * math.sin(t * 2 + i))
    circle(ctx, 150, 790, 46, hexc('#f4efd8')); glow(ctx, 150, 790, 160, hexc('#f4efd8'), 0.18)
    
def logs_pos():
    out = []
    for r in range(7):
        for c in range(5):
            out.append((RACK[0] + 12 + c * 23 + (6 if r % 2 else 0) * 0, FL - 12 - r * 22))
    return out
LOGS = logs_pos()

def log_end(ctx, x, y, r=11.5, a=1.0):
    circle(ctx, x, y, r, hexc('#6e4424'), a); circle(ctx, x, y, r * 0.75, hexc('#c8915a'), a)
    ctx.new_path(); ctx.arc(x, y, r * 0.45, 0, 6.3); ctx.set_line_width(1.5); setc(ctx, hexc('#8a5a32'), a); ctx.stroke()
    circle(ctx, x, y, r * 0.12, hexc('#6e4424'), a)

def stack_n(t):
    n = 0
    for i, d in enumerate(DROPS):
        if t >= d: n = [12, 24, 35][i]
    return n

def rack(ctx, t):
    x0, x1 = RACK
    rect(ctx, x0 - 6, 1205, 8, FL - 1205, hexc('#4a3020')); rect(ctx, x1 - 2, 1205, 8, FL - 1205, hexc('#4a3020'))
    ctx.new_path(); ctx.move_to(x0 - 18, 1215); ctx.line_to(x1 + 18, 1195); ctx.line_to(x1 + 18, 1207); ctx.line_to(x0 - 18, 1227); ctx.close_path(); setc(ctx, hexc('#5a3a26')); ctx.fill()
    line(ctx, [(x0 - 18, 1211), (x1 + 18, 1191)], 9, hexc('#f2f6ff'))
    rect(ctx, x0, 1222, x1 - x0, FL - 1222, hexc('#1a1416'), 0.55)
    n = stack_n(t)
    for i in range(n):
        x, y = LOGS[i]
        born = DROPS[0] if i < 12 else (DROPS[1] if i < 24 else DROPS[2])
        k = sstep(born, born + 0.18, t)
        log_end(ctx, x, y + (1 - k) * -14, 11.5, k)
    if n < 3:   # empty rack: a little drift of snow
        ctx.new_path(); ctx.move_to(x0, FL); ctx.curve_to(x0 + 30, FL - 26, x1 - 30, FL - 18, x1, FL); ctx.close_path(); setc(ctx, hexc('#e8eefc')); ctx.fill()

def interior(ctx, t, present=True):
    wx, wy, ww, wh = WIN
    warm = sstep(FIRE, FIRE + 0.8, t)
    ctx.save(); ctx.new_path(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    rect(ctx, wx, wy, ww, wh, mixc(hexc('#1b2440'), hexc('#7a3e1c'), warm))
    if warm > 0:
        fl = 0.8 + 0.2 * math.sin(t * 13) * math.sin(t * 7.3)
        glow(ctx, wx + 10, wy + wh - 20, 150, hexc('#ff9a3c'), 0.7 * warm * fl)
    # photo on the wall: two small heads
    rect(ctx, 764, 1228, 30, 24, hexc('#c9a46a')); rect(ctx, 767, 1231, 24, 18, hexc('#e8dcc0'))
    circle(ctx, 774, 1240, 4, hexc('#3d86f0')); circle(ctx, 784, 1240, 4, hexc('#3d86f0'))
    # table + candle
    rect(ctx, 776, 1308, 34, 5, hexc('#5a3a26')); rect(ctx, 790, 1313, 5, 30, hexc('#5a3a26'))
    tip = candle(ctx, 793, 1308, 14 - 4 * sstep(0, 12, t), 9)
    if warm < 1: flame(ctx, tip[0], tip[1] + 3, 0.45 * (1 - warm * 0.3), t, 1)
    glow(ctx, 793, 1294, 46, hexc('#ffd27a'), 0.3)
    # his empty chair
    rect(ctx, 832, 1278, 6, 50, hexc('#6a4a32')); rect(ctx, 816, 1318, 22, 6, hexc('#6a4a32'))
    # her chair
    rect(ctx, 716, 1274, 6, 56, hexc('#6a4a32')); rect(ctx, 716, 1318, 34, 6, hexc('#6a4a32'))
    if present:
        d = dict(x=0, ground=0, hip=(740, 1316), u=26, f=1, pose=dict(lean=0.12 - 0.08 * warm, head=0.05, bl=(1.45, 1.45), fl=(1.5, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)),
                 coat=WIDC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', GREY), glasses=True,
                 mouth='smile' if warm > 0.5 else 'flat', brow='up' if warm > 0.5 else 'sad')
        d['fa_t'] = (lambda sk: (786, 1300)); d['ba_t'] = (lambda sk: (782, 1304))
        sk = draw_figure(ctx, alive(d, t, 2))
        shawl(ctx, sk)
        if warm < 0.5:
            ph = (t * 0.7) % 1
            hx, hy = sk['head']
            circle(ctx, hx + 14 + ph * 16, hy + 6 - ph * 6, 3 + ph * 6, hexc('#e8eefc'), 0.5 * (1 - ph))
    ctx.restore()
    # frost + frame
    for (cx, cy) in ((wx, wy), (wx + ww, wy)):
        glow(ctx, cx, cy, 40, hexc('#e8f2ff'), 0.5 * (1 - warm))
    ctx.new_path(); ctx.rectangle(wx - 4, wy - 4, ww + 8, wh + 8); ctx.set_line_width(8); setc(ctx, hexc('#2a1c18')); ctx.stroke()
    rect(ctx, wx - 10, wy + wh + 4, ww + 20, 9, hexc('#f2f6ff'))
    if warm > 0: warmglow(ctx, wx + ww / 2, wy + wh / 2, 210, 0.22 * warm)

def shawl(ctx, sk, a=1.0):
    sh = sk['sh']; u = sk['u']; f = sk['f']
    ctx.new_path(); ctx.move_to(sh[0] - 0.42 * u, sh[1] - 0.02 * u); ctx.line_to(sh[0] + 0.42 * u, sh[1] - 0.02 * u)
    ctx.line_to(sh[0] + f * 0.05 * u, sh[1] + 0.75 * u); ctx.close_path(); setc(ctx, hexc('#c26a7a'), a); ctx.fill()

def her_house(ctx, t):
    base = FL; top = 1180; cx = (HX0 + HX1) / 2
    lit = sstep(FIRE, FIRE + 0.6, t)
    rect(ctx, CHIM[0], CHIM[2], CHIM[1] - CHIM[0], 130, hexc('#5a3a32'))
    rect(ctx, CHIM[0] - 4, CHIM[2] - 6, CHIM[1] - CHIM[0] + 8, 10, hexc('#4a2e28'))
    rect(ctx, CHIM[0] - 4, CHIM[2] - 10, CHIM[1] - CHIM[0] + 8, 6, hexc('#eef3ff'))
    if lit < 1:   # frost on the cold chimney
        for k in range(4): line(ctx, [(CHIM[0] + 4 + k * 8, CHIM[2] + 6), (CHIM[0] + 4 + k * 8, CHIM[2] + 18 + 6 * (k % 2))], 3, hexc('#dfeaff'), 0.8 * (1 - lit))
    rect(ctx, HX0, top, HX1 - HX0, base - top, mixc(hexc('#4a5672'), hexc('#6a5a58'), lit))
    for k in range(10): rect(ctx, HX0, top + 10 + k * 22, HX1 - HX0, 2, hexc('#000000'), 0.12)
    ctx.new_path(); ctx.move_to(HX0 - 24, top + 4); ctx.line_to(cx, 1060); ctx.line_to(HX1 + 24, top + 4); ctx.close_path(); setc(ctx, hexc('#2c2f44')); ctx.fill()
    line(ctx, [(HX0 - 24, top + 2), (cx, 1058), (HX1 + 24, top + 2)], 14, hexc('#f2f6ff'))
    # icicles
    for k in range(9):
        x = HX0 - 10 + k * 40; ln = 10 + 9 * ((k * 7) % 3)
        ctx.new_path(); ctx.move_to(x - 4, top + 6); ctx.line_to(x + 4, top + 6); ctx.line_to(x, top + 6 + ln * (1 - 0.6 * lit)); ctx.close_path(); setc(ctx, hexc('#dfeaff'), 0.9); ctx.fill()
    interior(ctx, t, present=(t < DOOR + 0.2 or t > FIRE - 0.1))
    # door
    o = sstep(DOOR, DOOR + 0.35, t) * (1 - sstep(20.7, 21.0, t))
    x0, x1 = DOORX
    rect(ctx, x0 - 6, DOOR_TOP - 6, x1 - x0 + 12, base - DOOR_TOP + 6, hexc('#2a1c18'))
    rect(ctx, x0, DOOR_TOP, x1 - x0, base - DOOR_TOP, hexc('#141a2c'))
    if o > 0: glow(ctx, (x0 + x1) / 2, base - 40, 60, hexc('#ffd27a'), 0.25 * o)
    dw = (x1 - x0) * (1 - 0.82 * o)
    rect(ctx, x0, DOOR_TOP, dw, base - DOOR_TOP, hexc('#6a3a2a'))
    if dw > 30:
        rect(ctx, x0 + 8, DOOR_TOP + 12, dw - 16, 36, hexc('#5a2e20')); rect(ctx, x0 + 8, DOOR_TOP + 62, dw - 16, 50, hexc('#5a2e20'))
        circle(ctx, x0 + dw - 9, base - 64, 4, hexc('#d9a441'))
    rect(ctx, x0 - 16, base - 8, x1 - x0 + 32, 8, hexc('#d8e0f0'))

def note_box(ctx, t):
    if t < NOTE_T + 0.25 or t > 19.05: return
    x, y = 648, FL - 6
    rrect(ctx, x - 13, y - 9, 26, 9, 2, hexc('#d1342f')); rect(ctx, x - 13, y - 9, 6, 9, hexc('#6a3a2a'))
    rect(ctx, x - 4, y - 24, 20, 15, hexc('#fff8e6'))
    line(ctx, [(x - 1, y - 19), (x + 12, y - 19)], 1.5, hexc('#555555')); line(ctx, [(x - 1, y - 14), (x + 9, y - 14)], 1.5, hexc('#555555'))

def truck_x(t):
    for (t0, lab) in NIGHTS:
        if t0 <= t < t0 + NSEG:
            k = t - t0
            return kf(k, [(0, -260), (0.55, 560), (1.15, 760), (NSEG, 1420)]), 1.0 if 0.45 < k < 1.2 else 0.0, 0.4 < k < 1.25
    if THU <= t < TRUCK_GO: return kf(t, [(THU, -260), (STOP, TRUCK_X)]), 1.0 if t < STOP + 0.1 else 0.3, False
    if t >= TRUCK_GO: return kf(t, [(TRUCK_GO, TRUCK_X), (18.6, 1000)]), 1.0 if t > 18.3 else 0.0, t > 22.3
    return None, 0, False

def truck(ctx, t, x, brake, look):
    g = ROAD
    # headlight beam
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(x + 150, 0, x + 520, 0); gr.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35); gr.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
    ctx.new_path(); ctx.move_to(x + 150, g - 62); ctx.line_to(x + 520, g - 110); ctx.line_to(x + 520, g + 10); ctx.line_to(x + 150, g - 44); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    rrect(ctx, x - 160, g - 82, 160, 52, 6, hexc('#b83a2e'))          # bed
    rect(ctx, x - 160, g - 86, 160, 8, hexc('#8a2a22'))
    # logs in the bed
    left = 35 - stack_n(t) if t > THU else 0
    for i in range(left):
        c = i % 6; r = i // 6
        log_end(ctx, x - 140 + c * 24, g - 92 - r * 18, 10.5)
    rrect(ctx, x - 4, g - 140, 112, 112, 14, hexc('#c4443a'))           # cab
    rrect(ctx, x + 96, g - 86, 62, 58, 10, hexc('#c4443a'))             # hood
    rect(ctx, x - 160, g - 46, 318, 14, hexc('#2a2a33'))
    # driver
    wx0, wy0 = x + 14, g - 128
    rect(ctx, wx0, wy0, 80, 48, hexc('#1d2740'))
    ctx.save(); ctx.new_path(); ctx.rectangle(wx0, wy0, 80, 48); ctx.clip()
    f = -1 if look else 1
    d = dict(x=0, ground=0, hip=(x + 48, g - 50), u=26, f=f, pose=dict(lean=0.0, head=-0.12 if look else 0.0, bl=(1.45, 1.45), fl=(1.5, 1.5), ba=(0.6, 0.6), fa=(0.7, 0.9)),
             coat=WORKC, skirt=False, buttons=(0, 0), hat='beanie', mouth='flat', brow='sad' if look else 'flat')
    draw_figure(ctx, d)
    ctx.restore()
    rect(ctx, wx0, wy0, 80, 48, hexc('#9fb7e0'), 0.12)
    for wxp in (x - 100, x + 100):
        circle(ctx, wxp, g - 26, 26, hexc('#141418')); circle(ctx, wxp, g - 26, 12, hexc('#9aa0aa'))
    circle(ctx, x + 152, g - 56, 8, hexc('#fff6d6')); glow(ctx, x + 152, g - 56, 40, hexc('#fff6d6'), 0.6)
    rect(ctx, x - 164, g - 76, 8, 16, hexc('#ff3b3b') if brake > 0 else hexc('#7a1a1a'))
    if brake > 0: glow(ctx, x - 160, g - 68, 55, hexc('#ff3b3b'), 0.55 * brake)

PATH = []   # worker keys: (t, x, ground)
B = (380, ROAD); R = (480, FL); NOTE_P = (620, FL)
for d in DROPS:
    PATH += [(d - 0.36, B[0], B[1]), (d, R[0], R[1]), (d + 0.1, R[0], R[1]), (d + 0.4, B[0], B[1])]
PATH[-1] = (DROPS[-1] + 0.15, R[0], R[1])
PATH = [(STOP + 0.1, B[0], B[1])] + PATH + [(15.75, R[0], R[1]), (16.1, NOTE_P[0], NOTE_P[1]), (16.65, NOTE_P[0], NOTE_P[1]), (17.2, B[0], B[1])]

def wpos(t):
    if t <= PATH[0][0]: return PATH[0][1], PATH[0][2], 0.0, 1
    for (t0, x0, g0), (t1, x1, g1) in zip(PATH, PATH[1:]):
        if t <= t1:
            k = (t - t0) / max(1e-6, t1 - t0)
            mv = abs(x1 - x0) > 1
            return lerp(x0, x1, k), lerp(g0, g1, k), (1.0 if mv else 0.0), (1 if x1 > x0 else -1) if mv else 0
    return PATH[-1][1], PATH[-1][2], 0.0, 1

def worker(ctx, t):
    if not (STOP + 0.05 < t < 17.45): return
    a = sstep(STOP + 0.05, STOP + 0.3, t) * (1 - sstep(17.2, 17.45, t))
    x, g, mv, dirn = wpos(t)
    f = dirn if dirn else (-1 if abs(x - R[0]) < 2 else 1)
    carrying = any(d - 0.4 < t < d for d in DROPS)
    bend = 16.15 < t < 16.65
    pose = walk_pose(t * 9, amp=0.8) if mv else dict(STAND)
    if bend: pose = dict(STAND, lean=0.75, head=0.2, bl=(-0.2, 0.5), fl=(0.5, 0.9))
    d = dict(x=x, ground=g, u=34, f=f, pose=pose, coat=WORKC, skirt=False, buttons=(0, 0), hat='beanie', mouth='flat', brow='flat', alpha=a)
    if carrying:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.7 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 4))
    if carrying:
        h = sk['hand_f']
        for j in range(3): log_end(ctx, h[0] - f * 4 + (j - 1) * 14, h[1] - 10 - (j % 2) * 10, 9.5, a)
    if mv and carrying is False and t < 16.0:   # time-lapse streaks
        for j in range(3): line(ctx, [(x - dirn * (30 + j * 14), g - 70 + j * 18), (x - dirn * (70 + j * 14), g - 70 + j * 18)], 3, hexc('#dfeaff'), 0.35 * a)

def widow(ctx, t, cache):
    if not (DOOR + 0.2 < t < 20.95): return
    a = sstep(DOOR + 0.2, DOOR + 0.45, t) * (1 - sstep(20.7, 20.95, t))
    x = kf(t, [(DOOR + 0.2, 632), (18.6, 690), (20.3, 690), (20.9, 632)])
    k = t - DOOR
    f = -1 if 18.55 < t < 20.4 else 1
    pose = dict(STAND, lean=0.1, head=-0.05)
    d = dict(x=x, ground=FL, u=31, f=f, pose=pose, coat=WIDC, skirt=True, skirt_len=0.25, buttons=(0, 0), hair=('bun', GREY), glasses=True,
             mouth='flat', brow='sad', alpha=a)
    if 18.6 < t < 19.0:     # sees the wall of wood
        d['mouth'] = 'o'; d['brow'] = 'up'
        d['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.5 * sk['u'], sk['head'][1] + 0.6 * sk['u']))
    elif 19.0 <= t < 19.35:  # picks up the note
        d['pose'] = dict(STAND, lean=0.6, head=0.1, bl=(-0.1, 0.35), fl=(0.35, 0.7))
        d['fa_t'] = (lambda sk: (648, FL - 18))
    elif t >= 19.35:
        d['mouth'] = 'smile'; d['brow'] = 'up'
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.25 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.1 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 6))
    shawl(ctx, sk, a)
    if t >= 19.0:
        h = sk['hand_f']; rect(ctx, h[0] - 6, h[1] - 12, 14, 11, hexc('#fff8e6'), a)
    if t > 19.6: tear_drops(ctx, sk, t - 19.6, rate=1.3, a=a)
    cache['widow'] = sk

def heart_smoke(ctx, t):
    if t < FIRE + 0.1: return
    cx = (CHIM[0] + CHIM[1]) / 2; top = CHIM[2] - 14
    smoke_stream(ctx, cx, top, t, sstep(FIRE + 0.1, FIRE + 0.5, t), 7, h=140, col='#e8dcd8')
    if t < HEART: return
    q = (t - HEART) / 1.5
    hy = 905 - max(0, t - HEART - 1.5) * 5
    sc = 6.2 + 0.6 * sstep(HEART + 1.5, 30, t)
    fade = 1 - 0.35 * sstep(26, 30, t)
    pts = []
    for i in range(44):
        s = i / 44 * 2 * math.pi
        X = 16 * math.sin(s) ** 3; Y = -(13 * math.cos(s) - 5 * math.cos(2 * s) - 2 * math.cos(3 * s) - math.cos(4 * s))
        pts.append((cx + X * sc, hy + Y * sc))
    glow(ctx, cx, hy, 150, hexc('#ff8fa3'), 0.2 * sstep(HEART + 1.0, HEART + 2.0, t) * fade)
    for i, (px, py) in enumerate(pts):
        qi = clamp(q * 1.4 - (i % 11) / 11 * 0.4)
        if qi <= 0: continue
        e = eout(qi)
        x = lerp(cx, px, e); y = lerp(top, py, e)
        r = 13 + 6 * math.sin(i * 1.7 + t)
        circle(ctx, x, y, r * (0.5 + 0.5 * e), hexc('#f6ece8'), 0.55 * fade * min(1, qi * 3))

def ground(ctx, t):
    rect(ctx, -400, FL, 1900, 30, hexc('#dfe7f6'))
    vgrad(ctx, FL + 30, ROAD + 40, hexc('#2a2e3a'), hexc('#353a48'), -400, 1500)
    for y in (1480, 1530): rect(ctx, -400, y, 1900, 6, hexc('#4a5064'), 0.6)
    vgrad(ctx, ROAD + 40, 2600, hexc('#e6edfb'), hexc('#aebbd6'), -400, 1500)
    ctx.new_path(); ctx.move_to(-400, ROAD + 40)
    for x in range(-400, 1520, 80): ctx.line_to(x, ROAD + 34 + 10 * math.sin(x * 0.03))
    ctx.line_to(1500, ROAD + 60); ctx.line_to(-400, ROAD + 60); ctx.close_path(); setc(ctx, hexc('#f4f7ff')); ctx.fill()
    # shovelled path from road to her door (after Thursday)
    if t > STOP:
        ctx.new_path(); ctx.move_to(380, ROAD - 30); ctx.line_to(470, FL + 2); ctx.line_to(640, FL + 2); ctx.line_to(470, ROAD - 30); ctx.close_path(); setc(ctx, hexc('#c4cee0'), 0.5); ctx.fill()

def lamp(ctx, x):
    rect(ctx, x - 4, 1240, 8, FL + 20 - 1240, hexc('#22252e'))
    rrect(ctx, x - 16, 1222, 32, 26, 6, hexc('#22252e')); circle(ctx, x, 1240, 9, hexc('#ffe2a8'))
    glow(ctx, x, 1240, 120, hexc('#ffd27a'), 0.35)

def foreground(ctx, t):
    # snowy fence and small pines along the front bank (depth, below the road)
    for k in range(-6, 30):
        x = -380 + k * 64
        rect(ctx, x, 1662, 10, 50, hexc('#7a5a44'))
        rect(ctx, x - 2, 1656, 14, 8, hexc('#ffffff'))
    rect(ctx, -400, 1676, 1900, 7, hexc('#7a5a44')); rect(ctx, -400, 1672, 1900, 4, hexc('#ffffff'), 0.9)
    rnd = random.Random(21)
    for k in range(16):
        x = -300 + k * 115 + rnd.uniform(-30, 30); h = rnd.uniform(140, 200); b = 1850 + rnd.uniform(-15, 25)
        for j in range(3):
            w = (0.55 - j * 0.14) * h; y0 = b - j * h * 0.28; y1 = y0 - h * 0.48
            ctx.new_path(); ctx.move_to(x - w, y0); ctx.line_to(x, y1); ctx.line_to(x + w, y0); ctx.close_path(); setc(ctx, hexc('#2f4a48')); ctx.fill()
            ctx.new_path(); ctx.move_to(x - w * 0.5, y1 + (y0 - y1) * 0.5); ctx.line_to(x, y1); ctx.line_to(x + w * 0.5, y1 + (y0 - y1) * 0.5); ctx.close_path(); setc(ctx, hexc('#f2f6ff'), 0.9); ctx.fill()

CAM = [(0, 1.12, 560, 1200), (4.6, 1.16, 570, 1200), (9.9, 1.16, 580, 1200), (10.6, 2.8, 775, 1285), (12.5, 2.9, 775, 1285),
       (13.1, 1.7, 540, 1420), (17.2, 1.7, 540, 1420), (17.8, 2.6, 570, 1290), (20.7, 2.65, 575, 1290), (22.4, 1.05, 640, 1160), (30, 1.02, 640, 1160)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.06); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    sky(ctx, t)
    backrow(ctx, t)
    heads = sstep(22.3, 23.0, t)
    house(ctx, -60, 160, FL, 230, 120, '#6a4a4a', '#2a2f45', 100, [(-20, 1240, 60, 50), (70, 1240, 60, 50)], t, True, door=(40 - 28, 110), seed=1, heads=heads)
    house(ctx, 180, 410, FL, 240, 130, '#4a6a5a', '#2a2f45', 350, [(205, 1230, 64, 54), (315, 1230, 64, 54)], t, True, door=(268, 115), seed=2, heads=heads)
    house(ctx, 905, 1150, FL, 235, 125, '#5a5a7a', '#2a2f45', 960, [(930, 1235, 62, 52), (1040, 1235, 62, 52)], t, True, door=(1000, 112), seed=5, heads=heads)
    her_house(ctx, t)
    heart_smoke(ctx, t)
    rack(ctx, t)
    lamp(ctx, 170)
    ground(ctx, t)
    note_box(ctx, t)
    widow(ctx, t, cache)
    tx, brake, look = truck_x(t)
    if tx is not None: truck(ctx, t, tx, brake, look)
    worker(ctx, t)
    foreground(ctx, t)
    snowfall(ctx, t, -300, 1400, 600, 1800, n=90, seed=3, a=0.7)
    ctx.restore()
    bubbles = []
    if 8.75 < t < 9.85:
        bubbles.append((M(tx + 50, ROAD - 150), ["Still no smoke..."], sstep(8.75, 8.9, t) * (1 - sstep(9.7, 9.85, t)), True))
    if 19.4 < t < 20.75 and 'widow' in cache:
        hx, hy = cache['widow']['head']
        bubbles.append((M(hx, hy - 30), ['"From the street."'], sstep(19.4, 19.55, t) * (1 - sstep(20.6, 20.75, t)), False))
    for (tip, lines, a, th) in bubbles:
        if a > 0: bubble(ctx, tip[0], tip[1], lines, a, fs=42, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.06, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.06, 0.6); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.06, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # day labels
    for (t0, lab) in NIGHTS + [(THU, 'THURSDAY')]:
        al = sstep(t0, t0 + 0.2, t) * (1 - sstep(t0 + NSEG - 0.2, t0 + NSEG, t))
        if al > 0: label(ctx, lab, FW / 2, 560, 44, '#dfeaff', al, bg='#24345e')
    captions(ctx, t, "EVERY HOUSE HAD SMOKE...", "...EXCEPT HERS.", 0.0, 1.5, 4.4, col2='#9fd3ff')
    captions(ctx, t, "HE DROVE PAST IT EVERY NIGHT.", "SAME COLD CHIMNEY.", 4.9, 6.8, 9.6, col2='#9fd3ff')
    captions(ctx, t, "HER WOODPILE WAS EMPTY.", "SHE NEVER ASKED ANYONE.", 10.2, 11.0, 12.4, col2='#9fd3ff')
    captions(ctx, t, "THIS TIME, HE STOPPED.", "HE DIDN'T EVEN KNOCK.", 13.0, 14.3, 17.2)
    captions(ctx, t, "NO NAME.", "JUST A NOTE.", 17.9, 18.9, 20.7)
    captions(ctx, t, "SHE LIT THE FIRE.", "THE WHOLE STREET SAW IT.", 21.2, 22.6, 24.6)
    if t > THESIS:
        thesis(ctx, t, THESIS, "SOMEONE NEAR YOU IS COLD.", "LOOK FOR THE HOUSE", "WITHOUT SMOKE.", "Check on an old neighbour tonight.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
