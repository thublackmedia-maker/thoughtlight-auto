from kit import *

# THE LAST ROW – one red scarf, started in 1938 "for a girl not born yet". Every mother in the
# family sits in the same armchair and adds her rows (1938, 1962, 1987, 2008). In 2026 the baby
# girl is born and one row is still missing – then the girl from 1938, now 106, walks in and
# knits the last row herself. Five generations, one scarf.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'rs', 15.0)
FLOOR = 1330
U = 58
CHX = 490                    # armchair centre
SEAT = FLOOR - 66            # hip height when seated
ERAS = [0.0, 2.9, 5.6, 8.2, 10.9]
YEARS = ['1938', '1962', '1987', '2008', '2026']
NOW = ERAS[4]
DOOR = 13.4                  # the door opens
WALK0, WALK1 = 13.9, 16.2    # the 106-year-old walks to the chair
SITK = 16.9                  # seated
LAST0, KNOT = 17.1, 19.9     # last row, final knot
PICK = 20.3                  # mother lifts the baby
WRAP0, WRAP1 = 21.6, 22.4    # scarf wrapped round the baby
SIT = dict(lean=0.08, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))

# the women (colour, young hair, old hair)
A_C = hexc('#5b7fa6'); B_C = hexc('#4f9a6a'); C_C = hexc('#8a5aa6'); D_C = hexc('#d99a2b')
WALL = ['#c9a77a', '#9cc4b4', '#c7a3c9', '#b9c7d9', '#f0dcc0']
SKY = [('#f6b26b', '#ffe0b0'), ('#7fc1ff', '#d6f0ff'), ('#ff8a5c', '#ffd0a0'), ('#5a7fc4', '#a9c8ef'), ('#1a2550', '#3c4f86')]
BANDS = ['#9e1f2b', '#c22f38', '#d6463f', '#e35a4d', '#f2b84b']
BLEN = [0, 140, 270, 400, 530, 565]       # scarf length after each generation

def era(t):
    n = 0
    for i, e in enumerate(ERAS):
        if t >= e: n = i
    return n

def blend(t, lst):
    n = era(t); c = hexc(lst[n]) if isinstance(lst[n], str) else lst[n]
    if n > 0 and t < ERAS[n] + 0.45:
        p = hexc(lst[n - 1]) if isinstance(lst[n - 1], str) else lst[n - 1]
        return mixc(p, c, sstep(ERAS[n], ERAS[n] + 0.45, t))
    return c

def scarf_len(t):
    n = era(t)
    if n < 4:
        return BLEN[n] + (BLEN[n + 1] - BLEN[n]) * sstep(ERAS[n] + 0.3, ERAS[n + 1] - 0.4, t) + 40
    return BLEN[4] + 40 + (BLEN[5] - BLEN[4]) * sstep(LAST0 + 0.3, KNOT - 0.2, t)

