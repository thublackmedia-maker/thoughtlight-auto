from kit import *

# SHE CAME BACK WITH AN ANGEL – checkout lane 4, December. An 88-year-old woman counts coins
# from an empty purse, the queue sighs, she asks to put her little cake back. The new cashier
# quietly taps her OWN card. Two weeks go by on the wall calendar. One evening the old woman comes
# back with a tiny box and slides it down the belt: a little glowing angel. 2040: the cashier is
# the manager now, the angel still sits on register 4 – and she does the same for a young dad.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'an', 15.0)
W, H = FW, FH
FLOOR = 1400          # customer floor
CASH_G = 1335         # cashier stands on a raised mat behind the counter
TOP = 1250            # counter top
C_X0, C_X1 = 450, 960
REG_X = 625           # register centre
READER = (700, TOP - 8)
CASH_X = 742
OLD_X = 400
CAL = (230, 930)      # wreath on the wall / calendar card
OU, CU = 54, 58

# beats
CAKE_OUT = 5.1
PAY = 9.7
MONT0, MONT1 = 12.7, 16.6
BACK = 16.9           # she comes back
SLIDE = 18.5          # box slides down the belt
OPEN = 19.5
JUMP = 21.5           # 2040
TAP2 = 23.1
THESIS = 25.1

OLDC = hexc('#7d5ba6'); CASHC = hexc('#2e8b57'); MGRC = hexc('#1f6b48')
DADC = hexc('#3d6fb0'); KIDC = hexc('#e9a23b')
Q1C = hexc('#6c7280'); Q2C = hexc('#a0524a')

def wtext(ctx, s, x, y, size, col, a=1.0, font=FONT, bold=True):
    if a <= 0: return
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    ex = ctx.text_extents(s); ctx.move_to(x - ex[2] / 2 - ex[0], y); ctx.text_path(s); setc(ctx, col, a); ctx.fill()

def era(t): return 2 if t >= JUMP else (1 if t >= BACK - 0.3 else 0)

# ------------------------------------------------------------------ props
def angel(ctx, x, y, s, a=1.0, lit=0.0, t=0.0):
    """small porcelain angel standing on (x, y)"""
    if a <= 0: return
    if lit > 0:
        glow(ctx, x, y - s * 1.2, s * (3.2 + 0.3 * math.sin(t * 3)), hexc('#ffe29a'), 0.6 * lit * a)
    for sd in (-1, 1):   # wings
        ctx.new_path(); ctx.save(); ctx.translate(x + sd * s * 0.42, y - s * 1.05); ctx.rotate(sd * 0.5); ctx.scale(s * 0.34, s * 0.6)
        ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#cfe3ff'), a); ctx.fill()
    ctx.new_path(); ctx.move_to(x - s * 0.5, y); ctx.line_to(x + s * 0.5, y); ctx.line_to(x + s * 0.14, y - s * 1.3); ctx.line_to(x - s * 0.14, y - s * 1.3); ctx.close_path()
    setc(ctx, hexc('#fbf7ee'), a); ctx.fill()
    line(ctx, [(x - s * 0.22, y - s * 0.4), (x + s * 0.22, y - s * 0.4)], s * 0.07, hexc('#e3b23c'), a)
    circle(ctx, x, y - s * 1.52, s * 0.27, hexc('#ffe0bd'), a)
    ctx.new_path(); ctx.save(); ctx.translate(x, y - s * 1.95); ctx.scale(s * 0.3, s * 0.09); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_line_width(s * 0.08); setc(ctx, hexc('#ffcf4a'), a); ctx.stroke()

def giftbox(ctx, x, y, s, a=1.0, lid=0.0):
    """box standing on (x, y); lid 0 closed .. 1 off"""
    rect(ctx, x - s * 0.5, y - s * 0.8, s, s * 0.8, hexc('#c8323c'), a)
    rect(ctx, x - s * 0.08, y - s * 0.8, s * 0.16, s * 0.8, hexc('#ffd27a'), a)
    arc_ = math.sin(math.pi * lid) * s * 1.2
    lx = lerp(x, x + 58, lid); ly = lerp(y - s * 0.8, TOP - 2, lid) - arc_
    ctx.save(); ctx.translate(lx, ly); ctx.rotate(0.6 * math.sin(math.pi * lid))
    rect(ctx, -s * 0.58, -s * 0.2, s * 1.16, s * 0.22, hexc('#a82632'), a)
    rect(ctx, -s * 0.08, -s * 0.2, s * 0.16, s * 0.22, hexc('#ffd27a'), a)
    for sd in (-1, 1):
        ctx.new_path(); ctx.save(); ctx.translate(sd * s * 0.17, -s * 0.3); ctx.scale(s * 0.18, s * 0.11); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffd27a'), a); ctx.fill()
    ctx.restore()

