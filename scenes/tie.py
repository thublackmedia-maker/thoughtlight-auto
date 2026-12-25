from kit import *

# HE WORE DAD'S TIE – 2016, the father-daughter dance. A little girl sits by the gym wall with a
# ticket that says "+ DAD"; every other girl is dancing. At home her 15-year-old brother, who has
# never danced, practises with a broom from a laptop video, grabs Dad's red tie (far too long) and
# Dad's huge shoes, and runs. Last song: the gym door opens. He steps on her feet twice – so she
# stands on his shoes, and the whole floor makes room. 2041, her wedding: same tie, same dance.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'wt', 15.0)
FLOOR = 1340
T_ROOM = 6.4          # cut to the bedroom
T_GYM2 = 11.0         # back to the gym, last song
DOOR = 11.7           # gym door opens
REACH = 13.5          # he reaches her chair
HAND = 13.7           # "May I have this dance?"
UP = 14.4             # she takes his hand
STEP1, STEP2 = 15.3, 16.2
SHOES = 17.0          # she steps onto his shoes
T_WED = 20.4          # 2041 wedding
T_ASK = 21.4          # she walks to his table
T_DANCE2 = 22.6
THESIS_T = 25.1
GIRLC = hexc('#f07aa0'); BROC = hexc('#f4f2ee'); TIEC = hexc('#c8243a'); TIES = hexc('#f2c14e')
HAIRG = hexc('#5a2e1a'); HAIRB = hexc('#2a1a12')
CHAIR_X = 210
SEAT_Y = FLOOR - 64
DOOR_X = 900

# ---------------------------------------------------------------- props
def tie(ctx, sk, long_=True, a=1.0, swing=0.0):
    u, f = sk['u'], sk['f']; sh, hip = sk['sh'], sk['hip']
    dx, dy = hip[0] - sh[0], hip[1] - sh[1]; Ln = math.hypot(dx, dy); ux, uy = dx / Ln, dy / Ln
    # tie hangs a bit in front of the chest; the long one dangles past the hips and swings
    ox = sh[0] + f * 0.2 * u; oy = sh[1] + 0.12 * u
    L = Ln * (1.75 if long_ else 0.8)
    bend = swing * (0.35 * u if long_ else 0.1 * u)
    tip = (ox + ux * L + bend, oy + uy * L)
    mid = (ox + ux * L * 0.55 + bend * 0.3, oy + uy * L * 0.55)
    w0, w1 = 0.08 * u, 0.15 * u
    nx, ny = -uy, ux
    ctx.new_path()
    ctx.move_to(ox + nx * w0, oy + ny * w0)
    ctx.curve_to(mid[0] + nx * w1, mid[1] + ny * w1, tip[0] + nx * w1, tip[1] + ny * w1 - 0.1 * u, tip[0] + nx * w1, tip[1] + ny * w1 - 0.12 * u)
    ctx.line_to(tip[0], tip[1] + 0.06 * u)
    ctx.line_to(tip[0] - nx * w1, tip[1] - ny * w1 - 0.12 * u)
    ctx.curve_to(tip[0] - nx * w1, tip[1] - ny * w1 - 0.1 * u, mid[0] - nx * w1, mid[1] - ny * w1, ox - nx * w0, oy - ny * w0)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, TIEC, a); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.append_path(path); ctx.clip()
    for k in range(-2, 16):
        y0 = oy + k * 0.26 * u
        line(ctx, [(ox - u, y0), (ox + u, y0 + 0.5 * u)], 0.05 * u, TIES, 0.9 * a)
    ctx.restore()
    rrect(ctx, ox - 0.1 * u, oy - 0.08 * u, 0.2 * u, 0.17 * u, 0.05 * u, mixc(TIEC, hexc('#000000'), 0.2), a)

def big_shoes(ctx, sk, scale=1.0, a=1.0, col='#5a3420'):
    u, f = sk['u'], sk['f']
    for k in ('bl', 'fl'):
        fp = sk[k][1]
        L = 0.62 * u * scale
        x0 = fp[0] - f * 0.18 * u
        rrect(ctx, min(x0, x0 + f * L), fp[1] - 0.06 * u, L, 0.2 * u, 0.09 * u, hexc(col), a)
        circle(ctx, x0 + f * L * 0.85, fp[1] + 0.03 * u, 0.04 * u, hexc('#e8d2a8'), 0.6 * a)

def ticket(ctx, x, y, a=1.0, rot=-0.15, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -34, -20, 68, 40, 5, hexc('#ffd6e4'), a)
    ctx.new_path(); ctx.rectangle(-30, -16, 60, 32); ctx.set_line_width(1.5); setc(ctx, hexc('#d14a7a'), a); ctx.stroke()
    ctx.select_font_face(ANTON); ctx.set_font_size(19)
    s_ = "+ DAD"; ex = ctx.text_extents(s_); ctx.move_to(-ex[2] / 2 - ex[0], 7); setc(ctx, hexc('#b0204e'), a); ctx.show_text(s_)
    ctx.restore()

def broom(ctx, top, bot, a=1.0):
    line(ctx, [top, bot], 6, hexc('#c9a26a'), a)
    bx, by = bot
    ctx.new_path(); ctx.move_to(bx - 10, by - 8); ctx.line_to(bx + 10, by - 8); ctx.line_to(bx + 26, by + 46); ctx.line_to(bx - 26, by + 46); ctx.close_path()
    setc(ctx, hexc('#d9b04a'), a); ctx.fill()
    for k in range(-3, 4): line(ctx, [(bx + k * 4, by), (bx + k * 7.5, by + 44)], 1.5, hexc('#a8822a'), a)

