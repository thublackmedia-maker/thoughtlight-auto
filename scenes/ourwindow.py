from kit import *

# LIGHTS IN OUR WINDOW – every window on the street glows at Christmas except one: a boy who has moved
# house after house and keeps his suitcase packed (one sticker per address). A new family, a box of
# lights; they let him plug them in. He asks "Can we do this next year too?" – they already bought next
# year's box, with his name on it. The last sticker on his suitcase: HOME. His window glows with the street.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'wl', 15.0)

BOYC = hexc('#e9a23b'); BOY_H = hexc('#3a2418')
DADC = hexc('#3d7cc4'); DAD_H = hexc('#2a1a10')
MOMC = hexc('#c8607a'); MOM_H = hexc('#5a3020')
SY = 1250

HOOK_END = 5.0
MONT = [(5.0, '2023', '#5a6378', 2), (6.8, '2024', '#6b5a70', 3), (8.6, '2025', '#4f6a6a', 4)]
MSEG = 1.8
NEW = 10.4          # December 2026, the new house
WALK = 12.8         # boy walks to the outlet
PLUG = 15.6         # lights on
ASK = 17.0          # "Can we do this next year too?"
BOX = 19.6          # mom kneels with next year's box
HUG = 22.2
STICK = 23.3        # HOME sticker
OUT = 25.0          # exterior, his window glows
THESIS = 25.3

FL = 1450
WX0, WX1, WY0, WY1 = 330, 750, 1010, 1300      # living-room window
LAD_X = 470; LAD_H = 190
OUTLET = (262, 1405)
BOXP = (408, FL - 26)          # next year's box, held between them (bottom centre)
SUIT_X = 880

BULBS = ['#ff4d4d', '#ffd23f', '#3ddc84', '#4da6ff', '#ff8ad8']

def fig(x, u, f, coat, hair, ground=FL, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0),
             hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def boy(x, f, **kw): return fig(x, 36, f, BOYC, ('short', BOY_H), headr=1.15, **kw)
def dad(x, f, **kw): return fig(x, 56, f, DADC, ('short', DAD_H), **kw)
def mom(x, f, **kw): return fig(x, 54, f, MOMC, ('bun', MOM_H), skirt=True, skirt_len=0.2, **kw)

KNEEL = dict(lean=0.3, head=0.1, bl=(-0.05, 1.55), fl=(1.35, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))
SIT = dict(lean=0.05, head=0.3, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))

# ------------------------------------------------------------------ props
def snow(ctx, t, x0, x1, y0, y1, n=60, seed=1, a=0.85):
    rnd = random.Random(seed)
    for i in range(n):
        sx = rnd.uniform(x0, x1); sp = rnd.uniform(30, 70); ph = rnd.uniform(0, 1)
        y = y0 + ((ph * (y1 - y0) + t * sp) % (y1 - y0))
        x = sx + 12 * math.sin(t * 1.3 + i)
        circle(ctx, x, y, rnd.uniform(2, 4.5), hexc('#ffffff'), a * rnd.uniform(0.5, 1))

def strand(ctx, pts, t, grow=1.0, lit=0.0, r=7, spacing=34, seed=0, a=1.0):
    """a wire along a polyline with bulbs; grow = fraction drawn, lit = bulbs glowing"""
    segs = list(zip(pts, pts[1:])); L_ = sum(math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in segs)
    goal = L_ * clamp(grow); acc = 0.0; drawn = [pts[0]]; bulbs = []
    nxt = spacing * 0.5
    for (p, q) in segs:
        sl = math.hypot(q[0] - p[0], q[1] - p[1])
        if acc >= goal: break
        use = min(sl, goal - acc)
        while nxt <= acc + use:
            s = (nxt - acc) / sl; bulbs.append((lerp(p[0], q[0], s), lerp(p[1], q[1], s))); nxt += spacing
        e = (lerp(p[0], q[0], use / sl), lerp(p[1], q[1], use / sl)); drawn.append(e); acc += use
    line(ctx, drawn, 2.5, hexc('#1f3a22'), a)
    for i, (bx, by) in enumerate(bulbs):
        col = hexc(BULBS[(i + seed) % len(BULBS)])
        tw = 0.8 + 0.2 * math.sin(t * 3 + i * 1.7)
        if lit > 0: glow(ctx, bx, by + r * 0.6, r * 4.2, col, 0.55 * lit * tw * a)
        dim = mixc(col, hexc('#2a2a33'), 0.7 * (1 - lit))
        ctx.new_path(); ctx.save(); ctx.translate(bx, by + r * 0.7); ctx.scale(0.75, 1.1); ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); setc(ctx, dim, a); ctx.fill()
        rect(ctx, bx - 3, by - 3, 6, 5, hexc('#2b4a2e'), a)
        if lit > 0: circle(ctx, bx - 2, by + r * 0.4, r * 0.3, hexc('#ffffff'), 0.7 * lit * a)
    return drawn[-1]

