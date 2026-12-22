from kit import *
from dog import dog

# HIS CHAIR STAYED WARM – their big brother leaves in May. Every night the two little ones set his
# plate, fold a blanket on his chair and clip one more paper plane to the string above it; the dog
# sleeps in his seat. Christmas Eve, still empty – then the door opens, he catches both at once,
# the last paper plane lands on his cap, and when he sits down the chair is still warm.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'cw', 15.0)
W, H = FW, FH
FLOOR = 1360
TABLE_Y = 1225
SEAT_Y = 1290               # empty chair seat
GIRL_X = 230; BOY_X = 470; CHAIR_X = 760
DOOR_X0, DOOR_X1 = 910, 1070
UG, UB, UBR = 34, 40, 58
GIRLC = hexc('#e85d75'); BOYC = hexc('#3d7cc4'); OLIVE = hexc('#5d6b3c'); OLIVE_D = hexc('#46522c')
GIRL_HAIR = ('pony', hexc('#5a3420')); BOY_HAIR = ('short', hexc('#3a2418')); BRO_HAIR = ('short', hexc('#2a1a10'))
SIT = dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
MONTHS = [(0.0, 'MAY'), (2.2, 'JUNE'), (3.6, 'JULY'), (5.0, 'AUGUST'), (6.4, 'SEPTEMBER'), (7.8, 'OCTOBER'), (9.4, 'NOVEMBER'), (11.0, 'DECEMBER')]
DOG_ON = 6.6                # dog starts sleeping in his chair
XMAS = 12.6                 # Dec 24 circled
DOOR_OPEN = 16.0
BRO_IN = 16.35
BAG_DROP = 17.35
KIDS_UP = 16.55            # kids hop down
CATCH = 18.25
PUT_DOWN = 22.0
SIT_T = 22.9
WRAP = 23.5

def month_idx(t):
    i = 0
    for k, (t0, _) in enumerate(MONTHS):
        if t >= t0: i = k
    return i

def stand_hip(x, u, f, ground=FLOOR):
    return skeleton(dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND)))['hip']

# ------------------------------------------------------------------ props
def plane(ctx, x, y, s, ang, col=None, a=1.0):
    col = col or hexc('#f4f1e6')
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(1.0, 0); ctx.line_to(-0.8, -0.55); ctx.line_to(-0.45, 0.02); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    ctx.new_path(); ctx.move_to(1.0, 0); ctx.line_to(-0.8, 0.45); ctx.line_to(-0.45, 0.02); ctx.close_path(); setc(ctx, mixc(col, hexc('#8a8f9e'), 0.35), a); ctx.fill()
    line(ctx, [(1.0, 0), (-0.6, 0.05)], 0.06, hexc('#9aa0b0'), a)
    ctx.restore()

PLANE_COLS = ['#f4f1e6', '#ffd27a', '#9fd3ff', '#ff9fb0', '#b8f0a8', '#ffb46b', '#d6b8ff', '#ffffff']

def garland(ctx, t, n, glowk=0.0):
    x0, x1, y0 = 665, 895, 1092
    pts = [(lerp(x0, x1, k / 20), y0 + 26 * math.sin(math.pi * k / 20)) for k in range(21)]
    line(ctx, pts, 2.5, hexc('#c9b48a'))
    circle(ctx, x0, y0, 5, hexc('#7a5a3a')); circle(ctx, x1, y0, 5, hexc('#7a5a3a'))
    for i in range(n):
        k = (i + 0.7) / 7.6
        x = lerp(x0, x1, k); y = y0 + 26 * math.sin(math.pi * k)
        born = MONTHS[i][0] + 0.35
        pop = 1.0 if i == 0 else eout(clamp((t - born) / 0.35))
        if pop <= 0: continue
        sw = 0.08 * math.sin(t * 1.6 + i)
        line(ctx, [(x, y), (x, y + 12)], 2, hexc('#7a5a3a'))
        if glowk > 0: glow(ctx, x, y + 26, 34, hexc('#ffd27a'), 0.35 * glowk)
        plane(ctx, x, y + 26, 22 * pop, 0.25 + sw, hexc(PLANE_COLS[i]))
        if 0 < t - born < 0.6 and i > 0:
            q = (t - born) / 0.6
            for j in range(6):
                aa = j * 1.047
                star(ctx, x + math.cos(aa) * 36 * eout(q), y + 26 + math.sin(aa) * 36 * eout(q), 6 * (1 - q), hexc('#fff3c4'), 1 - q)

