from kit import *

# THE GUITAR IN THE WINDOW – 1996: a young dad plays one last song to his baby, then trades his
# guitar at a pawn counter for a bag of groceries and the rent. For years his daughter walks past
# it in the shop window while the price tag climbs. Christmas week 2026 she buys it back; he knows
# it by the little star sticker, and his hands still remember the lullaby he wrote for her.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'gw', 15.0)
W, H = FW, FH
FLOOR = 1360
STAR_C = hexc('#ffd24a')
DENIM = hexc('#4a6a8a'); DAD_HAIR = ('short', hexc('#2a1a10'))
SHOP_C = hexc('#6b6a52')
DAU_HAIR = ('pony', hexc('#5a3420'))
UD = 56            # dad
US = 56            # shopkeeper
COUNTER_Y = 1200   # counter top
STOOL_X = 240      # baby carrier stool (shop, 1996)

# beats
STRUM0, STRUM1 = 0.4, 2.8      # last song in 1996
HAND0, HAND1 = 2.9, 3.6        # guitar onto the counter
PULL0, PULL1 = 3.7, 4.2        # shopkeeper pulls it away
BAG0, BAG1 = 4.25, 4.7         # groceries + rent slide over
TAKE = 4.85                    # dad takes the envelope
LEAVE = 5.3                    # turns to leave
LOOK = 6.0                     # looks back
CUT_B = 6.45                   # street window montage
YEARS_B = [(6.45, '2003', '$150'), (8.85, '2011', '$400'), (11.0, '2019', '$900')]
CUT_C = 13.1                   # 2026 shop
CUT_D = 15.5                   # living room
GIVE = 16.5                    # box onto his lap
LID0, LID1 = 17.0, 17.7
REVEAL = 17.75
LIFT0, LIFT1 = 18.3, 19.1
PLAY0 = 19.2
MEM0, MEM1 = 20.0, 24.2        # memory bubble
THESIS = 24.8
FADE = 0.35

# ------------------------------------------------------------------ helpers
def wtext(ctx, s, x, y, size, col, a=1.0, rot=0.0, font=ANTON):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if font != ANTON else cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    ex = ctx.text_extents(s); ctx.move_to(-ex[2] / 2 - ex[0], size * 0.36); ctx.text_path(s); setc(ctx, col, a); ctx.fill(); ctx.restore()

