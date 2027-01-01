from kit import *

# SHE WALKED SO I COULD – 2010: two sisters, one pair of good shoes. The big sister puts them on the
# little one's feet, sends her down the SCHOOL road and walks the MARKET road in torn sandals.
# Montage: her sandals wear thin (2013 rain, 2017 dust, 2021 taped) while the little sister's path
# runs through school, university and a pharmacy. 2026: the little sister comes home in her white coat,
# kneels and puts the first new pair of shoes her sister ever owned on her tired feet; the path glows.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'sw', 15.0)
G = 1380                 # ground line
M_START = 7.3            # montage
C_START = 14.3           # 2026
YEARS = [(M_START, '2013'), (9.6, '2017'), (11.9, '2021')]
HOUSE_X0, HOUSE_X1 = 300, 580
STEP_X0, STEP_X1, STEP_H = 360, 540, 62
SHOE_PICK = 0.9; KNEEL_A = 1.9; SHOES_ON = 3.0; RUN_A = 3.9; LOOK_DOWN = 5.4; WALK_B = 6.3
ARRIVE_C = 16.9; KNEEL_C = 17.3; LID = 18.0; SANDALS_OFF = 18.7; NEW_ON = 19.4; FACE = 20.3; GOLD = 21.3; HUG = 23.2; THESIS_T = 24.8
BSC = hexc('#d9774a'); BSC2 = hexc('#b0694c')
LSC = hexc('#6fb7e0')
SHOE_RED = hexc('#d1342f'); NEW_SHOE = hexc('#e8b04a')
SAND = hexc('#3d8fd1'); SAND_D = hexc('#1f4f8a')
KNEELP = dict(lean=0.1, head=0.1, bl=(-0.05, 1.55), fl=(1.45, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))
KTALL = dict(lean=0.1, head=0.0, bl=(0.0, 1.57), fl=(0.05, 1.57), ba=(-0.12, 0.2), fa=(0.12, 0.25))
SIT = dict(lean=0.06, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))

def fit_text(ctx, s, x, y, size, col, a=1.0, maxw=960):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, x, y, size * min(1.0, maxw / max(1, w)), col, a)

def caps(ctx, t, q1, q2, t1, t2, tend, col2='#ffd27a'):
    a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.5, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.5, t))
    if q1: fit_text(ctx, q1, FW / 2, 330, 66, hexc('#ffffff'), a1)
    if q2: fit_text(ctx, q2, FW / 2, 425, 66, hexc(col2), a2)

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

# ------------------------------------------------------------------ props
def shoe(ctx, fp, f, u, col, a=1.0, shine=0.0):
    x0 = fp[0] - f * 0.1 * u; x1 = fp[0] + f * 0.38 * u
    xa = min(x0, x1); w = abs(x1 - x0)
    rrect(ctx, xa, fp[1] - 0.14 * u, w, 0.27 * u, 0.11 * u, col, a)
    rrect(ctx, xa, fp[1] + 0.07 * u, w, 0.07 * u, 0.03 * u, hexc('#f7f3ea'), a)
    circle(ctx, fp[0] + f * 0.08 * u, fp[1] - 0.06 * u, 0.045 * u, hexc('#ffffff'), a * 0.9)
    ctx.new_path(); ctx.arc(fp[0] + f * 0.25 * u, fp[1] - 0.04 * u, 0.06 * u, 0, 6.3); setc(ctx, hexc('#ffffff'), 0.35 * a); ctx.fill()
    if shine > 0:
        star(ctx, fp[0] + f * 0.28 * u, fp[1] - 0.16 * u, 0.16 * u * shine, hexc('#fff6d6'), a * shine)

def sandal(ctx, fp, f, u, wear=0.3, tape=False, a=1.0):
    th = 0.09 * u * (1 - 0.5 * wear)
    x0 = fp[0] - f * 0.08 * u; x1 = fp[0] + f * 0.36 * u; y = fp[1] + 0.13 * u
    if wear > 0.55:   # cracked sole
        xm = lerp(x0, x1, 0.55)
        line(ctx, [(x0, y), (xm - f * 0.02 * u, y)], th, SAND, a); line(ctx, [(xm + f * 0.02 * u, y + 0.01 * u), (x1, y)], th, SAND, a)
    else:
        line(ctx, [(x0, y), (x1, y)], th, SAND, a)
    if wear > 0.4 and not tape:   # snapped strap, one end hanging loose
        line(ctx, [(fp[0] + f * 0.02 * u, y - 0.02 * u), (fp[0] + f * 0.11 * u, fp[1] - 0.03 * u)], 0.045 * u, SAND_D, a)
        line(ctx, [(fp[0] + f * 0.27 * u, y - 0.02 * u), (fp[0] + f * 0.33 * u, fp[1] - 0.0 * u), (fp[0] + f * 0.4 * u, fp[1] + 0.03 * u)], 0.045 * u, SAND_D, a)
    else:
        line(ctx, [(fp[0] + f * 0.02 * u, y - 0.02 * u), (fp[0] + f * 0.13 * u, fp[1] - 0.04 * u), (fp[0] + f * 0.25 * u, y - 0.02 * u)], 0.045 * u, SAND_D, a)
    if tape:
        ctx.save(); ctx.translate(fp[0] + f * 0.17 * u, fp[1] + 0.03 * u); ctx.rotate(0.6 * f)
        rect(ctx, -0.06 * u, -0.035 * u, 0.12 * u, 0.07 * u, hexc('#eeeeea'), a); ctx.restore()