def suitcase(ctx, x, y, s, n, home=0.0, t=0.0, a=1.0):
    """suitcase (bottom centre x,y) with n address stickers; home = HOME sticker pop"""
    w, h = 120 * s, 86 * s
    rrect(ctx, x - w / 2, y - h, w, h, 12 * s, hexc('#7a3b2e'), a)
    rect(ctx, x - w / 2, y - h * 0.55, w, 5 * s, hexc('#5a2a20'), a)
    ctx.new_path(); ctx.arc(x, y - h, 18 * s, math.pi, 2 * math.pi); ctx.set_line_width(6 * s); setc(ctx, hexc('#3a1a14'), a); ctx.stroke()
    for (cx_, cy_) in ((x - w / 2 + 14 * s, y), (x + w / 2 - 14 * s, y)): circle(ctx, cx_, cy_ - 2 * s, 6 * s, hexc('#1a1a1a'), a)
    spots = [(-0.3, 0.3, -0.2), (0.22, 0.25, 0.15), (-0.05, 0.72, 0.1), (0.3, 0.7, -0.12), (-0.33, 0.72, 0.18)]
    cols = ['#9fd3ff', '#ffe08a', '#b9f2c0', '#ffb3c7', '#d7c4ff']
    for i in range(min(n, len(spots))):
        dx, dy, rot = spots[i]
        ctx.save(); ctx.translate(x + dx * w, y - h + dy * h); ctx.rotate(rot)
        rrect(ctx, -17 * s, -12 * s, 34 * s, 24 * s, 5 * s, hexc(cols[i]), a)
        # tiny house icon + number
        ctx.new_path(); ctx.move_to(-11 * s, -1 * s); ctx.line_to(-5 * s, -7 * s); ctx.line_to(1 * s, -1 * s); ctx.close_path(); setc(ctx, hexc('#3a3a4a'), a); ctx.fill()
        rect(ctx, -9 * s, -1 * s, 8 * s, 7 * s, hexc('#3a3a4a'), a)
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(15 * s)
        ctx.move_to(4 * s, 7 * s); ctx.text_path('#%d' % (i + 1)); setc(ctx, hexc('#3a3a4a'), a); ctx.fill()
        ctx.restore()
    if home > 0:
        q = eout(clamp(home)); sc = s * (0.4 + 0.6 * q) * (1 + 0.25 * math.sin(math.pi * clamp(home * 1.4)))
        cx_, cy_ = x + 0.02 * w, y - h * 0.5
        glow(ctx, cx_, cy_, 90 * s, hexc('#ffd27a'), 0.6 * q * a)
        heart(ctx, cx_, cy_ + 4 * s, 52 * sc, hexc('#ffcc4d'), a * q)
        ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(24 * sc)
        ex = ctx.text_extents('HOME'); ctx.move_to(cx_ - ex[2] / 2 - ex[0], cy_ - 2 * sc); ctx.text_path('HOME'); setc(ctx, hexc('#7a3b2e'), a * q); ctx.fill()

def box(ctx, x, y, w, h, title, sub, a=1.0, col='#c0392b'):
    rrect(ctx, x - w / 2, y - h, w, h, 8, hexc(col), a)
    rect(ctx, x - w / 2, y - h, w, h * 0.22, mixc(hexc(col), hexc('#000000'), 0.2), a)
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(h * 0.3); ex = ctx.text_extents(title); ctx.move_to(x - ex[2] / 2 - ex[0], y - h * 0.38); ctx.text_path(title); setc(ctx, hexc('#ffffff'), a); ctx.fill()
    if sub:
        ctx.set_font_size(h * 0.2); ex = ctx.text_extents(sub); ctx.move_to(x - ex[2] / 2 - ex[0], y - h * 0.1); ctx.text_path(sub); setc(ctx, hexc('#ffe08a'), a); ctx.fill()

def ladder(ctx, x, a=1.0):
    c = hexc('#b9874f'); d = hexc('#8a5a32')
    line(ctx, [(x - 46, FL), (x - 18, FL - LAD_H - 10)], 8, d, a); line(ctx, [(x + 46, FL), (x + 18, FL - LAD_H - 10)], 8, c, a)
    for k in range(3):
        y = FL - (k + 1) * LAD_H / 3; hw = 44 - (k + 1) * 9
        line(ctx, [(x - hw, y), (x + hw, y)], 7, c, a)
    rrect(ctx, x - 30, FL - LAD_H - 12, 60, 12, 4, c, a)

