from kit import *

# THE TOYS THEY NEVER GOT – 1978, two kids in two different towns press their noses to two toy-shop
# windows (a tin robot, a teddy bear), count their coins, and are led away. They grow up, marry, and
# every Christmas every toy goes to their own daughter while the old wish floats above their heads.
# Christmas 2026 the grown daughter hands them two boxes: the exact toys. On the wall behind the
# sofa, their shadows turn back into the two kids from the windows.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ty', 15.0)
W, H = FW, FH
FLOOR = 1360
ROBOT_C = hexc('#d1342f'); TEDDY_C = hexc('#b9824a')
DAD_C = hexc('#3d6a8a'); MOM_C = hexc('#9a4a6a')
DAU_HAIR = ('pony', hexc('#5a3420'))
UP = 52            # parents
SOFA_L, SOFA_R = 430, 850
MOM_X, DAD_X = 500, 780
SEAT_HIP = FLOOR - 1.1 * UP

# beats
COINS0, COINS1 = 1.5, 3.2      # kids count their coins
PULL = 3.5                     # a parent's hand arrives
AWAY = 4.1                     # led away
BACK = 5.0                     # one last look back
CUT_B = 6.2                    # their own Christmases
CUT_B2 = 8.9
CUT_C = 11.6                   # 2026 – daughter's laptop
FOUND1, FOUND2 = 12.55, 13.15
CUT_D = 14.4                   # Christmas Eve
GIVE1, GIVE2 = 15.4, 16.2      # robot box to dad, teddy box to mom
LID0, LID1 = 17.0, 17.6
REVEAL = 17.65
HOLD = 18.3                    # toys out of the boxes, in their hands
SHADOW0 = 20.4                 # shadows on the wall turn into the kids
THESIS = 24.8
FADE = 0.35

# ------------------------------------------------------------------ helpers
def wtext(ctx, s, x, y, size, col, a=1.0, rot=0.0, font=ANTON):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if font != ANTON else cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    ex = ctx.text_extents(s); ctx.move_to(-ex[2] / 2 - ex[0], size * 0.36); ctx.text_path(s); setc(ctx, col, a); ctx.fill(); ctx.restore()

def robot(ctx, x, y, s, a=1.0, ph=0.0, glow_k=0.0, col=None):
    """tin wind-up robot, (x,y) = bottom centre, s = height"""
    if a <= 0: return
    if glow_k > 0: glow(ctx, x, y - s * 0.5, s * 1.3, hexc('#ffd27a'), 0.5 * glow_k * a)
    c = col or ROBOT_C; dk = col or hexc('#8a1e1a'); mt = col or hexc('#c8c8d0')
    u = s / 10.0
    sw = math.sin(ph) * 0.8 * u
    rect(ctx, x - 2.6 * u, y - 2.6 * u + max(0, sw), 1.8 * u, 2.6 * u - max(0, sw), dk, a)
    rect(ctx, x + 0.8 * u, y - 2.6 * u + max(0, -sw), 1.8 * u, 2.6 * u - max(0, -sw), dk, a)
    rrect(ctx, x - 3.2 * u, y - 6.6 * u, 6.4 * u, 4.2 * u, 0.6 * u, c, a)
    rect(ctx, x - 2.0 * u, y - 5.8 * u, 4.0 * u, 2.2 * u, mt, a)
    if col is None:
        for k in range(3): circle(ctx, x - 1.2 * u + k * 1.2 * u, y - 4.7 * u, 0.42 * u, hexc(['#ffd24a', '#5ab05a', '#3d86f0'][k]), a)
    # arms
    aw = math.sin(ph + 1.5) * 0.25
    for sd in (-1, 1):
        ctx.save(); ctx.translate(x + sd * 3.4 * u, y - 6.0 * u); ctx.rotate(sd * (0.25 + aw * sd))
        rect(ctx, -0.6 * u, 0, 1.2 * u, 3.0 * u, dk, a); circle(ctx, 0, 3.2 * u, 0.75 * u, mt, a); ctx.restore()
    # head
    rrect(ctx, x - 2.4 * u, y - 9.6 * u, 4.8 * u, 3.0 * u, 0.5 * u, mt, a)
    if col is None:
        for sd in (-1, 1): circle(ctx, x + sd * 1.1 * u, y - 8.2 * u, 0.6 * u, hexc('#ffe36a'), a)
        rect(ctx, x - 1.1 * u, y - 7.3 * u, 2.2 * u, 0.35 * u, hexc('#3a3a42'), a)
    line(ctx, [(x, y - 9.6 * u), (x, y - 10.8 * u)], 0.35 * u, mt, a); circle(ctx, x, y - 11.0 * u, 0.5 * u, c, a)
    # wind-up key
    if col is None:
        rect(ctx, x + 3.2 * u, y - 4.8 * u, 0.9 * u, 0.5 * u, hexc('#d9a441'), a)
        for sd in (-1, 1):
            ctx.new_path(); ctx.save(); ctx.translate(x + 4.5 * u, y - 4.55 * u + sd * 0.55 * u); ctx.rotate(ph * 0.5); ctx.scale(0.55 * u, 0.45 * u); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#d9a441'), a); ctx.fill()

def teddy(ctx, x, y, s, a=1.0, glow_k=0.0, col=None, tilt=0.0):
    """teddy bear sitting, (x,y) = bottom centre, s = height"""
    if a <= 0: return
    if glow_k > 0: glow(ctx, x, y - s * 0.5, s * 1.3, hexc('#ffd27a'), 0.5 * glow_k * a)
    c = col or TEDDY_C; lt = col or hexc('#e8c08a'); dk = col or hexc('#3a2418')
    u = s / 10.0
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    for sd in (-1, 1): circle(ctx, sd * 2.2 * u, -1.2 * u, 1.4 * u, c, a)       # feet
    circle(ctx, 0, -3.6 * u, 3.0 * u, c, a)                                       # belly
    circle(ctx, 0, -3.3 * u, 1.8 * u, lt, a)
    for sd in (-1, 1): circle(ctx, sd * 2.9 * u, -4.6 * u, 1.1 * u, c, a)       # arms
    for sd in (-1, 1): circle(ctx, sd * 2.0 * u, -9.6 * u, 1.0 * u, c, a); circle(ctx, sd * 2.0 * u, -9.6 * u, 0.5 * u, lt, a)
    circle(ctx, 0, -7.8 * u, 2.4 * u, c, a)                                       # head
    circle(ctx, 0, -7.1 * u, 1.0 * u, lt, a)
    if col is None:
        circle(ctx, 0, -7.4 * u, 0.38 * u, dk, a)
        for sd in (-1, 1): circle(ctx, sd * 0.95 * u, -8.5 * u, 0.3 * u, dk, a)
        # red bow
        for sd in (-1, 1):
            ctx.new_path(); ctx.move_to(0, -5.6 * u); ctx.line_to(sd * 1.3 * u, -6.2 * u); ctx.line_to(sd * 1.3 * u, -5.0 * u); ctx.close_path(); setc(ctx, hexc('#d1342f'), a); ctx.fill()
        circle(ctx, 0, -5.6 * u, 0.35 * u, hexc('#a3202f'), a)
    ctx.restore()

