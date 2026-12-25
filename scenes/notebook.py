from kit import *

# THE RED NOTEBOOK – every night a mom writes in a red notebook and hides it in the rice tin; with each
# line a grey stone on her back grows heavier. One night her 16-year-old son opens the tin and reads
# STILL OWE: $8,600. He takes after-school deliveries through 2024 rain and 2025 snow and tells no one.
# Mother's Day 2026: she opens the notebook to add one more line – the last page is in his handwriting:
# PAID IN FULL. The stone cracks and crumbles; she stands up straight and he is at the door.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'rb', 15.0)
FLOOR = 1340
U = 58; SU = 50
MOMX = 470; SEAT = FLOOR - 70
TABLE_Y = FLOOR - 105; TX0, TX1 = 200, 440
TIN_X = 352; NB_X = 425
DOOR_X0, DOOR_X1 = 690, 800
T_B = 8.0          # one night, he opens the tin
T_C = 11.0         # deliveries 2024
T_C2 = 14.2        # deliveries 2025
T_D = 17.4         # Mother's Day 2026
PAGE0, STAMP, PAGE1 = 19.3, 20.4, 21.9
CRACK, CRUMBLE = 21.9, 22.4
SON_IN = 22.5
RISE0, RISE1 = 23.1, 23.8
HUG = 24.0
THESIS_T = 25.1
MOMC = hexc('#b5546a'); HAIRM = hexc('#3a2418')
PJ = hexc('#4a6aa8'); JACKET = hexc('#e8742a'); HAIRS = hexc('#2a1a12')
RED = hexc('#c62a2a'); INK = hexc('#1f3f9a')
DEBTS = [(0.8, '-$900'), (2.0, '-$2,400'), (3.2, '-$1,300'), (4.4, '-$4,000')]
SIT = dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))

# ---------------------------------------------------------------- props
def stone_r(t):
    if t < T_B:
        n = sum(1 for (ts, _) in DEBTS if t >= ts + 0.25)
        grow = 0.0
        for (ts, _) in DEBTS: grow += sstep(ts + 0.2, ts + 0.5, t)
        return (0.34 + 0.13 * grow) * U
    return 0.9 * U

STONE_PTS = [(math.cos(a) * (1 + 0.12 * math.sin(a * 3 + 1) + 0.06 * math.cos(a * 5)), math.sin(a) * (0.86 + 0.08 * math.cos(a * 4)))
             for a in [i / 18 * 6.283 for i in range(18)]]

def stone_center(sk, r):
    f = sk['f']; sh = sk['sh']
    return (sh[0] - f * (0.22 * U + r * 0.72), sh[1] + r * 0.3)

def stone(ctx, sk, r, crack=0.0, a=1.0):
    if r <= 1 or a <= 0: return
    cx, cy = stone_center(sk, r)
    ctx.save(); ctx.translate(cx, cy)
    ctx.new_path()
    for i, (x, y) in enumerate(STONE_PTS): (ctx.move_to if i == 0 else ctx.line_to)(x * r, y * r)
    ctx.close_path()
    setc(ctx, hexc('#7d808c'), a); ctx.fill_preserve(); ctx.set_line_width(max(2, r * 0.07)); setc(ctx, hexc('#4a4c56'), a); ctx.stroke()
    circle(ctx, -r * 0.3, -r * 0.35, r * 0.28, hexc('#9a9eaa'), 0.6 * a)
    circle(ctx, r * 0.35, r * 0.25, r * 0.12, hexc('#5e616c'), 0.6 * a)
    circle(ctx, -r * 0.1, r * 0.4, r * 0.08, hexc('#5e616c'), 0.6 * a)
    if crack > 0:
        pts = [(-0.05, -0.85), (0.1, -0.4), (-0.12, -0.05), (0.15, 0.3), (0.0, 0.8)]
        n = 1 + crack * (len(pts) - 1)
        seg = [pts[0]]
        for i in range(1, len(pts)):
            if i <= n: seg.append(pts[i])
            else:
                q = n - (i - 1); seg.append(lerp2(pts[i - 1], pts[i], q)); break
        line(ctx, [(x * r, y * r) for x, y in seg], max(2.5, r * 0.06), hexc('#ffe9a8'), a)
        if crack > 0.5:
            line(ctx, [(-0.12 * r, -0.05 * r), (-0.55 * r, 0.1 * r)], max(2, r * 0.05), hexc('#ffe9a8'), a * (crack - 0.5) * 2)
            line(ctx, [(0.1 * r, -0.4 * r), (0.5 * r, -0.55 * r)], max(2, r * 0.05), hexc('#ffe9a8'), a * (crack - 0.5) * 2)
        glow(ctx, 0, 0, r * 1.2, hexc('#fff0b0'), 0.25 * crack * a)
    ctx.restore()

rndf = random.Random(21)
FRAGS = [(rndf.uniform(-0.8, 0.8), rndf.uniform(-0.7, 0.7), rndf.uniform(0.14, 0.3), rndf.uniform(-90, 90), rndf.uniform(0.0, 0.25)) for _ in range(16)]