# ---------------------------------------------------------------- room
def room(ctx, t):
    wc = blend(t, WALL)
    vgrad(ctx, -500, FLOOR, mixc(wc, hexc('#000000'), 0.25), wc, -400, 1500)
    # wallpaper pattern
    for i in range(-3, 16):
        for j in range(-6, 9):
            x = i * 90 + (45 if j % 2 else 0); y = 640 + j * 90
            if y < FLOOR - 30: circle(ctx, x, y, 6, mixc(wc, hexc('#ffffff'), 0.25), 0.5)
    rect(ctx, -400, FLOOR - 40, 1900, 40, mixc(wc, hexc('#5a3a22'), 0.6))
    # floor
    vgrad(ctx, FLOOR, 2400, hexc('#8a5a34'), hexc('#4a2e1a'), -400, 1500)
    for i in range(-4, 16): line(ctx, [(i * 110, FLOOR), (i * 110 - 200, 2400)], 3, hexc('#5a3a22'), 0.5)
    # rug
    ctx.new_path(); ctx.save(); ctx.translate(540, FLOOR + 120); ctx.scale(520, 90); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a2e3a'), 0.85); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(540, FLOOR + 120); ctx.scale(440, 66); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(6); setc(ctx, hexc('#e8c48a'), 0.6); ctx.stroke()
    # window (right)
    n = era(t)
    s0, s1 = blend(t, [c[0] for c in SKY]), blend(t, [c[1] for c in SKY])
    rect(ctx, 700, 740, 270, 300, hexc('#f2ece0'))
    vgrad(ctx, 756, 1024, s0, s1, 716, 954)
    if n == 4:   # snow, December night
        rnd = random.Random(3)
        for k in range(40):
            x = 716 + (rnd.uniform(0, 238) + t * 8) % 238; y = 756 + (rnd.uniform(0, 268) + t * rnd.uniform(25, 50)) % 268
            circle(ctx, x, y, rnd.uniform(1.5, 3.5), hexc('#ffffff'), 0.85 * sstep(NOW, NOW + 0.5, t))
        rect(ctx, 716, 1000, 238, 24, hexc('#e9eef8'), sstep(NOW, NOW + 0.5, t))
    elif n == 0:
        for x0 in (770, 900):
            rect(ctx, x0 - 5, 950, 10, 74, hexc('#6a4428'), 0.8)
            for dx, dy, r in ((0, -10, 34), (-22, 10, 24), (22, 8, 26)): circle(ctx, x0 + dx, 950 + dy, r, hexc('#d9822b'), 0.8)
    rect(ctx, 832, 756, 8, 268, hexc('#f2ece0')); rect(ctx, 716, 886, 238, 8, hexc('#f2ece0'))
    rect(ctx, 690, 1032, 290, 16, hexc('#e0d6c4'))
    # curtains
    for x0 in (676, 952):
        rect(ctx, x0, 726, 42, 330, hexc('#8e2b3a'))
        for k in range(3): rect(ctx, x0 + 6 + k * 12, 726, 4, 330, hexc('#6e1c2a'), 0.6)
    # door (left)
    o = sstep(DOOR, DOOR + 0.5, t) * (1 - sstep(WALK1 + 0.3, WALK1 + 1.0, t))
    rect(ctx, 20, FLOOR - 310, 170, 310, hexc('#3a2616'))
    if o > 0: rect(ctx, 30, FLOOR - 300, 150, 300, hexc('#ffe2a8'), o)
    dw = 150 * (1 - 0.85 * o)
    rect(ctx, 30, FLOOR - 300, dw, 300, hexc('#6a4428'))
    if dw > 50:
        rrect(ctx, 44, FLOOR - 280, dw - 28, 110, 6, hexc('#7d5232')); rrect(ctx, 44, FLOOR - 150, dw - 28, 120, 6, hexc('#7d5232'))
        circle(ctx, 30 + dw - 18, FLOOR - 150, 7, hexc('#d9a441'))
    # family photos: one more frame each generation
    for i in range(4):
        a = sstep(ERAS[i] + 0.2, ERAS[i] + 0.6, t)
        if a <= 0: continue
        x = 250 + i * 92; y = 900
        rect(ctx, x - 34, y - 42, 68, 84, hexc('#5a3a22'), a)
        rect(ctx, x - 27, y - 35, 54, 70, hexc(['#d8c39a', '#c9d8c0', '#e2c9e6', '#cfe0f2'][i]), a)
        circle(ctx, x, y - 8, 10, hexc('#3d3d4a'), a); line(ctx, [(x, y + 2), (x, y + 30)], 9, hexc('#3d3d4a'), a)
    # yarn basket on the rug
    bx, by = 330, FLOOR + 120
    for k, c in enumerate(('#c22f38', '#e35a4d', '#f2b84b')): circle(ctx, bx - 28 + k * 28, by - 22 - (k % 2) * 10, 22, hexc(c))
    rrect(ctx, bx - 60, by - 22, 120, 50, 14, hexc('#a8844a')); rrect(ctx, bx - 64, by - 26, 128, 12, 6, hexc('#8a6a3a'))
    for k in range(5): line(ctx, [(bx - 48 + k * 24, by - 14), (bx - 44 + k * 22, by + 24)], 3, hexc('#8a6a3a'), 0.7)
    # side table with a prop that tells the decade (montage only)
    ta = 1 - sstep(NOW - 0.3, NOW + 0.2, t)
    if ta > 0:
        rect(ctx, 610, FLOOR - 150, 120, 14, hexc('#6a4428'), ta)
        for x in (620, 712): rect(ctx, x, FLOOR - 136, 10, 136, hexc('#5a3a22'), ta)
        px, py = 670, FLOOR - 150
        if n == 0:
            rrect(ctx, px - 16, py - 30, 32, 30, 6, hexc('#8a6a3a'), ta); rrect(ctx, px - 12, py - 78, 24, 48, 10, hexc('#fff2c4'), 0.6 * ta)
            glow(ctx, px, py - 52, 120, hexc('#ffc46b'), 0.45 * ta)
        elif n == 1:
            rrect(ctx, px - 34, py - 36, 68, 36, 10, hexc('#c8322e'), ta); circle(ctx, px, py - 18, 12, hexc('#f2ece0'), ta)
            rrect(ctx, px - 40, py - 50, 80, 16, 8, hexc('#a52622'), ta)
        elif n == 2:
            rrect(ctx, px - 50, py - 50, 100, 50, 8, hexc('#2a2a33'), ta)
            for dx in (-28, 28): circle(ctx, px + dx, py - 25, 15, hexc('#555a66'), ta); circle(ctx, px + dx, py - 25, 6, hexc('#1a1a22'), ta)
            line(ctx, [(px - 40, py - 50), (px - 30, py - 72), (px + 30, py - 72), (px + 40, py - 50)], 4, hexc('#888c99'), ta)
        elif n == 3:
            rrect(ctx, px - 44, py - 8, 88, 8, 3, hexc('#8c919c'), ta)
            ctx.save(); ctx.translate(px, py - 8); ctx.rotate(-0.25); rrect(ctx, -40, -60, 80, 58, 4, hexc('#6c717c'), ta); rrect(ctx, -34, -54, 68, 46, 3, hexc('#9fd3ff'), ta); ctx.restore()