def footprint(ctx, x, y, s, col, a=1.0, f=1):
    if a <= 0.01: return
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.42); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(x + f * s * 1.35, y); ctx.scale(s * 0.55, s * 0.36); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()

def shoebox(ctx, x, y, s, a=1.0, lid=0.0, glow_a=0.0):
    """(x, y) = bottom centre"""
    rect(ctx, x - 0.6 * s, y - 0.5 * s, 1.2 * s, 0.5 * s, hexc('#f3efe6'), a)
    rect(ctx, x - 0.06 * s, y - 0.5 * s, 0.12 * s, 0.5 * s, hexc('#d1342f'), a)
    if glow_a > 0: glow(ctx, x, y - 0.6 * s, 1.1 * s, hexc('#ffd27a'), glow_a * a)
    ly = y - 0.5 * s - 0.5 * s * eout(lid); lx = x + 0.5 * s * eout(lid)
    ctx.save(); ctx.translate(lx, ly); ctx.rotate(0.5 * eout(lid))
    rect(ctx, -0.65 * s, -0.14 * s, 1.3 * s, 0.14 * s, hexc('#ffffff'), a); rect(ctx, -0.06 * s, -0.14 * s, 0.12 * s, 0.14 * s, hexc('#d1342f'), a)
    if lid < 0.5:
        for sx in (-1, 1):
            ctx.new_path(); ctx.save(); ctx.translate(sx * 0.17 * s, -0.2 * s); ctx.rotate(sx * 0.4); ctx.scale(0.18 * s, 0.09 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#d1342f'), a); ctx.fill()
    ctx.restore()

def basket(ctx, x, y, s, a=1.0):
    """(x, y) = handle top"""
    ctx.new_path(); ctx.arc(x, y + 0.45 * s, 0.38 * s, math.pi, 2 * math.pi); ctx.set_line_width(0.07 * s); setc(ctx, hexc('#8a5a32'), a); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - 0.5 * s, y + 0.45 * s); ctx.line_to(x + 0.5 * s, y + 0.45 * s); ctx.line_to(x + 0.38 * s, y + 0.95 * s); ctx.line_to(x - 0.38 * s, y + 0.95 * s); ctx.close_path()
    setc(ctx, hexc('#c08a4e'), a); ctx.fill()
    for k in range(3): line(ctx, [(x - 0.45 * s + k * 0.02 * s, y + 0.6 * s + k * 0.12 * s), (x + 0.45 * s - k * 0.03 * s, y + 0.6 * s + k * 0.12 * s)], 0.03 * s, hexc('#8a5a32'), a * 0.8)
    for k, c in enumerate(('#e0533a', '#7fbf4d', '#f2c14e')): circle(ctx, x - 0.25 * s + k * 0.25 * s, y + 0.4 * s, 0.13 * s, hexc(c), a)

# ------------------------------------------------------------------ world (2010 / 2026)
LS_PRINTS = [(770 + i * 48, G + 30 + (9 if i % 2 else -5)) for i in range(10)]
BS_PRINTS = [(320 - i * 52, G + 38 + (9 if i % 2 else -5)) for i in range(9)]

