from kit import *

# SO SHE WOULDN'T BE ALONE – in this world hair grows like leaves. Mom's leaves start falling in
# October and she hides under a hat. Her son quietly shaves the rest away... then turns the clippers
# on himself. Two bald heads in the mirror, one laugh. Spring: two tiny sprouts.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'lv', 15.0)
FLOOR = 1300
U = 58
SEAT = FLOOR - 66
MOMX = 470
SONX = 345
MIRX = 650                       # reflection plane: x' = 2*MIRX - x
MIR = (668, 905, 322, 285)       # mirror glass rect (x, y, w, h)
MOMC = hexc('#8a6fb0'); SONC = hexc('#3f7fb8')
SIT = dict(lean=0.05, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
KNEEL = dict(lean=0.16, head=0.05, bl=(-0.1, 1.5), fl=(1.3, 1.3), ba=(-0.12, 0.2), fa=(0.12, 0.25))
AUTUMN = ['#e0782f', '#d4542e', '#e9a23b', '#c9442f', '#f0b44a', '#b8402a']
GREENS = ['#2f5a33', '#3b6b3a', '#4a7a3c', '#2a4d2e', '#35603a']
HAT_ON, HAT_OFF = 4.95, 10.35
SHAVE_M = (10.95, 12.7)          # son shaves mom
SHAVE_S = (15.7, 17.3)           # son shaves himself
SPRING = 24.5

def crown(seed, cols):
    rnd = random.Random(seed); L_ = []
    for i in range(30):
        inner = i >= 22
        th = math.radians(rnd.uniform(-150, -80) if inner else lerp(-205, -50, i / 21.0) + rnd.uniform(-6, 6))
        L_.append(dict(th=th, r=rnd.uniform(0.45, 0.7) if inner else rnd.uniform(0.92, 1.12), s=rnd.uniform(0.36, 0.46),
                       rot=rnd.uniform(-0.5, 0.5), col=hexc(rnd.choice(cols)), drift=rnd.uniform(-60, 70), seed=rnd.random() * 6))
    return L_

MOM_L = crown(7, AUTUMN)
SON_L = crown(21, GREENS)
# when each of mom's leaves lets go: a few fall on their own, the rest under the clippers (front -> back)
_r = random.Random(3)
for j, i in enumerate([3, 11, 17, 7, 14, 25, 19]):
    MOM_L[i]['td'] = 0.25 + j * 0.62 + _r.uniform(0, 0.2)
_rest = sorted([L_ for L_ in MOM_L if 'td' not in L_], key=lambda L_: -L_['th'])
for j, L_ in enumerate(_rest): L_['td'] = lerp(SHAVE_M[0] + 0.15, SHAVE_M[1] - 0.15, j / (len(_rest) - 1))
for j, L_ in enumerate(sorted(SON_L, key=lambda L_: -L_['th'])): L_['td'] = lerp(SHAVE_S[0] + 0.15, SHAVE_S[1] - 0.1, j / (len(SON_L) - 1))
FALL = 1.35

def leaf(ctx, x, y, ang, s, col, a=1.0):
    if a <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.new_path(); ctx.move_to(-s, 0); ctx.curve_to(-s * 0.3, -s * 0.62, s * 0.35, -s * 0.55, s, 0)
    ctx.curve_to(s * 0.35, s * 0.55, -s * 0.3, s * 0.62, -s, 0); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    line(ctx, [(-s * 0.85, 0), (s * 0.8, 0)], max(1.2, s * 0.08), mixc(col, hexc('#2a1408'), 0.45), a * 0.8)
    ctx.restore()

def leaf_pos(sk, L_):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']
    th = L_['th'] + sk['ha'] * 0.8
    x = hx + f * math.cos(th) * L_['r'] * hr; y = hy + math.sin(th) * L_['r'] * hr
    ang = th if f > 0 else math.pi - th
    return x, y, ang + L_['rot'], L_['s'] * hr

def draw_crown(ctx, sk, leaves, t, a=1.0):
    for L_ in leaves:
        if t < L_['td']:
            x, y, ang, s = leaf_pos(sk, L_); leaf(ctx, x, y, ang, s, L_['col'], a)

def falling(ctx, leaves, figfn, t, a=1.0):
    for L_ in leaves:
        td = L_['td']
        if t < td: continue
        x0, y0, ang, s = leaf_pos(skeleton(figfn(td)), L_)
        k = clamp((t - td) / FALL); yl = FLOOR - 3 - (L_['seed'] % 1) * 8
        x = x0 + L_['drift'] * k + 16 * math.sin(k * 5 + L_['seed']) * (1 - k)
        y = lerp(y0, yl, k ** 1.4)
        rot = ang + (k * 4 + L_['seed']) if k < 1 else (L_['seed'] * 0.7)
        leaf(ctx, x, y, rot, s * (1 if k < 1 else 0.95), L_['col'], a)

def beanie(ctx, sk, dy=0.0, a=1.0, x=None, y=None):
    hx, hy = (sk['head'] if x is None else (x, y)); hr = sk['hr']
    ctx.save(); ctx.translate(hx, hy + dy)
    ctx.new_path(); ctx.arc(0, -hr * 0.12, hr * 1.06, math.pi, 2 * math.pi); ctx.close_path(); setc(ctx, hexc('#c8504a'), a); ctx.fill()
    rrect(ctx, -hr * 1.12, -hr * 0.3, hr * 2.24, hr * 0.36, hr * 0.1, hexc('#a33d38'), a)
    for k in range(5): line(ctx, [(-hr * 0.8 + k * hr * 0.4, -hr * 0.28), (-hr * 0.8 + k * hr * 0.4, 0.02 * hr)], hr * 0.06, hexc('#8a302c'), a)
    circle(ctx, 0, -hr * 1.22, hr * 0.26, hexc('#f3ece0'), a)
    ctx.restore()

def clippers(ctx, h, ang, a=1.0, on=False, t=0.0):
    ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(ang)
    if on: ctx.translate(1.5 * math.sin(t * 90), 0)
    rrect(ctx, -9, -30, 18, 44, 8, hexc('#2b2f3a'), a); rect(ctx, -8, -36, 16, 7, hexc('#c9ced8'), a)
    for k in range(4): rect(ctx, -7 + k * 4, -40, 2, 5, hexc('#c9ced8'), a)
    circle(ctx, 0, -6, 3, hexc('#7dd87d') if on else hexc('#555a66'), a)
    ctx.restore()

def sprout(ctx, sk, g, a=1.0):
    if g <= 0: return
    hx, hy = sk['head']; hr = sk['hr']
    bx, by = hx - sk['f'] * hr * 0.1, hy - hr * 0.98
    top = (bx, by - hr * 0.55 * g)
    line(ctx, [(bx, by), top], hr * 0.08, hexc('#4f9a45'), a)
    leaf(ctx, top[0] - hr * 0.2 * g, top[1] + 1, -0.5, hr * 0.24 * g, hexc('#6cc25a'), a)
    leaf(ctx, top[0] + hr * 0.2 * g, top[1] + 1, math.pi + 0.5, hr * 0.24 * g, hexc('#7fd16b'), a)

# ---------------------------------------------------------------- characters
def mom_fig(t):
    d = dict(x=MOMX, ground=FLOOR, u=U, f=1, coat=MOMC, skirt=False, buttons=(0, 0), mouth='flat', brow='sad', pose=dict(SIT))
    d['hip'] = (MOMX, SEAT)
    if t < 1.7: d['pose'] = dict(SIT, head=0.0)
    elif t < HAT_ON - 0.15:   # looks down at a leaf in her palm
        d['pose'] = dict(SIT, head=0.42)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.78 * U, sk['sh'][1] + 0.42 * U))
    elif t < HAT_ON + 0.6:   # pulls the hat on
        d['pose'] = dict(SIT, head=0.15)
        d['fa_t'] = (lambda sk: (sk['head'][0] + 0.35 * U, sk['head'][1] - 0.3 * U))
        d['ba_t'] = (lambda sk: (sk['head'][0] - 0.4 * U, sk['head'][1] - 0.25 * U))
    elif t < HAT_OFF:
        d['pose'] = dict(SIT, head=0.5, lean=0.12)
    elif t < SHAVE_M[1] + 0.1:
        d['pose'] = dict(SIT, head=0.12); d['eyes_closed'] = t > SHAVE_M[0]; d['brow'] = 'up' if t < SHAVE_M[0] else 'sad'
    elif t < 15.2:
        d['pose'] = dict(SIT, head=0.0 if t < 13.4 else 0.3); d['mouth'] = 'sad'
        if 13.4 < t < 15.0: d['fa_t'] = (lambda sk: (sk['head'][0] + 0.35 * U, sk['head'][1] + 0.3 * U))   # hand to her face
    elif t < 20.1:   # turns to her son
        d['f'] = -1; d['pose'] = dict(SIT, head=-0.12); d['brow'] = 'up'
        d['mouth'] = 'o' if t < 18.6 else ('o' if int(t * 6) % 2 else 'smile')
        if t > 18.6: d['pose'] = dict(SIT, head=-0.2 + 0.06 * math.sin(t * 12), lean=0.05 * math.sin(t * 12))
        if 16.0 < t < 18.4: d['fa_t'] = (lambda sk: (sk['head'][0] - 0.3 * U, sk['head'][1] + 0.45 * U))   # hand over mouth
    else:   # both face the mirror
        d['pose'] = dict(SIT, head=-0.05); d['brow'] = 'up'; d['mouth'] = 'smile'
        if t < SPRING: d['mouth'] = 'o' if (t < 22.0 and int(t * 6) % 2) else 'smile'
        if t > 26.6 and t < 28.6: d['ba_t'] = (lambda sk: (sk['head'][0] - 0.05 * U, sk['head'][1] - 0.6 * U))   # touches her sprout
    return alive(d, t, 1.3)

