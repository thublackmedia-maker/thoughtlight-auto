from kit import *

# HE FORGOT THE WALKER – she has been in hospital for 41 days. Every morning he says good morning to her
# empty chair and her slippers, pours two cups of tea, waits at the window at night. On day 41 a car stops
# outside. He pushes his walker to the door... then simply lets go and walks to her. The walker stays alone.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'wk', 15.0)
FLOOR = 1350
UH, US, UD = 60, 54, 58          # him / her / daughter size
HIMC = hexc('#7a5c46'); HERC = hexc('#c76b8a'); DAUC = hexc('#3f8f84')
HAIRG = hexc('#e8e9ee')
SIT = dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
HER_CHAIR = 120; HIS_CHAIR = 500; TABLE = 310
WIN = (600, 800, 900, 1150)      # window x0, x1, y0, y1
DOOR0, DOOR1 = 900, 1060         # front doorway
HOUSE_END = 1080
B2, B3, B4 = 3.6, 6.4, 8.6       # montage cuts: tea / night / day 41
CAR_IN = 9.4                     # car slides into the window view
SEE = 10.4                       # he sees it
PUSH = 12.3                      # starts pushing the walker to the door
LETGO = 14.3                     # lets go
DOOR_OPEN = 15.3
OUT = 16.6                       # he is outside, she sees him
HUG = 19.4
WX_STOP = 790                    # where the walker is left
HUG_X = 1220; GMA_X = 1300; DAU_X = 1420

def daynum(t):
    if t < B2: return 3
    if t < B3: return 17
    if t < B4: return 29
    return 41

# ---------------------------------------------------------------- props
def walker(ctx, x, u, a=1.0, f=1, glowk=0.0):
    """walking frame, side view, centred at x on the floor"""
    hy = FLOOR - 1.72 * u
    if glowk > 0:
        glow(ctx, x, FLOOR - 0.8 * u, 2.6 * u, hexc('#ffe2a0'), 0.55 * glowk)
        ctx.new_path(); ctx.save(); ctx.translate(x, FLOOR + 4); ctx.scale(1.1 * u, 0.18 * u); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffe2a0'), 0.5 * glowk); ctx.fill()
    met = hexc('#c3cad6'); dk = hexc('#7d8696')
    xf, xb = x + f * 0.42 * u, x - f * 0.42 * u
    line(ctx, [(xb, FLOOR - 0.12 * u), (xb, hy)], 0.11 * u, dk, a)
    line(ctx, [(xf, FLOOR - 0.2 * u), (xf, hy)], 0.11 * u, met, a)
    line(ctx, [(xb, hy), (xf, hy)], 0.12 * u, met, a)
    line(ctx, [(xb, FLOOR - 0.75 * u), (xf, FLOOR - 0.75 * u)], 0.08 * u, dk, a)
    # grips
    line(ctx, [(xb - f * 0.05 * u, hy), (xb + f * 0.22 * u, hy)], 0.2 * u, hexc('#2a2a33'), a)
    line(ctx, [(xf - f * 0.22 * u, hy), (xf + f * 0.05 * u, hy)], 0.2 * u, hexc('#2a2a33'), a)
    # wheel front, tennis ball back
    circle(ctx, xf, FLOOR - 0.15 * u, 0.15 * u, hexc('#2a2a33'), a); circle(ctx, xf, FLOOR - 0.15 * u, 0.06 * u, met, a)
    circle(ctx, xb, FLOOR - 0.13 * u, 0.14 * u, hexc('#c8e04a'), a)
    ctx.new_path(); ctx.arc(xb, FLOOR - 0.13 * u, 0.09 * u, 0.3, 2.8); ctx.set_line_width(0.025 * u); setc(ctx, hexc('#ffffff'), 0.8 * a); ctx.stroke()
    return (xb + f * 0.08 * u, hy), (xf - f * 0.08 * u, hy)

def armchair(ctx, x, col, f=1):
    c = hexc(col); d = mixc(c, hexc('#000000'), 0.3)
    bx = x - f * 70
    rrect(ctx, bx - 16, FLOOR - 270, 32, 270, 12, c)
    rrect(ctx, x - 80, FLOOR - 140, 160, 44, 14, c)
    rrect(ctx, x + f * 40 - 18, FLOOR - 175, 36, 90, 12, d)
    rect(ctx, x - 72, FLOOR - 98, 12, 98, d); rect(ctx, x + 60, FLOOR - 98, 12, 98, d)