def fig(x, g, u, f, coat, hair, **kw):
    d = dict(x=x, ground=g, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='up')
    d.update(kw); return d

# ---------------------------------------------------------------- gym
HEARTS = [(lerp(-40, 1120, i / 15), 890 + 40 * math.sin(i / 15 * math.pi * 2)) for i in range(16)]

def gym(ctx, t, door_o=0.0):
    vgrad(ctx, -500, FLOOR, hexc('#2a2f55'), hexc('#3d4472'), -300, 1400)
    # brick lines on the wall
    for r in range(18):
        y = 600 + r * 44
        if y > FLOOR - 40: break
        for c in range(14):
            x = -60 + c * 96 + (48 if r % 2 else 0)
            rect(ctx, x, y, 92, 3, hexc('#2a2f55'), 0.35)
    # banner + hoop
    label(ctx, "FATHER-DAUGHTER DANCE 2016", 360 if t < T_ROOM else 480, 1000, 30, '#ffe9b0', 1.0, bg='#8e1b4a')
    # paper heart garland
    line(ctx, [(-60, 890)] + HEARTS + [(1140, 890)], 2, hexc('#ffd6e4'), 0.6)
    for i, (x, y) in enumerate(HEARTS):
        sw = 0.06 * math.sin(t * 1.5 + i)
        ctx.save(); ctx.translate(x, y + 24); ctx.rotate(sw)
        heart(ctx, 0, 0, 20, hexc(['#ff6b8b', '#ffffff', '#ffb3c6'][i % 3]), 0.95); ctx.restore()
    # string lights high up
    for i in range(22):
        x = -40 + i * 54; y = 830 + 18 * math.sin(i * 0.9)
        c = hexc(['#ffd27a', '#ff9fb8', '#fff3c4'][i % 3]); tw = 0.6 + 0.4 * math.sin(t * 2.2 + i * 1.7)
        glow(ctx, x, y, 26, c, 0.35 * tw); circle(ctx, x, y, 5, c)
    # door (right)
    rect(ctx, DOOR_X - 10, FLOOR - 300, 170, 300, hexc('#151830'))
    if door_o > 0:
        rect(ctx, DOOR_X, FLOOR - 290, 150, 290, hexc('#ffe2a8'), door_o)
        gr = cairo.LinearGradient(DOOR_X, 0, DOOR_X - 420, 0); gr.add_color_stop_rgba(0, 1, 0.88, 0.6, 0.3 * door_o); gr.add_color_stop_rgba(1, 1, 0.88, 0.6, 0)
        ctx.new_path(); ctx.move_to(DOOR_X, FLOOR - 290); ctx.line_to(DOOR_X - 420, FLOOR - 120); ctx.line_to(DOOR_X - 420, FLOOR + 80); ctx.line_to(DOOR_X, FLOOR + 10); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    dw = 150 * (1 - 0.85 * door_o)
    rect(ctx, DOOR_X + 150 - dw, FLOOR - 290, dw, 290, hexc('#6a3a2a'))
    if dw > 40: rect(ctx, DOOR_X + 150 - dw + 14, FLOOR - 160, 30, 8, hexc('#d9d9e0'))
    label(ctx, "EXIT", DOOR_X + 75, FLOOR - 316, 26, '#7dff9a', 0.9, bg='#102a18')
    # wooden floor
    vgrad(ctx, FLOOR, FLOOR + 700, hexc('#c4894e'), hexc('#8a5a32'), -300, 1400)
    for i in range(18): rect(ctx, -300 + i * 96, FLOOR, 3, 700, hexc('#7a4a2a'), 0.35)
    rect(ctx, -300, FLOOR + 140, 1700, 6, hexc('#ffffff'), 0.25)
    ctx.new_path(); ctx.save(); ctx.translate(540, FLOOR + 140); ctx.scale(260, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_line_width(5); setc(ctx, hexc('#ffffff'), 0.22); ctx.stroke()
    # floor reflections of the lights
    for i in range(10): glow(ctx, 40 + i * 110, FLOOR + 40, 50, hexc('#ffd9a0'), 0.12)
    # chairs along the left wall
    for x in (CHAIR_X - 110, CHAIR_X, CHAIR_X + 110):
        folding_chair(ctx, x)

def folding_chair(ctx, x, a=1.0):
    c = hexc('#8a8fa8'); d = hexc('#5a5f78')
    rect(ctx, x - 34, SEAT_Y, 70, 9, c, a)
    line(ctx, [(x - 30, SEAT_Y + 8), (x + 30, FLOOR)], 5, d, a); line(ctx, [(x + 30, SEAT_Y + 8), (x - 30, FLOOR)], 5, d, a)
    rect(ctx, x - 34, SEAT_Y - 82, 7, 90, d, a); rrect(ctx, x - 36, SEAT_Y - 84, 12, 40, 4, c, a)

PAIRS = [  # x, phase, dad coat, girl coat, dad hair, girl hair, depth
    (420, 0.0, '#3a5a8a', '#ffd166', ('short', hexc('#3a2418')), ('pony', hexc('#7a4a2a')), 1.0),
    (640, 1.3, '#4a7a5a', '#b48be0', ('short', GREY), ('pony', hexc('#2a1a12')), 1.0),
    (840, 2.1, '#7a3a4a', '#7fd1c7', ('short', hexc('#1a1410')), ('bun', hexc('#d9a441')), 1.0),
    (540, 0.7, '#5a4a7a', '#ff9f6b', ('short', hexc('#5a3a22')), ('pony', hexc('#3a2418')), 0.8),
]

def pair(ctx, t, x, ph, dc, gc, dh, gh, depth, a=1.0, spread=0.0):
    sw = math.sin(t * 1.9 + ph)
    g = FLOOR - (1 - depth) * 60
    du, gu = 56 * depth, 36 * depth
    xx = x + 10 * sw + spread
    dad = fig(xx - 22 * depth, g, du, 1, hexc(dc), dh, pose=dict(STAND, lean=0.04 * sw, head=0.18), alpha=a)
    kid = fig(xx + 26 * depth, g, gu, -1, hexc(gc), gh, skirt=True, skirt_len=0.18, pose=dict(STAND, lean=-0.03 * sw, head=-0.15), alpha=a)
    J = (xx + 4 * depth, g - 92 * depth)
    dad['fa_t'] = (lambda sk: (J[0], J[1]))
    dad['ba_t'] = (lambda sk: (J[0] + 16 * depth, J[1] + 22 * depth))
    kid['fa_t'] = (lambda sk: (J[0] + 2, J[1] + 2))
    kid['ba_t'] = (lambda sk: (J[0] - 6 * depth, J[1] + 8 * depth))
    draw_figure(ctx, alive(dad, t, ph)); draw_figure(ctx, alive(kid, t, ph + 1))

def girl_fig(t, x, g, f=1, **kw):
    d = fig(x, g, 38, f, GIRLC, ('pony', HAIRG), skirt=True, skirt_len=0.2, **kw)
    return d

def gym_scene(ctx, t, cache, part):
    door_o = sstep(DOOR, DOOR + 0.4, t) if part == 2 else 0.0
    gym(ctx, t, door_o)
    sp = sstep(SHOES + 0.3, SHOES + 2.2, t) if part == 2 else 0.0
    # back pair first (smaller), then the front pairs; they open a circle once she is on his shoes
    order = [PAIRS[3], PAIRS[0], PAIRS[1], PAIRS[2]]
    for (x, ph, dc, gc, dh, gh, dep) in order:
        spread = 0.0
        if sp > 0:
            spread = {420: -170, 640: 190, 840: 170, 540: 0}[x] * sp
        if part == 2:
            base = {540: -140, 420: 270, 640: 180, 840: 120}[x]
            spread = base + {540: -70, 420: 60, 640: 80, 840: 60}[x] * sp
        pair(ctx, t, x, ph, dc, gc, dh, gh, dep, spread=spread)
    bubbles = []
    if part == 1 or t < UP:
        # the girl on the chair, feet swinging, ticket in her hands
        swing = 0.18 * math.sin(t * 3.0) if t < 3.0 else 0.06 * math.sin(t * 1.5)
        look = t > 3.4 and part == 1
        d = girl_fig(t, CHAIR_X, FLOOR, hip=(CHAIR_X, SEAT_Y - 2), mouth='flat', brow='sad' if t > 2.5 else 'flat',
                     pose=dict(lean=0.05, head=-0.25 if not look else 0.1, bl=(1.35 + swing, 1.2 + swing), fl=(1.45 - swing, 1.3 - swing), ba=(0.5, 0.6), fa=(0.7, 0.9)))
        if part == 2:
            k = t - DOOR
            d['pose']['head'] = 0.1 if k > 0.3 else -0.2
            if k > 0.5: d['brow'] = 'up'; d['mouth'] = 'o'
            if t > HAND: d['mouth'] = 'smile'; d['blush'] = 0.6
        hold = (lambda sk: (sk['hip'][0] + 0.85 * sk['u'], sk['hip'][1] - 0.55 * sk['u']))
        d['fa_t'] = hold; d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], sk['hip'][1] - 0.45 * sk['u']))
        gsk = draw_figure(ctx, alive(d, t, 7))
        ticket(ctx, gsk['hand_f'][0] + 8, gsk['hand_f'][1] - 8)
        cache['girl'] = gsk
        if part == 1 and 3.6 < t < 6.2:
            bubbles.append((gsk['head'], ["Daddy's working", "late again..."], sstep(3.6, 3.8, t) * (1 - sstep(6.0, 6.2, t)), True))
    if part == 2:
        brother_gym(ctx, t, cache, bubbles)
    return bubbles

