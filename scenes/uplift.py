from kit import *

# ONE LAST LIFT – 2012: every evening a toddler runs to the front door with one word: "UP!" and his dad
# swings him onto his shoulders so he can touch the paper star above his bedroom door. Every year a pencil
# line on the door frame climbs higher and the lift gets shorter (shoulders, a spin, a bear hug), until at
# 14 he says "Dad... I'm too big." Nobody knew which lift was the last. 2048: the old dad sits in a
# wheelchair behind a crowd and can't see his granddaughter's first parade. His son kneels: "Your turn. UP!"
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ul', 15.0)
FLOOR = 1400
UD = 56                                   # dad
DADC = hexc('#4f6f9a'); DAD_H = hexc('#3a2418')
KIDC = hexc('#e9873b'); KID_H = hexc('#6a3e1e')
JAMB = 322                                # right edge of the bedroom door frame (growth chart)
DOOR_TOP = FLOOR - 268
STAR = (262, DOOR_TOP - 34)
FRONT = (860, 980)                        # front door x0, x1
DOOR_OPEN = 0.3
RUN = 1.0
SAY_UP = 1.5
SWING0, SWING1 = 2.4, 3.2
TOUCH = 3.6
ERAS = [6.2, 8.0, 9.8, 11.6]
YEARS = ['2012', '2015', '2018', '2021', '2024']
KU = [30, 35, 41, 47, 53]                 # kid size per era (index 0 = 2012)
ASK = 11.9; TOO = 12.9; LOWER = 13.6; LEAVE = 14.2; TOUCHMARK = 14.9
PARADE = 15.8
SAY2 = 18.8
LIFT0, LIFT1 = 20.2, 21.3
SEE = 21.7
MEMORY = 23.2
THESIS = 25.2
WALLS = ['#e8d6b4', '#d9e2c6', '#cbd8e6', '#e6cfc4', '#d6cfe0']