def cake(ctx, x, y, a=1.0):
    rrect(ctx, x - 26, y - 34, 52, 34, 7, hexc('#f7c6d4'), a)
    rrect(ctx, x - 26, y - 38, 52, 12, 6, hexc('#fffaf2'), a)
    circle(ctx, x, y - 42, 6, hexc('#e2333f'), a)

def bag(ctx, x, a=1.0):
    ctx.new_path(); ctx.move_to(x - 44, TOP); ctx.line_to(x + 44, TOP); ctx.line_to(x + 38, TOP - 96); ctx.line_to(x - 38, TOP - 96); ctx.close_path()
    setc(ctx, hexc('#c89a62'), a); ctx.fill()
    rect(ctx, x - 26, TOP - 120, 22, 36, hexc('#f4f4f4'), a); rect(ctx, x - 26, TOP - 126, 22, 8, hexc('#3d7cc4'), a)   # milk
    rrect(ctx, x + 2, TOP - 116, 34, 26, 10, hexc('#d9a35a'), a)   # bread
    for i in range(4): line(ctx, [(x - 34 + i * 2, TOP - 92 + i * 22), (x + 34 - i * 2, TOP - 92 + i * 22)], 2, hexc('#a77a46'), 0.5 * a)

def register(ctx, t):
    e = era(t)
    rrect(ctx, REG_X - 48, TOP - 78, 96, 80, 10, hexc('#3a3f52'))
    rect(ctx, REG_X - 40, TOP - 64, 80, 20, hexc('#2a2e3e'))
    for i in range(3):
        for j in range(3): rrect(ctx, REG_X - 2 + i * 14, TOP - 36 + j * 9, 10, 6, 2, hexc('#8a90a8'))
    # customer screen on a pole, facing left
    line(ctx, [(REG_X - 50, TOP - 78), (REG_X - 50, TOP - 120)], 8, hexc('#2a2e3e'))
    sx, sy, sw, sh = REG_X - 118, TOP - 198, 128, 84
    rrect(ctx, sx, sy, sw, sh, 10, hexc('#1b1f2b'))
    paid = (PAY + 0.15 <= t < BACK - 0.3) or (t >= TAP2 + 0.15)
    if e == 1 and not paid:
        rrect(ctx, sx + 7, sy + 7, sw - 14, sh - 14, 6, hexc('#24304a')); wtext(ctx, "LANE 4", sx + sw / 2, sy + 52, 22, hexc('#9fb0e0'))
    elif paid:
        q = sstep(PAY + 0.15, PAY + 0.4, t) if t < JUMP else sstep(TAP2 + 0.15, TAP2 + 0.4, t)
        rrect(ctx, sx + 7, sy + 7, sw - 14, sh - 14, 6, mixc(hexc('#24304a'), hexc('#2fae6a'), q))
        wtext(ctx, "PAID", sx + sw / 2 - 14, sy + 54, 28, hexc('#ffffff'), q)
        line(ctx, [(sx + sw - 38, sy + 42), (sx + sw - 30, sy + 52), (sx + sw - 16, sy + 30)], 5, hexc('#ffffff'), q)
    else:
        rrect(ctx, sx + 7, sy + 7, sw - 14, sh - 14, 6, hexc('#e8f1ff'))
        wtext(ctx, "TOTAL", sx + sw / 2, sy + 32, 17, hexc('#5a6584'))
        if e == 2: amt = "$31.80"
        else: amt = "$23.40" if t < CAKE_OUT + 0.8 else "$18.65"
        wtext(ctx, amt, sx + sw / 2, sy + 66, 30, hexc('#c0392b'))
    # card reader on the cashier side
    rx, ry = READER
    rrect(ctx, rx - 16, ry - 30, 32, 38, 6, hexc('#2a2e3e'))
    lit = (PAY <= t < PAY + 1.2) or (TAP2 <= t < TAP2 + 1.2)
    circle(ctx, rx, ry - 18, 6, hexc('#3fe28a') if lit else hexc('#566078'))

