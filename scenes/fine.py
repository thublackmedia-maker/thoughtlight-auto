from kit import *

# SHE SAID "I'M FINE" – a daughter texts her dad "I'm fine :)" while a storm cloud rains on her.
# Dad reads one line, sees the storm anyway, and drives all night. At dawn he knocks with two coffees;
# her cloud rains itself out and clears.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'fn', 15.0)
FLOOR = 1300
U = 58
DAUC = hexc('#d9677a'); DADC = hexc('#4a6a8a')
SETS = [(0.0, 8.6), (8.6, 12.8), (12.8, 20.0), (20.0, 30.2)]
TR = 0.3
S_STOP, S_END = 2480.0, 4400.0
SKEYS = [(12.8, 0.0), (15.8, S_STOP), (17.4, S_STOP), (20.2, S_END)]
CARX = 540

def camk(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(keys, keys[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return keys[-1][1:]

def push(ctx, z, cx, cy):
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    return lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)

def storm(ctx, x, y, s, t, a=1.0, rain=1.0, fall=150, seed=0):
    if a <= 0.01: return
    rnd = random.Random(seed)
    n = int(26 * rain) + 4
    for i in range(n):
        rx = x + rnd.uniform(-0.95, 0.95) * s; ph = (t * 1.9 + rnd.random()) % 1
        yy = y + 0.45 * s + ph * fall
        line(ctx, [(rx, yy), (rx - 3, yy + 16)], 3, hexc('#9fc4ff'), a * 0.85 * min(1, rain + 0.2) * (1 - ph * 0.6))
    ctx.new_path(); cloud(ctx, x, y + 6, s, a, hexc('#3a3f52'))
    ctx.new_path(); cloud(ctx, x, y, s, a, hexc('#6a7086'))
    ctx.new_path(); cloud(ctx, x - 0.1 * s, y - 0.12 * s, s * 0.7, a * 0.6, hexc('#8a90a6'))

def lightning(ctx, x, y, a):
    if a <= 0: return
    pts = [(x, y), (x - 14, y + 36), (x + 6, y + 40), (x - 10, y + 82)]
    line(ctx, pts, 6, hexc('#fff3a0'), a); glow(ctx, x - 4, y + 40, 70, hexc('#fff3a0'), 0.4 * a)

def msg(ctx, X, Y, s, mine, a=1.0, sc=1.0, smiley=False, sub=None, cut=None):
    if a <= 0: return
    ctx.save(); ctx.translate(X, Y); ctx.scale(sc, sc)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
    shown = s if cut is None else s[:cut]
    ex = ctx.text_extents(s if cut is None else s); w = ex[4] + 56 + (54 if smiley else 0); h = 76
    bg = hexc('#3d86f0') if mine else hexc('#eceef4'); fg = hexc('#ffffff') if mine else hexc('#1b2133')
    rrect(ctx, -w / 2, -h / 2, w, h, 30, bg, a)
    tx = w / 2 - 30 if mine else -w / 2 + 30
    ctx.new_path(); ctx.move_to(tx - 14 * (1 if mine else -1), h / 2 - 8); ctx.line_to(tx + 14 * (1 if mine else -1), h / 2 + 14); ctx.line_to(tx, h / 2 - 20); ctx.close_path(); setc(ctx, bg, a); ctx.fill()
    ctx.move_to(-w / 2 + 28, 14); ctx.text_path(shown); setc(ctx, fg, a); ctx.fill()
    if smiley:
        sx = w / 2 - 50
        circle(ctx, sx, 0, 20, hexc('#ffd23f'), a)
        circle(ctx, sx - 7, -5, 3, hexc('#3a2a10'), a); circle(ctx, sx + 7, -5, 3, hexc('#3a2a10'), a)
        ctx.new_path(); ctx.arc(sx, 2, 10, 0.3, math.pi - 0.3); ctx.set_line_width(3); setc(ctx, hexc('#3a2a10'), a); ctx.stroke()
    if sub:
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(26)
        e2 = ctx.text_extents(sub[0]); ctx.move_to(w / 2 - e2[4], h / 2 + 40 if mine else h / 2 + 40)
        if not mine: ctx.move_to(-w / 2, h / 2 + 40)
        ctx.text_path(sub[0]); setc(ctx, hexc('#dfe4f2'), a * sub[1]); ctx.fill()
    ctx.restore()

def phone(ctx, h, a=1.0, lit=1.0):
    rrect(ctx, h[0] - 9, h[1] - 26, 18, 30, 4, hexc('#14161f'), a)
    if lit > 0:
        rrect(ctx, h[0] - 6, h[1] - 23, 12, 24, 2, hexc('#cfe9ff'), a * lit); glow(ctx, h[0], h[1] - 12, 60, hexc('#9fd3ff'), 0.45 * lit * a)

def daughter(**kw):
    d = dict(u=U, f=1, coat=DAUC, skirt=False, buttons=(0, 0), hair=('pony', BROWN), mouth='flat', brow='sad', pose=dict(STAND))
    d.update(kw); return d

def dad(**kw):
    d = dict(u=U, f=1, coat=DADC, skirt=False, buttons=(0, 0), hair=('short', GREY), glasses=True, mouth='flat', brow='flat', pose=dict(STAND))
    d.update(kw); return d

# ---------------------------------------------------------------- SET A: her apartment, night
def set_a(ctx, t, cache):
    z, cx, cy = camk([(0, 1.35, 450, 1090), (8.6, 1.55, 420, 1080)], t)
    M = push(ctx, z, cx, cy)
    vgrad(ctx, 300, FLOOR, hexc('#2e3a6e'), hexc('#3a4784'), -300, 1400)
    # window with rain + city
    wx, wy, ww, wh = 600, 640, 380, 360
    rect(ctx, wx, wy, ww, wh, hexc('#0d1434'))
    rnd = random.Random(3)
    for i in range(15):
        bx = wx + i * 26; bh = rnd.uniform(80, 260)
        rect(ctx, bx, wy + wh - bh, 22, bh, hexc('#1b2452'))
        for j in range(int(bh // 26)):
            if rnd.random() < 0.4: rect(ctx, bx + 6, wy + wh - bh + 8 + j * 26, 6, 9, hexc('#ffd98a'), 0.7)
    flash = sstep(6.1, 6.15, t) * (1 - sstep(6.15, 6.5, t))
    if flash > 0: rect(ctx, wx, wy, ww, wh, hexc('#dfe6ff'), 0.5 * flash)
    for i in range(34):
        rx = wx + rnd.uniform(0, ww); ph = (t * 1.4 + rnd.random()) % 1
        line(ctx, [(rx, wy + ph * wh), (rx - 4, wy + ph * wh + 30)], 2, hexc('#9fb6e6'), 0.5)
    rect(ctx, wx - 12, wy - 12, ww + 24, 14, hexc('#55608e')); rect(ctx, wx - 12, wy + wh, ww + 24, 16, hexc('#55608e'))
    rect(ctx, wx + ww / 2 - 5, wy, 10, wh, hexc('#55608e'))
    # couch behind her
    rrect(ctx, 90, FLOOR - 250, 470, 150, 30, hexc('#5b4a7a')); rrect(ctx, 90, FLOOR - 130, 470, 110, 20, hexc('#6c5a8c'))
    rrect(ctx, 70, FLOOR - 170, 60, 150, 20, hexc('#4c3d68')); rrect(ctx, 520, FLOOR - 170, 60, 150, 20, hexc('#4c3d68'))
    # floor
    rect(ctx, -300, FLOOR, 1700, 8, hexc('#5a4a6a')); vgrad(ctx, FLOOR + 8, 2400, hexc('#3a2f4a'), hexc('#191424'), -300, 1400)
    # cardboard box with desk things + crumpled paper
    rrect(ctx, 700, FLOOR - 96, 150, 96, 6, hexc('#b08a5a')); rect(ctx, 700, FLOOR - 96, 150, 14, hexc('#8f6c42'))
    for k, (dx, hh) in enumerate([(30, 60), (44, 74), (58, 52)]):
        line(ctx, [(720 + dx, FLOOR - 96), (712 + dx + k * 6, FLOOR - 96 - hh)], 5, hexc('#4fa35a'))
        circle(ctx, 712 + dx + k * 6, FLOOR - 96 - hh, 12, hexc('#5cbf68'))
    rect(ctx, 790, FLOOR - 150, 40, 56, hexc('#2a2f40')); rect(ctx, 796, FLOOR - 144, 28, 44, hexc('#8aa0c8'))
    for (px, py) in [(900, FLOOR - 10), (640, FLOOR - 8)]:
        circle(ctx, px, py, 14, hexc('#e8e2d6')); line(ctx, [(px - 8, py - 4), (px + 6, py + 3)], 2, hexc('#b8b0a0'))
    # her, sitting on the floor against the couch
    typing = 2.6 < t < 4.6
    th = 3 * math.sin(t * 26) if typing else 0
    d = daughter(x=0, ground=0, pose=dict(lean=-0.12, head=0.35, bl=(2.25, 2.15), fl=(2.12, 2.0), ba=(0.5, 0.6), fa=(0.7, 0.9)))
    d['hip'] = (330, FLOOR - 22)
    d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * U + th, sk['sh'][1] + 0.12 * U))
    d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.72 * U, sk['sh'][1] + 0.22 * U))
    if t > 5.4: d['pose'] = dict(d['pose'], head=0.55); d['mouth'] = 'sad'
    sk = draw_figure(ctx, alive(d, t, 1.1))
    h = sk['hand_f']; phone(ctx, h)
    if t > 5.6: tear_drops(ctx, sk, t - 5.6, rate=1.0)
    hx, hy = sk['head']
    storm(ctx, hx - 6, hy - 120, 66, t, rain=0.6 + 0.4 * sstep(5.2, 6.2, t), fall=95, seed=2)
    lightning(ctx, hx + 6, hy - 92, flash)
    ctx.restore()
    # chat on screen (screen coords)
    PX, PY = M(h[0], h[1])
    a_in = sstep(0.7, 0.95, t)
    msg(ctx, 600, 820, "How are you, kiddo?", False, a_in, sc=1.0, sub=("Dad", 1.0))
    if t > 2.5:
        full = "I'm fine"
        n = int(clamp((t - 2.6) / 1.6) * len(full) + 0.999)
        msg(ctx, 640, 960, full, True, sstep(2.5, 2.7, t), smiley=t > 4.4, cut=max(1, n), sub=("Sent", sstep(4.9, 5.1, t)))
    cache['A'] = (PX, PY)

