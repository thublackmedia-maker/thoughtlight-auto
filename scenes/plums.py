from kit import *

# PLUMS BEFORE SUNRISE – every summer an old father climbs a ladder at dawn to pick plums and mails one
# box to his son in the city, writing EAT WELL on the lid. The son shares them at work and stacks the
# lids unread (2016, 2020, 2024 – the ladder gets harder, the son gets busier). 2026: no box comes. He
# finally turns the lids over (the last one says COME VISIT?) and drives home. Dad sits under the tree,
# his knees can't climb any more. So the son climbs, Dad holds the box, and the new lid says EAT WELL, DAD.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'pl', 15.0)

DADC = hexc('#7a8f4a'); DAD_H = hexc('#5a3e28')
SONC = hexc('#3d6fb5'); SON_H = hexc('#2a1a10')
COC = hexc('#d9774a'); CO2 = hexc('#8a5ab5')
PLUM = hexc('#6b2d6b'); PLUM_HI = hexc('#b77ab5')

FL = 1400                         # orchard ground
TREE_X = 700
LAD_FOOT = (520, FL); LAD_TOP = (640, 1060)
BOX_X = 410
OF_FL = 1435; DESK_Y = 1330; SEAT = 1380; SON_X = 420

# timeline
A_END = 5.2                       # hook: 2016 dawn, he picks + writes the lid
SEGS = [('office', 5.2, 7.6, 2016), ('orchard', 7.6, 8.9, 2020), ('office', 8.9, 10.4, 2020),
        ('orchard', 10.4, 11.7, 2024), ('office', 11.7, 13.2, 2024)]
NOBOX = 13.2
LIDS_UP = 14.6                    # he turns the lids over
DRIVE = 16.6
HOME = 18.2
TURN = 19.6                       # dad turns to him
LAD_UP = 21.3                     # son stands the ladder up
CLIMB = 22.3
HAND = 24.1                       # lid handed over
THESIS = 25.2
CUTS = [2.9, A_END, 7.6, 8.9, 10.4, 11.7, NOBOX, DRIVE, HOME]