def note(ctx, x, y, s, col, a=1.0, double=False):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(0, 0, s * 0.42, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
    line(ctx, [(s * 0.48, 0), (s * 0.48, -s * 1.5)], s * 0.16, col, a)
    if double:
        ctx.new_path(); ctx.save(); ctx.translate(s * 1.3, -s * 0.3); ctx.scale(1.25, 1.0); ctx.arc(0, 0, s * 0.42, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
        line(ctx, [(s * 1.78, -s * 0.3), (s * 1.78, -s * 1.8)], s * 0.16, col, a)
        line(ctx, [(s * 0.48, -s * 1.5), (s * 1.78, -s * 1.8)], s * 0.3, col, a)
    else:
        line(ctx, [(s * 0.48, -s * 1.5), (s * 0.95, -s * 1.05)], s * 0.16, col, a)
    ctx.restore()

def guitar(ctx, x, y, ang, s, a=1.0, glow_k=0.0, star_k=1.0):
    """acoustic guitar; body centre at (x,y), neck points along ang; s = body scale"""
    if a <= 0: return
    if glow_k > 0: glow(ctx, x, y, s * 2.4, hexc('#ffd27a'), 0.45 * glow_k * a)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    wood = hexc('#c9823a'); edge = hexc('#6e4020'); neck = hexc('#4a2e1a')
    # neck + headstock
    rect(ctx, s * 0.55, -s * 0.085, s * 1.25, s * 0.17, neck, a)
    for k in range(1, 7): rect(ctx, s * (0.62 + k * 0.17), -s * 0.085, s * 0.025, s * 0.17, hexc('#c8c0a8'), 0.7 * a)
    rrect(ctx, s * 1.78, -s * 0.14, s * 0.32, s * 0.28, s * 0.06, neck, a)
    for k in range(3):
        circle(ctx, s * (1.86 + k * 0.09), -s * 0.17, s * 0.035, hexc('#e8e0c8'), a); circle(ctx, s * (1.86 + k * 0.09), s * 0.17, s * 0.035, hexc('#e8e0c8'), a)
    # body (two bouts)
    for (cx_, r) in ((-0.28, 0.5), (0.25, 0.39)):
        circle(ctx, s * cx_, 0, s * r + s * 0.05, edge, a)
    for (cx_, r) in ((-0.28, 0.5), (0.25, 0.39)):
        circle(ctx, s * cx_, 0, s * r, wood, a)
    circle(ctx, s * -0.36, -s * 0.16, s * 0.22, hexc('#e3a35a'), 0.45 * a)
    circle(ctx, s * 0.2, 0, s * 0.15, hexc('#2a1a10'), a)
    ctx.new_path(); ctx.arc(s * 0.2, 0, s * 0.19, 0, 6.3); ctx.set_line_width(s * 0.03); setc(ctx, hexc('#7a4a22'), a); ctx.stroke()
    rect(ctx, -s * 0.42, -s * 0.16, s * 0.07, s * 0.32, hexc('#3a2010'), a)
    for k in range(-2, 3):
        line(ctx, [(-s * 0.39, k * s * 0.03), (s * 1.8, k * s * 0.025)], max(0.8, s * 0.012), hexc('#f2ecd8'), 0.8 * a)
    # the little star sticker
    if star_k > 0:
        star(ctx, -s * 0.5, s * 0.22, s * 0.16, STAR_C, a * star_k)
    ctx.restore()

def neck_dir(f, elev=0.45):
    return math.atan2(-math.sin(elev), f * math.cos(elev))

def along(x, y, ang, d, p=0.0):
    return (x + math.cos(ang) * d - math.sin(ang) * p, y + math.sin(ang) * d + math.cos(ang) * p)

def held_guitar(sk, seated=False):
    u, f = sk['u'], sk['f']; hp = sk['hip']
    s = 0.95 * u
    if seated: c = (hp[0] + f * 0.5 * u, hp[1] - 0.22 * u)
    else: c = (hp[0] + f * 0.42 * u, hp[1] - 0.2 * u)
    return c, neck_dir(f, 0.42), s

def play_targets(d, c, ang, s, t, strum=True):
    sx, sy = along(c[0], c[1], ang, -0.02 * s, 0.0)
    osc = (0.16 * math.sin(t * 13.0)) * s if strum else 0.0
    fret = along(c[0], c[1], ang, 1.25 * s, 0.0)
    d['fa_t'] = (sx, sy + osc); d['ba_t'] = fret

def basket(ctx, x, y, t, a=1.0, wave=0.0, carried=False):
    """baby carrier: (x,y) = bottom centre"""
    if a <= 0: return
    line(ctx, [(x - 36, y - 34), (x - 30, y - 70), (x, y - 82), (x + 30, y - 70), (x + 36, y - 34)], 5, hexc('#8a5a32'), a)
    circle(ctx, x - 12, y - 46, 16, HEAD, a)
    ctx.new_path(); ctx.arc(x - 12, y - 46, 16, 0, 6.3); ctx.set_line_width(2.5); setc(ctx, HEAD_O, a); ctx.stroke()
    circle(ctx, x - 6, y - 49, 2.4, hexc('#0d1a33'), a)
    ctx.new_path(); ctx.arc(x - 6, y - 42, 4, 0.2, 2.9); ctx.set_line_width(2); setc(ctx, hexc('#0d1a33'), a); ctx.stroke()
    if wave > 0:
        for k, ph in enumerate((0, 1.7)):
            hx = x + 4 + k * 16 + 4 * math.sin(t * 8 + ph); hy = y - 50 - 12 * wave - 6 * abs(math.sin(t * 6 + ph))
            line(ctx, [(x + 2 + k * 10, y - 36), (hx, hy)], 4, hexc('#f6c9d4'), a); circle(ctx, hx, hy, 4.5, hexc('#f6c9d4'), a)
    rrect(ctx, x - 44, y - 40, 88, 40, 12, hexc('#c89a5a'), a)
    for k in range(5): rect(ctx, x - 40 + k * 18, y - 38, 3, 36, hexc('#a87a40'), 0.6 * a)
    rrect(ctx, x - 40, y - 46, 70, 14, 7, hexc('#f6c9d4'), a)

def grocery_bag(ctx, x, y, a=1.0):
    """bottom centre"""
    if a <= 0: return
    line(ctx, [(x - 6, y - 70), (x - 2, y - 96)], 9, hexc('#d9a441'), a)
    circle(ctx, x + 12, y - 76, 13, hexc('#4a9a4a'), a); circle(ctx, x + 22, y - 82, 9, hexc('#5ab05a'), a)
    rrect(ctx, x - 20, y - 86, 18, 28, 4, hexc('#f2ece0'), a)
    rect(ctx, x - 30, y - 70, 60, 70, hexc('#c9a06a'), a)
    rect(ctx, x - 30, y - 70, 60, 6, hexc('#a8804a'), a)

def envelope(ctx, x, y, a=1.0, txt="RENT", sc=1.0, money=False):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    if money:
        for k in range(3): rect(ctx, -26 + k * 4, -24 - k * 3, 40, 16, hexc('#8fc48a'), a)
    rect(ctx, -36, -22, 72, 44, hexc('#f6f1e4'), a)
    line(ctx, [(-36, -22), (0, 2), (36, -22)], 2.5, hexc('#b8ae98'), a)
    wtext(ctx, txt, 0, 8, 20, hexc('#c8423a'), a)
    ctx.restore()

# ------------------------------------------------------------------ cameras
CAM_A = [(0, 1.7, 480), (2.6, 1.82, 440), (3.1, 1.7, 540), (5.0, 1.7, 530), (6.6, 1.75, 440)]
CAM_B = [(CUT_B, 1.55, 540), (CUT_C, 1.62, 540)]
CAM_C = [(CUT_C, 1.7, 600), (CUT_D, 1.82, 570)]
CAM_D = [(CUT_D, 1.6, 520), (17.2, 1.7, 610), (18.1, 2.05, 660), (19.4, 2.05, 660), (20.3, 1.75, 600), (24.4, 1.75, 600), (25.8, 1.5, 540), (30, 1.5, 540)]

def cam(CAM, t):
    def c(z, x): return z, x, FLOOR - 480 / z
    if t <= CAM[0][0]: return c(*CAM[0][1:])
    for (t0, z0, x0), (t1, z1, x1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return c(lerp(z0, z1, k), lerp(x0, x1, k))
    return c(*CAM[-1][1:])

# ------------------------------------------------------------------ SHOP (1996 / 2026 / memory)
def shop_room(ctx, t, era):
    old = era == '2026'
    vgrad(ctx, 300, FLOOR, hexc('#3b2c26') if not old else hexc('#3e3030'), hexc('#5a4234'), -400, 1500)
    # rainy window (left)
    x0, y0, w, h = 120, 860, 250, 250
    vgrad(ctx, y0, y0 + h, hexc('#1a2238'), hexc('#2e3a58'), x0, x0 + w)
    rnd = random.Random(3)
    for k in range(26):
        rx = x0 + rnd.uniform(5, w - 5); ph = (t * 1.6 + rnd.random()) % 1; ry = y0 + ph * h
        line(ctx, [(rx, ry), (rx - 4, ry + 22)], 2, hexc('#9fb0d8'), 0.55)
    for (xx, yy, ww, hh) in [(x0 - 10, y0 - 10, w + 20, 12), (x0 - 10, y0 + h - 2, w + 20, 14), (x0 - 10, y0 - 10, 12, h + 20), (x0 + w - 2, y0 - 10, 12, h + 20), (x0 + w / 2 - 5, y0, 10, h)]:
        rect(ctx, xx, yy, ww, hh, hexc('#2a1c14'))
    # shelves behind the counter with pawned things
    for i, y in enumerate((990, 1100)):
        rect(ctx, 560, y, 420, 10, hexc('#2a1c14'))
    circle(ctx, 610, 960, 24, hexc('#e8dcc0')); circle(ctx, 610, 960, 4, hexc('#3a2a1a')); line(ctx, [(610, 960), (610, 944)], 3, hexc('#3a2a1a'))
    rrect(ctx, 660, 940, 90, 50, 8, hexc('#7a3a2e')); circle(ctx, 690, 965, 14, hexc('#2a1a10')); rect(ctx, 715, 952, 26, 6, hexc('#e8dcc0'))
    rect(ctx, 790, 930, 10, 60, hexc('#c8b070')); ctx.new_path(); ctx.move_to(770, 930); ctx.line_to(820, 930); ctx.line_to(808, 900); ctx.line_to(782, 900); ctx.close_path(); setc(ctx, hexc('#e8c060')); ctx.fill()
    rrect(ctx, 850, 956, 70, 34, 6, hexc('#2c3150')); rect(ctx, 858, 962, 30, 20, hexc('#6fa8d8'))
    rrect(ctx, 590, 1050, 60, 50, 6, hexc('#5a6a7a')); circle(ctx, 700, 1072, 26, hexc('#d9a441')); rect(ctx, 740, 1060, 80, 40, hexc('#8a8a8a'))
    rrect(ctx, 850, 1045, 90, 55, 10, hexc('#3a5a4a'))
    # neon sign
    g = 0.85 + 0.15 * math.sin(t * 7) if not old else 1.0
    glow(ctx, 660, 880, 160, hexc('#ff5a6a'), 0.18 * g)
    wtext(ctx, "PAWN & MUSIC", 660, 880, 40, hexc('#ff8a8a'), g)
    # raised floor behind counter, front floor
    rect(ctx, -400, FLOOR, 1900, 400, hexc('#3a281c'))
    for k in range(8): rect(ctx, -400, FLOOR + 26 + k * 70, 1900, 3, hexc('#24160e'), 0.5)
    warmglow(ctx, 600, 980, 520, 0.12)

def counter(ctx):
    rect(ctx, 540, COUNTER_Y, 520, 14, hexc('#8a5a32'))
    rect(ctx, 552, COUNTER_Y + 14, 500, FLOOR - COUNTER_Y - 14, hexc('#5a3a22'))
    for k in range(4): rrect(ctx, 572 + k * 120, COUNTER_Y + 40, 96, 100, 6, hexc('#4a2e1a'))
    # register
    rrect(ctx, 900, COUNTER_Y - 70, 90, 70, 8, hexc('#4a4a52')); rect(ctx, 912, COUNTER_Y - 62, 66, 22, hexc('#9fd3a0'))

def stool(ctx, x):
    rect(ctx, x - 50, 1250, 100, 12, hexc('#6a4228')); rect(ctx, x - 44, 1262, 8, FLOOR - 1262, hexc('#4a2e1a')); rect(ctx, x + 36, 1262, 8, FLOOR - 1262, hexc('#4a2e1a'))

def shopkeeper(t, old=False):
    d = dict(x=770, ground=1300, u=US, f=-1, pose=dict(STAND), coat=SHOP_C, skirt=False, buttons=(3, 3),
             hair=('short', GREY if old else hexc('#5a4a3a')), glasses=True, mouth='flat', brow='flat')
    if old: d['mouth'] = 'smile'; d['brow'] = 'up'; d['pose'] = dict(STAND, lean=0.08)
    return d

def shop_1996(ctx, t, cache, memory=False):
    shop_room(ctx, t, '1996')
    stool(ctx, STOOL_X)
    gpos = None   # guitar placement when not held
    carrier_held = False
    # ---- dad
    d = dict(x=430, ground=FLOOR, u=UD, f=-1, pose=dict(STAND), coat=DENIM, skirt=False, buttons=(0, 0), hair=DAD_HAIR, mouth='smile', brow='flat')
    phase = 'play' if (memory or t < HAND0) else None
    if memory: t = STRUM0 + 0.2 + (t % 2.2)
    if phase == 'play':
        d['mouth'] = 'o' if int(t * 2.5) % 2 else 'smile'; d['brow'] = 'up'
        d['pose'] = dict(STAND, head=0.12, lean=0.04 + 0.02 * math.sin(t * 2))
        d['eyes_closed'] = 1.6 < t < 2.3
    elif t < HAND1:
        k = eio((t - HAND0) / (HAND1 - HAND0))
        d['f'] = 1; d['x'] = lerp(430, 500, k); d['pose'] = walk_pose(t * 6, amp=0.4) if k < 0.95 else dict(STAND)
        d['brow'] = 'sad'; d['mouth'] = 'flat'
    elif t < LEAVE:
        d['f'] = 1; d['x'] = 500; d['pose'] = dict(STAND, head=0.18, lean=0.05); d['brow'] = 'sad'; d['mouth'] = 'flat'
    else:
        k = clamp((t - LEAVE) / 0.6)
        d['f'] = -1; d['x'] = lerp(500, 330, eio(k)); d['brow'] = 'sad'; d['mouth'] = 'flat'
        d['pose'] = walk_pose(t * 6, amp=0.45) if k < 1 else dict(STAND)
        if t > LOOK: d['f'] = 1; d['pose'] = dict(STAND, head=0.05)
        carrier_held = t > LEAVE + 0.6
    d = alive(d, t, 1)
    sk0 = skeleton(dict(d))
    gc = None
    if phase == 'play':
        gc, ang, s = held_guitar(sk0); play_targets(d, gc, ang, s, t, strum=STRUM0 < t < STRUM1)
    elif t < HAND1:
        c0, a0, s = held_guitar(dict(sk0, f=-1, hip=(430, sk0['hip'][1]))); k = eio((t - HAND0) / (HAND1 - HAND0))
        c1 = (620, COUNTER_Y - 12); gc = (lerp(c0[0], c1[0], k), lerp(c0[1], c1[1], k) - 20 * math.sin(math.pi * k)); ang = lerp(a0, 0.0, k)
        d['fa_t'] = along(gc[0], gc[1], ang, 0.1 * s); d['ba_t'] = along(gc[0], gc[1], ang, 0.9 * s)
    else:
        s = 0.95 * UD; ang = 0.0
        k = eio((t - PULL0) / (PULL1 - PULL0)); gpos = (lerp(620, 735, k), COUNTER_Y - 12)
        if t < PULL0 + 0.15: d['fa_t'] = (gpos[0] - 10, gpos[1] - 6)   # last touch
        if t < LEAVE:
            if t > TAKE - 0.25 and t < TAKE + 0.25: d['fa_t'] = (640, COUNTER_Y - 14)
            if t > BAG1 and t < LEAVE: d['ba_t'] = (612, COUNTER_Y - 70) if t > TAKE else None
    if t >= LEAVE and not memory:
        bag_h = (sk0['sh'][0] - sk0['f'] * 0.3 * UD, sk0['sh'][1] + 1.3 * UD); d['ba_t'] = bag_h
        if carrier_held: d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.45 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
        elif t > LEAVE + 0.35: d['fa_t'] = (STOOL_X + 6, 1170)
    # ---- shopkeeper (behind counter)
    if not memory:
        sd = shopkeeper(t)
        if HAND1 - 0.2 < t < PULL1 + 0.1: sd['fa_t'] = (max(gpos[0] if gpos else 620, 660) + 40, COUNTER_Y - 14)
        if BAG0 - 0.1 < t < BAG1 + 0.1:
            kb = eio((t - BAG0) / (BAG1 - BAG0)); sd['fa_t'] = (lerp(760, 640, kb) + 30, COUNTER_Y - 60)
        if PULL1 < t < BAG0 + 0.2: sd['mouth'] = 'flat'
        draw_figure(ctx, alive(sd, t, 2))
    counter(ctx)
    # ---- objects on the counter
    if gpos is not None and not memory:
        guitar(ctx, gpos[0], gpos[1], 0.0, 0.95 * UD, a=1.0)
    if not memory and t > BAG0:
        kb = eio((t - BAG0) / (BAG1 - BAG0)); bx = lerp(760, 640, kb)
        if t < LEAVE + 0.05: grocery_bag(ctx, bx - 28 if t < TAKE else 612, COUNTER_Y)
        if t < TAKE + 0.1: envelope(ctx, bx + 36 if t < TAKE else lerp(bx + 36, 610, sstep(TAKE - 0.1, TAKE + 0.1, t)), COUNTER_Y - 20)
    # carrier on the stool / in his hand
    wave = sstep(STRUM0, STRUM0 + 0.4, t) * (1 - sstep(STRUM1, STRUM1 + 0.3, t)) if not memory else 1.0
    if not carrier_held: basket(ctx, STOOL_X, 1250, t, wave=wave)
    if phase == 'play':   # notes floating from the guitar to the baby
        for k in range(5):
            ph = ((t - STRUM0) * 0.55 + k / 5) % 1
            if t < STRUM0 + 0.05 or (not memory and t > STRUM1 + 0.4): break
            p = bez((gc[0] - 10, gc[1] - 30), (STOOL_X + 10, 1150), ph, 120)
            note(ctx, p[0], p[1], 15, hexc('#ffe9b0'), math.sin(math.pi * ph) * (1 - sstep(STRUM1, STRUM1 + 0.4, t) if not memory else 1.0), double=k % 2 == 0)
    if t >= LEAVE and not memory: grocery_bag(ctx, bag_h[0], bag_h[1] + 62)
    dsk = draw_figure(ctx, d)
    if gc is not None:
        guitar(ctx, gc[0], gc[1], ang, 0.95 * UD)
        # re-draw the strumming arm on top of the guitar
        if phase == 'play':
            h = dsk['hand_f']; sh = dsk['sh']
            e, _ = ik(sh, h, UD * L['ua'], UD * L['fa'], dsk['f'], 1)
            line(ctx, [sh, e, h], 0.22 * UD * 0.95, BODY); circle(ctx, h[0], h[1], 0.13 * UD, BODY)
    if t >= LEAVE and not memory:
        if carrier_held: basket(ctx, dsk['hand_f'][0], dsk['hand_f'][1] + 76, t, carried=True)
    if TAKE < t < LEAVE + 0.3 and not memory:   # envelope tucked into his jacket
        sh = dsk['sh']; envelope(ctx, sh[0] + 14, sh[1] + 34, 1 - sstep(LEAVE, LEAVE + 0.3, t), sc=0.6)
    cache['dad96'] = dsk
    return dsk

def set_a(ctx, t, cache):
    z, cx, cy = cam(CAM_A, t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    sk = shop_1996(ctx, t, cache)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    bubbles = []
    if LOOK + 0.05 < t < CUT_B + 0.3:
        bubbles.append((M(*sk['head']), ["I'll get it back."], sstep(LOOK + 0.05, LOOK + 0.2, t), True))
    return bubbles

# ------------------------------------------------------------------ STREET (window montage)
def street(ctx, t, tag):
    vgrad(ctx, 200, FLOOR, hexc('#5a2e26'), hexc('#6e3a2e'), -400, 1500)
    for r in range(30):   # bricks
        y = 260 + r * 36; off = 0 if r % 2 else 40
        for c in range(-6, 22): rect(ctx, -400 + c * 80 + off, y, 3, 36, hexc('#4a2620'), 0.5)
        rect(ctx, -400, y, 1900, 3, hexc('#4a2620'), 0.5)
    # sign board
    rrect(ctx, 340, 790, 400, 70, 10, hexc('#1e2433'))
    wtext(ctx, "PAWN & MUSIC", 540, 825, 44, hexc('#ffd27a'))
    # window
    x0, y0, x1, y1 = 230, 885, 850, 1250
    rect(ctx, x0 - 16, y0 - 16, x1 - x0 + 32, y1 - y0 + 32, hexc('#2a1c14'))
    vgrad(ctx, y0, y1, hexc('#3a2a20'), hexc('#1e140e'), x0, x1)
    warmglow(ctx, 540, 980, 360, 0.28)
    for xx in (330, 750): circle(ctx, xx, 1060, 26, hexc('#e8dcc0'), 0.5); rect(ctx, xx - 30, 1180, 60, 40, hexc('#5a4a3a'), 0.6)
    # stand + guitar
    line(ctx, [(500, 1240), (540, 1180), (580, 1240)], 5, hexc('#1a1a1a'))
    guitar(ctx, 540, 1130, -math.pi / 2 + 0.06, 62, glow_k=0.25)
    # price tag on a string from the neck
    tx, ty = 612, 1000 + 4 * math.sin(t * 2)
    line(ctx, [(545, 1040), (tx - 20, ty - 20)], 2, hexc('#e8e0c8'))
    ctx.save(); ctx.translate(tx, ty); ctx.rotate(0.12 + 0.04 * math.sin(t * 2))
    rrect(ctx, -40, -26, 92, 54, 6, hexc('#fbf3dc')); circle(ctx, -30, -16, 4, hexc('#3a2a1a'))
    wtext(ctx, tag, 8, 0, 34, hexc('#c8423a')); ctx.restore()
    # glass sheen
    ctx.save(); ctx.new_path(); ctx.move_to(x0 + 40, y0); ctx.line_to(x0 + 120, y0); ctx.line_to(x0 + 20, y1); ctx.line_to(x0 - 60 + 40, y1); ctx.close_path(); setc(ctx, hexc('#ffffff'), 0.06); ctx.fill(); ctx.restore()
    rect(ctx, x0 - 24, y1 + 16, x1 - x0 + 48, 14, hexc('#3a2820'))
    # sidewalk + road
    rect(ctx, -400, FLOOR, 1900, 110, hexc('#5c5a60'))
    for k in range(-4, 16): rect(ctx, k * 120, FLOOR, 3, 110, hexc('#46444a'))
    rect(ctx, -400, FLOOR + 110, 1900, 16, hexc('#8a8890'))
    vgrad(ctx, FLOOR + 126, 2100, hexc('#26262c'), hexc('#16161a'), -400, 1500)
    for k in range(-2, 10): rect(ctx, k * 200 + 40, FLOOR + 260, 110, 10, hexc('#d8c060'), 0.6)

def walker(t, t0, x0, x1, xs, stop0, stop1, u, coat, hair, seed, **kw):
    """walks x0->xs, stands stop0..stop1, then xs->x1"""
    d = dict(ground=FLOOR, u=u, f=1, coat=coat, skirt=hair[0] == 'pony', skirt_len=0.15, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw)
    if t < stop0:
        k = clamp((t - t0) / (stop0 - t0)); d['x'] = lerp(x0, xs, k); d['pose'] = walk_pose(t * 6.2 + seed, amp=0.6)
    elif t < stop1:
        d['x'] = xs; d['pose'] = dict(STAND, head=-0.22)
    else:
        k = clamp((t - stop1) / 0.9); d['x'] = lerp(xs, x1, k * k); d['pose'] = walk_pose(t * 6.2 + seed, amp=0.6)
    return d

def set_b(ctx, t, cache):
    z, cx, cy = cam(CAM_B, t)
    yi = 0
    for i, (t0, _, _) in enumerate(YEARS_B):
        if t >= t0: yi = i
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    street(ctx, t, YEARS_B[yi][2])
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    bubbles = []
    if yi == 0:   # 2003: dad + little girl, she points, he keeps walking (doesn't look)
        g = walker(t, CUT_B, 80, 960, 400, 7.45, 8.25, 30, hexc('#e9a23b'), DAU_HAIR, 0.0, headr=1.15)
        dd = walker(t, CUT_B, 10, 890, 330, 7.45, 8.25, 56, DENIM, DAD_HAIR, 0.0, mouth='flat')
        if 7.45 <= t < 8.25:
            g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] - 1.3 * sk['u'])); g['pose'] = dict(STAND, head=-0.3); g['mouth'] = 'o'; g['brow'] = 'up'
            dd['pose'] = dict(STAND, head=0.22, lean=0.06); dd['brow'] = 'sad'
        gs0 = skeleton(dict(g))
        hand = (gs0['sh'][0] - 0.75 * 30, gs0['sh'][1] + 0.9 * 30)
        g['ba_t'] = hand; dd['fa_t'] = (hand[0] + 3, hand[1] - 2)
        dsk = draw_figure(ctx, alive(dd, t, 1)); gsk = draw_figure(ctx, alive(g, t, 2))
        if 7.5 < t < 8.3: bubbles.append((M(gsk['head'][0] + 20, dsk['head'][1] - 30), ["Daddy, look!"], sstep(7.5, 7.65, t) * (1 - sstep(8.15, 8.3, t)), False))
    elif yi == 1:   # 2011: teen alone, hand on the glass
        tn = walker(t, YEARS_B[1][0], 60, 980, 340, 9.5, 10.45, 46, hexc('#7d5ba6'), DAU_HAIR, 1.0)
        if 9.5 <= t < 10.45:
            tn['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] - 1.1 * sk['u'])); tn['pose'] = dict(STAND, head=-0.25); tn['brow'] = 'sad'; tn['mouth'] = 'flat'
        sk = draw_figure(ctx, alive(tn, t, 3))
        if 9.6 < t < 10.6: bubbles.append((M(*sk['head']), ["That was Dad's."], sstep(9.6, 9.75, t) * (1 - sstep(10.45, 10.6, t)), True))
    else:         # 2019: waitress apron, counting her tips
        wn = walker(t, YEARS_B[2][0], 60, 990, 340, 11.7, 12.55, 52, hexc('#3d7c8a'), DAU_HAIR, 2.0)
        wn['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.55 * sk['u'])); wn['ba_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.65 * sk['u']))
        if 11.7 <= t < 12.55: wn['pose'] = dict(STAND, head=-0.15); wn['mouth'] = 'smile'; wn['brow'] = 'up'
        def apron(c_, sk):
            hp = sk['hip']; sh = sk['sh']
            p = lerp2(hp, sh, 0.55)
            rrect(c_, p[0] - 0.05 * sk['u'] + sk['f'] * 0.05 * sk['u'], p[1], 0.34 * sk['u'], 0.75 * sk['u'], 4, hexc('#f4f1ea'))
        wn['front_extra'] = apron
        sk = draw_figure(ctx, alive(wn, t, 4))
        h = sk['hand_f']; envelope(ctx, h[0] + 6, h[1] - 8, sc=0.55, txt="TIPS", money=True)
        if 11.8 < t < 12.7: bubbles.append((M(*sk['head']), ["Almost..."], sstep(11.8, 11.95, t) * (1 - sstep(12.55, 12.7, t)), True))
    ctx.restore()
    return bubbles

# ------------------------------------------------------------------ SHOP 2026
def set_c(ctx, t, cache):
    z, cx, cy = cam(CAM_C, t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    shop_room(ctx, t, '2026')
    sd = shopkeeper(t, old=True)
    k = eio((t - 13.9) / 0.6)
    gx = lerp(760, 640, k)
    sd['fa_t'] = (gx + 50, COUNTER_Y - 30) if t < 14.6 else None
    if t > 14.6: sd['pose'] = dict(STAND, lean=0.06); sd['eyes_closed'] = 14.9 < t < 15.3
    draw_figure(ctx, alive(sd, t, 2))
    counter(ctx)
    wn = dict(x=lerp(380, 500, eio((t - CUT_C) / 0.5)), ground=FLOOR, u=54, f=1, pose=dict(STAND), coat=hexc('#c8423a'), skirt=True, skirt_len=0.18,
              buttons=(3, 3), hair=DAU_HAIR, mouth='smile', brow='up')
    if t < CUT_C + 0.5: wn['pose'] = walk_pose(t * 6, amp=0.5)
    env_a = 1.0
    if t < 13.95: wn['fa_t'] = (lerp(560, 612, sstep(13.5, 13.8, t)), COUNTER_Y - 22 - 30 * (1 - sstep(13.5, 13.8, t)))
    held = t >= 14.6
    sk0 = skeleton(dict(wn))
    if held:
        q = eio((t - 14.6) / 0.45)
        c0 = (640, COUNTER_Y - 30); c1 = (sk0['sh'][0] + 0.3 * 54, sk0['hip'][1] - 0.35 * 54)
        gc = (lerp(c0[0], c1[0], q), lerp(c0[1], c1[1], q)); ga = lerp(0.0, -math.pi / 2 + 0.35, q)
        wn['fa_t'] = along(gc[0], gc[1], ga, 0.25 * 44, 10); wn['ba_t'] = along(gc[0], gc[1], ga, 1.1 * 44)
        wn['eyes_closed'] = t > 15.0; wn['pose'] = dict(STAND, head=0.12 * q, lean=0.05 * q)
    else:
        guitar(ctx, gx, COUNTER_Y - 30, 0.0, 44, glow_k=sstep(13.9, 14.4, t) * 0.8)
    # envelope on the counter, slides to him
    ex_ = lerp(612, 820, sstep(14.2, 14.8, t))
    if t > 13.8: envelope(ctx, ex_, COUNTER_Y - 18, 1 - sstep(14.8, 15.0, t), txt="FOR DAD", sc=0.9)
    sk = draw_figure(ctx, alive(wn, t, 5))
    if t < 13.8: envelope(ctx, sk['hand_f'][0] + 8, sk['hand_f'][1] - 4, txt="FOR DAD", sc=0.9)
    if held:
        guitar(ctx, gc[0], gc[1], ga, 44)
        h = sk['hand_f']; circle(ctx, h[0], h[1], 0.14 * 54, BODY)
    ctx.restore()
    return []

# ------------------------------------------------------------------ LIVING ROOM 2026
CHAIR_X = 720
SEAT_HIP = FLOOR - 1.1 * UD
STOOL2_X = 520
UW = 52

def living(ctx, t):
    vgrad(ctx, 300, FLOOR, hexc('#4a3238'), hexc('#5e4040'), -400, 1500)
    for k in range(-8, 30): rect(ctx, k * 60, 1150, 3, FLOOR - 1150, hexc('#3a2630'), 0.4)
    rect(ctx, -400, 1146, 1900, 6, hexc('#3a2630'), 0.6)
    # window, snowy night
    x0, y0, w, h = 140, 860, 200, 230
    vgrad(ctx, y0, y0 + h, hexc('#0e1428'), hexc('#2a3a60'), x0, x0 + w)
    rnd = random.Random(8)
    for k in range(24):
        ph = (t * 0.15 + k / 24) % 1
        circle(ctx, x0 + rnd.uniform(4, w - 4) + 6 * math.sin(t + k), y0 + ph * h, rnd.uniform(2, 4), hexc('#ffffff'), 0.9)
    for (xx, yy, ww, hh) in [(x0 - 10, y0 - 10, w + 20, 12), (x0 - 10, y0 + h - 2, w + 20, 14), (x0 - 10, y0 - 10, 12, h + 20), (x0 + w - 2, y0 - 10, 12, h + 20), (x0 + w / 2 - 5, y0, 10, h)]:
        rect(ctx, xx, yy, ww, hh, hexc('#e8dcc8'))
    # framed photo: young dad with a guitar
    rect(ctx, 470, 880, 120, 96, hexc('#d8c8a8')); rect(ctx, 480, 890, 100, 76, hexc('#c8a878'))
    circle(ctx, 512, 914, 10, hexc('#6a5a48')); line(ctx, [(512, 924), (512, 950)], 6, hexc('#6a5a48'))
    ctx.save(); ctx.translate(540, 944); ctx.rotate(-0.4); rect(ctx, -10, -4, 36, 6, hexc('#6a4a2a')); circle(ctx, -14, 0, 10, hexc('#8a5a32')); ctx.restore()
    # lamp
    rect(ctx, 930, 960, 8, FLOOR - 960, hexc('#2a1c14')); ctx.new_path(); ctx.move_to(890, 960); ctx.line_to(980, 960); ctx.line_to(960, 900); ctx.line_to(910, 900); ctx.close_path(); setc(ctx, hexc('#f2d49a')); ctx.fill()
    warmglow(ctx, 934, 960, 420, 0.22)
    # floor + rug
    vgrad(ctx, FLOOR, 2100, hexc('#6a4a34'), hexc('#3a2818'), -400, 1500)
    for k in range(8): rect(ctx, -400, FLOOR + 30 + k * 80, 1900, 3, hexc('#2a1a10'), 0.4)
    ctx.new_path(); ctx.save(); ctx.translate(620, FLOOR + 60); ctx.scale(380, 40); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a3a3a'), 0.75); ctx.fill()

def xtree(ctx, t, x=250):
    rect(ctx, x - 12, FLOOR - 40, 24, 40, hexc('#5a3a22'))
    for i, (w, y) in enumerate([(130, FLOOR - 40), (104, FLOOR - 120), (78, FLOOR - 195), (50, FLOOR - 260)]):
        ctx.new_path(); ctx.move_to(x - w, y); ctx.line_to(x + w, y); ctx.line_to(x, y - 120); ctx.close_path(); setc(ctx, hexc(['#1f5a36', '#256a3e', '#2c7646', '#34824e'][i])); ctx.fill()
    star(ctx, x, FLOOR - 385, 22, STAR_C)
    rnd = random.Random(2)
    for k in range(18):
        yy = rnd.uniform(FLOOR - 330, FLOOR - 50); spread = (yy - (FLOOR - 380)) / 340 * 120
        xx = x + rnd.uniform(-spread, spread) * 0.85
        c = ['#ff6b6b', '#ffd27a', '#9fd3ff', '#b8f0a8'][k % 4]
        on = 0.6 + 0.4 * math.sin(t * 3 + k * 1.3)
        circle(ctx, xx, yy, 6, hexc(c), on); glow(ctx, xx, yy, 18, hexc(c), 0.25 * on)

def armchair(ctx, x, a=1.0):
    c = hexc('#6a3a4a'); dk = hexc('#4e2a38')
    rrect(ctx, x + 30, SEAT_HIP - 190, 70, 230, 26, dk, a)
    rrect(ctx, x - 80, SEAT_HIP + 6, 180, 54, 16, c, a)
    rect(ctx, x - 70, SEAT_HIP + 60, 12, FLOOR - SEAT_HIP - 60, hexc('#2a1a10'), a); rect(ctx, x + 80, SEAT_HIP + 60, 12, FLOOR - SEAT_HIP - 60, hexc('#2a1a10'), a)

def footstool(ctx, x):
    rrect(ctx, x - 48, FLOOR - 1.1 * UW + 4, 96, 34, 10, hexc('#8a6a4a'))
    for dx in (-36, 30): rect(ctx, x + dx, FLOOR - 1.1 * UW + 38, 8, 1.1 * UW - 38, hexc('#4a2e1a'))

def gift_box(ctx, x, y, ang, lid, a=1.0, glow_k=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    if glow_k > 0: glow(ctx, 0, -10, 150, hexc('#ffd27a'), 0.5 * glow_k * a)
    rect(ctx, -82, -14, 164, 34, hexc('#b8302e'), a)
    rect(ctx, -10, -14, 20, 34, hexc('#e8c060'), a)
    if lid < 1:
        ly = -14 - 60 * eout(lid); lr = 0.5 * lid
        ctx.save(); ctx.translate(30 * lid, ly); ctx.rotate(lr)
        rect(ctx, -86, -16, 172, 18, hexc('#d1342f'), a * (1 - lid))
        rect(ctx, -10, -16, 20, 18, hexc('#ffd27a'), a * (1 - lid))
        if lid < 0.2:
            for s in (-1, 1):
                ctx.new_path(); ctx.save(); ctx.translate(s * 14, -22); ctx.scale(16, 9); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffd27a'), a); ctx.fill()
        ctx.restore()
    ctx.restore()

def set_d(ctx, t, cache):
    z, cx, cy = cam(CAM_D, t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    living(ctx, t)
    warm = sstep(PLAY0, PLAY0 + 2.0, t)
    warmglow(ctx, CHAIR_X - 60, 1220, 420, 0.1 + 0.22 * warm)
    armchair(ctx, CHAIR_X)
    footstool(ctx, STOOL2_X)
    xtree(ctx, t, 230)
    # ---- daughter
    wd = dict(x=0, ground=FLOOR, u=UW, f=1, pose=dict(STAND), coat=hexc('#c8423a'), skirt=True, skirt_len=0.18, buttons=(3, 3), hair=DAU_HAIR, mouth='smile', brow='up')
    box = None
    if t < GIVE - 0.3:
        k = clamp((t - CUT_D) / (GIVE - 0.3 - CUT_D)); wd['x'] = lerp(330, 560, eio(k)); wd['pose'] = walk_pose(t * 6, amp=0.5) if k < 0.98 else dict(STAND)
        sk0 = skeleton(dict(wd)); box = ((sk0['sh'][0] + 0.75 * UW, sk0['sh'][1] + 0.7 * UW), 0.0, 1.0)
    elif t < GIVE + 0.4:
        wd['x'] = 560; wd['pose'] = dict(STAND, lean=0.18 * sstep(GIVE - 0.3, GIVE, t))
        sk0 = skeleton(dict(wd)); q = eio((t - GIVE + 0.3) / 0.6)
        lap = (CHAIR_X - 0.62 * UD, SEAT_HIP - 0.22 * UD - 18)
        b0 = (sk0['sh'][0] + 0.75 * UW, sk0['sh'][1] + 0.7 * UW)
        box = ((lerp(b0[0], lap[0], q), lerp(b0[1], lap[1], q)), 0.0, 1.0)
    else:
        k = sstep(GIVE + 0.4, GIVE + 1.2, t)
        hp0 = skeleton(dict(wd, x=STOOL2_X + 4, pose=dict(STAND)))['hip']
        wd['x'] = STOOL2_X + 4
        if t < GIVE + 0.8:
            wd['x'] = lerp(560, STOOL2_X + 4, sstep(GIVE + 0.4, GIVE + 0.8, t)); wd['pose'] = walk_pose(t * 6, amp=0.4)
        else:
            q = sstep(GIVE + 0.8, GIVE + 1.2, t)
            wd['pose'] = lerp_pose(dict(STAND), dict(lean=0.12, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)), q)
            wd['hip'] = (STOOL2_X + 4, lerp(hp0[1], FLOOR - 1.1 * UW, q))
            wd['fa_t'] = (lambda sk: (sk['hip'][0] + 0.85 * sk['u'], sk['hip'][1] - 0.15 * sk['u']))
            wd['ba_t'] = (lambda sk: (sk['hip'][0] + 0.7 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
        if t > PLAY0 + 0.5:
            wd['mouth'] = 'o' if int(t * 2.5) % 2 else 'smile'; wd['eyes_closed'] = (t % 3) < 1.1
            wd['pose'] = dict(wd['pose'], head=-0.12 + 0.05 * math.sin(t * 2), lean=0.12 + 0.03 * math.sin(t * 1.6))
        if REVEAL < t < PLAY0: wd['mouth'] = 'smile'; wd['brow'] = 'up'
    # ---- dad (seated, faces left)
    dd = dict(x=CHAIR_X, ground=FLOOR, u=UD, f=-1, hip=(CHAIR_X, SEAT_HIP), pose=dict(lean=0.06, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)),
              coat=hexc('#8a5a3a'), skirt=False, buttons=(4, 4), hair=('short', GREY), glasses=True, mouth='smile', brow='flat')
    if t < GIVE: dd['pose']['head'] = -0.1; dd['mouth'] = 'smile'
    sk0 = skeleton(dict(dd))
    gc = None; gang = 0.0; gs = 0.95 * UD; lid = 0.0; boxa = 1.0
    if t >= GIVE + 0.3:
        lap = (CHAIR_X - 0.62 * UD, SEAT_HIP - 0.22 * UD - 18)
        lid = sstep(LID0, LID1, t); boxa = 1 - sstep(LIFT0, LIFT0 + 0.4, t)
        box = (lap, 0.0, boxa)
        if t < LID1: dd['fa_t'] = (lap[0] + 10 + 20 * math.sin(t * 6) * (t > LID0), lap[1] - 18 - 30 * lid); dd['ba_t'] = (lap[0] + 50, lap[1] - 10)
        if t >= REVEAL - 0.1:
            cpos, ca, _ = held_guitar(sk0, seated=True)
            if ca < 0: ca += 2 * math.pi
            q = eio((t - LIFT0) / (LIFT1 - LIFT0))
            gc = (lerp(lap[0], cpos[0], q), lerp(lap[1] - 4, cpos[1], q) - 8 * math.sin(math.pi * q)); gang = lerp(math.pi, ca, q)
            if t < LIFT0:   # hand to mouth, frozen
                dd['fa_t'] = (sk0['head'][0] - 0.3 * UD, sk0['head'][1] + 0.4 * UD); dd['ba_t'] = (gc[0] + 10, gc[1] - 6)
                dd['mouth'] = 'o'; dd['brow'] = 'sad'
            elif t < PLAY0:
                dd['fa_t'] = along(gc[0], gc[1], gang, 0.0, -6); dd['ba_t'] = along(gc[0], gc[1], gang, 1.1 * gs); dd['brow'] = 'sad'; dd['mouth'] = 'smile'
            else:
                play_targets(dd, gc, gang, gs, t, strum=True); dd['mouth'] = 'o' if int(t * 2.5) % 2 else 'smile'; dd['brow'] = 'up'
                dd['pose'] = dict(dd['pose'], head=0.12 + 0.04 * math.sin(t * 1.8))
                dd['eyes_closed'] = 21.0 < t < 22.4
    dsk_pre = None
    # draw order: daughter, box/guitar back parts, dad
    wsk = draw_figure(ctx, alive(wd, t, 6))
    if box is not None and t < GIVE + 0.3:
        (bx, by), ba_, a_ = box
        gift_box(ctx, bx, by, ba_, 0.0, a_)
        circle(ctx, wsk['hand_f'][0], wsk['hand_f'][1], 0.13 * UW, BODY)
    dsk = draw_figure(ctx, alive(dd, t, 7))
    if box is not None and t >= GIVE + 0.3:
        (bx, by), ba_, a_ = box
        gift_box(ctx, bx, by, ba_, lid, a_, glow_k=sstep(REVEAL - 0.2, REVEAL + 0.3, t) * (1 - sstep(LIFT0, LIFT0 + 0.4, t)))
    if gc is not None:
        guitar(ctx, gc[0], gc[1], gang, gs, glow_k=0.6 * (1 - sstep(PLAY0, PLAY0 + 1.0, t)) + 0.2 * warm)
        h = dsk['hand_f']; sh = dsk['sh']
        e, _ = ik(sh, h, UD * L['ua'], UD * L['fa'], -1, 1)
        line(ctx, [sh, e, h], 0.22 * UD * 0.95, BODY); circle(ctx, h[0], h[1], 0.13 * UD, BODY)
        if REVEAL < t < LIFT1 + 0.5:   # the little star pulses
            sp = along(gc[0], gc[1], gang, -0.5 * gs, 0.22 * gs)
            pk = sstep(REVEAL, REVEAL + 0.3, t) * (1 - sstep(LIFT1, LIFT1 + 0.5, t))
            glow(ctx, sp[0], sp[1], 30, STAR_C, 0.8 * pk * (0.7 + 0.3 * math.sin(t * 8)))
    if REVEAL + 0.4 < t < 24.5:
        tear_drops(ctx, dsk, t - REVEAL - 0.4, rate=1.0)
    if t > PLAY0 + 0.2:   # notes drift up across the room
        for k in range(7):
            ph = ((t - PLAY0) * 0.32 + k / 7) % 1
            x = CHAIR_X - 100 - k * 40 + 40 * math.sin(ph * 6 + k); y = SEAT_HIP - 60 - ph * 330
            note(ctx, x, y, 16, hexc('#ffe9b0'), math.sin(math.pi * ph) * sstep(PLAY0 + 0.2, PLAY0 + 0.8, t), double=k % 2 == 1)
    if t > THESIS - 0.5:
        for k in range(5):
            ph = ((t - THESIS) * 0.3 + k / 5) % 1
            heart(ctx, 620 + 50 * math.sin(k * 2 + ph * 4), 1150 - ph * 260, 14, hexc('#ff6b8b'), math.sin(math.pi * ph) * 0.9 * sstep(THESIS - 0.5, THESIS + 0.4, t))
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    cache['dad_head'] = M(*dsk['head'])
    bubbles = []
    if REVEAL + 0.3 < t < LIFT1:
        bubbles.append((M(*dsk['head']), ["...my star."], sstep(REVEAL + 0.3, REVEAL + 0.45, t) * (1 - sstep(LIFT1 - 0.15, LIFT1, t)), False))
    return bubbles

def memory_bubble(ctx, t, cache):
    a = sstep(MEM0, MEM0 + 0.5, t) * (1 - sstep(MEM1 - 0.5, MEM1, t))
    if a <= 0: return
    X, Y, R = 560, 820, 165
    hx, hy = cache.get('dad_head', (560, 1200))
    for k, rr in enumerate([16, 11, 7]):
        p = lerp2((X + 30, Y + R + 26), (hx - 10, hy - 70), k / 3)
        circle(ctx, p[0], p[1], rr, hexc('#f6ead2'), a)
    ctx.push_group()
    ctx.save(); ctx.new_path(); ctx.arc(X, Y, R, 0, 6.3); ctx.clip()
    ctx.save(); ctx.translate(X, Y); ctx.scale(0.95, 0.95); ctx.translate(-335, -1185)
    shop_1996(ctx, t, {}, memory=True)
    ctx.restore()
    rect(ctx, 0, 0, FW, FH, hexc('#c8945a'), 0.38)
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.new_path(); ctx.arc(X, Y, R, 0, 6.3); ctx.set_line_width(8); setc(ctx, hexc('#f6ead2'), a); ctx.stroke()
    label(ctx, "1996", X, Y + R - 22, 30, '#3a2418', a, bg='#f6ead2')

# ------------------------------------------------------------------ frame
SETS = [(0.0, set_a), (CUT_B, set_b), (CUT_C, set_c), (CUT_D, set_d)]

def year_label(t):
    if t < CUT_B: return "1996", 1.0
    if t < CUT_C:
        yi = 0
        for i, (t0, _, _) in enumerate(YEARS_B):
            if t >= t0: yi = i
        return YEARS_B[yi][1], 1.0
    if t < THESIS - 0.6: return "2026", 1.0 - sstep(THESIS - 0.9, THESIS - 0.6, t)
    return None, 0

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.04, 0.03, 0.04); ctx.paint()
    idx = 0
    for i, (t0, _) in enumerate(SETS):
        if t >= t0: idx = i
    bubbles = []
    # outgoing set under the incoming one during a short cross-fade
    if idx > 0 and t < SETS[idx][0] + FADE:
        bubbles_prev = SETS[idx - 1][1](ctx, t, cache)
        ctx.push_group()
        bubbles = SETS[idx][1](ctx, t, cache)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(sstep(SETS[idx][0], SETS[idx][0] + FADE, t))
    else:
        bubbles = SETS[idx][1](ctx, t, cache)
    if idx == 3: memory_bubble(ctx, t, cache)
    for (tip, lines, a, th) in bubbles:
        if a > 0: bubble(ctx, tip[0], tip[1] - 60, lines, a, fs=40, thought=th)
    # caption band
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.03, 0.02, 0.03, 0.9); gr.add_color_stop_rgba(0.8, 0.03, 0.02, 0.03, 0.7); gr.add_color_stop_rgba(1, 0.03, 0.02, 0.03, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    yl, ya = year_label(t)
    if yl and ya > 0: label(ctx, yl, FW / 2, 545, 44, '#ffe9b0', ya, bg='#6a1f2a')
    captions(ctx, t, "HE SOLD WHAT HE LOVED MOST...", "...SO SHE'D HAVE A HOME.", -0.5, 4.3, 6.1)
    captions(ctx, t, "SHE WALKED PAST IT FOR YEARS.", "THE PRICE KEPT GOING UP.", 6.8, 9.1, 12.8)
    captions(ctx, t, "CHRISTMAS WEEK.", "SHE WENT BACK FOR IT.", 13.35, 13.9, 15.4)
    a6 = sstep(18.0, 18.4, t) * (1 - sstep(20.0, 20.4, t))
    atext(ctx, "HE KNEW IT BY THE LITTLE STAR.", FW / 2, 380, 64, hexc('#ffd27a'), a6)
    captions(ctx, t, "HIS HANDS STILL REMEMBERED", "THE SONG HE WROTE FOR HER.", 20.4, 21.4, 24.3)
    if t > THESIS:
        thesis(ctx, t, THESIS + 0.1, "HE GAVE UP HIS SONG FOR HER.", "SHE SPENT 30 YEARS", "BRINGING IT HOME.", "Tag the dad who gave up his dream for you.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