# ---------------------------------------------------------------- SET B: dad's living room
STAND_HIP = None
def stand_hip_y():
    global STAND_HIP
    if STAND_HIP is None:
        STAND_HIP = skeleton(dict(x=0, ground=FLOOR, u=U, f=1, pose=dict(STAND)))['hip'][1]
    return STAND_HIP
SIT = dict(lean=0.05, head=0.25, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
SEAT = FLOOR - 66

def set_b(ctx, t, cache):
    z, cx, cy = camk([(8.6, 1.4, 430, 1080), (10.8, 1.5, 430, 1070), (12.2, 1.15, 620, 1080), (12.8, 1.05, 660, 1080)], t)
    M = push(ctx, z, cx, cy)
    vgrad(ctx, 300, FLOOR, hexc('#6a4a46'), hexc('#7a5650'), -300, 1500)
    for k in range(14): rect(ctx, -300 + k * 120, 300, 4, FLOOR - 300, hexc('#5e403c'), 0.5)
    # lamp
    rect(ctx, 168, FLOOR - 260, 8, 260, hexc('#3a2a22'))
    ctx.new_path(); ctx.move_to(130, FLOOR - 250); ctx.line_to(214, FLOOR - 250); ctx.line_to(196, FLOOR - 320); ctx.line_to(148, FLOOR - 320); ctx.close_path(); setc(ctx, hexc('#f2d79a')); ctx.fill()
    warmglow(ctx, 172, FLOOR - 270, 360, 0.22)
    # framed photo: dad + little girl
    PXO = -250
    rect(ctx, 470 + PXO, 760, 170, 140, hexc('#d9b77a')); rect(ctx, 482 + PXO, 772, 146, 116, hexc('#bfe0f5'))
    rect(ctx, 482 + PXO, 860, 146, 28, hexc('#7cc27a'))
    for (px, r_, hh) in [(530 + PXO, 13, 70), (585 + PXO, 9, 42)]:
        line(ctx, [(px, 880), (px, 880 - hh)], 5, BODY); circle(ctx, px, 880 - hh - r_, r_, HEAD)
    line(ctx, [(536 + PXO, 840), (580 + PXO, 852)], 4, BODY)
    # side table + digital clock
    rrect(ctx, 690, 880, 110, 56, 8, hexc('#1a1a22'))
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(30)
    ctx.move_to(703, 920); ctx.text_path("11:40"); setc(ctx, hexc('#ff5a4a')); ctx.fill()
    # door (right) + key hook
    dop = sstep(12.15, 12.45, t)
    rect(ctx, 880, FLOOR - 310, 150, 310, hexc('#0b0f24'))
    for i in range(12):
        circle(ctx, 900 + (i * 37) % 120, FLOOR - 290 + (i * 53) % 200, 2, hexc('#ffffff'), 0.7 * dop)
    rect(ctx, 880, FLOOR - 310, 150 * (1 - 0.85 * dop), 310, hexc('#5a3a26'))
    if dop < 0.5: circle(ctx, 900, FLOOR - 150, 7, hexc('#d9a441'))
    rect(ctx, 870, FLOOR - 320, 170, 12, hexc('#4a2e1e'))
    rect(ctx, 780, FLOOR - 230, 50, 10, hexc('#3a2a22'))
    keys_taken = t > 11.95
    if not keys_taken:
        line(ctx, [(800, FLOOR - 220), (800, FLOOR - 196)], 3, hexc('#c9c2a8')); circle(ctx, 800, FLOOR - 190, 8, hexc('#d9a441'))
    # floor + rug
    rect(ctx, -300, FLOOR, 1700, 8, hexc('#4a3226')); vgrad(ctx, FLOOR + 8, 2400, hexc('#5a3e2c'), hexc('#20140c'), -300, 1500)
    ctx.new_path(); ctx.save(); ctx.translate(430, FLOOR + 30); ctx.scale(300, 26); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8a3b3b'), 0.8); ctx.fill()
    # armchair
    rrect(ctx, 290, FLOOR - 250, 80, 230, 26, hexc('#3f5f4f'))
    rrect(ctx, 300, SEAT - 8, 190, 60, 18, hexc('#4b7060')); rect(ctx, 310, SEAT + 40, 12, 26, hexc('#2a1a12')); rect(ctx, 470, SEAT + 40, 12, 26, hexc('#2a1a12'))
    # dad
    k_up = sstep(10.9, 11.4, t)
    if t < 11.4:
        sh_y = lerp(SEAT, stand_hip_y(), k_up)
        pose = lerp_pose(SIT, dict(STAND, lean=0.1), k_up)
        d = dad(x=0, ground=0, pose=pose); d['hip'] = (lerp(390, 420, k_up), sh_y)
        if t < 10.9:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * U, sk['sh'][1] + 0.3 * U)); d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.62 * U, sk['sh'][1] + 0.4 * U))
        if t > 9.4: d['brow'] = 'sad'
        if t > 9.9: d['pose'] = dict(d['pose'], head=lerp(0.25, -0.1, sstep(9.9, 10.3, t)))
        if t > 10.6: d['brow'] = 'up'; d['mouth'] = 'flat'
    else:
        x = kf(t, [(11.4, 420), (12.7, 980)])
        d = dad(x=x, ground=FLOOR, pose=walk_pose(t * 6, amp=0.8, lean=0.14), brow='up', alpha=1 - sstep(910, 980, x))
    sk = draw_figure(ctx, alive(d, t, 0.4))
    h = sk['hand_f']
    if t < 10.9: phone(ctx, h)
    if keys_taken and t < 12.8:
        hb = sk['hand_b']; line(ctx, [hb, (hb[0] + 2, hb[1] + 20)], 3, hexc('#c9c2a8'), d.get('alpha', 1)); circle(ctx, hb[0] + 2, hb[1] + 26, 7, hexc('#d9a441'), d.get('alpha', 1))
    head = sk['head']
    ctx.restore()
    # incoming text near his phone
    PX, PY = M(*h) if t < 10.9 else (0, 0)
    a_m = sstep(8.85, 9.05, t) * (1 - sstep(10.7, 10.9, t))
    msg(ctx, 360, 860, "I'm fine", False, a_m, smiley=True)
    # thought: he sees the storm anyway
    ta = sstep(9.9, 10.1, t) * (1 - sstep(10.95, 11.15, t))
    if ta > 0:
        HX, HY = M(*head)
        bx, by = HX + 210, HY - 250
        for kk, rr in enumerate([12, 20]):
            circle(ctx, lerp(HX + 40, bx - 60, (kk + 1) / 3), lerp(HY - 60, by + 70, (kk + 1) / 3), rr, hexc('#ffffff'), ta)
        ctx.new_path(); ctx.save(); ctx.translate(bx, by); ctx.scale(170, 120); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff'), ta * 0.97); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, hexc('#1b2133'), ta); ctx.stroke()
        # tiny her under a tiny storm
        circle(ctx, bx, by + 40, 22, HEAD, ta); circle(ctx, bx - 20, by + 36, 9, BROWN, ta)
        line(ctx, [(bx, by + 62), (bx, by + 96)], 8, DAUC, ta)
        ctx.save(); ctx.new_path(); ctx.rectangle(bx - 170, by - 120, 340, 230); ctx.clip()
        storm(ctx, bx, by - 30, 44, t, a=ta, rain=0.9, fall=50, seed=7)
        ctx.restore()