def fig(x, ground, u, f, coat, hair, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def hair_col(n):
    return mixc(DAD_H, GREY, [0.0, 0.08, 0.18, 0.32, 0.48][n])

SITP = dict(lean=0.0, head=0.0, bl=(1.2, 0.5), fl=(1.3, 0.6), ba=(-0.12, 0.2), fa=(0.12, 0.25))
DANGLE = dict(lean=0.0, head=0.0, bl=(-0.25, 0.5), fl=(0.2, 0.7), ba=(-0.12, 0.2), fa=(0.12, 0.25))
CROUCH = dict(lean=0.18, head=0.1, bl=(-0.05, 1.55), fl=(1.35, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))

# ------------------------------------------------------------------ hallway set
def paper_star(ctx, x, y, r, lit, t):
    if lit > 0: glow(ctx, x, y, r * 3.2, hexc('#ffe27a'), 0.6 * lit)
    star(ctx, x, y, r, mixc(hexc('#f2c84b'), hexc('#fff3b0'), lit))
    star(ctx, x, y, r * 0.45, hexc('#ffffff'), 0.5)

def growth_marks(ctx, upto, t, fresh_t=None):
    """pencil lines on the door frame, one per year"""
    for i in range(upto + 1):
        h = 4.06 * KU[i] + 8
        y = FLOOR - h
        a = 1.0
        if i == upto and fresh_t is not None: a = sstep(fresh_t, fresh_t + 0.4, t)
        line(ctx, [(JAMB - 30, y), (JAMB - 2, y)], 3.2, hexc('#3a3a46'), 0.9 * a)
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(17)
        ex = ctx.text_extents(YEARS[i]); ctx.move_to(JAMB - 36 - ex[2], y + 6); setc(ctx, hexc('#3a3a46'), 0.85 * a); ctx.show_text(YEARS[i])

def hallway(ctx, n, t, door_open=0.0):
    wall = hexc(WALLS[n])
    vgrad(ctx, 400, FLOOR, wall, mixc(wall, hexc('#000000'), 0.14), -300, 1400)
    # wainscot
    rect(ctx, -300, FLOOR - 120, 1700, 120, mixc(wall, hexc('#ffffff'), 0.35))
    rect(ctx, -300, FLOOR - 124, 1700, 8, mixc(wall, hexc('#5a3e28'), 0.4))
    for k in range(16): rect(ctx, -300 + k * 110, FLOOR - 116, 3, 116, mixc(wall, hexc('#000000'), 0.15))
    # floor
    rect(ctx, -300, FLOOR, 1700, 700, hexc('#9a6a42'))
    for k in range(9): rect(ctx, -300, FLOOR + 26 + k * 64, 1700, 4, hexc('#000000'), 0.12)
    rect(ctx, -300, FLOOR - 10, 1700, 12, hexc('#5a3a22'))
    # bedroom doorway (left) with the growth-chart jamb
    rect(ctx, 150, DOOR_TOP, JAMB - 150, FLOOR - DOOR_TOP, hexc('#2a2440'))
    glow(ctx, 210, FLOOR - 60, 70, hexc('#ffd27a'), 0.35)          # night light in his room
    rect(ctx, 136, DOOR_TOP - 14, JAMB - 122, 14, hexc('#f4efe6'))
    rect(ctx, 136, DOOR_TOP, 14, FLOOR - DOOR_TOP, hexc('#f4efe6'))
    rect(ctx, JAMB - 14, DOOR_TOP, 14, FLOOR - DOOR_TOP, hexc('#f4efe6'))
    rect(ctx, JAMB + 2, DOOR_TOP - 14, 50, FLOOR - DOOR_TOP + 14, hexc('#ffffff'), 0.25)   # chart strip
    # family photos (one more each era)
    for k in range(n + 1):
        px = 545 + k * 58; py = 1086
        rect(ctx, px, py, 50, 60, hexc('#5a3e28')); rect(ctx, px + 5, py + 5, 40, 50, hexc(['#9fd3ff', '#ffd9a0', '#c6e6b0', '#ffc0c8', '#d0c0f0'][k]))
        circle(ctx, px + 18, py + 26, 6, HEAD); circle(ctx, px + 32, py + 30, 4 + k * 0.8, HEAD)
    # coat hook with dad's work bag
    line(ctx, [(760, 1100), (800, 1100)], 6, hexc('#5a3e28'))
    rrect(ctx, 770, 1108, 30, 60, 8, hexc('#6a4a32'))
    # front door (right)
    rect(ctx, FRONT[0] - 14, DOOR_TOP - 14, FRONT[1] - FRONT[0] + 28, FLOOR - DOOR_TOP + 14, hexc('#f4efe6'))
    rect(ctx, FRONT[0], DOOR_TOP, FRONT[1] - FRONT[0], FLOOR - DOOR_TOP, hexc('#ff9a5a'))
    rect(ctx, FRONT[0], DOOR_TOP, FRONT[1] - FRONT[0], (FLOOR - DOOR_TOP) * 0.6, hexc('#ffc07a'))
    dw = (FRONT[1] - FRONT[0]) * (1 - 0.8 * door_open)
    rect(ctx, FRONT[1] - dw, DOOR_TOP, dw, FLOOR - DOOR_TOP, hexc('#7a4a30'))
    if dw > 30: circle(ctx, FRONT[1] - dw + 16, FLOOR - 130, 6, hexc('#d9a441'))
    if door_open > 0:
        warmglow(ctx, FRONT[0], FLOOR - 120, 360, 0.18 * door_open)
    # paper star above the bedroom door
    lit = 0.0
    if n == 0: lit = sstep(TOUCH, TOUCH + 0.3, t)
    elif n == 1: lit = 1.0
    paper_star(ctx, STAR[0], STAR[1], 24, lit, t)

# ------------------------------------------------------------------ lifts
def shoulder_hip(dsk, ku):
    f = dsk['f']; u = dsk['u']; sh = dsk['sh']
    return (sh[0] - f * 0.12 * u, sh[1] - 0.98 * u)

def kid_fig(x, ku, f, n, **kw):
    d = fig(x, FLOOR, ku, f, KIDC, ('short', KID_H), headr=1.22 if n == 0 else (1.08 if n < 3 else 1.0), mouth='smile', brow='up')
    d.update(kw); return d

def draw_on_shoulders(ctx, t, dad, ku, n, p=1.0, from_hip=None, arms_up=False):
    """dad dict (not drawn yet). p: 0 = kid standing at from_hip, 1 = on shoulders"""
    dsk = skeleton(dad)
    hip1 = shoulder_hip(dsk, ku)
    if p < 1 and from_hip is not None:
        q = eio(p)
        hip = lerp2(from_hip, hip1, q); hip = (hip[0], hip[1] - math.sin(math.pi * q) * 60)
        pose = lerp_pose(dict(STAND), SITP, q)
    else:
        hip = hip1; pose = dict(SITP)
        bob = math.sin(t * 6) * 3; hip = (hip[0], hip[1] + bob)
    kid = kid_fig(0, ku, dad['f'], n, hip=hip, pose=pose, mouth='o' if p < 1 else 'smile')
    ksk = skeleton(kid)
    if arms_up:
        kid['fa_t'] = (lambda sk: (STAR[0] + 8, STAR[1] + 18))
        kid['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.4 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
    elif p >= 1:
        kid['fa_t'] = (lambda sk: (dsk['head'][0] + dsk['f'] * dsk['hr'] * 0.5, dsk['head'][1] - dsk['hr'] * 0.6))
        kid['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.3 * sk['u'], sk['sh'][1] - 1.25 * sk['u']))
    else:
        kid['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] - 1.1 * sk['u']))
        kid['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.5 * sk['u'], sk['sh'][1] - 1.1 * sk['u']))
    if p < 1:
        ap = ksk['sh']
        dad['fa_t'] = (lambda sk: (ap[0] + sk['f'] * 6, ap[1] + 10)); dad['ba_t'] = (lambda sk: (ap[0] - sk['f'] * 6, ap[1] + 14))
    else:
        kh = ksk['hip']; fk = dad['f']; ff = ksk['fl'][1]
        dad['fa_t'] = (lambda sk: (ff[0], ff[1] - 3)); dad['ba_t'] = (lambda sk: (kh[0] - fk * 0.6 * ku, kh[1] + 6))
    draw_figure(ctx, alive(kid, t, 4))
    s = draw_figure(ctx, alive(dad, t, 1))
    return s, ksk

def era_scene(ctx, t, n, a, cache):
    """one year in the hallway; n = 1..4 (2015 .. 2024)"""
    if a <= 0: return
    hc = hair_col(n); ku = KU[n]
    if n == 1:   # 2015: still on the shoulders, both laughing
        dad = fig(470, FLOOR, UD, -1, DADC, ('short', hc), alpha=a, mouth='o' if int(t * 4) % 2 else 'smile', brow='up',
                  pose=dict(walk_pose(t * 6, amp=0.35), lean=0.02))
        dad['x'] = 470 + 20 * math.sin(t * 2.2)
        draw_on_shoulders(ctx, t, dad, ku, n, arms_up=False)
    elif n == 2:   # 2018: a spin-hug, dad already puffing
        sw = math.sin(t * 5)
        dad = fig(480, FLOOR, UD, -1 if sw > 0 else 1, DADC, ('short', hc), alpha=a, mouth='o', brow='up', pose=dict(STAND, lean=-0.06))
        dsk = skeleton(dad); f = dad['f']
        hip = (dsk['hip'][0] + f * 0.62 * UD, dsk['hip'][1] - 0.5 * UD)
        kid = kid_fig(0, ku, -f, n, hip=hip, pose=dict(DANGLE), alpha=a, mouth='o')
        ksk = skeleton(kid)
        kid['fa_t'] = (lambda sk: (dsk['sh'][0], dsk['sh'][1] - 6)); kid['ba_t'] = (lambda sk: (dsk['sh'][0] + f * 10, dsk['sh'][1] + 4))
        dad['fa_t'] = (lambda sk: (ksk['sh'][0] + f * 0.25 * ku, ksk['sh'][1] + 12)); dad['ba_t'] = (lambda sk: (ksk['hip'][0] + f * 0.2 * ku, ksk['hip'][1] - 10))
        draw_figure(ctx, alive(kid, t, 4)); s = draw_figure(ctx, alive(dad, t, 1))
        sweat(ctx, s, t, a)
    elif n == 3:   # 2021: a bear hug, feet barely off the floor
        dad = fig(500, FLOOR, UD, 1, DADC, ('short', hc), alpha=a, mouth='o', brow='sad', pose=dict(STAND, lean=-0.12, bl=(-0.18, 0.1), fl=(0.18, 0.1)))
        dsk = skeleton(dad)
        lift = 10 + 6 * abs(math.sin(t * 3))
        kid = kid_fig(0, ku, -1, n, hip=(dsk['hip'][0] + 0.7 * UD, dsk['hip'][1] - lift + 8), pose=dict(DANGLE, lean=0.15), alpha=a, mouth='smile', brow='flat')
        ksk = skeleton(kid)
        kid['fa_t'] = (lambda sk: (dsk['sh'][0] + 6, dsk['sh'][1] + 8)); kid['ba_t'] = (lambda sk: (dsk['sh'][0] + 16, dsk['sh'][1] - 4))
        dad['fa_t'] = (lambda sk: (ksk['sh'][0] - 4, ksk['sh'][1] + 18)); dad['ba_t'] = (lambda sk: (ksk['hip'][0] - 6, ksk['hip'][1] - 30))
        draw_figure(ctx, alive(kid, t, 4)); s = draw_figure(ctx, alive(dad, t, 1))
        sweat(ctx, s, t, a); sweat(ctx, s, t + 0.5, a)
    else:   # 2024: "Dad... I'm too big."
        k = t - ERAS[3]
        tx = 600
        if t > LEAVE: tx = kf(t, [(LEAVE, 600), (LEAVE + 1.4, 230)])
        teen_walk = LEAVE < t < LEAVE + 1.4
        teen = kid_fig(tx, ku, -1 if (t > LEAVE or t < ASK) else -1, n, alpha=a * (1 - sstep(LEAVE + 1.0, LEAVE + 1.4, t)),
                       mouth='flat' if t < TOO else ('o' if t < TOO + 0.9 and int(t * 7) % 2 else 'smile'), brow='flat',
                       pose=walk_pose(t * 7, amp=0.7) if teen_walk else dict(STAND, head=0.15 if t < ASK + 0.3 else 0.0))
        teen['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        tsk = draw_figure(ctx, alive(teen, t, 4))
        ta = teen['alpha']
        # headphones + phone
        hx, hy = tsk['head']; hr = tsk['hr']
        ctx.new_path(); ctx.arc(hx, hy, hr * 1.1, math.pi * 1.05, math.pi * 1.95); ctx.set_line_width(hr * 0.16); setc(ctx, hexc('#222632'), ta); ctx.stroke()
        rrect(ctx, hx - hr * 0.35, hy - hr * 0.2, hr * 0.32, hr * 0.5, 4, hexc('#222632'), ta)
        h = tsk['hand_f']; rrect(ctx, h[0] - 8, h[1] - 26, 16, 26, 3, hexc('#9fd3ff'), ta)
        cache['teen'] = tsk
        # dad
        if t < TOUCHMARK - 0.6:
            dx = 450
            open_k = sstep(ASK, ASK + 0.4, t) * (1 - sstep(LOWER, LOWER + 0.6, t))
            dad = fig(dx, FLOOR, UD, 1, DADC, ('short', hc), alpha=a, mouth='smile', brow='up' if t < TOO else 'sad')
            dad['fa_t'] = (lambda sk: (sk['sh'][0] + lerp(0.25, 1.1, open_k) * sk['u'], sk['sh'][1] + lerp(1.3, -0.3, open_k) * sk['u']))
            dad['ba_t'] = (lambda sk: (sk['sh'][0] + lerp(0.1, 0.5, open_k) * sk['u'], sk['sh'][1] + lerp(1.35, -0.55, open_k) * sk['u']))
            if t > LEAVE: dad['f'] = -1; dad['pose'] = dict(STAND, head=0.1)
        else:   # he walks to the door frame and touches the lowest pencil line
            dx = kf(t, [(TOUCHMARK - 0.6, 450), (TOUCHMARK, 400)])
            dad = fig(dx, FLOOR, UD, -1, DADC, ('short', hc), alpha=a, mouth='smile', brow='sad',
                      pose=walk_pose(t * 6, amp=0.5) if t < TOUCHMARK else dict(STAND, lean=0.32, head=0.15))
            m0 = FLOOR - (4.06 * KU[0] + 8)
            r = sstep(TOUCHMARK, TOUCHMARK + 0.6, t)
            dad['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.3 * sk['u'], JAMB - 14, r), lerp(sk['sh'][1] + 1.2 * sk['u'], m0, r)))
        s = draw_figure(ctx, alive(dad, t, 1))
        cache['dad'] = s
        if t > TOUCHMARK + 0.6:
            glow(ctx, JAMB - 16, FLOOR - (4.06 * KU[0] + 8), 50, hexc('#ffe27a'), 0.5 * sstep(TOUCHMARK + 0.6, TOUCHMARK + 1.0, t))

def scene_2012(ctx, t, cache):
    hallway(ctx, 0, t, sstep(DOOR_OPEN, DOOR_OPEN + 0.5, t))
    growth_marks(ctx, 0, t)
    hc = hair_col(0)
    # dad comes in through the front door, puts the bag down
    dxk = [(DOOR_OPEN + 0.2, 900), (RUN + 0.5, 520)]
    dx = kf(t, dxk)
    walking = DOOR_OPEN + 0.2 < t < RUN + 0.5
    dad = fig(dx, FLOOR, UD, -1, DADC, ('short', hc), alpha=sstep(DOOR_OPEN + 0.1, DOOR_OPEN + 0.4, t), mouth='smile', brow='up',
              pose=walk_pose(t * 6, amp=0.6) if walking else dict(STAND))
    if t > SAY_UP + 0.3:
        dad['mouth'] = 'o' if t < SWING1 else 'smile'
    # toddler runs from the bedroom
    kx = kf(t, [(RUN, 240), (RUN + 0.7, 420)])
    if t < SWING0:
        kid = kid_fig(kx, KU[0], 1, 0, pose=run_pose(t * 9) if RUN < t < RUN + 0.7 else dict(STAND), mouth='o' if t > SAY_UP else 'smile')
        if t > SAY_UP:   # arms up: "UP!"
            kid['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
            kid['ba_t'] = (lambda sk: (sk['sh'][0] - 0.1 * sk['u'], sk['sh'][1] - 1.35 * sk['u']))
            kid['pose'] = dict(STAND, head=-0.2)
        if t > SAY_UP + 0.4 and t < SWING0:   # dad crouches a little and takes him under the arms
            c = sstep(SAY_UP + 0.4, SWING0, t)
            dad['pose'] = lerp_pose(dict(STAND), dict(STAND, lean=0.35, head=0.15, bl=(-0.25, 0.6), fl=(0.35, 0.7)), c)
            ksk0 = skeleton(kid); ap = ksk0['sh']
            dad['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.2 * sk['u'], ap[0] + 6, c), lerp(sk['sh'][1] + 1.3 * sk['u'], ap[1] + 10, c)))
            dad['ba_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.1 * sk['u'], ap[0] - 6, c), lerp(sk['sh'][1] + 1.3 * sk['u'], ap[1] + 14, c)))
        ksk = draw_figure(ctx, alive(kid, t, 4))
        s = draw_figure(ctx, alive(dad, t, 1))
        cache['kid'] = ksk; cache['dad'] = s
    else:
        # standing hip of the kid at SWING0 (for the arc)
        k0 = skeleton(kid_fig(420, KU[0], 1, 0)); fh = k0['hip']
        # dad straightens and steps under the star during the swing
        p = clamp((t - SWING0) / (SWING1 - SWING0))
        dad['x'] = kf(t, [(SWING0, 520), (TOUCH, 330)])
        dad['pose'] = lerp_pose(dict(STAND, lean=0.35, head=0.15, bl=(-0.25, 0.6), fl=(0.35, 0.7)), dict(STAND), eio(p)) if p < 1 else \
            (walk_pose(t * 6, amp=0.4) if t < TOUCH else dict(STAND, head=-0.12))
        s, ksk = draw_on_shoulders(ctx, t, dad, KU[0], 0, p=p, from_hip=fh, arms_up=t > TOUCH - 0.3)
        cache['kid'] = ksk; cache['dad'] = s
        if TOUCH < t < TOUCH + 1.0:
            q = (t - TOUCH) / 1.0
            for k in range(10):
                ang = k / 10 * 6.283
                star(ctx, STAR[0] + math.cos(ang) * 80 * eout(q), STAR[1] + math.sin(ang) * 60 * eout(q), 9 * (1 - q), hexc('#fff3c4'), 1 - q)

def era_k(t):
    n = 0
    for i, e in enumerate(ERAS):
        if t >= e: n = i
    return n + 1, sstep(ERAS[n], ERAS[n] + 0.15, t)

def scene_montage(ctx, t, cache):
    n, k = era_k(t)
    hallway(ctx, n, t)
    growth_marks(ctx, n, t, fresh_t=ERAS[n - 1] + 0.3)
    if k < 1 and n > 1: era_scene(ctx, t, n - 1, 1 - k, cache)
    era_scene(ctx, t, n, k if n > 1 else 1.0, cache)

# ------------------------------------------------------------------ 2048 parade
PG = 1150                  # parade street (far)
CG = 1330                  # crowd (middle)
CHAIR_X = 450
SON_X = 600
OLDC = hexc('#7a6a8a'); SONC = hexc('#e9873b')
GD_X0 = 760

def street(ctx, t):
    vgrad(ctx, 400, 1000, hexc('#8fc8f0'), hexc('#d6ecf8'), -300, 1400)
    # buildings
    rnd = random.Random(3)
    x = -200
    while x < 1300:
        w = rnd.randint(150, 240); h = rnd.randint(300, 460)
        col = hexc(rnd.choice(['#d98a6a', '#e6c07a', '#9fb7d0', '#c9a3c0', '#a8c99a']))
        rect(ctx, x, PG - 20 - h, w - 8, h, col)
        for wy in range(int(PG - h), int(PG - 80), 70):
            for wx in range(x + 20, x + w - 40, 52): rect(ctx, wx, wy, 28, 38, hexc('#fff7e0'), 0.75)
        x += w
    # bunting
    for row, y0 in enumerate((760, 860)):
        pts = [(lerp(-200, 1300, i / 24), y0 + 26 * math.sin(i / 24 * math.pi * 3 + row)) for i in range(25)]
        line(ctx, pts, 2, hexc('#5a5a6a'), 0.8)
        for i, (px, py) in enumerate(pts[:-1]):
            ctx.new_path(); ctx.move_to(px, py); ctx.line_to(px + 30, py + 2); ctx.line_to(px + 14, py + 34); ctx.close_path()
            setc(ctx, hexc(['#e0263a', '#ffd23a', '#3d7cc4', '#4caf6a'][(i + row) % 4])); ctx.fill()
    rect(ctx, -300, PG - 20, 1700, 60, hexc('#8a8a96'))
    rect(ctx, -300, PG + 40, 1700, 600, hexc('#b8b0a0'))
    rect(ctx, -300, FLOOR, 1700, 600, hexc('#a89c88'))
    rect(ctx, -300, FLOOR - 6, 1700, 8, hexc('#7a6e5c'))

def marcher(ctx, t, x, i, col, a=1.0, prop='drum', u=30, wave=0.0, hat='#e0263a'):
    d = fig(x, PG, u, -1, hexc(col), ('pony' if i % 2 == 0 else 'short', hexc('#3a2418')), skirt=i % 2 == 0, alpha=a,
            pose=walk_pose(t * 6 + i, amp=0.5) if wave <= 0 else dict(STAND, head=0.05), mouth='smile', brow='up')
    if prop == 'drum':
        d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.6 * sk['u'] + 6 * math.sin(t * 12 + i)))
    if wave > 0:
        wv = math.sin(t * 10) * 0.3
        d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.5 + wv) * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
        d['f'] = 1; d['mouth'] = 'o'
    s = draw_figure(ctx, alive(d, t, i))
    hx, hy = s['head']; hr = s['hr']
    rrect(ctx, hx - hr * 0.8, hy - hr * 1.7, hr * 1.6, hr * 0.95, 3, hexc(hat), a)
    rect(ctx, hx - hr * 1.0, hy - hr * 0.82, hr * 2.0, hr * 0.18, hexc('#1a1a1a'), a)
    if prop == 'drum':
        hip = s['hip']; rrect(ctx, hip[0] - 22, hip[1] - 26, 44, 34, 6, hexc('#f4f0e6'), a)
        line(ctx, [(hip[0] - 22, hip[1] - 26), (hip[0] + 22, hip[1] + 8)], 2, hexc('#e0263a'), a)
    elif prop == 'flag':
        h = s['hand_b'] if wave <= 0 else s['hand_b']
        fd = -s['f']; top = h[1] - 135
        line(ctx, [(h[0], h[1] + 10), (h[0], top)], 4, hexc('#6a4a32'), a)
        ctx.new_path(); ctx.move_to(h[0], top); ctx.line_to(h[0] + fd * 50, top + 13); ctx.line_to(h[0], top + 28); ctx.close_path(); setc(ctx, hexc('#ffd23a'), a); ctx.fill()
        star(ctx, h[0] + fd * 15, top + 13, 7, hexc('#e0263a'), a)
    return s

def gd_x(t):
    x = GD_X0 - (t - PARADE) * 64
    if t > SEE: x = GD_X0 - (SEE - PARADE) * 64
    return x

def parade(ctx, t, cache):
    off = (min(t, SEE) - PARADE) * 64
    gx = gd_x(t)
    for i, base in enumerate([460, 560, 900, 1150]):
        x = base - off
        if -120 < x < 1250: marcher(ctx, t, x, i, ['#3d7cc4', '#4caf6a', '#3d7cc4', '#4caf6a'][i], prop='drum')
    # the granddaughter (yellow uniform, flag with a star)
    wave = 1.0 if t > SEE else 0.0
    if t > SEE: glow(ctx, gx, PG - 60, 90, hexc('#fff0a0'), 0.45 * sstep(SEE, SEE + 0.4, t))
    s = marcher(ctx, t, gx, 4, '#ffc93a', prop='flag', u=32, wave=wave, hat='#e0263a')
    cache['gd'] = s
    if t > SEE:
        for k in range(5):
            ph = ((t - SEE) * 0.5 + k / 5) % 1
            p = bez((gx + 10, PG - 120), (CHAIR_X + 40, 1110), ph, 40)
            heart(ctx, p[0], p[1], 11, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(SEE, SEE + 0.5, t))

def crowd(ctx, t):
    rnd = random.Random(21)
    cols = ['#3a3f5a', '#4a3a4a', '#2f4a4a', '#4a4a3a', '#3a3a3a']
    for k in range(11):
        x = -60 + k * 112 + rnd.uniform(-14, 14); h = rnd.uniform(120, 142)
        c = hexc(cols[k % 5])
        sway = 3 * math.sin(t * 1.5 + k)
        rrect(ctx, x - 40 + sway, CG - h + 30, 80, h, 28, c)
        circle(ctx, x + sway, CG - h + 4, 26, c)
        ctx.new_path(); ctx.arc(x + sway, CG - h + 4, 26, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#ffffff'), 0.18); ctx.stroke()
        if k in (2, 6, 9):   # phones held up
            px = x + 30 + sway; py = CG - h - 50
            line(ctx, [(x + 30 + sway, CG - h + 40), (px, py + 20)], 12, c)
            rrect(ctx, px - 12, py - 20, 24, 38, 4, hexc('#9fd3ff'), 0.9)

def wheelchair(ctx, x, a=1.0):
    met = hexc('#9aa3b2'); dk = hexc('#2a2e3a')
    ctx.new_path(); ctx.arc(x - 10, FLOOR - 58, 56, 0, 6.3); ctx.set_line_width(7); setc(ctx, dk, a); ctx.stroke()
    for k in range(6):
        ang = k / 6 * math.pi
        line(ctx, [(x - 10 - 50 * math.cos(ang), FLOOR - 58 - 50 * math.sin(ang)), (x - 10 + 50 * math.cos(ang), FLOOR - 58 + 50 * math.sin(ang))], 2, met, a)
    circle(ctx, x + 56, FLOOR - 14, 14, dk, a)
    line(ctx, [(x - 40, FLOOR - 80), (x + 40, FLOOR - 80)], 10, hexc('#3a4a6a'), a)          # seat
    line(ctx, [(x - 40, FLOOR - 80), (x - 52, FLOOR - 190)], 9, hexc('#3a4a6a'), a)         # back
    line(ctx, [(x - 52, FLOOR - 190), (x - 76, FLOOR - 196)], 7, met, a)                    # handle
    line(ctx, [(x + 40, FLOOR - 80), (x + 60, FLOOR - 22)], 6, met, a)                      # footrest
    line(ctx, [(x + 52, FLOOR - 22), (x + 80, FLOOR - 22)], 6, met, a)

CARRY = dict(lean=-0.3, head=0.3, bl=(1.35, 1.45), fl=(1.45, 1.5), ba=(-0.12, 0.2), fa=(0.12, 0.25))
CHAIRSIT = dict(lean=0.05, head=0.0, bl=(1.45, 1.5), fl=(1.5, 1.55), ba=(0.4, 0.6), fa=(0.5, 0.8))

def people_2048(ctx, t, cache):
    ctx.save(); ctx.translate(CHAIR_X, 0); ctx.scale(-1, 1); ctx.translate(-CHAIR_X, 0)   # chair faces left
    wheelchair(ctx, CHAIR_X); ctx.restore()
    # son: behind the chair, then crouches at its side, then stands with his dad in his arms
    if t < SAY2 - 0.6:
        sp = dict(STAND, head=-0.1); sx = SON_X
        hold = True
    elif t < LIFT0:
        c = sstep(SAY2 - 0.6, SAY2, t)
        sp = lerp_pose(dict(STAND), CROUCH, c); sx = lerp(SON_X, SON_X - 40, c); hold = False
    else:
        sp = lerp_pose(CROUCH, dict(STAND, lean=-0.08), sstep(LIFT0, LIFT1, t)); sx = SON_X - 40 - 20 * sstep(LIFT0, LIFT1, t); hold = False
    son = fig(sx, FLOOR, 58, -1, SONC, ('short', hexc('#3a2418')), mouth='smile', brow='up', pose=sp)
    if hold:
        son['fa_t'] = (CHAIR_X + 70, FLOOR - 196); son['ba_t'] = (CHAIR_X + 78, FLOOR - 192)
    ssk = skeleton(son)
    seat_hip = (CHAIR_X - 4, FLOOR - 88)
    carry_hip = (ssk['sh'][0] - 0.85 * 58, ssk['sh'][1] - 0.5 * 58)
    lk = sstep(LIFT0, LIFT1, t)
    hip = lerp2(seat_hip, carry_hip, eio(lk)) if t > LIFT0 else seat_hip
    pose = lerp_pose(CHAIRSIT, CARRY, eio(lk)) if t > LIFT0 else dict(CHAIRSIT)
    old = fig(0, FLOOR, 54, -1, OLDC, ('short', GREY), hip=hip, pose=pose, glasses=True, mouth='flat', brow='sad')
    if PARADE + 1.0 < t < SAY2 - 0.4:   # straining to see over the crowd
        old['pose'] = dict(pose, lean=0.12 + 0.05 * math.sin(t * 2), head=-0.4)
        old['hip'] = (hip[0], hip[1] - 4 - 4 * abs(math.sin(t * 2)))
    if t > SAY2: old['brow'] = 'up'; old['mouth'] = 'smile'
    if t > SEE: old['mouth'] = 'o' if t < SEE + 1.2 else 'smile'
    osk = skeleton(old)
    if t > LIFT0:
        old['ba_t'] = (lambda sk: (ssk['sh'][0] + 10, ssk['sh'][1] - 4))       # arm around his son's neck
        if t > SEE:
            wv = math.sin(t * 9) * 0.25
            old['fa_t'] = (lambda sk: (sk['sh'][0] - (0.55 + wv) * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
        son['fa_t'] = (lambda sk: (osk['fl'][0][0] + 4, osk['fl'][0][1] + 8))
        son['ba_t'] = (lambda sk: (lerp(osk['hip'][0], osk['sh'][0], 0.5) + 4, lerp(osk['hip'][1], osk['sh'][1], 0.5) + 6))
        s_old = draw_figure(ctx, alive(old, t, 1))
        s_son = draw_figure(ctx, alive(son, t, 2))
    else:
        if t > SAY2 - 0.6: son['fa_t'] = (lambda sk: (osk['fl'][0][0] - 2, osk['fl'][0][1] - 6))   # hand on his knee
        s_old = draw_figure(ctx, alive(old, t, 1))
        s_son = draw_figure(ctx, alive(son, t, 2))
    cache['old'] = s_old; cache['son'] = s_son
    if t > SEE + 0.8: tear_drops(ctx, s_old, t - SEE - 0.8, rate=1.0)

def scene_2048(ctx, t, cache):
    street(ctx, t)
    parade(ctx, t, cache)
    crowd(ctx, t)
    people_2048(ctx, t, cache)

# ------------------------------------------------------------------ memory bubble (2012 shoulders)
def memory(ctx, t, tip):
    a = sstep(MEMORY, MEMORY + 0.4, t) * (1 - sstep(THESIS - 0.3, THESIS, t))
    if a <= 0: return
    cx, cy, r = 830, 830, 150
    for k, rr in enumerate([14, 9]):
        circle(ctx, lerp(tip[0], cx, 0.35 + 0.25 * k), lerp(tip[1], cy, 0.35 + 0.25 * k), rr, hexc('#fff3d0'), a)
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.3); ctx.clip()
    ctx.translate(cx, cy); ctx.scale(0.62, 0.62); ctx.translate(-330, -(FLOOR - 170))
    hallway(ctx, 0, TOUCH + 1.0)
    dad = fig(330, FLOOR, UD, -1, DADC, ('short', DAD_H), mouth='smile', brow='up', pose=dict(STAND, head=-0.12))
    draw_on_shoulders(ctx, t, dad, KU[0], 0, arms_up=True)
    ctx.restore()
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.3); setc(ctx, hexc('#e0b060'), 0.22 * a); ctx.fill(); ctx.restore()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.3); ctx.set_line_width(7); setc(ctx, hexc('#fff3d0'), a); ctx.stroke()
    if a < 1:   # fade-in: cover with the background tone
        pass
    label(ctx, "2012", cx, cy + r - 18, 30, '#fff3d0', a, bg='#6a3a1a')

# ------------------------------------------------------------------ camera + frame
def C(t, z, x, F):   # keyframe by zoom, centre x and the screen y where the floor should sit
    return (t, z, x, FLOOR - (F - 1060) / z)
CAM1 = [C(0, 2.2, 790, 1420), C(RUN - 0.2, 2.2, 760, 1420), C(RUN + 0.6, 2.25, 520, 1420), C(SWING0, 2.25, 480, 1420), C(TOUCH, 2.2, 360, 1430), C(ERAS[0], 2.2, 380, 1430)]
CAM2 = [C(ERAS[0], 2.15, 440, 1420), C(PARADE, 2.15, 430, 1420)]
CAM3 = [C(PARADE, 1.9, 560, 1430), C(SAY2 - 0.6, 1.95, 530, 1430), C(SAY2 + 0.4, 2.1, 520, 1440), C(LIFT0, 2.1, 520, 1440), C(LIFT1 + 0.2, 1.95, 520, 1430),
        C(THESIS, 1.9, 530, 1430), C(30, 1.85, 530, 1430)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.03, 0.03, 0.06); ctx.paint()
    CC = CAM1 if t < ERAS[0] else (CAM2 if t < PARADE else CAM3)
    z, cx, cy = cam(CC, t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < ERAS[0]: scene_2012(ctx, t, cache)
    elif t < PARADE: scene_montage(ctx, t, cache)
    else: scene_2048(ctx, t, cache)
    ctx.restore()
    if t < ERAS[0]: rect(ctx, 0, 0, FW, FH, hexc('#c8a060'), 0.10)
    for tc in (ERAS[0], PARADE):
        d = 1 - clamp(abs(t - tc) / 0.25)
        if d > 0: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.85 * d)
    bubbles = []
    if SAY_UP < t < SWING0 + 0.2 and 'kid' in cache:
        bubbles.append((cache['kid']['head'], ["UP!"], sstep(SAY_UP, SAY_UP + 0.15, t) * (1 - sstep(SWING0, SWING0 + 0.2, t)), False))
    if ASK < t < TOO and 'dad' in cache:
        bubbles.append((cache['dad']['head'], ["Up?"], sstep(ASK + 0.2, ASK + 0.35, t) * (1 - sstep(TOO - 0.2, TOO, t)), False))
    if TOO < t < LEAVE + 0.2 and 'teen' in cache:
        bubbles.append((cache['teen']['head'], ["Dad...", "I'm too big."], sstep(TOO, TOO + 0.15, t) * (1 - sstep(LEAVE, LEAVE + 0.2, t)), False))
    if PARADE + 1.4 < t < SAY2 - 0.4 and 'old' in cache:
        bubbles.append((cache['old']['head'], ["Where is she?"], sstep(PARADE + 1.4, PARADE + 1.6, t) * (1 - sstep(SAY2 - 0.6, SAY2 - 0.4, t)), True))
    if SAY2 < t < LIFT0 + 0.4 and 'son' in cache:
        bubbles.append((cache['son']['head'], ["Your turn, Dad.", "UP!"], sstep(SAY2, SAY2 + 0.15, t) * (1 - sstep(LIFT0 + 0.2, LIFT0 + 0.4, t)), False))
    if SEE + 0.1 < t < MEMORY and 'gd' in cache:
        bubbles.append((cache['gd']['head'], ["GRANDPA!"], sstep(SEE + 0.1, SEE + 0.25, t) * (1 - sstep(MEMORY - 0.2, MEMORY, t)), False))
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    if t > MEMORY and 'old' in cache:
        X, Y = M(*cache['old']['head']); memory(ctx, t, (X - 40, Y - 40))
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # year tags
    if t < ERAS[0]: label(ctx, "2012", 540, 570, 46, '#fff3d0', sstep(0.0, 0.3, t) * (1 - sstep(ERAS[0] - 0.4, ERAS[0] - 0.1, t)), bg='#6a3a1a')
    elif t < PARADE:
        n, k = era_k(t); label(ctx, YEARS[n], 540, 570, 46, '#fff3d0', 1 - sstep(PARADE - 0.4, PARADE - 0.1, t), bg='#2a3a72')
    elif t < SAY2: label(ctx, "2048", 540, 570, 46, '#fff3d0', sstep(PARADE, PARADE + 0.3, t) * (1 - sstep(SAY2 - 0.4, SAY2 - 0.1, t)), bg='#8e1b2a')
    # captions (top band only)
    captions(ctx, t, "EVERY NIGHT HE MET DAD AT THE DOOR...", "...WITH ONE WORD.", 0.0, 1.4, 6.0)
    captions(ctx, t, "EACH YEAR, HIGHER ON THE WALL...", "...AND HEAVIER IN HIS ARMS.", ERAS[0] + 0.2, ERAS[1] + 0.2, ERAS[3] - 0.4)
    captions(ctx, t, "NOBODY TELLS YOU", "WHICH LIFT IS THE LAST ONE.", ERAS[3] + 0.1, TOO + 0.3, PARADE - 0.5)
    captions(ctx, t, "HIS GRANDDAUGHTER'S PARADE.", "HE COULDN'T SEE OVER THE CROWD.", PARADE + 0.3, PARADE + 1.3, SAY2 - 0.4)
    a4 = sstep(SAY2, SAY2 + 0.4, t) * (1 - sstep(SEE - 0.5, SEE - 0.1, t))
    atext(ctx, "SO HIS SON SAID THE OLD WORD.", FW / 2, 380, 64, hexc('#ffd27a'), a4)
    captions(ctx, t, "HE CARRIED HIM FIRST.", "NOW IT WAS HIS TURN.", SEE, SEE + 1.2, THESIS - 0.5)
    if t > THESIS:
        thesis(ctx, t, THESIS, "ONE DAY YOU'LL BE THE ONE", "WHO LIFTS.", None, "Tag the dad who carried you first.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