def son_x(t):
    return kf(t, [(8.9, 232), (10.0, SONX), (17.5, SONX), (19.9, SONX), (20.6, 392)])

def son_fig(t):
    x = son_x(t)
    d = dict(x=x, ground=FLOOR, u=U, f=1, coat=SONC, skirt=False, buttons=(0, 0), mouth='flat', brow='flat', pose=dict(STAND))
    if t < 8.9: d['pose'] = dict(STAND, head=0.15); d['brow'] = 'sad'
    elif t < 10.0: d['pose'] = walk_pose(t * 5, amp=0.5)
    elif t < HAT_OFF + 0.6:   # lifts the hat off
        if t < HAT_OFF: d['ba_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.4 * U, MOMX + 4, sstep(10.0, HAT_OFF, t)), lerp(sk['sh'][1] + 0.6 * U, SEAT - 175, sstep(10.0, HAT_OFF, t))))
        d['pose'] = dict(STAND, lean=0.12)
    elif t < SHAVE_M[1] + 0.2:
        d['pose'] = dict(STAND, lean=0.14, head=0.25); d['brow'] = 'sad'
    elif t < 14.7:
        d['pose'] = dict(STAND, lean=0.04, head=0.1); d['brow'] = 'sad'
    elif t < SHAVE_S[1] + 0.2:
        d['pose'] = dict(STAND, head=-0.05); d['mouth'] = 'smile'
    elif t < 19.9:
        d['pose'] = dict(STAND, head=0.05); d['mouth'] = 'smile'; d['brow'] = 'up'
        if 17.8 < t < 19.6: d['mouth'] = mouthing(t)
    else:
        kn = sstep(19.9, 20.6, t)
        d['pose'] = lerp_pose(dict(STAND), KNEEL, kn); d['mouth'] = 'smile'; d['brow'] = 'up'
        if t > 20.4:   # arm around mom
            d['fa_t'] = (lambda sk: (MOMX - 0.05 * U, SEAT - 1.0 * U))
    # back hand: holds the hat after taking it off, then drops it
    if HAT_OFF <= t < HAT_OFF + 0.5:   # lays the hat in her lap
        k = sstep(HAT_OFF, HAT_OFF + 0.5, t)
        d['ba_t'] = (lerp(MOMX + 4, MOMX + 0.55 * U, k), lerp(SEAT - 175, SEAT - 0.35 * U, k))
    # front hand: clippers
    if 10.5 < t < SHAVE_M[0]:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.2 * U))
    elif SHAVE_M[0] <= t < SHAVE_M[1] + 0.2:
        k = clamp((t - SHAVE_M[0]) / (SHAVE_M[1] - SHAVE_M[0]))
        th = math.radians(lerp(-40, -190, k) + 10 * math.sin(k * 18))
        msk = skeleton(mom_fig(t))
        hx, hy = msk['head']; hr = msk['hr']
        d['fa_t'] = (hx + math.cos(th) * hr * 1.25, hy + math.sin(th) * hr * 1.25)
    if 14.7 <= t < SHAVE_S[0]:
        k = sstep(14.7, SHAVE_S[0], t)
        d['ba_t'] = (lambda sk: (sk['head'][0] + lerp(-0.7, -0.15, k) * U, sk['head'][1] - lerp(-1.3, 0.8, k) * U))
    elif SHAVE_S[0] <= t < SHAVE_S[1]:
        k = clamp((t - SHAVE_S[0]) / (SHAVE_S[1] - SHAVE_S[0]))
        th = math.radians(lerp(-45, -170, k) + 12 * math.sin(k * 20))
        d['ba_t'] = (lambda sk: (sk['head'][0] + math.cos(th) * sk['hr'] * 1.3, sk['head'][1] + math.sin(th) * sk['hr'] * 1.3))
    elif SHAVE_S[1] <= t < 17.9:
        k = sstep(SHAVE_S[1], 17.9, t)
        d['ba_t'] = (lambda sk: (sk['head'][0] + lerp(-0.4, -0.75, k) * U, sk['head'][1] + lerp(-0.7, 1.4, k) * U))
    return alive(d, t, 0.6)