def world(ctx, t, late):
    if not late:
        vgrad(ctx, 300, G, hexc('#34447e'), hexc('#ffc18a'), -600, 1700)
        sun = (930, 1200); sc = hexc('#ffe7b0')
    else:
        vgrad(ctx, 300, G, hexc('#3a2a66'), hexc('#ff9a5a'), -600, 1700)
        sun = (900, 1215); sc = hexc('#ffb36b')
    glow(ctx, sun[0], sun[1], 300, sc, 0.55); circle(ctx, sun[0], sun[1], 58, sc, 0.95)
    for (x, y, s_) in ((180, 900, 60), (760, 960, 48), (1050, 860, 40)):
        ctx.new_path(); cloud(ctx, x + 6 * math.sin(t * 0.2), y, s_, 0.5, hexc('#ffe9d6') if not late else hexc('#ffc7a8'))
    ctx.new_path(); mountains(ctx, G - 60, hexc('#6a5a8a') if late else hexc('#7a7fae'), [(-300, G - 150), (60, G - 250), (330, G - 170), (640, G - 280), (980, G - 180), (1300, G - 240), (1600, G - 150)], snow=False, a=0.85)
    rect(ctx, -600, G - 70, 2300, 70, hexc('#5f7f45') if not late else hexc('#66603f'))
    # far school (right) and market stalls (left)
    rect(ctx, 960, G - 150, 120, 90, hexc('#c8d0e0')); ctx.new_path(); ctx.move_to(948, G - 150); ctx.line_to(1020, G - 192); ctx.line_to(1092, G - 150); ctx.close_path(); setc(ctx, hexc('#8d4a3a')); ctx.fill()
    line(ctx, [(1020, G - 192), (1020, G - 232)], 3, hexc('#333333')); rect(ctx, 1020, G - 232, 22, 13, hexc('#d1342f'))
    for k in range(3):
        x = 70 + k * 72; rect(ctx, x, G - 125, 58, 55, hexc('#a8744a')); ctx.new_path(); ctx.move_to(x - 8, G - 125); ctx.line_to(x + 29, G - 152); ctx.line_to(x + 66, G - 125); ctx.close_path(); setc(ctx, hexc(['#d1342f', '#e9a23b', '#3d7cc4'][k])); ctx.fill()
    # house
    wc = hexc('#e3cfaa') if not late else hexc('#cdb28c')
    rect(ctx, HOUSE_X0, G - 290, HOUSE_X1 - HOUSE_X0, 290, wc)
    ctx.new_path(); ctx.move_to(HOUSE_X0 - 40, G - 290); ctx.line_to((HOUSE_X0 + HOUSE_X1) / 2, G - 405); ctx.line_to(HOUSE_X1 + 40, G - 290); ctx.close_path(); setc(ctx, hexc('#7a3e2e')); ctx.fill()
    if late:
        rect(ctx, 380, G - 360, 56, 36, hexc('#9a6a4a')); rect(ctx, 480, G - 338, 44, 28, hexc('#5a4a3a'))
    rect(ctx, 400, G - 200, 80, 200 - STEP_H, hexc('#5a3a26'))
    circle(ctx, 466, G - 120, 5, hexc('#d9a441'))
    rrect(ctx, 318, G - 230, 58, 58, 6, hexc('#ffd98a') if late else hexc('#9fc3e6'))
    line(ctx, [(347, G - 230), (347, G - 172)], 4, hexc('#5a3a26')); line(ctx, [(318, G - 201), (376, G - 201)], 4, hexc('#5a3a26'))
    if late: glow(ctx, 347, G - 201, 80, hexc('#ffcf70'), 0.35)
    rect(ctx, STEP_X0, G - STEP_H, STEP_X1 - STEP_X0, STEP_H, hexc('#9a8a78')); rect(ctx, STEP_X0, G - STEP_H, STEP_X1 - STEP_X0, 6, hexc('#bcae9c'))
    # signpost
    px = 900
    line(ctx, [(px, G), (px, G - 330)], 8, hexc('#6a4a30'))
    for (y, s, dirn, col) in ((G - 305, "SCHOOL", 1, '#2e7d5b'), (G - 255, "MARKET", -1, '#8a5a3a')):
        ctx.new_path(); w = 115
        ctx.move_to(px, y - 18); ctx.line_to(px + dirn * w, y - 18); ctx.line_to(px + dirn * (w + 18), y); ctx.line_to(px + dirn * w, y + 18); ctx.line_to(px, y + 18)
        ctx.close_path(); setc(ctx, hexc(col)); ctx.fill()
        text_center(ctx, s, px + dirn * 56, y + 9, 24, (1, 1, 1, 1), 1.0, shadow=False)
    # ground: grass, the road, a lane toward the viewer
    vgrad(ctx, G, 2300, hexc('#6f9a4e') if not late else hexc('#6f7a45'), hexc('#3f5f32'), -600, 1700)
    road = hexc('#c9a06e') if not late else hexc('#b38c64')
    rect(ctx, -600, G, 2300, 78, road)
    ctx.new_path(); ctx.move_to(380, G + 70); ctx.line_to(520, G + 70); ctx.line_to(820, 2300); ctx.line_to(-40, 2300); ctx.close_path(); setc(ctx, road); ctx.fill()
    rnd = random.Random(8)
    for i in range(40):
        x = rnd.uniform(-300, 1400); y = rnd.uniform(G + 10, 2200); s_ = rnd.uniform(5, 12)
        ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(s_, s_ * 0.5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8a6e4a'), 0.5); ctx.fill()
    for i in range(46):
        x = rnd.uniform(-300, 1400); y = rnd.uniform(G + 100, 2200)
        if -40 + (y - G) * 0.2 < x - 380 + (y - G) * 0.3 < 160 + (y - G) * 0.45: continue
        for k in range(4): line(ctx, [(x + k * 7, y), (x + k * 7 + rnd.uniform(-10, 10), y - rnd.uniform(18, 34))], 3.5, hexc('#4f7a35'), 0.9)
        if i % 3 == 0:
            fc = hexc(['#ffffff', '#ffd24a', '#ff8fa3'][i % 9 // 3])
            for k in range(5): circle(ctx, x + 14 + 7 * math.cos(k * 1.256), y - 36 + 7 * math.sin(k * 1.256), 5, fc)
            circle(ctx, x + 14, y - 36, 4, hexc('#e9a23b'))
    rect(ctx, -600, G, 2300, 4, hexc('#8e6a44'))

def world_prints(ctx, t, late):
    # little sister's shoe prints toward SCHOOL, big sister's sandal prints toward MARKET
    if not late:
        for (x, y) in LS_PRINTS:
            if t > RUN_A and ls_a_x(t) > x + 20: footprint(ctx, x, y, 9, hexc('#7a5a3a'), 0.55, 1)
        for (x, y) in BS_PRINTS:
            if t > WALK_B and bs_a_x(t) < x - 20: footprint(ctx, x, y, 10, hexc('#7a5a3a'), 0.45, -1)
    else:
        for i, (x, y) in enumerate(LS_PRINTS):
            q = sstep(GOLD + i * 0.12, GOLD + i * 0.12 + 0.3, t)
            footprint(ctx, x, y, 9, mixc(hexc('#7a5a3a'), hexc('#ffd27a'), q), 0.45 + 0.55 * q, 1)
            if q > 0: glow(ctx, x, y, 34, hexc('#ffd27a'), 0.45 * q)
        for i, (x, y) in enumerate(BS_PRINTS):
            q = sstep(GOLD + i * 0.12, GOLD + i * 0.12 + 0.3, t)
            footprint(ctx, x, y, 10, mixc(hexc('#7a5a3a'), hexc('#ffd27a'), q), 0.4 + 0.6 * q, -1)
            if q > 0: glow(ctx, x, y, 36, hexc('#ffd27a'), 0.45 * q)

# ------------------------------------------------------------------ 2010 people
def ls_a_x(t): return kf(t, [(RUN_A, 740), (RUN_A + 1.8, 1300)])
def bs_a_x(t):
    if t < SHOE_PICK + 0.6: return 585
    if t < WALK_B: return kf(t, [(SHOE_PICK + 0.6, 585), (KNEEL_A, 645)])
    return kf(t, [(WALK_B, 645), (M_START + 0.2, 60)])

def people_a(ctx, t, bubbles):
    # little sister
    x = ls_a_x(t); u = 38
    if t < RUN_A:
        pose = dict(STAND); hop = 0
        if t > SHOES_ON + 0.1: hop = abs(math.sin((t - SHOES_ON) * 8)) * 14
        d = fig(x, G - hop, u, -1, pose, t, 2, coat=LSC, skirt=True, skirt_len=0.2, hair=('pony', hexc('#3a2418')), brow='up',
                mouth='o' if SHOES_ON < t < SHOES_ON + 0.6 else 'smile')
        if t > SHOES_ON + 0.3: d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
    else:
        k = t - RUN_A
        d = fig(x, G, u, 1, run_pose(t * 9), t, 2, coat=LSC, skirt=True, skirt_len=0.2, hair=('pony', hexc('#3a2418')), brow='up', mouth='smile')
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.4 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
    sk = draw_figure(ctx, d)
    if t > SHOES_ON - 0.05:
        for key in ('bl', 'fl'): shoe(ctx, sk[key][1], sk['f'], u, SHOE_RED, 1.0, shine=sstep(SHOES_ON, SHOES_ON + 0.2, t) * (1 - sstep(SHOES_ON + 0.5, SHOES_ON + 0.9, t)))
        if SHOES_ON < t < SHOES_ON + 0.8: burst(ctx, sk['bl'][1][0], sk['bl'][1][1] - 10, (t - SHOES_ON) / 0.8, 0.8)
    if t > RUN_A:   # school bag
        sh, hp = sk['sh'], sk['hip']; bx = lerp(sh[0], hp[0], 0.4) - 0.3 * u; by = lerp(sh[1], hp[1], 0.4)
        rrect(ctx, bx - 0.28 * u, by - 0.3 * u, 0.45 * u, 0.6 * u, 0.1 * u, hexc('#2f6fd0'))
    if SHOES_ON + 0.4 < t < RUN_A + 0.6:
        a = sstep(SHOES_ON + 0.4, SHOES_ON + 0.55, t) * (1 - sstep(RUN_A + 0.4, RUN_A + 0.6, t))
        bubbles.append(((sk['head'][0] - 60, sk['head'][1]), ["I'll study hard!"], a, False))
    # big sister
    x = bs_a_x(t); u = 54; f = -1
    if t < SHOE_PICK + 0.6:
        lean = 0.55 * sstep(0.2, SHOE_PICK, t) * (1 - sstep(SHOE_PICK + 0.2, SHOE_PICK + 0.6, t))
        pose = dict(STAND, lean=lean, head=0.1); f = -1
        d = fig(x, G, u, f, pose, t, 5, coat=BSC, skirt=True, skirt_len=0.2, hair=('pony', hexc('#2a1a12')), brow='flat')
        if t > 0.2: d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.3 * u, 495, sstep(0.3, SHOE_PICK, t)), lerp(sk['sh'][1] + 1.0 * u, G - STEP_H - 8, sstep(0.3, SHOE_PICK, t) * (1 - sstep(SHOE_PICK + 0.2, SHOE_PICK + 0.6, t)))))
    elif t < KNEEL_A:
        f = 1
        d = fig(x, G, u, f, walk_pose(t * 6, amp=0.5), t, 5, coat=BSC, skirt=True, skirt_len=0.2, hair=('pony', hexc('#2a1a12')), brow='flat')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * u, sk['sh'][1] + 0.7 * u))
    elif t < SHOES_ON + 0.6:
        f = 1
        q = sstep(KNEEL_A, KNEEL_A + 0.4, t)
        d = fig(x, G, u, f, lerp_pose(dict(STAND), KNEELP, q), t, 5, coat=BSC, skirt=True, skirt_len=0.1, hair=('pony', hexc('#2a1a12')), brow='flat', mouth='smile')
        d['pose']['lean'] = 0.35 * q
        d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.6 * u, 730, q), lerp(sk['sh'][1] + 0.7 * u, G - 10, q)))
        d['ba_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.3 * u, 712, q), lerp(sk['sh'][1] + 0.9 * u, G - 14, q)))
    elif t < WALK_B:
        f = 1
        q = 1 - sstep(SHOES_ON + 0.6, SHOES_ON + 1.0, t)
        d = fig(x, G, u, f, lerp_pose(dict(STAND, head=0.0), KNEELP, q), t, 5, coat=BSC, skirt=True, skirt_len=0.2 - 0.1 * q, hair=('pony', hexc('#2a1a12')),
                brow='up', mouth='smile')
        if RUN_A + 0.2 < t < LOOK_DOWN:   # waves her off
            w = math.sin(t * 10) * 0.25
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * u, sk['sh'][1] - (1.0 + w) * u))
        if t >= LOOK_DOWN:   # looks down at her own torn sandals
            d['pose']['head'] = 0.5 * sstep(LOOK_DOWN, LOOK_DOWN + 0.3, t); d['brow'] = 'sad'; d['mouth'] = 'flat'
    else:
        f = -1
        d = fig(x, G, u, f, walk_pose(t * 6.5, amp=0.7), t, 5, coat=BSC, skirt=True, skirt_len=0.2, hair=('pony', hexc('#2a1a12')), brow='flat', mouth='smile')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + f * 0.15 * u, sk['sh'][1] + 0.9 * u))
    sk = draw_figure(ctx, d)
    for key in ('bl', 'fl'): sandal(ctx, sk[key][1], sk['f'], u, 0.6, False)
    if SHOE_PICK <= t < SHOES_ON:   # carrying the shoes
        h = sk['hand_f']
        for j in (0, 1): shoe(ctx, (h[0] - 6 + j * 14, h[1] + 8 + j * 3), 1, 38, SHOE_RED)
    elif t < SHOE_PICK:
        for j in (0, 1): shoe(ctx, (470 + j * 34, G - STEP_H - 5), 1, 38, SHOE_RED)
    if t >= WALK_B - 0.3:
        h = sk['hand_f']; basket(ctx, h[0], h[1] - 4, 0.9 * u, sstep(WALK_B - 0.3, WALK_B, t))
    elif t < WALK_B - 0.3:
        basket(ctx, 330, G - 52, 0.9 * 54)