def lane_sign(ctx, t):
    line(ctx, [(REG_X + 40, 745), (REG_X + 40, 780)], 4, hexc('#8a90a8'))
    rrect(ctx, REG_X + 8, 780, 64, 64, 12, hexc('#2e6fd0'))
    glow(ctx, REG_X + 40, 812, 80, hexc('#9fd3ff'), 0.18)
    atext(ctx, "4", REG_X + 40, 834, 46, hexc('#ffffff'))

# ------------------------------------------------------------------ set
def store(ctx, t):
    e = era(t)
    vgrad(ctx, -300, TOP, hexc('#efe4cf'), hexc('#e2d2b4'), -500, 1600)
    # ceiling lights
    for x in (-60, 260, 580, 900, 1220):
        rrect(ctx, x - 90, 600, 180, 14, 7, hexc('#fffbea')); glow(ctx, x, 612, 160, hexc('#fff3c4'), 0.25)
    # garland + bulbs
    ctx.new_path(); ctx.move_to(-300, 660)
    for k in range(18): ctx.curve_to(-300 + k * 100 + 30, 700, -300 + k * 100 + 70, 700, -200 + k * 100, 660)
    ctx.set_line_width(12); setc(ctx, hexc('#2f6b3a')); ctx.stroke()
    for k in range(36):
        x = -300 + k * 50 + 25; y = 672 + 14 * math.sin((k % 2) * 1.4 + 0.6)
        cols = ['#e2333f', '#ffd27a', '#3d7cc4', '#2fae6a']
        circle(ctx, x, y + 8, 6, hexc(cols[k % 4]), 0.6 + 0.4 * (0.5 + 0.5 * math.sin(t * 3 + k)))
    # shelves on the right
    rnd = random.Random(8)
    for r in range(4):
        y = 820 + r * 110
        rect(ctx, 790, y + 88, 600, 12, hexc('#9a8a70'))
        x = 800
        while x < 1380:
            w_ = rnd.uniform(26, 46); h_ = rnd.uniform(50, 84)
            c = rnd.choice(['#d1342f', '#3d7cc4', '#e9a23b', '#2e7d5b', '#8a5aa6', '#f2f2f2', '#c8a26a'])
            rrect(ctx, x, y + 88 - h_, w_ - 4, h_, 4, hexc(c)); x += w_
    rect(ctx, 780, 800, 14, 450, hexc('#9a8a70'))
    wreath(ctx, t)
    lane_sign(ctx, t)
    # floor
    vgrad(ctx, TOP, 2200, hexc('#cfc2a8'), hexc('#a99a80'), -500, 1600)
    for i in range(-6, 18):
        line(ctx, [(540 + (i - 6) * 70, TOP), (540 + (i - 6) * 210, 2200)], 2, hexc('#9d8e74'), 0.5)
    for y in (1290, 1350, 1430, 1530, 1660, 1830):
        line(ctx, [(-500, y), (1600, y)], 2, hexc('#9d8e74'), 0.5)

def wreath(ctx, t):
    cx, cy = CAL
    for k in range(22):
        a = k / 22 * 6.283
        circle(ctx, cx + 62 * math.cos(a), cy + 62 * math.sin(a), 22, hexc('#2f6b3a' if k % 2 else '#3c8a4a'))
    for k in range(7):
        a = k / 7 * 6.283 + 0.3
        circle(ctx, cx + 64 * math.cos(a), cy + 64 * math.sin(a), 7, hexc('#e2333f'), 0.7 + 0.3 * math.sin(t * 2 + k))
    ctx.new_path(); ctx.move_to(cx, cy + 62); ctx.line_to(cx - 26, cy + 104); ctx.line_to(cx, cy + 80); ctx.line_to(cx + 26, cy + 104); ctx.close_path(); setc(ctx, hexc('#c8323c')); ctx.fill()