def bro_fig(x, g, f, **kw):
    return fig(x, g, 56, f, BROC, ('short', HAIRB), legk=1.12, tok=1.05, **kw)

def brother_gym(ctx, t, cache, bubbles):
    k = t - DOOR
    if k < 0.25: return
    a = sstep(0.25, 0.45, k)
    if t < REACH:
        x = kf(t, [(DOOR + 0.3, DOOR_X + 60), (REACH, CHAIR_X + 120)])
        d = bro_fig(x, FLOOR, -1, pose=run_pose(t * 7.5), mouth='o', alpha=a)
        sw = math.sin(t * 15)
    elif t < UP:
        d = bro_fig(CHAIR_X + 120, FLOOR, -1, pose=dict(STAND, lean=0.32, head=-0.1), mouth='smile', blush=0.4)
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.1 * sk['u'], sk['hip'][1] - 0.4 * sk['u']))
        sw = math.sin(t * 4) * 0.4
    else:
        d = None; sw = 0
    if d is not None:
        sk = draw_figure(ctx, alive(d, t, 4))
        big_shoes(ctx, sk, 1.15, a); tie(ctx, sk, True, a, sw)
        if t < REACH: sweat(ctx, sk, t, a)
        if HAND - 0.1 < t < UP + 0.6:
            bubbles.append((sk['head'], ["May I have", "this dance?"], sstep(HAND - 0.1, HAND + 0.1, t) * (1 - sstep(UP + 0.4, UP + 0.6, t)), False))
        return
    # dancing: they move to the middle of the floor
    DX = kf(t, [(UP, CHAIR_X + 90), (UP + 1.0, 500), (30, 500)])
    swy = math.sin((t - UP) * 2.0)
    on = sstep(SHOES - 0.15, SHOES + 0.25, t)
    bx = DX - 46 * (1 - on) - 12 * on + 10 * swy
    gx = DX + 34 * (1 - on) + 10 * on + 10 * swy
    # stepping on her feet
    st = max(math.exp(-((t - STEP1) / 0.18) ** 2), math.exp(-((t - STEP2) / 0.18) ** 2)) * (1 - on)
    bpose = walk_pose((t - UP) * 4, amp=0.35 * (1 - on), lean=0.06) if t < UP + 1.0 else dict(STAND, lean=0.07 + 0.03 * swy, head=0.25 * (1 - on) + 0.35 * on,
                                                                                          fl=(0.08 + 0.5 * st, 0.05 + 0.3 * st))
    b = bro_fig(bx, FLOOR, 1, pose=bpose, mouth='o' if st > 0.3 else 'smile', brow='up', blush=0.3 + 0.3 * on)
    hop = 16 * st
    gg = FLOOR - hop - 12 * on
    g = girl_fig(t, gx, gg, f=-1, pose=dict(STAND, lean=-0.04 * swy, head=-0.22), mouth='o' if st > 0.3 else 'smile', brow='up', blush=0.5)
    if st > 0.3: g['eyes_closed'] = True
    J = (DX + (-6 if on else -4) + 10 * swy, FLOOR - 118 - 8 * on)
    b['fa_t'] = (lambda sk: (J[0], J[1])); g['fa_t'] = (lambda sk: (J[0] + 2, J[1] + 2))
    b['ba_t'] = (lambda sk: (J[0] + 14, J[1] + 26)); g['ba_t'] = (lambda sk: (J[0] - 4, J[1] + 10))
    bsk = draw_figure(ctx, alive(b, t, 4)); big_shoes(ctx, bsk, 1.15); tie(ctx, bsk, True, 1.0, 0.25 * swy)
    gsk = draw_figure(ctx, alive(g, t, 7))
    cache['bro'] = bsk; cache['girl'] = gsk
    for s0 in (STEP1, STEP2):
        q = (t - s0) / 0.5
        if 0 <= q < 1 and on < 0.5:
            fp = bsk['fl'][1]
            for j in range(6):
                ang = -math.pi / 2 + (j - 2.5) * 0.4
                star(ctx, fp[0] + 22 + math.cos(ang) * 30 * eout(q), fp[1] - 10 + math.sin(ang) * 26 * eout(q), 7 * (1 - q), hexc('#fff3c4'), 1 - q)
    if t > SHOES + 0.3:
        for kk in range(7):
            ph = ((t - SHOES) * 0.4 + kk / 7) % 1
            heart(ctx, DX + 60 * math.sin(kk * 2.1 + ph * 3), FLOOR - 170 - ph * 260, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(SHOES + 0.3, SHOES + 1.0, t))
    if STEP1 + 0.05 < t < STEP1 + 0.9:
        bubbles.append((bsk['head'], ["Sorry!"], sstep(STEP1, STEP1 + 0.1, t) * (1 - sstep(STEP1 + 0.75, STEP1 + 0.9, t)), False))
    if STEP2 + 0.05 < t < STEP2 + 0.9:
        bubbles.append((bsk['head'], ["Sorry!!"], sstep(STEP2, STEP2 + 0.1, t) * (1 - sstep(STEP2 + 0.75, STEP2 + 0.9, t)), False))
    if SHOES - 0.5 < t < SHOES + 1.3:
        bubbles.append((gsk['head'], ["Dad lets me", "stand on his!"], sstep(SHOES - 0.5, SHOES - 0.3, t) * (1 - sstep(SHOES + 1.1, SHOES + 1.3, t)), False))