def small_tree(ctx, x, t, lit=0.0):
    rect(ctx, x - 10, FL - 40, 20, 40, hexc('#6a4a2a'))
    rrect(ctx, x - 36, FL - 36, 72, 36, 6, hexc('#a33b2e'))
    for k, (w, y) in enumerate([(120, FL - 40), (96, FL - 110), (70, FL - 172)]):
        ctx.new_path(); ctx.move_to(x - w / 2, y); ctx.line_to(x, y - 110); ctx.line_to(x + w / 2, y); ctx.close_path(); setc(ctx, hexc('#2e6b45')); ctx.fill()
    if lit > 0:
        rnd = random.Random(7)
        for i in range(16):
            yy = rnd.uniform(FL - 250, FL - 50); half = (yy - (FL - 282)) * 0.27
            xx = x + rnd.uniform(-half, half); col = hexc(BULBS[i % 5])
            glow(ctx, xx, yy, 18, col, 0.5 * lit); circle(ctx, xx, yy, 4.5, col, lit)
        star(ctx, x, FL - 286, 20, hexc('#ffd23f'), lit); glow(ctx, x, FL - 286, 60, hexc('#ffd23f'), 0.5 * lit)
    else:
        star(ctx, x, FL - 286, 16, hexc('#8a8060'))

# ------------------------------------------------------------------ street (hook + ending)
STREET_FL = 1520
HIS_WIN = (440, 640, 930, 1150)

def street(ctx, t, his_lit=0.0, inside=None):
    vgrad(ctx, -400, STREET_FL, hexc('#070a1c'), hexc('#1a2350'), -600, 1700)
    rnd = random.Random(2)
    for i in range(40): circle(ctx, rnd.uniform(-400, 1500), rnd.uniform(-300, 700), rnd.uniform(1, 2.4), hexc('#ffffff'), rnd.uniform(0.3, 0.8))
    circle(ctx, 150, 640, 40, hexc('#f4f0dc')); glow(ctx, 150, 640, 150, hexc('#f4f0dc'), 0.25)
    houses = [(-320, 30, '#2c3a5c', 860), (30, 330, '#3a4566', 850), (330, 750, '#6a3434', 790), (750, 1060, '#2f5048', 850), (1060, 1400, '#3a3352', 870)]
    for hi, (x0, x1, col, top) in enumerate(houses):
        rect(ctx, x0, top, x1 - x0, STREET_FL - top, hexc(col))
        ctx.new_path(); ctx.move_to(x0 - 20, top); ctx.line_to((x0 + x1) / 2, top - 120); ctx.line_to(x1 + 20, top); ctx.close_path(); setc(ctx, mixc(hexc(col), hexc('#000000'), 0.35)); ctx.fill()
        ctx.new_path(); ctx.move_to(x0 - 20, top); ctx.line_to((x0 + x1) / 2, top - 120); ctx.line_to(x1 + 20, top); ctx.set_line_width(12); setc(ctx, hexc('#f4f6ff'), 0.85); ctx.stroke()   # snow on roof
        wins = [] if hi == 2 else [(x0 + 50, x0 + (x1 - x0) / 2 - 25, top + 110, top + 290), (x0 + (x1 - x0) / 2 + 25, x1 - 50, top + 110, top + 290),
                                    (x0 + 50, x0 + (x1 - x0) / 2 - 25, top + 360, top + 540), (x0 + (x1 - x0) / 2 + 25, x1 - 50, top + 360, top + 540)]
        for wi, (a0, a1, b0, b1) in enumerate(wins):
            if b1 > STREET_FL - 60: continue
            rect(ctx, a0, b0, a1 - a0, b1 - b0, hexc('#ffcf7a')); glow(ctx, (a0 + a1) / 2, (b0 + b1) / 2, 160, hexc('#ffb347'), 0.35)
            rect(ctx, (a0 + a1) / 2 - 3, b0, 6, b1 - b0, hexc('#5a3a22')); rect(ctx, a0, (b0 + b1) / 2 - 3, a1 - a0, 6, hexc('#5a3a22'))
            strand(ctx, [(a0 - 8, b1 + 6), (a0 - 8, b0 - 8), (a1 + 8, b0 - 8), (a1 + 8, b1 + 6)], t, lit=1.0, r=6, spacing=30, seed=hi + wi)
    # the middle house: one window downstairs (lit, other family), his window upstairs
    rect(ctx, 380, 1250, 150, 200, hexc('#ffcf7a')); strand(ctx, [(372, 1456), (372, 1242), (538, 1242), (538, 1456)], t, lit=1.0, r=6, spacing=30, seed=3)
    rrect(ctx, 600, 1260, 100, 260, 6, hexc('#3a2418')); circle(ctx, 682, 1395, 6, hexc('#d9a441'))
    wreath = (650, 1320); ctx.new_path(); ctx.arc(*wreath, 26, 0, 6.3); ctx.set_line_width(12); setc(ctx, hexc('#2e6b45')); ctx.stroke(); circle(ctx, 650, 1300, 6, hexc('#ff4d4d'))
    a0, a1, b0, b1 = HIS_WIN
    rect(ctx, a0, b0, a1 - a0, b1 - b0, mixc(hexc("#26336a"), hexc("#ffcf7a"), his_lit))
    if his_lit > 0: glow(ctx, (a0 + a1) / 2, (b0 + b1) / 2, 240, hexc('#ffb347'), 0.45 * his_lit)
    if inside: inside(ctx, a0, a1, b0, b1)
    rect(ctx, (a0 + a1) / 2 - 4, b0, 8, b1 - b0, hexc('#3a2418')); rect(ctx, a0, (b0 + b1) / 2 - 4, a1 - a0, 8, hexc('#3a2418'))
    rect(ctx, a0 - 14, b1, a1 - a0 + 28, 14, hexc('#e8ecf8'))
    if his_lit > 0: strand(ctx, [(a0 - 10, b1 + 4), (a0 - 10, b0 - 10), (a1 + 10, b0 - 10), (a1 + 10, b1 + 4)], t, lit=his_lit, r=7, spacing=32)
    # sidewalk + lamp
    rect(ctx, -600, STREET_FL, 2400, 900, hexc('#dfe6f5')); rect(ctx, -600, STREET_FL, 2400, 10, hexc('#ffffff'))
    line(ctx, [(170, STREET_FL), (170, 1150)], 10, hexc('#1a1d2a')); circle(ctx, 170, 1140, 20, hexc('#fff0c0')); glow(ctx, 170, 1150, 150, hexc('#fff0c0'), 0.3)
    snow(ctx, t, -300, 1400, 300, STREET_FL, n=90, seed=5)