# ------------------------------------------------------------------ montage (screen space)
PT = (40, 680, 1000, 500)        # top panel: her path
PB = (40, 1205, 1000, 560)       # bottom panel: her sister's feet

def yidx(t):
    i = 0
    for k, (t0, _) in enumerate(YEARS):
        if t >= t0: i = k
    return i

def panel_clip(ctx, P):
    x, y, w, h = P
    ctx.new_path(); r = 28
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); ctx.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi); ctx.close_path()

def montage(ctx, t):
    yi = yidx(t); t0 = YEARS[yi][0]; t1 = YEARS[yi + 1][0] if yi + 1 < len(YEARS) else C_START
    fa = sstep(t0, t0 + 0.25, t) * (1 - sstep(t1 - 0.2, t1, t)) if yi > 0 else (1 - sstep(t1 - 0.2, t1, t))
    vgrad(ctx, 0, FH, hexc('#0b0d18'), hexc('#05060c'))
    # ---------- top: little sister's path
    ctx.save(); panel_clip(ctx, PT); ctx.clip()
    x, y, w, h = PT; gy = y + h - 70
    sky = [('#8fc3ec', '#e7f2fb'), ('#f6c47c', '#fff0d2'), ('#9fb6e0', '#e9eefa')][yi]
    vgrad(ctx, y, gy, hexc(sky[0]), hexc(sky[1]))
    rect(ctx, x, gy, w, h, hexc('#c49a6c'))
    sp = (t - M_START) * 150
    for i in range(7):   # trees scroll left (she walks right)
        tx = x + ((i * 230 - sp) % 1600) - 200
        line(ctx, [(tx, gy), (tx, gy - 120)], 12, hexc('#6a4a30')); circle(ctx, tx, gy - 150, 55, hexc('#5f9a4e')); circle(ctx, tx + 30, gy - 125, 40, hexc('#4f8a3e'))
    for i in range(14):   # her footprints scroll
        fx = x + ((i * 80 - sp) % 1200) - 100
        if fx < 470: footprint(ctx, fx, gy + 30 + (8 if i % 2 else -4), 10, hexc('#7a5a3a'), 0.6, 1)
    # building she walks toward
    bx = 700; bw = 300
    bc = ['#e9d8b4', '#c9ccd8', '#f2f4f7'][yi]
    rect(ctx, bx, gy - 280, bw, 280, hexc(bc))
    for k in range(3): rect(ctx, bx + 30 + k * 90, gy - 220, 56, 60, hexc('#9fc3e6'))
    rect(ctx, bx + 120, gy - 120, 60, 120, hexc('#5a3a26'))
    sign, scol = [("SCHOOL", '#2e7d5b'), ("UNIVERSITY", '#7a2e3a'), ("PHARMACY", '#2e8a5a')][yi]
    label(ctx, sign, bx + bw / 2, gy - 300, 40, '#ffffff', 1.0, bg=scol)
    if yi == 2:   # green cross
        rect(ctx, bx + bw - 60, gy - 260, 14, 40, hexc('#2ecc71')); rect(ctx, bx + bw - 73, gy - 247, 40, 14, hexc('#2ecc71'))
    u = [46, 52, 56][yi]; coat = [hexc('#2a3f7a'), hexc('#7a2e3a'), hexc('#f2f4f7')][yi]
    d = fig(470, gy, u, 1, walk_pose(t * 6.5, amp=0.7), t, 7, coat=coat, skirt=True, skirt_len=0.25 if yi == 2 else 0.15, hair=('pony', hexc('#3a2418')), brow='up', mouth='smile')
    if yi == 1: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    sk = draw_figure(ctx, d)
    for key in ('bl', 'fl'): shoe(ctx, sk[key][1], 1, u, [SHOE_RED, hexc('#3a3a44'), hexc('#ffffff')][yi])
    if yi == 0:
        sh, hp = sk['sh'], sk['hip']; bxp = lerp(sh[0], hp[0], 0.4) - 0.3 * u; byp = lerp(sh[1], hp[1], 0.4)
        rrect(ctx, bxp - 0.3 * u, byp - 0.32 * u, 0.48 * u, 0.62 * u, 0.1 * u, hexc('#2f6fd0'))
    elif yi == 1:
        hnd = sk['hand_f']
        for k, c in enumerate(('#d1342f', '#3d7cc4', '#e9a23b')): rect(ctx, hnd[0] - 14, hnd[1] - 30 + k * 11, 38, 10, hexc(c))
    else:
        sh, hp = sk['sh'], sk['hip']; bp_ = lerp2(hp, sh, 0.62)
        rect(ctx, bp_[0] + 0.05 * u, bp_[1] - 0.08 * u, 0.2 * u, 0.2 * u, hexc('#2ecc71'))
    ctx.restore()
    # ---------- bottom: big sister's feet on the market road
    ctx.save(); panel_clip(ctx, PB); ctx.clip()
    x, y, w, h = PB; gy = y + h - 110
    bg = [('#5a6a86', '#8a9ab0'), ('#d99a5a', '#f2c88a'), ('#3a3f5a', '#6a6f8a')][yi]
    vgrad(ctx, y, gy, hexc(bg[0]), hexc(bg[1]))
    rect(ctx, x, gy, w, h, hexc(['#6a5a48', '#c49a6c', '#5a5048'][yi]))
    sp = (t - M_START) * 170
    for i in range(6):   # market stalls scroll right (she walks left)
        sx = x + ((i * 300 + sp) % 1800) - 400
        rect(ctx, sx, gy - 190, 190, 130, hexc('#a8744a'), 0.8)
        for k in range(5): rect(ctx, sx + k * 38, gy - 230, 38, 40, hexc(['#d1342f', '#f2f2f2'][k % 2]), 0.85)
        for k in range(4): circle(ctx, sx + 30 + k * 42, gy - 75, 16, hexc(['#e0533a', '#7fbf4d', '#f2c14e', '#e9a23b'][k]), 0.9)
    cx = 560; ph = t * 7.0
    rect(ctx, x, y, w, 60, BSC2)   # her skirt hem across the top
    for k in range(12): rect(ctx, x + k * 90, y + 52, 50, 10, mixc(BSC2, hexc('#000000'), 0.3))
    slow = 1.0 if yi < 2 else 0.8
    for leg_ph, col in ((ph + math.pi, BODY_B), (ph, BODY)):
        fx = cx + 110 * math.sin(leg_ph * slow); lift = 60 * max(0, -math.cos(leg_ph * slow))
        fy = gy - 18 - lift
        hip = (cx + 0.25 * (fx - cx), y - 40)
        knee = ((hip[0] + fx) / 2 - 40, (hip[1] + fy) / 2)
        line(ctx, [hip, knee, (fx, fy)], 38, col)
        line(ctx, [(fx, fy), (fx - 70, fy + 4)], 34, col)
        sandal(ctx, (fx, fy), -1, 230, [0.35, 0.6, 0.85][yi], tape=(yi == 2))
        if lift < 2 and yi == 0:   # splash
            for k in range(5): circle(ctx, fx - 30 + k * 18, gy + 6 - 10 * math.sin(k), 4, hexc('#cfe6ff'), 0.6)
        if lift < 4 and yi == 1:   # dust
            for k in range(4): circle(ctx, fx + 40 + k * 22, gy - 10 - k * 8, 14 + k * 5, hexc('#e8c89a'), 0.35)
    if yi == 0:   # rain
        rnd = random.Random(3)
        for i in range(70):
            rx = x + rnd.uniform(0, w + 200); ry = y + ((rnd.uniform(0, h) + t * 900) % h)
            line(ctx, [(rx, ry), (rx - 10, ry + 34)], 2.5, hexc('#cfe6ff'), 0.55)
        for k in range(3): ctx.new_path(); ctx.save(); ctx.translate(x + 200 + k * 300, gy + 50); ctx.scale(110, 14); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#9fb6d0'), 0.5); ctx.fill()
    ctx.restore()
    for P in (PT, PB):
        panel_clip(ctx, P); ctx.set_line_width(6); setc(ctx, hexc('#f6f1d0'), 0.9); ctx.stroke()
    # crossfade between years
    if fa < 1:
        ctx.new_path(); ctx.rectangle(0, 640, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - fa); ctx.fill()