# ---------------------------------------------------------------- SET C: the night drive
def car(ctx, x, g, t, ds, dad_in, dawn):
    bob = 1.5 * math.sin(t * 13) if ds > 0.5 else 0
    y = g - 30 + bob
    # headlight beam
    gr = cairo.LinearGradient(x + 170, 0, x + 600, 0); gr.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35 * (1 - 0.6 * dawn)); gr.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
    ctx.new_path(); ctx.move_to(x + 165, y - 52); ctx.line_to(x + 620, y - 110); ctx.line_to(x + 620, y + 40); ctx.line_to(x + 165, y - 36); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 120, y - 92); ctx.curve_to(x - 80, y - 160, x + 50, y - 160, x + 80, y - 92); ctx.close_path(); setc(ctx, hexc('#9e3a34')); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 100, y - 96); ctx.curve_to(x - 70, y - 146, x + 40, y - 146, x + 64, y - 96); ctx.close_path(); setc(ctx, hexc('#1a2440')); ctx.fill()
    if dad_in > 0:
        ctx.save(); ctx.new_path(); ctx.move_to(x - 100, y - 96); ctx.curve_to(x - 70, y - 146, x + 40, y - 146, x + 64, y - 96); ctx.close_path(); ctx.clip()
        circle(ctx, x + 10, y - 112, 20, HEAD, dad_in); circle(ctx, x - 2, y - 122, 14, GREY, dad_in)
        ctx.new_path(); ctx.arc(x + 20, y - 114, 5, 0, 6.3); ctx.set_line_width(2); setc(ctx, hexc('#2a2a2a'), dad_in); ctx.stroke()
        ctx.restore()
    line(ctx, [(x - 20, y - 146), (x - 20, y - 96)], 6, hexc('#9e3a34'))
    rrect(ctx, x - 170, y - 96, 340, 70, 24, hexc('#b8433a'))
    rect(ctx, x - 150, y - 66, 300, 4, hexc('#8a2f28'))
    circle(ctx, x + 160, y - 62, 9, hexc('#fff4c8')); circle(ctx, x - 164, y - 62, 7, hexc('#ff4a3a'))
    for wx_ in (x - 100, x + 100):
        circle(ctx, wx_, g - 24, 26, hexc('#15161c')); circle(ctx, wx_, g - 24, 12, hexc('#9aa0ac'))
        a = -t * ds * 0.06
        line(ctx, [(wx_ + 12 * math.cos(a), g - 24 + 12 * math.sin(a)), (wx_ - 12 * math.cos(a), g - 24 - 12 * math.sin(a))], 3, hexc('#555a66'))