SITP = dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
KNEEL = dict(lean=0.3, head=0.25, bl=(-0.05, 1.55), fl=(1.35, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def fig(x, g, u, f, coat, hair, **kw):
    d = dict(x=x, ground=g, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def dad(x, g, f, grey=0.5, **kw):
    kw.setdefault('hat', 'work')
    return fig(x, g, 52, f, DADC, ('short', mixc(DAD_H, GREY, grey)), headr=1.02, **kw)

def son(x, g, f, **kw): return fig(x, g, 54, f, SONC, ('short', SON_H), headr=1.0, **kw)

# ------------------------------------------------------------------ props
def plum(ctx, x, y, r=13, a=1.0):
    circle(ctx, x, y, r, PLUM, a); circle(ctx, x - r * 0.35, y - r * 0.35, r * 0.3, PLUM_HI, 0.7 * a)
    line(ctx, [(x, y - r), (x + 3, y - r - 7)], 2.5, hexc('#4a3a1a'), a)

def ladder(ctx, foot, top, a=1.0):
    dx, dy = top[0] - foot[0], top[1] - foot[1]; ln = math.hypot(dx, dy); nx, ny = -dy / ln * 20, dx / ln * 20
    c = hexc('#b8894e')
    for s in (-1, 1): line(ctx, [(foot[0] + s * nx, foot[1] + s * ny), (top[0] + s * nx, top[1] + s * ny)], 8, c, a)
    n = int(ln / 48)
    for i in range(1, n + 1):
        p = lerp2(foot, top, i * 48 / ln)
        line(ctx, [(p[0] - nx, p[1] - ny), (p[0] + nx, p[1] + ny)], 6, hexc('#9a7040'), a)

def rung(i):
    ln = math.hypot(LAD_TOP[0] - LAD_FOOT[0], LAD_TOP[1] - LAD_FOOT[1])
    return lerp2(LAD_FOOT, LAD_TOP, i * 48 / ln)

def crate(ctx, x, y, a=1.0, n=6, w=130, h=62, lid=False, lid_text=None):
    """cardboard box sitting on y (bottom)"""
    rect(ctx, x - w / 2, y - h, w, h, hexc('#c99a5c'), a)
    rect(ctx, x - w / 2, y - h, w, 8, hexc('#a87a40'), a)
    line(ctx, [(x - w / 2 + 6, y - h * 0.45), (x + w / 2 - 6, y - h * 0.45)], 2, hexc('#a87a40'), 0.6 * a)
    for i in range(n):
        plum(ctx, x - w / 2 + 18 + (i % 5) * 24, y - h - 4 - (i // 5) * 14, 12, a)
    if lid:
        rrect(ctx, x - w / 2 - 6, y - h - 12, w + 12, 12, 3, hexc('#d9ab6a'), a)

def lid_card(ctx, x, y, w, lines, a=1.0, rot=0.0, back=False, prog=1.0):
    """a box lid seen face-on with marker writing (prog = how much is written)"""
    h = w * 0.55
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w / 2, -h / 2, w, h, w * 0.04, hexc('#d9ab6a'), a)
    rrect(ctx, -w / 2 + w * 0.04, -h / 2 + w * 0.04, w * 0.92, h - w * 0.08, w * 0.03, hexc('#e6bf86'), a)
    if not back:
        total = sum(len(l) for l in lines); show = int(round(total * prog)); fs = w * (0.2 if len(lines) == 1 else 0.155)
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(fs)
        y0 = -fs * 0.5 * (len(lines) - 1) + fs * 0.36
        for j, l in enumerate(lines):
            s = l[:max(0, show)]; show -= len(l)
            if not s: continue
            ex = ctx.text_extents(l); ctx.move_to(-ex[2] / 2 - ex[0], y0 + j * fs * 1.12)
            ctx.text_path(s); setc(ctx, hexc('#2a1610'), a); ctx.fill()
        if prog >= 1 and len(lines) == 1: heart(ctx, w * 0.36, h * 0.28, w * 0.05, hexc('#d1342f'), a)
    ctx.restore()

def stool(ctx, x, a=1.0):
    rect(ctx, x - 40, FL - 74, 80, 12, hexc('#8a6238'), a)
    for dx in (-30, 24): line(ctx, [(x + dx, FL - 64), (x + dx * 1.2, FL)], 7, hexc('#6a4a2a'), a)

# ------------------------------------------------------------------ the orchard
PLUMS = []
_r = random.Random(7)
for i in range(34):
    ang = _r.uniform(0, 6.283); rr = _r.uniform(40, 200) ** 1.0
    PLUMS.append((TREE_X + math.cos(ang) * rr * 1.1, 1000 + math.sin(ang) * rr * 0.62 + 30))

def orchard(ctx, t, dawn=0.5, plums_left=34, year=2016):
    # sky (dawn -> morning)
    top = mixc(hexc('#2e2a5e'), hexc('#5a8fd0'), dawn); mid = mixc(hexc('#d9708a'), hexc('#ffd2a0'), dawn)
    vgrad(ctx, 300, 1240, top, mid, -600, 1800)
    sx, sy = 1010, 1160 - 220 * dawn
    glow(ctx, sx, sy, 520, hexc('#ffb36b'), 0.45)
    circle(ctx, sx, sy, 62, hexc('#ffe2a8'))
    for (cx_, cy_, w_) in ((200, 760, 300), (560, 840, 220), (1100, 720, 260)):
        rrect(ctx, cx_ - w_ / 2, cy_, w_, 20, 10, hexc('#ffa58a'), 0.35 + 0.2 * (1 - dawn))
    # far hills
    for (amp, base, col, fq, ph) in [(60, 1210, '#6a5a8a', 0.006, 0.5), (40, 1290, '#4a6a5a', 0.011, 2.0)]:
        ctx.new_path(); ctx.move_to(-600, 1500)
        for xx in range(-600, 1801, 30): ctx.line_to(xx, base + amp * math.sin(xx * fq + ph) + amp * 0.4 * math.sin(xx * fq * 2.7))
        ctx.line_to(1800, 1500); ctx.close_path(); setc(ctx, hexc(col)); ctx.fill()
    # little farmhouse on the left hill, window lit
    hx_, hy_ = 150, 1262
    rect(ctx, hx_ - 70, hy_ - 80, 140, 80, hexc('#e8dcc4'))
    ctx.new_path(); ctx.move_to(hx_ - 85, hy_ - 78); ctx.line_to(hx_, hy_ - 140); ctx.line_to(hx_ + 85, hy_ - 78); ctx.close_path(); setc(ctx, hexc('#9e3a34')); ctx.fill()
    rect(ctx, hx_ - 40, hy_ - 58, 30, 26, hexc('#ffd27a')); glow(ctx, hx_ - 25, hy_ - 45, 50, hexc('#ffd27a'), 0.35 * (1 - dawn * 0.6))
    rect(ctx, hx_ + 14, hy_ - 52, 26, 52, hexc('#6a4a2a'))
    # ground (orchard hill)
    ctx.new_path(); ctx.move_to(-600, FL + 10)
    for xx in range(-600, 1801, 40): ctx.line_to(xx, FL + 6 * math.sin(xx * 0.01))
    ctx.line_to(1800, 2600); ctx.line_to(-600, 2600); ctx.close_path(); setc(ctx, hexc('#5f8a3e')); ctx.fill()
    rnd = random.Random(2)
    for i in range(50):
        x = rnd.uniform(-400, 1500); y = rnd.uniform(FL + 14, 1800)
        line(ctx, [(x, y), (x + 4, y - 14)], 3, hexc('#4a7230'), 0.8)
    # the plum tree
    c = hexc('#5a3a22')
    ctx.new_path(); ctx.move_to(TREE_X - 26, FL + 4); ctx.curve_to(TREE_X - 18, 1260, TREE_X - 30, 1160, TREE_X - 6, 1080)
    ctx.line_to(TREE_X + 14, 1080); ctx.curve_to(TREE_X + 10, 1170, TREE_X + 24, 1270, TREE_X + 30, FL + 4); ctx.close_path(); setc(ctx, c); ctx.fill()
    line(ctx, [(TREE_X, 1150), (TREE_X - 120, 1040)], 14, c); line(ctx, [(TREE_X + 4, 1120), (TREE_X + 130, 1010)], 13, c)
    sway = 3 * math.sin(t * 1.3)
    for (dx, dy, r, col) in [(-150, 40, 120, '#2f6a30'), (150, 20, 125, '#2f6a30'), (0, -60, 150, '#3a7a36'), (-90, -20, 120, '#468a3e'),
                             (100, -40, 120, '#468a3e'), (0, 40, 130, '#3f8038'), (-10, -140, 100, '#52964a')]:
        circle(ctx, TREE_X + dx + sway, 1000 + dy, r, hexc(col))
    for i, (px, py) in enumerate(PLUMS[:plums_left]): plum(ctx, px + sway, py, 13)

def pick_cycle(k, per=1.1, start=0, n_plums=34):
    """which plum is being picked, phase within the cycle"""
    j = int(k / per); ph = (k / per) % 1.0
    return start + j, ph

def picker(ctx, t, k, cache, rung_i, grey, slow=1.0, key='dad', back=False, wobble=0.0, per=1.1, plum0=0, box_x=BOX_X, box_y=FL):
    """an old (or young) man on the ladder picking plums into the box; returns plums gone"""
    p = rung(rung_i)
    wob = wobble * math.sin(t * 9)
    j, ph = pick_cycle(k, per)
    target = PLUMS[plum0 + j]
    reach = sstep(0.0, 0.45, ph) * (1 - sstep(0.55, 0.9, ph))
    who = dad if key == 'dad' else son
    d = who(p[0] - 14 + wob, p[1], 1, grey=grey, pose=dict(STAND, lean=0.06 + (0.1 if back else 0), head=-0.25 * reach - 0.1), mouth='flat' if back else 'smile', brow='sad' if back else 'flat',
            glasses=grey > 0.8) if key == 'dad' else son(p[0] - 14 + wob, p[1], 1, pose=dict(STAND, lean=0.06, head=-0.25 * reach - 0.1), mouth='smile', brow='up')
    rest = None
    def fa(sk):
        rp = (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.2 * sk['u'])
        return lerp2(rp, (target[0], target[1] + 8), reach)
    d['fa_t'] = fa
    if back:
        d['ba_t'] = (lambda sk: (sk['hip'][0] - 0.35 * sk['u'], sk['hip'][1] - 0.15 * sk['u']))
    else:
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.45 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))   # holds the rail
    sk = draw_figure(ctx, alive(d, t, 0.8)); cache[key] = sk
    if back: sweat(ctx, sk, t)
    # plum in hand, then dropped into the box
    if 0.45 <= ph < 0.6:
        h = sk['hand_f']; plum(ctx, h[0], h[1] - 4, 13)
    elif ph >= 0.6:
        q = (ph - 0.6) / 0.4
        h0 = (target[0] - 40, target[1] + 40)
        pp = bez(h0, (box_x + 10, box_y - 70), eio(q), 60)
        plum(ctx, pp[0], pp[1], 13)
    return plum0 + j + (1 if ph >= 0.45 else 0)

# ------------------------------------------------------------------ 1. hook – summer 2016, 5 AM
def scene_hook(ctx, t, cache):
    dawn = 0.15 + 0.1 * t / A_END
    if t < 2.9:
        gone = min(3, int(t / 1.1) + (1 if (t / 1.1) % 1 >= 0.45 else 0))
        orchard(ctx, t, dawn, 34 - gone)
        ladder(ctx, LAD_FOOT, LAD_TOP)
        crate(ctx, BOX_X, FL, n=6 + gone)
        # he picks the plums nearest the ladder (reorder so the first ones are close)
        picker_hook(ctx, t, cache)
    else:
        orchard(ctx, t, dawn, 31)
        ladder(ctx, LAD_FOOT, LAD_TOP)
        k = t - 2.9
        crate(ctx, BOX_X, FL, n=9, lid=k > 0.6)
        x = kf(k, [(0, 500), (0.6, 500)])
        d = dad(BOX_X + 160, FL, -1, grey=0.5, pose=dict(KNEEL), mouth='smile', brow='flat')
        d['fa_t'] = (BOX_X + 30 + 30 * math.sin(k * 7) * sstep(0.7, 1.0, k), FL - 92)
        d['ba_t'] = (BOX_X + 80, FL - 76)
        sk = draw_figure(ctx, alive(d, t, 0.8)); cache['dad'] = sk
        h = sk['hand_f']; line(ctx, [(h[0], h[1]), (h[0] + 10, h[1] - 24)], 6, hexc('#1a1a1a'))   # marker
        if k > 0.6:   # the lid, face up, so we can read it
            lid_card(ctx, BOX_X - 30, FL - 150, 190, ["EAT WELL"], prog=sstep(0.8, 1.9, k), rot=-0.03)

HOOK_PLUMS = [3, 9, 14]
def picker_hook(ctx, t, cache):
    # reuse picker but with targets near the ladder top
    global PLUMS
    save = PLUMS[:]
    near = [(610, 1020), (600, 960), (650, 935)]
    PLUMS = near + save
    try:
        picker(ctx, t, t, cache, 4, 0.5)
    finally:
        PLUMS = save

# ------------------------------------------------------------------ office
def office(ctx, t, year, lids, cache, k, mode):
    # wall + window with skyline
    vgrad(ctx, 300, OF_FL, hexc('#c9d2de'), hexc('#aab6c8'), -600, 1800)
    rect(ctx, 120, 640, 860, 470, hexc('#7f9fc4'))
    vgrad(ctx, 640, 1110, hexc('#9fc4ea'), hexc('#d8e8f6'), 120, 980)
    rnd = random.Random(year)
    for i in range(14):
        bx = 120 + i * 64 + rnd.uniform(-10, 10); bh = rnd.uniform(140, 380); bw = rnd.uniform(50, 80)
        rect(ctx, bx, 1110 - bh, bw, bh, hexc('#6f86a8' if i % 2 else '#5e7598'))
        for r_ in range(int(bh / 40)):
            for c_ in range(2): rect(ctx, bx + 10 + c_ * 22, 1110 - bh + 14 + r_ * 40, 12, 18, hexc('#dfe8f2'), 0.6)
    for xx in (120, 550, 980): rect(ctx, xx - 8, 640, 16, 470, hexc('#e8edf3'))
    rect(ctx, 112, 632, 876, 16, hexc('#e8edf3')); rect(ctx, 112, 1104, 876, 18, hexc('#e8edf3'))
    # wall calendar (the year)
    rect(ctx, 1010, 760, 120, 140, hexc('#ffffff')); rect(ctx, 1010, 760, 120, 36, hexc('#d1342f'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(26)
    s = 'JULY'; ex = ctx.text_extents(s); ctx.move_to(1070 - ex[2] / 2, 788); setc(ctx, hexc('#ffffff')); ctx.show_text(s)
    for r_ in range(4):
        for c_ in range(5): rect(ctx, 1022 + c_ * 21, 808 + r_ * 22, 14, 14, hexc('#c9ccd6'))
    # floor
    vgrad(ctx, OF_FL, 2400, hexc('#7a7f8c'), hexc('#5a5e6a'), -600, 1800)
    # filing cabinet with the lid stack
    rect(ctx, 60, 1250, 150, OF_FL - 1250, hexc('#8a93a3'))
    for j in range(2): rect(ctx, 70, 1265 + j * 85, 130, 72, hexc('#9aa3b3')); rect(ctx, 115, 1295 + j * 85, 40, 8, hexc('#5a6070'))
    for j in range(lids): rrect(ctx, 70, 1240 - j * 13, 132, 11, 3, hexc('#d9ab6a') if j % 2 == 0 else hexc('#cc9e5e'))
    # desk
    rect(ctx, 250, DESK_Y, 700, 22, hexc('#e8e2d4')); rect(ctx, 270, DESK_Y + 22, 14, OF_FL - DESK_Y - 22, hexc('#9a958a'))
    rect(ctx, 916, DESK_Y + 22, 14, OF_FL - DESK_Y - 22, hexc('#9a958a'))
    # chair
    rect(ctx, SON_X - 50, SEAT, 100, 14, hexc('#2a2e3a')); rect(ctx, SON_X - 62, SEAT - 120, 16, 134, hexc('#2a2e3a'))
    line(ctx, [(SON_X, SEAT + 14), (SON_X, OF_FL - 16)], 8, hexc('#3a3e4a')); line(ctx, [(SON_X - 40, OF_FL - 6), (SON_X + 40, OF_FL - 6)], 8, hexc('#3a3e4a'))
    # laptop
    rect(ctx, 520, DESK_Y - 8, 130, 8, hexc('#9aa0ac'))
    ctx.new_path(); ctx.move_to(640, DESK_Y - 8); ctx.line_to(626, DESK_Y - 96); ctx.line_to(632, DESK_Y - 96); ctx.line_to(648, DESK_Y - 8); ctx.close_path(); setc(ctx, hexc('#5a6070')); ctx.fill()
    # mug
    rrect(ctx, 880, DESK_Y - 40, 30, 40, 5, hexc('#ffffff')); ctx.new_path(); ctx.arc(912, DESK_Y - 22, 9, -1.4, 1.4); ctx.set_line_width(4); setc(ctx, hexc('#ffffff')); ctx.stroke()

def office_scene(ctx, t, k, year, cache, seg_len):
    lids = {2016: 0, 2020: 1, 2024: 2, 2026: 3}[year]
    adding = sstep(seg_len - 0.6, seg_len - 0.3, k)
    office(ctx, t, year, lids + (1 if adding > 0.5 else 0), cache, k, 'busy')
    # the box lands on the desk
    land = sstep(0.05, 0.35, k)
    bx, by = 735, DESK_Y - 260 * (1 - land)
    opened = k > 0.6 and year != 2024
    crate(ctx, bx, by, n=0 if adding > 0.5 else (8 - int(2 * sstep(0.9, seg_len, k)) if opened else 8), lid=not opened and adding < 0.5)
    # coworker grabs plums (2016, 2020)
    if year in (2016, 2020):
        ck = sstep(0.6, 1.0, k)
        cx = 1000 - 80 * ck
        c = fig(cx, OF_FL, 54, -1, COC if year == 2016 else CO2, ('pony', hexc('#3a2418')) if year == 2016 else ('short', hexc('#1a1a1a')),
                skirt=year == 2016, skirt_len=0.2, mouth='o' if k < 1.4 else 'smile', brow='up')
        if k > 0.9: c['fa_t'] = (lambda sk: (bx + 30, DESK_Y - 70))
        csk = draw_figure(ctx, alive(c, t, 2.0)); cache['co'] = csk
        if k > 0.9: h = csk['hand_f']; plum(ctx, h[0], h[1] - 8, 12)
    # son at the desk
    phone = year == 2020
    d = son(SON_X, OF_FL, 1, pose=dict(SITP, lean=0.12), hip=(SON_X, SEAT - 4), mouth='o' if (phone and int(t * 6) % 2) else 'smile', brow='flat')
    if year == 2024: d['mouth'] = 'flat'; d['brow'] = 'flat'
    typing = math.sin(t * 22)
    if phone:
        d['ba_t'] = (lambda sk: (sk['head'][0] + 0.1 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
    else:
        d['ba_t'] = (560 + 6 * typing, DESK_Y - 14)
    if opened and k > 0.7 and year == 2016:
        d['fa_t'] = (lambda sk: (bx - 60, DESK_Y - 66))
    elif adding > 0 and adding < 1:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
    else:
        d['fa_t'] = (590 - 6 * typing, DESK_Y - 12)
    sk = draw_figure(ctx, alive(d, t, 0.2)); cache['son'] = sk
    if phone:
        h = sk['hand_b']; rrect(ctx, h[0] - 8, h[1] - 30, 16, 34, 4, hexc('#1a1d28'))
    if year == 2016 and opened and k > 0.7:
        h = sk['hand_f']; plum(ctx, h[0] + 8, h[1] - 6, 12)
    # 2024: phone on the desk buzzing "DAD"
    if year == 2024:
        bz = 3 * math.sin(t * 60) if (int(k * 2.5) % 2 == 0 and k < seg_len - 0.4) else 0
        rrect(ctx, 850 + bz, DESK_Y - 12, 100, 12, 4, hexc('#1a1d28'))
        lab_a = 1.0 if k < seg_len - 0.4 else 0.0
        rrect(ctx, 830 + bz, DESK_Y - 120, 140, 90, 12, hexc('#1a1d28'), lab_a)
        rrect(ctx, 838 + bz, DESK_Y - 112, 124, 74, 9, hexc('#3fae6a'), lab_a)
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(34)
        ex = ctx.text_extents('DAD'); ctx.move_to(900 + bz - ex[2] / 2, DESK_Y - 62); setc(ctx, hexc('#ffffff'), lab_a); ctx.show_text('DAD')
        if lab_a > 0:
            for j in range(2):
                ph = (t * 2 + j * 0.5) % 1
                ctx.new_path(); ctx.arc(900 + bz, DESK_Y - 75, 80 + ph * 40, -2.4, -0.7); ctx.set_line_width(4); setc(ctx, hexc('#3fae6a'), 0.6 * (1 - ph)); ctx.stroke()
    # lid goes onto the stack
    if 0 < adding < 1:
        p = bez((bx, DESK_Y - 70), (136, 1240 - lids * 13 - 10), adding, 120)
        rrect(ctx, p[0] - 66, p[1] - 6, 132, 11, 3, hexc('#d9ab6a'))

# ------------------------------------------------------------------ 2026: no box
LID_TXT = [["EAT WELL"], ["EAT WELL"], ["EAT WELL.", "COME VISIT?"]]
def scene_nobox(ctx, t, cache):
    k = t - NOBOX
    office(ctx, t, 2026, 3 - (3 if t > LIDS_UP else 0), cache, k, 'nobox')
    # empty patch on the desk where the box always landed
    glow(ctx, 735, DESK_Y - 30, 120, hexc('#ffffff'), 0.25 * (1 - sstep(LIDS_UP - 0.4, LIDS_UP, t)))
    look = sstep(0.3, 0.8, k)
    d = son(SON_X, OF_FL, 1, pose=dict(SITP, lean=0.12 - 0.1 * look, head=0.1 * look), hip=(SON_X, SEAT - 4), mouth='flat', brow='sad' if k > 0.6 else 'flat')
    if t < LIDS_UP - 0.6:
        d['ba_t'] = (560, DESK_Y - 14); d['fa_t'] = (600, DESK_Y - 12)
        d['f'] = 1
    elif t < LIDS_UP:
        d['f'] = -1   # reaches back to the stack
        d['fa_t'] = (200, 1215); d['ba_t'] = (230, 1225)
    else:
        d['f'] = 1; d['pose'] = dict(SITP, lean=0.18, head=0.15)
        d['fa_t'] = (lambda sk: (640, DESK_Y - 40)); d['ba_t'] = (lambda sk: (520, DESK_Y - 40))
        if t > LIDS_UP + 0.9: d['eyes_closed'] = False; d['mouth'] = 'o'
    sk = draw_figure(ctx, alive(d, t, 0.2)); cache['son'] = sk
    if t >= LIDS_UP:   # the three lids, turned over, propped on the desk
        for j in range(3):
            q = sstep(LIDS_UP + j * 0.35, LIDS_UP + j * 0.35 + 0.3, t)
            lid_card(ctx, 550 + j * 145, DESK_Y - 46, 136, LID_TXT[j], a=q, rot=(-0.06, 0.03, -0.02)[j])
        if t > LIDS_UP + 1.0: tear_drops(ctx, sk, t - LIDS_UP - 1.0, rate=1.3)

# ------------------------------------------------------------------ the drive
def scene_drive(ctx, t, cache):
    k = t - DRIVE; s = k * 900
    night = 1 - sstep(0.2, 1.6, k)
    vgrad(ctx, 300, 1400, mixc(hexc('#4a5aa0'), hexc('#121838'), night), mixc(hexc('#f2a36b'), hexc('#2a3470'), night), -600, 1800)
    rnd = random.Random(4)
    for i in range(30): circle(ctx, rnd.uniform(-200, 1300), rnd.uniform(700, 1100), 2, hexc('#ffffff'), 0.6 * night)
    # city behind, sliding away; hills ahead
    for i in range(12):
        bx = 100 + i * 90 - s * 0.6; bh = 160 + (i * 53) % 220
        rect(ctx, bx, 1330 - bh, 70, bh, hexc('#2a3050'))
        for r_ in range(int(bh / 36)): rect(ctx, bx + 12, 1330 - bh + 12 + r_ * 36, 14, 14, hexc('#ffd27a'), 0.7)
    ctx.new_path(); ctx.move_to(-600, 1400)
    for xx in range(-600, 1801, 30): ctx.line_to(xx, 1290 + 50 * math.sin((xx + s * 0.3) * 0.006) - 60 * sstep(-400, 600, xx - 1500 + s * 1.2))
    ctx.line_to(1800, 1400); ctx.close_path(); setc(ctx, mixc(hexc('#6a7a5a'), hexc('#1b2440'), night)); ctx.fill()
    rect(ctx, -600, 1380, 2400, 200, hexc('#3a3d45'))
    for i in range(14): rect(ctx, -600 + ((i * 160 - s) % 2240), 1430, 80, 8, hexc('#e8e2c4'))
    rect(ctx, -600, 1520, 2400, 900, mixc(hexc('#5f8a3e'), hexc('#1a2a20'), night))
    # the car (son driving)
    x, g = 540, 1470; bob = 1.5 * math.sin(t * 13); y = g - 30 + bob
    gr = cairo.LinearGradient(x + 170, 0, x + 560, 0); gr.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35 * night); gr.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
    ctx.new_path(); ctx.move_to(x + 165, y - 52); ctx.line_to(x + 600, y - 110); ctx.line_to(x + 600, y + 30); ctx.line_to(x + 165, y - 36); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 110, y - 92); ctx.curve_to(x - 70, y - 160, x + 50, y - 160, x + 90, y - 92); ctx.close_path(); setc(ctx, hexc('#2f5f9a')); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 92, y - 96); ctx.curve_to(x - 60, y - 146, x + 44, y - 146, x + 72, y - 96); ctx.close_path(); setc(ctx, hexc('#cfe0f0')); ctx.fill()
    circle(ctx, x + 10, y - 114, 20, HEAD); circle(ctx, x + 2, y - 122, 14, SON_H)
    rrect(ctx, x - 170, y - 96, 340, 70, 24, hexc('#3d6fb5'))
    circle(ctx, x + 160, y - 62, 9, hexc('#fff4c8')); circle(ctx, x - 164, y - 62, 7, hexc('#ff4a3a'))
    for wx_ in (x - 100, x + 100):
        circle(ctx, wx_, g - 24, 26, hexc('#15161c')); circle(ctx, wx_, g - 24, 12, hexc('#9aa0ac'))
        a = -t * 12; line(ctx, [(wx_ + 12 * math.cos(a), g - 24 + 12 * math.sin(a)), (wx_ - 12 * math.cos(a), g - 24 - 12 * math.sin(a))], 3, hexc('#555a66'))
    # an empty plum box on the passenger seat? keep it simple – a road sign
    sx = 1300 - k * 700
    line(ctx, [(sx, 1380), (sx, 1220)], 8, hexc('#9aa0ac'))
    rrect(ctx, sx - 110, 1150, 220, 80, 10, hexc('#2e7d5b'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(36)
    ex = ctx.text_extents('HOME 300'); ctx.move_to(sx - ex[2] / 2, 1204); setc(ctx, hexc('#ffffff')); ctx.show_text('HOME 300')

# ------------------------------------------------------------------ home – 2026, 5 AM
DAD_X = 360
LIDX = 535
def scene_home(ctx, t, cache):
    k = t - HOME
    dawn = 0.25 + 0.5 * sstep(HOME, TOTAL, t)
    gone = 0
    if t > CLIMB + 0.4: gone = min(6, int((t - CLIMB - 0.4) / 0.6) + 1)
    orchard(ctx, t, dawn, 34 - gone, 2026)
    # fallen plums on the grass (nobody picked them)
    for (px, py) in ((560, FL + 8), (840, FL + 14), (900, FL + 6), (300, FL + 16)): plum(ctx, px, py, 12)
    # ladder: lying in the grass, then stood up
    up = sstep(LAD_UP, LAD_UP + 0.8, t)
    if up <= 0:
        ladder(ctx, (470, FL + 4), (860, FL - 6))
    else:
        top = lerp2((860, FL - 20), LAD_TOP, eio(up)); foot = lerp2((480, FL), LAD_FOOT, up)
        ladder(ctx, foot, top)
    stool(ctx, DAD_X)
    # dad on the stool, knee wrapped, cane leaning
    turn = t > TURN
    hold_box = t > CLIMB
    d = dad(DAD_X, FL, 1, grey=1.0, glasses=True, pose=dict(SITP, lean=0.08, head=0.12 if not turn else -0.1), hip=(DAD_X - 6, FL - 78),
            mouth='flat' if not turn else 'smile', brow='sad' if not turn else 'up')
    if t > HAND - 0.2: d['f'] = 1
    if hold_box:
        d['fa_t'] = (lambda sk: (DAD_X + 70, FL - 120)); d['ba_t'] = (lambda sk: (DAD_X + 30, FL - 118))
    else:
        d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], sk['hip'][1] - 0.05 * sk['u'])); d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.55 * sk['u'], sk['hip'][1] + 0.1 * sk['u']))
    if t > HAND + 0.3:
        d['fa_t'] = (lambda sk: (LIDX - 105, FL - 120)); d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.55 * sk['u'], sk['hip'][1] + 0.1 * sk['u']))
    dsk = draw_figure(ctx, alive(d, t, 1.4)); cache['dad'] = dsk
    kn = dsk['fl'][0]; rrect(ctx, kn[0] - 11, kn[1] - 11, 22, 22, 6, hexc('#f2f2f2'), 0.95)   # knee brace
    line(ctx, [(DAD_X - 80, FL), (DAD_X - 50, FL - 150)], 5, hexc('#6a4a2a')); line(ctx, [(DAD_X - 58, FL - 150), (DAD_X - 40, FL - 146)], 5, hexc('#6a4a2a'))
    # the box: on the grass, then in dad's arms
    if not hold_box:
        crate(ctx, DAD_X + 110, FL, n=0)
    elif t < HAND + 0.3:
        crate(ctx, DAD_X + 60, FL - 84, n=gone, w=120, h=54)
    else:
        crate(ctx, LIDX, FL, n=8, w=150)
    if t > TURN + 0.4 and t < HAND: tear_drops(ctx, dsk, t - TURN - 0.4, rate=0.9, a=0.8)
    # the son
    if t < CLIMB:
        if t < TURN:
            x = kf(t, [(HOME, 1150), (TURN, 880)]); pose = walk_pose(t * 4.5, amp=0.6)
            s_ = son(x, FL, -1, pose=pose, mouth='flat', brow='sad')
        elif t < LAD_UP:
            s_ = son(880, FL, -1, pose=dict(STAND, head=0.1), mouth='flat', brow='sad')
            if t > TURN + 1.0: s_['mouth'] = 'smile'; s_['brow'] = 'up'
        else:   # lifts the ladder
            q = sstep(LAD_UP, LAD_UP + 0.8, t)
            x = lerp(880, 600, q); s_ = son(x, FL, -1, pose=dict(STAND, lean=0.2 * (1 - q)), mouth='smile', brow='up')
            top = lerp2((860, FL - 20), LAD_TOP, eio(q))
            s_['fa_t'] = (lambda sk: lerp2(sk['sh'], top, 0.7)); s_['ba_t'] = (lambda sk: lerp2(sk['sh'], top, 0.6))
        ssk = draw_figure(ctx, alive(s_, t, 0.3)); cache['son'] = ssk
    elif t < HAND:
        c = t - CLIMB
        if c < 0.5:
            p0 = (LAD_FOOT[0] + 40, FL); p1 = rung(4)
            q = eio(c / 0.5); p = lerp2(p0, p1, q)
            s_ = son(p[0] - 14, p[1], 1, pose=walk_pose(t * 6, amp=0.5, climb=0.8), mouth='smile', brow='up')
            s_['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] - 0.5 * sk['u']))
            draw_figure(ctx, alive(s_, t, 0.3))
        else:
            picker(ctx, t, c - 0.5, cache, 4, 0.0, key='son', per=0.6, plum0=0, box_x=DAD_X + 60, box_y=FL - 84)
    else:
        q = sstep(HAND, HAND + 0.4, t)
        s_ = son(lerp(590, 700, q), FL, -1, pose=dict(STAND, lean=0.06), mouth='smile', brow='up')
        if t < HAND + 0.9:
            s_['fa_t'] = (lambda sk: (640, FL - 120))
        s_['ba_t'] = (lambda sk: (sk['hip'][0] + 0.1 * sk['u'], sk['hip'][1] + 0.3 * sk['u']))
        ssk = draw_figure(ctx, alive(s_, t, 0.3)); cache['son'] = ssk
        # the new lid, propped on the full box beside dad
        lid_card(ctx, LIDX, FL - 140, 200, ["EAT WELL, DAD"], prog=sstep(HAND + 0.1, HAND + 0.9, t), rot=0.03)
        if t > HAND + 0.8:
            for j in range(5):
                ph = ((t - HAND) * 0.4 + j / 5) % 1
                heart(ctx, LIDX - 20 + 60 * math.sin(j * 2.1 + ph * 3), FL - 260 - ph * 180, 14, hexc('#ff6b8b'), (1 - ph) * 0.85)

# ------------------------------------------------------------------ camera + text
def keycam(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t <= t1:
            q = eio((t - t0) / (t1 - t0)); return tuple(lerp(x, y, q) for x, y in zip(a, b))
    return keys[-1][1:]

HOOK_CAM = [(0, 1.3, 590, 1160), (2.6, 1.42, 590, 1170), (3.2, 1.5, 460, 1270), (3.8, 1.9, 440, 1300), (A_END, 2.0, 440, 1300)]
OF_CAM = lambda t0, t1: [(t0, 1.32, 600, 1240), (t1, 1.4, 620, 1245)]
OR_CAM = lambda t0, t1: [(t0, 1.45, 560, 1180), (t1, 1.55, 570, 1180)]
NB_CAM = [(NOBOX, 1.3, 560, 1240), (LIDS_UP - 0.3, 1.45, 440, 1250), (LIDS_UP + 0.3, 1.7, 645, 1265), (DRIVE, 1.76, 645, 1265)]
DR_CAM = [(DRIVE, 1.2, 600, 1320), (HOME, 1.25, 600, 1320)]
HM_CAM = [(HOME, 1.2, 640, 1180), (TURN, 1.3, 620, 1210), (TURN + 0.4, 1.42, 610, 1230), (LAD_UP - 0.2, 1.42, 610, 1230), (LAD_UP + 0.3, 1.3, 600, 1180),
          (CLIMB + 0.4, 1.4, 540, 1170), (HAND - 0.2, 1.4, 520, 1180), (HAND + 0.3, 1.8, 500, 1260), (THESIS + 0.8, 1.8, 500, 1260), (THESIS + 3.0, 1.35, 540, 1210), (TOTAL, 1.3, 540, 1205)]

def cam(t):
    if t < A_END: return keycam(HOOK_CAM, t)
    for (kind, t0, t1, yr) in SEGS:
        if t0 <= t < t1: return keycam(OF_CAM(t0, t1) if kind == 'office' else OR_CAM(t0, t1), t)
    if t < DRIVE: return keycam(NB_CAM, t)
    if t < HOME: return keycam(DR_CAM, t)
    return keycam(HM_CAM, t)

SY = 1150

def texts(ctx, t, cache, M, z):
    def bub(key, lines, t0, t1, thought=False, fs=42, dx=0):
        if key in cache and cache[key] and t0 < t < t1:
            X, Y = M(*cache[key]['head']); hr = cache[key]['hr'] * z
            bubble(ctx, X + dx, Y - hr - 24, lines, sstep(t0, t0 + 0.15, t) * (1 - sstep(t1 - 0.2, t1, t)), fs=fs, thought=thought)
    if 5.2 < t < 7.6: bub('co', ["Your dad again?"], 6.0, 7.4, fs=40)
    if 8.9 < t < 10.4: bub('son', ["Thanks Dad,", "gotta run!"], 9.1, 10.3, fs=40)
    if NOBOX < t < DRIVE: bub('son', ["No box...?"], NOBOX + 0.8, LIDS_UP - 0.5, thought=True)
    if t > HOME:
        bub('dad', ["My knees said", "no this year."], TURN + 0.2, LAD_UP - 0.1, fs=40)
        bub('son', ["Hold the box, Dad."], CLIMB + 0.5, CLIMB + 1.6, fs=40)
    BH = 640 + 110 * sstep(THESIS, THESIS + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.05, 0.68); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    def lab(s, t0, t1, bg='#5a3a6a'):
        if t0 <= t < t1: label(ctx, s, FW / 2, 222, 42, '#fff3d0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)), bg=bg)
    lab("SUMMER 2016 · 5 AM", 0, A_END)
    captions(ctx, t, "EVERY SUMMER, BEFORE SUNRISE...", "HE PICKED PLUMS FOR HIS SON.", 0.15, 1.0, A_END - 0.75)
    for (kind, t0, t1, yr) in SEGS: lab(str(yr), t0, t1, bg='#2a5a8a' if kind == 'office' else '#5a3a6a')
    captions(ctx, t, "HE SHARED THEM AT WORK...", "AND NEVER READ THE LID.", 5.3, 6.0, 6.95)
    captions(ctx, t, "EVERY SUMMER, ONE BOX.", "THE LADDER GOT HARDER.", 7.7, 8.4, 12.55, col2='#ff8a7a')
    lab("JULY 2026", NOBOX, DRIVE, bg='#2a5a8a')
    captions(ctx, t, "THIS SUMMER, NO BOX CAME.", "", NOBOX + 0.1, NOBOX + 0.1, LIDS_UP - 0.2)
    captions(ctx, t, "", "HE FINALLY READ THE LIDS.", LIDS_UP, LIDS_UP, DRIVE - 0.4)
    captions(ctx, t, "HE DROVE HOME THAT NIGHT.", "", DRIVE + 0.05, DRIVE + 0.05, HOME - 0.65)
    lab("5 AM", HOME, THESIS - 0.3)
    captions(ctx, t, "DAD WAS UNDER THE TREE.", "HE COULDN'T CLIMB ANYMORE.", HOME + 0.1, HOME + 1.0, CLIMB - 0.65, col2='#ff8a7a')
    captions(ctx, t, "SO THIS TIME...", "THE SON CLIMBED.", CLIMB, CLIMB + 0.7, THESIS - 0.65)
    if t > THESIS - 0.1:
        thesis(ctx, t, THESIS, "HE PICKED FOR YOU FOR YEARS.", "ONE DAY,", "YOU PICK FOR THEM.", "Call the one who still sends you boxes.")

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < A_END: scene_hook(ctx, t, cache)
    elif t < NOBOX:
        for (kind, t0, t1, yr) in SEGS:
            if t0 <= t < t1:
                k = t - t0
                if kind == 'office': office_scene(ctx, t, k, yr, cache, t1 - t0)
                else:
                    gone = 0
                    orchard(ctx, t, 0.3, 30 - (4 if yr == 2024 else 0), yr)
                    ladder(ctx, LAD_FOOT, LAD_TOP)
                    crate(ctx, BOX_X, FL, n=5 + int(k / 0.9))
                    if yr == 2020: picker_hook_year(ctx, t, k, cache, 3, 0.8, back=True)
                    else: picker_hook_year(ctx, t, k, cache, 2, 1.0, back=True, wobble=2.5)
    elif t < DRIVE: scene_nobox(ctx, t, cache)
    elif t < HOME: scene_drive(ctx, t, cache)
    else: scene_home(ctx, t, cache)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    texts(ctx, t, cache, M, z)
    for c in CUTS:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

def picker_hook_year(ctx, t, k, cache, rung_i, grey, back=False, wobble=0.0):
    global PLUMS
    save = PLUMS[:]
    p = rung(rung_i)
    PLUMS = [(p[0] + 70, p[1] - 200), (p[0] + 100, p[1] - 170)] + save
    try:
        picker(ctx, t, k, cache, rung_i, grey, back=back, wobble=wobble, per=1.3)
    finally:
        PLUMS = save

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