def armchair(ctx, back=True):
    c = hexc('#6d3b4a'); d = hexc('#542a38')
    if back:
        rrect(ctx, CHX - 95, SEAT - 175, 190, 200, 50, c)
        rrect(ctx, CHX - 80, SEAT - 160, 160, 160, 40, mixc(c, hexc('#ffffff'), 0.08))
        rrect(ctx, CHX - 110, SEAT - 10, 220, 50, 16, d)
        rrect(ctx, CHX - 100, SEAT - 4, 200, 26, 12, c)
        for x in (CHX - 96, CHX + 86): rect(ctx, x, SEAT + 40, 12, FLOOR - SEAT - 40, hexc('#3a2016'))
    else:
        rrect(ctx, CHX - 126, SEAT - 60, 42, 100, 18, d)

# ---------------------------------------------------------------- props
def scarf_path(pts, sag=0.25, step=6):
    """control points -> dense polyline with gentle sags between points"""
    out = [pts[0]]
    for (a, b) in zip(pts, pts[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, int(d / step))
        mx_, my_ = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + d * sag * (1 if abs(b[0] - a[0]) > abs(b[1] - a[1]) else 0.15)
        for k in range(1, n + 1):
            s = k / n
            out.append(((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * mx_ + s * s * b[0], (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * my_ + s * s * b[1]))
    return out

def draw_scarf(ctx, pts, L, t, w=26, gold=0.0):
    """draw scarf of length L along pts starting at pts[0] (the newest row = needles)"""
    total = 0.0; seg = []
    for p, q in zip(pts, pts[1:]):
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        if total >= L: break
        if total + d > L:
            k = (L - total) / d; q = (lerp(p[0], q[0], k), lerp(p[1], q[1], k)); d = L - total
        seg.append((p, q, total)); total += d
    for (p, q, s) in seg:
        age_s = L - s           # distance from the oldest end
        g = 0
        for i in range(5):
            if age_s >= BLEN[i] + (40 if i else 0): g = i
        col = hexc(BANDS[g])
        if g == 4: col = mixc(col, hexc('#fff3c4'), 0.3 * gold)
        line(ctx, [p, q], w, col)
    # knit texture + band stripes
    for (p, q, s) in seg:
        age_s = L - s
        if int(s / 12) % 2 == 0: line(ctx, [p, q], w * 0.35, hexc('#ffffff'), 0.12)
        for i in range(1, 5):
            b = BLEN[i] + 40
            if abs(age_s - b) < 4: line(ctx, [p, q], w + 2, hexc('#f6ead2'), 0.95)
    if seg:   # fringe at the oldest end
        p, q, _ = seg[-1]
        dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
        for k in range(-2, 3):
            x0, y0 = q[0] + nx * k * 5, q[1] + ny * k * 5
            line(ctx, [(x0, y0), (x0 + dx / n * 18, y0 + dy / n * 18)], 3, hexc(BANDS[0]))

def needles(ctx, sk, t, a=1.0, shake=0.0):
    hb, hf = sk['hand_b'], sk['hand_f']
    for (h, ang) in ((hb, -0.9), (hf, -2.2)):
        ang += shake * 0.06 * math.sin(t * 20)
        line(ctx, [h, (h[0] + 60 * math.cos(ang), h[1] + 60 * math.sin(ang))], 4, hexc('#c9ccd3'), a)
        circle(ctx, h[0] + 62 * math.cos(ang), h[1] + 62 * math.sin(ang), 5, hexc('#e3b23c'), a)
    return ((hb[0] + hf[0]) / 2, (hb[1] + hf[1]) / 2 + 6)

def knit_hands(t, speed=6.0, amp=1.0):
    ph = t * speed
    def fa(sk): return (sk['sh'][0] + sk['f'] * (0.72 + 0.06 * amp * math.sin(ph)) * sk['u'], sk['sh'][1] + (0.72 - 0.05 * amp * math.cos(ph)) * sk['u'])
    def ba(sk): return (sk['sh'][0] + sk['f'] * (0.58 - 0.05 * amp * math.sin(ph)) * sk['u'], sk['sh'][1] + (0.82 + 0.04 * amp * math.cos(ph)) * sk['u'])
    return fa, ba

def baby(ctx, x, y, s=1.0, a=1.0, t=0.0):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.rotate(-0.15); ctx.scale(44 * s, 24 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f6ead2'), a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(x + 6 * s, y + 2 * s); ctx.rotate(-0.15); ctx.scale(30 * s, 16 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffd9e0'), a); ctx.fill()
    hx, hy = x - 34 * s, y - 10 * s
    circle(ctx, hx, hy, 17 * s, HEAD, a)
    ctx.new_path(); ctx.arc(hx, hy, 17 * s, 0, 6.3); ctx.set_line_width(2.5 * s); setc(ctx, HEAD_O, a); ctx.stroke()
    line(ctx, [(hx - 7 * s, hy - 1 * s), (hx - 2 * s, hy)], 2.4 * s, hexc('#0d1a33'), a)
    line(ctx, [(hx + 3 * s, hy - 1 * s), (hx + 8 * s, hy)], 2.4 * s, hexc('#0d1a33'), a)
    ctx.new_path(); ctx.arc(hx + 1 * s, hy + 6 * s, 3 * s, 0.2, 2.9); ctx.set_line_width(2 * s); setc(ctx, hexc('#0d1a33'), a); ctx.stroke()
    circle(ctx, hx + 10 * s, hy + 5 * s, 3.5 * s, hexc('#ff8fa3'), 0.6 * a)
    return (hx, hy)

def bassinet(ctx, a=1.0):
    x, y = 800, FLOOR - 150
    for dx in (-60, 60): line(ctx, [(x + dx, y + 30), (x + dx * 1.2, FLOOR)], 8, hexc('#8a6a3a'), a)
    ctx.new_path(); ctx.move_to(x - 95, y - 30); ctx.curve_to(x - 90, y + 50, x + 90, y + 50, x + 95, y - 30); ctx.close_path(); setc(ctx, hexc('#e8d3a8'), a); ctx.fill()
    for k in range(7): line(ctx, [(x - 80 + k * 27, y - 26), (x - 70 + k * 23, y + 24)], 3, hexc('#c4a868'), a * 0.8)
    rrect(ctx, x - 100, y - 38, 200, 14, 7, hexc('#c4a868'), a)

def cane(ctx, h, a=1.0):
    line(ctx, [(h[0], h[1] - 6), (h[0] + 10, FLOOR)], 6, hexc('#5a3e28'), a)
    ctx.new_path(); ctx.arc(h[0] - 8, h[1] - 6, 10, math.pi, 2 * math.pi); ctx.set_line_width(6); setc(ctx, hexc('#5a3e28'), a); ctx.stroke()

def woman(x, col, hair, t, seed, **kw):
    d = dict(x=x, ground=FLOOR, u=U, f=1, pose=dict(STAND), coat=col, skirt=True, skirt_len=0.3, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

# ---------------------------------------------------------------- montage knitters
KNIT = [(A_C, ('bun', hexc('#4a2e1a')), U, 1.0), (B_C, ('pony', hexc('#2a1a10')), U, 1.0),
        (C_C, ('short', hexc('#8a4a2a')), U, 1.0), (D_C, ('pony', hexc('#1a1414')), 48, 1.12)]

def montage(ctx, t, cache):
    n = era(t)
    for i in (n - 1, n):
        if i < 0 or i > 3: continue
        if i == n - 1:
            a = 1 - sstep(ERAS[n], ERAS[n] + 0.45, t)
        else:
            a = sstep(ERAS[n], ERAS[n] + 0.45, t) if n > 0 else 1.0
            if i == 3: a *= 1 - sstep(NOW - 0.4, NOW + 0.1, t)
        if a <= 0: continue
        col, hair, u, hr = KNIT[i]
        fa, ba = knit_hands(t + i)
        d = dict(x=CHX, hip=(CHX + 4, SEAT - 2 + (U - u) * 0.9), ground=FLOOR, u=u, f=1, pose=dict(SIT, head=0.25 + 0.04 * math.sin(t * 1.3)), coat=col, skirt=True,
                 skirt_len=0.2, buttons=(0, 0), hair=hair, headr=hr, mouth='smile', brow='flat', fa_t=fa, ba_t=ba, alpha=a)
        sk = draw_figure(ctx, alive(d, t, i))
        tip = needles(ctx, sk, t, a)
        if i == n: cache['tip'] = tip

# ---------------------------------------------------------------- 2026
def scene_now(ctx, t, cache):
    a0 = sstep(NOW - 0.2, NOW + 0.3, t)
    # mother D (31) by the bassinet, then with the baby
    if t < PICK:
        dx = 880; dpose = dict(STAND, lean=0.12, head=0.2)
        dd = woman(dx, D_C, ('pony', hexc('#1a1414')), t, 4, f=-1, pose=dpose, alpha=a0, skirt_len=0.25)
        dd['fa_t'] = (lambda sk: (835 + 8 * math.sin(t * 2.2), FLOOR - 186))
        if t > LAST0 + 0.5: dd['mouth'] = 'o'; dd['brow'] = 'up'
        bassinet(ctx, a0)
        baby(ctx, 812 + 4 * math.sin(t * 2.2), FLOOR - 196, 1.0, a0, t)
        cache['baby'] = (790, FLOOR - 200)
        sk = draw_figure(ctx, dd)
        if t > LAST0 + 1.0: tear_drops(ctx, sk, t - LAST0 - 1.0, rate=1.0)
    else:
        k = t - PICK
        x = kf(k, [(0.6, 880), (1.3, 690)])
        walking = 0.6 < k < 1.3
        dd = woman(x, D_C, ('pony', hexc('#1a1414')), t, 4, f=-1, pose=walk_pose(t * 6, amp=0.5) if walking else dict(STAND, lean=0.08 if k > 1.3 else 0.2, head=0.18),
                   mouth='smile', brow='up', skirt_len=0.25)
        dd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.62 * sk['u'], sk['sh'][1] + 0.85 * sk['u']))
        dd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.25 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
        bassinet(ctx, 1.0)
        sk = draw_figure(ctx, dd)
        lift = sstep(0.0, 0.6, k)
        bx, by = lerp(812, sk['sh'][0] - 0.45 * U, lift), lerp(FLOOR - 196, sk['sh'][1] + 0.8 * U, lift)
        baby(ctx, bx, by, 1.0, 1.0, t)
        cache['baby'] = (bx - 10, by - 6)
        if t > WRAP1 + 0.4: tear_drops(ctx, sk, t - WRAP1 - 0.4, rate=0.8)
        cache['D'] = sk
    # C (57) opens the door and steps aside; B (82) helps A (106) to the chair
    if t > WALK0 + 1.1:
        k = t - (WALK0 + 0.8)
        cx_ = kf(k, [(0.3, 90), (1.4, 262)])
        cw = 0.3 < k < 1.4
        c = woman(cx_, C_C, ('short', mixc(hexc('#8a4a2a'), GREY, 0.45)), t, 3, pose=walk_pose(t * 5, amp=0.5) if cw else dict(STAND, head=-0.05),
                  alpha=sstep(0.2, 0.5, k), mouth='smile', brow='up')
        if t > KNOT: c['fa_t'] = (lambda sk: cache.get('hold_c', (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.5 * sk['u'])))
        cache['C'] = draw_figure(ctx, c)
    if t > WALK0:
        k = t - WALK0
        al = sstep(0.0, 0.3, k)
        ax = kf(t, [(WALK0, 120), (WALK1, 455)])
        bx_ = kf(t, [(WALK0 + 0.1, 70), (WALK1, 360)])
        walking_b = t < WALK1
        b = woman(bx_, B_C, ('short', GREY), t, 2, pose=walk_pose(t * 4, amp=0.4) if walking_b else dict(STAND, head=0.05),
                  glasses=True, alpha=al, mouth='smile', brow='up')
        b['fa_t'] = (lambda sk: (cache['A_sh'][0] - 0.1 * U, cache['A_sh'][1] + 0.3 * U)) if (t < SITK and 'A_sh' in cache) else None
        if t > KNOT: b['fa_t'] = (lambda sk: cache.get('hold_b', (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.5 * sk['u'])))
        # A pose: walk -> sit
        sitk = sstep(WALK1, SITK, t)
        stand_hip = (ax, FLOOR - 1.86 * U * 0.97)
        A = dict(x=ax, ground=FLOOR, u=U * 0.97, f=1, coat=A_C, skirt=True, skirt_len=0.3, buttons=(0, 0), hair=('bun', GREY), glasses=True,
                 mouth='smile', brow='up', alpha=al)
        if t < WALK1:
            A['pose'] = dict(walk_pose(t * 3, amp=0.3), lean=0.28, head=-0.1)
            A['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
        else:
            A['hip'] = lerp2(stand_hip, (CHX + 4, SEAT), eio(sitk))
            A['pose'] = lerp_pose(dict(STAND, lean=0.28, head=-0.1), dict(SIT, head=0.25), eio(sitk))
            if t > SITK:
                sh_ = 1.0 if t < KNOT else 0.0
                fa, ba = knit_hands(t, speed=3.2, amp=0.7)
                if t < LAST0: fa, ba = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.78 * sk['u'])), (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.86 * sk['u']))
                if t >= KNOT:
                    w = sstep(WRAP0, WRAP1, t)
                    tgt = cache.get('baby', (650, 1150))
                    fa = (lambda sk: lerp2((sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.78 * sk['u']), (sk['sh'][0] + 1.25 * sk['u'], sk['sh'][1] + 0.35 * sk['u']), w))
                    ba = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.86 * sk['u']))
                    A['pose'] = dict(SIT, head=0.1 - 0.1 * w)
                A['fa_t'] = fa; A['ba_t'] = ba
                if LAST0 < t < KNOT: A['mouth'] = 'flat'; A['brow'] = 'flat'; A['pose'] = dict(SIT, head=0.32)
        # B drawn behind A
        cache['B'] = draw_figure(ctx, b)
        ask = draw_figure(ctx, alive(A, t, 1))
        cache['A_sh'] = ask['sh']; cache['A'] = ask
        if t < WALK1 + 0.3: cane(ctx, ask['hand_f'], al * (1 - sstep(WALK1, WALK1 + 0.3, t)))
        if t > WALK1:
            tip = needles(ctx, ask, t, sstep(WALK1, WALK1 + 0.2, t) * (1 - sstep(KNOT + 0.4, KNOT + 0.9, t)), shake=1.0)
            cache['tip'] = tip
            if t > KNOT: cache['tip'] = ask['hand_f']