def his_room_dark(ctx, a0, a1, b0, b1):
    # silhouette: a small boy at the dark window, a suitcase beside him
    cx = a0 + (a1 - a0) * 0.38; cy = b1
    rrect(ctx, cx - 22, cy - 78, 44, 80, 16, hexc('#05070f')); circle(ctx, cx, cy - 100, 26, hexc('#05070f'))
    rrect(ctx, a0 + (a1 - a0) * 0.64, cy - 60, 56, 60, 8, hexc('#05070f'))

def his_room_lit(ctx, a0, a1, b0, b1):
    cx = (a0 + a1) / 2; cy = b1
    for (dx, r, h) in ((-58, 28, 120), (0, 21, 84), (58, 28, 116)):
        rrect(ctx, cx + dx - r * 0.85, cy - h + r, r * 1.7, h, r * 0.6, hexc('#3a2418'), 0.85); circle(ctx, cx + dx, cy - h, r, hexc('#3a2418'), 0.85)
    heart(ctx, cx, cy - 160, 22, hexc('#ff6b8b'), 0.9)

# ------------------------------------------------------------------ montage rooms
def scene_mont(ctx, t, i, cache):
    t0, year, wall, n = MONT[i]; k = t - t0
    vgrad(ctx, -300, FL, hexc(wall), mixc(hexc(wall), hexc('#000000'), 0.35), -600, 1700)
    rect(ctx, -600, FL, 2400, 900, mixc(hexc(wall), hexc('#2a1a10'), 0.6))
    # dark window, snow outside, someone else's lights far away
    a0, a1, b0, b1 = 270, 560, 1000, 1290
    rect(ctx, a0, b0, a1 - a0, b1 - b0, hexc('#0b1230'))
    ctx.save(); ctx.new_path(); ctx.rectangle(a0, b0, a1 - a0, b1 - b0); ctx.clip()
    for (x_, y_) in ((330, 1210), (470, 1180)):
        rect(ctx, x_ - 30, y_, 60, 40, hexc('#ffcf7a'), 0.6); glow(ctx, x_, y_ + 20, 60, hexc('#ffb347'), 0.3)
    snow(ctx, t, a0, a1, b0, b1, n=16, seed=i + 3)
    ctx.restore()
    rect(ctx, (a0 + a1) / 2 - 4, b0, 8, b1 - b0, hexc('#d8d2c4')); rect(ctx, a0, (b0 + b1) / 2 - 4, a1 - a0, 8, hexc('#d8d2c4'))
    ctx.new_path(); ctx.rectangle(a0, b0, a1 - a0, b1 - b0); ctx.set_line_width(12); setc(ctx, hexc('#d8d2c4')); ctx.stroke()
    # moving boxes stacked by the wall
    for (bx0, by0, bw, bh) in ((330, FL - 120, 170, 120),):
        rect(ctx, bx0, by0, bw, bh, hexc('#b88a55')); rect(ctx, bx0, by0, bw, 10, hexc('#9a6f40')); rect(ctx, bx0 + bw / 2 - 12, by0, 24, bh, hexc('#d9c08a'), 0.6)
    label(ctx, "MOVING", 415, FL - 50, 26, '#3a2418', 1.0, bg='#e8d4a8')
    # bed
    rrect(ctx, 600, FL - 120, 320, 70, 10, hexc('#c9d3e6')); rect(ctx, 600, FL - 60, 320, 60, hexc('#6a4a2a')); rect(ctx, 900, FL - 200, 22, 200, hexc('#6a4a2a'))
    # boy sits on the bed edge, head down, next to the packed suitcase
    b = boy(660, -1, pose=dict(SIT, head=0.35), hip=(668, FL - 128), mouth='flat', brow='sad')
    cache['boy'] = draw_figure(ctx, alive(b, t, 0.4 + i))
    pop = sstep(0.35, 0.6, k)
    suitcase(ctx, 760, FL, 0.95, n - 1 + (1 if pop > 0.5 else 0))
    if 0.45 < k < 1.2: sparkle_ring(ctx, 760 + [-0.3, 0.22, -0.05, 0.3][min(n - 1, 3)] * 114, FL - 82 + [0.3, 0.25, 0.72, 0.7][min(n - 1, 3)] * 82, (k - 0.45) / 0.75)