def clip_angle(sk, h):
    hx, hy = sk['head']
    return math.atan2(h[1] - hy, h[0] - hx) + math.pi / 2

# ---------------------------------------------------------------- set
def room(ctx, t):
    sp = sstep(SPRING - 0.2, SPRING + 0.3, t)
    vgrad(ctx, 500, FLOOR, mixc(hexc('#4b5a72'), hexc('#7d93a8'), sp), mixc(hexc('#5a6a82'), hexc('#90a6b8'), sp), -300, 1400)
    for i in range(30):   # tiles
        line(ctx, [(-300 + i * 60, 500), (-300 + i * 60, FLOOR)], 2, hexc('#ffffff'), 0.06)
    for j in range(14): line(ctx, [(-300, 520 + j * 60), (1400, 520 + j * 60)], 2, hexc('#ffffff'), 0.06)
    # window: October rain + leaves  ->  April blossoms
    wx, wy, ww, wh = 372, 830, 170, 150
    rect(ctx, wx, wy, ww, wh, mixc(hexc('#56607a'), hexc('#9fd3f2'), sp))
    ctx.save(); ctx.new_path(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    if sp < 1:
        rnd = random.Random(5)
        for i in range(6):
            ph = (t * 0.25 + i / 6) % 1
            leaf(ctx, wx + rnd.uniform(10, ww - 10) + 20 * math.sin(t + i), wy + ph * (wh + 20) - 10, t * 2 + i, 8, hexc(AUTUMN[i % 6]), 1 - sp)
        line(ctx, [(wx + 10, wy + wh), (wx + 50, wy + 60), (wx + 40, wy + 20)], 6, hexc('#3a2e28'), 1 - sp)
    if sp > 0:
        circle(ctx, wx + ww - 36, wy + 34, 20, hexc('#fff1a8'), sp)
        line(ctx, [(wx, wy + wh - 20), (wx + 60, wy + 90), (wx + 110, wy + 70)], 6, hexc('#5a3e2e'), sp)
        rnd = random.Random(8)
        for i in range(14): circle(ctx, wx + rnd.uniform(10, 120), wy + rnd.uniform(55, 120), rnd.uniform(6, 10), hexc(rnd.choice(['#ffb3c7', '#ffd1dc', '#ff9fb8'])), sp)
    ctx.restore()
    rect(ctx, wx - 10, wy - 10, ww + 20, 10, hexc('#e8e4dc')); rect(ctx, wx - 10, wy + wh, ww + 20, 12, hexc('#e8e4dc')); rect(ctx, wx + ww / 2 - 4, wy, 8, wh, hexc('#e8e4dc'))
    rect(ctx, wx - 10, wy, 10, wh, hexc('#e8e4dc')); rect(ctx, wx + ww, wy, 10, wh, hexc('#e8e4dc'))
    # wall calendar
    cxl, cyl = 600, 845
    rect(ctx, cxl - 32, cyl - 30, 64, 80, hexc('#f4f1ea')); rect(ctx, cxl - 32, cyl - 30, 64, 22, hexc('#c8504a') if sp < 0.5 else hexc('#5aa65a'))
    text_center(ctx, "OCT" if sp < 0.5 else "APR", cxl, cyl - 13, 17, hexc('#ffffff'), 1.0, shadow=False)
    for r_ in range(3):
        for c_ in range(4): rect(ctx, cxl - 24 + c_ * 13, cyl + r_ * 14, 8, 8, hexc('#9aa0ad'), 0.7)
    # door (left), opens when the son appears
    o = sstep(6.6, 7.0, t)
    rect(ctx, 150, FLOOR - 300, 160, 300, hexc('#2a2420'))
    rect(ctx, 158, FLOOR - 292, 144, 292, hexc('#f2d9a8'), 0.5 * o)
    dw = 144 * (1 - 0.8 * o)
    rect(ctx, 158, FLOOR - 292, dw, 292, hexc('#c9b8a0')); rect(ctx, 158, FLOOR - 292, dw, 292, hexc('#000000'), 0.12 * o)
    if dw > 60: circle(ctx, 158 + dw - 18, FLOOR - 150, 7, hexc('#8a7a5a'))
    # towel rack
    rect(ctx, 330, 1020, 6, 10, hexc('#c9ced8'))

def mirror(ctx, t, msk, ssk, mfig, sfig, show_son):
    x, y, w, h = MIR
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 16, hexc('#d9cdb4'))
    rect(ctx, x, y, w, h, hexc('#9bb4c4'))
    ctx.save(); ctx.new_path(); ctx.rectangle(x, y, w, h); ctx.clip()
    vgrad(ctx, y, y + h, hexc('#7d93a8'), hexc('#8aa2b6'), x, x + w)
    ctx.save(); ctx.translate(2 * MIRX, 0); ctx.scale(-1, 1)
    # reflected figures (heads + shoulders) and their leaves/hats/sprouts
    if show_son:
        draw_figure(ctx, sfig); extras_son(ctx, skeleton(sfig), t, mirror=True)
    draw_figure(ctx, mfig); extras_mom(ctx, skeleton(mfig), t, mirror=True)
    ctx.restore()
    rect(ctx, x, y, w, h, hexc('#cfe4f2'), 0.18)
    for k in range(2):   # glass streaks
        line(ctx, [(x + 40 + k * 90, y + h), (x + 150 + k * 90, y)], 18, hexc('#ffffff'), 0.08)
    ctx.restore()