def scarf_now(ctx, t, cache):
    L = scarf_len(t)
    if t < WALK1:
        # resting in a basket on the chair, needles in it
        bx, by = CHX + 40, SEAT - 14
        pts = scarf_path([(bx, by), (CHX + 110, SEAT + 30), (CHX + 140, FLOOR - 10), (CHX + 260, FLOOR - 8), (CHX + 500, FLOOR + 20)], sag=0.05)
        draw_scarf(ctx, pts, L, t)
        rrect(ctx, bx - 40, by - 10, 80, 34, 10, hexc('#a8844a')); rrect(ctx, bx - 44, by - 14, 88, 10, 5, hexc('#8a6a3a'))
        for ang in (-1.1, -2.0): line(ctx, [(bx, by - 8), (bx + 70 * math.cos(ang), by - 8 + 70 * math.sin(ang))], 4, hexc('#c9ccd3'))
        return
    tip = cache.get('tip', (CHX + 60, SEAT - 40))
    if t < KNOT + 0.2:
        pts = scarf_path([tip, (tip[0] + 30, SEAT + 20), (CHX + 140, FLOOR - 10), (CHX + 260, FLOOR - 8), (CHX + 500, FLOOR + 20)], sag=0.05)
        draw_scarf(ctx, pts, L, t, gold=sstep(KNOT - 0.2, KNOT + 0.6, t))
        return
    # after the knot: from the baby, through A's hands, through B's and C's hands, to the floor
    w = sstep(WRAP0, WRAP1, t)
    ah = cache['A']['hand_f']
    bb = cache.get('baby', (650, 1150))
    start = lerp2((ah[0] + 30, ah[1] + 10), (bb[0] + 4, bb[1] + 8), w)
    hb = cache['B']['sh']; hc = cache['C']['sh']
    pb = (hb[0] + 0.8 * U, hb[1] + 0.55 * U); pc_ = (hc[0] + 0.8 * U, hc[1] + 0.6 * U)
    g = sstep(KNOT + 0.4, KNOT + 1.4, t)
    pb = lerp2((CHX - 30, FLOOR - 20), pb, g); pc_ = lerp2((CHX - 120, FLOOR - 10), pc_, g)
    cache['hold_b'] = pb; cache['hold_c'] = pc_
    pts = scarf_path([start, ah, pb, pc_, (hc[0] - 10, FLOOR - 6), (hc[0] - 160, FLOOR + 10)], sag=0.12)
    draw_scarf(ctx, pts, L + 60, t, gold=1.0)

