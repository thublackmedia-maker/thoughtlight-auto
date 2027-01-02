from kit import *

# IS THE FORT STILL OPEN? – every winter Grandma's sofa became a blanket fort: four little cousins,
# a paper-star light, Grandpa's flashlight stories. Every year fewer kids came, then nobody. The
# blanket stayed folded; she still switched the star on "just in case". One winter night the doorbell
# rings: four grown-ups in pajamas with sleeping bags – "Is the fort still open?" Grandpa pulls the
# blanket down, the story starts again, and on the wall their shadows are kids.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ft', 15.0)
FLOOR = 1400
SEAT = 1322
ERAS = [(0.0, '2004'), (6.2, '2010'), (8.2, '2016'), (10.2, '2022'), (12.4, 'WINTER 2026'), (21.5, None)]
CUTS = [6.2, 8.2, 10.2, 12.4, 21.5]
BOO1 = 4.5
STAR_ON = 13.4
BELL = 16.6
DOOR_OPEN = 17.5
ASK = 18.9
GM_UP = 19.1
GP_UP = 19.9
GRAB = 20.9
FLY = 21.0
SHADOWS = 22.6
BOO2 = 24.3
THESIS_T = 25.1
GP_COAT = hexc('#8a5a3a'); GM_COAT = hexc('#7d5ba6')
COUS = [  # colour, hair, kid seat x, adult seat x, entry target x
    ('#d1342f', ('pony', hexc('#5a3322'))), ('#2e9c6a', ('short', hexc('#3a2418'))),
    ('#3d7cc4', ('pony', hexc('#d9a441'))), ('#e9a23b', ('short', hexc('#24160e')))]
KID_X = [545, 635, 725, 815]
ADU_X = [500, 595, 690, 785]
ENTRY_X = [500, 410, 320, 230]
ENTRY_T = [17.7, 17.9, 18.1, 18.3]
STAR = (840, 985)
DOOR = (60, 210)
KSIT = dict(lean=0.04, head=0.05, bl=(1.9, 1.6), fl=(2.0, 1.65), ba=(0.55, 0.7), fa=(0.85, 0.6))
SITP = dict(lean=0.06, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.6, 0.8))

def era(t):
    i = 0
    for k, (t0, _) in enumerate(ERAS):
        if t >= t0: i = k
    return i

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

def fit_text(ctx, s, x, y, size, col, a=1.0, maxw=960):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, x, y, size * min(1.0, maxw / max(1, w)), col, a)

def caps(ctx, t, q1, q2, t1, t2, tend, col1='#ffffff', col2='#ffd27a'):
    a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.4, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.4, t))
    if q1: fit_text(ctx, q1, FW / 2, 330, 66, hexc(col1), a1)
    if q2: fit_text(ctx, q2, FW / 2, 425, 66, hexc(col2), a2)

def star5(ctx, x, y, r, col, a=1.0, rot=0.0):
    ctx.new_path()
    for k in range(10):
        ang = rot - math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(ang), y + rr * math.sin(ang))
    ctx.close_path(); setc(ctx, col, a); ctx.fill()