def cup(ctx, x, y, col, t, steam, a=1.0):
    rrect(ctx, x - 14, y - 26, 28, 26, 6, hexc(col), a)
    ctx.new_path(); ctx.arc(x + 16, y - 14, 7, -1.4, 1.4); ctx.set_line_width(3.5); setc(ctx, hexc(col), a); ctx.stroke()
    rect(ctx, x - 20, y - 2, 40, 5, hexc('#f2ece0'), a)
    if steam > 0:
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            sx = x - 6 + k * 6 + 5 * math.sin(t * 3 + k * 2); sy = y - 32 - ph * 60
            circle(ctx, sx, sy, 3 + ph * 5, hexc('#ffffff'), 0.4 * steam * (1 - ph))

def slippers(ctx, x, a=1.0):
    for dx in (0, 34):
        ctx.new_path(); ctx.save(); ctx.translate(x + dx, FLOOR - 8); ctx.scale(15, 9); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ff9fbf'), a); ctx.fill()
        circle(ctx, x + dx + 6, FLOOR - 14, 6, hexc('#ffffff'), a)

def calendar(ctx, x, y, d, t):
    rrect(ctx, x - 70, y - 20, 140, 160, 8, hexc('#f6f1e4'))
    rect(ctx, x - 70, y - 20, 140, 30, hexc('#c0392b'))
    line(ctx, [(x - 40, y - 26), (x - 40, y - 12)], 4, hexc('#444444')); line(ctx, [(x + 40, y - 26), (x + 40, y - 12)], 4, hexc('#444444'))
    for i in range(42):
        cx = x - 60 + (i % 7) * 20 + 0; cy = y + 22 + (i // 7) * 19
        rect(ctx, cx - 1, cy - 1, 16, 15, hexc('#e2dccb'))
        if i < d - 1:
            line(ctx, [(cx + 2, cy + 1), (cx + 13, cy + 12)], 2.4, hexc('#c0392b'), 0.85)
            line(ctx, [(cx + 13, cy + 1), (cx + 2, cy + 12)], 2.4, hexc('#c0392b'), 0.85)
        elif i == d - 1:
            if d == 41:
                ctx.new_path(); ctx.arc(cx + 7, cy + 6, 13, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#c0392b')); ctx.stroke()
                heart(ctx, cx + 7, cy + 7, 7, hexc('#e8455a'))
            else:
                rect(ctx, cx - 1, cy - 1, 16, 15, hexc('#ffd27a'))

def wedding_photo(ctx, x, y):
    rrect(ctx, x - 52, y - 64, 104, 128, 6, hexc('#a8783e'))
    rect(ctx, x - 42, y - 54, 84, 108, hexc('#efe3c8'))
    # tiny couple
    circle(ctx, x - 14, y - 18, 9, hexc('#3d86f0')); line(ctx, [(x - 14, y - 9), (x - 14, y + 22)], 5, hexc('#222222'))
    line(ctx, [(x - 14, y + 22), (x - 20, y + 42)], 4, hexc('#222222')); line(ctx, [(x - 14, y + 22), (x - 8, y + 42)], 4, hexc('#222222'))
    circle(ctx, x + 14, y - 18, 9, hexc('#3d86f0'))
    ctx.new_path(); ctx.move_to(x + 14, y - 8); ctx.line_to(x + 28, y + 42); ctx.line_to(x, y + 42); ctx.close_path(); setc(ctx, hexc('#ffffff')); ctx.fill()
    heart(ctx, x, y - 36, 7, hexc('#e8455a'))
    text_center(ctx, "1961", x, y + 56, 15, (0.35, 0.25, 0.15, 1), 1.0, shadow=False)

def plant(ctx, x, y, droop):
    rrect(ctx, x - 22, y - 34, 44, 34, 6, hexc('#c46a3a'))
    for k, ang in enumerate((-0.6, -0.2, 0.25, 0.6)):
        a2 = ang * (1 + 1.6 * droop)
        tip = (x + math.sin(a2) * 60, y - 34 - math.cos(a2) * 60 * (1 - 0.6 * droop))
        line(ctx, [(x, y - 34), tip], 4, hexc('#3f8a4a'))
        circle(ctx, tip[0], tip[1], 9, hexc('#ff7aa8') if droop < 0.5 else hexc('#b98aa0'))

def sky_col(t):
    if t < B3: return hexc('#bfe2ff'), hexc('#fff3d8')
    if t < B4: return hexc('#0b1233'), hexc('#26305e')
    return hexc('#8fc8ff'), hexc('#ffe1b0')

def window(ctx, t):
    x0, x1, y0, y1 = WIN
    top, bot = sky_col(t)
    vgrad(ctx, y0, y1, top, bot, x0, x1)
    night = B3 <= t < B4
    if night:
        circle(ctx, x1 - 50, y0 + 60, 24, hexc('#f3f0e0')); circle(ctx, x1 - 40, y0 + 52, 21, top)
        rnd = random.Random(2)
        for i in range(14): circle(ctx, rnd.uniform(x0 + 10, x1 - 10), rnd.uniform(y0 + 10, y1 - 120), rnd.uniform(1.2, 2.6), hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 3 + i))
    # street view: hedge + road
    rect(ctx, x0, y1 - 70, x1 - x0, 70, hexc('#4c7a4a') if not night else hexc('#1b2a2a'))
    rect(ctx, x0, y1 - 40, x1 - x0, 40, hexc('#8d8f96') if not night else hexc('#2a2c36'))
    # car arrives (day 41)
    if t > CAR_IN:
        cxp = kf(t, [(CAR_IN, x1 + 120), (CAR_IN + 1.0, x1 - 80)])
        ctx.save(); ctx.new_path(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
        rrect(ctx, cxp - 70, y1 - 72, 140, 36, 12, hexc('#c94a3a'))
        rrect(ctx, cxp - 42, y1 - 98, 84, 32, 12, hexc('#b03e30'))
        rect(ctx, cxp - 34, y1 - 92, 30, 20, hexc('#cfe8ff')); rect(ctx, cxp + 4, y1 - 92, 30, 20, hexc('#cfe8ff'))
        circle(ctx, cxp - 42, y1 - 34, 13, hexc('#1a1a1a')); circle(ctx, cxp + 42, y1 - 34, 13, hexc('#1a1a1a'))
        if t > CAR_IN + 1.3:   # a small figure at the car door (her)
            circle(ctx, cxp + 82, y1 - 92, 11, hexc('#3d86f0')); line(ctx, [(cxp + 82, y1 - 80), (cxp + 82, y1 - 48)], 6, HERC)
        ctx.restore()
    # frame + cross + sill
    for (ax, ay, bx, by) in [(x0, y0, x1, y0), (x0, y1, x1, y1), (x0, y0, x0, y1), (x1, y0, x1, y1), ((x0 + x1) / 2, y0, (x0 + x1) / 2, y1), (x0, (y0 + y1) / 2 - 20, x1, (y0 + y1) / 2 - 20)]:
        line(ctx, [(ax, ay), (bx, by)], 12, hexc('#f2ece0'))
    rect(ctx, x0 - 20, y1 + 4, x1 - x0 + 40, 14, hexc('#e0d6c2'))
    # curtains
    for s in (-1, 1):
        xx = x0 - 30 if s < 0 else x1 + 4
        rrect(ctx, xx, y0 - 30, 26, y1 - y0 + 70, 10, hexc('#c9a24a'))

def room(ctx, t):
    night = B3 <= t < B4
    # back wall
    vgrad(ctx, 640, FLOOR, hexc('#e9d9bf'), hexc('#d8c2a0'), -400, DOOR1)
    for i in range(-8, 24): rect(ctx, -400 + i * 60, 640, 2, FLOOR - 640, hexc('#c9b08a'), 0.35)   # wallpaper stripes
    rect(ctx, -400, FLOOR - 70, DOOR1 + 400, 70, hexc('#c8b08c'))      # wainscot
    rect(ctx, -400, FLOOR - 74, DOOR1 + 400, 6, hexc('#a88a64'))
    wedding_photo(ctx, HER_CHAIR + 10, 1000)
    calendar(ctx, TABLE, 950, daynum(t), t)
    window(ctx, t)
    plant(ctx, 690, FLOOR - 4, 0.0 if t < B3 else (1.0 if t < B4 else 0.6))
    # lamp (on at night)
    lx = 380
    line(ctx, [(lx, FLOOR), (lx, FLOOR - 300)], 5, hexc('#5a4a3a'))
    ctx.new_path(); ctx.move_to(lx - 44, FLOOR - 300); ctx.line_to(lx + 44, FLOOR - 300); ctx.line_to(lx + 28, FLOOR - 360); ctx.line_to(lx - 28, FLOOR - 360); ctx.close_path()
    setc(ctx, hexc('#f4d9a0') if night else hexc('#e8d6b4')); ctx.fill()
    # doorway
    o = sstep(DOOR_OPEN - 0.3, DOOR_OPEN + 0.4, t)
    rect(ctx, DOOR0 - 14, FLOOR - 330, DOOR1 - DOOR0 + 28, 330, hexc('#f2ece0'))
    vgrad(ctx, FLOOR - 316, FLOOR, hexc('#ffe9b8'), hexc('#ffd08a'), DOOR0, DOOR1)
    dw = (DOOR1 - DOOR0) * (1 - 0.82 * o)
    rect(ctx, DOOR0, FLOOR - 316, dw, 316, hexc('#7a4a2a'))
    if dw > 60:
        rect(ctx, DOOR0 + 20, FLOOR - 290, dw - 40, 110, hexc('#8e5a36')); rect(ctx, DOOR0 + 20, FLOOR - 160, dw - 40, 120, hexc('#8e5a36'))
        circle(ctx, DOOR0 + dw - 18, FLOOR - 160, 7, hexc('#d9a441'))
    # floor
    vgrad(ctx, FLOOR, 2300, hexc('#a0704a'), hexc('#5e3e28'), -400, HOUSE_END)
    for k in range(1, 9):
        y = FLOOR + k * k * 9
        rect(ctx, -400, y, HOUSE_END + 400, 2, hexc('#4a3020'), 0.35)
    # rug
    ctx.new_path(); ctx.save(); ctx.translate(TABLE, FLOOR + 70); ctx.scale(330, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6a2e3a')); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(TABLE, FLOOR + 70); ctx.scale(290, 34); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(4); setc(ctx, hexc('#c9a24a'), 0.6); ctx.stroke()
    armchair(ctx, HER_CHAIR, '#b5566b', 1)
    # her knitting on her chair
    circle(ctx, HER_CHAIR + 20, FLOOR - 156, 20, hexc('#7d5ba6')); line(ctx, [(HER_CHAIR + 2, FLOOR - 186), (HER_CHAIR + 44, FLOOR - 140)], 3, hexc('#d9c9a0'))
    slippers(ctx, HER_CHAIR + 40)
    armchair(ctx, HIS_CHAIR, '#5a6e8a', -1)
    # side table + cups
    rect(ctx, TABLE - 60, FLOOR - 120, 120, 12, hexc('#6a4a32')); rect(ctx, TABLE - 8, FLOOR - 110, 16, 110, hexc('#5a3e28'))
    cup(ctx, TABLE - 28, FLOOR - 120, '#f2b8c8', t, 0.0)   # hers – always cold
    cup(ctx, TABLE + 26, FLOOR - 120, '#9fc3e8', t, 1.0 if t < B4 else 0.0)
    # foreground: low coffee table + yarn basket (depth)
    rrect(ctx, 150, FLOOR + 190, 420, 26, 10, hexc('#2a1a10'))
    rect(ctx, 175, FLOOR + 214, 18, 140, hexc('#2e1e12')); rect(ctx, 527, FLOOR + 214, 18, 140, hexc('#2e1e12'))
    rrect(ctx, 230, FLOOR + 160, 120, 30, 6, hexc('#5a6e8a')); rrect(ctx, 240, FLOOR + 140, 100, 22, 6, hexc('#b5566b'))
    rrect(ctx, 420, FLOOR + 110, 70, 82, 6, hexc('#a8783e')); rect(ctx, 428, FLOOR + 118, 54, 66, hexc('#efe3c8'))
    heart(ctx, 455, FLOOR + 150, 14, hexc('#e8455a'))
    rrect(ctx, -60, FLOOR + 230, 150, 110, 30, hexc('#7a5236')); circle(ctx, -10, FLOOR + 225, 34, hexc('#7d5ba6')); circle(ctx, 45, FLOOR + 222, 30, hexc('#d1342f'))
    line(ctx, [(-30, FLOOR + 200), (40, FLOOR + 250)], 4, hexc('#d9c9a0'))

def outside(ctx, t):
    vgrad(ctx, 640, FLOOR, hexc('#8fc8ff'), hexc('#ffe1b0'), HOUSE_END, 2400)
    glow(ctx, 1700, 900, 220, hexc('#fff2c0'), 0.5); circle(ctx, 1700, 900, 50, hexc('#fff6d8'))
    for (x, y, s) in [(1300, 760, 1.0), (1620, 720, 0.8)]: cloud(ctx, x, y, s, 0.9)
    # tree
    line(ctx, [(1820, FLOOR), (1820, FLOOR - 260)], 26, hexc('#6a4630'))
    for (dx, dy, r) in [(-60, -270, 80), (50, -290, 90), (0, -360, 90), (-90, -200, 60), (90, -210, 60)]: circle(ctx, 1820 + dx, FLOOR + dy, r, hexc('#5aa860'))
    # fence
    for k in range(14):
        x = 1120 + k * 60
        rrect(ctx, x, FLOOR - 120, 22, 120, 6, hexc('#f4efe4'))
    rect(ctx, 1110, FLOOR - 90, 900, 10, hexc('#f4efe4'))
    # car parked
    cx = 1600
    rrect(ctx, cx - 170, FLOOR - 120, 340, 90, 30, hexc('#c94a3a'))
    rrect(ctx, cx - 100, FLOOR - 190, 200, 86, 30, hexc('#b03e30'))
    rect(ctx, cx - 84, FLOOR - 176, 76, 58, hexc('#cfe8ff')); rect(ctx, cx + 8, FLOOR - 176, 76, 58, hexc('#cfe8ff'))
    circle(ctx, cx - 100, FLOOR - 26, 32, hexc('#1a1a1a')); circle(ctx, cx + 100, FLOOR - 26, 32, hexc('#1a1a1a'))
    circle(ctx, cx - 100, FLOOR - 26, 12, hexc('#9aa0aa')); circle(ctx, cx + 100, FLOOR - 26, 12, hexc('#9aa0aa'))
    # lawn + path
    vgrad(ctx, FLOOR, 2300, hexc('#6fb062'), hexc('#3f7a40'), HOUSE_END, 2400)
    rect(ctx, HOUSE_END, FLOOR - 4, 1400, 24, hexc('#d8c39a'))
    rnd = random.Random(9)
    for i in range(40):
        x = rnd.uniform(HOUSE_END + 20, 2300); y = rnd.uniform(FLOOR + 40, 1900)
        for d in (-8, 0, 8): line(ctx, [(x, y), (x + d, y - 16)], 3, hexc('#2f6a32'))
        if i % 3 == 0: circle(ctx, x + 10, y - 18, 6, hexc(['#ffd23f', '#ffffff', '#ff7aa8'][i % 3]))
    # foreground bushes with flowers
    for i, bx in enumerate(range(1120, 2300, 170)):
        by = FLOOR + 250 + (i % 2) * 40
        for (dx, dy, r) in [(-50, 0, 55), (0, -30, 65), (50, 0, 55)]: circle(ctx, bx + dx, by + dy, r, hexc('#3d7a3e'))
        r2 = random.Random(i)
        for k in range(6): circle(ctx, bx + r2.uniform(-80, 80), by + r2.uniform(-70, 20), 8, hexc(['#ff7aa8', '#ffd23f', '#ffffff'][k % 3]))
    # house facade edge + eave
    rect(ctx, HOUSE_END - 20, 600, 40, FLOOR - 600, hexc('#b9a483'))
    rect(ctx, -400, 610, HOUSE_END + 460, 34, hexc('#7a4f3a'))

# ---------------------------------------------------------------- people
def him_state(t):
    """returns (x, f, mode) mode: walker / sit / free"""
    if t < B2: return 260, -1, 'walker'
    if t < B3: return HIS_CHAIR + 8, -1, 'sit'
    if t < PUSH: return 540, 1, 'walker'
    if t < LETGO:
        return kf(t, [(PUSH, 540), (LETGO - 0.2, WX_STOP - 0.75 * UH)]), 1, 'walker'
    x = kf(t, [(LETGO, WX_STOP - 0.75 * UH), (LETGO + 0.5, WX_STOP - 0.55 * UH), (HUG, HUG_X)])
    return x, 1, 'free'

def walker_x(t):
    x, f, mode = him_state(t)
    if mode == 'walker': return x + f * 0.75 * UH
    if mode == 'sit': return HIS_CHAIR + 120
    return WX_STOP

def draw_him(ctx, t, cache):
    x, f, mode = him_state(t)
    d = dict(x=x, ground=FLOOR, u=UH, f=f, pose=dict(STAND), coat=HIMC, skirt=False, buttons=(4, 4), hair=('short', HAIRG), glasses=True,
             mouth='flat', brow='sad')
    moving = (PUSH < t < LETGO) or (LETGO < t < HUG)
    if mode == 'walker':
        d['pose'] = dict(STAND, lean=0.26, head=-0.18)
        if moving: d['pose'] = dict(walk_pose(t * 4.0, amp=0.3, lean=0.26), head=-0.18)
        wx = walker_x(t)
        gb, gf = (wx - f * 0.34 * UH, FLOOR - 1.72 * UH), (wx + f * 0.34 * UH, FLOOR - 1.72 * UH)
        d['ba_t'] = gb; d['fa_t'] = gb if t < B2 else gf
        if t < B2:   # talks to her slippers, one hand off the walker toward her chair
            d['fa_t'] = (lambda sk: (sk['sh'][0] + f * 0.9 * UH, sk['sh'][1] + 0.2 * UH))
            d['mouth'] = 'o' if (0.9 < t < 2.4 and int(t * 6) % 2) else 'smile'; d['brow'] = 'sad'
        if B3 <= t < B4:
            d['pose']['head'] = -0.35; d['mouth'] = 'flat'
        if t >= SEE:
            d['brow'] = 'up'; d['mouth'] = 'o' if t < SEE + 1.2 else 'smile'; d['pose']['head'] = -0.1
    elif mode == 'sit':
        d['pose'] = dict(SIT, lean=0.06, head=0.2 + 0.03 * math.sin(t))
        d['hip'] = (x, FLOOR - 132)
        d['fa_t'] = (lambda sk: (sk['hip'][0] + f * 0.75 * UH, sk['hip'][1] - 0.1 * UH)); d['ba_t'] = (lambda sk: (sk['hip'][0] - f * 0.55 * UH, sk['hip'][1] - 0.05 * UH))
        d['mouth'] = 'flat'
    else:
        k = t - LETGO
        if t < HUG:
            sp = 3.4 + 2.6 * sstep(0.5, 2.6, k)
            d['pose'] = dict(walk_pose(t * sp, amp=lerp(0.35, 0.75, sstep(0.3, 2.5, k)), lean=lerp(0.26, 0.08, sstep(0.0, 1.6, k))), head=-0.08)
            d['mouth'] = 'smile' if k > 0.8 else 'flat'; d['brow'] = 'up'
            if k < 0.8:   # hands lift off the grips
                d['fa_t'] = (lambda sk: (sk['sh'][0] + f * 0.75 * UH, sk['sh'][1] + 0.6 * UH - 0.2 * UH * sstep(0, 0.8, k)))
            elif DOOR_OPEN - 0.5 < t < DOOR_OPEN + 0.4:   # pushes the door
                d['fa_t'] = (lambda sk: (sk['sh'][0] + f * 1.3 * UH, sk['sh'][1] - 0.05 * UH))
            elif t > HUG - 1.2:
                d['fa_t'] = (lambda sk: (sk['sh'][0] + f * 1.1 * UH, sk['sh'][1] - 0.35 * UH))
                d['ba_t'] = (lambda sk: (sk['sh'][0] + f * 0.7 * UH, sk['sh'][1] - 0.45 * UH))
        else:
            d['pose'] = dict(STAND, lean=0.12, head=0.1)
            d['mouth'] = 'smile'; d['brow'] = 'up'; d['eyes_closed'] = (t > HUG + 0.4 and t < HUG + 1.6)
            d['fa_t'] = (lambda sk: (GMA_X + 0.25 * US, sk['sh'][1] + 0.1 * UH))
            d['ba_t'] = (lambda sk: (GMA_X - 0.05 * US, sk['sh'][1] + 0.35 * UH))
            if 20.9 < t < 22.6: d['mouth'] = 'o' if int(t * 6) % 2 else 'smile'
    d = alive(d, t, 1.0)
    if mode == 'walker' or (mode == 'sit') or t < LETGO + 0.01:
        pass
    sk = draw_figure(ctx, d)
    # mustache
    hx, hy = sk['head']; hr = sk['hr']
    line(ctx, [(hx + f * hr * 0.4, hy + hr * 0.28), (hx + f * hr * 0.78, hy + hr * 0.26)], hr * 0.13, HAIRG)
    cache['him'] = sk
    return sk

def gma_x(t):
    return kf(t, [(11.2, 1530), (OUT, GMA_X)])

def draw_family(ctx, t, cache):
    if t < 11.0: return
    x = gma_x(t); walking = t < OUT
    d = dict(x=x, ground=FLOOR, u=US, f=-1, pose=dict(STAND, lean=0.12), coat=HERC, skirt=True, skirt_len=0.3, buttons=(0, 0),
             hair=('bun', HAIRG), glasses=True, mouth='smile', brow='up')
    if walking: d['pose'] = dict(walk_pose(t * 3.2, amp=0.32, lean=0.14))
    d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.55 * US * -1 * 0 + 0.0, sk['sh'][1] + 1.25 * US))   # cane hand
    if OUT <= t < HUG:
        d['mouth'] = 'o'; d['brow'] = 'up'
        d['fa_t'] = (lambda sk: (sk['head'][0] - 0.3 * US, sk['head'][1] + 0.45 * US))   # hand to mouth
        if t > OUT + 1.6:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 1.15 * US, sk['sh'][1] - 0.4 * US))   # reaches for him
    elif t >= HUG:
        d['pose'] = dict(STAND, lean=0.16, head=0.12); d['eyes_closed'] = True if t < HUG + 3.0 else d.get('eyes_closed')
        d['fa_t'] = (lambda sk: (HUG_X - 0.25 * UH, sk['sh'][1] - 0.05 * US))
    d = alive(d, t, 2.0)
    sk = draw_figure(ctx, d)
    h = sk['hand_b']; line(ctx, [(h[0], h[1]), (h[0] - 4, FLOOR)], 5, hexc('#5a3e28'))   # cane
    # hospital bracelet
    circle(ctx, sk['hand_f'][0], sk['hand_f'][1] + 6, 5, hexc('#ffffff'))
    if t > HUG + 0.6: tear_drops(ctx, sk, t - HUG - 0.6, rate=1.0)
    cache['her'] = sk
    # daughter
    dx = kf(t, [(11.2, 1640), (OUT, DAU_X)])
    dd = dict(x=dx, ground=FLOOR, u=UD, f=-1, pose=dict(STAND), coat=DAUC, skirt=False, buttons=(0, 0), hair=('pony', hexc('#3a2418')), mouth='smile', brow='up')
    if t < OUT: dd['pose'] = dict(walk_pose(t * 3.2, amp=0.35)); dd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * UD, sk['sh'][1] + 0.7 * UD))
    else:
        dd['mouth'] = 'o' if t < HUG else 'smile'
        if t > HUG + 0.5: dd['fa_t'] = (lambda sk: (sk['head'][0] - 0.35 * UD, sk['head'][1] + 0.15 * UD))   # wipes a tear
        else: dd['fa_t'] = (lambda sk: (sk['head'][0] - 0.3 * UD, sk['head'][1] + 0.5 * UD))
        # hospital bag in the other hand
    dd = alive(dd, t, 3.0)
    dsk = draw_figure(ctx, dd)
    h = dsk['hand_b']; rrect(ctx, h[0] - 22, h[1], 44, 40, 8, hexc('#e8d29a'))
    if t > HUG + 0.8: tear_drops(ctx, dsk, t - HUG - 0.8, rate=1.4)