def set_c(ctx, t, cache):
    s = kf(t, SKEYS); ds = abs(kf(t + 0.05, SKEYS) - kf(t - 0.05, SKEYS)) * 10
    dawn = sstep(18.2, 20.2, t)
    M = push(ctx, 1.2, 540, 1150)
    top = mixc(hexc('#0e1638'), hexc('#4a5aa0'), dawn); bot = mixc(hexc('#24306a'), hexc('#f2a36b'), dawn)
    vgrad(ctx, 300, FLOOR - 20, top, bot, -300, 1400)
    rnd = random.Random(9)
    for i in range(40):
        circle(ctx, rnd.uniform(-100, 1180), rnd.uniform(620, 1050), rnd.uniform(1.5, 3), hexc('#ffffff'), (0.5 + 0.4 * math.sin(t * 3 + i)) * (1 - dawn))
    circle(ctx, 860, 760, 40, hexc('#eef1ff'), 0.9 * (1 - dawn)); glow(ctx, 860, 760, 140, hexc('#cfd8ff'), 0.25 * (1 - dawn))
    if dawn > 0: glow(ctx, 900, FLOOR - 30, 420 * dawn, hexc('#ffd27a'), 0.5 * dawn)
    # far hills, treeline (parallax)
    for (amp, base, col, par, fq) in [(50, FLOOR - 170, '#1b2450', 0.12, 0.006), (34, FLOOR - 90, '#121a3a', 0.4, 0.013)]:
        c = mixc(hexc(col), hexc('#6a4a6a'), dawn * 0.5)
        ctx.new_path(); ctx.move_to(-300, FLOOR)
        for xx in range(-300, 1441, 30): ctx.line_to(xx, base + amp * math.sin((xx + s * par) * fq) + amp * 0.5 * math.sin((xx + s * par) * fq * 2.7))
        ctx.line_to(1440, FLOOR); ctx.close_path(); setc(ctx, c); ctx.fill()
    # gas station
    gx = 250 + S_STOP - s
    if -700 < gx < 1700:
        rect(ctx, gx - 150, FLOOR - 340, 420, 26, hexc('#e8e8ee')); rect(ctx, gx - 150, FLOOR - 316, 420, 8, hexc('#d1342f'))
        for px in (gx - 130, gx + 240): rect(ctx, px, FLOOR - 308, 14, 300, hexc('#c9ccd6'))
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        gr = cairo.LinearGradient(0, FLOOR - 310, 0, FLOOR); gr.add_color_stop_rgba(0, 1, 1, 0.9, 0.22); gr.add_color_stop_rgba(1, 1, 1, 0.9, 0.05)
        ctx.new_path(); ctx.rectangle(gx - 150, FLOOR - 308, 420, 308); ctx.set_source(gr); ctx.fill(); ctx.restore()
        rrect(ctx, gx - 22, FLOOR - 170, 56, 170, 8, hexc('#d1342f')); rect(ctx, gx - 12, FLOOR - 156, 36, 40, hexc('#202430'))
    # road
    rect(ctx, -300, FLOOR - 20, 1700, 100, hexc('#2a2c36'))
    for k in range(-1, 8):
        xx = k * 200 - (s % 200); rect(ctx, xx, FLOOR + 34, 100, 8, hexc('#e8d27a'), 0.8)
    for k in range(-1, 5):
        xx = k * 380 - (s * 1.0 % 380)
        if -160 < xx - gx < 420: continue
        rect(ctx, xx, FLOOR - 330, 10, 310, hexc('#1a1f36'))
        rect(ctx, xx - 30, FLOOR - 320, 70, 8, hexc('#1a1f36'))
    if -700 < gx < 1700: label(ctx, "24/7", gx + 340, FLOOR - 250, 36, '#ffe9b0', 1.0, bg='#1a1d30')
    vgrad(ctx, FLOOR + 80, 2400, hexc('#141626'), hexc('#07080e'), -300, 1400)
    # dad stepping out at the station (drawn behind the car)
    out = 15.85 < t < 17.45
    if out:
        k1 = sstep(15.85, 16.35, t); k2 = sstep(16.95, 17.45, t)
        x = lerp(lerp(560, 320, k1), 560, k2)
        walking = (15.85 < t < 16.35) or (16.95 < t < 17.45)
        d = dad(x=x, ground=FLOOR, u=50, f=-1 if t < 16.95 else 1, coat=hexc('#7a4a2a'),
                pose=walk_pose(t * 6, amp=0.6) if walking else dict(STAND, head=-0.05), brow='sad', mouth='flat')
        d['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.35 * 50, sk['head'][1] + 0.55 * 50) if 16.4 < t < 16.9 else (sk['sh'][0] + sk['f'] * 0.6 * 50, sk['sh'][1] + 0.5 * 50))
        if 16.35 < t < 16.95: d['eyes_closed'] = 16.5 < t < 16.8
        sk = draw_figure(ctx, alive(d, t, 2.0))
        h = sk['hand_f']
        rrect(ctx, h[0] - 10, h[1] - 26, 20, 30, 4, hexc('#f4ead2')); rect(ctx, h[0] - 11, h[1] - 30, 22, 6, hexc('#5a3e28'))
        for kk in range(3):
            ph = (t * 0.9 + kk / 3) % 1
            circle(ctx, h[0] + 6 * math.sin(t * 3 + kk), h[1] - 40 - ph * 50, 4 + ph * 6, hexc('#e6e9f0'), 0.45 * (1 - ph))
    dad_in = 1.0 if not out else 0.0
    car(ctx, CARX, FLOOR + 30, t, ds, dad_in, dawn)
    ctx.restore()
    # route panel
    p = clamp(s / S_END)
    rrect(ctx, 150, 640, 780, 150, 26, hexc('#0c1026'), 0.82)
    ax, bx_ = 230, 850; yy = 740
    line(ctx, [(ax, yy), (bx_, yy)], 8, hexc('#3a4270'))
    line(ctx, [(ax, yy), (lerp(ax, bx_, p) + 0.01, yy)], 8, hexc('#ffd27a'))
    circle(ctx, ax, yy, 12, hexc('#9fd3ff')); circle(ctx, bx_, yy, 12, hexc('#ff7aa2'))
    heart(ctx, lerp(ax, bx_, p), yy - 2, 18, hexc('#ff6b8b'))
    text_center(ctx, "HOME", ax, yy + 44, 26, hexc('#c9cfe6'), 1.0)
    text_center(ctx, "HER", bx_, yy + 44, 26, hexc('#c9cfe6'), 1.0)
    mins = int(23 * 60 + 40 + p * 362) % (24 * 60)
    hh, mm = divmod(mins, 60); ap = 'PM' if hh >= 12 else 'AM'; h12 = hh % 12 or 12
    text_center(ctx, "%d:%02d %s" % (h12, mm, ap), 540, 700, 40, hexc('#ffffff'), 1.0)

# ---------------------------------------------------------------- SET D: her door at dawn
def set_d(ctx, t, cache):
    z, cx, cy = camk([(20.0, 1.15, 540, 1110), (21.8, 1.4, 520, 1120), (24.0, 1.5, 570, 1100), (30, 1.4, 570, 1090)], t)
    M = push(ctx, z, cx, cy)
    vgrad(ctx, 300, FLOOR, hexc('#7d7290'), hexc('#998aa0'), -300, 1400)
    # dawn window (right)
    rect(ctx, 820, 760, 200, 250, hexc('#f6b37a')); vgrad(ctx, 760, 900, hexc('#f08a6a'), hexc('#f6c27a'), 820, 1020)
    circle(ctx, 920, 980, 46, hexc('#fff0b8'))
    rect(ctx, 914, 760, 10, 250, hexc('#5a4a5e')); rect(ctx, 810, 750, 220, 12, hexc('#5a4a5e')); rect(ctx, 810, 1004, 220, 14, hexc('#5a4a5e'))
    warmglow(ctx, 900, 900, 520, 0.16 + 0.12 * sstep(24.6, 26.0, t))
    # door
    dop = sstep(21.25, 21.7, t)
    rect(ctx, 300, FLOOR - 330, 200, 330, hexc('#1a1f3a'))
    rect(ctx, 300, FLOOR - 330, 200 * (1 - 0.82 * dop), 330, hexc('#6b4a30'))
    if dop < 0.4:
        rrect(ctx, 370, FLOOR - 290, 60, 34, 6, hexc('#d9b77a')); text_center(ctx, "4B", 400, FLOOR - 263, 26, hexc('#3a2a1a'), 1.0, shadow=False)
        circle(ctx, 470, FLOOR - 160, 8, hexc('#d9a441'))
    rect(ctx, 288, FLOOR - 342, 224, 14, hexc('#4a3226')); rect(ctx, 288, FLOOR - 342, 12, 342, hexc('#4a3226')); rect(ctx, 500, FLOOR - 342, 12, 342, hexc('#4a3226'))
    rect(ctx, -300, FLOOR, 1700, 8, hexc('#4a3a4a')); vgrad(ctx, FLOOR + 8, 2400, hexc('#5a4a5a'), hexc('#1c1620'), -300, 1400)
    rrect(ctx, 320, FLOOR - 4, 170, 14, 6, hexc('#8a6a4a'))
    # knock rings
    for tk in (20.5, 20.78, 21.06):
        q = clamp((t - tk) / 0.35)
        if 0 < q < 1:
            ctx.new_path(); ctx.arc(498, FLOOR - 190, 10 + 40 * q, -1.2, 1.2); ctx.set_line_width(4); setc(ctx, hexc('#ffffff'), 0.8 * (1 - q)); ctx.stroke()
    hug = sstep(23.6, 24.1, t)
    # her
    if t > 21.4:
        hx_ = kf(t, [(21.4, 400), (22.0, 500), (23.6, 500), (24.1, 538)])
        d = daughter(x=hx_, ground=FLOOR, f=1, pose=walk_pose(t * 5, amp=0.4) if 21.4 < t < 22.0 else dict(STAND, head=0.1), mouth='o', brow='up',
                     alpha=sstep(21.4, 21.6, t))
        if t > 22.4: d['mouth'] = 'flat'; d['brow'] = 'sad'; d['pose'] = dict(STAND, head=0.25)
        if t < 22.0: d['fa_t'] = None
        if 22.0 < t < 23.6:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.2 * U, sk['sh'][1] + 0.9 * U)); d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.3 * U, sk['sh'][1] + 0.8 * U))
        if t >= 23.6:
            d['pose'] = dict(STAND, lean=0.12 * hug, head=0.15)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + lerp(0.3, 1.05, hug) * U, sk['sh'][1] + lerp(0.8, 0.05, hug) * U))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + lerp(0.3, 0.95, hug) * U, sk['sh'][1] + lerp(0.8, -0.2, hug) * U))
            d['eyes_closed'] = t > 24.3; d['mouth'] = 'sad' if t < 25.0 else 'smile'
        if d.get('fa_t') is None: d.pop('fa_t', None)
        hsk = draw_figure(ctx, alive(d, t, 1.7))
        cache['her'] = hsk
        if 22.5 < t < 25.0: tear_drops(ctx, hsk, t - 22.5, rate=1.3)
    # dad
    dx_ = kf(t, [(20.0, 690), (23.6, 690), (24.1, 625)])
    dd = dad(x=dx_, ground=FLOOR, f=-1, coat=hexc('#7a4a2a'), pose=dict(STAND, lean=0.04), brow='up', mouth='flat')
    knocking = 20.4 < t < 21.2
    if knocking:
        kk = abs(math.sin((t - 20.4) * math.pi / 0.28))
        dd['fa_t'] = (lambda sk: (lerp(560, 506, kk), FLOOR - 190))
    elif t < 23.6:
        dd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.65 * U, sk['sh'][1] + 0.55 * U))
        if 22.1 < t < 23.5: dd['mouth'] = mouthing(t) if t < 23.0 else 'smile'
    else:
        dd['pose'] = dict(STAND, lean=0.12 * hug, head=0.2)
        dd['fa_t'] = (lambda sk: (sk['sh'][0] - lerp(0.65, 1.05, hug) * U, sk['sh'][1] + lerp(0.55, -0.15, hug) * U))
        dd['eyes_closed'] = t > 24.4
        dd['mouth'] = 'smile'
    dd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.45 * U, sk['sh'][1] + 0.75 * U)) if t < 23.6 else (lambda sk: (sk['sh'][0] - lerp(0.45, 0.85, hug) * U, sk['sh'][1] + lerp(0.75, 0.3, hug) * U))
    dsk = draw_figure(ctx, alive(dd, t, 0.9))
    # two coffees in his back hand; hands one over at 22.9
    hb = dsk['hand_b']
    def cup(x, y, a=1.0):
        rrect(ctx, x - 10, y - 26, 20, 30, 4, hexc('#f4ead2'), a); rect(ctx, x - 11, y - 30, 22, 6, hexc('#5a3e28'), a)
    cup(hb[0] - 6, hb[1] + 4);
    if t < 22.9: cup(hb[0] + 12, hb[1] + 6)
    elif t > 21.4 and 'her' in cache:
        hh = cache['her']['hand_f']; cup(hh[0], hh[1] + 4)
    for kk in range(3):
        ph = (t * 0.8 + kk / 3) % 1
        circle(ctx, hb[0] + 4 * math.sin(t * 3 + kk), hb[1] - 36 - ph * 40, 3 + ph * 5, hexc('#ffffff'), 0.4 * (1 - ph) * (1 - hug))
    # her storm cloud: rains out, then clears to a small sun
    if t > 21.4 and 'her' in cache:
        hx, hy = cache['her']['head']
        pour = sstep(23.6, 24.0, t) * (1 - sstep(24.6, 25.0, t))
        clear = sstep(24.6, 25.5, t)
        sz = 56 * (1 - 0.8 * clear)
        storm(ctx, hx + 6, hy - 115, sz, t, a=sstep(21.4, 21.6, t) * (1 - clear), rain=0.6 + 1.4 * pour, fall=90 + 60 * pour, seed=4)
        if clear > 0:
            sx, sy = (hx + dsk['head'][0]) / 2, hy - 150
            glow(ctx, sx, sy, 160 * clear, hexc('#ffd27a'), 0.55 * clear)
            for r in range(10):
                ang = r / 10 * 6.283 + t * 0.3
                line(ctx, [(sx + math.cos(ang) * 44 * clear, sy + math.sin(ang) * 44 * clear), (sx + math.cos(ang) * 70 * clear, sy + math.sin(ang) * 70 * clear)], 5, hexc('#ffd23f'), clear)
            circle(ctx, sx, sy, 32 * clear, hexc('#ffd23f'), clear)
    if t > 24.4:
        for k in range(5):
            ph = ((t - 24.4) * 0.4 + k / 5) % 1
            heart(ctx, 560 + 50 * math.sin(k * 2.1 + t), FLOOR - 230 - ph * 160, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(24.4, 25.0, t))
    dhead = dsk['head']
    ctx.restore()
    ba = sstep(22.1, 22.25, t) * (1 - sstep(23.35, 23.5, t))
    if ba > 0:
        X, Y = M(*dhead); bubble(ctx, X, Y - 40 * z, ["Fine, huh?", "I brought coffee."], ba, fs=40)