# ------------------------------------------------------------------ room
def room(ctx, t, door_o):
    vgrad(ctx, 500, FLOOR, hexc('#5a3f33'), hexc('#6b4a3a'), -600, 1700)
    for i in range(22): rect(ctx, -500 + i * 100, 500, 34, FLOOR - 500, hexc('#7a5644'), 0.22)
    rect(ctx, -600, FLOOR - 40, 2300, 40, hexc('#4a3026'))
    # window: snowy night
    wx0, wx1, wy0, wy1 = 300, 500, 830, 1060
    vgrad(ctx, wy0, wy1, hexc('#0e1838'), hexc('#27396a'), wx0, wx1)
    circle(ctx, 450, 880, 22, hexc('#f4f1dc')); circle(ctx, 460, 874, 20, hexc('#0f1a3c'))
    rnd = random.Random(7)
    for i in range(26):
        x = wx0 + 8 + ((rnd.uniform(0, 190) + 14 * math.sin(t * 0.9 + i)) % 186)
        y = wy0 + ((rnd.uniform(0, 230) + t * rnd.uniform(25, 45)) % 228)
        circle(ctx, x, y, rnd.uniform(2, 4), hexc('#ffffff'), 0.85)
    rect(ctx, wx0, wy1 - 16, wx1 - wx0, 16, hexc('#eef2ff'))
    for (x, y, w, h) in [(wx0 - 10, wy0 - 10, wx1 - wx0 + 20, 10), (wx0 - 10, wy1, wx1 - wx0 + 20, 14), (wx0 - 10, wy0 - 10, 10, wy1 - wy0 + 20),
                         (wx1, wy0 - 10, 10, wy1 - wy0 + 20), ((wx0 + wx1) / 2 - 4, wy0, 8, wy1 - wy0)]:
        rect(ctx, x, y, w, h, hexc('#3a2418'))
    for s in (-1, 1):   # curtains
        x = wx0 - 40 if s < 0 else wx1 + 8
        rrect(ctx, x, wy0 - 30, 32, wy1 - wy0 + 80, 14, hexc('#9a3b3b'))
    rect(ctx, wx0 - 60, wy0 - 34, wx1 - wx0 + 120, 8, hexc('#2a1a10'))
    # framed photo of four little cousins (above the sofa)
    rect(ctx, 905, 870, 110, 90, hexc('#d9a441')); rect(ctx, 913, 878, 94, 74, hexc('#cfe3ff'))
    for k, (c, h) in enumerate(COUS):
        x = 926 + k * 22; circle(ctx, x, 908, 8, hexc('#3d86f0')); rrect(ctx, x - 7, 918, 14, 26, 5, hexc(c))
    # door
    x0, x1 = DOOR; top = 1060
    rect(ctx, x0 - 12, top - 12, x1 - x0 + 24, FLOOR - top + 12, hexc('#2a1a10'))
    if door_o > 0:
        vgrad(ctx, top, FLOOR, hexc('#16224a'), hexc('#2c3f72'), x0, x1)
        rnd = random.Random(3)
        for i in range(10):
            circle(ctx, x0 + rnd.uniform(6, 144), top + ((rnd.uniform(0, 330) + t * 40) % 330), 3, hexc('#ffffff'), 0.8 * door_o)
        rect(ctx, x0, FLOOR - 26, x1 - x0, 26, hexc('#e8eeff'), door_o)
        glow(ctx, x0 + 75, top + 30, 90, hexc('#ffd9a0'), 0.45 * door_o)
    dw = (x1 - x0) * (1 - 0.86 * door_o)
    rect(ctx, x0, top, dw, FLOOR - top, hexc('#7a5234'))
    if dw > 60:
        rrect(ctx, x0 + 18, top + 24, dw - 36, 120, 8, hexc('#6a4630')); rrect(ctx, x0 + 18, top + 170, dw - 36, 140, 8, hexc('#6a4630'))
        circle(ctx, x0 + dw - 20, 1240, 7, hexc('#d9a441'))
    # floor + rug
    vgrad(ctx, FLOOR, 2400, hexc('#4a3024'), hexc('#1c120c'), -600, 1700)
    rect(ctx, -600, FLOOR, 2300, 6, hexc('#6a4632'))
    ctx.new_path(); ctx.save(); ctx.translate(680, 1470); ctx.scale(420, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a2a3a'), 0.85); ctx.fill()
    # cabinet
    rect(ctx, 540, 1240, 100, FLOOR - 1240, hexc('#5a3a26')); rect(ctx, 534, 1234, 112, 10, hexc('#3a2418'))
    circle(ctx, 590, 1300, 5, hexc('#d9a441'))
    # sofa back + arms
    rrect(ctx, 660, 1170, 360, 170, 36, hexc('#4f6a86'))
    rrect(ctx, 645, 1250, 50, 130, 20, hexc('#445d78')); rrect(ctx, 985, 1250, 50, 130, 20, hexc('#445d78'))

def sofa_front(ctx):
    rrect(ctx, 680, SEAT, 330, 44, 16, hexc('#5b7898'))
    rect(ctx, 700, SEAT + 40, 12, FLOOR - SEAT - 40, hexc('#2a2018')); rect(ctx, 975, SEAT + 40, 12, FLOOR - SEAT - 40, hexc('#2a2018'))

def star_lamp(ctx, t, on):
    x, y = STAR
    line(ctx, [(x, 560), (x, y - 34)], 2, hexc('#2a1a10'))
    line(ctx, [(x + 14, y + 20), (x + 14, 1205)], 2, hexc('#d8c8a8'))   # pull cord
    circle(ctx, x + 14, 1207, 5, hexc('#d9a441'))
    if on > 0:
        warmglow(ctx, x, y, 420, 0.22 * on)
        glow(ctx, x, y, 90, hexc('#ffe08a'), 0.55 * on)
    star5(ctx, x, y, 36, mixc(hexc('#c9b48a'), hexc('#ffe9a0'), on), 1.0, 0.06 * math.sin(t * 0.8))
    star5(ctx, x, y, 18, mixc(hexc('#b09a70'), hexc('#fff8dc'), on), 0.9, 0.06 * math.sin(t * 0.8))

PATCH = ['#b8433a', '#e8d2a8', '#4f6f9a', '#5f8a5a', '#d9a441', '#e8d2a8']

def blanket_path(ctx):
    ctx.new_path(); ctx.move_to(318, 1178)
    ctx.curve_to(520, 1222, 820, 1214, 1028, 1162)
    ctx.line_to(1040, FLOOR)
    n = 14
    for k in range(n):
        xa = 1040 - (k + 0.5) * (730 / n); xb = 1040 - (k + 1) * (730 / n)
        x0_ = 1040 - k * (730 / n)
        ctx.curve_to(lerp(x0_, xa, 0.66), FLOOR + 9, lerp(xb, xa, 0.66), FLOOR + 9, xb, FLOOR)
    ctx.close_path()

def fort(ctx, t, s, lit=1.0):
    """s: 0 = folded on the cabinet, 1 = draped from the chair to the sofa"""
    # chair (left anchor)
    if s > 0.6:
        a = sstep(0.6, 1.0, s)
        rect(ctx, 300, 1170, 14, FLOOR - 1170, hexc('#4a2e1c'), a); rect(ctx, 300, 1300, 80, 12, hexc('#4a2e1c'), a)
        rect(ctx, 370, 1300, 10, FLOOR - 1300, hexc('#4a2e1c'), a)
    bx0, by0, bw, bh = 310, 1160, 730, 254
    fx0, fy0, fw, fh = 545, 1196, 90, 40
    sx = lerp(fw / bw, 1.0, eio(s)); sy = lerp(fh / bh, 1.0, eio(s))
    ox = lerp(fx0, bx0, eio(s)); oy = lerp(fy0, by0, eio(s)) - 90 * math.sin(math.pi * clamp(s))
    ctx.save(); ctx.translate(ox, oy); ctx.scale(sx, sy); ctx.translate(-bx0, -by0)
    blanket_path(ctx); ctx.save(); ctx.clip()
    for i in range(12):
        for j in range(4):
            rect(ctx, bx0 + i * 62, by0 + j * 68, 62, 68, hexc(PATCH[(i + j * 2) % len(PATCH)]))
    for i in range(13): line(ctx, [(bx0 + i * 62, by0), (bx0 + i * 62, by0 + bh)], 2.5, hexc('#f4ead2'), 0.5)
    for j in range(5): line(ctx, [(bx0, by0 + j * 68), (bx0 + bw, by0 + j * 68)], 2.5, hexc('#f4ead2'), 0.5)
    vgrad(ctx, by0, by0 + bh, hexc('#000000', 0.0), hexc('#000000', 0.25), bx0, bx0 + bw)
    # open flap: warm inside
    if s > 0.85:
        a = sstep(0.85, 1.0, s)
        ctx.new_path(); ctx.move_to(700, 1218); ctx.line_to(790, FLOOR); ctx.line_to(610, FLOOR); ctx.close_path(); setc(ctx, hexc('#2a1620'), a); ctx.fill()
        glow(ctx, 700, 1350, 110, hexc('#ffb866'), 0.5 * a * lit)
        rrect(ctx, 650, 1360, 100, 36, 14, hexc('#e8d2a8'), a)
        line(ctx, [(700, 1218), (600, FLOOR)], 5, hexc('#7a2a24'), a); line(ctx, [(700, 1218), (800, FLOOR)], 5, hexc('#7a2a24'), a)
    ctx.restore()
    blanket_path(ctx); ctx.set_line_width(4); setc(ctx, hexc('#3a1f18'), 0.8); ctx.stroke()
    ctx.restore()

def cushion(ctx, x, u, col):
    rrect(ctx, x - 0.75 * u, FLOOR - 0.55 * u, 1.5 * u, 0.55 * u, 0.22 * u, hexc(col))
    line(ctx, [(x - 0.55 * u, FLOOR - 0.3 * u), (x + 0.55 * u, FLOOR - 0.3 * u)], 2, hexc('#ffffff'), 0.25)

def stool(ctx, x):
    rrect(ctx, x - 44, FLOOR - 56, 88, 14, 6, hexc('#6a4630'))
    line(ctx, [(x - 34, FLOOR - 44), (x - 40, FLOOR)], 6, hexc('#4a2e1c')); line(ctx, [(x + 34, FLOOR - 44), (x + 40, FLOOR)], 6, hexc('#4a2e1c'))

def pj_stripes(col):
    def f(ctx, sk):
        for k in (0.3, 0.55, 0.8):
            p = lerp2(sk['hip'], sk['sh'], k)
            line(ctx, [(p[0] - 0.22 * sk['u'], p[1]), (p[0] + 0.22 * sk['u'], p[1])], 0.07 * sk['u'], mixc(hexc(col), hexc('#ffffff'), 0.5), 0.8)
    return f

# ------------------------------------------------------------------ people
def grandpa_stool(ctx, t, hair, bubbles, boo_t):
    x = 955; u = 50
    stool(ctx, x)
    k = t - boo_t
    d = fig(0, 0, u, -1, dict(SITP, lean=0.14 + (0.12 * sstep(-0.1, 0.1, k) * (1 - sstep(0.6, 1.0, k))), head=0.05), t, 4,
            hip=(x, FLOOR - 1.07 * u), coat=GP_COAT, buttons=(3, 3), hair=('short', hair), glasses=True,
            mouth='o' if (int(t * 6) % 2 and k < -0.3) or (0 <= k < 0.8) else 'smile', brow='up' if k >= 0 else 'flat')
    d['fa_t'] = (lambda sk: (sk['head'][0] - 0.35 * u, sk['head'][1] + 1.0 * u))
    if 0 <= k < 0.9: d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * u, sk['sh'][1] - 1.2 * u))
    def front(ctx_, sk):
        hx, hy = sk['hand_f']
        line(ctx_, [(hx, hy + 6), (hx + 4, hy - 26)], 11, hexc('#2a2f3a'))
        circle(ctx_, hx + 4, hy - 28, 7, hexc('#fff3c4'))
        ctx_.save(); ctx_.set_operator(cairo.OPERATOR_ADD)
        g = cairo.LinearGradient(0, hy - 28, 0, hy - 170); g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.38); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
        ctx_.new_path(); ctx_.move_to(hx - 2, hy - 28); ctx_.line_to(hx + 10, hy - 28); ctx_.line_to(hx + 60, hy - 170); ctx_.line_to(hx - 50, hy - 170); ctx_.close_path()
        ctx_.set_source(g); ctx_.fill(); ctx_.restore()
    d['front'] = front
    sk = draw_figure(ctx, d)
    bubbles['gp'] = sk['head']
    return sk