def window(ctx, t):
    x0, y0, w, h = 150, 895, 180, 200
    mi = month_idx(t)
    sky = [('#2b2a55', '#e08a5a')] * 4 + [('#232347', '#b8644a')] * 2 + [('#1c2036', '#5a6078')] + [('#0e1428', '#2a3a60')]
    c0, c1 = sky[mi]
    vgrad(ctx, y0, y0 + h, hexc(c0), hexc(c1), x0, x0 + w)
    circle(ctx, x0 + 130, y0 + 50, 20, hexc('#f6efd2'), 0.9)
    # tree outside
    tc = ['#3f8a4a', '#3f8a4a', '#4a9a4a', '#5a9a3e', '#d98a2b', '#c4512b', '#6a5a4a', '#e8eef8'][mi]
    line(ctx, [(x0 + 60, y0 + h), (x0 + 60, y0 + 120)], 10, hexc('#3a2a20'))
    if mi < 6:
        for (dx, dy, r) in [(0, 100, 46), (-30, 120, 34), (32, 118, 36), (0, 70, 34)]:
            circle(ctx, x0 + 60 + dx, y0 + dy * 0.9, r * 0.85, hexc(tc), 0.95)
    elif mi == 7:
        for (dx, dy, r) in [(0, 110, 30), (-22, 126, 22), (24, 124, 22)]:
            circle(ctx, x0 + 60 + dx, y0 + dy * 0.9, r, hexc('#e8eef8'), 0.6)
    rnd = random.Random(9)
    if mi in (4, 5):   # falling leaves
        for k in range(7):
            ph = (t * 0.35 + k / 7) % 1
            lx = x0 + 20 + rnd.uniform(0, 180) + 14 * math.sin(t * 2 + k); ly = y0 + ph * h
            circle(ctx, lx, ly, 5, hexc(tc), 0.9)
    if mi == 7:        # snow
        for k in range(26):
            ph = (t * 0.18 + k / 26) % 1
            sx = x0 + rnd.uniform(0, w) + 8 * math.sin(t * 1.3 + k); sy = y0 + ph * h
            circle(ctx, sx, sy, rnd.uniform(2, 4), hexc('#ffffff'), 0.9)
        rect(ctx, x0, y0 + h - 22, w, 22, hexc('#eef3fb'))
    # frame
    for (xx, yy, ww, hh) in [(x0 - 10, y0 - 10, w + 20, 12), (x0 - 10, y0 + h - 2, w + 20, 14), (x0 - 10, y0 - 10, 12, h + 20), (x0 + w - 2, y0 - 10, 12, h + 20),
                             (x0 + w / 2 - 5, y0, 10, h), (x0, y0 + h / 2 - 5, w, 10)]:
        rect(ctx, xx, yy, ww, hh, hexc('#f0e6d2'))
    rect(ctx, x0 - 22, y0 + h + 10, w + 44, 12, hexc('#d8ccb4'))