def sparkle_ring(ctx, x, y, q, r=60, n=8):
    if not (0 <= q < 1): return
    for j in range(n):
        ang = j / n * 6.283 + 0.3
        star(ctx, x + math.cos(ang) * r * eout(q), y + math.sin(ang) * r * eout(q), 9 * (1 - q), hexc('#fff3c4'), 1 - q)

# ------------------------------------------------------------------ the new house
def living_room(ctx, t, lit):
    warm = lit
    vgrad(ctx, -300, FL, mixc(hexc('#3a3550'), hexc('#7a4a3a'), warm), mixc(hexc('#24223a'), hexc('#4a2e2a'), warm), -600, 1700)
    for k in range(-8, 20): rect(ctx, k * 80, -300, 3, FL + 300, hexc('#000000'), 0.06)      # wallpaper lines
    rect(ctx, -600, FL, 2400, 900, mixc(hexc('#3a2a20'), hexc('#5a3a26'), warm))
    for k in range(-8, 22): rect(ctx, k * 90, FL, 3, 900, hexc('#000000'), 0.15)
    rect(ctx, -600, FL - 14, 2400, 14, hexc('#2a1a10'))
    # window with the street outside
    rect(ctx, WX0, WY0, WX1 - WX0, WY1 - WY0, hexc('#0d1433'))
    ctx.save(); ctx.new_path(); ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); ctx.clip()
    for (x_, y_, w_) in ((380, 1180, 70), (520, 1150, 60), (660, 1190, 70)):
        rect(ctx, x_ - w_ / 2, y_, w_, 46, hexc('#ffcf7a'), 0.7); glow(ctx, x_, y_ + 20, 70, hexc('#ffb347'), 0.35)
    rect(ctx, WX0, 1260, WX1 - WX0, 40, hexc('#dfe6f5'), 0.8)
    snow(ctx, t, WX0, WX1, WY0, WY1, n=22, seed=9)
    ctx.restore()
    rect(ctx, (WX0 + WX1) / 2 - 5, WY0, 10, WY1 - WY0, hexc('#e8e0cf')); rect(ctx, WX0, (WY0 + WY1) / 2 - 5, WX1 - WX0, 10, hexc('#e8e0cf'))
    ctx.new_path(); ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); ctx.set_line_width(16); setc(ctx, hexc('#e8e0cf')); ctx.stroke()
    rect(ctx, WX0 - 24, WY1 + 4, WX1 - WX0 + 48, 16, hexc('#e8e0cf'))
    # outlet
    rrect(ctx, OUTLET[0] - 14, OUTLET[1] - 20, 28, 40, 4, hexc('#efe8da')); circle(ctx, OUTLET[0] - 4, OUTLET[1] - 4, 2.5, hexc('#333333')); circle(ctx, OUTLET[0] + 4, OUTLET[1] - 4, 2.5, hexc('#333333'))
    # door on the right
    rect(ctx, 960, 1060, 150, FL - 1060, hexc('#5a3a22')); rect(ctx, 972, 1074, 126, FL - 1074, hexc('#6e4a2c')); circle(ctx, 984, 1270, 7, hexc('#d9a441'))
    # a framed photo spot on the wall (empty frame for now) + coat hooks
    for hx in (840, 900): circle(ctx, hx, 1100, 6, hexc('#2a1a10'))
    if warm > 0: warmglow(ctx, (WX0 + WX1) / 2, (WY0 + WY1) / 2, 900, 0.18 * warm)