def grandma_stand(ctx, t, hair, cookies=5, cry=False):
    x = 352; u = 48
    d = fig(x, FLOOR, u, 1, dict(STAND, head=0.05), t, 3, coat=GM_COAT, skirt=True, skirt_len=0.2, hair=('bun', hair), glasses=True,
            mouth='smile', brow='up')
    d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * u, sk['sh'][1] + 0.45 * u))
    if cry: d['ba_t'] = (lambda sk: (sk['head'][0] + 0.2 * u, sk['head'][1] + 0.35 * u))
    def front(ctx_, sk):
        hx, hy = sk['hand_f']
        ctx_.new_path(); ctx_.save(); ctx_.translate(hx + 10, hy - 4); ctx_.scale(40, 8); ctx_.arc(0, 0, 1, 0, 6.3); ctx_.restore(); setc(ctx_, hexc('#f2f2f2')); ctx_.fill()
        for k in range(cookies):
            circle(ctx_, hx - 18 + k * 14, hy - 10 - (k % 2) * 6, 8, hexc('#c98a4a')); circle(ctx_, hx - 20 + k * 14, hy - 12 - (k % 2) * 6, 2, hexc('#4a2a1a'))
    d['front'] = front
    sk = draw_figure(ctx, d)
    if cry: tear_drops(ctx, sk, (t - SHADOWS) % 3.0, rate=1.0)
    return sk