# ---------------------------------------------------------------- bedroom
T_GRAB = 9.0
T_SHOE = 9.9
T_RUN = 10.4

def bedroom(ctx, t):
    vgrad(ctx, -500, FLOOR, hexc('#2d4a6a'), hexc('#3d5f84'), -300, 1400)
    # window with night sky
    rect(ctx, 120, 760, 260, 250, hexc('#e9e2d0')); vgrad(ctx, 772, 998, hexc('#0d1230'), hexc('#26306a'), 132, 368)
    rect(ctx, 246, 772, 8, 226, hexc('#e9e2d0')); rect(ctx, 132, 880, 236, 8, hexc('#e9e2d0'))
    circle(ctx, 320, 820, 20, hexc('#fff4cf'))
    for k in range(6): circle(ctx, 150 + k * 37, 940 - (k * 29) % 90, 2, hexc('#ffffff'), 0.7)
    # posters
    rect(ctx, 470, 760, 120, 160, hexc('#e8743a')); circle(ctx, 530, 820, 34, hexc('#f2f2f2')); rect(ctx, 480, 880, 100, 10, hexc('#1a1a22'))
    rect(ctx, 610, 790, 110, 120, hexc('#3a8a6a')); rect(ctx, 625, 805, 80, 90, hexc('#2a5a4a'))
    # digital clock
    rrect(ctx, 760, 800, 130, 60, 10, hexc('#111522')); text_center(ctx, "6:52", 825, 845, 38, hexc('#ff5a5a'), 1.0, shadow=False)
    # bed (left)
    rrect(ctx, -60, FLOOR - 130, 300, 90, 14, hexc('#5a7ab0')); rect(ctx, -60, FLOOR - 50, 300, 50, hexc('#3a2a20'))
    rrect(ctx, -40, FLOOR - 160, 110, 44, 14, hexc('#f2f2f2'))
    # desk + laptop
    rect(ctx, 300, FLOOR - 150, 230, 14, hexc('#8a5a3a')); rect(ctx, 310, FLOOR - 136, 12, 136, hexc('#6a4a2a')); rect(ctx, 508, FLOOR - 136, 12, 136, hexc('#6a4a2a'))
    ctx.save(); ctx.translate(410, FLOOR - 152)
    ctx.new_path(); ctx.move_to(-80, 0); ctx.line_to(80, 0); ctx.line_to(66, -12); ctx.line_to(-66, -12); ctx.close_path(); setc(ctx, hexc('#9aa0b0')); ctx.fill()
    rrect(ctx, -76, -128, 152, 116, 6, hexc('#2a2e3a')); rect(ctx, -68, -120, 136, 100, hexc('#bfe4ff'))
    glow(ctx, 0, -70, 160, hexc('#bfe4ff'), 0.25)
    # tiny tutorial couple swaying on screen
    s = math.sin(t * 2.0) * 4
    for (xx, uu, ff, cc) in [(-18 + s, 22, 1, '#3a5a8a'), (14 + s, 17, -1, '#e0607a')]:
        d = fig(xx, -26, uu, ff, hexc(cc), None, pose=dict(STAND, lean=0.05 * ff * math.sin(t * 2)), mouth=None, brow=None)
        d['fa_t'] = (lambda sk, s=s: (-2 + s, -62)); draw_figure(ctx, d)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(13)
    st = "HOW TO SLOW DANCE"; ex = ctx.text_extents(st); ctx.move_to(-ex[2] / 2, -104); setc(ctx, hexc('#1b2133')); ctx.show_text(st)
    rect(ctx, -60, -32, 120, 4, hexc('#8a93a8')); rect(ctx, -60, -32, 120 * clamp((t - T_ROOM) / 4.0), 4, hexc('#ff3b3b'))
    ctx.restore()
    # bedroom door (right) with Dad's tie on the hook
    rect(ctx, 880, FLOOR - 300, 160, 300, hexc('#e9e2d0')); rect(ctx, 892, FLOOR - 290, 136, 290, hexc('#7a5a3a'))
    o = sstep(T_RUN, T_RUN + 0.3, t)
    if o > 0: rect(ctx, 892, FLOOR - 290, 136, 290, hexc('#ffe2a8'), o); rect(ctx, 892 + 136 * o * 0.8, FLOOR - 290, 136 * (1 - 0.8 * o), 290, hexc('#7a5a3a'))
    circle(ctx, 905, FLOOR - 200, 6, hexc('#d9d9e0'))
    floor_room(ctx)