def calendar(ctx, t):
    x0, y0, w, h = 475, 885, 170, 200
    mi = month_idx(t); name = MONTHS[mi][1]
    rect(ctx, x0 + w / 2 - 2, y0 - 18, 4, 18, hexc('#5a4a3a')); circle(ctx, x0 + w / 2, y0 - 20, 5, hexc('#5a4a3a'))
    rrect(ctx, x0, y0, w, h, 6, hexc('#fbf7ee'))
    rect(ctx, x0, y0, w, 52, hexc('#c8423a'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    fs = 40 if len(name) < 8 else 32
    ctx.set_font_size(fs); ex = ctx.text_extents(name)
    ctx.move_to(x0 + w / 2 - ex[2] / 2 - ex[0], y0 + 26 + fs * 0.38); ctx.text_path(name); setc(ctx, hexc('#ffffff')); ctx.fill()
    for r in range(5):
        for c in range(7):
            cx, cy = x0 + 19 + c * 22, y0 + 72 + r * 26
            xd = mi == 7 and r * 7 + c > 24
            if r * 7 + c < 31:
                circle(ctx, cx, cy, 4, hexc('#b8b0a0'))
                if (r * 7 + c < 28 and mi < 7) or (mi == 7 and r * 7 + c < 23):   # crossed-off days
                    line(ctx, [(cx - 7, cy - 7), (cx + 7, cy + 7)], 2.4, hexc('#c8423a'), 0.75)
    if t > XMAS:   # Dec 24 circled
        q = clamp((t - XMAS) / 0.6)
        cx, cy = x0 + 19 + 2 * 22, y0 + 72 + 3 * 26
        ctx.new_path(); ctx.arc(cx, cy, 15, -1.5, -1.5 + 6.3 * eout(q)); ctx.set_line_width(4); setc(ctx, hexc('#2e9a4a')); ctx.stroke()
    # page flip on month change
    for (t0, _) in MONTHS[1:]:
        if t0 <= t < t0 + 0.35:
            k = (t - t0) / 0.35
            ctx.save(); ctx.translate(x0, y0); ctx.scale(1, 1 - k)
            rect(ctx, 0, 0, w, h, hexc('#fbf7ee'), 1 - k * 0.5); rect(ctx, 0, 0, w, 52, hexc('#c8423a'), 1 - k * 0.5)
            pn = MONTHS[[m[0] for m in MONTHS].index(t0) - 1][1]; fs2 = 40 if len(pn) < 8 else 32
            ctx.set_font_size(fs2); ex2 = ctx.text_extents(pn)
            ctx.move_to(w / 2 - ex2[2] / 2 - ex2[0], 26 + fs2 * 0.38); ctx.text_path(pn); setc(ctx, hexc('#ffffff'), 1 - k * 0.5); ctx.fill()
            for r in range(5):
                for c in range(7): circle(ctx, 19 + c * 22, 72 + r * 26, 4, hexc('#b8b0a0'), 1 - k * 0.5)
            ctx.restore()

def photo(ctx):
    x0, y0, w, h = 365, 935, 90, 76
    rect(ctx, x0 - 8, y0 - 8, w + 16, h + 16, hexc('#9a6a3a')); rect(ctx, x0, y0, w, h, hexc('#cfe3f0'))
    rect(ctx, x0, y0 + 64, w, 26, hexc('#8ac07a'))
    for (x, s, c) in [(x0 + 36, 1.0, OLIVE), (x0 + 66, 0.62, BOYC), (x0 + 86, 0.52, GIRLC)]:
        line(ctx, [(x, y0 + 80), (x, y0 + 80 - 34 * s)], 6 * s, c)
        circle(ctx, x, y0 + 80 - 44 * s, 10 * s, HEAD)
    rect(ctx, x0 + 24, y0 + 22, 24, 6, OLIVE_D)

def tree(ctx, t, a):
    if a <= 0: return
    x, base = 150, FLOOR
    rect(ctx, x - 10, base - 30, 20, 30, hexc('#5a3a22'), a)
    for k, (wd, y) in enumerate([(130, base - 30), (104, base - 90), (78, base - 145), (52, base - 192)]):
        ctx.new_path(); ctx.move_to(x - wd / 2, y); ctx.line_to(x + wd / 2, y); ctx.line_to(x, y - 90); ctx.close_path(); setc(ctx, hexc('#2f7a46'), a); ctx.fill()
    rnd = random.Random(3)
    for k in range(12):
        bx = x + rnd.uniform(-50, 50) * (1 - k / 14); by = base - 40 - k * 17
        on = 0.6 + 0.4 * math.sin(t * 3 + k)
        circle(ctx, bx, by, 5, hexc(['#ffd27a', '#ff6b6b', '#9fd3ff'][k % 3]), a * on)
    star(ctx, x, base - 282, 14, hexc('#ffd27a'), a)

def table(ctx, t):
    rect(ctx, 300, TABLE_Y, 380, 16, hexc('#9a6a42'))
    rect(ctx, 300, TABLE_Y + 16, 380, 8, hexc('#7a5032'))
    for x in (318, 650): rect(ctx, x, TABLE_Y + 24, 12, FLOOR - TABLE_Y - 24, hexc('#6a4228'))
    # plates: hers, his, and the brother's
    for (x, full) in [(345, True), (470, True), (630, False)]:
        ctx.new_path(); ctx.save(); ctx.translate(x, TABLE_Y - 2); ctx.scale(34, 7); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f4f1ea')); ctx.fill()
        if full: ctx.new_path(); ctx.save(); ctx.translate(x, TABLE_Y - 6); ctx.scale(18, 6); ctx.arc(0, 0, 1, 0, 3.15, ); ctx.restore(); setc(ctx, hexc('#e0a050')); ctx.fill()
    rect(ctx, 610, TABLE_Y - 30, 4, 28, hexc('#c0c4cc')); rect(ctx, 652, TABLE_Y - 30, 4, 28, hexc('#c0c4cc'))   # his fork & knife
    if t > 11.0:   # a little candle for Christmas
        rect(ctx, 535, TABLE_Y - 34, 12, 34, hexc('#f2ece0')); flame(ctx, 541, TABLE_Y - 34, 0.6, t)

def chair(ctx, x, seat, back_side, a=1.0, cushion=False):
    c = hexc('#8a5a3a'); dk = hexc('#6a4228')
    bx = x + back_side * 48
    rect(ctx, bx - 6, seat - 150, 12, 150 + FLOOR - seat, dk, a)
    for yy in (seat - 145, seat - 100, seat - 55): rect(ctx, bx - 6 - (0 if back_side > 0 else 0), yy, 12, 10, c, a)
    rrect(ctx, x - 52, seat, 104, 14, 4, c, a)
    rect(ctx, x - back_side * 46 - 5, seat + 14, 10, FLOOR - seat - 14, dk, a)
    if cushion: rrect(ctx, x - 44, seat - 44, 88, 46, 12, hexc('#e8c060'), a)

def blanket_folded(ctx, x, y, a=1.0):
    rrect(ctx, x - 42, y - 22, 84, 22, 6, hexc('#b8403a'), a)
    for k in range(4): rect(ctx, x - 42 + 10 + k * 20, y - 22, 5, 22, hexc('#e8d8b8'), 0.6 * a)
    rect(ctx, x - 42, y - 13, 84, 4, hexc('#e8d8b8'), 0.6 * a)

def door(ctx, t):
    o = sstep(DOOR_OPEN, DOOR_OPEN + 0.45, t)
    rect(ctx, DOOR_X0 - 12, FLOOR - 312, DOOR_X1 - DOOR_X0 + 24, 312, hexc('#e0d2b8'))
    rect(ctx, DOOR_X0, FLOOR - 300, DOOR_X1 - DOOR_X0, 300, hexc('#0a1226'))
    if o > 0:   # snowy night outside
        vgrad(ctx, FLOOR - 300, FLOOR, hexc('#13203f'), hexc('#3a4e7a'), DOOR_X0, DOOR_X1)
        rnd = random.Random(5)
        for k in range(18):
            ph = (t * 0.25 + k / 18) % 1
            circle(ctx, DOOR_X0 + rnd.uniform(5, 155), FLOOR - 300 + ph * 280, rnd.uniform(2, 4), hexc('#ffffff'), 0.9 * o)
        rect(ctx, DOOR_X0, FLOOR - 26, DOOR_X1 - DOOR_X0, 26, hexc('#eef3fb'), o)
    dw = (DOOR_X1 - DOOR_X0) * (1 - 0.82 * o)
    rect(ctx, DOOR_X1 - dw, FLOOR - 300, dw, 300, hexc('#7a4a32'))
    if dw > 60:
        rect(ctx, DOOR_X1 - dw + 18, FLOOR - 275, dw - 36, 105, hexc('#6a3e28')); rect(ctx, DOOR_X1 - dw + 18, FLOOR - 155, dw - 36, 125, hexc('#6a3e28'))
        circle(ctx, DOOR_X1 - dw + 18, FLOOR - 160, 7, hexc('#d9a441'))
    # wreath
    if dw > 60:
        cx = DOOR_X1 - dw / 2
        ctx.new_path(); ctx.arc(cx, FLOOR - 225, 22, 0, 6.3); ctx.set_line_width(12); setc(ctx, hexc('#2f7a46')); ctx.stroke()
        circle(ctx, cx, FLOOR - 203, 6, hexc('#d1342f'))

def room(ctx, t):
    vgrad(ctx, 540, FLOOR, hexc('#3a2e3a'), hexc('#4e3a3e'), -300, 1400)
    rect(ctx, -300, 1170, 1700, 6, hexc('#2e2430'), 0.6)
    for k in range(-6, 30): rect(ctx, k * 54, 1176, 3, FLOOR - 1176, hexc('#2e2430'), 0.35)   # wainscot
    vgrad(ctx, FLOOR, 2100, hexc('#6a4a34'), hexc('#3a2818'), -300, 1400)
    for k in range(8): rect(ctx, -300, FLOOR + 30 + k * 80, 1700, 3, hexc('#2a1a10'), 0.4)
    # dog bowl + a pair of small slippers in the foreground
    ctx.new_path(); ctx.save(); ctx.translate(300, FLOOR + 150); ctx.scale(44, 14); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#c8423a')); ctx.fill()
    rect(ctx, 262, FLOOR + 128, 76, 22, hexc('#c8423a')); ctx.new_path(); ctx.save(); ctx.translate(300, FLOOR + 128); ctx.scale(38, 8); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8a2a24')); ctx.fill()
    for dx in (0, 46): rrect(ctx, 820 + dx, FLOOR + 170, 40, 22, 10, hexc('#6a8ac8'))
    ctx.new_path(); ctx.save(); ctx.translate(560, FLOOR + 70); ctx.scale(420, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a3a3a'), 0.7); ctx.fill()
    # pendant lamp over the table
    window(ctx, t); photo(ctx); calendar(ctx, t)
    door(ctx, t)

# ------------------------------------------------------------------ people
def kid_fig(x, f, u, coat, hair, pose, t, seed, **kw):
    d = dict(x=x, ground=FLOOR, u=u, f=f, pose=pose, coat=coat, skirt=hair[0] == 'pony', skirt_len=0.12, buttons=(0, 0), hair=hair, headr=1.15, mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

def kid_state(t, who):
    """returns (fig dict, phase) for girl / boy"""
    girl = who == 'girl'
    u = UG if girl else UB; coat = GIRLC if girl else BOYC; hair = GIRL_HAIR if girl else BOY_HAIR
    sx = GIRL_X if girl else BOY_X
    seat_hip = (sx, 1236)
    sad = XMAS < t < DOOR_OPEN + 0.2
    if t < KIDS_UP:
        mi = month_idx(t); lt = t - MONTHS[mi][0]
        pose = dict(SIT, head=0.05)
        d = kid_fig(sx, 1, u, coat, hair, pose, t, 1 if girl else 2, hip=seat_hip)
        # look over at his chair right after each month flips
        if 0.2 < lt < 1.0 and t < XMAS: d['pose'] = dict(SIT, head=-0.12); d['brow'] = 'up'
        if sad: d['pose'] = dict(SIT, head=0.32, lean=0.12); d['brow'] = 'sad'; d['mouth'] = 'flat'
        if not girl and t > 11.0:   # December: he holds the last paper plane
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.25 * sk['u']))
        if t > DOOR_OPEN + 0.1:
            d['pose'] = dict(SIT, head=-0.2, lean=-0.05); d['brow'] = 'up'; d['mouth'] = 'o'
        return d, 'sit'
    # run to the door
    tx = 772 if girl else 800
    k = clamp((t - (KIDS_UP + (0.0 if girl else 0.12))) / (CATCH - KIDS_UP - 0.1))
    x0 = sx + 50
    x = lerp(x0, tx, eio(k) * 0.4 + k * 0.6)
    if t < CATCH:
        d = kid_fig(x, 1, u, coat, hair, run_pose(t * 8.5 + (0 if girl else 1.3)), t, 1 if girl else 2, mouth='o', brow='up')
        hop = sstep(KIDS_UP, KIDS_UP + 0.25, t)
        if hop < 1:
            sh = stand_hip(x, u, 1)
            d['hip'] = (lerp(sx, x, hop), lerp(seat_hip[1], sh[1], hop) - 30 * math.sin(math.pi * hop)); d['pose'] = dict(STAND, lean=0.2)
        if not girl: d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] - 0.9 * sk['u']))
        return d, 'run'
    if t < PUT_DOWN + 0.4:
        return None, 'held'
    # standing beside him while he sits
    if girl:
        d = kid_fig(668, 1, u, coat, hair, dict(STAND, lean=0.05), t, 1, brow='up')
        if t > WRAP - 0.6:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.05 * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
    else:
        d = kid_fig(880, -1, u, coat, hair, dict(STAND, lean=0.08), t, 2, brow='up')
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
    return d, 'stand'