def kid_sit(ctx, t, i, x, u, boo_t=None, phone=False):
    col, hair = COUS[i]
    cushion(ctx, x, u, '#e8d2a8' if i % 2 else '#c9b48a')
    hop = 0.0; up = False
    if boo_t is not None and 0 <= t - boo_t < 0.9:
        k = t - boo_t; hop = abs(math.sin(k * 7)) * 0.45 * u * (1 - k / 0.9); up = True
    d = fig(0, 0, u, 1, dict(KSIT, head=0.05 + (0.25 if phone else 0)), t, i, hip=(x, FLOOR - 0.6 * u - hop), coat=hexc(col), skirt=False,
            hair=hair, headr=1.12, mouth='o' if up or (boo_t is not None and boo_t - 2.2 < t < boo_t) else 'smile', brow='up')
    if up:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * u, sk['sh'][1] - 1.05 * u)); d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.7 * u, sk['sh'][1] - 1.05 * u))
    if phone:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * u, sk['sh'][1] + 0.3 * u)); d['mouth'] = 'flat'; d['brow'] = 'flat'
        def front(ctx_, sk):
            hx, hy = sk['hand_f']; rrect(ctx_, hx - 6, hy - 22, 14, 24, 3, hexc('#9fd3ff')); glow(ctx_, hx, hy - 10, 50, hexc('#9fd3ff'), 0.4)
        d['front'] = front
    return draw_figure(ctx, d)