def calendar(ctx, t):
    a = sstep(MONT0 - 0.05, MONT0 + 0.3, t) * (1 - sstep(MONT1 - 0.1, MONT1 + 0.25, t))
    if a <= 0: return
    sc = 2.1 * (0.92 + 0.08 * eout(sstep(MONT0, MONT0 + 0.4, t)))
    ctx.save(); ctx.translate(FW / 2, 1080); ctx.scale(sc, sc); ctx.translate(-CAL[0], -CAL[1])
    ctx.push_group()
    _calendar(ctx, t)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def _calendar(ctx, t):
    cx, cy = CAL; w_, h_ = 236, 250
    rect(ctx, cx - w_ / 2 + 6, cy - h_ / 2 + 8, w_, h_, hexc('#000000'), 0.12)
    rect(ctx, cx - w_ / 2, cy - h_ / 2, w_, h_, hexc('#fffdf6'))
    rect(ctx, cx - w_ / 2, cy - h_ / 2, w_, 52, hexc('#c8323c'))
    yr = "DECEMBER"
    wtext(ctx, yr, cx, cy - h_ / 2 + 38, 26, hexc('#ffffff'), font=ANTON)
    for d in range(1, 29):
        i = (d - 1) % 7; j = (d - 1) // 7
        x = cx - w_ / 2 + 20 + i * 32.5; y = cy - h_ / 2 + 88 + j * 44
        wtext(ctx, str(d), x, y, 17, hexc('#3a3f52'))
        if t < JUMP:
            if d == 9 and t > PAY:
                ctx.new_path(); ctx.arc(x, y - 6, 15, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#e2333f'), sstep(PAY, PAY + 0.5, t)); ctx.stroke()
            if 10 <= d <= 23:
                tx = MONT0 + 0.5 + (d - 10) * 0.22
                q = sstep(tx, tx + 0.15, t)
                if q > 0:
                    line(ctx, [(x - 11, y - 18), (x - 11 + 22 * q, y - 18 + 22 * q)], 3.5, hexc('#3a3f52'), 0.85)
                    if q > 0.5: line(ctx, [(x + 11, y - 18), (x + 11 - 22 * (q - 0.5) * 2, y - 18 + 22 * (q - 0.5) * 2)], 3.5, hexc('#3a3f52'), 0.85)
    # page hanging pin
    circle(ctx, cx, cy - h_ / 2 - 6, 7, hexc('#3a3f52'))

def counter(ctx, t):
    # front face
    rect(ctx, C_X0, TOP + 6, C_X1 - C_X0, FLOOR - TOP - 6, hexc('#5a6584'))
    rect(ctx, C_X0, TOP + 6, C_X1 - C_X0, 10, hexc('#48526e'))
    for k in range(4): rect(ctx, C_X0 + 30 + k * 125, TOP + 40, 90, 110, hexc('#4c5672'), 0.7)
    rect(ctx, C_X0 - 6, TOP - 6, C_X1 - C_X0 + 12, 14, hexc('#c9ced8'))
    # belt
    off = (t * 40) % 30 if (SLIDE <= t < SLIDE + 0.9) else 0
    rect(ctx, C_X0 + 8, TOP - 10, 230, 8, hexc('#23262f'))
    for k in range(9): rect(ctx, C_X0 + 12 + k * 26 + off % 26, TOP - 10, 3, 8, hexc('#454a5a'))

# ------------------------------------------------------------------ people
def stand(**kw):
    d = dict(pose=dict(STAND), skirt=False, buttons=(0, 0), mouth='smile', brow='flat'); d.update(kw); return d

def oldwoman(ctx, t, cache):
    e = era(t)
    if e == 2: return None
    if e == 0:
        if t >= MONT0 - 0.1: return None
        x = OLD_X
        d = stand(x=x, ground=FLOOR, u=OU, f=1, coat=OLDC, skirt=True, skirt_len=0.3, hair=('bun', GREY), glasses=True, age=0.0)
        d['pose'] = dict(STAND, lean=0.14, head=-0.1)
        d['brow'] = 'sad' if t < PAY + 0.3 else 'up'
        d['mouth'] = 'flat' if t < PAY + 0.3 else ('o' if t < PAY + 1.2 else 'smile')
        # purse in back hand, fore hand digs / pays coins
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.45 * sk['u'], sk['sh'][1] + 0.95 * sk['u']))
        if t < CAKE_OUT:
            dig = 0.5 + 0.5 * math.sin(t * 5)
            if (t % 1.6) < 0.8: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + (0.75 + 0.2 * dig) * sk['u']))
            else: d['fa_t'] = (lambda sk: (C_X0 + 20, TOP - 10))
        elif t < CAKE_OUT + 0.9:
            k = sstep(CAKE_OUT, CAKE_OUT + 0.9, t)
            d['fa_t'] = (lambda sk: (lerp(500, 470, k), TOP - 40))
        elif PAY + 0.8 < t < PAY + 1.8:
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.2 * sk['u'], sk['head'][1] + 0.9 * sk['u']))    # hand on heart
        elif PAY + 2.0 < t < PAY + 2.6:
            k = sstep(PAY + 2.0, PAY + 2.6, t)
            d['fa_t'] = (lambda sk: (lerp(470, 500, k), TOP - 40))   # puts the cake back in
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
        sk = draw_figure(ctx, alive(d, t, 2))
        h = sk['hand_b']; rrect(ctx, h[0] - 16, h[1] - 6, 32, 24, 8, hexc('#5a2f6a')); line(ctx, [(h[0] - 10, h[1] - 4), (h[0], h[1] - 18), (h[0] + 10, h[1] - 4)], 3, hexc('#3a1f48'))
        if PAY + 0.9 < t < MONT0: tear_drops(ctx, sk, t - PAY - 0.9, rate=1.0, a=0.9)
        if PAY + 0.3 < t: warmglow(ctx, sk['sh'][0], sk['sh'][1], 200, 0.16 * sstep(PAY + 0.4, PAY + 1.2, t))
        cache['old'] = sk
        return sk
    # evening: she comes back with a cane and a tiny box
    k = t - BACK
    x = kf(k, [(0.0, -70), (1.5, 395)])
    walking = k < 1.5
    d = stand(x=x, ground=FLOOR, u=OU, f=1, coat=OLDC, skirt=True, skirt_len=0.3, hair=('bun', GREY), glasses=True)
    d['pose'] = walk_pose(t * 4.5, amp=0.4, lean=0.14) if walking else dict(STAND, lean=0.14, head=-0.08)
    d['brow'] = 'up'; d['mouth'] = 'smile'
    d['alpha'] = sstep(0.0, 0.35, k)
    d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.15 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
    if k < SLIDE - BACK: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    elif t < SLIDE + 0.5: d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.75 * sk['u'], 470, sstep(SLIDE, SLIDE + 0.3, t)), TOP - 20))
    else: d['fa_t'] = (lambda sk: (sk['head'][0] + 0.2 * sk['u'], sk['head'][1] + 0.9 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 2))
    h = sk['hand_b']; line(ctx, [h, (h[0] + 6, FLOOR)], 5, hexc('#5a3e28'), d['alpha'])
    if t < SLIDE + 0.05:
        hf = sk['hand_f']; giftbox(ctx, hf[0] + 4, hf[1] + 4, 30, d['alpha'])
    cache['old'] = sk
    return sk