def crumble(ctx, c0, r, t):
    k = t - CRUMBLE
    if k < 0: return
    for (fx, fy, fs, vx, dl) in FRAGS:
        q = k - dl
        if q < 0:
            circle(ctx, c0[0] + fx * r, c0[1] + fy * r, fs * r, hexc('#7d808c')); continue
        x = c0[0] + fx * r + vx * q; y = c0[1] + fy * r + 30 * q + 520 * q * q
        y = min(y, FLOOR - 4)
        fade = 1 - sstep(0.5, 1.1, q)
        col = mixc(hexc('#7d808c'), hexc('#ffd27a'), sstep(0.2, 0.6, q))
        circle(ctx, x, y, fs * r * (1 - 0.4 * sstep(0.3, 1.0, q)), col, fade)
        if 0.3 < q < 1.2: star(ctx, x, y - 8, 7 * (1.2 - q), hexc('#fff3c4'), fade)

def notebook(ctx, x, y, a=1.0, opened=True, rot=0.0, s=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if opened:
        rect(ctx, -34, -6, 68, 8, RED, a)
        rect(ctx, -31, -9, 30, 5, hexc('#f6efdc'), a); rect(ctx, 1, -9, 30, 5, hexc('#f6efdc'), a)
    else:
        rrect(ctx, -18, -26, 36, 26, 3, RED, a); rect(ctx, -18, -26, 6, 26, hexc('#8e1b1b'), a)
    ctx.restore()

def rice_tin(ctx, x, lid=0.0, a=1.0):
    y = TABLE_Y
    rrect(ctx, x - 26, y - 54, 52, 54, 6, hexc('#d9a441'), a)
    rect(ctx, x - 26, y - 40, 52, 20, hexc('#b23a2a'), a)
    text_center(ctx, "RICE", x, y - 25, 14, hexc('#fff3d6'), a, shadow=False)
    ly = y - 58 - 22 * lid
    ctx.save(); ctx.translate(x - 30 * lid, ly); ctx.rotate(-0.5 * lid)
    rrect(ctx, -30, -2, 60, 9, 4, hexc('#c2902f'), a); ctx.restore()

def table(ctx):
    rect(ctx, TX0, TABLE_Y, TX1 - TX0, 12, hexc('#8a5a3a'))
    rect(ctx, TX0, TABLE_Y + 12, TX1 - TX0, 6, hexc('#6a4228'))
    rect(ctx, TX0 + 14, TABLE_Y + 18, 12, FLOOR - TABLE_Y - 18, hexc('#6a4228'))
    rect(ctx, TX1 - 26, TABLE_Y + 18, 12, FLOOR - TABLE_Y - 18, hexc('#6a4228'))

def chair(ctx, x):
    rect(ctx, x + 22, SEAT - 110, 10, FLOOR - SEAT + 110, hexc('#5a3a26'))
    rect(ctx, x - 42, SEAT + 6, 74, 10, hexc('#7a4e30'))
    rect(ctx, x - 40, SEAT + 16, 8, FLOOR - SEAT - 16, hexc('#5a3a26'))

def lamp(ctx, on=1.0, night=True):
    line(ctx, [(330, 860), (330, 1030)], 3, hexc('#2a2a30'))
    ctx.new_path(); ctx.move_to(298, 1060); ctx.line_to(312, 1030); ctx.line_to(348, 1030); ctx.line_to(362, 1060); ctx.close_path(); setc(ctx, hexc('#2f4a3a')); ctx.fill()
    if on > 0:
        circle(ctx, 330, 1062, 9, hexc('#fff0c0'), on)
        if night:
            ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
            gr = cairo.LinearGradient(0, 1060, 0, TABLE_Y); gr.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.22 * on); gr.add_color_stop_rgba(1, 1, 0.85, 0.5, 0.08 * on)
            ctx.new_path(); ctx.move_to(300, 1060); ctx.line_to(360, 1060); ctx.line_to(470, TABLE_Y); ctx.line_to(190, TABLE_Y); ctx.close_path(); ctx.set_source(gr); ctx.fill()
            ctx.restore()