def adult_sit(ctx, t, i, x, u, boo_t):
    col, hair = COUS[i]
    cushion(ctx, x, u, '#e8d2a8' if i % 2 else '#c9b48a')
    k = t - boo_t; up = 0 <= k < 0.9
    hop = abs(math.sin(k * 7)) * 0.4 * u * (1 - k / 0.9) if up else 0.0
    d = fig(0, 0, u, 1, dict(KSIT), t, i + 7, hip=(x, FLOOR - 0.6 * u - hop), coat=hexc(col), hair=hair, mouth='o' if up or -2.0 < k < 0 else 'smile',
            brow='up', front_extra=pj_stripes(col))
    if up:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * u, sk['sh'][1] - 1.05 * u)); d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.7 * u, sk['sh'][1] - 1.05 * u))
    return draw_figure(ctx, d)

def kid_shadows(ctx, t, a):
    if a <= 0: return
    ctx.push_group()
    for i, x in enumerate(ADU_X):
        d = fig(0, 0, 58, 1, dict(KSIT), t, i, hip=(x - 30, 1168 - 0.1 * 58), headr=1.15, hair=COUS[i][1], mouth=None, brow=None, eyes=False)
        if int(t * 1.2 + i) % 3 == 0: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * 58, sk['sh'][1] - 1.1 * 58))
        draw_figure(ctx, d)
    pat = ctx.pop_group()
    ctx.save(); ctx.set_source_rgba(0.12, 0.06, 0.08, 0.42 * a); ctx.mask(pat); ctx.restore()