def cashier(ctx, t, cache):
    e = era(t)
    if e == 2:
        d = stand(x=CASH_X, ground=CASH_G, u=CU, f=-1, coat=MGRC, hair=('bun', BROWN), brow='up', mouth='smile', age=0.0)
    else:
        d = stand(x=CASH_X, ground=CASH_G, u=CU, f=-1, coat=CASHC, hair=('pony', BROWN), brow='flat', mouth='flat', headr=1.05)
    d['pose'] = dict(STAND, lean=0.05)
    if e == 0:
        if t < PAY - 0.9:
            d['brow'] = 'sad' if t > 2.5 else 'flat'
            sc = (t * 1.3) % 1
            d['fa_t'] = (lambda sk: (REG_X + 10, TOP - 70 + 10 * math.sin(t * 2)))
            d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.1 * sk['u'], sk['sh'][1] + 1.3 * sk['u']))
            if t > 6.6: d['pose'] = dict(STAND, lean=0.05, head=-0.12)    # she decides
        elif t < PAY:
            k = sstep(PAY - 0.9, PAY - 0.3, t)
            d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.25 * sk['u'], READER[0] + 6, k), lerp(sk['sh'][1] + 1.05 * sk['u'], READER[1] - 26, k)))
        elif t < PAY + 0.6:
            d['fa_t'] = (lambda sk: (READER[0] + 6, READER[1] - 22))
        elif t < MONT0:
            d['mouth'] = 'smile'; d['brow'] = 'up'
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.0 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))   # open palm: "keep it"
        else:
            d['mouth'] = 'flat'
            d['fa_t'] = (lambda sk: (REG_X + 10, TOP - 70 + 14 * math.sin(t * 7)))   # endless shifts
            d['pose'] = dict(STAND, lean=0.05 + 0.03 * math.sin(t * 7))
    elif e == 1:
        k = t - BACK
        d['brow'] = 'up'; d['mouth'] = 'o' if k < 1.2 else 'smile'
        if t < SLIDE + 0.85:
            d['fa_t'] = (lambda sk: (REG_X + 10, TOP - 60))
        elif t < OPEN:
            d['fa_t'] = (lambda sk: (lerp(676, 662, sstep(SLIDE + 0.85, OPEN, t)), lerp(TOP - 20, TOP - 44, sstep(SLIDE + 0.85, OPEN, t))))
            d['ba_t'] = (lambda sk: (lerp(704, 694, sstep(SLIDE + 0.85, OPEN, t)), lerp(TOP - 20, TOP - 44, sstep(SLIDE + 0.85, OPEN, t))))
        else:
            d['fa_t'] = (lambda sk: (662, TOP - 44)); d['ba_t'] = (lambda sk: (694, TOP - 44))
            d['pose'] = dict(STAND, lean=0.06, head=-0.05)
    else:
        k = t - JUMP
        if t < TAP2 - 0.8:
            d['fa_t'] = (lambda sk: (REG_X + 10, TOP - 70 + 10 * math.sin(t * 2)))
        elif t < TAP2 + 0.6:
            q = sstep(TAP2 - 0.8, TAP2 - 0.2, t)
            d['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.25 * sk['u'], READER[0] + 6, q), lerp(sk['sh'][1] + 1.05 * sk['u'], READER[1] - 26, q)))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.0 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 5))
    # apron + badge
    sh, hp = sk['sh'], sk['hip']
    bx, by = lerp(sh[0], hp[0], 0.3) - 5, lerp(sh[1], hp[1], 0.3)
    rect(ctx, bx - 10, by, 20, 14, hexc('#ffd27a') if e == 2 else hexc('#ffffff'))
    # her own card
    if (e == 0 and PAY - 0.9 < t < PAY + 0.7) or (e == 2 and TAP2 - 0.8 < t < TAP2 + 0.7):
        h = sk['hand_f']; rrect(ctx, h[0] - 15, h[1] - 10, 30, 20, 4, hexc('#e9a23b')); rect(ctx, h[0] - 15, h[1] - 4, 30, 4, hexc('#3a2a1a'))
    if e == 0 and t > PAY + 0.6 and t < MONT0 and False: pass
    cache['cash'] = sk
    return sk

def queue(ctx, t):
    if era(t) != 0 or t >= MONT0 - 0.1: return
    soft = sstep(PAY + 0.8, PAY + 1.6, t)
    # man with crossed arms
    d = stand(x=300, ground=FLOOR, u=52, f=1, coat=Q1C, hair=('short', hexc('#2a2a2a')), brow='sad' if soft < 0.5 else 'up', mouth='flat' if soft < 0.5 else 'smile')
    if soft < 0.5:
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.3 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
    s1 = draw_figure(ctx, alive(d, t, 7))
    # woman checking her watch
    d = stand(x=192, ground=FLOOR, u=50, f=1, coat=Q2C, skirt=True, skirt_len=0.2, hair=('pony', hexc('#c48a3a')), brow='flat', mouth='flat' if soft < 0.5 else 'smile')
    if soft < 0.5 and (t % 2.4) < 1.4:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
        d['pose'] = dict(STAND, head=0.3)
    s2 = draw_figure(ctx, alive(d, t, 9))
    for sk, t0 in ((s1, 2.6), (s2, 4.2), (s1, 6.4), (s2, 7.6)):   # sighs
        q = (t - t0) / 1.2
        if 0 <= q < 1:
            hx, hy = sk['head']
            for j in range(3):
                circle(ctx, hx + 24 + q * 40 + j * 12, hy - 4 - q * 30 - j * 6, 7 + j * 3, hexc('#8a90a8'), 0.5 * (1 - q))

def dad_kid(ctx, t, cache):
    if era(t) != 2: return
    k = t - JUMP
    paid = t > TAP2 + 0.3
    d = stand(x=398, ground=FLOOR, u=56, f=1, coat=DADC, hair=('short', hexc('#3a2418')), brow='sad' if not paid else 'up', mouth='flat' if not paid else 'smile')
    d['pose'] = dict(STAND, lean=0.06, head=-0.08 if not paid else 0.05)
    if not paid:
        d['fa_t'] = (lambda sk: (C_X0 + 18, TOP - 12))
    else:
        d['fa_t'] = (lambda sk: (sk['head'][0] + 0.15 * sk['u'], sk['head'][1] + 0.95 * sk['u']))
    d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.4 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 4))
    hop = abs(math.sin((t - TAP2) * 6)) * 16 * (1 - sstep(TAP2 + 1.5, TAP2 + 2.4, t)) if paid else 0
    kd = stand(x=318, ground=FLOOR - hop, u=34, f=1, coat=KIDC, hair=('pony', hexc('#3a2418')), headr=1.18, brow='up', mouth='o' if paid else 'smile')
    kd['fa_t'] = (lambda s_: sk['hand_b'])
    draw_figure(ctx, alive(kd, t, 6))
    # coins on the counter
    for i in range(5): circle(ctx, C_X0 + 30 + i * 13, TOP - 12, 6, hexc('#e9b949'))
    cache['dad'] = sk