def kitchen(ctx, t, night, year, door=0.0):
    if night:
        vgrad(ctx, -500, FLOOR, hexc('#1a1d2e'), hexc('#2a2c40'), -300, 1400)
    else:
        vgrad(ctx, -500, FLOOR, hexc('#f3d9a8'), hexc('#e8b878'), -300, 1400)
    # window
    rect(ctx, 548, 1000, 124, 130, hexc('#d8cdb8') if not night else hexc('#3a3a4a'))
    if night:
        vgrad(ctx, 1008, 1122, hexc('#0a1028'), hexc('#1a2448'), 556, 664)
        circle(ctx, 630, 1035, 13, hexc('#f4f0dc')); circle(ctx, 636, 1031, 11, hexc('#0d1430'))
        for (sx, sy) in [(570, 1030), (600, 1090), (650, 1100), (585, 1060)]: circle(ctx, sx, sy, 1.8, hexc('#ffffff'), 0.8)
    else:
        vgrad(ctx, 1008, 1122, hexc('#ffd59a'), hexc('#fff2cc'), 556, 664)
        circle(ctx, 625, 1045, 18, hexc('#fff8e0')); glow(ctx, 625, 1045, 110, hexc('#fff0c0'), 0.45)
    rect(ctx, 606, 1008, 6, 114, hexc('#d8cdb8') if not night else hexc('#3a3a4a'))
    # hallway door (right)
    rect(ctx, DOOR_X0 - 8, FLOOR - 250, DOOR_X1 - DOOR_X0 + 16, 250, hexc('#4a3a30') if night else hexc('#fff4de'))
    rect(ctx, DOOR_X0, FLOOR - 242, DOOR_X1 - DOOR_X0, 242, hexc('#0b0c14') if night else hexc('#f8e6c0'))
    dw = (DOOR_X1 - DOOR_X0) * (1 - 0.85 * door)
    rect(ctx, DOOR_X0, FLOOR - 242, dw, 242, hexc('#5a4030') if night else hexc('#8a5a3a'))
    if dw > 30: circle(ctx, DOOR_X0 + dw - 14, FLOOR - 120, 5, hexc('#d9b27a'))
    # floor
    vgrad(ctx, FLOOR, FLOOR + 700, hexc('#3a2a26') if night else hexc('#c98a5a'), hexc('#1e1614') if night else hexc('#8a5a3a'), -300, 1400)
    for i in range(16): rect(ctx, -300 + i * 110, FLOOR, 3, 700, hexc('#000000'), 0.15)