def floor_room(ctx):
    vgrad(ctx, FLOOR, FLOOR + 700, hexc('#6a4a3a'), hexc('#3a2a22'), -300, 1400)
    rect(ctx, -300, FLOOR, 1700, 8, hexc('#2a1a12'), 0.6)

def hook_tie(ctx, t):
    if t >= T_GRAB: return
    # tie hanging on a hook next to the door, tagged "DAD'S"
    circle(ctx, 850, 1000, 7, hexc('#9aa0b0'))
    ctx.save(); ctx.translate(850, 1004)
    ctx.new_path(); ctx.move_to(-8, 0); ctx.line_to(8, 0); ctx.line_to(16, 210); ctx.line_to(0, 228); ctx.line_to(-16, 210); ctx.close_path()
    path = ctx.copy_path(); setc(ctx, TIEC); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.append_path(path); ctx.clip()
    for k in range(12): line(ctx, [(-30, k * 20), (30, k * 20 + 28)], 3, TIES, 0.9)
    ctx.restore(); ctx.restore()
    label(ctx, "DAD'S", 850, 980, 22, '#1b2133', 1.0, bg='#f2e6c8')

def floor_shoes(ctx, t):
    if t >= T_SHOE: return
    for dx in (0, 70):
        rrect(ctx, 735 + dx, FLOOR - 22, 62, 22, 10, hexc('#5a3420')); circle(ctx, 785 + dx, FLOOR - 12, 3, hexc('#e8d2a8'), 0.7)