# ------------------------------------------------------------------ 2026 people
def ls_c(t):
    if t < ARRIVE_C: return kf(t, [(C_START, 1090), (C_START + 0.7, 990), (ARRIVE_C, 630)]), True
    return kf(t, [(ARRIVE_C, 630), (KNEEL_C + 0.3, 604), (HUG - 0.1, 604), (HUG + 0.5, 562)]), False

def people_c(ctx, t, bubbles):
    # big sister on the doorstep
    u = 58; hipy = G - STEP_H + 2
    face = sstep(FACE, FACE + 0.4, t) * (1 - sstep(HUG - 0.2, HUG + 0.1, t))
    hug = sstep(HUG, HUG + 0.5, t)
    pose = dict(SIT, head=0.25 * sstep(KNEEL_C, KNEEL_C + 0.4, t) * (1 - face) - 0.1 * face)
    pose['lean'] = 0.06 + 0.35 * face + 0.3 * hug
    d = fig(440, G, u, 1, pose, t, 5, coat=BSC2, skirt=True, skirt_len=0.2, hair=('bun', hexc('#3a2a20')), brow='flat', mouth='flat', hip=(440, hipy))
    d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.85 * sk['u'], sk['hip'][1] - 0.12 * sk['u']))
    d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], sk['hip'][1] - 0.08 * sk['u']))
    if t > ARRIVE_C - 0.3: d['brow'] = 'up'; d['mouth'] = 'o' if t < NEW_ON + 0.4 else 'smile'
    if face > 0:
        d['brow'] = 'sad'; d['mouth'] = 'sad'
        d['fa_t'] = (lambda sk: (sk['head'][0] + 0.35 * sk['u'], sk['head'][1] + 0.3 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['head'][0] + 0.15 * sk['u'], sk['head'][1] + 0.45 * sk['u']))
    if hug > 0:
        d['brow'] = 'sad'; d['mouth'] = 'smile'; d['eyes_closed'] = True
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.25 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 1.15 * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
    bsk = draw_figure(ctx, d)
    basket(ctx, 330, G - 52, 0.9 * 54)
    on = sstep(NEW_ON, NEW_ON + 0.25, t)
    for key in ('bl', 'fl'):
        fp = bsk[key][1]
        if t < SANDALS_OFF: sandal(ctx, fp, 1, u, 0.85, True)
        if on > 0: shoe(ctx, fp, 1, u, NEW_SHOE, on, shine=sstep(NEW_ON, NEW_ON + 0.2, t) * (1 - sstep(NEW_ON + 0.8, NEW_ON + 1.4, t)))
    if t >= SANDALS_OFF:   # the old taped sandals, set aside
        q = sstep(SANDALS_OFF, SANDALS_OFF + 0.4, t)
        for j, (fx, fy) in enumerate([(352, G + 14), (388, G + 24)]):
            sx = lerp(bsk['bl'][1][0] if j == 0 else bsk['fl'][1][0], fx, q); sy = lerp(bsk['fl'][1][1], fy, q)
            sandal(ctx, (sx, sy - 0.13 * u), 1, u, 0.85, True)
    if NEW_ON < t < NEW_ON + 0.9: burst(ctx, bsk['fl'][1][0] + 12, bsk['fl'][1][1] - 8, (t - NEW_ON) / 0.9, 1.2)
    if face > 0.3 and t < HUG: tear_drops(ctx, bsk, t - FACE, rate=1.4)
    if hug > 0.4: tear_drops(ctx, bsk, t - HUG, rate=0.8, a=0.8)
    # little sister, white coat, with the box
    x, walking = ls_c(t); u2 = 56
    if walking:
        d = fig(x, G, u2, -1, walk_pose(t * 6, amp=0.6), t, 2, coat=hexc('#f2f4f7'), skirt=True, skirt_len=0.35, hair=('pony', hexc('#3a2418')), brow='up', mouth='smile')
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.55 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
    else:
        q = sstep(KNEEL_C, KNEEL_C + 0.4, t)
        tall = sstep(HUG - 0.1, HUG + 0.4, t)
        pose = lerp_pose(lerp_pose(dict(STAND), KNEELP, q), KTALL, tall)
        pose['lean'] = 0.75 * q * (1 - tall) + 0.35 * tall
        d = fig(x, G, u2, -1, pose, t, 2, coat=hexc('#f2f4f7'), skirt=False, hair=('pony', hexc('#3a2418')), brow='up', mouth='smile')
        if t < NEW_ON + 0.6:
            d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.75 * sk['u'], 512, q), lerp(sk['sh'][1] + 0.55 * sk['u'], G - 28, q)))
            d['ba_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.55 * sk['u'], 495, q), lerp(sk['sh'][1] + 0.75 * sk['u'], G - 22, q)))
        elif tall > 0:
            d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.6 * sk['u'], 470, tall), lerp(sk['sh'][1] + 0.5 * sk['u'], sk['sh'][1] + 0.15 * sk['u'], tall)))
            d['ba_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.5 * sk['u'], 480, tall), lerp(sk['sh'][1] + 0.6 * sk['u'], sk['sh'][1] - 0.1 * sk['u'], tall)))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
            d['brow'] = 'sad' if t > FACE else 'up'
        if tall > 0: d['eyes_closed'] = True; d['mouth'] = 'smile'
    lsk = draw_figure(ctx, d)
    for key in ('bl', 'fl'): shoe(ctx, lsk[key][1], -1, u2, hexc('#2a2a33'))
    sh, hp = lsk['sh'], lsk['hip']; bp_ = lerp2(hp, sh, 0.62)
    rect(ctx, bp_[0] - 0.25 * u2, bp_[1] - 0.08 * u2, 0.2 * u2, 0.2 * u2, hexc('#2ecc71'))
    # the box
    ba = 1 - sstep(NEW_ON - 0.25, NEW_ON, t)
    if ba > 0:
        hx = (lsk['hand_f'][0] + lsk['hand_b'][0]) / 2; hy = max(lsk['hand_f'][1], lsk['hand_b'][1]) + 6
        if not walking: hy = min(hy, G - 4)
        shoebox(ctx, hx, hy, 0.95 * u2, ba, lid=sstep(LID, LID + 0.5, t), glow_a=0.7 * sstep(LID + 0.2, LID + 0.6, t))
    if FACE + 0.5 < t < HUG - 0.1:
        a = sstep(FACE + 0.5, FACE + 0.7, t) * (1 - sstep(HUG - 0.3, HUG - 0.1, t))
        bubbles.append((lsk['head'], ["You walked,", "so I could."], a, False))
    if t > HUG + 0.4:
        for k in range(5):
            ph = ((t - HUG) * 0.45 + k / 5) % 1
            heart(ctx, 515 + 40 * math.sin(k * 2 + ph * 4), G - 220 - ph * 160, 13, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(HUG + 0.4, HUG + 0.9, t))

# ------------------------------------------------------------------ camera
CAM_A = [(0, 1.4, 640, 1137), (1.3, 1.55, 690, 1150), (3.6, 1.55, 700, 1150), (4.5, 1.4, 660, 1137), (5.2, 1.4, 660, 1137),
         (5.7, 4.0, 645, 1368), (6.4, 4.0, 645, 1368), (6.9, 1.4, 480, 1137), (7.3, 1.4, 460, 1137)]
CAM_C = [(C_START, 1.4, 660, 1137), (ARRIVE_C, 1.4, 620, 1137), (KNEEL_C + 0.4, 1.9, 520, 1250), (FACE + 0.3, 1.9, 520, 1250),
         (GOLD, 1.3, 560, 1150), (HUG + 1.2, 1.3, 560, 1150), (THESIS_T + 0.8, 1.2, 580, 1120), (30, 1.2, 580, 1120)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    bubbles = []
    if M_START <= t < C_START:
        montage(ctx, t); z, cx, cy = 1.0, 540, 1060
    else:
        late = t >= C_START
        z, cx, cy = cam(CAM_C if late else CAM_A, t)
        ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
        world(ctx, t, late)
        world_prints(ctx, t, late)
        if late: people_c(ctx, t, bubbles)
        else: people_a(ctx, t, bubbles)
        ctx.restore()
        if C_START <= t < C_START + 0.3:   # cut-in from the montage
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - sstep(C_START, C_START + 0.3, t)); ctx.fill()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.94); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.78); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # year labels
    label(ctx, "2010", FW / 2, 560, 46, '#ffe9b0', 1 - sstep(M_START - 0.3, M_START, t))
    if M_START <= t < C_START:
        yi = yidx(t); t0 = YEARS[yi][0]; t1 = YEARS[yi + 1][0] if yi + 1 < len(YEARS) else C_START
        label(ctx, YEARS[yi][1], FW / 2, 560, 46, '#ffe9b0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)))
    label(ctx, "2026", FW / 2, 560, 46, '#ffe9b0', sstep(C_START, C_START + 0.2, t) * (1 - sstep(KNEEL_C, KNEEL_C + 0.3, t)))
    # captions (top band only)
    caps(ctx, t, "ONE PAIR OF GOOD SHOES.", "TWO SISTERS.", 0.0, 0.9, 4.3)
    caps(ctx, t, "SHE TOOK THE MARKET ROAD...", "...IN TORN SANDALS.", 4.7, 5.6, M_START - 0.45)
    caps(ctx, t, "HER SANDALS WORE THIN...", "...SO HER SISTER COULD GO FAR.", M_START + 0.2, M_START + 1.2, C_START - 0.5)
    caps(ctx, t, "16 YEARS LATER...", "SHE CAME HOME WITH A BOX.", C_START + 0.2, C_START + 1.0, NEW_ON - 0.2)
    caps(ctx, t, "SHE NEVER OWNED NEW SHOES.", "UNTIL TODAY.", NEW_ON + 0.2, NEW_ON + 1.2, THESIS_T - 0.5)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "SOMEONE WALKED BAREFOOT", "SO YOU COULD", "RUN.", "Tag the sibling who paid your way.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