def page_panel(ctx, a, paid=0.0, stamp=0.0, cross=0.0):
    """screen-space close-up of the notebook page"""
    if a <= 0: return
    x0, y0, w, h = 170, 690, 740, 600
    ctx.save(); ctx.translate(540, 990); s = 0.92 + 0.08 * eout(a); ctx.scale(s, s); ctx.translate(-540, -990)
    rrect(ctx, x0 - 14, y0 - 14, w + 28, h + 28, 18, RED, 0.97 * a)
    rrect(ctx, x0, y0, w, h, 8, hexc('#fbf5e4'), a)
    for i in range(9): rect(ctx, x0 + 20, y0 + 70 + i * 60, w - 40, 2, hexc('#9fb8d8'), 0.6 * a)
    rect(ctx, x0 + 70, y0, 3, h, hexc('#e08a8a'), 0.7 * a)
    rows = [("RENT", "$900"), ("HOSPITAL BILL", "$2,400"), ("CAR REPAIR", "$1,300"), ("LOAN", "$4,000")]
    for i, (l, r) in enumerate(rows):
        y = y0 + 60 + i * 60
        ctx.select_font_face(FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(36)
        ctx.move_to(x0 + 90, y); setc(ctx, hexc('#3a3040'), a); ctx.show_text(l)
        ex = ctx.text_extents(r); ctx.move_to(x0 + w - 40 - ex[4], y); ctx.show_text(r)
        if cross > 0:
            cq = clamp(cross * 4 - i)
            if cq > 0: line(ctx, [(x0 + 84, y - 12), (lerp(x0 + 84, x0 + w - 30, cq), y - 14)], 5, INK, a)
    y = y0 + 60 + 4 * 60
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(42)
    ctx.move_to(x0 + 90, y + 4); setc(ctx, RED, a); ctx.show_text("STILL OWE:")
    ex = ctx.text_extents("$8,600"); ctx.move_to(x0 + w - 40 - ex[4], y + 4); ctx.show_text("$8,600")
    if paid > 0:
        line(ctx, [(x0 + 84, y - 10), (x0 + w - 30, y - 14)], 6, INK, a * paid)
        ctx.select_font_face(FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(54)
        msg = "PAID IN FULL."
        ex = ctx.text_extents(msg); ctx.move_to(x0 + w / 2 - ex[4] / 2, y + 100); setc(ctx, INK, a * paid); ctx.show_text(msg)
        ctx.set_font_size(38); msg = "Love, your son"
        ex = ctx.text_extents(msg); ctx.move_to(x0 + w / 2 - ex[4] / 2 - 20, y + 165); setc(ctx, INK, a * sstep(0.3, 1.0, paid)); ctx.show_text(msg)
        heart(ctx, x0 + w / 2 + ex[4] / 2 + 14, y + 158, 22, RED, a * sstep(0.5, 1.0, paid))
    if stamp > 0:
        sc = 1.6 - 0.6 * eout(stamp)
        ctx.save(); ctx.translate(x0 + w - 130, y0 + 535); ctx.rotate(-0.22); ctx.scale(sc * 0.8, sc * 0.8)
        ctx.new_path(); ctx.rectangle(-110, -48, 220, 96); ctx.set_line_width(9); setc(ctx, hexc('#d1342f'), 0.85 * a * min(1, stamp * 3)); ctx.stroke()
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(76)
        ex = ctx.text_extents("PAID"); ctx.move_to(-ex[2] / 2 - ex[0], 30); setc(ctx, hexc('#d1342f'), 0.85 * a * min(1, stamp * 3)); ctx.show_text("PAID")
        ctx.restore()
    ctx.restore()

def fig(x, g, u, f, coat, hair, **kw):
    d = dict(x=x, ground=g, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='up')
    d.update(kw); return d

# ---------------------------------------------------------------- night 2023
def mom_night(ctx, t, cache):
    r = stone_r(t)
    weight = (r / U - 0.34) / 0.52
    d = fig(MOMX, FLOOR, U, -1, MOMC, ('bun', HAIRM), skirt=True, skirt_len=0.3, mouth='flat', brow='sad',
            pose=dict(SIT, lean=0.18 + 0.22 * weight, head=0.25 + 0.1 * weight))
    d['hip'] = (MOMX, SEAT)
    writing = t < 5.2
    nbx = NB_X
    if writing:
        sc = math.sin(t * 13) * 5
        d['fa_t'] = (lambda sk: (nbx + 4 + sc, TABLE_Y - 8 + 2 * math.sin(t * 21)))
        d['ba_t'] = (lambda sk: (nbx - 20, TABLE_Y - 6))
    elif t < 6.4:   # closes it and drops it into the rice tin
        k = sstep(5.2, 5.9, t)
        d['pose']['lean'] += 0.2 * sstep(5.0, 5.5, t) * (1 - sstep(6.0, 6.4, t))
        d['fa_t'] = (lambda sk: lerp2((nbx, TABLE_Y - 10), (TIN_X + 4, TABLE_Y - 66), k))
        d['ba_t'] = (lambda sk: lerp2((nbx - 20, TABLE_Y - 6), (TIN_X - 20, TABLE_Y - 78), sstep(5.0, 5.4, t) * (1 - sstep(6.0, 6.3, t))))
    else:           # head in her hand
        d['ba_t'] = (lambda sk: (sk['head'][0] - 0.25 * U, sk['head'][1] + 0.55 * U))
        d['fa_t'] = (lambda sk: (nbx - 10, TABLE_Y - 6))
        d['pose']['head'] = 0.45; d['eyes_closed'] = True
    d['back'] = (lambda ctx_, sk: stone(ctx_, sk, r))
    sk = draw_figure(ctx, alive(d, t, 1))
    lid = sstep(5.0, 5.4, t) * (1 - sstep(6.0, 6.3, t))
    rice_tin(ctx, TIN_X, lid)
    if writing:
        notebook(ctx, nbx, TABLE_Y)
    elif t < 6.0:
        h = sk['hand_f']; notebook(ctx, h[0], h[1] + 20, opened=False)
    # the numbers she writes float up from the page
    for (ts, s_) in DEBTS:
        q = (t - ts) / 1.3
        if 0 <= q < 1:
            ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            atext(ctx, s_, 470, TABLE_Y - 120 - 70 * eout(q), 30, hexc('#ff5a5a'), math.sin(math.pi * q) * 1.0)
    cache['mom'] = sk
    return sk

def son_door(ctx, t):
    a = sstep(2.8, 3.4, t)
    d = fig(745, FLOOR, SU, -1, PJ, ('short', HAIRS), mouth='flat', brow='sad', alpha=a, pose=dict(STAND, lean=0.08, head=0.12))
    d['ba_t'] = (lambda sk: (DOOR_X0 + 6, sk['sh'][1] + 0.2 * SU))
    return draw_figure(ctx, alive(d, t, 4))

def scene_a(ctx, t, cache):
    kitchen(ctx, t, True, "2023")
    lamp(ctx, 1.0)
    table(ctx); chair(ctx, MOMX)
    bubbles = []
    ssk = son_door(ctx, t)
    mom_night(ctx, t, cache)
    if 5.7 < t < T_B - 0.15:
        bubbles.append((ssk['head'], ["Why is Mom", "always so tired?"], sstep(5.7, 5.9, t) * (1 - sstep(T_B - 0.35, T_B - 0.15, t)), True))
    return bubbles

def scene_b(ctx, t, cache):
    kitchen(ctx, t, True, "2023")
    lamp(ctx, 0.0)
    table(ctx); chair(ctx, MOMX)
    k = t - T_B
    sx = kf(k, [(0, 760), (0.9, 418)])
    d = fig(sx, FLOOR, SU, -1, PJ, ('short', HAIRS), mouth='flat', brow='flat', pose=walk_pose(t * 6, amp=0.5) if k < 0.9 else dict(STAND, head=0.25, lean=0.05))
    lid = sstep(1.0, 1.3, k)
    d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.55 * SU, sk['sh'][1] + 0.35 * SU))  # phone light
    if k > 0.95:
        d['fa_t'] = (lambda sk: lerp2((TIN_X - 20, TABLE_Y - 78), (sk['sh'][0] - 0.6 * SU, sk['sh'][1] + 0.4 * SU), sstep(1.3, 1.6, k)))
        d['brow'] = 'sad' if k > 1.7 else 'flat'; d['mouth'] = 'o' if k > 1.7 else 'flat'
    sk = draw_figure(ctx, alive(d, t, 4))
    rice_tin(ctx, TIN_X, lid)
    hb = sk['hand_b']
    rrect(ctx, hb[0] - 6, hb[1] - 10, 12, 20, 3, hexc('#20242e'))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.RadialGradient(hb[0] - 20, hb[1] - 10, 0, hb[0] - 20, hb[1] - 10, 130); gr.add_color_stop_rgba(0, 0.7, 0.85, 1, 0.35); gr.add_color_stop_rgba(1, 0.7, 0.85, 1, 0)
    ctx.set_source(gr); ctx.paint(); ctx.restore()
    if k > 1.3:
        h = sk['hand_f']; notebook(ctx, h[0], h[1] + 4, opened=k > 1.6, s=0.9)
    cache['son'] = sk
    return []

