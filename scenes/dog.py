from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'dg', 15.0)
U = 60
FLOOR = 1350
WALLX = 640          # house right wall (door)
BOYC = hexc('#3d7cc4')
ARR = [(0.0, 'AGE 7', 'bus', 0.5), (2.8, 'AGE 12', 'bus', 0.7), (5.4, 'AGE 16', 'car', 0.92)]
LEAVE = 8.0
DAYS = [(10.8, 'FALL'), (12.4, 'WINTER'), (14.0, 'SPRING'), (15.6, '3 YEARS LATER')]
HOME = 18.8

def season(t):
    if t < 10.8: return 'summer'
    if t < 12.4: return 'fall'
    if t < 14.0: return 'winter'
    if t < 15.6: return 'spring'
    return 'summer'

def boy_scale(t):
    if t < 2.8: return 0.5
    if t < 5.4: return 0.7
    if t < 10.8: return 0.92
    return 1.0

def dog(ctx, x, g, s, f, t, mode='stand', wag=1.0, grey=0.0, a=1.0, lift=0.0, ears=0.0):
    col = mixc(hexc('#d9a24a'), hexc('#cbb79a'), grey * 0.5)
    dark = hexc('#a8742e')
    ctx.save(); ctx.translate(x, g); ctx.scale(f * s, s)
    if mode == 'lie':
        ctx.new_path(); ctx.save(); ctx.translate(0, -16); ctx.scale(46, 15); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
        line(ctx, [(30, -6), (62, -4)], 7, col, a); line(ctx, [(-30, -6), (-10, -2)], 7, col, a)
        hx, hy = 48, -22 - 10 * lift
    elif mode == 'sit':
        ctx.save(); ctx.rotate(-0.55); ctx.new_path(); ctx.save(); ctx.translate(-6, -30); ctx.scale(40, 18); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill(); ctx.restore()
        line(ctx, [(18, -36), (20, 0)], 7, col, a); line(ctx, [(10, -34), (8, 0)], 7, dark, a)
        ctx.new_path(); ctx.save(); ctx.translate(-26, -14); ctx.scale(20, 14); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
        hx, hy = 30, -78
    elif mode == 'jump':
        ctx.save(); ctx.translate(-20, -20); ctx.rotate(-0.7)
        ctx.new_path(); ctx.save(); ctx.translate(36, 0); ctx.scale(42, 16); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
        line(ctx, [(66, 6), (86, 22)], 7, col, a); line(ctx, [(60, 8), (78, 28)], 7, dark, a)
        ctx.restore()
        line(ctx, [(-24, -16), (-22, 0)], 7, col, a); line(ctx, [(-30, -14), (-32, 0)], 7, dark, a)
        hx, hy = 52, -100
    else:  # stand / walk
        ph = t * 9 if mode == 'walk' else 0
        ctx.new_path(); ctx.save(); ctx.translate(0, -40); ctx.scale(42, 16); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
        for i, (lx, c) in enumerate(((-28, dark), (24, dark), (-22, col), (30, col))):
            sw = 6 * math.sin(ph + i * 1.6)
            line(ctx, [(lx, -34), (lx + sw, 0)], 7, c, a)
        hx, hy = 44, -60 - 8 * lift
    # tail
    if mode != 'jump' or True:
        tx0, ty0 = (-40, -44) if mode in ('stand', 'walk') else ((-44, -20) if mode == 'lie' else (-36, -18))
        if mode == 'jump': tx0, ty0 = -40, -30
        wg = math.sin(t * (16 if wag > 0.5 else 5)) * 0.5 * wag
        ctx.new_path(); ctx.move_to(tx0, ty0); ctx.curve_to(tx0 - 16, ty0 - 10 - 10 * wg, tx0 - 22, ty0 - 26 + 4 * wg, tx0 - 18 + 14 * wg, ty0 - 34)
        ctx.set_line_width(6); setc(ctx, col, a); ctx.stroke()
    # head
    circle(ctx, hx, hy, 17, col, a)
    ctx.new_path(); ctx.save(); ctx.translate(hx + 16, hy + 5); ctx.scale(12, 8); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, mixc(col, hexc('#f0e6d6'), 0.4 + 0.5 * grey), a); ctx.fill()
    circle(ctx, hx + 27, hy + 2, 4, hexc('#2a1a10'), a)
    circle(ctx, hx + 5, hy - 4, 2.6, hexc('#1a1010'), a)
    er = -0.9 * ears
    ctx.save(); ctx.translate(hx - 6, hy - 10); ctx.rotate(0.5 + er)
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-6, 10, -8, 22, -2, 26); ctx.line_to(6, 4); ctx.close_path(); setc(ctx, dark, a); ctx.fill(); ctx.restore()
    ctx.restore()
    return (x + f * s * hx, g + s * hy)