SETFN = [set_a, set_b, set_c, set_d]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    for i, ((a, b), fn) in enumerate(zip(SETS, SETFN)):
        lo = a - TR if i > 0 else -1; hi = b + TR if i < len(SETS) - 1 else 99
        if not (lo <= t <= hi): continue
        dx = 0.0
        if i > 0 and t < a + TR: dx = (1 - eio((t - (a - TR)) / (2 * TR))) * FW
        if i < len(SETS) - 1 and t > b - TR: dx = -eio((t - (b - TR)) / (2 * TR)) * FW
        ctx.save(); ctx.translate(dx, 0); ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.clip()
        fn(ctx, t, cache)
        ctx.restore()
    gr = cairo.LinearGradient(0, 0, 0, 600); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 600); ctx.set_source(gr); ctx.fill()
    # captions (top band only)
    captions(ctx, t, "SHE TOLD HER DAD \"I'M FINE.\"", "SHE WASN'T.", 0.0, 1.3, 8.0, col2='#ff8a7a')
    captions(ctx, t, "DAD READ IT ONCE...", "...AND GRABBED HIS KEYS.", 8.9, 10.9, 12.3)
    captions(ctx, t, "HE DROVE ALL NIGHT.", "NO CALL. NO QUESTIONS.", 13.2, 14.1, 15.5)
    captions(ctx, t, "3 AM. GAS STATION COFFEE.", "", 15.9, 99, 17.4)
    captions(ctx, t, "ONE THOUGHT ON REPEAT:", "\"SHE'S NOT FINE.\"", 17.8, 18.4, 19.6)
    captions(ctx, t, "6:02 AM. HER DOOR.", "", 20.3, 99, 22.9)
    a5 = sstep(23.5, 23.9, t) * (1 - sstep(24.6, 24.95, t))
    atext(ctx, "HE HEARD WHAT SHE DIDN'T SAY.", FW / 2, 330, 62, hexc('#ffffff'), a5)
    if t > 25.0:
        thesis(ctx, t, 25.1, "DADS DON'T READ TEXTS.", "THEY READ", "YOU.", "Tag the one who always knows.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
