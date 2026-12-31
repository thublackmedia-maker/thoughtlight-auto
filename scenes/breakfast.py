from kit import *

# BREAKFAST BEFORE THEY WOKE – every school morning her parents made her an egg with a ketchup smiley.
# Twenty years later she works 9,000 km away and they set two plates, not three. She takes the night
# flight without telling them, lets herself in at 5:40 AM and makes the smiley breakfast for them.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'bf', 15.0)

FL = 1350
TABLE = (560, 760, 1250)          # x0, x1, top
SEAT_Y = 1290
GIRL_C = hexc('#f2b134'); GIRL_H = hexc('#4a2a18')
MOM_C = hexc('#d9667a'); DAD_C = hexc('#4f7cac')
MOM_OLD = hexc('#b8707e'); DAD_OLD = hexc('#5b7390')
RED = hexc('#e23b3b')

S_NOW = 6.6        # 2026 evening, two plates
S_FLY = 12.2       # night flight
S_DAWN = 14.6      # 5:40 AM, she lets herself in
S_BED = 20.2       # bedroom, they wake up
WAKE = 22.0
DADWAKE = 24.0
HUG = 24.8
THESIS = 25.6
CUTS = [S_NOW, S_FLY, S_DAWN, S_BED]

def fig(x, u, f, coat, hair, ground=FL, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def fit(ctx, s, size, maxw=990):
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    return size if w <= maxw else size * maxw / w

def ftext(ctx, s, y, size, col, a):
    atext(ctx, s, FW / 2, y, fit(ctx, s, size), hexc(col) if isinstance(col, str) else col, a)

SIT = dict(lean=0.0, head=0.0, bl=(1.57, 1.57), fl=(1.45, 1.45), ba=(-0.12, 0.2), fa=(0.6, 0.9))

# ------------------------------------------------------------------ props
def plate(ctx, x, y, s=1.0, smile=1.0, a=1.0, steam_t=None, egg=True):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(46 * s, 12 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f4f1ea'), a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(x, y + 3 * s); ctx.scale(46 * s, 12 * s); ctx.arc(0, 0, 1, 0.1, 3.0); ctx.restore(); ctx.set_line_width(2.5 * s); setc(ctx, hexc('#c9c2b4'), a); ctx.stroke()
    if not egg: return
    # fried egg seen from above-ish, as a little face
    ctx.new_path(); ctx.save(); ctx.translate(x, y - 6 * s); ctx.scale(30 * s, 17 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff'), a); ctx.fill()
    circle(ctx, x + 2 * s, y - 8 * s, 9 * s, hexc('#ffc21a'), a)
    if smile > 0:
        circle(ctx, x - 13 * s, y - 13 * s, 2.8 * s, RED, a * sstep(0.0, 0.15, smile)); circle(ctx, x + 15 * s, y - 13 * s, 2.8 * s, RED, a * sstep(0.1, 0.25, smile))
        p = sstep(0.25, 1.0, smile)
        if p > 0:
            ctx.new_path(); ctx.save(); ctx.translate(x + 1 * s, y - 6 * s); ctx.scale(19 * s, 9 * s)
            ctx.arc_negative(0, 0, 1, math.pi * 0.95, math.pi * 0.95 - math.pi * 0.9 * p); ctx.restore()
            ctx.set_line_width(3.4 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, RED, a); ctx.stroke()
    if steam_t is not None:
        for k in range(3):
            ph = (steam_t * 0.5 + k / 3) % 1
            ctx.new_path(); xx = x - 14 * s + k * 14 * s; yy = y - 26 * s - ph * 60 * s
            ctx.move_to(xx, yy + 18 * s); ctx.curve_to(xx - 6 * s, yy + 10 * s, xx + 6 * s, yy + 4 * s, xx, yy - 4 * s)
            ctx.set_line_width(3 * s); setc(ctx, hexc('#ffffff'), 0.45 * math.sin(math.pi * ph) * a); ctx.stroke()

def ketchup(ctx, x, y, a=1.0, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi * 0.85)
    rrect(ctx, -11, -40, 22, 40, 6, RED, a); rect(ctx, -6, -48, 12, 9, hexc('#f4f1ea'), a); rect(ctx, -2, -56, 4, 8, hexc('#f4f1ea'), a)
    rect(ctx, -9, -28, 18, 10, hexc('#ffffff'), 0.85 * a)
    ctx.restore()

def table(ctx, cloth):
    x0, x1, top = TABLE
    rect(ctx, x0 - 10, top, x1 - x0 + 20, 14, hexc('#8a5a32'))
    if cloth:
        rect(ctx, x0 - 10, top, x1 - x0 + 20, 34, cloth)
        for k in range(8): rect(ctx, x0 - 10 + k * 28, top, 14, 34, hexc('#ffffff'), 0.25)
    for x in (x0 + 6, x1 - 18): rect(ctx, x, top + 14, 12, FL - top - 14, hexc('#6a4226'))

def chair(ctx, x, f, col='#7a4a2a', a=1.0):
    c = hexc(col)
    rect(ctx, x - 34, SEAT_Y + 8, 68, 12, c, a)
    for dx in (-30, 24): rect(ctx, x + dx, SEAT_Y + 20, 8, FL - SEAT_Y - 20, c, a)
    bx = x - f * 34
    rect(ctx, bx - 5, SEAT_Y - 92, 10, FL - SEAT_Y + 92, c, a)
    rect(ctx, bx - 5, SEAT_Y - 92, 10, 10, mixc(c, hexc('#ffffff'), 0.2), a)

def fridge(ctx, warm, photo):
    x0 = 870
    rrect(ctx, x0, 880, 110, FL - 880, 14, mixc(hexc('#d9dde2'), hexc('#f2e6cf'), warm))
    rect(ctx, x0 + 4, 1040, 102, 4, hexc('#9aa3ad'))
    rect(ctx, x0 + 14, 940, 6, 70, hexc('#9aa3ad')); rect(ctx, x0 + 14, 1070, 6, 90, hexc('#9aa3ad'))
    if photo == 'kid':     # child's drawing of three stickmen
        rect(ctx, x0 + 34, 910, 60, 52, hexc('#ffffff'));
        for k, c in enumerate(('#4f7cac', '#d9667a', '#f2b134')): circle(ctx, x0 + 46 + k * 18, 928, 6, hexc(c)); line(ctx, [(x0 + 46 + k * 18, 934), (x0 + 46 + k * 18, 952)], 2.5, hexc('#333333'))
        circle(ctx, x0 + 64, 906, 5, RED)
    elif photo == 'grown':  # graduation photo + world postcard
        rect(ctx, x0 + 32, 900, 66, 78, hexc('#ffffff')); rect(ctx, x0 + 37, 905, 56, 56, hexc('#9fc7e8'))
        circle(ctx, x0 + 65, 925, 10, HEAD); rect(ctx, x0 + 59, 935, 12, 26, GIRL_C); rect(ctx, x0 + 55, 912, 20, 4, hexc('#1b1b1b'))
        circle(ctx, x0 + 65, 896, 5, RED)
        rect(ctx, x0 + 30, 1080, 70, 46, hexc('#f2e6cf')); text_center(ctx, "9,000 KM", x0 + 65, 1110, 15, hexc('#3a2a1a'), shadow=False)

def kitchen(ctx, t, mode):
    """mode: past (warm sunny), now (evening, grey), dawn (blue, first light)"""
    wall = {'past': ('#f3d9a4', '#f7e7c4'), 'now': ('#7b8090', '#8d909c'), 'dawn': ('#4b5a7e', '#6a7896')}[mode]
    vgrad(ctx, 560, FL, hexc(wall[0]), hexc(wall[1]), -200, 1300)
    # tiles behind stove
    for i in range(6):
        for j in range(4): rect(ctx, 250 + i * 30, 1110 + j * 30, 28, 28, hexc('#ffffff'), 0.12 if mode != 'past' else 0.3)
    # window
    x0, y0, w, h = 440, 790, 220, 200
    rect(ctx, x0 - 12, y0 - 12, w + 24, h + 24, hexc('#efe6d4') if mode == 'past' else hexc('#b9bcc6'))
    if mode == 'past':
        vgrad(ctx, y0, y0 + h, hexc('#8fd0f0'), hexc('#fff1c8'), x0, x0 + w); circle(ctx, x0 + 160, y0 + 60, 26, hexc('#fff3b0'))
        cloud(ctx, x0 + 70 + 8 * math.sin(t * 0.4), y0 + 70, 22, 0.9)
    elif mode == 'now':
        vgrad(ctx, y0, y0 + h, hexc('#0b1026'), hexc('#26305a'), x0, x0 + w)
        circle(ctx, x0 + 160, y0 + 60, 20, hexc('#f6f0d0')); circle(ctx, x0 + 170, y0 + 54, 18, hexc('#0b1026'))
    else:
        dk = sstep(S_DAWN, S_DAWN + 5.0, t)
        vgrad(ctx, y0, y0 + h, mixc(hexc('#1a2350'), hexc('#ffb38a'), 0.2 + 0.4 * dk), mixc(hexc('#4a4f86'), hexc('#ffd9a0'), 0.3 + 0.5 * dk), x0, x0 + w)
        circle(ctx, x0 + 120, y0 + h - 10 - 40 * dk, 24, hexc('#ffd27a'), 0.4 + 0.5 * dk)
    rect(ctx, x0 + w / 2 - 5, y0, 10, h, hexc('#efe6d4') if mode == 'past' else hexc('#b9bcc6'))
    # curtains
    for s_ in (-1, 1):
        cx_ = x0 - 18 if s_ < 0 else x0 + w - 22
        rect(ctx, cx_, y0 - 24, 40, h + 50, hexc('#e9776a') if mode == 'past' else hexc('#8a5a62'))
    # wall clock
    cx, cy = 320, 860
    circle(ctx, cx, cy, 34, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, 34, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    hh, mm = {'past': (7, 5), 'now': (19, 30), 'dawn': (5, 40)}[mode]
    am = mm / 60 * 6.283; ah = (hh % 12 + mm / 60) / 12 * 6.283
    line(ctx, [(cx, cy), (cx + 25 * math.sin(am), cy - 25 * math.cos(am))], 3, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 16 * math.sin(ah), cy - 16 * math.cos(ah))], 5, hexc('#222222'))
    # stove + counter
    rect(ctx, 240, 1235, 200, FL - 1235, hexc('#e8e2d6') if mode == 'past' else hexc('#a9adb6'))
    rect(ctx, 240, 1235, 200, 14, hexc('#5a5f6b'))
    for x in (290, 390): ctx.new_path(); ctx.save(); ctx.translate(x, 1235); ctx.scale(30, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#2b2e36')); ctx.fill()
    rect(ctx, 262, 1270, 156, 60, hexc('#000000'), 0.12)
    # floor
    rect(ctx, -200, FL - 6, 1500, 8, hexc('#5a3a22'))
    vgrad(ctx, FL, 2100, hexc('#b07a46') if mode == 'past' else hexc('#6e5a4a'), hexc('#7a5030') if mode == 'past' else hexc('#3e3229'), -200, 1300)
    for i in range(12): rect(ctx, -200 + i * 130, FL, 3, 800, hexc('#000000'), 0.1)
    fridge(ctx, 1.0 if mode == 'past' else 0.0, 'kid' if mode == 'past' else 'grown')
    # door on the left
    rect(ctx, 96, 1010, 132, FL - 1010, hexc('#3a2a1a'))
    if mode == 'dawn':
        o = sstep(S_DAWN + 0.15, S_DAWN + 0.6, t) * (1 - sstep(S_DAWN + 1.8, S_DAWN + 2.3, t))
        rect(ctx, 104, 1018, 116, FL - 1018, hexc('#ffd9a0'), 0.85 * o)
        dw = 116 * (1 - 0.8 * o)
        rect(ctx, 104, 1018, dw, FL - 1018, hexc('#6a4a2e'))
        if dw > 40: circle(ctx, 104 + dw - 14, 1190, 6, hexc('#d9a441'))
    else:
        rect(ctx, 104, 1018, 116, FL - 1018, hexc('#6a4a2e')); circle(ctx, 206, 1190, 6, hexc('#d9a441'))

def lamp_light(ctx, t, a):
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(0, 700, 0, TABLE[2]); gr.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.05 * a); gr.add_color_stop_rgba(1, 1, 0.8, 0.45, 0.22 * a)
    ctx.new_path(); ctx.move_to(640, 700); ctx.line_to(680, 700); ctx.line_to(800, TABLE[2]); ctx.line_to(520, TABLE[2]); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    line(ctx, [(660, 560), (660, 690)], 3, hexc('#2a2a2a'))
    ctx.new_path(); ctx.move_to(625, 715); ctx.line_to(695, 715); ctx.line_to(675, 688); ctx.line_to(645, 688); ctx.close_path(); setc(ctx, hexc('#3d4a5c')); ctx.fill()
    circle(ctx, 660, 716, 8, hexc('#ffe7a8'), a)

# ------------------------------------------------------------------ A: 2006, the smiley breakfast
def scene_past(ctx, t, cache):
    kitchen(ctx, t, 'past')
    warmglow(ctx, 560, 1000, 600, 0.12)
    # mom at the stove with a pan
    m = fig(330, 52, 1, MOM_C, ('pony', hexc('#3a2418')), skirt=True, skirt_len=0.2, mouth='smile', brow='up')
    m['pose'] = dict(STAND, head=-0.05)
    m['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + (0.55 + 0.12 * math.sin(t * 6)) * sk['u']))
    ms = draw_figure(ctx, alive(m, t, 1))
    h = ms['hand_f']; line(ctx, [h, (h[0] + 40, h[1] + 6)], 6, hexc('#2b2e36'))
    ctx.new_path(); ctx.save(); ctx.translate(h[0] + 62, h[1] + 8); ctx.scale(28, 7); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#2b2e36')); ctx.fill()
    if (t * 0.9) % 1 < 0.5: circle(ctx, h[0] + 62, h[1] - 4 - 20 * math.sin(math.pi * ((t * 0.9) % 1) * 2), 8, hexc('#ffc21a'))
    # girl at the table
    chair(ctx, 830, -1)
    hop = abs(math.sin((t - 3.0) * 7)) * 8 * sstep(3.0, 3.2, t) * (1 - sstep(5.0, 5.6, t))
    g = fig(0, 40, -1, GIRL_C, ('pony', GIRL_H), hip=(832, SEAT_Y - hop), headr=1.18, mouth='smile', brow='up')
    g['pose'] = dict(SIT, head=0.05)
    if t > 3.0: g['mouth'] = 'o' if t < 3.6 else 'smile'
    g['back'] = lambda ctx, sk: rrect(ctx, sk['sh'][0] + 6, sk['sh'][1] - 2, 26, 40, 8, hexc('#3d7cc4'))   # school backpack
    gs = draw_figure(ctx, alive(g, t, 2))
    table(ctx, hexc('#e9776a'))
    rrect(ctx, 770, TABLE[2] - 36, 24, 32, 5, hexc('#ffffff')); rect(ctx, 773, TABLE[2] - 30, 18, 10, hexc('#e9776a'))
    # dad walks in with her plate
    k = clamp((t - 0.6) / 1.8)
    dx = lerp(470, 640, eio(k))
    d = fig(dx, 56, 1, DAD_C, ('short', hexc('#2a1a10')), pose=walk_pose(t * 6, amp=0.5) if 0 < k < 1 else dict(STAND), mouth='smile', brow='up')
    set_k = sstep(2.4, 3.0, t)
    tgt = lerp2((dx + 1.0 * 56, 1195), (700, TABLE[2] - 22), set_k)
    d['fa_t'] = tgt
    ds = draw_figure(ctx, alive(d, t, 3))
    px, py = ds['hand_f'] if set_k < 1 else (700, TABLE[2] - 8)
    plate(ctx, px, py if set_k < 1 else py, 0.95, smile=1.0, steam_t=t)
    if 3.2 < t < 6.2:
        cache['bub'] = (gs['head'], ["It's smiling", "at me!"], sstep(3.2, 3.4, t) * (1 - sstep(6.0, 6.2, t)), False)
    if 4.2 < t < 6.3:
        cache['bub2'] = (ds['head'], ["Smile first,", "then school."], sstep(4.2, 4.4, t) * (1 - sstep(6.1, 6.3, t)), False)

# ------------------------------------------------------------------ B: 2026, two plates
def scene_now(ctx, t, cache):
    kitchen(ctx, t, 'now')
    lamp_light(ctx, t, 1.0)
    k = t - S_NOW
    # her old chair, empty, faint glow
    chair(ctx, 830, -1, '#5e4634')
    glow(ctx, 830, SEAT_Y - 40, 80, hexc('#ffe7a8'), 0.10 + 0.05 * math.sin(t * 2))
    # dad sits, looking at his phone (her last message)
    chair(ctx, 500, 1, '#5e4634')
    d = fig(0, 56, 1, DAD_OLD, ('short', GREY), hip=(502, SEAT_Y), glasses=True, mouth='flat', brow='sad')
    d['pose'] = dict(SIT, head=0.22, lean=0.08)
    d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    ds = draw_figure(ctx, alive(d, t, 1))
    h = ds['hand_f']; rrect(ctx, h[0] - 6, h[1] - 34, 22, 36, 5, hexc('#1b1b1b')); rect(ctx, h[0] - 3, h[1] - 31, 16, 28, hexc('#9fd3ff'))
    glow(ctx, h[0] + 5, h[1] - 18, 46, hexc('#9fd3ff'), 0.25)
    # mom behind the table sets two plates
    m = fig(690, 54, -1, MOM_OLD, ('bun', GREY), skirt=True, skirt_len=0.25, glasses=True, mouth='flat', brow='sad')
    m['pose'] = dict(STAND, lean=0.12, head=0.1)
    put1 = sstep(0.4, 1.2, k); put2 = sstep(1.5, 2.3, k)
    if put2 < 1:
        tx = 600 if put1 < 1 else 700
        m['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.4 * sk['u']), (tx + 10, TABLE[2] - 12), put1 if put1 < 1 else put2))
    ms = draw_figure(ctx, alive(m, t, 2))
    table(ctx, hexc('#8a8fa0'))
    if put1 >= 1: plate(ctx, 600, TABLE[2] - 4, 0.9, smile=0.0, egg=False)
    if put2 >= 1: plate(ctx, 700, TABLE[2] - 4, 0.9, smile=0.0, egg=False)
    if put1 < 1 or put2 < 1:
        hx, hy = ms['hand_f']; plate(ctx, hx - 10, hy + 4, 0.9, smile=0.0, egg=False)
    # "two plates, not three" – a ghost third plate fades on her empty side
    if 2.8 < k:
        a = sstep(2.8, 3.4, k) * (1 - sstep(4.8, 5.4, k))
        ctx.save(); ctx.set_dash([6, 6]); ctx.new_path(); ctx.save(); ctx.translate(800, TABLE[2] - 22); ctx.scale(36, 10); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
        ctx.set_line_width(3); setc(ctx, hexc('#ffe7a8'), a); ctx.stroke(); ctx.restore()
    if 3.0 < k < 5.5:
        cache['bub'] = (ms['head'], ["Do you think", "she eats breakfast?"], sstep(3.0, 3.2, k) * (1 - sstep(5.3, 5.5, k)), False)
    # his phone message
    if 0.6 < k < 2.9:
        a = sstep(0.6, 0.8, k) * (1 - sstep(2.7, 2.9, k))
        cache['bub2'] = (ds['head'], ["\"Busy again. Next year!\""], a, True)

# ------------------------------------------------------------------ C: the night flight
def scene_fly(ctx, t, cache):
    k = t - S_FLY
    vgrad(ctx, 560, 1700, hexc('#050818'), hexc('#1a2350'), -200, 1300)
    rnd = random.Random(8)
    for i in range(50): circle(ctx, rnd.uniform(-100, 1180), rnd.uniform(680, 1500), rnd.uniform(1.2, 3), hexc('#ffffff'), 0.4 + 0.4 * math.sin(t * 2 + i))
    # city lights far away (left) and a small house (right)
    for i in range(9): rect(ctx, 90 + i * 22, 1420 - (i * 37) % 90, 18, 200, hexc('#2a3366'));
    for i in range(16): rect(ctx, 96 + (i * 47) % 190, 1350 + (i * 29) % 70, 5, 7, hexc('#ffe7a8'), 0.8)
    ctx.new_path(); ctx.move_to(840, 1440); ctx.line_to(900, 1390); ctx.line_to(960, 1440); ctx.close_path(); setc(ctx, hexc('#3a2f4a')); ctx.fill()
    rect(ctx, 852, 1440, 96, 80, hexc('#3a2f4a')); rect(ctx, 884, 1460, 24, 24, hexc('#ffe7a8'), 0.15)
    rect(ctx, -200, 1500, 1500, 400, hexc('#0b0f22'))
    text_center(ctx, "WORK", 190, 1290, 30, hexc('#9fb0e0'), shadow=False); text_center(ctx, "HOME", 900, 1370, 30, hexc('#ffd27a'), shadow=False)
    # dotted flight line
    q = clamp(k / 2.2)
    A, B = (200, 1300), (900, 1360)
    for i in range(40):
        s_ = i / 40
        if s_ > q: break
        p = bez(A, B, s_, 420); circle(ctx, p[0], p[1], 3, hexc('#ffd27a'), 0.8)
    p = bez(A, B, q, 420); p2 = bez(A, B, min(1, q + 0.01), 420)
    ang = math.atan2(p2[1] - p[1], p2[0] - p[0])
    ctx.save(); ctx.translate(*p); ctx.rotate(ang); ctx.scale(1.7, 1.7)
    rrect(ctx, -34, -7, 68, 14, 7, hexc('#e8ecf4')); ctx.new_path(); ctx.move_to(-6, 0); ctx.line_to(-22, -30); ctx.line_to(-12, -30); ctx.line_to(12, 0); ctx.close_path(); setc(ctx, hexc('#c9d0de')); ctx.fill()
    ctx.new_path(); ctx.move_to(-6, 0); ctx.line_to(-22, 28); ctx.line_to(-12, 28); ctx.line_to(12, 0); ctx.close_path(); setc(ctx, hexc('#c9d0de')); ctx.fill()
    ctx.new_path(); ctx.move_to(-30, -4); ctx.line_to(-40, -20); ctx.line_to(-32, -20); ctx.line_to(-22, -4); ctx.close_path(); setc(ctx, GIRL_C); ctx.fill()
    for j in range(5): circle(ctx, -14 + j * 9, -2, 2.2, hexc('#ffe7a8'))
    ctx.restore()
    glow(ctx, p[0], p[1], 50, hexc('#ffd27a'), 0.25)
    if q >= 1: glow(ctx, 896, 1472, 70, hexc('#ffd27a'), 0.4 * sstep(2.2, 2.4, k))

# ------------------------------------------------------------------ D: 5:40 AM, she cooks
def scene_dawn(ctx, t, cache):
    kitchen(ctx, t, 'dawn')
    k = t - S_DAWN
    chair(ctx, 830, -1, '#5e4634'); chair(ctx, 500, 1, '#5e4634')
    # suitcase left by the door
    sx = kf(k, [(0.4, 150), (1.2, 230)])
    # path: door -> stove -> table
    x = kf(k, [(0.3, 150), (1.3, 230), (2.0, 230), (2.6, 300), (3.4, 300), (3.9, 590), (5.6, 590)])
    walking = (0.3 < k < 1.3) or (2.0 < k < 2.6) or (3.4 < k < 3.9)
    g = fig(x, 54, 1, GIRL_C, ('pony', GIRL_H), skirt=False, mouth='smile', brow='up', pose=walk_pose(t * 6, amp=0.5) if walking else dict(STAND))
    if k < 2.0:
        g['mouth'] = 'o' if 1.3 < k < 2.0 else 'smile'
        g['f'] = 1
        if 1.2 < k < 2.0: g['fa_t'] = (lambda sk: (sk['head'][0] + 0.35 * sk['u'], sk['head'][1] + 0.3 * sk['u']))   # "shh"
        else: g['fa_t'] = (lambda sk: (sk['sh'][0] - 0.15 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
    elif k < 3.4:   # at the stove
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + (0.55 + 0.1 * math.sin(t * 7)) * sk['u']))
        g['pose'] = dict(STAND, head=0.1)
    else:
        g['pose'] = dict(STAND if not walking else g['pose'], lean=0.1 if not walking else 0.08, head=0.15)
        if k < 3.9: g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    # suitcase (drawn behind her)
    if k < 1.3:
        h = (x - 6, FL - 70)
        rrect(ctx, x - 48, FL - 78, 44, 72, 8, hexc('#3d7cc4')); line(ctx, [(x - 26, FL - 78), (x - 26, FL - 100), (x - 8, FL - 100)], 4, hexc('#2a2a2a'))
    else:
        rrect(ctx, 120, FL - 78, 44, 72, 8, hexc('#3d7cc4')); line(ctx, [(142, FL - 78), (142, FL - 100)], 4, hexc('#2a2a2a'))
        rect(ctx, 128, FL - 60, 28, 10, hexc('#ffd27a'))     # airline tag
    table(ctx, hexc('#8a8fa0'))
    plate(ctx, 620, TABLE[2] - 4, 0.9, smile=sstep(4.0, 4.7, k), steam_t=t if k > 3.88 else None, egg=k > 3.88)
    plate(ctx, 720, TABLE[2] - 4, 0.9, smile=sstep(4.8, 5.5, k), steam_t=t if k > 3.88 else None, egg=k > 3.88)
    if k >= 3.9:
        tgt = (620 - 6, TABLE[2] - 40) if k < 4.75 else (720 - 6, TABLE[2] - 40)
        if k > 5.55: tgt = (680, TABLE[2] - 70)
        g['fa_t'] = tgt
    gs = draw_figure(ctx, alive(g, t, 2))
    if 2.0 <= k < 3.9:
        h = gs['hand_f']; line(ctx, [h, (h[0] + 40, h[1] + 6)], 6, hexc('#2b2e36'))
        ctx.new_path(); ctx.save(); ctx.translate(h[0] + 62, h[1] + 8); ctx.scale(28, 7); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#2b2e36')); ctx.fill()
        ctx.new_path(); ctx.save(); ctx.translate(h[0] + 56, h[1] + 2); ctx.scale(16, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff')); ctx.fill()
        circle(ctx, h[0] + 58, h[1], 5, hexc('#ffc21a'))
        for j in range(4):
            ph = (t * 1.3 + j / 4) % 1
            circle(ctx, h[0] + 46 + j * 8, h[1] - 10 - ph * 50, 4 + ph * 6, hexc('#ffffff'), 0.4 * (1 - ph))
    if k >= 3.9:
        h = gs['hand_f']; ketchup(ctx, h[0], h[1] + 4)
    if 1.3 < k < 2.3:
        cache['bub'] = (gs['head'], ["Shh..."], sstep(1.3, 1.45, k) * (1 - sstep(2.1, 2.3, k)), False)

# ------------------------------------------------------------------ E: they wake up
def bedroom(ctx, t):
    k = t - S_BED
    sun = sstep(0.0, 2.5, k)
    vgrad(ctx, 560, FL, mixc(hexc('#5a6688'), hexc('#f0c890'), sun), mixc(hexc('#6a7496'), hexc('#f6dcae'), sun), -200, 1300)
    # window with morning sun
    x0, y0, w, h = 150, 800, 170, 200
    rect(ctx, x0 - 12, y0 - 12, w + 24, h + 24, hexc('#efe6d4'))
    vgrad(ctx, y0, y0 + h, mixc(hexc('#ff9f7a'), hexc('#9fd6f0'), sun), hexc('#ffe9b8'), x0, x0 + w)
    circle(ctx, x0 + 110, y0 + 140 - 50 * sun, 26, hexc('#fff3b0'))
    rect(ctx, x0 + w / 2 - 5, y0, 10, h, hexc('#efe6d4'))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(x0, y0, 700, 1300); gr.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.22 * sun); gr.add_color_stop_rgba(1, 1, 0.85, 0.55, 0)
    ctx.new_path(); ctx.move_to(x0 + w, y0); ctx.line_to(x0 + w, y0 + h); ctx.line_to(760, 1300); ctx.line_to(900, 1150); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    # wedding photo on the wall
    rect(ctx, 830, 900, 92, 74, hexc('#c9a46a')); rect(ctx, 837, 907, 78, 60, hexc('#f4ead2'))
    circle(ctx, 860, 926, 8, HEAD); circle(ctx, 892, 926, 8, HEAD); rect(ctx, 886, 935, 12, 24, hexc('#ffffff')); rect(ctx, 854, 935, 12, 24, hexc('#2a2a2a'))
    rect(ctx, -200, FL - 6, 1500, 8, hexc('#5a3a22'))
    vgrad(ctx, FL, 2100, hexc('#8a6448'), hexc('#4e3826'), -200, 1300)

def scene_bed(ctx, t, cache):
    bedroom(ctx, t)
    k = t - S_BED
    # headboard + pillows
    rrect(ctx, 370, 1000, 440, 230, 30, hexc('#8a5a32')); rrect(ctx, 384, 1014, 412, 200, 24, hexc('#a06a3c'))
    for x in (480, 680): rrect(ctx, x - 78, 1110, 156, 64, 28, hexc('#ffffff'))
    # parents in bed, heads on pillows
    mw = sstep(WAKE, WAKE + 0.4, t); dw = sstep(DADWAKE, DADWAKE + 0.4, t)
    d = fig(0, 58, 1, DAD_OLD, ('short', GREY), hip=(492, 1236), legk=0.3, mouth='flat' if dw < 0.5 else 'o', brow='flat' if dw < 0.5 else 'up', eyes_closed=dw < 0.5)
    d['pose'] = dict(STAND, lean=-0.06 * (1 - dw), head=lerp(0.32, -0.05, dw)); d['hide_ba'] = True; d['hide_fa'] = dw < 0.5; d['hide_fl'] = True
    if dw >= 0.5: d['glasses'] = True; d['mouth'] = 'smile' if t > DADWAKE + 1.0 else 'o'
    m = fig(0, 54, -1, MOM_OLD, ('bun', GREY), hip=(672, 1236 - 14 * mw), legk=0.3, mouth='flat' if mw < 0.5 else 'o', brow='flat' if mw < 0.5 else 'up', eyes_closed=mw < 0.5)
    m['pose'] = dict(STAND, lean=0.06 * (1 - mw), head=lerp(0.32, 0.0, mw)); m['hide_ba'] = True; m['hide_fl'] = True; m['hide_fa'] = mw < 0.5
    if mw >= 0.5:
        m['glasses'] = True
        if t > WAKE + 2.4: m['mouth'] = 'smile'
        m['fa_t'] = (lambda sk: (sk['head'][0] - 0.2 * sk['u'], sk['head'][1] + 0.45 * sk['u'])) if t < HUG else (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
    ds = draw_figure(ctx, alive(d, t, 1)); ms = draw_figure(ctx, alive(m, t, 2))
    # duvet over both
    ctx.new_path(); ctx.move_to(360, FL - 20); ctx.line_to(360, 1196); ctx.curve_to(480, 1176, 700, 1176, 820, 1196); ctx.line_to(820, FL - 20); ctx.close_path()
    setc(ctx, hexc('#7fa6c9')); ctx.fill()
    rect(ctx, 360, 1192, 460, 22, hexc('#ffffff'), 0.85)
    for j in range(5): line(ctx, [(400 + j * 90, 1230), (420 + j * 90, FL - 30)], 3, hexc('#6a90b4'), 0.6)
    # breakfast tray on the bed
    rrect(ctx, 500, 1240, 180, 20, 6, hexc('#d9b27a')); rect(ctx, 510, 1260, 10, 26, hexc('#b08a52')); rect(ctx, 660, 1260, 10, 26, hexc('#b08a52'))
    plate(ctx, 548, 1236, 0.72, smile=1.0, steam_t=t); plate(ctx, 634, 1236, 0.72, smile=1.0, steam_t=t + 0.4)
    # sleeping z's
    for who, w_, sk in ((0, dw, ds), (1, mw, ms)):
        if w_ < 0.5:
            for j in range(3):
                ph = (t * 0.45 + j / 3 + who * 0.5) % 1
                hx, hy = sk['head']
                atext(ctx, "z", hx + (-40 - ph * 20 if who == 0 else 34 + ph * 20), hy - 30 - ph * 70, 26 + 10 * ph, hexc('#ffffff'), (1 - ph) * 0.8)
    # daughter on a stool, waiting – then leans in for the hug
    hugk = sstep(HUG, HUG + 0.9, t)
    gx = lerp(905, 830, hugk)
    if hugk < 0.05:
        rect(ctx, 878, 1270, 60, 12, hexc('#7a4a2a')); rect(ctx, 884, 1282, 8, FL - 1282, hexc('#7a4a2a')); rect(ctx, 924, 1282, 8, FL - 1282, hexc('#7a4a2a'))
        g = fig(0, 54, -1, GIRL_C, ('pony', GIRL_H), hip=(905, 1268), mouth='smile', brow='up')
        g['pose'] = dict(SIT, head=0.1, lean=0.05)
        g['fa_t'] = (lambda sk: (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
    else:
        g = fig(gx, 54, -1, GIRL_C, ('pony', GIRL_H), mouth='smile', brow='up', pose=dict(STAND, lean=0.32 * hugk, head=0.05))
        g['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']), (ms['sh'][0] + 10, ms['sh'][1] + 4), hugk))
        g['ba_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.2 * sk['u'], sk['sh'][1] + 1.1 * sk['u']), (ms['sh'][0] + 40, ms['sh'][1] - 4), hugk))
    gs = draw_figure(ctx, alive(g, t, 3))
    if mw > 0.5 and t > WAKE + 1.0: tear_drops(ctx, ms, t - WAKE - 1.0, rate=1.4)
    if dw > 0.5 and t > DADWAKE + 0.8: tear_drops(ctx, ds, t - DADWAKE - 0.8, rate=1.2, seed=5)
    if t > HUG + 0.6:
        for j in range(7):
            ph = ((t - HUG) * 0.35 + j / 7) % 1
            heart(ctx, 660 + 150 * math.sin(j * 2.3) * 0.6, 1120 - ph * 300, 15, hexc('#ff6b8b'), (1 - ph) * sstep(HUG + 0.6, HUG + 1.2, t))
    if WAKE + 0.6 < t < WAKE + 2.4:
        cache['bub'] = (ms['head'], ["...Am I dreaming?"], sstep(WAKE + 0.6, WAKE + 0.8, t) * (1 - sstep(WAKE + 2.2, WAKE + 2.4, t)), False)
    if WAKE + 2.5 < t < HUG + 0.6:
        cache['bub2'] = (gs['head'], ["Smile first, Mom."], sstep(WAKE + 2.5, WAKE + 2.7, t) * (1 - sstep(HUG + 0.4, HUG + 0.6, t)), False)

# ------------------------------------------------------------------ camera + frame
CAM = [(0, 1.58, 600, 1075), (S_NOW - 0.01, 1.66, 620, 1085), (S_NOW, 1.58, 620, 1075), (S_FLY - 0.01, 1.68, 650, 1090),
       (S_FLY, 1.2, 560, 1240), (S_DAWN - 0.01, 1.26, 560, 1250), (S_DAWN, 1.58, 410, 1075), (S_DAWN + 3.2, 1.62, 460, 1080), (S_BED - 0.01, 1.68, 600, 1090),
       (S_BED, 1.66, 630, 1075), (HUG, 1.82, 650, 1095), (30, 1.76, 640, 1090)]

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
    if t < S_NOW: scene_past(ctx, t, cache)
    elif t < S_FLY: scene_now(ctx, t, cache)
    elif t < S_DAWN: scene_fly(ctx, t, cache)
    elif t < S_BED: scene_dawn(ctx, t, cache)
    else: scene_bed(ctx, t, cache)
    ctx.restore()
    for key in ('bub', 'bub2'):
        if key in cache:
            tip, lines, a, th = cache.pop(key)
            if a > 0:
                X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    def cap(q1, q2, t1, t2, tend, col2='#ffd27a'):
        a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.3, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.3, t))
        if q1: ftext(ctx, q1, 330, 64, '#ffffff', a1)
        if q2: ftext(ctx, q2, 420, 64, col2, a2)
    if t < S_NOW:
        ftext(ctx, "EVERY SCHOOL MORNING...", 330, 66, '#ffffff', 1 - sstep(S_NOW - 0.4, S_NOW - 0.1, t))
        cap(None, "...THEY MADE HER SMILE FIRST.", 0, 1.2, S_NOW - 0.4)
        label(ctx, "2006", FW / 2, 545, 44, '#ffe9b0', 1 - sstep(S_NOW - 0.4, S_NOW - 0.1, t))
    elif t < S_FLY:
        cap("20 YEARS LATER, SHE LIVED FAR AWAY.", "THEY SET TWO PLATES. NOT THREE.", S_NOW + 0.1, S_NOW + 2.6, S_FLY - 0.35, '#ff8a7a')
        label(ctx, "2026", FW / 2, 545, 44, '#ffe9b0', sstep(S_NOW, S_NOW + 0.3, t) * (1 - sstep(S_FLY - 0.4, S_FLY - 0.1, t)))
    elif t < S_DAWN:
        cap("SHE DIDN'T TELL THEM.", "SHE TOOK THE NIGHT FLIGHT.", S_FLY + 0.1, S_FLY + 0.8, S_DAWN - 0.3)
    elif t < S_BED:
        cap("5:40 AM. A KEY TURNED.", "THIS TIME, SHE COOKED.", S_DAWN + 0.1, S_DAWN + 2.2, S_BED - 0.3)
    elif t < THESIS - 0.2:
        cap("THEY WOKE UP TO...", "...A SMILEY FACE.", S_BED + 0.2, S_BED + 1.6, THESIS - 0.5)
    else:
        thesis(ctx, t, THESIS, "THEY MADE YOUR MORNINGS.", "GO HOME AND", "MAKE THEIRS.", "Tag who made your breakfast growing up.")
    for c in CUTS:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