def outside(ctx, t):
    sea = season(t)
    sky = {'summer': ('#7fb3e6', '#cfe3f5'), 'fall': ('#8aa3c8', '#f0d0a0'), 'winter': ('#a9b8cf', '#e8eef6'), 'spring': ('#7fa6d6', '#d6e8f5')}[sea]
    vgrad(ctx, -600, FLOOR, hexc(sky[0]), hexc(sky[1]), -700, 1800)
    # houses across the street
    for i in range(4):
        hx = 760 + i * 240; house_h = 120 + 30 * (i % 2)
        rect(ctx, hx, FLOOR - 70 - house_h, 180, house_h, hexc('#8a96b8')); ctx.new_path(); ctx.move_to(hx - 12, FLOOR - 70 - house_h); ctx.line_to(hx + 90, FLOOR - 160 - house_h); ctx.line_to(hx + 192, FLOOR - 70 - house_h); ctx.close_path(); setc(ctx, hexc('#5b6787')); ctx.fill()
    # tree
    rect(ctx, 1000, FLOOR - 300, 20, 300, hexc('#6b4a30'))
    leaf = {'summer': '#3f9a5a', 'fall': '#e08a3a', 'winter': None, 'spring': '#8fd28a'}[sea]
    if leaf:
        for (dx, dy, r) in ((0, -330, 70), (-50, -290, 55), (50, -290, 55), (0, -260, 60)): circle(ctx, 1010 + dx, FLOOR + dy, r, hexc(leaf))
    else:
        for (a_, l_) in ((-0.6, 80), (0.5, 90), (-0.2, 60)): line(ctx, [(1010, FLOOR - 260), (1010 + math.sin(a_) * l_, FLOOR - 260 - math.cos(a_) * l_)], 6, hexc('#6b4a30'))
    rect(ctx, WALLX, FLOOR - 40, 1500, 40, hexc('#9aa3b5') if sea != 'winter' else hexc('#eef2f8'))
    rect(ctx, WALLX, FLOOR, 1500, 160, hexc('#3a3d48'));
    for k in range(10): rect(ctx, WALLX + 30 + k * 140, FLOOR + 76, 70, 7, hexc('#e8d27a'), 0.7)
    rnd = random.Random(5)
    if sea == 'winter':
        for i in range(60): circle(ctx, WALLX + (rnd.uniform(0, 800) + 8 * math.sin(t * 2 + i)) % 800, -100 + (rnd.uniform(0, 1500) + t * 60) % 1500, 2.5, hexc('#ffffff'), 0.9)
    if sea == 'fall':
        for i in range(14):
            circle(ctx, 900 + (rnd.uniform(0, 300) + 30 * math.sin(t + i)) % 300, FLOOR - 300 + (rnd.uniform(0, 300) + t * 50) % 300, 5, hexc('#e08a3a'), 0.9)
    if sea == 'spring':
        for i in range(40):
            x = WALLX + (rnd.uniform(0, 800)) % 800; y = -100 + (rnd.uniform(0, 1500) + t * 600) % 1500
            line(ctx, [(x, y), (x - 4, y + 16)], 2, hexc('#cfe3f5'), 0.6)

def inside(ctx, t, door):
    vgrad(ctx, -600, FLOOR, hexc('#2b3462'), hexc('#3a4475'), -700, WALLX)
    rect(ctx, -700, FLOOR - 70, WALLX + 700, 70, hexc('#262d5a'))
    # big window looking out
    rect(ctx, 290, 980, 260, 200, hexc('#000000'), 0.0)
    rect(ctx, -700, FLOOR, WALLX + 700, 700, hexc('#2a2036'))
    # clock
    cx_, cy_ = 120, 900
    circle(ctx, cx_, cy_, 52, hexc('#f6efe2')); ctx.new_path(); ctx.arc(cx_, cy_, 52, 0, 6.3); ctx.set_line_width(6); setc(ctx, hexc('#6b4a30')); ctx.stroke()
    for k in range(12): line(ctx, [(cx_ + math.cos(k * 0.5236) * 40, cy_ + math.sin(k * 0.5236) * 40), (cx_ + math.cos(k * 0.5236) * 46, cy_ + math.sin(k * 0.5236) * 46)], 3, hexc('#3a2418'))
    # time: spin towards 3:15 at each wait moment
    mins = 15 + 60 * 3
    spin = 0.0
    for tw in [0.0, 2.8, 5.4, 10.8, 12.4, 14.0, 15.6, HOME]:
        if tw - 0.5 < t < tw + 0.3: spin = (tw + 0.3 - t) / 0.8
    mins -= spin * 50
    ma = mins / 60 * 2 * math.pi - math.pi / 2; ha = mins / 720 * 2 * math.pi - math.pi / 2
    line(ctx, [(cx_, cy_), (cx_ + math.cos(ha) * 24, cy_ + math.sin(ha) * 24)], 5, hexc('#2a1a10')); line(ctx, [(cx_, cy_), (cx_ + math.cos(ma) * 38, cy_ + math.sin(ma) * 38)], 3, hexc('#2a1a10'))
    circle(ctx, cx_, cy_, 4, hexc('#d1342f'))