def bro_cap(ctx, sk, a=1.0):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(f * sk['ha'] * 0.6)
    ctx.new_path(); ctx.move_to(-hr * 1.02, -hr * 0.1); ctx.line_to(-hr * 0.9, -hr * 0.95); ctx.line_to(hr * 0.9, -hr * 0.95); ctx.line_to(hr * 1.02, -hr * 0.1); ctx.close_path()
    setc(ctx, OLIVE, a); ctx.fill()
    line(ctx, [(f * hr * 0.2, -hr * 0.12), (f * hr * 1.55, -hr * 0.02)], hr * 0.2, OLIVE_D, a)
    ctx.restore()
    return (hx, hy - hr * 0.95)

def duffel(ctx, x, y, a=1.0, held=None):
    if held is not None: x, y = held[0], held[1] + 40
    rrect(ctx, x - 50, y - 44, 100, 44, 20, OLIVE_D, a)
    line(ctx, [(x - 50, y - 22), (x + 50, y - 22)], 3, hexc('#2e3820'), a)
    if held is not None: line(ctx, [(x - 24, y - 42), (x, y - 46), (x + 24, y - 42)], 4, hexc('#2e3820'), a)

def brother(t):
    d = dict(x=0, ground=FLOOR, u=UBR, f=-1, pose=dict(STAND), coat=OLIVE, skirt=False, buttons=(4, 4), hair=BRO_HAIR, mouth='smile', brow='up')
    if t < BRO_IN + 0.95:
        k = clamp((t - BRO_IN) / 0.95)
        d['x'] = lerp(1000, 868, k); d['pose'] = walk_pose(t * 6.5, amp=0.7) if k < 1 else dict(STAND)
        d['mouth'] = 'o'
    elif t < CATCH - 0.4:
        d['x'] = 868; d['pose'] = dict(STAND, lean=0.05); d['mouth'] = 'o'
    elif t < CATCH + 0.2:   # crouch with open arms
        d['x'] = 862; c = sstep(CATCH - 0.4, CATCH - 0.1, t) * (1 - sstep(CATCH, CATCH + 0.2, t))
        d['pose'] = dict(STAND, lean=0.25 * c, bl=(-0.1 - 0.3 * c, 0.6 * c), fl=(0.25 + 0.4 * c, 0.7 * c)); d['mouth'] = 'smile'
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.2 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 1.0 * sk['u'], sk['sh'][1] - 0.3 * sk['u']))
    elif t < PUT_DOWN + 0.4:
        d['x'] = 862 + 6 * math.sin((t - CATCH) * 2.2); d['pose'] = dict(STAND, lean=-0.06 + 0.04 * math.sin((t - CATCH) * 2.2), head=-0.1)
        d['eyes_closed'] = 19.3 < t < 20.4
    else:
        k1 = clamp((t - (PUT_DOWN + 0.4)) / (SIT_T - PUT_DOWN - 0.4))
        if k1 < 1:
            d['x'] = lerp(862, CHAIR_X + 8, k1); d['pose'] = walk_pose(t * 6, amp=0.5)
        else:
            k2 = sstep(SIT_T, SIT_T + 0.45, t)
            sh_ = stand_hip(CHAIR_X + 8, UBR, -1)
            d['x'] = CHAIR_X + 8; d['pose'] = lerp_pose(dict(STAND), dict(SIT, head=-0.05), k2)
            d['hip'] = (CHAIR_X + 8, lerp(sh_[1], SEAT_Y - 2, k2))
            if t > WRAP + 0.6: d['pose'] = dict(SIT, head=-0.12 if int(t * 1.2) % 2 else 0.12);
    return alive(d, t, 4)