def tag(ctx, x, y, txt, a=1.0, rot=0.1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -34, -18, 76, 36, 5, hexc('#fbf3dc'), a); circle(ctx, -26, -10, 3, hexc('#3a2a1a'), a)
    wtext(ctx, txt, 6, -1, 24, hexc('#c8423a'), a); ctx.restore()

def wish_cloud(ctx, x, y, hx, hy, a, icon):
    """thought cloud with a toy inside, (x,y) centre, trail to head (hx,hy)"""
    if a <= 0: return
    for k, rr in enumerate([10, 7]):
        p = lerp2((x, y + 46), (hx, hy), (k + 1) / 3)
        circle(ctx, p[0], p[1], rr, hexc('#fff8ea'), 0.9 * a)
    for dx, dy, r in [(-34, 6, 30), (-8, -18, 36), (26, -6, 32), (38, 16, 24), (0, 18, 32)]:
        circle(ctx, x + dx, y + dy, r, hexc('#fff8ea'), 0.9 * a)
    if icon == 'robot': robot(ctx, x, y + 30, 56, a)
    else: teddy(ctx, x, y + 30, 56, a)

def gift(ctx, x, y, w, h, col, rib, lid=0.0, a=1.0, glow_k=0.0):
    """(x,y) = bottom centre"""
    if a <= 0: return
    if glow_k > 0: glow(ctx, x, y - h, w * 1.4, hexc('#ffd27a'), 0.55 * glow_k * a)
    rect(ctx, x - w / 2, y - h, w, h, hexc(col), a)
    rect(ctx, x - 6, y - h, 12, h, hexc(rib), a)
    if lid < 1:
        ly = -60 * eout(lid); lr = 0.5 * lid
        ctx.save(); ctx.translate(x + 30 * lid, y - h + ly); ctx.rotate(lr)
        rect(ctx, -w / 2 - 4, -14, w + 8, 16, mixc(hexc(col), hexc('#ffffff'), 0.12), a * (1 - lid))
        rect(ctx, -6, -14, 12, 16, hexc(rib), a * (1 - lid))
        if lid < 0.2:
            for s in (-1, 1):
                ctx.new_path(); ctx.save(); ctx.translate(s * 11, -19); ctx.scale(12, 7); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc(rib), a); ctx.fill()
        ctx.restore()

def snow(ctx, t, x0, x1, y0, y1, n, seed, a=0.9):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * rnd.uniform(0.1, 0.18) + rnd.random()) % 1
        circle(ctx, x0 + rnd.uniform(0, x1 - x0) + 8 * math.sin(t * 1.3 + k), y0 + ph * (y1 - y0), rnd.uniform(2, 4.5), hexc('#ffffff'), a)

def silhouette(ctx, draw, col, a):
    ctx.push_group(); draw(); pat = ctx.pop_group()
    setc(ctx, col, a); ctx.mask(pat)

def seated(x, f, coat, hair, **kw):
    d = dict(x=x, ground=FLOOR, u=UP, f=f, hip=(x, SEAT_HIP), pose=dict(lean=0.06, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)),
             coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw)
    return d

def lap(x, f):
    return (x + f * 0.62 * UP, SEAT_HIP - 0.22 * UP)

# ------------------------------------------------------------------ 1978: two windows, two towns
KID_U = 44
PANELS = [dict(ox=0, mir=False, toy='robot', price='$12.99', coins='35¢', coat='#3d7cc4', hair=('short', hexc('#3a2418')), wall='#5a3a34', town='OHIO', seed=1),
          dict(ox=540, mir=False, toy='teddy', price='$9.50', coins='20¢', coat='#c8423a', hair=('pony', hexc('#8a5a2a')), wall='#3a4458', town='TEXAS', seed=2)]
WIN = (170, 1150, 440, 1420)    # window rect in panel-local coords (unmirrored)
SIDE = 1500                     # sidewalk