CAM = [(0, 1.7, 220, 1360), (0.9, 1.15, 560, 1400), (10.6, 1.15, 560, 1400), (15.6, 1.35, 430, 1420), (18.6, 1.35, 430, 1420), (19.4, 1.1, 640, 1390),
       (21.6, 1.3, 560, 1410), (24.0, 1.2, 540, 1400), (30, 1.06, 560, 1380)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    ctx.save(); world()
    outside(ctx, t)
    # door state
    door = 0.0
    for (ta, lab, mode, s) in ARR: door = max(door, sstep(ta + 1.9, ta + 2.1, t) * (1 - sstep(ta + 2.5, ta + 2.7, t)))
    door = max(door, sstep(LEAVE + 0.2, LEAVE + 0.4, t) * (1 - sstep(LEAVE + 1.0, LEAVE + 1.2, t)))
    door = max(door, sstep(21.4, 21.7, t) * (1 - sstep(23.0, 23.3, t)))
    # interior (left part), with a window cut to the outside
    ctx.save(); ctx.new_path(); ctx.rectangle(-700, -600, WALLX + 700, 3000); ctx.rectangle(300, 990, 250, 190); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip()
    inside(ctx, t, door)
    ctx.restore()
    rect(ctx, 290, 980, 270, 10, hexc('#4a3a52')); rect(ctx, 290, 1180, 270, 12, hexc('#4a3a52')); rect(ctx, 420, 990, 8, 190, hexc('#4a3a52'))
    # glass tint
    rect(ctx, 300, 990, 250, 190, hexc('#bfe0ff'), 0.12)
    # wall edge + door
    rect(ctx, WALLX - 10, -600, 20, FLOOR + 600, hexc('#1a1f3e'))
    rect(ctx, WALLX - 10, FLOOR - 260, 20, 260, hexc('#56392a') if door < 0.5 else hexc('#ffe3b0'))
    # sofa under window
    rrect(ctx, 290, FLOOR - 110, 280, 50, 14, hexc('#7a3f4f')); rrect(ctx, 290, FLOOR - 200, 280, 100, 14, hexc('#6a3343'))
    rect(ctx, 300, FLOOR - 60, 12, 60, hexc('#4a2a30')); rect(ctx, 546, FLOOR - 60, 12, 60, hexc('#4a2a30'))
    rect(ctx, -700, FLOOR, WALLX + 690, 4, hexc('#4a3a5a'))
    post = []; bubbles = []
    old = sstep(14.0, 15.8, t)
    # ---------- boy arrivals ----------
    for (ta, lab, mode, s) in ARR:
        if not (ta < t < ta + 2.8): continue
        if mode == 'bus':
            bx = kf(t, [(ta + 0.4, 1500), (ta + 1.2, 880), (ta + 1.9, 880), (ta + 2.7, 1600)])
            rrect(ctx, bx - 160, FLOOR - 150, 330, 140, 16, hexc('#f2c21e'));
            for k in range(5): rect(ctx, bx - 140 + k * 60, FLOOR - 134, 44, 40, hexc('#bfe0ff'))
            rect(ctx, bx - 160, FLOOR - 80, 330, 8, hexc('#14161f'))
            for wx in (-100, 110): circle(ctx, bx + wx, FLOOR - 10, 24, hexc('#14161f')); circle(ctx, bx + wx, FLOOR - 10, 10, hexc('#9aa3b5'))
            atext(ctx, "SCHOOL BUS", bx, FLOOR - 100, 20, hexc('#14161f'))
        else:
            bx = kf(t, [(ta + 0.4, 1500), (ta + 1.2, 900), (ta + 2.8, 900)])
            rrect(ctx, bx - 120, FLOOR - 90, 250, 60, 18, hexc('#c23b3b')); rrect(ctx, bx - 60, FLOOR - 130, 140, 50, 16, hexc('#c23b3b')); rect(ctx, bx - 46, FLOOR - 124, 112, 36, hexc('#bfe0ff'))
            for wx in (-70, 80): circle(ctx, bx + wx, FLOOR - 24, 22, hexc('#14161f'))
        if t > ta + 1.4:
            px = kf(t, [(ta + 1.4, 860), (ta + 2.1, 680), (ta + 2.5, 560)])
            bd = dict(x=px, ground=FLOOR, u=U * s, f=-1, pose=run_pose(t * 7) if t < ta + 2.4 and mode == 'bus' else walk_pose(t * 5, amp=0.45), coat=BOYC, skirt=False,
                      buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='up', headr=1.12 if s < 0.7 else 1.0)
            if mode == 'car': bd['mouth'] = 'flat'; bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.2 * sk['u'], sk['sh'][1] - 0.35 * sk['u']))
            if t > ta + 2.5:
                bd['pose'] = dict(STAND, lean=0.3)
                bd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
            bsk = draw_figure(ctx, alive(bd, t, 1))
            if mode == 'bus' and s < 0.6: rect(ctx, bsk['sh'][0] + 4, bsk['sh'][1], 14, 30, hexc('#ff8a3d'))
            if mode == 'car':
                h = bsk['hand_f']; rrect(ctx, h[0] - 6, h[1] - 16, 12, 20, 3, hexc('#14161f'))
        post.append(('lab', lab, sstep(ta, ta + 0.2, t) * (1 - sstep(ta + 1.0, ta + 1.3, t))))
    # boy leaves for college
    if LEAVE < t < 10.8:
        px = kf(t, [(LEAVE, 520), (LEAVE + 0.8, 700), (LEAVE + 1.4, 860)])
        bd = dict(x=px, ground=FLOOR, u=U, f=1, pose=walk_pose(t * 5, amp=0.45), coat=BOYC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='flat',
                  alpha=1 - sstep(LEAVE + 1.4, LEAVE + 1.6, t))
        bd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.2 * U, sk['sh'][1] + 1.05 * U))
        bsk = draw_figure(ctx, bd)
        h = bsk['hand_f']; rrect(ctx, h[0] - 24, h[1], 48, 40, 6, hexc('#3a4a7a'), bd['alpha'])
        cx2 = kf(t, [(LEAVE + 1.5, 900), (10.6, 1700)])
        rrect(ctx, cx2 - 120, FLOOR - 90, 250, 60, 18, hexc('#c23b3b')); rrect(ctx, cx2 - 60, FLOOR - 130, 140, 50, 16, hexc('#c23b3b')); rect(ctx, cx2 - 46, FLOOR - 124, 112, 36, hexc('#bfe0ff'))
        for wx in (-70, 80): circle(ctx, cx2 + wx, FLOOR - 24, 22, hexc('#14161f'))
        post.append(('lab', 'COLLEGE', sstep(LEAVE, LEAVE + 0.2, t) * (1 - sstep(LEAVE + 1.2, LEAVE + 1.5, t))))
    # man comes home
    if t > HOME:
        cx2 = kf(t, [(HOME + 0.3, 1600), (HOME + 1.1, 900)])
        rrect(ctx, cx2 - 120, FLOOR - 90, 250, 60, 18, hexc('#2e5a9a')); rrect(ctx, cx2 - 60, FLOOR - 130, 140, 50, 16, hexc('#2e5a9a')); rect(ctx, cx2 - 46, FLOOR - 124, 112, 36, hexc('#bfe0ff'))
        for wx in (-70, 80): circle(ctx, cx2 + wx, FLOOR - 24, 22, hexc('#14161f'))
        if t > HOME + 1.3:
            px = kf(t, [(HOME + 1.3, 860), (HOME + 2.4, 700), (21.7, 700), (22.2, 560)])
            md = dict(x=px, ground=FLOOR, u=U, f=-1, pose=walk_pose(t * 5, amp=0.45), coat=BOYC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='up')
            if HOME + 2.4 < t < 21.7: md['pose'] = dict(STAND); md['mouth'] = 'o'
            if t > 22.2:
                md['pose'] = lerp_pose(dict(STAND), dict(lean=0.3, head=0.2, bl=(-0.1, 1.5), fl=(1.3, 1.3), ba=(-0.12, 0.2), fa=(0.12, 0.25)), sstep(22.2, 22.5, t))
                md['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * U, sk['sh'][1] + 0.35 * U)); md['ba_t'] = (lambda sk: (sk['sh'][0] - 0.6 * U, sk['sh'][1] + 0.15 * U))
            msk = draw_figure(ctx, alive(md, t, 3))
            if 22.5 < t < 23.9: bubbles.append((msk['head'], ["I'm home, buddy."], sstep(22.5, 22.65, t) * (1 - sstep(23.75, 23.9, t))))
            if t > 22.4: post.append(('tears', msk, t - 22.4))
    # ---------- dog ----------
    grey = old
    dmode = 'sit'; dx = 440; dg_ = FLOOR - 110; f = 1; wag = 0.3; lift = 0.0; ears = 0.0
    for (ta, lab, mode, s) in ARR:
        if ta < t < ta + 2.8:
            if t < ta + 0.5: dmode = 'lie'; ears = sstep(ta + 0.2, ta + 0.4, t)
            elif t < ta + 2.2: dmode = 'jump'; dx = 500; wag = 1.0; ears = 1.0
            else: dmode = 'jump'; dx = kf(t, [(ta + 2.2, 520), (ta + 2.5, 470)]); dg_ = FLOOR; f = 1; wag = 1.0
    if LEAVE < t < 10.8:
        dmode = 'jump' if t < 9.6 else 'sit'; dx = 500; wag = 1.0 if t < LEAVE + 1.0 else 0.1; ears = 1.0 if t < 9.6 else 0.0
    if 10.8 <= t < HOME:
        dmode = 'sit' if t < 15.6 else 'lie'; dx = 470; wag = 0.0; ears = 0.0
        for (td, nm) in DAYS:
            if td < t < td + 0.6: ears = 1.0; dmode = 'jump' if t < 15.6 else 'lie'; lift = 1.0
        if 17.2 < t < 18.6: dmode = 'sit'; lift = 0.0
    if t >= HOME:
        if t < HOME + 1.2: dmode = 'lie'; dx = 470; lift = sstep(HOME + 0.6, HOME + 0.9, t); ears = lift
        elif t < 20.0: dmode = 'jump'; dx = 500; wag = 1.0; ears = 1.0
        elif t < 21.6:
            dmode = 'walk'; dx = kf(t, [(20.0, 470), (21.6, 520)]); dg_ = FLOOR; wag = 1.0; ears = 1.0
        else:
            dmode = 'jump'; dx = kf(t, [(21.6, 520), (22.2, 500)]); dg_ = FLOOR; wag = 1.0; ears = 1.0
    if 10.8 <= t < 18.6 or t > 19.0:
        pass
    dg_ = FLOOR - 110 if dmode in ('sit', 'lie', 'jump') and dg_ != FLOOR else dg_
    dhead = dog(ctx, dx, dg_, 1.15, f, t, dmode, wag, grey, 1.0, lift, ears)
    if 11.0 < t < 18.6 and int(t * 10) % 20 < 1: pass
    if 15.6 < t < 18.6: post.append(('sigh', dhead, t))
    if t > HOME + 3.4: post.append(('hearts', (560, FLOOR - 280), t - HOME - 3.4))
    for (td, nm) in DAYS:
        post.append(('lab', nm, sstep(td, td + 0.2, t) * (1 - sstep(td + 1.1, td + 1.4, t))))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, p[1], p[2], rate=0.9)
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] - 50 + k * 34, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    labs = [p for p in post if p[0] == 'lab' and p[2] > 0]
    for p in labs: label(ctx, p[1], FW / 2, 560, 42, '#ffffff', p[2])
    # 3:15 stamp near the clock
    X, Y = M(120, 820)
    for tw in [0.0, 2.8, 5.4, 10.8, 12.4, 14.0, 15.6, HOME]:
        if tw + 0.2 < t < tw + 1.3: atext(ctx, "3:15", X, Y - 20, 44, hexc('#ffd27a'), sstep(tw + 0.2, tw + 0.35, t) * (1 - sstep(tw + 1.1, tw + 1.3, t)))
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "EVERY DAY AT 3:15...", FW / 2, 330, 64, hexc('#ffffff'), a1)
    a2 = sstep(1.5, 1.9, t) * (1 - sstep(10.4, 10.8, t))
    atext(ctx, "...HE WAITED AT THE WINDOW.", FW / 2, 420, 60, hexc('#ffd27a'), a2)
    a3 = sstep(11.0, 11.4, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "HE NEVER STOPPED WAITING.", FW / 2, 420, 62, hexc('#ff8a7a'), a3)
    if t > 25.0:
        thesis(ctx, t, 25.3, "THEY WAIT THEIR WHOLE LIVES.", "DON'T MAKE THEM", "WAIT TOO LONG.", "Go hug your dog.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