# ------------------------------------------------------------------ camera
CAM = [(0, 1.45, 540), (2.0, 1.5, 560), (11.8, 1.5, 580), (12.8, 1.75, 430), (15.7, 1.78, 425),
       (16.2, 1.45, 720), (18.0, 1.5, 740), (18.6, 1.9, 810), (21.8, 1.9, 810), (22.6, 1.65, 750),
       (24.6, 1.65, 750), (25.6, 1.3, 600), (30, 1.3, 600)]

def cam(t):
    def c(z, x): return z, x, FLOOR - 420 / z
    if t <= CAM[0][0]: return c(*CAM[0][1:])
    for (t0, z0, x0), (t1, z1, x1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return c(lerp(z0, z1, k), lerp(x0, x1, k))
    return c(*CAM[-1][1:])

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.05, 0.04, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, t)
    tree(ctx, t, sstep(9.4, 10.0, t))
    warm = sstep(SIT_T, SIT_T + 1.2, t)
    garland(ctx, t, min(7, month_idx(t) + 1), glowk=warm)
    warmglow(ctx, 480, 980, 520, 0.16)
    if warm > 0: warmglow(ctx, CHAIR_X, 1210, 300 * (0.6 + 0.4 * warm), 0.32 * warm)
    bubbles = []
    # the empty chair (backrest on the right) – blanket folded on the seat
    chair(ctx, GIRL_X, 1280, -1, cushion=True)
    chair(ctx, CHAIR_X, SEAT_Y, 1)
    seated = t > SIT_T + 0.2
    if not seated: blanket_folded(ctx, CHAIR_X - 4, SEAT_Y)
    if t < DOOR_OPEN + 0.3 and month_idx(t) < 4:   # little glow of "his" place
        glow(ctx, CHAIR_X, SEAT_Y - 60, 80, hexc('#ffe9c0'), 0.10 + 0.05 * math.sin(t * 2))
    # dog: sleeps in his chair from autumn, runs to the door, then sits at his feet
    if DOG_ON < t < DOOR_OPEN + 0.25:
        a = sstep(DOG_ON, DOG_ON + 0.4, t)
        lift = sstep(DOOR_OPEN, DOOR_OPEN + 0.2, t)
        dog(ctx, CHAIR_X - 8, SEAT_Y - 22, 0.82, -1, t, 'lie', wag=0.2, a=a, lift=lift, ears=lift)
        if t < DOOR_OPEN and int(t * 1.2) % 2: atext(ctx, "z", CHAIR_X - 60, SEAT_Y - 90 - 10 * ((t * 1.2) % 1), 30, hexc('#ffffff'), 0.7)
    elif DOOR_OPEN + 0.25 <= t < PUT_DOWN + 0.4:
        k = clamp((t - DOOR_OPEN - 0.25) / 0.7)
        dx = lerp(CHAIR_X + 10, 985, eio(k))
        hop = abs(math.sin((t - DOOR_OPEN) * 7)) * 26
        if k < 1: dog(ctx, dx, FLOOR - hop, 0.95, 1, t, 'walk', wag=1.0, ears=0.5)
        else: dog(ctx, 985, FLOOR, 0.95, -1, t, 'sit', wag=1.0)
    elif t >= PUT_DOWN + 0.4:
        dog(ctx, 600, FLOOR, 0.95, 1, t, 'sit', wag=1.0)
    # boy behind the table, then the table, then the girl
    pre_boy, ph_b = kid_state(t, 'boy')
    pre_girl, ph_g = kid_state(t, 'girl')
    sk_boy = None
    if ph_b == 'sit':
        sk_boy = draw_figure(ctx, pre_boy)
        if t > 11.0:
            h = sk_boy['hand_f']; plane(ctx, h[0] + 14, h[1] - 4, 22, -0.15, hexc(PLANE_COLS[7]))
    tree_front = None
    table(ctx, t)
    bro = brother(t) if t > BRO_IN else None
    if t > DOOR_OPEN and t < BAG_DROP and bro is not None:
        pass
    if ph_g == 'sit':
        draw_figure(ctx, pre_girl)
    # duffel on the floor after the drop
    if t >= BAG_DROP: duffel(ctx, 1055, FLOOR)
    plane_pos = None
    if bro is not None:
        if ph_b == 'held':
            # lifted kids: boy behind his shoulder, girl in front on his arm
            sk0 = skeleton(dict(bro)); sh = sk0['sh']
            lift = eout(clamp((t - CATCH) / 0.35))
            sw = 6 * math.sin((t - CATCH) * 2.2)
            gh = (lerp(772, sh[0] - 62, lift), lerp(stand_hip(772, UG, 1)[1], sh[1] + 52, lift) - 18 * math.sin(math.pi * lift))
            bh = (lerp(800, sh[0] + 46, lift), lerp(stand_hip(800, UB, 1)[1], sh[1] + 34, lift) - 18 * math.sin(math.pi * lift))
            if t > PUT_DOWN:
                q = sstep(PUT_DOWN, PUT_DOWN + 0.4, t)
                gh = (lerp(gh[0], 668, q), lerp(gh[1], stand_hip(668, UG, 1)[1], q)); bh = (lerp(bh[0], 880, q), lerp(bh[1], stand_hip(880, UB, 1)[1], q))
            dang = dict(STAND, lean=0.3 * lift, bl=(-0.1, 0.5 * lift), fl=(0.35 * lift, 0.6 * lift))
            boy = kid_fig(bh[0], -1 if lift > 0.5 else 1, UB, BOYC, BOY_HAIR, dict(dang), t, 2, hip=bh, mouth='o' if t < 19.4 else 'smile', brow='up', eyes_closed=19.6 < t < 21.0)
            boy['fa_t'] = (lambda sk: (sh[0] + 2, sh[1] - 16)); boy['ba_t'] = (lambda sk: (sh[0] + 6, sh[1] - 4))
            girl = kid_fig(gh[0], 1, UG, GIRLC, GIRL_HAIR, dict(dang), t, 1, hip=gh, mouth='smile', brow='up', eyes_closed=19.3 < t < 20.8)
            girl['fa_t'] = (lambda sk: (sh[0] - 4, sh[1] + 4))
            bro['ba_t'] = (lambda sk: (bh[0] + 18, bh[1] - 18)); bro['fa_t'] = (lambda sk: (gh[0] - 16, gh[1] - 8))
            draw_figure(ctx, boy)
            bsk = draw_figure(ctx, bro); top = bro_cap(ctx, bsk)
            draw_figure(ctx, girl)
            h = bsk['hand_f']; circle(ctx, h[0], h[1], 0.14 * UBR, BODY)
            plane_pos = top
            cache['bro'] = bsk
            if 19.2 < t < 20.6: bubbles.append((bsk['head'], ["I'm home."], sstep(19.2, 19.35, t) * (1 - sstep(20.45, 20.6, t)), False, 60))
            if 20.8 < t < 22.0: bubbles.append(((bsk['head'][0] - 50, bsk['head'][1]), ["We kept it warm!"], sstep(20.8, 20.95, t) * (1 - sstep(21.85, 22.0, t)), False, 60))
        else:
            if t < BAG_DROP:   # carrying the duffel
                bro['ba_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 1.3 * sk['u']))
            if t > SIT_T + 0.2:
                bro['hide_ba'] = False
            bsk = draw_figure(ctx, bro); top = bro_cap(ctx, bsk)
            if t < BAG_DROP: duffel(ctx, 0, 0, held=bsk['hand_b'])
            plane_pos = top
            if t > SIT_T + 0.1:   # blanket over his shoulders, wrapped by his sister
                wa = sstep(WRAP - 0.3, WRAP + 0.3, t)
                sh = bsk['sh']; hp = bsk['hip']
                ctx.save(); ctx.new_path()
                ctx.move_to(sh[0] - 30, sh[1] - 6 + (1 - wa) * 60); ctx.line_to(sh[0] + 30, sh[1] - 10 + (1 - wa) * 60)
                ctx.line_to(hp[0] + 34, hp[1] + 8); ctx.line_to(hp[0] - 36, hp[1] + 8); ctx.close_path()
                setc(ctx, hexc('#b8403a'), wa); ctx.fill_preserve(); ctx.clip()
                for k in range(6): rect(ctx, sh[0] - 40 + k * 16, sh[1] - 20, 5, 140, hexc('#e8d8b8'), 0.55 * wa)
                ctx.restore()
                if wa < 1: blanket_folded(ctx, CHAIR_X - 4, SEAT_Y, 1 - wa)
            cache['bro'] = bsk
    if ph_b in ('run', 'stand'):
        sk_boy = draw_figure(ctx, pre_boy)
        if ph_b == 'run':
            h = sk_boy['hand_f']; plane(ctx, h[0] + 6, h[1] - 4, 22, -0.4, hexc(PLANE_COLS[7]))
            if t < CATCH and plane_pos is None: pass
    if ph_g in ('run', 'stand'):
        draw_figure(ctx, pre_girl)
    # the last paper plane: from the boy's hand in a loop onto his cap
    if t >= CATCH and plane_pos is not None:
        q = clamp((t - CATCH) / 1.0)
        start = (812, 1150); end = (plane_pos[0] + 2, plane_pos[1] - 10)
        if q < 1:
            p = bez(start, end, eio(q), 160)
            plane(ctx, p[0], p[1], 22, -0.4 + 0.7 * q, hexc(PLANE_COLS[7]))
        else:
            plane(ctx, end[0], end[1], 22, 0.3, hexc(PLANE_COLS[7]))
            if q < 1.0 or t < CATCH + 1.5:
                qq = clamp((t - CATCH - 1.0) / 0.5)
                for j in range(6):
                    aa = j * 1.047
                    star(ctx, end[0] + math.cos(aa) * 40 * eout(qq), end[1] + math.sin(aa) * 40 * eout(qq), 7 * (1 - qq), hexc('#fff3c4'), 1 - qq)
    if CATCH + 0.4 < t < PUT_DOWN + 2.5:   # hearts
        for k in range(6):
            ph = ((t - CATCH) * 0.4 + k / 6) % 1
            heart(ctx, 760 + 90 * math.sin(k * 2.1 + ph * 3), 1120 - ph * 220, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(CATCH + 0.4, CATCH + 1.0, t))
    # girl's wish on Christmas Eve
    if XMAS + 1.1 < t < DOOR_OPEN - 0.1 and pre_girl is not None:
        gsk = skeleton(pre_girl)
        bubbles.append((gsk['head'], ["Maybe he", "can't come..."], sstep(XMAS + 1.1, XMAS + 1.3, t) * (1 - sstep(DOOR_OPEN - 0.3, DOOR_OPEN - 0.1, t)), True, 30))
    ctx.restore()
    for (tip, lines, a, th, off) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - off * z, lines, a, fs=42, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.04, 0.03, 0.05, 0.94); gr.add_color_stop_rgba(0.78, 0.04, 0.03, 0.05, 0.78); gr.add_color_stop_rgba(1, 0.04, 0.03, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    captions(ctx, t, "THEIR BIG BROTHER LEFT IN MAY...", "...HIS CHAIR NEVER WENT COLD.", 0.0, 1.2, 7.7)
    captions(ctx, t, "HIS PLATE. HIS BLANKET.", "ONE MORE PAPER PLANE.", 8.1, 8.9, 12.2)
    captions(ctx, t, "CHRISTMAS EVE.", "STILL NO BROTHER.", 12.7, 13.4, 15.8, col2='#ff8a7a')
    captions(ctx, t, "THEN THE DOOR OPENED.", "HE CAUGHT THEM BOTH AT ONCE.", 16.2, 18.5, 21.9)
    captions(ctx, t, "HE SAT DOWN.", "IT WAS STILL WARM.", 22.4, 23.4, 24.7)
    if t > 25.0:
        thesis(ctx, t, 25.1, "HOME ISN'T A PLACE.", "IT'S WHO KEEPS", "YOUR CHAIR WARM.", "Tag the sibling who always saved your seat.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