def panel(ctx, t, P, cache):
    mir = P['mir']
    X = (lambda x: 540 - x) if mir else (lambda x: x)
    z = lerp(1.4, 1.47, eio(t / CUT_B))
    ctx.save()
    ctx.rectangle(P['ox'], 640, 540, 1280); ctx.clip()
    ctx.translate(P['ox'] + 270, 1250); ctx.scale(z, z); ctx.translate(-208, -1330)
    # night wall + snow
    vgrad(ctx, 600, SIDE, hexc(P['wall']), mixc(hexc(P['wall']), hexc('#000000'), 0.35), -200, 760)
    for r in range(26):
        y = 640 + r * 34; off = 0 if r % 2 else 36
        rect(ctx, -200, y, 960, 3, hexc('#000000'), 0.18)
        for c in range(-4, 16): rect(ctx, -200 + c * 72 + off, y, 3, 34, hexc('#000000'), 0.14)
    x0, y0, x1, y1 = WIN
    xa, xb = sorted((X(x0), X(x1)))
    # awning + sign
    rect(ctx, xa - 30, y0 - 120, xb - xa + 60, 70, hexc('#1e2433'))
    wtext(ctx, "TOYS" if P['seed'] == 1 else "TOY SHOP", (xa + xb) / 2, y0 - 85, 40, hexc('#ffd27a' if P['seed'] == 1 else '#bfe4ff'))
    for k in range(7):
        rect(ctx, xa - 30 + k * (xb - xa + 60) / 7, y0 - 50, (xb - xa + 60) / 14, 26, hexc('#c8423a' if P['seed'] == 1 else '#2e7d5b'))
    rect(ctx, xa - 30, y0 - 50, xb - xa + 60, 26, hexc('#ffffff'), 0.12)
    # window: warm interior
    rect(ctx, xa - 14, y0 - 14, xb - xa + 28, y1 - y0 + 28, hexc('#2a1c14'))
    vgrad(ctx, y0, y1, hexc('#ffcf86'), hexc('#d9894a'), xa, xb)
    warmglow(ctx, (xa + xb) / 2, y0 + 150, 300, 0.25)
    for k in range(5):   # garland lights
        cx_ = lerp(xa + 20, xb - 20, k / 4); cy_ = y0 + 16 + 10 * math.sin(k * 1.3)
        cc = hexc(['#ff5a5a', '#5ab05a', '#3d86f0', '#ffd24a', '#ff5a5a'][k]); on = 0.6 + 0.4 * math.sin(t * 4 + k)
        circle(ctx, cx_, cy_, 6, cc, on); glow(ctx, cx_, cy_, 18, cc, 0.3 * on)
    shelf = y1 - 70
    rect(ctx, xa, shelf, xb - xa, 10, hexc('#7a4a2a'))
    tx = (xa + xb) / 2
    # other toys, small, at the sides
    rrect(ctx, xa + 14, shelf - 46, 40, 46, 6, hexc('#3d86f0')); circle(ctx, xa + 34, shelf - 54, 10, hexc('#ffd24a'))
    rect(ctx, xb - 56, shelf - 30, 42, 30, hexc('#5ab05a')); rect(ctx, xb - 50, shelf - 44, 30, 14, hexc('#2e7d5b'))
    # the one toy, glowing a little
    if P['toy'] == 'robot': robot(ctx, tx, shelf, 120, glow_k=0.6, ph=t * 3)
    else: teddy(ctx, tx, shelf, 120, glow_k=0.6)
    tag(ctx, tx + 46, shelf - 22, P['price'], rot=0.12 if not mir else -0.12)
    # glass sheen + sill
    ctx.new_path(); ctx.move_to(xa + 30, y0); ctx.line_to(xa + 90, y0); ctx.line_to(xa + 10, y1); ctx.line_to(xa - 40, y1); ctx.close_path(); setc(ctx, hexc('#ffffff'), 0.08); ctx.fill()
    rect(ctx, xa - 20, y1 + 12, xb - xa + 40, 14, hexc('#3a2820'))
    snow_line = y1 + 12
    rrect(ctx, xa - 20, snow_line - 8, xb - xa + 40, 10, 5, hexc('#f2f4fa'))
    # sidewalk
    rect(ctx, -200, SIDE, 960, 400, hexc('#5c5a66'))
    rect(ctx, -200, SIDE, 960, 14, hexc('#eef2fa'))
    for k in range(-2, 9): rect(ctx, k * 100, SIDE + 14, 3, 400, hexc('#46444e'))
    # street lamp glow
    glow(ctx, X(40), 900, 260, hexc('#ffe2a8'), 0.18)
    # ---- the kid
    kx = X(140)
    k = dict(x=kx, ground=SIDE, u=KID_U, f=-1 if mir else 1, pose=dict(STAND, lean=0.12, head=-0.1), coat=hexc(P['coat']), skirt=P['seed'] == 2, skirt_len=0.15,
             buttons=(2, 2), hair=P['hair'], headr=1.15, mouth='o', brow='up', hat='beanie' if P['seed'] == 1 else None)
    fwd = k['f']
    coins_up = COINS0 < t < COINS1
    if t < COINS0:
        k['fa_t'] = (lambda sk: (sk['head'][0] + fwd * 0.9 * sk['u'], sk['head'][1] + 0.2 * sk['u']))   # hand on the glass
    elif coins_up:
        k['pose'] = dict(STAND, lean=0.05, head=0.25); k['mouth'] = 'flat'; k['brow'] = 'sad' if t > 2.3 else 'flat'
        k['fa_t'] = (lambda sk: (sk['sh'][0] + fwd * 0.7 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    elif t < AWAY:
        k['pose'] = dict(STAND, lean=0.08, head=-0.05); k['mouth'] = 'flat'; k['brow'] = 'sad'
    else:
        q = clamp((t - AWAY) / 1.6)
        if t < BACK or t > BACK + 0.7:
            k['f'] = -fwd; k['x'] = kx - fwd * 45 * eio(q) if t < BACK else kx - fwd * (lerp(45 * eio(clamp((BACK - AWAY) / 1.6)), 300, sstep(BACK + 0.7, CUT_B, t)))
            k['pose'] = walk_pose(t * 6.5, amp=0.5)
        else:
            k['x'] = kx - fwd * 45 * eio(clamp((BACK - AWAY) / 1.6)); k['f'] = fwd; k['pose'] = dict(STAND, head=-0.12)
        k['mouth'] = 'flat'; k['brow'] = 'sad'
    # parent (only from the waist down + arm, stays at the panel edge, coat)
    par = None
    if t > PULL - 0.6:
        q = sstep(PULL - 0.6, PULL, t)
        px = X(lerp(-40, 72, q))
        par = dict(x=px, ground=SIDE, u=60, f=fwd, pose=walk_pose(t * 6, amp=0.5) if q < 1 else dict(STAND, lean=0.06), coat=hexc('#5a5048' if P['seed'] == 1 else '#4a5a4a'),
                   skirt=P['seed'] == 2, skirt_len=0.3, buttons=(3, 3), hair=('short', hexc('#3a2418')) if P['seed'] == 1 else ('bun', hexc('#5a3a22')), mouth='flat', brow='sad')
        if t > AWAY:
            qq = clamp((t - AWAY) / 1.6)
            par['f'] = -fwd; par["x"] = X(lerp(72, 60, eio(qq)) - (lerp(0, 200, sstep(BACK + 0.7, CUT_B, t))))
            par['pose'] = walk_pose(t * 6, amp=0.5)
    if par is not None:
        psk0 = skeleton(dict(par))
        ksk0 = skeleton(dict(k))
        # the kid's back hand in the parent's front hand
        hand = (lerp(ksk0['sh'][0], psk0['sh'][0], 0.5), ksk0['sh'][1] + 0.9 * KID_U)
        if t > PULL:
            k['ba_t'] = hand; par['fa_t'] = hand
        psk = draw_figure(ctx, alive(par, t, 3 + P['seed']))
    sk = draw_figure(ctx, alive(k, t, P['seed']))
    if coins_up:
        h = sk['hand_f']
        for j in range(3 if P['seed'] == 1 else 2):
            circle(ctx, h[0] - 7 + j * 8, h[1] - 6 - (j % 2) * 3, 6, hexc('#e8c060')); circle(ctx, h[0] - 7 + j * 8, h[1] - 6 - (j % 2) * 3, 3, hexc('#c89a3a'))
        lk = sstep(COINS0 + 0.3, COINS0 + 0.6, t) * (1 - sstep(COINS1 - 0.2, COINS1, t))
        hx_, hy_ = sk['head']; label(ctx, P['coins'], hx_ + fwd * 8, hy_ - 52, 30, '#3a2418', lk, bg='#fff3c4')
    if t < COINS0 + 0.4:   # breath fog on the glass
        hx, hy = sk['head']
        glow(ctx, hx + fwd * 0.95 * sk['hr'] * 2.0, hy + 4, 26, hexc('#ffffff'), 0.35 * (0.7 + 0.3 * math.sin(t * 3)) * (1 - sstep(COINS0, COINS0 + 0.4, t)))
    snow(ctx, t, -100, 640, 640, SIDE + 40, 34, P['seed'] + 7)
    ctx.restore()
    cache['kid%d' % P['seed']] = sk

def set_a(ctx, t, cache):
    for P in PANELS: panel(ctx, t, P, cache)
    rect(ctx, 536, 640, 8, 1280, hexc('#f6ead2'))
    for P in PANELS:
        label(ctx, P['town'], P['ox'] + 270, 700, 34, '#ffe9b0', 1.0 - sstep(CUT_B - 0.6, CUT_B, t), bg='#151a30')
    return []

# ------------------------------------------------------------------ living room (1996 / 2012 / 2026)
def cam(CAM, t):
    def c(z, x): return z, x, FLOOR - 480 / z
    if t <= CAM[0][0]: return c(*CAM[0][1:])
    for (t0, z0, x0), (t1, z1, x1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return c(lerp(z0, z1, k), lerp(x0, x1, k))
    return c(*CAM[-1][1:])

def living(ctx, t, era):
    wallc = {'1996': ('#4a5a48', '#5a6a54'), '2012': ('#4e4a5e', '#5e5a70'), '2026': ('#4a3238', '#5e4040')}[era]
    vgrad(ctx, 300, FLOOR, hexc(wallc[0]), hexc(wallc[1]), -400, 1500)
    for k in range(-8, 30): rect(ctx, k * 60, 1150, 3, FLOOR - 1150, hexc('#000000'), 0.12)
    rect(ctx, -400, 1146, 1900, 6, hexc('#000000'), 0.2)
    if era == '2026':   # garland of warm lights along the wall (keeps the wall free for the shadows)
        for k in range(26):
            x = 180 + k * 34; y = 870 + 14 * math.sin(k * 0.9)
            if k: line(ctx, [(x - 34, 870 + 14 * math.sin((k - 1) * 0.9)), (x, y)], 2, hexc('#2a3a2a'), 0.8)
            c = hexc(['#ffd27a', '#ff8a7a', '#ffe9b0'][k % 3]); on = 0.65 + 0.35 * math.sin(t * 2.5 + k)
            circle(ctx, x, y + 6, 5, c, on); glow(ctx, x, y + 6, 16, c, 0.3 * on)
        draw_rest(ctx, t, era); return
    # window, snowy night (left, above the tree)
    x0, y0, w, h = 545, 790, 150, 170
    vgrad(ctx, y0, y0 + h, hexc('#0e1428'), hexc('#2a3a60'), x0, x0 + w)
    snow(ctx, t, x0 + 4, x0 + w - 4, y0, y0 + h, 16, 8)
    for (xx, yy, ww, hh) in [(x0 - 10, y0 - 10, w + 20, 12), (x0 - 10, y0 + h - 2, w + 20, 14), (x0 - 10, y0 - 10, 12, h + 20), (x0 + w - 2, y0 - 10, 12, h + 20), (x0 + w / 2 - 5, y0, 10, h)]:
        rect(ctx, xx, yy, ww, hh, hexc('#e8dcc8'))
    # wedding photo (they married)
    rect(ctx, 750, 830, 104, 84, hexc('#d8c8a8')); rect(ctx, 758, 838, 88, 68, hexc('#c8b898'))
    for (xx, c_) in ((786, '#6a5a48'), (816, '#f2ece0')):
        circle(ctx, xx, 858, 9, hexc('#6a5a48')); rrect(ctx, xx - 9, 868, 18, 34, 6, hexc(c_))
    draw_rest(ctx, t, era)

def draw_rest(ctx, t, era):
    # lamp (right)
    rect(ctx, 930, 960, 8, FLOOR - 960, hexc('#2a1c14')); ctx.new_path(); ctx.move_to(890, 960); ctx.line_to(980, 960); ctx.line_to(960, 900); ctx.line_to(910, 900); ctx.close_path(); setc(ctx, hexc('#f2d49a')); ctx.fill()
    warmglow(ctx, 934, 960, 420, 0.2)
    # floor + rug
    vgrad(ctx, FLOOR, 2100, hexc('#6a4a34'), hexc('#3a2818'), -400, 1500)
    for k in range(8): rect(ctx, -400, FLOOR + 30 + k * 80, 1900, 3, hexc('#2a1a10'), 0.4)
    ctx.new_path(); ctx.save(); ctx.translate(640, FLOOR + 60); ctx.scale(360, 40); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a3a3a'), 0.75); ctx.fill()

def xtree(ctx, t, x=300):
    rect(ctx, x - 10, FLOOR - 36, 20, 36, hexc('#5a3a22'))
    for i, (w, y) in enumerate([(104, FLOOR - 36), (84, FLOOR - 108), (62, FLOOR - 174), (40, FLOOR - 232)]):
        ctx.new_path(); ctx.move_to(x - w, y); ctx.line_to(x + w, y); ctx.line_to(x, y - 106); ctx.close_path(); setc(ctx, hexc(['#1f5a36', '#256a3e', '#2c7646', '#34824e'][i])); ctx.fill()
    star(ctx, x, FLOOR - 344, 20, hexc('#ffd24a'))
    rnd = random.Random(2)
    for k in range(16):
        yy = rnd.uniform(FLOOR - 300, FLOOR - 50); spread = (yy - (FLOOR - 340)) / 300 * 96
        xx = x + rnd.uniform(-spread, spread) * 0.85
        c = ['#ff6b6b', '#ffd27a', '#9fd3ff', '#b8f0a8'][k % 4]
        on = 0.6 + 0.4 * math.sin(t * 3 + k * 1.3)
        circle(ctx, xx, yy, 5, hexc(c), on); glow(ctx, xx, yy, 16, hexc(c), 0.25 * on)

def sofa_back(ctx):
    rrect(ctx, SOFA_L, SEAT_HIP - 120, SOFA_R - SOFA_L, 150, 30, hexc('#4e5a7a'))
    for k in range(1, 3): rect(ctx, SOFA_L + k * (SOFA_R - SOFA_L) / 3, SEAT_HIP - 104, 3, 110, hexc('#3a4462'))

def sofa_front(ctx):
    rrect(ctx, SOFA_L - 10, SEAT_HIP + 6, SOFA_R - SOFA_L + 20, 50, 14, hexc('#5a6688'))
    for xx in (SOFA_L - 20, SOFA_R - 30): rrect(ctx, xx, SEAT_HIP - 40, 50, 100, 18, hexc('#46527a'))
    for xx in (SOFA_L + 10, SOFA_R - 22): rect(ctx, xx, SEAT_HIP + 56, 12, FLOOR - SEAT_HIP - 56, hexc('#2a1a10'))

def couple(t, era, **over):
    young = era == '1996'
    hair_d = ('short', hexc('#2a1a10') if young else (hexc('#6a5a4a') if era == '2012' else GREY))
    hair_m = ('bun', hexc('#5a3420') if young else (hexc('#7a5a40') if era == '2012' else GREY))
    mom = seated(MOM_X, 1, MOM_C, hair_m, skirt=False, glasses=era == '2026')
    dad = seated(DAD_X, -1, DAD_C, hair_d, glasses=era != '1996')
    return mom, dad

def kid_on_rug(ctx, t, t0, u, x, toy, coat, hair):
    """child sits on the rug and unwraps a present"""
    d = dict(x=x, ground=FLOOR + 60, u=u, f=-1, hip=(x, FLOOR + 60 - 0.45 * u), pose=dict(lean=0.1, head=0.1, bl=(2.0, 1.6), fl=(1.9, 1.5), ba=(0.6, 0.4), fa=(0.7, 0.5)),
             coat=hexc(coat), skirt=False, buttons=(0, 0), hair=hair, headr=1.12, mouth='smile', brow='up')
    lid = sstep(t0 + 0.6, t0 + 1.1, t)
    bx = x - 1.25 * u
    d['fa_t'] = (bx + 10, FLOOR + 60 - 0.6 * u - 30 * lid); d['ba_t'] = (bx - 6, FLOOR + 60 - 0.55 * u)
    if lid >= 1:
        d['mouth'] = 'o' if (t - t0) < 1.8 else 'smile'
        d['fa_t'] = (bx + 4, FLOOR + 60 - 1.3 * u); d['ba_t'] = (bx - 10, FLOOR + 60 - 1.2 * u)
    sk = draw_figure(ctx, alive(d, t, 9))
    if lid < 1: gift(ctx, bx, FLOOR + 60, 0.9 * u, 0.7 * u, '#2e7d5b', '#ffd27a', lid)
    else:
        h = sk['hand_f']
        if toy == 'plane':
            ctx.save(); ctx.translate(h[0], h[1] - 4); ctx.rotate(0.15 * math.sin(t * 4))
            rrect(ctx, -30, -6, 60, 12, 6, hexc('#3d86f0')); rect(ctx, -6, -24, 12, 48, hexc('#2a5ab0')); rect(ctx, -30, -14, 8, 10, hexc('#2a5ab0')); ctx.restore()
        else:   # game console box
            rrect(ctx, h[0] - 30, h[1] - 26, 60, 40, 6, hexc('#2a2a3a')); rect(ctx, h[0] - 22, h[1] - 18, 44, 22, hexc('#6fd3ff'))
    return sk

def set_b(ctx, t, cache):
    era = '1996' if t < CUT_B2 else '2012'
    t0 = CUT_B if era == '1996' else CUT_B2
    CAM = [(CUT_B, 1.62, 600), (CUT_B2, 1.72, 620)] if era == '1996' else [(CUT_B2, 1.65, 620), (CUT_C, 1.75, 640)]
    z, cx, cy = cam(CAM, t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    living(ctx, t, era)
    xtree(ctx, t, 330)
    sofa_back(ctx)
    mom, dad = couple(t, era)
    wish = sstep(t0 + 0.7, t0 + 1.1, t) * (1 - sstep(t0 + 2.45, t0 + 2.7, t)) if era == '1996' else sstep(t0 + 0.6, t0 + 1.0, t) * (1 - sstep(CUT_C - 0.3, CUT_C, t))
    for p in (mom, dad):
        p['pose'] = dict(p['pose'], head=0.2, lean=0.1)
        if wish > 0.5: p['brow'] = 'sad'; p['pose']['head'] = -0.05
    if era == '1996':   # holding hands is nice, but simple: hands on knees
        pass
    msk = draw_figure(ctx, alive(mom, t, 1)); dsk = draw_figure(ctx, alive(dad, t, 2))
    sofa_front(ctx)
    if era == '1996':
        ksk = kid_on_rug(ctx, t, t0, 32, 640, 'plane', '#ffd24a', ('short', hexc('#5a3420')))
    else:
        ksk = kid_on_rug(ctx, t, t0, 46, 640, 'console', '#7d5ba6', DAU_HAIR)
        if t > t0 + 1.7:   # the teenager looks up at the clouds – she notices
            pass
    # under the tree: presents for the kid only
    for j, (dx, col, rib) in enumerate([(-60, '#c8423a', '#ffd27a'), (40, '#3d86f0', '#ffffff'), (-10, '#ffd24a', '#c8423a')][: (2 if era == '1996' else 3)]):
        gift(ctx, 400 + dx, FLOOR + 6, 54, 40, col, rib)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    hm = M(*msk['head']); hd = M(*dsk['head'])
    wish_cloud(ctx, hm[0] - 40, hm[1] - 190, hm[0], hm[1] - 50, wish, 'teddy')
    wish_cloud(ctx, hd[0] + 40, hd[1] - 190, hd[0], hd[1] - 50, wish, 'robot')
    return []

# ------------------------------------------------------------------ 2026: the daughter finds them
def screen_card(ctx, x, y, icon, found, a=1.0):
    rrect(ctx, x - 70, y - 70, 140, 150, 10, hexc('#ffffff'), a)
    if icon == 'robot': robot(ctx, x, y + 30, 80, a)
    else: teddy(ctx, x, y + 30, 80, a)
    wtext(ctx, "1978", x, y + 52, 20, hexc('#555a66'), a, font=FONT)
    if found > 0:
        ctx.save(); ctx.translate(x, y - 6); ctx.rotate(-0.18); sc = 1.5 - 0.5 * eout(found); ctx.scale(sc, sc)
        rrect(ctx, -62, -20, 124, 40, 6, hexc('#2e9d5b'), found)
        wtext(ctx, "FOUND!", 0, -2, 30, hexc('#ffffff'), found); ctx.restore()

def set_c(ctx, t, cache):
    CAM = [(CUT_C, 1.6, 560), (CUT_D, 1.75, 580)]
    z, cx, cy = cam(CAM, t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    vgrad(ctx, 300, FLOOR, hexc('#2a2e44'), hexc('#3a3e58'), -400, 1500)
    # window with snow at the left
    x0, y0, w, h = 250, 860, 160, 200
    vgrad(ctx, y0, y0 + h, hexc('#0e1428'), hexc('#2a3a60'), x0, x0 + w); snow(ctx, t, x0, x0 + w, y0, y0 + h, 14, 3)
    for (xx, yy, ww, hh) in [(x0 - 8, y0 - 8, w + 16, 10), (x0 - 8, y0 + h - 2, w + 16, 12), (x0 - 8, y0 - 8, 10, h + 16), (x0 + w - 2, y0 - 8, 10, h + 16)]:
        rect(ctx, xx, yy, ww, hh, hexc('#d8ccb8'))
    # the old photo pinned on the wall: two kids at two windows (what they told her)
    rect(ctx, 770, 900, 110, 84, hexc('#e8dcc0')); rect(ctx, 778, 908, 94, 62, hexc('#c8b090'))
    rect(ctx, 824, 908, 3, 62, hexc('#e8dcc0'))
    for xx in (796, 852): circle(ctx, xx, 940, 7, hexc('#6a5a48')); line(ctx, [(xx, 947), (xx, 964)], 6, hexc('#6a5a48'))
    circle(ctx, 825, 900, 5, hexc('#d1342f'))
    # desk
    rect(ctx, 420, 1210, 400, 14, hexc('#8a5a32')); rect(ctx, 440, 1224, 12, FLOOR - 1224, hexc('#5a3a22')); rect(ctx, 790, 1224, 12, FLOOR - 1224, hexc('#5a3a22'))
    rect(ctx, -400, FLOOR, 1900, 400, hexc('#2a2030'))
    # laptop (screen faces us)
    lx, ly = 640, 1204
    rrect(ctx, lx - 170, ly - 250, 340, 230, 12, hexc('#2a2a32'))
    rect(ctx, lx - 158, ly - 238, 316, 206, hexc('#eef2f8'))
    rect(ctx, lx - 158, ly - 238, 316, 30, hexc('#3d86f0'))
    typed = "vintage toys 1978"
    n = int(clamp((t - CUT_C - 0.1) / 0.55) * len(typed))
    rrect(ctx, lx - 140, ly - 232, 280, 20, 8, hexc('#ffffff'))
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(15); ctx.move_to(lx - 130, ly - 217); setc(ctx, hexc('#333333')); ctx.show_text(typed[:n] + ('|' if int(t * 4) % 2 else ''))
    if t > CUT_C + 0.7:
        a = sstep(CUT_C + 0.7, CUT_C + 0.9, t)
        ctx.save(); ctx.translate(lx, ly - 120); ctx.scale(0.62, 0.62)
        screen_card(ctx, -110, -10, 'robot', sstep(FOUND1, FOUND1 + 0.25, t), a)
        screen_card(ctx, 110, -10, 'teddy', sstep(FOUND2, FOUND2 + 0.25, t), a)
        ctx.restore()
    rrect(ctx, lx - 190, ly - 20, 380, 18, 6, hexc('#3a3a44'))
    glow(ctx, lx, ly - 130, 240, hexc('#cfe4ff'), 0.12)
    # daughter, standing at the desk (left), leans in, then a happy fist
    d = dict(x=430, ground=FLOOR, u=54, f=1, pose=dict(STAND, lean=0.22, head=0.15), coat=hexc('#c8423a'), skirt=True, skirt_len=0.18, buttons=(3, 3), hair=DAU_HAIR,
             mouth='flat', brow='flat')
    d['fa_t'] = (lx - 120 + 30 * (int(t * 9) % 2) * (t < CUT_C + 0.9), ly - 26); d['ba_t'] = (lx - 150, ly - 22)
    if t > FOUND1: d['mouth'] = 'o'; d['brow'] = 'up'
    if t > FOUND2 + 0.3:
        d['pose'] = dict(STAND, lean=0.0, head=-0.1); d['mouth'] = 'smile'
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - 1.2 * sk['u'] - 8 * abs(math.sin(t * 7)))); d['ba_t'] = None
    sk = draw_figure(ctx, alive(d, t, 5))
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    b = []
    if FOUND2 + 0.35 < t < CUT_D + 0.2:
        b.append((M(*sk['head']), ["Both of them."], sstep(FOUND2 + 0.35, FOUND2 + 0.5, t), False))
    return b

# ------------------------------------------------------------------ 2026: Christmas Eve
CAM_D = [(CUT_D, 1.9, 640), (16.4, 1.95, 640), (17.4, 2.25, 640), (19.9, 2.25, 640), (21.0, 1.7, 640), (30, 1.66, 640)]
STOOL_X = 640

def footstool(ctx, x):
    rrect(ctx, x - 44, FLOOR - 1.1 * 50 + 4, 88, 32, 10, hexc('#8a6a4a'))
    for dx in (-34, 28): rect(ctx, x + dx, FLOOR - 1.1 * 50 + 36, 8, 1.1 * 50 - 36, hexc('#4a2e1a'))

def kid_shadow(t, x, u, hair, coat_skirt, f, seed):
    hop = abs(math.sin(t * 5.0 + seed)) * 18
    d = dict(x=x, ground=1180 - hop, u=u, f=f, pose=dict(STAND, lean=0.05), coat=BODY, skirt=coat_skirt, skirt_len=0.15, buttons=(0, 0), hair=hair, headr=1.15, mouth=None, brow=None, eyes=False)
    wave = math.sin(t * 8 + seed) * 0.2
    d['fa_t'] = (lambda sk: (sk['sh'][0] + f * 0.6 * sk['u'], sk['sh'][1] - (1.2 + wave) * sk['u']))
    d['ba_t'] = (lambda sk: (sk['sh'][0] - f * 0.6 * sk['u'], sk['sh'][1] - (1.0 - wave) * sk['u']))
    return d

def set_d(ctx, t, cache):
    z, cx, cy = cam(CAM_D, t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    living(ctx, t, '2026')
    xtree(ctx, t, 300)
    mom, dad = couple(t, '2026')
    # ---- the toys' state
    lid = sstep(LID0, LID1, t)
    lm, ld = lap(MOM_X, 1), lap(DAD_X, -1)
    # ---- shadows on the wall (behind everything on the sofa)
    sh_k = sstep(SHADOW0, SHADOW0 + 1.2, t)
    shc = hexc('#1a0e14')
    def adult_shadows():
        for p, dx in ((mom, -45), (dad, 45)):
            q = dict(p); q['hip'] = (p['hip'][0] + dx, p['hip'][1] - 70); q['u'] = UP * 1.15; q['pose'] = dict(p['pose'])
            draw_figure(ctx, q)
    def kids_shadows():
        a = kid_shadow(t, MOM_X - 10, 50, ('pony', BODY), True, 1, 0.0)
        b = kid_shadow(t, DAD_X + 10, 50, ('short', BODY), False, -1, 1.3)
        ska = draw_figure(ctx, a); skb = draw_figure(ctx, b)
        h = ska['hand_f']; teddy(ctx, h[0], h[1] + 34, 64, col=BODY)
        h = skb['hand_f']; robot(ctx, h[0], h[1] + 38, 68, col=BODY, ph=t * 6)
    if t > 17.0:
        silhouette(ctx, adult_shadows, shc, 0.3 * (1 - sh_k) * sstep(17.0, 18.0, t))
    if sh_k > 0:
        glow(ctx, 640, 1060, 420, hexc('#ffd27a'), 0.14 * sh_k)
        silhouette(ctx, kids_shadows, shc, 0.55 * sh_k)
    sofa_back(ctx)
    footstool(ctx, STOOL_X)
    # ---- daughter
    wd = dict(x=0, ground=FLOOR, u=50, f=1, pose=dict(STAND), coat=hexc('#c8423a'), skirt=True, skirt_len=0.18, buttons=(3, 3), hair=DAU_HAIR, mouth='smile', brow='up')
    carry = []   # boxes she still holds
    if t < GIVE1 - 0.4:
        k = clamp((t - CUT_D) / (GIVE1 - 0.4 - CUT_D)); wd['x'] = lerp(360, 650, eio(k)); wd['pose'] = walk_pose(t * 6, amp=0.5) if k < 0.98 else dict(STAND)
        carry = ['robot', 'teddy']
    elif t < GIVE2 - 0.35:
        wd['x'] = 650; wd['pose'] = dict(STAND, lean=0.16 * sstep(GIVE1 - 0.4, GIVE1, t))
        carry = ['robot', 'teddy'] if t < GIVE1 else ['teddy']
        if t > GIVE1 + 0.15: wd['f'] = -1; wd['pose'] = dict(STAND)
    elif t < GIVE2 + 0.4:
        wd['f'] = -1; wd['x'] = lerp(650, 590, sstep(GIVE2 - 0.35, GIVE2 - 0.05, t)); wd['pose'] = dict(STAND, lean=0.16 * sstep(GIVE2 - 0.1, GIVE2 + 0.1, t))
        carry = ['teddy'] if t < GIVE2 else []
    else:
        # sits down on the footstool between them, facing dad
        q = sstep(GIVE2 + 0.4, GIVE2 + 0.9, t)
        wd['f'] = 1
        hp0 = skeleton(dict(wd, x=STOOL_X - 6, pose=dict(STAND)))['hip']
        wd['x'] = lerp(590, STOOL_X - 6, q)
        wd['pose'] = lerp_pose(dict(STAND), dict(lean=0.1, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)), q)
        wd['hip'] = (wd['x'], lerp(hp0[1], FLOOR - 1.1 * 50, q))
        wd['fa_t'] = (lambda sk: (sk['hip'][0] + 0.8 * sk['u'], sk['hip'][1] - 0.15 * sk['u']))
        if t > REVEAL: wd['mouth'] = 'smile'; wd['eyes_closed'] = t > HOLD + 0.6 and (t % 2.6) < 1.0
    sk0 = skeleton(dict(wd))
    hold_pt = (sk0['sh'][0] + wd['f'] * 0.7 * 50, sk0['sh'][1] + 1.15 * 50)
    if carry:
        wd['fa_t'] = hold_pt; wd['ba_t'] = (hold_pt[0] - wd['f'] * 16, hold_pt[1] + 4)
    # boxes moving to the laps
    def box_pos(which):
        tg, dest = (GIVE1, ld) if which == 'robot' else (GIVE2, lm)
        if t < tg: return None
        q = eio(clamp((t - tg) / 0.35))
        return (lerp(hold_pt[0], dest[0], q), lerp(hold_pt[1], dest[1] + 2, q) - 14 * math.sin(math.pi * q))
    # ---- parents' reactions
    for p in (mom, dad):
        p['pose'] = dict(p['pose'], head=0.12)
    if t > GIVE1 - 0.6: dad['mouth'] = 'o' if t < GIVE1 + 0.6 else 'smile'; dad['brow'] = 'up'
    if t > GIVE2 - 0.6: mom['mouth'] = 'o' if t < GIVE2 + 0.6 else 'smile'; mom['brow'] = 'up'
    bp_r = box_pos('robot'); bp_t = box_pos('teddy')
    if bp_r and t < LID1: dad['fa_t'] = (bp_r[0] - 16, bp_r[1] - 26 - 30 * lid); dad['ba_t'] = (bp_r[0] + 24, bp_r[1] - 18)
    if bp_t and t < LID1: mom['fa_t'] = (bp_t[0] + 16, bp_t[1] - 26 - 30 * lid); mom['ba_t'] = (bp_t[0] - 24, bp_t[1] - 18)
    rise = eio((t - REVEAL) / (HOLD - REVEAL))
    if t >= LID1:
        # hands to mouth, then lift the toys
        if t < REVEAL + 0.3:
            for p, s in ((mom, 1), (dad, -1)):
                p['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.3 * sk['u'], sk['sh'][1] + 0.25 * sk['u'])); p['mouth'] = 'o'; p['brow'] = 'sad'
        elif t < HOLD + 0.1:
            dad['fa_t'] = (lerp(ld[0], ld[0] - 26, rise), lerp(ld[1] - 30, ld[1] - 40, rise)); dad['ba_t'] = (lerp(ld[0] + 20, ld[0] - 4, rise), lerp(ld[1] - 24, ld[1] - 44, rise))
            mom['fa_t'] = (lerp(lm[0], lm[0] + 16, rise), lerp(lm[1] - 30, lm[1] - 36, rise)); mom['ba_t'] = (lerp(lm[0] - 20, lm[0] + 4, rise), lerp(lm[1] - 24, lm[1] - 34, rise))
            dad['brow'] = 'sad'; mom['brow'] = 'sad'
        else:
            # dad winds the robot and holds it up; mom hugs the bear
            dad['fa_t'] = (ld[0] - 26, ld[1] - 40 + 3 * math.sin(t * 5)); dad['ba_t'] = (ld[0] - 2, ld[1] - 44)
            mom['fa_t'] = (lm[0] + 16, lm[1] - 36); mom['ba_t'] = (lm[0] + 2, lm[1] - 32)
            mom['eyes_closed'] = (t > SHADOW0 - 0.5 and (t % 3) < 1.4); mom['pose'] = dict(mom['pose'], head=0.2, lean=0.12)
            dad['mouth'] = 'o' if (t > SHADOW0 and int(t * 2) % 3 == 0) else 'smile'; mom['mouth'] = 'smile'
            dad['brow'] = 'up'; mom['brow'] = 'sad' if t < SHADOW0 else 'up'
    # draw: parents, gifts/toys, sofa front, daughter
    msk = draw_figure(ctx, alive(mom, t, 1)); dsk = draw_figure(ctx, alive(dad, t, 2))
    sofa_front(ctx)
    if t >= REVEAL - 0.1:
        robot_pos = (lerp(ld[0], ld[0] - 14, rise), lerp(ld[1] - 4, ld[1] - 12, rise))
        teddy_pos = (lerp(lm[0], lm[0] + 10, rise), lerp(lm[1] - 4, lm[1] - 10, rise))
        gk = sstep(REVEAL - 0.1, REVEAL + 0.3, t) * (1 - sstep(HOLD + 0.4, HOLD + 1.4, t)) + 0.25 * sh_k
        robot(ctx, robot_pos[0], robot_pos[1], 56, ph=(t - HOLD) * 6 if t > HOLD + 0.4 else 0, glow_k=gk)
        teddy(ctx, teddy_pos[0], teddy_pos[1], 54, glow_k=gk, tilt=-0.15 * sstep(HOLD, HOLD + 0.5, t))
        # redraw front arms over the toys
        for sk_ in (msk, dsk):
            h = sk_['hand_f']; e, _ = ik(sk_['sh'], h, UP * L['ua'], UP * L['fa'], sk_['f'], 1)
            line(ctx, [sk_['sh'], e, h], 0.22 * UP * 0.95, BODY); circle(ctx, h[0], h[1], 0.13 * UP, BODY)
    boxa = 1 - sstep(REVEAL + 0.1, HOLD, t)
    for which, bp, col, rib in (('robot', bp_r, '#c8423a', '#ffd27a'), ('teddy', bp_t, '#2e7d5b', '#ffd27a')):
        if bp is not None and boxa > 0:
            gift(ctx, bp[0], bp[1] + 22, 62, 50, col, rib, lid, boxa, glow_k=sstep(REVEAL - 0.2, REVEAL + 0.2, t))
    wsk = draw_figure(ctx, alive(wd, t, 6))
    if carry:
        hx, hy = hold_pt
        if 'robot' in carry: gift(ctx, hx, hy + 22, 62, 50, '#c8423a', '#ffd27a')
        if 'teddy' in carry: gift(ctx, hx, hy + 22 - (50 if 'robot' in carry else 0), 52, 40, '#2e7d5b', '#ffd27a')
        h = wsk['hand_f']; circle(ctx, h[0], h[1], 0.13 * 50, BODY)
    if REVEAL + 0.4 < t < SHADOW0 + 1.5:
        tear_drops(ctx, dsk, t - REVEAL - 0.4, rate=1.0); tear_drops(ctx, msk, t - REVEAL - 0.6, rate=1.1, seed=5)
    if t > THESIS - 0.5:
        for k in range(5):
            ph = ((t - THESIS) * 0.3 + k / 5) % 1
            heart(ctx, 640 + 60 * math.sin(k * 2 + ph * 4), 1180 - ph * 240, 13, hexc('#ff6b8b'), math.sin(math.pi * ph) * 0.9 * sstep(THESIS - 0.5, THESIS + 0.4, t))
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    b = []
    if REVEAL + 0.5 < t < 19.4:
        b.append((M(*dsk['head']), ["How did you know?"], sstep(REVEAL + 0.5, REVEAL + 0.65, t) * (1 - sstep(19.25, 19.4, t)), False))
    if 19.5 < t < SHADOW0 + 0.6:
        b.append((M(*wsk['head']), ["You told me.", "Every Christmas."], sstep(19.5, 19.65, t) * (1 - sstep(SHADOW0 + 0.45, SHADOW0 + 0.6, t)), False))
    return b

# ------------------------------------------------------------------ frame
SETS = [(0.0, set_a), (CUT_B, set_b), (CUT_C, set_c), (CUT_D, set_d)]

def year_label(t):
    if t < CUT_B: return "1978", 1.0
    if t < CUT_B2: return "1996", 1.0
    if t < CUT_C: return "2012", 1.0
    if t < THESIS - 0.6: return "2026", 1.0 - sstep(THESIS - 0.9, THESIS - 0.6, t)
    return None, 0

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.04, 0.03, 0.04); ctx.paint()
    idx = 0
    for i, (t0, _) in enumerate(SETS):
        if t >= t0: idx = i
    if idx > 0 and t < SETS[idx][0] + FADE:
        SETS[idx - 1][1](ctx, t, cache)
        ctx.push_group()
        bubbles = SETS[idx][1](ctx, t, cache)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(sstep(SETS[idx][0], SETS[idx][0] + FADE, t))
    else:
        bubbles = SETS[idx][1](ctx, t, cache)
    for (tip, lines, a, th) in bubbles:
        if a > 0: bubble(ctx, tip[0], tip[1] - 60, lines, a, fs=40, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.03, 0.02, 0.03, 0.92); gr.add_color_stop_rgba(0.8, 0.03, 0.02, 0.03, 0.75); gr.add_color_stop_rgba(1, 0.03, 0.02, 0.03, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    yl, ya = year_label(t)
    if yl and ya > 0: label(ctx, yl, FW / 2, 545, 44, '#ffe9b0', ya, bg='#6a1f2a')
    captions(ctx, t, "TWO KIDS. TWO TOWNS. ONE WISH...", "...THAT NEVER CAME TRUE.", -0.5, 2.0, 5.7)
    captions(ctx, t, "THEY GREW UP. GOT MARRIED.", "EVERY TOY WENT TO THEIR KID.", 6.5, 7.6, 11.1)
    captions(ctx, t, "BUT THEIR DAUGHTER", "HAD BEEN LISTENING.", 11.8, 12.4, 14.3)
    captions(ctx, t, "CHRISTMAS EVE.", "TWO SMALL BOXES.", 14.6, 15.2, 16.9)
    a6 = sstep(17.8, 18.2, t) * (1 - sstep(20.0, 20.4, t))
    atext(ctx, "THE EXACT TOYS. 48 YEARS LATE.", FW / 2, 380, 62, hexc('#ffd27a'), a6)
    captions(ctx, t, "AND FOR ONE MINUTE,", "THEY WERE KIDS AGAIN.", 20.5, 21.5, 24.3)
    if t > THESIS:
        thesis(ctx, t, THESIS + 0.1, "IT'S NEVER TOO LATE TO GIVE", "SOMEONE THEIR", "CHILDHOOD BACK.", "Tag someone who deserves a gift this year.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