def room_scene(ctx, t, cache):
    bedroom(ctx, t)
    hook_tie(ctx, t)
    floor_shoes(ctx, t)
    bubbles = []
    if t < T_GRAB - 0.4:
        # practising with a broom: one-two-sway, then a clumsy spin
        k = t - T_ROOM
        sw = math.sin(k * 3.2)
        x = 610 + 14 * sw
        d = bro_fig(x, FLOOR, -1, pose=dict(STAND, lean=0.06 * sw, head=0.12, fl=(0.08 + 0.2 * max(0, sw), 0.05), bl=(-0.08 - 0.2 * max(0, -sw), 0.05)),
                    mouth='flat' if k < 1.4 else 'o', brow='flat')
        bt = (x - 75, FLOOR - 170)
        d['fa_t'] = (lambda sk: (bt[0] + 6, bt[1] + 4)); d['ba_t'] = (lambda sk: (bt[0] + 10, bt[1] + 44))
        broom(ctx, bt, (x - 92, FLOOR - 48))
        sk = draw_figure(ctx, alive(d, t, 4))
        if 7.3 < t < 8.5:
            bubbles.append((sk['head'], ["Step... sway...", "don't step on her..."], sstep(7.3, 7.45, t) * (1 - sstep(8.3, 8.5, t)), True))
    else:
        # grab the tie, step into Dad's shoes, run
        if t < T_SHOE:
            x = kf(t, [(T_GRAB - 0.4, 640), (T_GRAB, 800)])
        else:
            x = kf(t, [(T_SHOE, 800), (T_RUN, 820), (T_RUN + 0.6, 1160)])
        running = t > T_RUN
        walking = t < T_GRAB
        pose = run_pose(t * 8) if running else (walk_pose(t * 8, amp=0.6) if walking else dict(STAND, head=0.25 if t < T_SHOE + 0.2 else 0.0))
        d = bro_fig(x, FLOOR, 1, pose=pose, mouth='o' if running else 'flat', brow='up')
        if not walking and not running:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
        sk = draw_figure(ctx, alive(d, t, 4))
        if t >= T_GRAB:
            tie(ctx, sk, True, sstep(T_GRAB, T_GRAB + 0.2, t), 0.4 * math.sin(t * 12) if running else 0.1)
        if t >= T_SHOE: big_shoes(ctx, sk, 1.15)
        if T_GRAB + 0.2 < t < T_RUN:
            bubbles.append((sk['head'], ["Way too long.", "Doesn't matter."], sstep(T_GRAB + 0.2, T_GRAB + 0.35, t) * (1 - sstep(T_RUN - 0.15, T_RUN, t)), False))
    return bubbles

# ---------------------------------------------------------------- 2041 wedding
WED_FLOOR = FLOOR
TABLE_X = 760

def hall(ctx, t):
    vgrad(ctx, -500, WED_FLOOR, hexc('#3a2a4a'), hexc('#6a4a5a'), -300, 1400)
    # draped fairy lights
    for row in range(3):
        y0 = 640 + row * 70
        for i in range(26):
            x = -40 + i * 46; y = y0 + 30 * math.sin(i / 25 * math.pi * 3 + row)
            c = hexc(['#fff3c4', '#ffd27a'][i % 2]); tw = 0.6 + 0.4 * math.sin(t * 2 + i + row)
            glow(ctx, x, y, 22, c, 0.4 * tw); circle(ctx, x, y, 4, c)
    # flower arch behind the dance floor
    for x in (330, 750): rect(ctx, x - 8, WED_FLOOR - 470, 16, 470, hexc('#f4ead2'))
    for i in range(24):
        ang = math.pi + math.pi * i / 23
        x = 540 + 210 * math.cos(ang); y = WED_FLOOR - 470 + 150 * math.sin(ang)
        circle(ctx, x, y, 20, hexc(['#ffffff', '#ffb3c6', '#ffd27a', '#ff8fa3'][i % 4]))
        if i % 3 == 0: circle(ctx, x + 10, y + 12, 11, hexc('#6a9a5a'))
    label(ctx, "2041", 540, 1000, 44, '#ffe9b0', 1.0, bg='#5a2a4a')
    vgrad(ctx, WED_FLOOR, WED_FLOOR + 700, hexc('#d9c2a6'), hexc('#a08468'), -300, 1400)
    for i in range(18): rect(ctx, -300 + i * 96, WED_FLOOR, 3, 700, hexc('#8a6a50'), 0.3)
    glow(ctx, 540, WED_FLOOR + 20, 380, hexc('#fff3c4'), 0.18)

