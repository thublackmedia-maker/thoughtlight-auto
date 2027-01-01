from kit import *

# THEIR FIRST ORDER – a granddaughter far away in the city eats cold noodles at midnight.
# Her grandparents call: Grandpa has "a secret plan" but first has to learn the phone. Every wrong
# button (upside down, the red one, the selfie camera). She teaches them for three evenings.
# Day 4 there is no call – then her doorbell rings: hot soup and a pie, and a note:
# "Our first order. For you. Eat well!" They learned the new world just to take care of her.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'fo', 15.0)
FLOOR = 1400
SEAT = 1335
B_START = 3.7            # grandparents' living room (the call)
M_START = 10.5           # montage: day 1-3
C_START = 16.5           # day 4, her flat
DAYS = [(M_START, 'DAY 1'), (12.5, 'DAY 2'), (14.5, 'DAY 3')]
RING = 2.3; ANSWER = 3.1
B_ASK = 4.6; B_RED = 6.3; B_PRESS = 7.5; B_SELFIE = 8.7
BELL = 18.1; STAND_UP = 18.5; AT_DOOR = 19.6; DOOR_OPEN = 19.6; HAND = 20.2; RIDER_GO = 21.2; NOTE = 21.7; PIP = 23.0; THESIS_T = 24.9
GD_COAT = hexc('#6c8fd6'); GP_COAT = hexc('#8a5a3a'); GM_COAT = hexc('#7d5ba6'); RIDER = hexc('#2e9c6a')
U = 60
SITP = dict(lean=0.06, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.6, 0.8))

def fit_text(ctx, s, x, y, size, col, a=1.0, maxw=960):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, x, y, size * min(1.0, maxw / max(1, w)), col, a)

def caps(ctx, t, q1, q2, t1, t2, tend, col2='#ffd27a'):
    a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.4, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.4, t))
    if q1: fit_text(ctx, q1, FW / 2, 330, 66, hexc('#ffffff'), a1)
    if q2: fit_text(ctx, q2, FW / 2, 425, 66, hexc(col2), a2)

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