def coins(ctx, t):
    if era(t) != 0 or t >= MONT0: return
    n = min(7, int(t / 0.8) + 1) if t < CAKE_OUT else 7
    for i in range(n): circle(ctx, C_X0 + 34 + (i % 4) * 14, TOP - 12 - (i // 4) * 4, 6.5, hexc('#e9b949'))

# ------------------------------------------------------------------ camera
CAM = [(0, 1.25, 480, 1170), (3.5, 1.3, 470, 1170), (5.0, 1.42, 480, 1175), (8.6, 1.42, 500, 1175), (9.3, 1.6, 610, 1175), (10.6, 1.6, 610, 1175),
       (11.4, 1.38, 540, 1170), (12.5, 1.38, 540, 1170), (13.0, 1.3, 560, 1160), (16.4, 1.36, 560, 1165), (16.8, 1.3, 540, 1165),
       (18.3, 1.3, 540, 1165), (19.2, 1.5, 590, 1170), (21.3, 1.5, 590, 1170), (21.55, 1.3, 540, 1165), (22.6, 1.45, 540, 1170),
       (24.6, 1.45, 560, 1170), (25.6, 1.25, 560, 1085), (30, 1.22, 560, 1080)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.05, 0.05, 0.07); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    store(ctx, t)
    e = era(t)
    sk_c = cashier(ctx, t, cache)
    queue(ctx, t)
    counter(ctx, t)
    register(ctx, t)
    # things on the counter
    if e == 0 and t < MONT0:
        bag(ctx, 498)
        if t < CAKE_OUT: cake(ctx, 500, TOP - 84)
        elif t < CAKE_OUT + 0.9:
            k = sstep(CAKE_OUT, CAKE_OUT + 0.9, t); cake(ctx, lerp(500, 572, k), lerp(TOP - 84, TOP - 10, min(1, k * 1.6)))
        elif t < PAY + 2.0: cake(ctx, 572, TOP - 10)
        elif t < PAY + 2.6:
            k = sstep(PAY + 2.0, PAY + 2.6, t); cake(ctx, lerp(572, 500, k), lerp(TOP - 10, TOP - 84, k))
        else: cake(ctx, 500, TOP - 84)
    coins(ctx, t)
    if e == 1:
        if SLIDE <= t < SLIDE + 0.9:
            k = sstep(SLIDE, SLIDE + 0.85, t); giftbox(ctx, lerp(470, 690, k), TOP - 6, 30)
        elif t >= SLIDE + 0.9:
            q = sstep(SLIDE + 0.85, OPEN, t)
            bx, by = lerp(690, 678, q), lerp(TOP - 6, TOP - 30, q)
            lid = sstep(OPEN, OPEN + 0.5, t)
            if lid > 0:
                rise = sstep(OPEN + 0.2, OPEN + 1.0, t)
                angel(ctx, bx, by - 24 - rise * 4, 26, 1.0, lit=rise, t=t)
            giftbox(ctx, bx, by, 30, 1.0, lid)
    if e == 2:
        lit = 0.5 + 0.5 * sstep(TAP2, TAP2 + 0.5, t)
        angel(ctx, REG_X + 40, TOP - 78, 30, 1.0, lit=lit, t=t)
    so = oldwoman(ctx, t, cache)
    dad_kid(ctx, t, cache)
    # the kindness spark
    if e == 0: wisp(ctx, (READER[0], READER[1] - 30), (OLD_X + 20, TOP - 110), (t - PAY - 0.1) / 1.0, 1.0)
    if e == 0 and PAY + 1.05 < t < PAY + 1.9: burst(ctx, OLD_X + 20, TOP - 110, (t - PAY - 1.05) / 0.8)
    if e == 2:
        wisp(ctx, (REG_X + 40, TOP - 130), (398, TOP - 120), (t - TAP2 - 0.15) / 1.0, 1.0)
        if TAP2 + 1.15 < t < TAP2 + 2.0: burst(ctx, 398, TOP - 120, (t - TAP2 - 1.15) / 0.8)
    if e == 1 and t > OPEN + 0.6:
        for k in range(5):
            ph = ((t - OPEN) * 0.4 + k / 5) % 1
            p = bez((700, TOP - 140), (420, TOP - 220), ph, 120)
            heart(ctx, p[0], p[1], 12, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(OPEN + 0.6, OPEN + 1.2, t))
    if e == 1 and t > OPEN + 0.7 and sk_c: tear_drops(ctx, sk_c, t - OPEN - 0.7, rate=1.3)
    if e == 1:   # evening: warmer, emptier store
        ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.rectangle(-600, 300, 2400, 2200); setc(ctx, hexc('#ffd9a8'), 0.35 * sstep(BACK - 0.3, BACK + 0.3, t) * (1 - sstep(JUMP - 0.2, JUMP, t))); ctx.fill(); ctx.restore()
    ctx.restore()
    if MONT0 - 0.1 < t < MONT1 + 0.3:
        q = sstep(MONT0 - 0.1, MONT0 + 0.3, t) * (1 - sstep(MONT1 - 0.1, MONT1 + 0.3, t))
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.04, 0.04, 0.08, 0.55 * q); ctx.fill()
        calendar(ctx, t)
    # speech bubbles (screen space)
    bubbles = []
    if 'old' in cache:
        hx, hy = cache['old']['head']
        if 5.0 < t < 8.3: bubbles.append(((hx, hy), ["Put the cake back,", "dear. It's fine."], sstep(5.0, 5.2, t) * (1 - sstep(8.1, 8.3, t))))
        if OPEN + 0.4 < t < JUMP - 0.15: bubbles.append(((hx, hy), ["For my angel", "at register 4."], sstep(OPEN + 0.4, OPEN + 0.6, t) * (1 - sstep(JUMP - 0.35, JUMP - 0.15, t))))
    if 'cash' in cache:
        hx, hy = cache['cash']['head']
        if PAY + 0.9 < t < MONT0 - 0.2: bubbles.append(((hx, hy), ["Keep the cake.", "Merry Christmas."], sstep(PAY + 0.9, PAY + 1.1, t) * (1 - sstep(MONT0 - 0.4, MONT0 - 0.2, t))))
    if 'dad' in cache:
        hx, hy = cache['dad']['head']
        if JUMP + 0.5 < t < TAP2 - 0.1: bubbles.append(((hx, hy), ["Sorry... I'm a", "little short."], sstep(JUMP + 0.5, JUMP + 0.7, t) * (1 - sstep(TAP2 - 0.3, TAP2 - 0.1, t))))
    scr_top = M(0, TOP - 198)[1]
    for (tip, lines, a) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, max(760, min(Y - 40 * z, scr_top - 6)), lines, a, fs=40)
    # transitions (soft dips, never black)
    for t0 in (MONT0 - 0.15, BACK - 0.3, JUMP):
        q = 1 - abs(t - t0) / 0.25
        if q > 0: ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.03, 0.03, 0.06, 0.55 * q); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.03, 0.03, 0.06, 0.94); gr.add_color_stop_rgba(0.8, 0.03, 0.03, 0.06, 0.78); gr.add_color_stop_rgba(1, 0.03, 0.03, 0.06, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # captions (top band only)
    captions(ctx, t, "SHE WAS 88. HER PURSE WAS EMPTY...", "...AND THE LINE BEHIND HER SIGHED.", 0.2, 1.5, 8.4)
    captions(ctx, t, "THE NEW CASHIER SAID NOTHING.", "SHE PAID WITH HER OWN CARD.", 8.7, 9.9, 12.4)
    captions(ctx, t, "SHE NEVER TOLD ANYONE.", "TWO WEEKS WENT BY...", 12.8, 14.2, 16.5)
    captions(ctx, t, "THEN SHE CAME BACK.", "WITH A TINY BOX.", 17.0, 18.0, 21.2)
    if t >= JUMP:
        a = sstep(JUMP, JUMP + 0.3, t) * (1 - sstep(24.6, 25.0, t))
        label(ctx, "2040", FW / 2, 250, 52, '#ffffff', a, bg='#2e6fd0')
    captions(ctx, t, "THE ANGEL NEVER LEFT REGISTER 4.", "NEITHER DID THE KINDNESS.", 21.7, 23.4, 24.6)
    if t > 25.0:
        thesis(ctx, t, 25.1, "KINDNESS ALWAYS", "FINDS ITS WAY", "BACK TO YOU.", "Tag someone who was kind when you needed it.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