def extras_mom(ctx, sk, t, mirror=False):
    if t < HAT_ON + 0.3 or t >= HAT_OFF - 0.05:
        draw_crown(ctx, sk, MOM_L, t)
    if HAT_ON <= t < HAT_OFF:
        dy = -sk['hr'] * 1.2 * (1 - sstep(HAT_ON, HAT_ON + 0.5, t))
        beanie(ctx, sk, dy)
    if t > SPRING + 0.3: sprout(ctx, sk, sstep(SPRING + 0.4, SPRING + 1.8, t))
    if not mirror and 1.7 < t < HAT_ON - 0.2:   # leaf in her palm
        h = sk['hand_f']; leaf(ctx, h[0] + 4, h[1] - 8, -0.4, 14, hexc('#e0782f'))

def extras_son(ctx, sk, t, mirror=False):
    draw_crown(ctx, sk, SON_L, t)
    if t > SPRING + 0.3: sprout(ctx, sk, sstep(SPRING + 0.6, SPRING + 2.0, t))

CAM = [(0, 1.75, 590, 1049), (4.6, 1.85, 600, 1062), (6.4, 1.6, 470, 1025), (9.6, 1.6, 470, 1025), (10.8, 2.0, 450, 1080), (12.8, 2.0, 455, 1080), (14.4, 1.8, 450, 1056), (17.4, 1.85, 430, 1062), (19.6, 1.8, 470, 1056), (21.0, 1.7, 600, 1041), (24.3, 1.75, 600, 1049), (24.6, 1.6, 590, 1025), (30, 1.7, 590, 1041)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.03, 0.03, 0.06); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, t)
    mfig = mom_fig(t); show_son = t > 6.8
    sfig = son_fig(t)
    mirror(ctx, t, skeleton(mfig), skeleton(sfig), dict(mfig), dict(sfig), show_son)
    # sink + counter under the mirror
    rect(ctx, 640, 1200, 380, 22, hexc('#ece8e0')); rrect(ctx, 760, 1186, 140, 20, 8, hexc('#ffffff'))
    line(ctx, [(830, 1186), (830, 1160), (850, 1160)], 7, hexc('#c9ced8'))
    rect(ctx, 655, 1222, 350, FLOOR - 1222, hexc('#b9a78a')); rect(ctx, 830, 1232, 3, FLOOR - 1242, hexc('#8a7a62'))
    circle(ctx, 815, 1262, 5, hexc('#8a7a62')); circle(ctx, 848, 1262, 5, hexc('#8a7a62'))
    # floor
    rect(ctx, -300, FLOOR, 1700, 8, hexc('#8a8f9a')); vgrad(ctx, FLOOR + 8, 2400, hexc('#5a5f6c'), hexc('#24262e'), -300, 1400)
    for i in range(16): line(ctx, [(-300 + i * 110, FLOOR + 8), (-500 + i * 140, 1800)], 2, hexc('#000000'), 0.12)
    # stool
    rrect(ctx, MOMX - 52, SEAT + 2, 104, 18, 8, hexc('#d9b77a'))
    for dx in (-40, 32): rect(ctx, MOMX + dx, SEAT + 18, 8, FLOOR - SEAT - 18, hexc('#a8844e'))
    lv = 1 - sstep(SPRING - 0.2, SPRING + 0.2, t)
    # son behind mom, mom in front
    if show_son:
        sfig['alpha'] = sstep(6.8, 7.2, t)
        ssk = draw_figure(ctx, sfig); extras_son(ctx, ssk, t); cache['son'] = ssk
        if 10.5 < t < SHAVE_M[1] + 0.2:
            h = ssk['hand_f']; on = t > SHAVE_M[0] - 0.1
            clippers(ctx, h, clip_angle(skeleton(mom_fig(t)), h) if t >= SHAVE_M[0] else -0.3, on=on, t=t)
        if 14.7 <= t < 17.9:
            h = ssk['hand_b']; clippers(ctx, h, clip_angle(ssk, h) if SHAVE_S[0] <= t < SHAVE_S[1] else -0.2, on=SHAVE_S[0] - 0.1 < t < SHAVE_S[1] + 0.1, t=t)
        if HAT_OFF - 0.05 <= t < HAT_OFF + 0.5:
            hb = ssk['hand_b']; beanie(ctx, ssk, x=hb[0], y=hb[1] + ssk['hr'] * 0.5)
    msk = draw_figure(ctx, mfig); extras_mom(ctx, msk, t); cache['mom'] = msk
    if HAT_OFF + 0.5 <= t < SPRING:   # the hat rests in her lap
        beanie(ctx, msk, x=MOMX + 0.55 * U, y=SEAT - 0.05 * U)
    if SHAVE_M[0] + 0.5 < t < 13.6: tear_drops(ctx, msk, t - SHAVE_M[0] - 0.5, rate=1.1)
    if 19.0 < t < 22.5: tear_drops(ctx, msk, t - 19.0, rate=1.4)
    # leaves: in the air and on the floor
    falling(ctx, MOM_L, mom_fig, t, lv)
    falling(ctx, SON_L, son_fig, t, lv)
    # hearts once they laugh
    if 19.2 < t < SPRING:
        for k in range(6):
            ph = ((t - 19.2) * 0.38 + k / 6) % 1
            heart(ctx, 430 + 70 * math.sin(k * 2.3 + t * 0.8), FLOOR - 230 - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(19.2, 19.8, t))
    if t > SPRING + 1.8:
        warmglow(ctx, 460, 1060, 420, 0.12)
    mhead = msk['head']; shead = cache['son']['head'] if show_son else None
    ctx.restore()
    # spring flash
    fl = sstep(SPRING - 0.25, SPRING, t) * (1 - sstep(SPRING, SPRING + 0.45, t))
    if fl > 0: rect(ctx, 0, 0, FW, FH, hexc('#fff8ea'), 0.85 * fl)
    # speech bubbles
    b1 = sstep(13.3, 13.5, t) * (1 - sstep(14.6, 14.8, t))
    if b1 > 0:
        X, Y = M(*mhead); bubble(ctx, X + 40, Y - 34 * z, ["I don't look", "like me anymore..."], b1, fs=38)
    b2 = sstep(17.9, 18.1, t) * (1 - sstep(19.7, 19.9, t))
    if b2 > 0 and shead:
        X, Y = M(*shead); bubble(ctx, X, Y - 34 * z, ["Now we match, Mom."], b2, fs=40)
    # top band
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.94); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.78); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    captions(ctx, t, "MOM'S HAIR STARTED FALLING", "LIKE LEAVES IN OCTOBER.", 0.0, 1.2, 4.5, col2='#ff9a5a')
    captions(ctx, t, "SO SHE HID IT UNDER A HAT.", "...FROM EVERYONE BUT HIM.", 5.0, 7.0, 8.6)
    captions(ctx, t, "HE DIDN'T SAY A WORD.", "HE PICKED UP THE CLIPPERS.", 9.0, 10.5, 12.7)
    captions(ctx, t, "THEN HE TURNED", "THE CLIPPERS ON HIMSELF.", 14.8, 15.4, 17.6)
    captions(ctx, t, "SO SHE WOULDN'T BE ALONE.", "SHE LAUGHED. FINALLY.", 20.0, 21.2, 24.0)
    if t > SPRING + 0.5:
        thesis(ctx, t, SPRING + 0.6, "YOU CAN'T TAKE THEIR STORM AWAY.", "BUT YOU CAN", "STAND IN IT WITH THEM.", "Tag someone who stood beside you.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