# ------------------------------------------------------------------ props
def phone(ctx, x, y, w, h, rot, state, t, a=1.0):
    """phone centred at x,y; screen shows a simple icon for each state (no text)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w / 2, -h / 2, w, h, w * 0.18, hexc('#15161c'), a)
    sw, sh_ = w * 0.84, h * 0.82; sx, sy = -sw / 2, -sh_ / 2
    scr = {'off': '#1d2230', 'call': '#2a6b57', 'face': '#cfe3ff', 'ended': '#8e2230', 'selfie': '#f1d9c0',
           'menu': '#fff4e2', 'tap': '#fff4e2', 'check': '#2e9c6a', 'gp': '#ffe3b5'}[state]
    rrect(ctx, sx, sy, sw, sh_, w * 0.1, hexc(scr), a)
    if state != 'off': glow(ctx, 0, 0, h * 0.9, hexc(scr), 0.25 * a)
    s = w / 100.0
    if state == 'call':
        pul = (t * 1.6) % 1
        ctx.new_path(); ctx.arc(0, -h * 0.1, (20 + 26 * pul) * s, 0, 6.3); ctx.set_line_width(4 * s); setc(ctx, hexc('#ffffff'), a * (1 - pul)); ctx.stroke()
        circle(ctx, 0, -h * 0.1, 20 * s, hexc('#3d86f0'), a); circle(ctx, -6 * s, -h * 0.1 - 12 * s, 14 * s, hexc('#e3e4ea'), a)
        circle(ctx, -26 * s, h * 0.28, 11 * s, hexc('#e04848'), a); circle(ctx, 26 * s, h * 0.28, 11 * s, hexc('#46d07a'), a)
    elif state == 'face':    # her face on their screen
        circle(ctx, 0, -h * 0.02, 28 * s, hexc('#3d86f0'), a); circle(ctx, -14 * s, -h * 0.02 - 16 * s, 22 * s, hexc('#3a2418'), a)
        circle(ctx, 10 * s, -h * 0.03, 3.5 * s, hexc('#0d1a33'), a)
        rrect(ctx, -30 * s, h * 0.2, 60 * s, 30 * s, 12 * s, GD_COAT, a)
        circle(ctx, 0, h * 0.34, 8 * s, hexc('#e04848'), a)
    elif state == 'ended':
        ctx.new_path(); ctx.arc(0, 0, 24 * s, 0, 6.3); ctx.set_line_width(5 * s); setc(ctx, hexc('#ffffff'), a); ctx.stroke()
        line(ctx, [(-11 * s, -11 * s), (11 * s, 11 * s)], 5 * s, hexc('#ffffff'), a); line(ctx, [(11 * s, -11 * s), (-11 * s, 11 * s)], 5 * s, hexc('#ffffff'), a)
    elif state == 'selfie':  # a giant eye + glasses – grandpa filming himself
        ctx.save(); ctx.scale(1, 0.62); circle(ctx, 0, -h * 0.05 / 0.62, 30 * s, hexc('#ffffff'), a); ctx.restore()
        circle(ctx, 4 * s, -h * 0.05, 11 * s, hexc('#0d1a33'), a)
        ctx.new_path(); ctx.arc(0, -h * 0.05, 36 * s, 0, 6.3); ctx.set_line_width(5 * s); setc(ctx, hexc('#2a2a2a'), a); ctx.stroke()
        line(ctx, [(-34 * s, -h * 0.05 - 32 * s), (30 * s, -h * 0.05 - 40 * s)], 5 * s, hexc('#e3e4ea'), a)
    elif state in ('menu', 'tap'):
        for i in range(4):
            cx = (-18 if i % 2 == 0 else 18) * s; cy = (-h * 0.2 if i < 2 else h * 0.12)
            hi = state == 'tap' and i == 0
            rrect(ctx, cx - 15 * s, cy - 15 * s, 30 * s, 30 * s, 6 * s, hexc('#ffd27a' if hi else '#f0e0c8'), a)
            if i == 0: bowl(ctx, cx, cy + 6 * s, 10 * s, a)
            elif i == 1: circle(ctx, cx, cy, 9 * s, hexc('#d9a441'), a)
            elif i == 2: rect(ctx, cx - 6 * s, cy - 8 * s, 12 * s, 16 * s, hexc('#e04848'), a)
            else: circle(ctx, cx, cy, 8 * s, hexc('#6fb76f'), a)
        if hi: glow(ctx, -18 * s, -h * 0.2, 30 * s, hexc('#ffd27a'), 0.6 * a)
    elif state == 'check':
        line(ctx, [(-16 * s, 0), (-4 * s, 13 * s), (18 * s, -14 * s)], 7 * s, hexc('#ffffff'), a)
    elif state == 'gp':      # grandparents waving on her screen
        for k, (dx, hc) in enumerate([(-15, '#e3e4ea'), (15, '#e3e4ea')]):
            circle(ctx, dx * s, -h * 0.05, 13 * s, hexc('#3d86f0'), a); circle(ctx, (dx - 5) * s, -h * 0.05 - 8 * s, 10 * s, hexc(hc), a)
            rrect(ctx, (dx - 12) * s, h * 0.08, 24 * s, 24 * s, 8 * s, GP_COAT if k == 0 else GM_COAT, a)
        heart(ctx, 0, -h * 0.3, 9 * s, hexc('#ff6b8b'), a)
    ctx.restore()

def bowl(ctx, x, y, r, a=1.0, steam=0.0, t=0.0):
    ctx.new_path(); ctx.arc(x, y - r * 0.2, r, 0, math.pi); ctx.close_path(); setc(ctx, hexc('#f4ead2'), a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(x, y - r * 0.2); ctx.scale(r, r * 0.25); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#e8a23b'), a); ctx.fill()
    if steam > 0:
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            xx = x + (k - 1) * r * 0.5 + math.sin(ph * 6 + k) * r * 0.15
            line(ctx, [(xx, y - r * 0.4 - ph * r * 2.2), (xx + r * 0.1, y - r * 0.4 - ph * r * 2.2 - r * 0.5)], r * 0.12, hexc('#ffffff'), steam * 0.55 * math.sin(math.pi * ph))

def noodle_cup(ctx, x, y, a=1.0):
    ctx.new_path(); ctx.move_to(x - 18, y - 44); ctx.line_to(x + 18, y - 44); ctx.line_to(x + 13, y); ctx.line_to(x - 13, y); ctx.close_path()
    setc(ctx, hexc('#e9e4d8'), a); ctx.fill()
    rect(ctx, x - 16, y - 30, 32, 9, hexc('#d1342f'), a)
    line(ctx, [(x + 4, y - 44), (x + 14, y - 78)], 3, hexc('#c8a070'), a); line(ctx, [(x + 9, y - 44), (x + 20, y - 76)], 3, hexc('#c8a070'), a)

def clock(ctx, cx, cy, hh, mm, r=34):
    circle(ctx, cx, cy, r, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    am = mm / 60 * 2 * math.pi; ah = (hh + mm / 60) / 12 * 2 * math.pi
    line(ctx, [(cx, cy), (cx + r * 0.75 * math.sin(am), cy - r * 0.75 * math.cos(am))], 3.5, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + r * 0.5 * math.sin(ah), cy - r * 0.5 * math.cos(ah))], 5, hexc('#222222'))

def bag(ctx, x, y, a=1.0, t=0.0, steam=1.0):
    """paper delivery bag, bottom centre x,y"""
    if a <= 0: return
    rrect(ctx, x - 34, y - 70, 68, 70, 6, hexc('#c8935a'), a)
    rect(ctx, x - 34, y - 70, 68, 8, hexc('#a8733f'), a)
    ctx.new_path(); ctx.arc(x, y - 70, 16, math.pi, 2 * math.pi); ctx.set_line_width(4); setc(ctx, hexc('#8a5a32'), a); ctx.stroke()
    heart(ctx, x, y - 30, 12, hexc('#d1342f'), a)
    for k in range(3):
        ph = (t * 0.55 + k / 3) % 1
        xx = x + (k - 1) * 16 + math.sin(ph * 6 + k) * 6
        circle(ctx, xx, y - 80 - ph * 70, 5 + ph * 8, hexc('#ffffff'), 0.35 * a * steam * math.sin(math.pi * ph))

# ------------------------------------------------------------------ her flat
def flat(ctx, t, day4):
    vgrad(ctx, 300, FLOOR, hexc('#1a2036'), hexc('#242c46'), -600, 1700)
    warm = sstep(NOTE, NOTE + 2.0, t) if day4 else 0.0
    if warm > 0: rect(ctx, -600, 300, 2300, FLOOR - 300, hexc('#6a4a3a'), 0.35 * warm)
    # window with night city + rain
    wx0, wy0, ww, wh = 740, 720, 300, 400
    rect(ctx, wx0 - 14, wy0 - 14, ww + 28, wh + 28, hexc('#11141f'))
    vgrad(ctx, wy0, wy0 + wh, hexc('#0b1024'), hexc('#1d2650'), wx0, wx0 + ww)
    rnd = random.Random(3)
    for i in range(7):
        bx = wx0 + i * 46 - 6; bh = rnd.uniform(140, 330)
        rect(ctx, bx, wy0 + wh - bh, 40, bh, hexc('#141a33'))
        for r in range(int(bh // 30)):
            for c in range(3):
                if rnd.random() < 0.4: rect(ctx, bx + 5 + c * 12, wy0 + wh - bh + 10 + r * 30, 7, 11, hexc('#ffd27a'), 0.7)
    for i in range(26):
        ph = (t * 1.7 + i * 0.137) % 1
        x = wx0 + (i * 53) % ww; y = wy0 + ph * wh
        line(ctx, [(x, y), (x - 4, y + 26)], 2, hexc('#9fb6e0'), 0.45)
    rect(ctx, wx0 + ww / 2 - 5, wy0, 10, wh, hexc('#11141f')); rect(ctx, wx0, wy0 + wh / 2 - 5, ww, 10, hexc('#11141f'))
    rect(ctx, wx0 - 24, wy0 + wh + 10, ww + 48, 14, hexc('#3a3f58'))
    # clock
    mm = kf(t, [(0, 40), (3.6, 42)]) if not day4 else kf(t, [(C_START, 50), (TOTAL, 56)])
    clock(ctx, 300, 820, 11, mm)
    # small photo frame of the grandparents on the wall
    rect(ctx, 470, 800, 110, 90, hexc('#d9a441')); rect(ctx, 478, 808, 94, 74, hexc('#ffe3b5'))
    for dx, c in ((-18, GP_COAT), (18, GM_COAT)):
        circle(ctx, 525 + dx, 836, 12, hexc('#3d86f0')); circle(ctx, 520 + dx, 829, 9, GREY); rrect(ctx, 513 + dx, 849, 24, 30, 8, c)
    # door (left)
    o = sstep(DOOR_OPEN, DOOR_OPEN + 0.4, t) * (1 - sstep(RIDER_GO + 0.2, RIDER_GO + 0.6, t)) if day4 else 0.0
    rect(ctx, 20, FLOOR - 390, 190, 390, hexc('#0e1120'))
    if o > 0:
        rect(ctx, 30, FLOOR - 380, 170, 380, hexc('#ffe2a8'), o)
        warmglow(ctx, 115, FLOOR - 190, 420, 0.22 * o)
    dw = 170 * (1 - 0.88 * o)
    rect(ctx, 30, FLOOR - 380, dw, 380, hexc('#4a3c58'))
    if dw > 50: circle(ctx, 30 + dw - 20, FLOOR - 190, 7, hexc('#d9a441'))
    if day4 and BELL - 0.1 < t < DOOR_OPEN:   # light under the door + ring marks
        rect(ctx, 30, FLOOR - 6, 170, 6, hexc('#ffe2a8'), 0.9)
        q = (t - BELL) % 0.7 / 0.7
        for k in range(2):
            ctx.new_path(); ctx.arc(230, FLOOR - 260, 20 + 26 * k + 20 * q, -0.7, 0.7); ctx.set_line_width(4); setc(ctx, hexc('#ffe9b0'), 0.8 * (1 - q)); ctx.stroke()
    # floor
    vgrad(ctx, FLOOR, 2300, hexc('#3a2a22'), hexc('#1a120e'), -600, 1700)
    for i in range(14): rect(ctx, -400 + i * 130, FLOOR, 3, 900, hexc('#2a1c16'), 0.6)
    rect(ctx, -600, FLOOR, 2300, 6, hexc('#4d3a2e'))
    # desk + chair
    rect(ctx, 450, 1285, 390, 14, hexc('#8a6a4a')); rect(ctx, 462, 1299, 12, 101, hexc('#5a4430')); rect(ctx, 816, 1299, 12, 101, hexc('#5a4430'))
    rect(ctx, 330, SEAT + 6, 110, 12, hexc('#44395a')); rect(ctx, 336, SEAT + 18, 8, FLOOR - SEAT - 18, hexc('#2e2640')); rect(ctx, 426, SEAT + 18, 8, FLOOR - SEAT - 18, hexc('#2e2640'))
    rect(ctx, 320, SEAT - 150, 12, 168, hexc('#44395a'))
    # laptop (screen facing her)
    line(ctx, [(610, 1283), (712, 1283)], 7, hexc('#8d949e'))
    line(ctx, [(708, 1283), (690, 1190)], 9, hexc('#aab2be'))
    glow(ctx, 660, 1235, 120, hexc('#9fd3ff'), 0.22 * (1 - warm))
    # noodles
    if not (day4 and t > STAND_UP):
        noodle_cup(ctx, 540, 1285)

def phone_stand_a(ctx, t, day4):
    """her phone on a little stand on the desk – screen visible to us"""
    x, y = 780, 1240
    rect(ctx, x - 14, 1272, 28, 12, hexc('#555a66'))
    if not day4:
        st = 'off' if t < RING else ('call' if t < ANSWER else 'gp')
        bz = 3 * math.sin(t * 60) if RING < t < ANSWER else 0
        phone(ctx, x + bz, y, 44, 80, 0.0, st, t)
        if RING < t < ANSWER:
            for s in (-1, 1): line(ctx, [(x + s * 32, y - 24), (x + s * 40, y - 8)], 3, hexc('#9fe0c0'), 0.8)
    else:
        phone(ctx, x, y, 44, 80, 0.0, 'gp' if t > PIP else 'off', t)

def gd_figure(ctx, t, day4, bubbles):
    if not day4:
        # sitting, tired; perks up when the phone rings
        perk = sstep(RING, RING + 0.4, t)
        d = fig(0, 0, U, 1, dict(SITP, lean=0.12 - 0.08 * perk, head=0.12 - 0.12 * perk), t, 1, hip=(385, SEAT), coat=GD_COAT, hair=('pony', BROWN),
                mouth='smile' if t > ANSWER else 'flat', brow='sad' if t < RING else 'up')
        if t < RING:   # lifting noodles to mouth, slowly
            k = 0.5 + 0.5 * math.sin(t * 2.2)
            d['fa_t'] = (lambda sk: (lerp(540, sk['head'][0] + 20, k), lerp(1240, sk['head'][1] + 30, k)))
        elif t < ANSWER:
            d['fa_t'] = (lambda sk: (lerp(560, 760, sstep(RING + 0.2, ANSWER, t)), lerp(1250, 1250, 1)))
        else:
            d['fa_t'] = (lambda sk: (760, 1262))
        sk = draw_figure(ctx, d)
        if t < RING: line(ctx, [sk['hand_f'], (sk['hand_f'][0] + 10, sk['hand_f'][1] - 34)], 3, hexc('#c8a070'))
        return
    # ---------------- day 4
    if t < STAND_UP:
        d = fig(0, 0, U, 1, dict(SITP, lean=0.14, head=0.2), t, 1, hip=(385, SEAT), coat=GD_COAT, hair=('pony', BROWN), mouth='flat', brow='sad')
        if t > BELL: d['pose'] = dict(SITP, lean=0.0, head=-0.05); d['f'] = -1; d['brow'] = 'up'; d['mouth'] = 'o'; d['hip'] = (370, SEAT)
        sk = draw_figure(ctx, d)
        if C_START + 0.5 < t < BELL - 0.1:
            bubbles.append((sk['head'], ["Maybe they gave up..."], sstep(C_START + 0.5, C_START + 0.7, t) * (1 - sstep(BELL - 0.3, BELL - 0.1, t)), True))
        return
    x = kf(t, [(STAND_UP, 370), (AT_DOOR, 265), (RIDER_GO + 0.4, 265), (NOTE + 0.2, 300)])
    walking = STAND_UP + 0.15 < t < AT_DOOR
    pose = walk_pose(t * 7, amp=0.7) if walking else dict(STAND)
    f = -1 if t < RIDER_GO + 0.3 else 1
    cry = t > NOTE + 0.6
    d = fig(x, FLOOR, U, f, pose, t, 2, coat=GD_COAT, hair=('pony', BROWN), mouth='o' if HAND < t < NOTE else ('smile' if t > NOTE + 0.3 else 'flat'),
            brow='up' if t > BELL else 'sad')
    has_bag = t > HAND + 0.3
    if HAND - 0.2 < t < HAND + 0.4:
        d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 40, 178, sstep(HAND - 0.2, HAND, t)), sk['sh'][1] + 40))
    elif has_bag:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.55 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.35 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        d['pose'] = dict(STAND, head=0.18 if t < NOTE + 0.4 else -0.05)
    if cry and t > PIP + 0.3: d['ba_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.35 * sk['u'], sk['head'][1] + 0.3 * sk['u']))
    def front(ctx_, sk):
        if has_bag:
            hx, hy = sk['hand_f']; bag(ctx_, hx, hy + 58, 1.0, t, 0.0)
    d['front'] = front
    sk = draw_figure(ctx, d)
    if cry: tear_drops(ctx, sk, t - NOTE - 0.6, rate=1.3)
    cache_gd.update(sk)

cache_gd = {}

def rider(ctx, t, bubbles):
    if not (DOOR_OPEN + 0.1 < t < RIDER_GO + 0.6): return
    a = sstep(DOOR_OPEN + 0.1, DOOR_OPEN + 0.4, t) * (1 - sstep(RIDER_GO, RIDER_GO + 0.5, t))
    d = fig(110, FLOOR, U * 1.02, 1, dict(STAND, lean=0.05), t, 5, coat=RIDER, hat='work', mouth='smile', brow='up', alpha=a)
    hold = t < HAND + 0.3
    d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 40, 178, sstep(HAND - 0.5, HAND, t)), sk['sh'][1] + 40))
    def back(ctx_, sk):   # delivery box on his back
        x, y = sk['sh']; rrect(ctx_, x - 62, y - 10, 46, 56, 6, hexc('#2e9c6a'), a); rect(ctx_, x - 62, y + 8, 46, 6, hexc('#ffffff'), 0.7 * a)
    d['back'] = back
    def front(ctx_, sk):
        if hold:
            hx, hy = sk['hand_f']; bag(ctx_, hx, hy + 58, a, t, 1.0)
    d['front'] = front
    sk = draw_figure(ctx, d)
    if DOOR_OPEN + 0.3 < t < RIDER_GO:
        bubbles.append((sk['head'], ["Delivery for you!"], sstep(DOOR_OPEN + 0.3, DOOR_OPEN + 0.45, t) * (1 - sstep(RIDER_GO - 0.2, RIDER_GO, t)), False))

# ------------------------------------------------------------------ grandparents' room
def living(ctx, t):
    vgrad(ctx, 300, FLOOR, hexc('#5a3d2e'), hexc('#6e4a36'), -600, 1700)
    for i in range(20): rect(ctx, -500 + i * 110, 300, 40, FLOOR - 300, hexc('#7a5440'), 0.25)
    # window with dusk
    vgrad(ctx, 740, 1060, hexc('#f2a65a'), hexc('#7a5aa0'), 60, 260)
    rect(ctx, 52, 732, 216, 8, hexc('#3a2418')); rect(ctx, 52, 1060, 216, 10, hexc('#3a2418')); rect(ctx, 155, 740, 10, 320, hexc('#3a2418'))
    rect(ctx, 52, 732, 8, 330, hexc('#3a2418')); rect(ctx, 260, 732, 8, 330, hexc('#3a2418'))
    # framed photo of the granddaughter as a little girl
    rect(ctx, 480, 790, 130, 120, hexc('#d9a441')); rect(ctx, 490, 800, 110, 100, hexc('#cfe3ff'))
    circle(ctx, 545, 835, 16, hexc('#3d86f0')); circle(ctx, 538, 826, 12, BROWN); rrect(ctx, 531, 852, 28, 40, 9, GD_COAT)
    circle(ctx, 522, 846, 6, hexc('#ff6b8b'))
    # lamp
    line(ctx, [(950, FLOOR), (950, 1020)], 6, hexc('#3a2418'))
    ctx.new_path(); ctx.move_to(910, 1020); ctx.line_to(990, 1020); ctx.line_to(972, 960); ctx.line_to(928, 960); ctx.close_path(); setc(ctx, hexc('#f6d79a')); ctx.fill()
    warmglow(ctx, 950, 1010, 520, 0.22)
    # floor + rug
    vgrad(ctx, FLOOR, 2300, hexc('#4a3024'), hexc('#20140e'), -600, 1700)
    rect(ctx, -600, FLOOR, 2300, 6, hexc('#6a4632'))
    ctx.new_path(); ctx.save(); ctx.translate(540, 1500); ctx.scale(430, 60); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8e2a3a'), 0.8); ctx.fill()
    # sofa back (seat drawn in front of people)
    rrect(ctx, 220, 1150, 640, 200, 40, hexc('#4f6a86'))
    rrect(ctx, 200, 1240, 60, 130, 24, hexc('#445d78'))
    rrect(ctx, 820, 1240, 60, 130, 24, hexc('#445d78'))

def sofa_front(ctx):
    rrect(ctx, 240, SEAT, 600, 46, 16, hexc('#5b7898'))
    rect(ctx, 262, SEAT + 40, 14, FLOOR - SEAT - 40, hexc('#2a2018')); rect(ctx, 804, SEAT + 40, 14, FLOOR - SEAT - 40, hexc('#2a2018'))

def grandparents(ctx, t, p, bubbles=None):
    """p: dict(state, rot, gp_lean, poke, gm_point, gm_laugh, gm_mouth_cover, write, thumbs, wave, gp_mouth, gp_brow)"""
    gpx, gmx = 450, 640
    # grandma (right, facing him)
    gm = fig(0, 0, U * 0.96, -1, dict(SITP, lean=0.1 + 0.08 * p.get('gm_lean', 0), head=-0.05), t, 3, hip=(gmx, SEAT), coat=GM_COAT, skirt=True, skirt_len=0.2,
             hair=('bun', GREY), glasses=True, mouth='o' if p.get('gm_o') else 'smile', brow='up', eyes_closed=bool(p.get('gm_laugh')))
    phx, phy = gpx + 95 + p.get('ph_dx', 0), SEAT - 110 + p.get('ph_dy', 0)
    if p.get('gm_point'):
        gm['fa_t'] = (lambda sk: (phx + 16, phy + 6))
    if p.get('gm_cover'):
        gm['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.45 * sk['u'], sk['head'][1] + 0.3 * sk['u']))
    if p.get('gm_laugh'):
        gm['pose'] = dict(SITP, lean=-0.05 + 0.04 * math.sin(t * 14), head=-0.15); gm['mouth'] = 'o'
    if p.get('write'):
        gm['fa_t'] = (lambda sk: (gmx - 20 + 6 * math.sin(t * 12), SEAT - 38))
        gm['ba_t'] = (lambda sk: (gmx - 40, SEAT - 30)); gm['pose'] = dict(SITP, lean=0.2, head=0.25)
    if p.get('thumbs'):
        gm['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.7 * sk['u'], sk['sh'][1] - 0.9 * sk['u'])); gm['eyes_closed'] = False; gm['mouth'] = 'smile'
    if p.get('wave'):
        gm['fa_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * (0.35 + 0.25 * math.sin(t * 9)) * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
    gsk = draw_figure(ctx, gm)
    if p.get('write'):
        rect(ctx, gmx - 70, SEAT - 30, 60, 40, hexc('#f4ead2')); rect(ctx, gmx - 70, SEAT - 30, 4, 40, hexc('#d1342f'))
        for k in range(3): line(ctx, [(gmx - 62, SEAT - 20 + k * 10), (gmx - 62 + 30 * min(1, (t * 0.8 + k * 0.3) % 1.3), SEAT - 20 + k * 10)], 2, hexc('#555a66'))
    if p.get('thumbs'):
        h = gsk['hand_f']; rrect(ctx, h[0] - 4, h[1] - 20, 8, 18, 4, gm['coat'] if False else hexc('#15171e'))
    # grandpa (left, facing right, holding the phone)
    gp = fig(0, 0, U, 1, dict(SITP, lean=0.16 + p.get('gp_lean', 0), head=0.1 + p.get('gp_head', 0)), t, 4, hip=(gpx, SEAT), coat=GP_COAT, buttons=(3, 3),
             hair=('short', GREY), glasses=True, mouth=p.get('gp_mouth', 'flat'), brow=p.get('gp_brow', 'flat'))
    gp['fa_t'] = (lambda sk: (phx - 4, phy + 28))
    if p.get('poke'):
        k = p['poke']
        gp['ba_t'] = (lambda sk: (lerp(sk['sh'][0] + 20, phx, k), lerp(sk['sh'][1] + 40, phy, k)))
    if p.get('thumbs'):
        gp['ba_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] - 0.95 * sk['u'])); gp['mouth'] = 'smile'
    if p.get('wave'):
        gp['ba_t'] = (lambda sk: (sk['sh'][0] + (0.2 + 0.25 * math.sin(t * 9 + 1)) * sk['u'], sk['sh'][1] - 1.3 * sk['u'])); gp['mouth'] = 'smile'
    def front(ctx_, sk):
        phone(ctx_, phx, phy, 52, 92, p.get('rot', 0.0), p.get('state', 'face'), t)
    gp['front'] = front
    psk = draw_figure(ctx, gp)
    if p.get('thumbs'):
        h = psk['hand_b']; rrect(ctx, h[0] - 4, h[1] - 20, 8, 18, 4, hexc('#30354a'))
    sofa_front(ctx)
    if bubbles is not None:
        bubbles.append(('gp', psk['head'])); bubbles.append(('gm', gsk['head']))
    return psk, gsk

def b_params(t):
    p = dict(state='face', rot=0.0)
    if t < B_ASK:                        # phone upside down, at arm's length
        p.update(rot=math.pi, gp_lean=-0.06, gp_head=-0.1, gp_brow='flat', gp_mouth='flat', ph_dx=10)
    elif t < B_PRESS:
        p.update(rot=math.pi * (1 - sstep(B_ASK + 0.2, B_ASK + 0.6, t)), gp_brow='up', gp_mouth='o' if int(t * 6) % 2 else 'flat')
        if t > B_RED: p.update(gm_point=True, gm_o=True)
    elif t < B_SELFIE:
        k = sstep(B_PRESS, B_PRESS + 0.25, t)
        p.update(poke=k, state='face' if k < 0.9 else 'ended', gp_mouth='o', gp_brow='up', gm_cover=t > B_PRESS + 0.4)
    else:
        jump = sstep(B_SELFIE, B_SELFIE + 0.2, t) * (1 - sstep(B_SELFIE + 0.9, B_SELFIE + 1.3, t))
        p.update(state='selfie', gp_lean=-0.14 * jump, gp_head=-0.2 * jump, gp_mouth='o', gp_brow='up', gm_laugh=t > B_SELFIE + 0.3)
    return p

# ------------------------------------------------------------------ montage
PT = (30, 665, 1020, 480)        # her, teaching
PB = (30, 1165, 1020, 560)       # them, learning

def yidx(t):
    i = 0
    for k, (t0, _) in enumerate(DAYS):
        if t >= t0: i = k
    return i

def panel_clip(ctx, P):
    x, y, w, h = P
    ctx.new_path(); r = 28
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); ctx.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi); ctx.close_path()

def view(ctx, P, cx, cy, z):
    x, y, w, h = P
    ctx.translate(x + w / 2, y + h / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)

def montage(ctx, t, bubbles):
    yi = yidx(t); t0 = DAYS[yi][0]; lt = t - t0
    vgrad(ctx, 0, FH, hexc('#0b0d18'), hexc('#05060c'))
    # --- top: her at the desk, patient, pointing at the screen
    ctx.save(); panel_clip(ctx, PT); ctx.clip()
    ctx.save(); view(ctx, PT, 590, 1215, 1.55)
    flat(ctx, 1.0, False)
    d = fig(0, 0, U, 1, dict(SITP, lean=0.08, head=0.0), t, 1, hip=(385, SEAT), coat=GD_COAT, hair=('pony', BROWN), mouth=mouthing(t) if lt < 1.2 else 'smile', brow='up')
    d['fa_t'] = (lambda sk: (700 + 8 * math.sin(t * 5), 1215))
    sk = draw_figure(ctx, d)
    phone(ctx, 780, 1240, 44, 80, 0.0, 'gp', t)
    rect(ctx, 766, 1272, 28, 12, hexc('#555a66'))
    ctx.restore()
    X = PT[0] + PT[2] / 2 + (sk['head'][0] - 590) * 1.55; Y = PT[1] + PT[3] / 2 + (sk['head'][1] - 1215) * 1.55
    line_ = [["Turn it around, Grandpa."], ["That's the camera, Grandpa!"], ["Now... tap the soup."]][yi]
    ctx.restore()
    bubbles.append(((X + 40, Y - 30), line_, sstep(t0 + 0.15, t0 + 0.3, t) * (1 - sstep(t0 + 1.8, t0 + 1.95, t)), False, 'screen'))
    # --- bottom: them on the sofa
    ctx.save(); panel_clip(ctx, PB); ctx.clip()
    ctx.save(); view(ctx, PB, 545, 1275, 1.75)
    living(ctx, t)
    if yi == 0:
        p = dict(state='face', rot=math.pi * (1 - sstep(0.9, 1.4, lt)), gp_brow='up', gp_mouth='o' if lt < 1.4 else 'smile', gm_point=lt < 1.2)
    elif yi == 1:
        p = dict(state='selfie' if lt < 1.2 else 'face', gp_mouth='o', gp_brow='up', gm_laugh=lt < 1.2, gm_lean=1)
        p['ph_dx'] = 40; p['ph_dy'] = -10   # grandma holding it too? no – grandpa, turned towards her
    else:
        st = 'menu' if lt < 0.6 else ('tap' if lt < 1.1 else 'check')
        p = dict(state=st, poke=sstep(0.5, 0.8, lt) * (1 - sstep(1.1, 1.3, lt)), gp_brow='up', gp_mouth='smile', write=lt < 1.2, thumbs=lt > 1.3)
    grandparents(ctx, t, p)
    ctx.restore()
    ctx.restore()
    # panel borders
    for P in (PT, PB):
        panel_clip(ctx, P); ctx.set_line_width(6); setc(ctx, hexc('#ffe9b0'), 0.55); ctx.stroke()
    # connecting line of little hearts between the two screens (the call)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        heart(ctx, 900, lerp(1140, 1170, ph), 9, hexc('#ff8fa3'), math.sin(math.pi * ph))

# ------------------------------------------------------------------ picture-in-picture call at the end
def pip(ctx, t):
    if t < PIP: return
    a = sstep(PIP, PIP + 0.4, t)
    X, Y, R = 800, 1230, 200
    ctx.save()
    ctx.new_path(); ctx.arc(X, Y, R * (0.85 + 0.15 * a), 0, 6.3); ctx.clip()
    ctx.save(); ctx.translate(X, Y); ctx.scale(1.05, 1.05); ctx.translate(-545, -1250)
    living(ctx, t)
    grandparents(ctx, t, dict(state='face', wave=True))
    ctx.restore()
    ctx.new_path(); ctx.rectangle(0, 0, FW, FH); setc(ctx, hexc('#000000'), 1 - a); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(X, Y, R * (0.85 + 0.15 * a), 0, 6.3); ctx.set_line_width(8); setc(ctx, hexc('#ffe9b0'), 0.9 * a); ctx.stroke()
    for k in range(5):
        ph = ((t - PIP) * 0.45 + k / 5) % 1
        heart(ctx, X - 60 + k * 30, Y - R - 10 - ph * 120, 13, hexc('#ff6b8b'), a * (1 - ph))

def note_card(ctx, t):
    if not (NOTE < t < THESIS_T - 0.1): return
    q = eout(clamp((t - NOTE) / 0.6)); a = sstep(NOTE, NOTE + 0.2, t) * (1 - sstep(THESIS_T - 0.5, THESIS_T - 0.1, t))
    bx, by = 420, 1060
    cx, cy = lerp(bx, 540, q), lerp(by, 810, q); s = lerp(0.2, 1.0, q)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03); ctx.scale(s, s)
    rrect(ctx, -310, -150, 620, 300, 14, hexc('#000000'), 0.35 * a)
    rrect(ctx, -300, -160, 600, 300, 12, hexc('#fbf6ea'), a)
    for k in range(5): line(ctx, [(-270, -100 + k * 52), (270, -100 + k * 52)], 2, hexc('#d7cfc0'), a)
    rect(ctx, -300, -160, 600, 14, hexc('#d1342f'), a)
    for i, (s_, sz, col) in enumerate([("Our first order.", 50, '#2a2a2a'), ("For you. Eat well!", 50, '#2a2a2a'), ("- Grandma & Grandpa", 34, '#8a5a3a')]):
        ctx.select_font_face("Caveat" if False else FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(sz)
        ex = ctx.text_extents(s_); ctx.move_to((250 - ex[2] - ex[0]) if i == 2 else (-ex[2] / 2 - ex[0]), -70 + i * 80)
        setc(ctx, hexc(col), a); ctx.show_text(s_)
    heart(ctx, 250, 110, 22, hexc('#d1342f'), a)
    ctx.restore()

# ------------------------------------------------------------------ camera
CAM_A = [(0, 1.9, 565, 1230), (ANSWER, 2.0, 600, 1230), (B_START, 2.0, 600, 1230)]
CAM_B = [(B_START, 1.9, 545, 1250), (B_PRESS - 0.2, 1.95, 545, 1250), (B_PRESS, 2.6, 520, 1262), (B_SELFIE + 0.6, 2.6, 520, 1262), (M_START, 2.0, 545, 1250)]
CAM_C = [(C_START, 1.9, 560, 1220), (BELL, 1.9, 520, 1220), (AT_DOOR, 1.9, 300, 1200), (RIDER_GO, 1.9, 300, 1200), (NOTE + 0.5, 1.8, 400, 1200), (30, 1.75, 420, 1200)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    bubbles = []
    z, cx, cy = 1.0, 540, 1060
    if M_START <= t < C_START:
        montage(ctx, t, bubbles)
    else:
        if t < B_START:
            z, cx, cy = cam(CAM_A, t)
        elif t < M_START:
            z, cx, cy = cam(CAM_B, t)
        else:
            z, cx, cy = cam(CAM_C, t)
        ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
        if B_START <= t < M_START:
            living(ctx, t)
            gps = []
            psk, gsk = grandparents(ctx, t, b_params(t))
            if B_ASK < t < B_RED:
                bubbles.append((psk['head'], ["Which one is FOOD?"], sstep(B_ASK, B_ASK + 0.15, t) * (1 - sstep(B_RED - 0.15, B_RED, t)), False))
            if B_RED < t < B_PRESS:
                bubbles.append((gsk['head'], ["The red one, dear!"], sstep(B_RED, B_RED + 0.15, t) * (1 - sstep(B_PRESS - 0.1, B_PRESS, t)), False))
            if B_PRESS + 0.35 < t < B_SELFIE:
                bubbles.append((psk['head'], ["...she's gone?!"], sstep(B_PRESS + 0.35, B_PRESS + 0.5, t) * (1 - sstep(B_SELFIE - 0.15, B_SELFIE, t)), False))
        else:
            day4 = t >= C_START
            flat(ctx, t, day4)
            phone_stand_a(ctx, t, day4)
            if day4: rider(ctx, t, bubbles)
            gd_figure(ctx, t, day4, bubbles)
        ctx.restore()
        for cut in (B_START, C_START):
            if cut <= t < cut + 0.25:
                ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - sstep(cut, cut + 0.25, t)); ctx.fill()
        if t >= C_START:
            pip(ctx, t)
            note_card(ctx, t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    for b in bubbles:
        tip, lines, a, th = b[:4]
        if a > 0:
            if len(b) > 4: X, Y = tip
            else: X, Y = M(*tip); Y -= 40 * z
            bubble(ctx, X, Y, lines, a, fs=42, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.94); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.78); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # labels
    label(ctx, "11:40 PM", FW / 2, 560, 46, '#ffe9b0', 1 - sstep(B_START - 0.3, B_START, t))
    if M_START <= t < C_START:
        yi = yidx(t); t0 = DAYS[yi][0]; t1 = DAYS[yi + 1][0] if yi + 1 < len(DAYS) else C_START
        label(ctx, DAYS[yi][1], FW / 2, 560, 46, '#ffe9b0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)))
    label(ctx, "DAY 4", FW / 2, 560, 46, '#ffe9b0', sstep(C_START, C_START + 0.2, t) * (1 - sstep(BELL - 0.2, BELL, t)))
    # captions (top band only)
    caps(ctx, t, "800 KM FROM HOME...", "SHE ATE COLD NOODLES AT MIDNIGHT.", 0.0, 0.8, B_START - 0.4)
    caps(ctx, t, "GRANDPA HAD A SECRET PLAN.", "BUT FIRST... THE PHONE.", B_START + 0.1, B_START + 0.9, M_START - 0.4)
    caps(ctx, t, "SHE TAUGHT THEM EVERY NIGHT.", "ONE BUTTON AT A TIME.", M_START + 0.1, M_START + 1.0, C_START - 0.4)
    caps(ctx, t, "NO CALL TONIGHT.", "THEN... THE DOORBELL.", C_START + 0.1, BELL, NOTE - 0.3)
    caps(ctx, t, "THEIR FIRST ORDER...", "...WASN'T FOR THEMSELVES.", NOTE, NOTE + 0.9, THESIS_T - 0.4)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "THEY LEARNED A WHOLE NEW WORLD", "JUST TO TAKE", "CARE OF YOU.", "Call your grandparents tonight.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