def guests(ctx, t):
    # round tables at the sides with seated guests (left table) – clapping softly
    for (tx, gs) in [(110, [('#4a6a9a', 1), ('#9a5a7a', -1)])]:
        for j, (c, f) in enumerate(gs):
            gx = tx - 60 * f
            d = fig(gx, WED_FLOOR, 50, f, hexc(c), ('short', hexc('#3a2418')) if j == 0 else ('bun', hexc('#6a3a22')),
                    pose=dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)), hip=(gx, WED_FLOOR - 52))
            clap = 0.5 + 0.5 * math.sin(t * 12 + j) if t > T_DANCE2 + 0.5 else 0
            d['fa_t'] = (lambda sk, c_=clap: (sk['sh'][0] + sk['f'] * (0.55 + 0.15 * c_) * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
            d['ba_t'] = (lambda sk, c_=clap: (sk['sh'][0] + sk['f'] * (0.55 - 0.1 * c_) * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
            draw_figure(ctx, alive(d, t, j + 9))
        table(ctx, tx)

def table(ctx, x):
    rrect(ctx, x - 80, WED_FLOOR - 80, 160, 80, 10, hexc('#f6f1e8')); rect(ctx, x - 84, WED_FLOOR - 84, 168, 12, hexc('#ffffff'))
    rect(ctx, x - 4, WED_FLOOR - 120, 8, 36, hexc('#e8e2d6')); circle(ctx, x, WED_FLOOR - 128, 14, hexc('#ff9fb8'))
    glow(ctx, x + 30, WED_FLOOR - 100, 30, hexc('#ffd27a'), 0.5)

def bride_fig(x, f, g=WED_FLOOR, **kw):
    return fig(x, g, 54, f, hexc('#fbf8f2'), ('bun', HAIRG), skirt=True, skirt_len=0.9, **kw)

def veil(ctx, sk, a=1.0):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']
    ctx.new_path(); ctx.move_to(hx - f * hr * 0.3, hy - hr * 0.9)
    ctx.curve_to(hx - f * hr * 2.2, hy, hx - f * hr * 2.0, hy + hr * 3.2, hx - f * hr * 1.0, hy + hr * 4.4)
    ctx.line_to(hx - f * hr * 0.2, hy + hr * 1.0); ctx.close_path(); setc(ctx, hexc('#ffffff'), 0.45 * a); ctx.fill()
    for k in range(4): circle(ctx, hx - f * hr * (0.2 + k * 0.22), hy - hr * (0.95 - k * 0.08), hr * 0.12, hexc('#ffd6e4'), a)

def wedding(ctx, t, cache):
    hall(ctx, t)
    guests(ctx, t)
    bubbles = []
    # groom watches from the arch, smiling
    gr = fig(425, WED_FLOOR, 60, 1, hexc('#2a2e3a'), ('short', hexc('#1a1410')), pose=dict(STAND, head=0.1))
    if t > T_DANCE2 + 0.6:
        c_ = 0.5 + 0.5 * math.sin(t * 11)
        gr['fa_t'] = (lambda sk: (sk['sh'][0] + (0.6 + 0.15 * c_) * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
        gr['ba_t'] = (lambda sk: (sk['sh'][0] + (0.6 - 0.1 * c_) * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
    gk = draw_figure(ctx, alive(gr, t, 12))
    circle(ctx, gk['sh'][0] + 0.2 * 60, gk['sh'][1] + 10, 5, hexc('#ffffff'))
    # brother: seated at his table in the front, then stands and dances on the floor
    if t < T_DANCE2:
        bx = TABLE_X + 40
        sitting = t < T_ASK + 0.6
        if sitting:
            d = fig(bx, WED_FLOOR, 58, -1, hexc('#2c3e6a'), ('short', hexc('#3a2a20')), pose=dict(lean=0.08, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)),
                    hip=(bx, WED_FLOOR - 60), mouth='smile', brow='flat')
            if t > T_ASK + 0.2: d['brow'] = 'up'; d['mouth'] = 'o'
            # wipes his eye while watching
            if t < T_ASK: d['fa_t'] = (lambda sk: (sk['head'][0] - 0.45 * sk['u'], sk['head'][1] + 0.3 * sk['u']))
        else:
            d = fig(bx - 30 * sstep(T_ASK + 0.6, T_DANCE2, t), WED_FLOOR, 58, -1, hexc('#2c3e6a'), ('short', hexc('#3a2a20')), pose=dict(STAND, head=-0.1), mouth='smile', brow='up', blush=0.4)
        if sitting:
            rrect(ctx, bx - 34, WED_FLOOR - 60, 64, 8, 3, hexc('#e8e2d6')); rect(ctx, bx - 30, WED_FLOOR - 54, 6, 54, hexc('#c9c2b0')); rect(ctx, bx + 22, WED_FLOOR - 54, 6, 54, hexc('#c9c2b0'))
            rect(ctx, bx + 24, WED_FLOOR - 150, 7, 96, hexc('#c9c2b0'))
        sk = draw_figure(ctx, alive(d, t, 4)); tie(ctx, sk, False); big_shoes(ctx, sk, 0.85, 1.0, '#4a2a18')
        if t < T_ASK: tear_drops(ctx, sk, t - T_WED, rate=1.0)
        table(ctx, TABLE_X + 150)
        # bride walks over from the floor
        x = kf(t, [(T_WED, 560), (T_ASK, 560), (T_ASK + 0.9, TABLE_X - 60)])
        b = bride_fig(x, 1, pose=walk_pose(t * 5, amp=0.4) if T_ASK < t < T_ASK + 0.9 else dict(STAND, head=-0.05), mouth='smile', blush=0.5)
        if t > T_ASK + 0.9:
            b['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
        bs = draw_figure(ctx, alive(b, t, 2)); veil(ctx, bs)
        if T_ASK + 0.9 < t < T_DANCE2 + 0.2:
            bubbles.append((bs['head'], ["Still got", "Dad's shoes?"], sstep(T_ASK + 0.9, T_ASK + 1.05, t) * (1 - sstep(T_DANCE2, T_DANCE2 + 0.2, t)), False))
        return bubbles
    # dancing: she stands on his shoes again
    k = t - T_DANCE2
    DX = kf(t, [(T_DANCE2, TABLE_X - 30), (T_DANCE2 + 1.2, 560), (30, 560)])
    swy = math.sin(k * 1.8)
    b = fig(DX - 14 + 8 * swy, WED_FLOOR, 58, 1, hexc('#2c3e6a'), ('short', hexc('#3a2a20')), pose=dict(STAND, lean=0.06 + 0.03 * swy, head=0.2), mouth='smile', brow='up', blush=0.4)
    g = bride_fig(DX + 14 + 8 * swy, -1, WED_FLOOR - 10, pose=dict(STAND, lean=-0.03 * swy, head=-0.1), mouth='smile', brow='up', blush=0.5)
    J = (DX - 2 + 8 * swy, WED_FLOOR - 150)
    b['fa_t'] = (lambda sk: (J[0], J[1])); g['fa_t'] = (lambda sk: (J[0] + 2, J[1] + 2))
    b['ba_t'] = (lambda sk: (J[0] + 16, J[1] + 34)); g['ba_t'] = (lambda sk: (J[0] - 6, J[1] + 12))
    bsk = draw_figure(ctx, alive(b, t, 4)); big_shoes(ctx, bsk, 0.85, 1.0, '#4a2a18'); tie(ctx, bsk, False, 1.0, 0.1 * swy)
    gsk = draw_figure(ctx, alive(g, t, 2)); veil(ctx, gsk)
    if k > 0.3:
        tear_drops(ctx, bsk, k - 0.3, rate=0.8, a=1 - sstep(4.5, 5.0, k))
    for kk in range(7):
        ph = (k * 0.35 + kk / 7) % 1
        heart(ctx, DX + 70 * math.sin(kk * 2.1 + ph * 3), WED_FLOOR - 220 - ph * 240, 13, hexc('#ff6b8b'), (1 - ph) * 0.8 * sstep(0.2, 0.9, k))
    if 0.2 < k < 1.8:
        bubbles.append((bsk['head'], ["Still got the tie."], sstep(0.2, 0.35, k) * (1 - sstep(1.6, 1.8, k)), False))
    # her memory: the 2016 gym glows behind them
    return bubbles

# ---------------------------------------------------------------- camera + frame
def cam_keys(t):
    if t < T_ROOM:
        return [(0, 2.0, CHAIR_X + 60, 1240), (1.3, 1.95, CHAIR_X + 70, 1238), (2.9, 1.45, 520, 1180), (3.5, 1.45, 520, 1180), (4.3, 1.8, CHAIR_X + 90, 1210), (6.4, 1.85, CHAIR_X + 90, 1212)]
    if t < T_GYM2:
        return [(T_ROOM, 1.6, 620, 1200), (T_GRAB - 0.5, 1.65, 640, 1200), (T_GRAB, 1.7, 780, 1205), (T_GYM2, 1.65, 820, 1205)]
    if t < T_WED:
        return [(T_GYM2, 1.3, 620, 1180), (DOOR + 0.3, 1.3, 620, 1180), (REACH, 1.7, CHAIR_X + 130, 1205), (UP, 1.75, CHAIR_X + 140, 1205),
                (UP + 1.2, 1.8, 500, 1208), (SHOES, 1.85, 500, 1210), (SHOES + 1.6, 1.35, 520, 1185), (T_WED, 1.3, 520, 1182)]
    return [(T_WED, 1.5, 680, 1200), (T_ASK, 1.55, 690, 1202), (T_DANCE2, 1.65, 640, 1205), (T_DANCE2 + 1.5, 1.8, 540, 1210), (THESIS_T, 1.75, 540, 1208), (30, 1.6, 520, 1200)]

def cam(t):
    K = cam_keys(t)
    if t <= K[0][0]: return K[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(K, K[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return K[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    SY = 1180
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < T_ROOM: bubbles = gym_scene(ctx, t, cache, 1)
    elif t < T_GYM2: bubbles = room_scene(ctx, t, cache)
    elif t < T_WED: bubbles = gym_scene(ctx, t, cache, 2)
    else: bubbles = wedding(ctx, t, cache)
    ctx.restore()
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    # dark band behind captions
    th = sstep(THESIS_T - 0.4, THESIS_T + 0.4, t); BH = 700 + 120 * th
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72 + 0.18 * th); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    # bottom shade (keeps the FB UI area calm)
    gr = cairo.LinearGradient(0, 1500, 0, FH); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0.6)
    ctx.new_path(); ctx.rectangle(0, 1500, FW, FH - 1500); ctx.set_source(gr); ctx.fill()
    # cut flashes between scenes
    for tc in (T_ROOM, T_GYM2, T_WED):
        q = 1 - abs(t - tc) / 0.18
        if q > 0: ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(1, 1, 1, 0.35 * q); ctx.fill()
    # captions (top band only)
    captions(ctx, t, 'HER TICKET SAID "+ DAD"...', "...BUT DAD COULDN'T COME.", 0.0, 1.2, 3.5)
    a = sstep(3.8, 4.2, t) * (1 - sstep(5.9, 6.3, t))
    atext(ctx, "SHE WATCHED EVERY SONG.", FW / 2, 375, 66, hexc('#ff9fb8'), a)
    captions(ctx, t, "HER BROTHER WAS 15.", "HE HAD NEVER DANCED.", T_ROOM + 0.2, T_ROOM + 1.2, T_GYM2 - 0.6)
    captions(ctx, t, "THE LAST SONG STARTED.", "THEN THE DOOR OPENED.", T_GYM2 + 0.15, DOOR + 0.1, UP - 0.5)
    captions(ctx, t, "HE STEPPED ON HER FEET.", "TWICE.", UP - 0.1, STEP2 - 0.1, SHOES - 0.6)
    captions(ctx, t, "SO SHE STOOD ON HIS SHOES.", "THE WHOLE FLOOR MADE ROOM.", SHOES - 0.3, SHOES + 1.2, T_WED - 0.5)
    captions(ctx, t, "25 YEARS LATER. HER WEDDING.", "SAME TIE. SAME DANCE.", T_WED + 0.2, T_DANCE2 - 0.3, THESIS_T - 0.6)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T + 0.1, "HE WASN'T READY.", "HE SHOWED UP", "ANYWAY.", "Tag the sibling who always stepped in.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