# ---------------------------------------------------------------- camera
_CK = [(0, 1.7, 560), (10.4, 1.8, 560), (11.2, 1.3, 560), (13.2, 1.3, 560), (13.9, 1.2, 520), (16.8, 1.2, 520), (17.6, 1.4, 590),
       (19.8, 1.42, 590), (20.6, 1.25, 500), (30, 1.27, 500)]
CAM = [(t_, z_, x_, FLOOR - 420 / z_) for (t_, z_, x_) in _CK]   # floor sits at screen y ~1480

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.05, 0.03, 0.02); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, t)
    warmglow(ctx, CHX, SEAT - 120, 520, 0.16)
    armchair(ctx, True)
    if t < NOW:
        montage(ctx, t, cache)
        tip = cache.get('tip', (CHX + 60, SEAT - 40))
        pts = scarf_path([tip, (tip[0] + 30, SEAT + 20), (CHX + 140, FLOOR - 10), (CHX + 260, FLOOR - 8), (CHX + 500, FLOOR + 20)], sag=0.05)
        draw_scarf(ctx, pts, scarf_len(t), t)
        # pass-on sparkle at each change of hands
        for e in ERAS[1:4]:
            if e - 0.1 < t < e + 0.9: burst(ctx, tip[0], tip[1], (t - e + 0.1) / 1.0, 1.4)
    else:
        if t < WALK1: scarf_now(ctx, t, cache)
        scene_now(ctx, t, cache)
        if t >= WALK1: scarf_now(ctx, t, cache)
        if t >= KNOT - 0.1:
            burst(ctx, cache['tip'][0], cache['tip'][1], (t - KNOT + 0.1) / 1.1, 1.8)
    armchair(ctx, False)
    if t > WRAP1:
        for k in range(6):
            ph = ((t - WRAP1) * 0.3 + k / 6) % 1
            bb = cache.get('baby', (650, 1150))
            heart(ctx, bb[0] - 60 + k * 25 + 18 * math.sin(t * 2 + k), bb[1] - 60 - ph * 220, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(WRAP1, WRAP1 + 0.8, t))
    ctx.restore()
    # bubbles + age tags in screen space
    if 'A' in cache and 20.2 < t < 22.0:
        a = sstep(20.2, 20.4, t) * (1 - sstep(21.8, 22.0, t))
        X, Y = M(*cache['A']['head']); bubble(ctx, X, Y - 40 * z, ["There. It's finished."], a, fs=40)
    if 'A' in cache and 22.6 < t < 24.8:
        a = sstep(22.6, 22.8, t) * (1 - sstep(24.6, 24.8, t))
        X, Y = M(*cache['A']['head']); bubble(ctx, X + 40, Y - 40 * z, ["Welcome, little one."], a, fs=40)
    if t > 22.0 and 'A' in cache:
        a = sstep(22.0, 22.6, t)
        tags = [(cache['C']['head'], '57'), (cache['B']['head'], '82'), (cache['A']['head'], '106'), (cache['D']['head'], '31'), (cache['baby'], 'DAY 1')]
        for i, (hp_, s) in enumerate(tags):
            X, Y = M(*hp_)
            ai = a * sstep(22.0 + i * 0.15, 22.4 + i * 0.15, t)
            if s == '106':
                if t < 24.8: continue
                ai = sstep(24.8, 25.2, t)
            if s == 'DAY 1': label(ctx, s, X - 50, Y - 46 * z, 30, '#ffe9b0', ai, bg='#7a2e4a'); continue
            if s == '31': X += 26 * z
            label(ctx, s, X, Y - 110 * z, 34, '#ffe9b0', ai, bg='#3a1f2a')
    # year plaque
    n = era(t)
    ya = sstep(ERAS[n], ERAS[n] + 0.3, t) * (1 - sstep(13.3, 13.7, t)) if n < 4 else sstep(NOW, NOW + 0.3, t) * (1 - sstep(13.3, 13.7, t))
    if n < 4 and t > ERAS[n + 1] - 0.3: ya *= 1 - sstep(ERAS[n + 1] - 0.3, ERAS[n + 1], t)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.05, 0.03, 0.02, 0.92); gr.add_color_stop_rgba(0.8, 0.05, 0.03, 0.02, 0.7); gr.add_color_stop_rgba(1, 0.05, 0.03, 0.02, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    label(ctx, YEARS[n], FW / 2, 540, 56, '#fff3d6', ya, bg='#3a1f2a')
    captions(ctx, t, "SHE STARTED IT IN 1938...", "FOR A GIRL NOT BORN YET.", -0.1, 1.2, 2.6)
    captions(ctx, t, "EVERY MOTHER ADDED HER ROWS.", "THEN PASSED IT DOWN.", 3.3, 4.6, 10.5)
    captions(ctx, t, "2026. THE GIRL WAS BORN.", "ONE ROW WAS STILL MISSING.", 11.0, 12.1, 13.4, col2='#ff9a8a')
    captions(ctx, t, "THEN SHE WALKED IN...", "THE GIRL FROM 1938.", 13.8, 14.9, 16.7)
    captions(ctx, t, "SHE KNITTED THE LAST ROW.", "AT 106.", 17.0, 18.2, 20.4)
    captions(ctx, t, "FIVE GENERATIONS.", "ONE SCARF.", 21.0, 22.0, 24.6)
    if t > 25.0:
        thesis(ctx, t, 25.1, "SOME THINGS ARE MADE", "TO BE", "PASSED ON.", "Tag the woman who taught you.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