def sofa_pair(ctx, t, bubbles):
    """2022 / 2026: grandparents on the sofa; 2026 includes the bell, the visitors and grandpa fetching the blanket"""
    e4 = t >= ERAS[4][0]
    u = 50
    # --- grandma (right)
    gmx = 900
    gup = sstep(GM_UP, GM_UP + 0.5, t) if e4 else 0.0
    pose = lerp_pose(SITP, STAND, gup)
    look_door = e4 and t > BELL + 0.2
    d = fig(0, 0, u * 0.96, -1, dict(pose, lean=pose['lean'] + 0.06, head=-0.05 if not look_door else 0.05), t, 3,
            hip=(gmx, lerp(SEAT, FLOOR - 1.88 * u * 0.96, gup)), coat=GM_COAT, skirt=True, skirt_len=0.2, hair=('bun', GREY), glasses=True,
            mouth='flat', brow='flat')
    if e4 and t < BELL:
        d['brow'] = 'sad'
        if STAR_ON - 0.6 < t < STAR_ON + 0.5:
            pull = 14 * sstep(STAR_ON - 0.1, STAR_ON, t) * (1 - sstep(STAR_ON + 0.15, STAR_ON + 0.35, t))
            d['fa_t'] = (lambda sk: (STAR[0] + 14, 1205 + pull))
            d['pose'] = dict(d['pose'], lean=0.1, head=-0.2)
        elif t > STAR_ON + 0.5:
            d['mouth'] = 'smile'
    elif not e4:   # 2022 knitting
        d['fa_t'] = (lambda sk: (gmx - 34 + 5 * math.sin(t * 11), SEAT - 44)); d['ba_t'] = (lambda sk: (gmx - 50, SEAT - 36))
        d['pose'] = dict(SITP, lean=0.18, head=0.2)
    if look_door:
        d['mouth'] = 'o'; d['brow'] = 'up'
        if t > GM_UP:
            d['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.35 * sk['u'], sk['head'][1] + 0.4 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.2 * sk['u'], sk['head'][1] + 0.5 * sk['u']))
    gsk = draw_figure(ctx, d)
    if not e4:
        rect(ctx, gmx - 62, SEAT - 44, 30, 22, hexc('#b8433a')); line(ctx, [(gmx - 46, SEAT - 44), (gmx - 46, SEAT + 10)], 2, hexc('#b8433a'))
    if look_door and t > GM_UP + 0.5: tear_drops(ctx, gsk, t - GM_UP - 0.5, rate=1.3)
    bubbles['gm'] = gsk['head']
    # --- grandpa (left)
    gpx0 = 760
    if e4 and t > GP_UP + 0.4:
        k = t - (GP_UP + 0.4)
        x = kf(k, [(0, gpx0), (0.6, 650)])
        d = fig(x, FLOOR, u, -1, walk_pose(t * 7, amp=0.5) if k < 0.6 else dict(STAND, lean=0.25, head=0.1), t, 4, coat=GP_COAT, buttons=(3, 3),
                hair=('short', GREY), glasses=True, mouth='smile', brow='up')
        if k >= 0.5:
            d['fa_t'] = (lambda sk: (600, 1198)); d['ba_t'] = (lambda sk: (630, 1202))
        psk = draw_figure(ctx, d)
    else:
        gp_up = sstep(GP_UP, GP_UP + 0.4, t) if e4 else 0.0
        pose = lerp_pose(SITP, STAND, gp_up)
        d = fig(0, 0, u, -1, dict(pose, lean=pose['lean'] + 0.1, head=0.18 if not look_door else 0.0), t, 4,
                hip=(gpx0, lerp(SEAT, FLOOR - 1.88 * u, gp_up)), coat=GP_COAT, buttons=(3, 3), hair=('short', GREY), glasses=True,
                mouth='o' if look_door else 'flat', brow='up' if look_door else 'sad')
        if look_door and t > ASK + 0.6: d['mouth'] = 'smile'
        psk = draw_figure(ctx, d)
    bubbles['gp'] = psk['head']
    return gsk, psk

def visitors(ctx, t, bubbles):
    out = {}
    for i in range(3, -1, -1):
        t0 = ENTRY_T[i]
        if t < t0: continue
        col, hair = COUS[i]
        k = t - t0; dur = 0.9 - i * 0.08
        x = kf(k, [(0, 120), (dur, ENTRY_X[i])])
        a = sstep(0, 0.25, k)
        walking = k < dur
        d = fig(x, FLOOR, 46, 1, walk_pose(t * 7 + i, amp=0.6) if walking else dict(STAND, head=0.02), t, i + 7, coat=hexc(col), hair=hair,
                mouth='smile', brow='up', alpha=a, front_extra=pj_stripes(col))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.25 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
        if i == 0 and ASK - 0.2 < t < ASK + 1.6: d['mouth'] = 'o' if int(t * 7) % 2 else 'smile'
        if i == 1 and t > ASK + 1.0: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
        def back(ctx_, sk, col=col, a=a):
            hx, hy = sk['hand_b']
            ctx_.save(); ctx_.translate(hx, hy); ctx_.rotate(0.15)
            rrect(ctx_, -30, -16, 60, 34, 16, mixc(hexc(col), hexc('#000000'), 0.35), a)
            for q in (-14, 0, 14): line(ctx_, [(q, -14), (q, 16)], 2, hexc('#ffffff'), 0.35 * a)
            ctx_.restore()
        d['behind'] = back
        out[i] = draw_figure(ctx, d)
    if 0 in out: bubbles['v0'] = out[0]['head']
    return out

# ------------------------------------------------------------------ camera
CAM = [(0, 1.36, 680, 1190), (6.1, 1.42, 690, 1195), (6.2, 1.36, 680, 1190), (12.3, 1.38, 700, 1190), (12.4, 1.45, 800, 1200), (16.4, 1.5, 805, 1200),
       (17.3, 1.2, 560, 1190), (20.2, 1.2, 560, 1190), (21.2, 1.2, 580, 1190), (21.5, 1.42, 690, 1195), (24.8, 1.36, 680, 1190), (30, 1.34, 680, 1190)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)) if t1 - t0 > 0.15 else 1.0
            return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def hair_for(e):
    return [hexc('#6e6a66'), hexc('#8e8a84'), hexc('#b4b0aa'), GREY, GREY, GREY][e]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    SY = 1100
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    e = era(t)
    ctx.set_source_rgb(0.03, 0.02, 0.03); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    door_o = sstep(DOOR_OPEN, DOOR_OPEN + 0.4, t) if e == 4 else 0.0
    room(ctx, t, door_o)
    star_on = 1.0
    if e == 4: star_on = sstep(STAR_ON, STAR_ON + 0.3, t)
    bubbles = {}
    lights = [(400, 950, 220, 0.5), (STAR[0], STAR[1], 380, star_on)]
    if e in (0, 1, 2, 5):
        if e == 5: kid_shadows(ctx, t, sstep(SHADOWS, SHADOWS + 1.0, t))
        star_lamp(ctx, t, 1.0)
        fort(ctx, t, 1.0)
        hair = hair_for(e)
        if e == 0:
            for i in range(4): kid_sit(ctx, t, i, KID_X[i], 34, boo_t=BOO1)
            grandma_stand(ctx, t, hexc('#6a4a3a'), 5)
            grandpa_stool(ctx, t, hair, bubbles, BOO1)
        elif e == 1:
            for i, x in zip(range(3), [570, 680, 790]): kid_sit(ctx, t, i, x, 40)
            grandma_stand(ctx, t, hexc('#8a7a6a'), 3)
            grandpa_stool(ctx, t, hair, bubbles, 99)
        elif e == 2:
            kid_sit(ctx, t, 2, 700, 46, phone=True)
            grandma_stand(ctx, t, hexc('#b4b0aa'), 2)
            grandpa_stool(ctx, t, hair, bubbles, 99)
        else:
            for i in range(4): adult_sit(ctx, t, i, ADU_X[i], 44, BOO2)
            grandma_stand(ctx, t, GREY, 5, cry=True)
            grandpa_stool(ctx, t, GREY, bubbles, BOO2)
        lights += [(955, 1230, 300, 1.0), (700, 1330, 240, 0.8)]
        dark = 0.34
    else:
        star_lamp(ctx, t, star_on)
        fs = 0.0
        if e == 4: fs = sstep(FLY, FLY + 0.5, t)
        sofa_pair(ctx, t, bubbles)
        sofa_front(ctx)
        if e == 4: visitors(ctx, t, bubbles)
        fort(ctx, t, fs)
        if e == 4 and GRAB - 0.3 < t < FLY + 0.1:
            pass
        lights += [(135, 1230, 300, door_o), (830, 1250, 260, 0.35)]
        dark = 0.42 - 0.1 * star_on
    ctx.restore()
    darkmask(ctx, M, z, dark, lights, t)
    # speech bubbles (screen space)
    def say(key, lines, t0, t1, th=False):
        if key in bubbles and t0 < t < t1:
            a = sstep(t0, t0 + 0.15, t) * (1 - sstep(t1 - 0.2, t1, t))
            X, Y = M(*bubbles[key]); bubble(ctx, X, Y - 34 * z, lines, a, fs=42, thought=th)
    say('gp', ["...and then the bear said..."], 2.2, BOO1 - 0.05)
    say('gp', ["BOO!"], BOO1, BOO1 + 1.1)
    say('gm', ["Just in case..."], 14.1, 16.3)
    say('v0', ["Is the fort", "still open?"], ASK, ASK + 1.9)
    say('gp', ["...and then the bear said..."], 22.3, BOO2 - 0.05)
    say('gp', ["BOO!"], BOO2, BOO2 + 1.0)
    # top band
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.03, 0.02, 0.03, 0.94); gr.add_color_stop_rgba(0.8, 0.03, 0.02, 0.03, 0.8); gr.add_color_stop_rgba(1, 0.03, 0.02, 0.03, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    caps(ctx, t, "EVERY WINTER, GRANDMA'S SOFA", "BECAME A FORT.", 0.0, 0.9, 5.9)
    caps(ctx, t, "EVERY YEAR...", "...FEWER KIDS CAME.", 6.35, 8.3, 9.9)
    caps(ctx, t, "THEN NOBODY CAME.", None, 10.35, 99, 12.1, col1='#ff8a7a')
    caps(ctx, t, "SHE STILL SWITCHED", "THE STAR ON.", 12.6, 13.6, 16.3)
    caps(ctx, t, "THEN THE DOORBELL RANG.", "FOUR GROWN-UPS. IN PAJAMAS.", 16.7, 18.2, 21.2)
    caps(ctx, t, "GRANDPA FOUND THE FLASHLIGHT.", "THE STORY STARTED AGAIN.", 21.7, 22.7, 24.7)
    for k, (t0, lab) in enumerate(ERAS[:-1]):
        t1 = ERAS[k + 1][0]
        if k == 4: t1 = BELL
        if lab and t0 <= t < t1:
            label(ctx, lab, FW / 2, 560, 46, '#ffe9b0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)))
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "YOU'RE NEVER TOO OLD", "TO GO BACK", "TO THE FORT.", "Tag the cousins you'd do this with.")
    for c in CUTS:   # soft dip between years
        d_ = abs(t - c)
        if d_ < 0.18:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.01, 0.02, 0.6 * (1 - d_ / 0.18)); ctx.fill()
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
