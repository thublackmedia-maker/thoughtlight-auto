from kit import *

# HE NEVER CRIED – Dad's face is made of stone; nobody has ever seen him cry. Mom brings her 1996
# wedding dress down from the attic: a first crack. Flashback: he cried once – the day he saw her in it.
# Then his daughter steps out of her room in the same dress, the stone shatters and he cries a second time.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'nc', 15.0)
W, H = FW, FH
FLOOR = 1360
CHAIR_X = 250
TABLE_X = 430
DOOR_X = 920
MOM_IN = 5.6          # mom walks in with the box
BOX_DOWN = 6.9        # box on the table
LID = 7.3             # lid comes off
PAPER_DOWN = 8.2      # dad lowers the newspaper
FB0 = 10.2            # flashback 1996
FB1 = 15.2            # back to 2026
DOOR_OPEN = 15.6
SHATTER = 18.75
STAND_UP = 20.4
HAND = 22.5           # he holds out his hand
HUG = 23.6
STONE = hexc('#8f8c86'); STONE_D = hexc('#5f5c57'); CRACK = hexc('#231f1c')
DADC = hexc('#4a5f78'); MOMC = hexc('#a0526a'); GOWN = hexc('#f8f4ea'); GOWN_S = hexc('#ddd5c4')
DAD_HAIR = ('short', hexc('#77767c')); MOM_HAIR = ('bun', hexc('#9a8f88'))
GIRL_HAIR = ('pony', hexc('#4a2c1a')); YOUNG_MOM_HAIR = ('bun', hexc('#5a3a22')); YOUNG_DAD_HAIR = ('short', hexc('#3a2418'))
SIT = dict(lean=0.06, head=0.02, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
UD = 56; UM = 52; UG = 52

def stand_hip(x, u, f):
    return skeleton(dict(x=x, ground=FLOOR, u=u, f=f, pose=dict(STAND)))['hip']

def person(x, f, u, pose, coat, hair, t, seed, **kw):
    d = dict(x=x, ground=FLOOR, u=u, f=f, pose=pose, coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

# ------------------------------------------------------------------ the stone face
def crack_amt(t):
    c = 0.18 * sstep(8.65, 8.85, t) + 0.14 * sstep(9.55, 9.75, t)
    c += 0.18 * sstep(16.7, 16.9, t) + 0.18 * sstep(17.4, 17.6, t) + 0.16 * sstep(17.95, 18.15, t) + 0.16 * sstep(18.4, 18.6, t)
    return clamp(c)

def shed_amt(t): return sstep(SHATTER, SHATTER + 0.25, t)

_CR = []
def _cracks():
    if _CR: return _CR
    rnd = random.Random(21)
    starts = [(-0.2, -0.95), (0.55, -0.8), (-0.9, -0.2), (0.95, 0.15), (0.1, 0.98), (-0.6, 0.75), (0.3, -0.2), (-0.35, 0.2)]
    for sx, sy in starts:
        pts = [(sx, sy)]; ang = math.atan2(-sy, -sx) + rnd.uniform(-0.5, 0.5)
        for k in range(5):
            ang += rnd.uniform(-0.7, 0.7); stp = rnd.uniform(0.16, 0.26)
            px, py = pts[-1]; pts.append((px + math.cos(ang) * stp, py + math.sin(ang) * stp))
        _CR.append(pts)
    return _CR

def stone_over(ctx, sk, t, c, shed):
    """speckles + cracks with warm light leaking out; drawn on top of the head"""
    a = 1 - shed
    if a <= 0: return
    hx, hy = sk['head']; hr = sk['hr']
    ctx.save(); ctx.new_path(); ctx.arc(hx, hy, hr * 0.98, 0, 6.3); ctx.clip()
    rnd = random.Random(5)
    for k in range(14):
        circle(ctx, hx + rnd.uniform(-0.9, 0.9) * hr, hy + rnd.uniform(-0.9, 0.9) * hr, hr * rnd.uniform(0.05, 0.1), STONE_D, 0.45 * a)
    crs = _cracks(); n = len(crs)
    for i, pts in enumerate(crs):
        p = clamp(c * n - i)
        if p <= 0: continue
        m = 1 + p * (len(pts) - 1); full = int(m); fr = m - full
        P = [(hx + x * hr, hy + y * hr) for x, y in pts[:full]]
        if full < len(pts):
            q0 = pts[full - 1]; q1 = pts[full]; P.append((hx + lerp(q0[0], q1[0], fr) * hr, hy + lerp(q0[1], q1[1], fr) * hr))
        if len(P) > 1:
            line(ctx, P, hr * 0.11, CRACK, a)
            line(ctx, P, hr * 0.045, hexc('#ffd27a'), a * (0.5 + 0.5 * c))
    ctx.restore()
    if c > 0.4: glow(ctx, hx, hy, hr * 2.2, hexc('#ffd27a'), 0.25 * (c - 0.4) * a)

def chips(ctx, sk, t):
    k = t - SHATTER
    if not (0 <= k < 1.6): return
    hx, hy = sk['head']; hr = sk['hr']
    rnd = random.Random(8)
    for i in range(14):
        ang = i / 14 * 6.283 + rnd.uniform(-0.2, 0.2); sp = rnd.uniform(1.6, 3.2) * hr
        x = hx + math.cos(ang) * (hr * 0.8 + sp * k); y = hy + math.sin(ang) * (hr * 0.8 + sp * k) + 260 * k * k
        y = min(y, FLOOR - 4)
        s = hr * rnd.uniform(0.18, 0.32); r = ang + k * 6
        ctx.save(); ctx.translate(x, y); ctx.rotate(r)
        ctx.new_path(); ctx.move_to(-s, -s * 0.5); ctx.line_to(s, -s * 0.7); ctx.line_to(s * 0.3, s); ctx.close_path()
        setc(ctx, STONE, 1 - sstep(1.0, 1.6, k)); ctx.fill(); ctx.restore()
    if k < 0.6:
        q = k / 0.6
        glow(ctx, hx, hy, hr * (2 + 4 * q), hexc('#fff0c0'), 0.7 * (1 - q))
        burst(ctx, hx, hy, q, sc=2.2)

# ------------------------------------------------------------------ props
def gown_skirt(ctx, sk, ground, a=1.0, t=0.0, sway=0.0):
    u = sk['u']; hip, sh = sk['hip'], sk['sh']
    w0 = lerp2(hip, sh, 0.2); by = ground + 0.05 * u
    ctx.new_path(); ctx.move_to(w0[0] - 0.24 * u, w0[1]); ctx.line_to(w0[0] + 0.24 * u, w0[1])
    ctx.curve_to(w0[0] + 0.5 * u, w0[1] + 0.8 * u, w0[0] + 1.0 * u + sway * u, by - 0.4 * u, w0[0] + 1.08 * u + sway * u, by)
    n = 7
    for i in range(n):
        x0 = w0[0] + 1.08 * u + sway * u - (i + 1) * 2.16 * u / n
        ctx.curve_to(x0 + 2.16 * u / n * 0.7, by + 0.12 * u, x0 + 2.16 * u / n * 0.3, by + 0.12 * u, x0, by)
    ctx.curve_to(w0[0] - 0.95 * u + sway * u, by - 0.4 * u, w0[0] - 0.5 * u, w0[1] + 0.8 * u, w0[0] - 0.24 * u, w0[1])
    ctx.close_path(); setc(ctx, GOWN, a); ctx.fill_preserve(); ctx.set_line_width(0.05 * u); setc(ctx, GOWN_S, a); ctx.stroke()
    for k in (-0.5, 0.0, 0.5):   # soft folds
        line(ctx, [(w0[0] + k * 0.3 * u, w0[1] + 0.5 * u), (w0[0] + k * 1.2 * u + sway * u * 0.6, by - 0.1 * u)], 0.04 * u, GOWN_S, 0.8 * a)
    rnd = random.Random(3)
    for i in range(9):   # lace dots / sparkle
        yy = rnd.uniform(0.35, 0.95); xx = rnd.uniform(-0.8, 0.8) * yy
        star(ctx, w0[0] + xx * u, lerp(w0[1], by, yy), 0.06 * u * (0.6 + 0.4 * math.sin(t * 4 + i)), hexc('#ffffff'), 0.9 * a)

def veil(ctx, sk, a=1.0, t=0.0):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']; u = sk['u']
    ctx.new_path(); ctx.move_to(hx - f * hr * 0.1, hy - hr * 0.95)
    ctx.curve_to(hx - f * hr * 1.6, hy - hr * 0.6, hx - f * hr * 1.9 + 4 * math.sin(t * 2), hy + 1.6 * u, hx - f * hr * 1.7, hy + 2.3 * u)
    ctx.line_to(hx - f * hr * 0.6, hy + 2.1 * u); ctx.curve_to(hx - f * hr * 0.9, hy + 0.8 * u, hx - f * hr * 0.6, hy, hx + f * hr * 0.2, hy - hr * 0.8)
    ctx.close_path(); setc(ctx, hexc('#ffffff'), 0.5 * a); ctx.fill()
    circle(ctx, hx - f * hr * 0.15, hy - hr * 0.95, hr * 0.2, hexc('#fff3c4'), a)

def bouquet(ctx, x, y, s, a=1.0):
    line(ctx, [(x, y), (x + 2, y + 22 * s)], 5 * s, hexc('#4a7a3a'), a)
    for k, (dx, dy, c) in enumerate([(-9, -4, '#ff8fa3'), (8, -6, '#ffd27a'), (0, -14, '#ffffff'), (-4, 6, '#ffb3c6'), (10, 5, '#ffffff')]):
        circle(ctx, x + dx * s, y + dy * s, 8 * s, hexc(c), a)

def bride(x, f, t, seed, hair, walk=False, **kw):
    d = person(x, f, UG, walk_pose(t * 4.5, amp=0.35) if walk else dict(STAND), GOWN, hair, t, seed, hide_fl=True, brow='up', **kw)
    d['back'] = (lambda ctx, sk: veil(ctx, sk, d.get('alpha', 1.0), t))
    d['behind'] = (lambda ctx, sk: gown_skirt(ctx, sk, FLOOR, d.get('alpha', 1.0), t, 0.06 * math.sin(t * 2.2 + seed)))
    return d

def newspaper(ctx, h, s, ang, a=1.0):
    ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(ang)
    rect(ctx, -0.55 * s, -0.55 * s, 1.1 * s, 1.15 * s, hexc('#e9e4d6'), a)
    rect(ctx, -0.55 * s, -0.55 * s, 1.1 * s, 0.16 * s, hexc('#c9c2b0'), a)
    for k in range(6):
        rect(ctx, -0.45 * s, -0.3 * s + k * 0.13 * s, 0.4 * s, 0.05 * s, hexc('#9a958a'), a)
        rect(ctx, 0.05 * s, -0.3 * s + k * 0.13 * s, 0.4 * s, 0.05 * s, hexc('#9a958a'), a)
    ctx.restore()

def armchair(ctx, x):
    c = hexc('#6e3b2e'); dk = hexc('#552c22')
    rrect(ctx, x - 95, FLOOR - 250, 60, 230, 22, dk)          # back
    rrect(ctx, x - 90, FLOOR - 70, 175, 55, 14, c)            # seat
    rrect(ctx, x - 100, FLOOR - 112, 40, 95, 14, c)           # back arm
    rect(ctx, x - 80, FLOOR - 18, 12, 18, hexc('#3a2418')); rect(ctx, x + 60, FLOOR - 18, 12, 18, hexc('#3a2418'))

def armchair_front(ctx, x):
    rrect(ctx, x + 55, FLOOR - 112, 42, 98, 14, hexc('#7d4636'))

def table(ctx, x):
    rrect(ctx, x - 110, FLOOR - 92, 220, 18, 6, hexc('#8a5a3a'))
    for dx in (-92, 82): rect(ctx, x + dx, FLOOR - 76, 10, 76, hexc('#6a4228'))

def dress_box(ctx, x, y, t, lid_t, a=1.0):
    """box with base at (x, y); lid lifts at lid_t"""
    rrect(ctx, x - 80, y - 50, 160, 50, 4, hexc('#e8d8b8'), a)
    rect(ctx, x - 80, y - 50, 160, 6, hexc('#cbb894'), a)
    ctx.select_font_face(ANTON); ctx.set_font_size(22); ctx.move_to(x - 22, y - 16); ctx.text_path("1996"); setc(ctx, hexc('#8a6a3a'), a); ctx.fill()
    o = sstep(lid_t, lid_t + 0.5, t)
    if o > 0:   # the dress inside, glowing
        for k in range(5): circle(ctx, x - 50 + k * 25, y - 50, 22, GOWN, a)
        glow(ctx, x, y - 60, 130, hexc('#fff3c4'), 0.5 * o * a)
        for k in range(6):
            ph = (t * 0.6 + k / 6) % 1
            star(ctx, x - 60 + k * 24, y - 60 - ph * 90, 7 * (1 - ph), hexc('#fff6d6'), o * (1 - ph) * a)
    lx = x + 120 * o; ly = y - 54 - 40 * math.sin(math.pi * min(1, o)) + 50 * o
    if o < 1:
        rrect(ctx, lx - 86, ly - 12, 172, 16, 4, hexc('#f1e4c8'), a)
    else:
        rrect(ctx, x + 70, y - 8, 16, 50 + 0, 4, hexc('#f1e4c8'), 0)

# ------------------------------------------------------------------ living room 2026
def living(ctx, t, B, cache):
    vgrad(ctx, 500, FLOOR, hexc('#2b2740'), hexc('#3d3552'), -300, 1400)
    for k in range(-3, 16): rect(ctx, k * 90, 500, 3, FLOOR - 500, hexc('#ffffff'), 0.025)
    rect(ctx, -300, FLOOR - 30, 1700, 30, hexc('#2a2338'))
    # window with snow
    wx0, wy0, ww, wh = 600, 900, 200, 190
    vgrad(ctx, wy0, wy0 + wh, hexc('#0e1630'), hexc('#1c2a52'), wx0, wx0 + ww)
    rnd = random.Random(2)
    for i in range(26):
        x = wx0 + (rnd.uniform(0, ww) + 10 * math.sin(t + i)) % ww; y = wy0 + (rnd.uniform(0, wh) + t * 40 * rnd.uniform(0.6, 1.2)) % wh
        circle(ctx, x, y, rnd.uniform(1.5, 3.5), hexc('#ffffff'), 0.8)
    rect(ctx, wx0 - 12, wy0 - 12, ww + 24, 12, hexc('#5a3e28')); rect(ctx, wx0 - 12, wy0 + wh, ww + 24, 14, hexc('#5a3e28'))
    rect(ctx, wx0 - 12, wy0, 12, wh, hexc('#5a3e28')); rect(ctx, wx0 + ww, wy0, 12, wh, hexc('#5a3e28')); rect(ctx, wx0 + ww / 2 - 4, wy0, 8, wh, hexc('#5a3e28'))
    # wedding photo on the wall (1996)
    px, py = TABLE_X, 960
    rect(ctx, px - 62, py - 48, 124, 96, hexc('#c9a25a')); rect(ctx, px - 52, py - 38, 104, 76, hexc('#e8d4ae'))
    circle(ctx, px - 16, py - 8, 9, hexc('#3d86f0')); rect(ctx, px - 20, py + 2, 8, 30, hexc('#1c1f2a'))
    circle(ctx, px + 16, py - 8, 9, hexc('#3d86f0')); ctx.new_path(); ctx.move_to(px + 8, py + 2); ctx.line_to(px + 24, py + 2); ctx.line_to(px + 32, py + 34); ctx.line_to(px, py + 34); ctx.close_path(); setc(ctx, GOWN); ctx.fill()
    glow(ctx, px, py, 90, hexc('#ffe9b0'), 0.35 * sstep(9.0, 10.1, t) * (1 - sstep(FB1, FB1 + 0.5, t)))
    # floor lamp
    lx = 95
    line(ctx, [(lx, FLOOR - 4), (lx, FLOOR - 300)], 7, hexc('#2a2420'))
    ctx.new_path(); ctx.move_to(lx - 46, FLOOR - 290); ctx.line_to(lx + 46, FLOOR - 290); ctx.line_to(lx + 30, FLOOR - 350); ctx.line_to(lx - 30, FLOOR - 350); ctx.close_path(); setc(ctx, hexc('#f0d9a0')); ctx.fill()
    warmglow(ctx, lx, FLOOR - 300, 380, 0.22)
    # bedroom door
    o = sstep(DOOR_OPEN, DOOR_OPEN + 0.5, t)
    dx0 = DOOR_X - 70
    rect(ctx, dx0 - 12, FLOOR - 300, 164, 300, hexc('#5a3e28'))
    rect(ctx, dx0, FLOOR - 290, 140, 290, hexc('#140f18'))
    if o > 0:
        rect(ctx, dx0, FLOOR - 290, 140, 290, hexc('#ffe7b8'), 0.85 * o)
        warmglow(ctx, DOOR_X, FLOOR - 140, 260, 0.25 * o, (1.0, 0.9, 0.7))
    dw = 140 * (1 - 0.85 * o)
    rect(ctx, dx0 + 140 - dw, FLOOR - 290, dw, 290, hexc('#e0cfb0'))
    if dw > 50: circle(ctx, dx0 + 140 - dw + 18, FLOOR - 140, 7, hexc('#c9a25a'))
    # floor + rug (fills the bottom of the frame)
    vgrad(ctx, FLOOR, 2300, hexc('#4a3222'), hexc('#2a1c14'), -300, 1400)
    for i in range(14): rect(ctx, -300 + i * 130, FLOOR, 3, 940, hexc('#000000'), 0.15)
    ctx.new_path(); ctx.save(); ctx.translate(TABLE_X + 60, FLOOR + 60); ctx.scale(430, 60); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a3a3a'), 0.85); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(TABLE_X + 60, FLOOR + 60); ctx.scale(380, 44); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(0.06); setc(ctx, hexc('#d9a441'), 0.6); ctx.stroke()

    armchair(ctx, CHAIR_X)
    table(ctx, TABLE_X)
    if t > BOX_DOWN: dress_box(ctx, TABLE_X, FLOOR - 92, t, LID)
    # mom
    if MOM_IN < t < FB0:
        k = t - MOM_IN
        mx = kf(k, [(0, 1080), (1.3, 560)])
        pose = walk_pose(t * 5, amp=0.5) if k < 1.3 else dict(STAND, lean=0.08 if t < BOX_DOWN + 0.2 else 0.0, head=0.05)
        m = person(mx, -1, UM, pose, MOMC, MOM_HAIR, t, 2, glasses=True, brow='up', mouth='smile', skirt=True, skirt_len=0.2)
        if t < BOX_DOWN:
            m['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
            m['ba_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
        elif t > LID + 0.6:
            m['fa_t'] = (lambda sk: (sk['head'][0] - 0.2 * sk['u'], sk['head'][1] + 0.6 * sk['u']))   # hand to heart
        msk = draw_figure(ctx, m)
        if t < BOX_DOWN:
            h = msk['hand_f']; dress_box(ctx, h[0] - 10, h[1] + 20, t, 99)
        if 7.9 < t < 9.9:
            B.append(((msk['head'][0], msk['head'][1] - msk['hr'] * 1.3), ["Remember this?"], sstep(7.9, 8.1, t) * (1 - sstep(9.7, 9.9, t)), False))
    if t > FB1:   # mom beside his chair afterwards
        m = person(120, 1, UM, dict(STAND, head=-0.05), MOMC, MOM_HAIR, t, 2, glasses=True, brow='up', mouth='o' if t < 17.0 else 'smile', skirt=True, skirt_len=0.2)
        if t > 16.2:
            m['fa_t'] = (lambda sk: (sk['head'][0] + 0.5 * sk['u'], sk['head'][1] + 0.5 * sk['u']))
            m['ba_t'] = (lambda sk: (sk['head'][0] + 0.25 * sk['u'], sk['head'][1] + 0.65 * sk['u']))
        msk = draw_figure(ctx, m)
        if t > 17.2: tear_drops(ctx, msk, t - 17.2, rate=1.2)
    # dad
    dad(ctx, t, B, cache)
    # daughter in the dress
    if t > DOOR_OPEN + 0.25:
        k = t - DOOR_OPEN - 0.25
        gx = kf(k, [(0, DOOR_X), (1.6, 800)])
        if t > HUG: gx = kf(t, [(HUG, 800), (HUG + 0.7, 752)])
        g = bride(gx, -1, t, 4, GIRL_HAIR, walk=(k < 1.6 or HUG < t < HUG + 0.7), alpha=sstep(0, 0.3, k), mouth='smile', blush=0.6)
        if k < 1.6 or t < HAND + 0.4:
            g['ba_t'] = (lambda sk: (sk['sh'][0] - 0.55 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
            g['fa_t'] = (lambda sk: (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 0.95 * sk['u']))
        elif t < HUG:
            dh = cache.get('dad_hand')
            g['fa_t'] = (lambda sk: dh) if dh else None
            g['ba_t'] = (lambda sk: (sk['sh'][0] - 0.55 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
        else:
            dsh = cache.get('dad_sh')
            g['fa_t'] = (lambda sk: (dsh[0] - 0.1 * sk['u'], dsh[1] + 0.35 * sk['u'])) if dsh else None
            g['pose'] = dict(g['pose'], head=-0.12)
            g['eyes_closed'] = True
        if t > 19.0: g['brow'] = 'sad'
        gsk = draw_figure(ctx, g)
        if k < 1.6 or t < HAND + 0.4:
            h = gsk['hand_f']; bouquet(ctx, h[0] - 4, h[1] - 10, 1.0, g['alpha'])
        if 16.4 < t < 17.9:
            B.append(((gsk['head'][0] - 10, gsk['head'][1] - gsk['hr'] * 1.4), ["Dad...", "how do I look?"], sstep(16.4, 16.6, t) * (1 - sstep(17.7, 17.9, t)), False))
        if t > 20.0: tear_drops(ctx, gsk, t - 20.0, rate=0.8, seed=5)
        cache['girl'] = gsk
    if t > 24.0:   # hearts rising over the hug
        for k in range(7):
            ph = ((t - 24.0) * 0.32 + k / 7) % 1
            heart(ctx, 720 + (-175 if k % 2 else 175) + 30 * math.sin(k * 2.1 + ph * 3), 1190 - ph * 170, 14 + 4 * (k % 3), hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(24.0, 24.6, t))

def dad(ctx, t, B, cache):
    c = crack_amt(t); shed = shed_amt(t)
    headc = mixc(STONE, HEAD, shed)
    pose = dict(SIT); sitting = t < STAND_UP
    if sitting:
        x = CHAIR_X; hip = (CHAIR_X, FLOOR - 66)
        d = person(x, 1, UD, pose, DADC, DAD_HAIR, t, 1, hip=hip, headc=headc, mouth='flat', brow='flat')
        if t > LID + 0.3 and t < FB0: d['pose'] = dict(SIT, head=0.12); d['brow'] = 'up' if t > PAPER_DOWN + 0.4 else 'flat'
        if t > FB1:
            d['pose'] = dict(SIT, head=0.0, lean=0.12); d['mouth'] = 'o' if t > 16.3 else 'flat'; d['brow'] = 'up' if t > 16.0 else 'flat'
        if t > SHATTER:
            d['mouth'] = 'o' if t < SHATTER + 0.6 else 'smile'; d['brow'] = 'sad'
        low = sstep(PAPER_DOWN, PAPER_DOWN + 0.5, t)
        if t < SHATTER:
            def paper(ctx, sk):
                u = sk['u']; s = sk['sh']
                hx = lerp(s[0] + 0.95 * u, s[0] + 0.9 * u, low); hy = lerp(s[1] + 0.55 * u, s[1] + 1.05 * u, low)
                newspaper(ctx, (hx, hy), 1.25 * u, lerp(0.0, 0.5, low))
            d['front_extra'] = paper
            d['fa_t'] = (lambda sk: (sk['sh'][0] + lerp(0.85, 0.95, low) * sk['u'], sk['sh'][1] + lerp(0.3, 0.85, low) * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + lerp(0.7, 0.8, low) * sk['u'], sk['sh'][1] + lerp(0.45, 0.95, low) * sk['u']))
        else:   # hand over his mouth, then wiping tears
            k = t - SHATTER
            if k < 0.8: d['fa_t'] = (lambda sk: (sk['head'][0] + 0.55 * sk['u'], sk['head'][1] + 0.4 * sk['u']))
            else: d['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + (0.0 + 0.08 * math.sin(t * 6)) * sk['u']))
    else:
        k = t - STAND_UP
        x = kf(k, [(0.35, CHAIR_X), (1.9, 640)])
        if t > HUG: x = kf(t, [(HUG, 640), (HUG + 0.7, 690)])
        hs = stand_hip(x, UD, 1)
        if k < 0.35: pose = lerp_pose(SIT, dict(STAND), eio(k / 0.35))
        elif k < 1.9 or HUG < t < HUG + 0.7: pose = walk_pose(t * 5.5, amp=0.5)
        else: pose = dict(STAND, head=0.05)
        d = person(x, 1, UD, pose, DADC, DAD_HAIR, t, 1, headc=headc, mouth='smile', brow='sad')
        if k < 0.35: d['hip'] = (x, lerp(FLOOR - 66, hs[1], eio(k / 0.35)))
        if HAND < t < HUG:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.25 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        elif t >= HUG:
            gs = cache.get('girl_sh_prev')
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.0 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
            d['pose'] = dict(d['pose'], head=0.1); d['eyes_closed'] = t > HUG + 0.8
        else:
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.05 * sk['u'])) if k < 1.2 else None
    sk = draw_figure(ctx, d)
    stone_over(ctx, sk, t, c, shed)
    chips(ctx, sk, t)
    if sitting: armchair_front(ctx, CHAIR_X)
    if t > SHATTER: newspaper(ctx, (CHAIR_X + 170, FLOOR - 10), 1.1 * UD, 1.45)
    if t > SHATTER + 0.3: tear_drops(ctx, sk, t - SHATTER - 0.3, rate=1.6)
    cache['dad_hand'] = sk['hand_f']; cache['dad_sh'] = sk['sh']

# ------------------------------------------------------------------ flashback 1996
def church(ctx, t, B):
    lt = t - FB0
    vgrad(ctx, 500, FLOOR, hexc('#d9c29a'), hexc('#ead8b6'), -300, 1400)
    # tall arched windows
    for wx in (200, 880):
        ctx.new_path(); ctx.move_to(wx - 60, 1150); ctx.line_to(wx - 60, 820); ctx.arc(wx, 820, 60, math.pi, 2 * math.pi); ctx.line_to(wx + 60, 1150); ctx.close_path()
        setc(ctx, hexc('#fff4d6')); ctx.fill()
        warmglow(ctx, wx, 950, 260, 0.25)
        line(ctx, [(wx, 760), (wx, 1150)], 6, hexc('#b89a6a')); line(ctx, [(wx - 60, 960), (wx + 60, 960)], 6, hexc('#b89a6a'))
    # flower arch over the altar
    ax = 760
    ctx.new_path(); ctx.arc(ax, 1110, 190, math.pi, 2 * math.pi); ctx.set_line_width(16); setc(ctx, hexc('#a0b878')); ctx.stroke()
    for k in range(15):
        a = math.pi + k / 14 * math.pi
        circle(ctx, ax + math.cos(a) * 190, 1110 + math.sin(a) * 190, 15, hexc(['#ffffff', '#ffb3c6', '#ffe9b0'][k % 3]))
    for sx in (-190, 190): line(ctx, [(ax + sx, 1110), (ax + sx, FLOOR)], 14, hexc('#a0b878'))
    # floor + aisle runner
    vgrad(ctx, FLOOR, 2300, hexc('#b89a72'), hexc('#7a6448'), -300, 1400)
    ctx.new_path(); ctx.move_to(-300, FLOOR + 40); ctx.line_to(1400, FLOOR - 4); ctx.line_to(1400, FLOOR + 40); ctx.line_to(-300, FLOOR + 140); ctx.close_path(); setc(ctx, hexc('#a3303a')); ctx.fill()
    # guests (backs, softly) at both sides
    for i, gx in enumerate([-40, 60, 980, 1080]):
        g = person(gx, 1 if gx < 500 else -1, 44, dict(STAND), hexc(['#6a7a9a', '#8a6a5a', '#5a7a6a', '#9a7a8a'][i]), ('short', hexc('#3a2418')) if i % 2 else ('bun', hexc('#3a2418')),
                   t, 10 + i, alpha=0.75, mouth='smile')
        draw_figure(ctx, g)
    # groom at the altar
    see = FB0 + 1.2
    gd = person(ax, -1, UD, dict(STAND, head=0.0), hexc('#1c1f2a'), YOUNG_DAD_HAIR, t, 3, mouth='flat', brow='flat')
    if t > see: gd['mouth'] = 'o'; gd['brow'] = 'up'
    if t > see + 1.2:
        gd['mouth'] = 'smile'; gd['brow'] = 'sad'
        gd['fa_t'] = (lambda sk: (sk['head'][0] - 0.45 * sk['u'], sk['head'][1] + 0.05 * sk['u']))
    def tie(ctx, sk):
        s = sk['sh']; u = sk['u']
        line(ctx, [(s[0] - 0.08 * u, s[1] + 0.05 * u), (s[0] - 0.1 * u, s[1] + 0.5 * u)], 0.1 * u, hexc('#f2f2f2'))
        circle(ctx, s[0] - 0.12 * u, s[1] + 0.15 * u, 0.09 * u, hexc('#ff8fa3'))
    gd['front_extra'] = tie
    gsk = draw_figure(ctx, gd)
    if t < see: sweat(ctx, gsk, t, 0.8)
    if t > see + 0.8: tear_drops(ctx, gsk, t - see - 0.8, rate=1.6)
    # the bride walks in
    bx = kf(lt, [(0.1, 80), (3.3, 560)])
    b = bride(bx, 1, t, 6, YOUNG_MOM_HAIR, walk=lt < 3.3, mouth='smile', blush=0.7)
    b['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
    b['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.95 * sk['u']))
    bsk = draw_figure(ctx, b)
    h = bsk['hand_f']; bouquet(ctx, h[0] + 4, h[1] - 10, 1.0)
    if see + 0.3 < t < see + 2.2:
        B.append(((gsk['head'][0], gsk['head'][1] - gsk['hr'] * 1.4), ["Wow..."], sstep(see + 0.3, see + 0.5, t) * (1 - sstep(see + 2.0, see + 2.2, t)), False))
    # old-photo warmth
    rect(ctx, -300, 300, 1700, 2000, hexc('#ffb860'), 0.08)

# ------------------------------------------------------------------ camera + frame
def _c(t, z, x, fs=1500): return (t, z, x, FLOOR - (fs - 1060) / z)
CAM = [_c(0, 2.3, 300), _c(3.2, 2.0, 340), _c(5.4, 1.6, 430), _c(7.6, 1.6, 430), _c(8.4, 1.9, 330), _c(9.3, 1.95, 320), (10.15, 2.6, TABLE_X, 1000)]
CAM_FB = [_c(FB0, 1.45, 400), _c(FB0 + 1.6, 1.5, 480), _c(FB0 + 3.4, 1.7, 620), _c(FB1, 2.0, 720)]
CAM_NOW = [_c(FB1, 1.32, 560), _c(16.4, 1.35, 600), _c(17.9, 1.45, 570), _c(18.6, 2.0, 330), _c(19.6, 2.0, 330), _c(20.6, 1.5, 450), _c(22.6, 1.7, 620), _c(30, 1.8, 700)]

def camv(C, t):
    if t <= C[0][0]: return C[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(C, C[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return C[-1][1:]

def cam(t):
    if t < FB0: return camv(CAM, t)
    if t < FB1: return camv(CAM_FB, t)
    return camv(CAM_NOW, t)

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    B = []
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if FB0 <= t < FB1: church(ctx, t, B)
    else: living(ctx, t, B, cache)
    ctx.restore()
    for (tip, lines, a, th) in B:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y, lines, a, fs=42, thought=th)
    for tc in (FB0, FB1):   # warm white flash into / out of the memory
        d = abs(t - tc)
        if d < 0.35: rect(ctx, 0, 0, FW, FH, hexc('#fff4dc'), 0.95 * (1 - d / 0.35))
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.75); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # year tags (below the caption band)
    yr = None
    if MOM_IN - 0.2 < t < FB0 - 0.3: yr, lt = '2026', t - (MOM_IN - 0.2)
    elif FB0 + 0.3 < t < FB1 - 0.3: yr, lt = '1996', t - FB0 - 0.3
    elif FB1 + 0.3 < t < 19.5: yr, lt = '2026', t - FB1 - 0.3
    if yr:
        pop = 0.8 + 0.2 * eout(clamp(lt / 0.35))
        label(ctx, yr, 540, 560, 50 * pop, '#ffffff', sstep(0.0, 0.25, lt), bg='#6a4a2a' if yr == '1996' else '#1b2440')
    # captions – top band only
    captions(ctx, t, "DAD HAD A FACE MADE OF STONE.", "WE NEVER ONCE SAW HIM CRY.", 0.0, 1.5, 5.5)
    captions(ctx, t, "MOM BROUGHT A BOX FROM THE ATTIC...", "...HER WEDDING DRESS.", 6.0, 7.4, 9.9)
    captions(ctx, t, "HE HAD CRIED ONLY ONCE.", "THE DAY HE SAW HER IN IT.", FB0 + 0.4, FB0 + 1.9, FB1 - 0.4)
    captions(ctx, t, "THEN HIS DAUGHTER WALKED OUT...", "...IN THE SAME DRESS.", FB1 + 0.5, 16.6, 19.6)
    captions(ctx, t, "THE STONE NEVER STOOD A CHANCE.", "HE CRIED A SECOND TIME.", 20.0, 21.4, 24.6)
    if t > 24.9:
        thesis(ctx, t, 25.0, "THE TOUGHEST DADS ONLY CRY", "FOR THE GIRLS", "THEY LOVE.", "Tag the dad who would cry at this.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