# ---------------------------------------------------------------- deliveries 2024 / 2025
def street(ctx, t, snow):
    vgrad(ctx, -500, FLOOR, hexc('#0d1226'), hexc('#1f2a48'), -600, 3000)
    rnd = random.Random(8)
    x = -600
    while x < 3000:
        w = rnd.uniform(110, 190); h = rnd.uniform(220, 420)
        rect(ctx, x, FLOOR - 40 - h, w - 8, h + 40, hexc('#141a30'))
        for wy in range(int(FLOOR - h - 10), int(FLOOR - 60), 46):
            for wx in range(int(x + 14), int(x + w - 30), 34):
                if rnd.random() < 0.45: rect(ctx, wx, wy, 16, 22, hexc('#ffd27a'), 0.55)
        if snow: rect(ctx, x - 4, FLOOR - 44 - h, w, 10, hexc('#e8eef6'), 0.9)
        x += w
    for lx in range(-400, 3000, 340):   # street lamps
        line(ctx, [(lx, FLOOR), (lx, FLOOR - 230), (lx + 30, FLOOR - 240)], 6, hexc('#2a3050'))
        circle(ctx, lx + 34, FLOOR - 236, 8, hexc('#fff0c0')); glow(ctx, lx + 34, FLOOR - 230, 110, hexc('#ffd88a'), 0.35)
    # road
    rect(ctx, -600, FLOOR, 3600, 400, hexc('#e6ebf2') if snow else hexc('#1a1e2c'))
    if not snow:
        for lx in range(-400, 3000, 340):
            ctx.new_path(); ctx.save(); ctx.translate(lx + 34, FLOOR + 30); ctx.scale(30, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffd88a'), 0.3); ctx.fill()
    for i in range(30): rect(ctx, -600 + i * 120, FLOOR + 70, 60, 6, hexc('#9aa0b0') if snow else hexc('#5a6070'), 0.7)

def weather(ctx, t, snow):
    rnd = random.Random(3 if snow else 5)
    for i in range(70 if snow else 90):
        x0 = rnd.uniform(0, FW); y0 = rnd.uniform(0, FH); sp = rnd.uniform(0.6, 1.2)
        if snow:
            y = (y0 + t * 140 * sp) % FH; x = (x0 + 30 * math.sin(t * 1.5 + i)) % FW
            circle(ctx, x, y, 3 + 3 * sp, hexc('#ffffff'), 0.75)
        else:
            y = (y0 + t * 1500 * sp) % FH; x = (x0 - t * 200 * sp) % FW
            line(ctx, [(x, y), (x - 8, y + 42)], 2.2, hexc('#a9c8ff'), 0.45)

def bike_x(t):
    t0 = T_C if t < T_C2 else T_C2
    t1 = T_C2 if t < T_C2 else T_D
    return lerp(260, 900, (t - t0) / (t1 - t0))

def rider(ctx, t, snow):
    bx = bike_x(t)
    g = FLOOR
    wr = 30
    wb, wf = (bx - 55, g - wr), (bx + 55, g - wr)
    ph = t * 9
    bb = (bx, g - 34)
    seat = (bx - 22, g - 100); bar = (bx + 44, g - 112)
    # wheels
    for w in (wb, wf):
        ctx.new_path(); ctx.arc(w[0], w[1], wr, 0, 6.3); ctx.set_line_width(6); setc(ctx, hexc('#101218')); ctx.stroke()
        for k in range(4):
            a = ph + k * math.pi / 4
            line(ctx, [(w[0] - math.cos(a) * wr, w[1] - math.sin(a) * wr), (w[0] + math.cos(a) * wr, w[1] + math.sin(a) * wr)], 1.4, hexc('#8a90a0'))
    # rack + delivery box
    line(ctx, [wb, (bx - 40, g - 86), (bx - 85, g - 86)], 4, hexc('#c0c4d0'))
    rrect(ctx, bx - 100, g - 140, 66, 54, 6, hexc('#2e9a6a'))
    rect(ctx, bx - 100, g - 124, 66, 8, hexc('#ffffff'), 0.85)
    # frame
    col = hexc('#d1342f')
    line(ctx, [wb, bb, (bx - 18, g - 92), wb], 5, col)
    line(ctx, [bb, (bx + 36, g - 98), wf], 5, col)
    line(ctx, [(bx - 18, g - 92), (bx + 36, g - 98)], 5, col)
    line(ctx, [(bx + 36, g - 98), bar], 4, hexc('#202430'))
    line(ctx, [(bar[0] - 4, bar[1]), (bar[0] + 12, bar[1] - 3)], 5, hexc('#202430'))
    rrect(ctx, seat[0] - 14, seat[1] - 4, 28, 8, 3, hexc('#202430'))
    circle(ctx, bb[0], bb[1], 8, hexc('#404656'))
    glow(ctx, bar[0] + 16, bar[1] + 6, 60, hexc('#fff6c8'), 0.5)
    # legs by IK to the pedals
    feet = []
    for k in (0, math.pi):
        feet.append((bb[0] + 18 * math.cos(ph + k), bb[1] + 18 * math.sin(ph + k)))
    hip = (seat[0], seat[1] - 6)
    pose = dict(lean=0.42, head=-0.3, bl=(0.9, 1.2), fl=(0.9, 1.2), ba=(0.6, 0.4), fa=(0.6, 0.4))
    for key, fp in zip(('bl', 'fl'), feet):
        l1 = SU * 0.95; l2 = SU * 0.95
        kn, ft = ik(hip, fp, l1, l2, 1, 0)
        th = math.atan2(kn[0] - hip[0], kn[1] - hip[1])
        sh_a = math.atan2(ft[0] - kn[0], ft[1] - kn[1])
        pose[key] = (th, th - sh_a)
    d = fig(bx, g, SU, 1, JACKET, ('short', HAIRS), pose=pose, mouth='flat', brow='flat', hip=hip, hat='beanie' if snow else None)
    d['fa_t'] = (lambda sk: bar); d['ba_t'] = (lambda sk: (bar[0] - 4, bar[1] + 2))
    sk = draw_figure(ctx, d)
    if not snow:   # hood-up rain drips
        sweat(ctx, sk, t, 0.7)
    # tips pop up: +$
    t0 = T_C if t < T_C2 else T_C2
    for j in range(4):
        q = (t - t0 - 0.4 - j * 0.75) / 0.9
        if 0 <= q < 1:
            atext(ctx, ["+$9", "+$12", "+$7", "+$10"][(j + (2 if snow else 0)) % 4], bx - 67, g - 160 - 60 * eout(q), 28, hexc('#7dff9a'), math.sin(math.pi * q))
    return sk

def scene_c(ctx, t, cache):
    snow = t >= T_C2
    street(ctx, t, snow)
    cache['son'] = rider(ctx, t, snow)
    return []

def saved(t):
    v = kf(t, [(T_C + 0.3, 0), (T_C2 - 0.1, 4100), (T_C2 + 0.2, 4100), (T_D - 0.4, 8600)])
    return int(round(v / 50.0)) * 50

# ---------------------------------------------------------------- Mother's Day 2026
def scene_d(ctx, t, cache):
    door = sstep(SON_IN - 0.4, SON_IN, t)
    kitchen(ctx, t, False, "2026", door)
    lamp(ctx, 0.0, night=False)
    table(ctx); chair(ctx, MOMX)
    bubbles = []
    k = t - T_D
    crk = sstep(CRACK, CRUMBLE, t)
    r = 0.9 * U
    relief = sstep(CRUMBLE, CRUMBLE + 0.8, t)
    rise = sstep(RISE0, RISE1, t)
    # son enters with flowers
    sx = kf(t, [(SON_IN, 750), (RISE1, 640), (HUG, 645), (HUG + 0.5, 630)])
    sd = fig(sx, FLOOR, SU, -1, JACKET, ('short', HAIRS), mouth='smile', brow='up',
             pose=walk_pose(t * 6, amp=0.5) if SON_IN < t < RISE1 - 0.05 else dict(STAND, head=0.05))
    sd['alpha'] = sstep(SON_IN - 0.2, SON_IN + 0.1, t)
    # mom
    std = dict(STAND, lean=0.03, head=-0.05)
    seat_pose = dict(SIT, lean=lerp(0.4, 0.05, relief), head=lerp(0.35, -0.1, relief))
    md = fig(MOMX, FLOOR, U, -1 if t < RISE0 else 1, MOMC, ('bun', HAIRM), skirt=True, skirt_len=0.3, mouth='flat', brow='sad')
    if t < RISE0:
        md['pose'] = seat_pose; md['hip'] = (MOMX, SEAT)
    else:
        mx = kf(t, [(RISE0, MOMX), (RISE1, 520), (HUG, 524), (HUG + 0.5, 532)])
        md['x'] = mx
        md['pose'] = lerp_pose(dict(SIT, lean=0.05, head=-0.1), std, rise)
        stand_hip = skeleton(dict(md, pose=std, hip=None))['hip']
        md['hip'] = lerp2((MOMX + 8, SEAT), stand_hip, rise)
    nb_held = None
    if k < 0.3:
        md['fa_t'] = (lambda sk: (NB_X - 4, TABLE_Y - 8))
    elif k < 1.5:   # takes the notebook out of the tin
        q1 = sstep(0.3, 0.8, k); q2 = sstep(0.9, 1.4, k)
        md['fa_t'] = (lambda sk: lerp2(lerp2((NB_X - 4, TABLE_Y - 8), (TIN_X + 4, TABLE_Y - 66), q1), (NB_X, TABLE_Y - 10), q2))
        md['ba_t'] = (lambda sk: (TIN_X - 20, TABLE_Y - 78))
        if k > 0.8: nb_held = True
    elif t < RISE0:
        md['fa_t'] = (lambda sk: (NB_X + 4, TABLE_Y - 8)); md['ba_t'] = (lambda sk: (NB_X - 22, TABLE_Y - 6))
    if t > PAGE0 + 1.2: md['brow'] = 'up'; md['mouth'] = 'o'
    if t > CRUMBLE: md['mouth'] = 'o' if t < HUG else 'smile'
    if RISE0 <= t < HUG:
        md['fa_t'] = (lambda sk: (sk['head'][0] + 0.25 * U, sk['head'][1] + 0.45 * U))   # hand over her mouth
    if t >= HUG:
        h = sstep(HUG, HUG + 0.6, t)
        md['pose'] = dict(STAND, lean=0.12 * h + 0.03, head=0.15 * h)
        sd['pose'] = dict(STAND, lean=0.16 * h, head=-0.25 * h)
        md['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.6 * U, sx - 6, h), sk['sh'][1] + 0.2 * U))
        md['ba_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.3 * U, sx - 14, h), sk['sh'][1] + 0.35 * U))
        md['eyes_closed'] = h > 0.7
        sd['blush'] = 0.4
    # son arms: flowers forward while walking, then hug
    if t < HUG:
        sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.55 * SU, sk['sh'][1] + 0.35 * SU))
    else:
        h = sstep(HUG, HUG + 0.6, t)
        sd['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.6 * SU, 540, h), sk['sh'][1] + 0.3 * SU))
        sd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.45 * SU, sk['sh'][1] + 1.0 * SU))
    rid = random.Random(1)
    if t < CRUMBLE + 0.02:
        md['back'] = (lambda ctx_, sk: stone(ctx_, sk, r, crk))
    msk0 = skeleton(md)
    if t >= HUG:   # bouquet held behind his back during the hug
        bsk = skeleton(sd); flowers(ctx, bsk['sh'][0] + 0.5 * SU, bsk['sh'][1] + 1.05 * SU)
    if t >= SON_IN - 0.2:
        ssk = draw_figure(ctx, alive(sd, t, 4))
        cache['son'] = ssk
        if t < HUG:
            h = ssk['hand_f']; flowers(ctx, h[0], h[1])
    msk = draw_figure(ctx, alive(md, t, 1))
    rice_tin(ctx, TIN_X, sstep(0.2, 0.5, k) * (1 - sstep(1.0, 1.3, k)))
    if nb_held:
        hf = msk['hand_f']; notebook(ctx, hf[0], hf[1] + 20, opened=False)
    elif k >= 1.5:
        notebook(ctx, NB_X, TABLE_Y)
    if t >= CRUMBLE:
        c0 = stone_center(skeleton(dict(md, pose=seat_pose, hip=(MOMX, SEAT), x=MOMX, f=-1)), r)
        crumble(ctx, c0, r, t)
    if CRUMBLE + 0.4 < t < HUG + 3.5:
        tear_drops(ctx, msk, t - CRUMBLE - 0.4, rate=1.2)
    if t > HUG + 0.4:
        for kk in range(7):
            ph = ((t - HUG) * 0.35 + kk / 7) % 1
            heart(ctx, 580 + 60 * math.sin(kk * 2.1 + ph * 3), FLOOR - 200 - ph * 180, 12, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(HUG + 0.4, HUG + 1.0, t))
    if SON_IN + 0.3 < t < HUG - 0.05 and 'son' in cache:
        bubbles.append((cache['son']['head'], ["Happy Mother's Day,", "Mom."], sstep(SON_IN + 0.3, SON_IN + 0.45, t) * (1 - sstep(HUG - 0.25, HUG - 0.05, t)), False))
    cache['mom'] = msk
    return bubbles