def strand_pts():
    return [OUTLET, (WX0 - 14, WY1 + 2), (WX0 - 14, WY0 - 16), (WX1 + 14, WY0 - 16), (WX1 + 14, WY1 + 2)]

def scene_new(ctx, t, cache):
    lit = sstep(PLUG, PLUG + 0.25, t)
    living_room(ctx, t, lit)
    small_tree(ctx, 140, t, lit)
    grow = kf(t, [(NEW, 0.22), (WALK, 0.3), (PLUG - 0.6, 1.0)])
    ladder(ctx, LAD_X)
    # the strand (wire + bulbs) along the window frame, plug end hanging to the outlet
    pts = strand_pts()
    if t < PLUG - 0.15:   # plug end lies on the floor before he picks it up
        bx = kf(t, [(WALK + 1.6, 330), (PLUG - 0.5, OUTLET[0] + 30)])
        pts = [(bx, FL - 8)] + pts[1:]
    strand(ctx, pts, t, grow=1.0 if t >= PLUG - 0.6 else grow, lit=lit, r=8, spacing=36)
    # suitcase by the door
    suitcase(ctx, SUIT_X, FL, 1.15, 5, home=clamp((t - STICK) / 0.6) if t > STICK else 0.0, t=t)
    if STICK < t < STICK + 1.0: sparkle_ring(ctx, SUIT_X, FL - 45, (t - STICK) / 1.0, r=95, n=10)
    # --- dad
    if t < ASK:
        d = dad(LAD_X, 1, ground=FL - LAD_H - 12, pose=dict(STAND, head=-0.3), mouth='smile', brow='flat')
        w = math.sin(t * 4)
        if t < PLUG:
            d['fa_t'] = (LAD_X + 50 + 10 * w, WY0 - 14); d['ba_t'] = (LAD_X - 30 - 8 * w, WY0 - 14)
        else:
            d['f'] = -1; d['pose'] = dict(STAND, head=0.2); d['mouth'] = 'o'; d['brow'] = 'up'
            d['fa_t'] = (LAD_X - 30, WY0 - 14); d['ba_t'] = (LAD_X + 40, WY0 - 14)
    else:
        q = sstep(ASK, ASK + 0.6, t)
        dx = lerp(LAD_X, 590, sstep(ASK + 0.6, ASK + 1.6, t))
        d = dad(dx, -1, ground=lerp(FL - LAD_H - 12, FL, eio(q)), pose=dict(STAND, head=0.15), mouth='o' if t < BOX else 'smile', brow='up')
        if ASK + 0.6 < t < ASK + 1.6: d['pose'] = walk_pose(t * 5, amp=0.5)
        if t > HUG:
            hq = sstep(HUG, HUG + 0.6, t)
            d['x'] = lerp(590, 520, hq); d['pose'] = dict(STAND, lean=0.25 * hq, head=0.2)
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
            d['eyes_closed'] = HUG + 0.6 < t < HUG + 2.4
    dsk = draw_figure(ctx, alive(d, t, 1.3)); cache['dad'] = dsk
    # --- mom
    if t < BOX:
        m = mom(700, -1, pose=dict(STAND), mouth='smile', brow='up')
        if t < WALK:
            wv = math.sin(t * 6) * 0.25
            m['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.9 * sk['u'], sk['sh'][1] - (0.2 + 0.3 * wv) * sk['u']))
        elif t < PLUG:
            m['fa_t'] = (WX1 + 6, WY1 - 120); m['ba_t'] = (WX1 + 20, WY1 - 90)     # holds the strand on the side
        elif t < ASK + 0.8:
            m['fa_t'] = (lambda sk: (sk['head'][0] - 0.2 * sk['u'], sk['head'][1] + 0.55 * sk['u']))   # hand to her mouth
            m['mouth'] = 'o'
        else:
            m['fa_t'] = (lambda sk: (sk['head'][0] - 0.25 * sk['u'], sk['head'][1] + 0.4 * sk['u'])); m['brow'] = 'sad'
        if t > ASK + 1.0:
            m['ba_t'] = (lambda sk: (sk['hip'][0] + 0.4 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
    else:
        q = sstep(BOX, BOX + 0.9, t)
        mx = lerp(700, 480, q)
        m = mom(mx, -1, pose=walk_pose(t * 5, amp=0.5) if q < 1 else dict(KNEEL), mouth='smile', brow='up')
        if q >= 1:
            m['ground'] = FL
            if t < HUG:
                m['fa_t'] = (BOXP[0] - 50, BOXP[1] - 40); m['ba_t'] = (BOXP[0] + 46, BOXP[1] - 36)
            else:
                m['pose'] = dict(KNEEL, lean=0.42)
                m['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
                m['eyes_closed'] = HUG + 0.4 < t < HUG + 2.6
    msk = draw_figure(ctx, alive(m, t, 2.1)); cache['mom'] = msk
    if ASK + 1.2 < t < BOX + 0.4: tear_drops(ctx, msk, t - ASK - 1.2, rate=1.3)
    # the box in mom's hands
    if BOX + 0.9 <= t < HUG + 0.2:
        a_ = 1 - sstep(HUG - 0.1, HUG + 0.2, t)
        glow(ctx, BOXP[0], BOXP[1] - 36, 110, hexc('#ffd27a'), 0.3 * a_)
        box(ctx, BOXP[0], BOXP[1], 104, 72, "MILO'S", "NEXT YEAR", col='#2e6b45', a=a_)
    # --- boy
    if t < WALK:
        b = boy(SUIT_X - 70, -1, pose=dict(STAND, head=0.1), mouth='flat', brow='sad')
        b['fa_t'] = (SUIT_X - 98, FL - 102)        # hand on the suitcase handle
    elif t < PLUG - 0.9:
        bx = kf(t, [(WALK + 0.3, SUIT_X - 70), (PLUG - 1.2, 330)])
        walking = WALK + 0.3 < t < PLUG - 1.2
        b = boy(bx, -1, pose=walk_pose(t * 6, amp=0.6) if walking else dict(STAND), mouth='flat', brow='flat')
    elif t < PLUG + 0.5:
        b = boy(318, -1, pose=dict(KNEEL), mouth='flat', brow='up')
        b['fa_t'] = (kf(t, [(PLUG - 0.9, 300), (PLUG - 0.15, OUTLET[0] + 16)]), kf(t, [(PLUG - 0.9, FL - 12), (PLUG - 0.15, OUTLET[1])]))
    else:
        k = t - PLUG
        hop = abs(math.sin(k * 6)) * 12 if k < 1.2 else 0
        b = boy(330, 1, pose=dict(STAND, head=-0.3 if t < BOX else 0.05), ground=FL - hop, mouth='o' if t < ASK else 'smile', brow='up')
        if ASK <= t < BOX: b['mouth'] = 'o' if int(t * 6) % 2 else 'smile'
        if t >= BOX + 0.9:
            b['pose'] = dict(STAND, head=0.1)
            if t < HUG: b['fa_t'] = (BOXP[0] - 46, BOXP[1] - 62) if t > BOX + 1.6 else (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
            else:
                b['pose'] = dict(STAND, lean=0.2); b['eyes_closed'] = HUG + 0.4 < t < HUG + 2.6
                b['x'] = lerp(330, 392, sstep(HUG, HUG + 0.5, t))
                b['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
    if PLUG + 0.5 < t < BOX and lit > 0:     # the light on his face
        b['headc'] = mixc(hexc('#3d86f0'), hexc('#ffc46b'), 0.25)
    bsk = draw_figure(ctx, alive(b, t, 0.7)); cache['boy'] = bsk
    if t < PLUG - 0.15 and t > WALK + 1.6 and t > PLUG - 0.9:
        pass
    if PLUG - 0.9 <= t < PLUG - 0.15:      # plug in his hand
        h = bsk['hand_f']; rrect(ctx, h[0] - 10, h[1] - 6, 18, 12, 3, hexc('#f0f0f0'))
    if PLUG <= t < PLUG + 1.0: sparkle_ring(ctx, (WX0 + WX1) / 2, (WY0 + WY1) / 2, (t - PLUG) / 1.0, r=260, n=14)
    if t > HUG + 0.6:
        for j in range(6):
            ph = ((t - HUG) * 0.35 + j / 6) % 1
            heart(ctx, 400 + 40 * math.sin(j * 1.9 + ph * 3), 1240 - ph * 220, 15, hexc('#ff6b8b'), (1 - ph) * 0.9)

# ------------------------------------------------------------------ camera + text
NEW_CAM = [(NEW, 1.4, 600, 1236), (WALK, 1.45, 600, 1238), (PLUG - 1.0, 1.6, 470, 1250), (PLUG + 0.3, 1.5, 500, 1245),
           (ASK, 1.7, 440, 1256), (BOX, 1.72, 440, 1258), (HUG - 0.2, 1.8, 430, 1270), (HUG + 0.8, 1.6, 520, 1262), (STICK + 0.1, 1.4, 630, 1248), (OUT, 1.38, 630, 1246)]
OUT_CAM = [(OUT, 1.7, 540, 1040), (OUT + 1.0, 1.55, 540, 1050), (TOTAL, 1.12, 540, 1075)]
HOOK_CAM = [(0, 1.0, 560, 1180), (HOOK_END, 1.6, 540, 1045)]

def keycam(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t <= t1:
            q = eio((t - t0) / (t1 - t0)); return tuple(lerp(x, y, q) for x, y in zip(a, b))
    return keys[-1][1:]

def cam(t):
    if t < HOOK_END: return keycam(HOOK_CAM, t)
    if t < NEW:
        for (t0, *_r) in MONT:
            if t0 <= t < t0 + MSEG: return keycam([(t0, 1.6, 600, 1262), (t0 + MSEG, 1.68, 610, 1264)], t)
    if t < OUT: return keycam(NEW_CAM, t)
    return keycam(OUT_CAM, t)

def texts(ctx, t, cache, M, z):
    def bub(key, lines, t0, t1, thought=False, fs=42, dx=0):
        if key in cache and cache[key] and t0 < t < t1:
            X, Y = M(*cache[key]['head']); hr = cache[key]['hr'] * z
            bubble(ctx, X + dx, Y - hr - 24, lines, sstep(t0, t0 + 0.15, t) * (1 - sstep(t1 - 0.2, t1, t)), fs=fs, thought=thought)
    if NEW <= t < OUT:
        bub('mom', ["Want to help?"], NEW + 0.9, WALK + 0.3)
        bub('boy', ["Can we do this", "next year too?"], ASK + 0.1, BOX - 0.1, fs=40, dx=40)
        bub('mom', ["We already", "bought the box."], BOX + 1.0, HUG - 0.05, fs=40)
    BH = 640 + 110 * sstep(THESIS, THESIS + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.05, 0.68); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    if t < HOOK_END:
        label(ctx, "CHRISTMAS EVE", FW / 2, 222, 42, '#fff3d0', sstep(0.05, 0.3, t) * (1 - sstep(HOOK_END - 0.3, HOOK_END, t)), bg='#6a1f2a')
        captions(ctx, t, "EVERY WINDOW ON THE STREET GLOWED...", "...EXCEPT HIS.", 0.1, 1.5, HOOK_END - 0.45)
    elif t < NEW:
        for (t0, year, *_r) in MONT:
            if t0 <= t < t0 + MSEG: label(ctx, year, FW / 2, 222, 44, '#fff3d0', sstep(t0, t0 + 0.15, t) * (1 - sstep(t0 + MSEG - 0.15, t0 + MSEG, t)), bg='#2a3a5a')
        captions(ctx, t, "NEW HOUSE. NEW SCHOOL.", "THE SUITCASE STAYED PACKED.", MONT[0][0] + 0.1, MONT[0][0] + 1.0, NEW - 0.45)
    elif t < OUT:
        label(ctx, "DECEMBER 2026", FW / 2, 222, 42, '#fff3d0', sstep(NEW, NEW + 0.25, t) * (1 - sstep(WALK - 0.3, WALK, t)), bg='#6a1f2a')
        captions(ctx, t, "ONE MORE NEW HOUSE.", "HE DIDN'T UNPACK.", NEW + 0.1, NEW + 0.9, WALK - 0.2)
        captions(ctx, t, "THEY LET HIM", "PLUG THEM IN.", WALK + 0.2, WALK + 1.0, PLUG + 1.0)
        captions(ctx, t, "HE ASKED", "ONE QUESTION.", PLUG + 1.4, PLUG + 1.4, BOX - 0.4)
        captions(ctx, t, "THEY HAD ALREADY PLANNED", "NEXT CHRISTMAS. WITH HIM.", BOX + 0.3, BOX + 1.1, STICK - 0.3)
        captions(ctx, t, "THE LAST STICKER", "ON HIS SUITCASE.", STICK, STICK + 0.4, OUT - 0.2)
    else:
        if t > THESIS - 0.1:
            thesis(ctx, t, THESIS, "HOME ISN'T A HOUSE.", "IT'S WHO PLANS", "NEXT YEAR WITH YOU.", "Tag someone who made you feel at home.")

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < HOOK_END: street(ctx, t, 0.0, his_room_dark)
    elif t < NEW:
        for i, (t0, *_r) in enumerate(MONT):
            if t0 <= t < t0 + MSEG: scene_mont(ctx, t, i, cache)
    elif t < OUT: scene_new(ctx, t, cache)
    else: street(ctx, t, 1.0, his_room_lit)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    texts(ctx, t, cache, M, z)
    for c in [HOOK_END, MONT[1][0], MONT[2][0], NEW, OUT]:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