# ---------------------------------------------------------------- camera
CAM = [(0, 1.6, 240, 1165), (B2 - 0.01, 1.62, 250, 1165), (B2, 1.6, 360, 1165), (B3 - 0.01, 1.62, 370, 1165), (B3, 1.6, 600, 1165),
       (B4 - 0.01, 1.62, 610, 1165), (B4, 1.6, 640, 1165), (SEE + 0.6, 1.72, 660, 1160), (PUSH, 1.6, 680, 1165), (LETGO, 1.5, 770, 1160),
       (OUT, 1.3, 1000, 1125), (HUG, 1.38, 1110, 1135), (23.4, 1.38, 1110, 1135), (26.0, 1.3, 1090, 1110), (30, 1.28, 1090, 1108)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1080)
    ctx.set_source_rgb(0.05, 0.04, 0.04); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1080); ctx.scale(z, z); ctx.translate(-cx, -cy)
    outside(ctx, t)
    room(ctx, t)
    # walker
    wa = walker_x(t)
    if t >= B2 and t < B3: walker(ctx, wa, UH, 1.0, -1)
    elif t >= LETGO: walker(ctx, wa, UH, 1.0, 1, glowk=sstep(OUT, OUT + 1.0, t) * (1 - sstep(HUG, HUG + 1, t)) + sstep(23.5, 25, t))
    draw_family(ctx, t, cache)
    if t < LETGO and not (B2 <= t < B3):
        sk = draw_him(ctx, t, cache)
        x, f, mode = him_state(t)
        walker(ctx, walker_x(t), UH, 1.0, f)
        # redraw the front arm over the walker
        line(ctx, [sk['sh'], sk['hand_f']], 0.0, BODY, 0.0)
    else:
        draw_him(ctx, t, cache)
    # lonely blue tint in the house before day 41, warm after
    lonely = (1 - sstep(SEE, SEE + 1.5, t))
    nightk = 1.0 if B3 <= t < B4 else 0.0
    ctx.save(); ctx.new_path(); ctx.rectangle(-400, 600, HOUSE_END + 400, 1400); ctx.clip()
    rect(ctx, -400, 600, HOUSE_END + 400, 1400, hexc('#1a2a55'), 0.16 * lonely + 0.38 * nightk)
    ctx.restore()
    if nightk: warmglow(ctx, 380, FLOOR - 330, 260, 0.25)
    warmglow(ctx, HUG_X + 30, FLOOR - 200, 420, 0.22 * sstep(HUG - 0.4, HUG + 1.0, t))
    if t > HUG + 0.3:
        for k in range(7):
            ph = ((t - HUG) * 0.3 + k / 7) % 1
            hx = HUG_X + 30 + 60 * math.sin(k * 2.1 + ph * 3)
            heart(ctx, hx, FLOOR - 220 - ph * 260, 13 + 4 * (k % 2), hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(HUG + 0.3, HUG + 1.0, t))
    ctx.restore()
    # speech
    bubbles = []
    if 0.9 < t < B2 - 0.1 and 'him' in cache:
        bubbles.append((cache['him']['head'], ["Morning, love."], sstep(0.9, 1.1, t) * (1 - sstep(B2 - 0.3, B2 - 0.1, t)), False))
    if B3 + 0.4 < t < B4 - 0.1 and 'him' in cache:
        bubbles.append((cache['him']['head'], ["Goodnight, love."], sstep(B3 + 0.4, B3 + 0.6, t) * (1 - sstep(B4 - 0.3, B4 - 0.1, t)), False))
    if SEE + 0.3 < t < PUSH + 0.6 and 'him' in cache:
        bubbles.append((cache['him']['head'], ["She's home!"], sstep(SEE + 0.3, SEE + 0.5, t) * (1 - sstep(PUSH + 0.4, PUSH + 0.6, t)), False))
    if OUT + 1.0 < t < HUG + 0.3 and 'her' in cache:
        bubbles.append((cache['her']['head'], ["You're WALKING!"], sstep(OUT + 1.0, OUT + 1.2, t) * (1 - sstep(HUG + 0.1, HUG + 0.3, t)), False))
    if HUG + 1.3 < t < 23.4 and 'him' in cache:
        bubbles.append((cache['him']['head'], ["I forgot", "I couldn't."], sstep(HUG + 1.3, HUG + 1.5, t) * (1 - sstep(23.2, 23.4, t)), False))
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    # dip between montage beats
    for bt in (B2, B3, B4):
        dk = 1 - min(1, abs(t - bt) / 0.18)
        if dk > 0: rect(ctx, 0, 0, FW, FH, hexc('#000000'), 0.55 * dk)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.03, 0.02, 0.03, 0.94); gr.add_color_stop_rgba(0.78, 0.03, 0.02, 0.03, 0.8); gr.add_color_stop_rgba(1, 0.03, 0.02, 0.03, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    captions(ctx, t, "SHE WAS GONE 41 DAYS.", "HE STILL SAID GOOD MORNING.", 0.0, 1.0, B2 - 0.5)
    captions(ctx, t, "TWO CUPS OF TEA, EVERY DAY.", "HERS ALWAYS WENT COLD.", B2 + 0.2, B2 + 1.2, B4 - 0.6)
    a3 = sstep(B4 + 0.2, B4 + 0.6, t) * (1 - sstep(PUSH, PUSH + 0.4, t))
    atext(ctx, "THEN, ON DAY 41...", FW / 2, 380, 70, hexc('#ff9a7a'), a3)
    captions(ctx, t, "HE HADN'T WALKED ALONE", "IN THREE YEARS.", PUSH + 0.3, PUSH + 1.1, OUT - 0.4)
    captions(ctx, t, "HE FORGOT THE WALKER.", "HE NEVER FORGOT HER.", OUT + 0.2, OUT + 1.4, 23.4)
    if t > 24.0:
        thesis(ctx, t, 24.1, "HIS LEGS FORGOT HOW.", "LOVE STILL KNEW", "THE WAY TO HER.", "Tag the one you'd walk to.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