def flowers(ctx, x, y):
    line(ctx, [(x, y), (x - 6, y - 40)], 4, hexc('#3f8a3a'))
    line(ctx, [(x, y), (x + 8, y - 36)], 4, hexc('#3f8a3a'))
    line(ctx, [(x, y), (x - 16, y - 30)], 4, hexc('#3f8a3a'))
    for (dx, dy, c) in [(-6, -44, '#ff6b8b'), (9, -40, '#ffd84a'), (-17, -33, '#ff8fb0'), (2, -52, '#ffffff')]:
        circle(ctx, x + dx, y + dy, 8, hexc(c)); circle(ctx, x + dx, y + dy, 3, hexc('#e8a020'))
    ctx.new_path(); ctx.move_to(x - 10, y - 14); ctx.line_to(x + 10, y - 14); ctx.line_to(x + 4, y + 6); ctx.line_to(x - 4, y + 6); ctx.close_path(); setc(ctx, hexc('#f2e6c8')); ctx.fill()

# ---------------------------------------------------------------- camera + frame
def cam_keys(t):
    if t < T_B:
        return [(0, 1.95, 520, 1222), (T_B, 2.05, 515, 1222)]
    if t < T_C:
        return [(T_B, 1.95, 560, 1222), (T_B + 0.9, 2.1, 470, 1218), (T_C, 2.2, 460, 1216)]
    if t < T_D:
        bx = bike_x(t)
        return [(t, 1.75, bx + 20, 1250)]
    return [(T_D, 1.95, 500, 1222), (PAGE0, 2.05, 480, 1220), (CRACK, 2.05, 480, 1220), (SON_IN, 1.9, 560, 1222),
            (HUG, 2.25, 585, 1235), (THESIS_T, 2.2, 588, 1238), (30, 2.0, 588, 1240)]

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
    if t < T_B: bubbles = scene_a(ctx, t, cache)
    elif t < T_C: bubbles = scene_b(ctx, t, cache)
    elif t < T_D: bubbles = scene_c(ctx, t, cache)
    else: bubbles = scene_d(ctx, t, cache)
    ctx.restore()
    if T_C <= t < T_D: weather(ctx, t, t >= T_C2)
    if T_B <= t < T_C:   # darker: everyone asleep
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.03, 0.08, 0.25); ctx.fill()
    if T_D <= t:
        warmglow(ctx, 600, 1150, 700, 0.06 + 0.1 * sstep(CRUMBLE, CRUMBLE + 1, t))
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    # page close-ups
    pa = sstep(T_B + 1.6, T_B + 1.9, t) * (1 - sstep(T_C - 0.3, T_C - 0.05, t))
    if pa > 0: page_panel(ctx, pa)
    pd = sstep(PAGE0, PAGE0 + 0.3, t) * (1 - sstep(PAGE1, PAGE1 + 0.3, t))
    if pd > 0: page_panel(ctx, pd, paid=sstep(PAGE0 + 0.4, PAGE0 + 1.0, t), stamp=sstep(STAMP, STAMP + 0.25, t), cross=sstep(PAGE0 + 0.2, PAGE0 + 0.6, t))
    th = sstep(THESIS_T - 0.4, THESIS_T + 0.4, t); BH = 660 + 140 * th
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72 + 0.18 * th); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    gr = cairo.LinearGradient(0, 1500, 0, FH); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0.6)
    ctx.new_path(); ctx.rectangle(0, 1500, FW, FH - 1500); ctx.set_source(gr); ctx.fill()
    # captions (top band only)
    captions(ctx, t, "EVERY NIGHT, MOM WROTE...", "...THEN HID IT IN THE RICE TIN.", 0.0, 1.3, T_B - 0.6)
    captions(ctx, t, "ONE NIGHT, HE OPENED IT.", "HE WAS 16.", T_B + 0.1, T_B + 0.9, T_C - 0.5, col2='#ff8a7a')
    captions(ctx, t, "SO HE WORKED AFTER SCHOOL.", "AND TOLD NO ONE.", T_C + 0.1, T_C + 0.9, T_D - 0.6)
    if T_C + 0.3 < t < T_D:
        la = sstep(T_C + 0.3, T_C + 0.6, t) * (1 - sstep(T_D - 0.5, T_D - 0.1, t))
        label(ctx, "%s  ·  SAVED FOR MOM: $%s" % ("2024" if t < T_C2 else "2025", format(saved(t), ',')), FW / 2, 548, 40, '#ffffff', la, bg='#2e9a6a')
    if t < T_C:
        label(ctx, "2023", FW / 2, 548, 40, '#ffffff', sstep(0.0, 0.3, t) * (1 - sstep(T_C - 0.4, T_C - 0.1, t)), bg='#6a2a2a')
    a1 = sstep(T_D + 0.1, T_D + 0.5, t) * (1 - sstep(CRACK, CRACK + 0.4, t))
    atext(ctx, "MOTHER'S DAY, 2026.", FW / 2, 330, 64, hexc('#ffffff'), a1)
    a2 = sstep(T_D + 0.9, T_D + 1.3, t) * (1 - sstep(PAGE0 + 0.2, PAGE0 + 0.4, t))
    atext(ctx, "SHE OPENED IT TO ADD ONE MORE...", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(PAGE0 + 0.4, PAGE0 + 0.8, t) * (1 - sstep(CRACK, CRACK + 0.4, t))
    atext(ctx, "THE LAST LINE WASN'T HERS.", FW / 2, 420, 64, hexc('#ffd27a'), a3)
    captions(ctx, t, "SHE CARRIED IT FOR YEARS.", "HE CARRIED IT FOR HER.", CRACK + 0.5, CRUMBLE + 0.9, THESIS_T - 0.7)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "YOU CARRIED ME.", "LET ME CARRY", "THIS ONE.", "Call the one who carried you.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
