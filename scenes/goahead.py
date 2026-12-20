from kit import *

# GO ON AHEAD – two people carry paper lanterns down the same road for 62 years (spring morning ->
# winter night). On a snowy hill his lantern fades; she cups it and whispers "Go on ahead, love...
# I'll catch up." The lantern rises and becomes a star. Now, every night, she talks to one star.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ga', 15.0)
FLOOR = 1300
UH, US = 62, 58               # him / her size
HX, SX = 450, 595             # walking positions
ERAS = [0.0, 2.7, 5.4, 8.0]
YEARS = ['1964', '1979', '1998', '2026']
STOP = 10.9                   # road ends on the hill
SIT_T = 11.2
TAKE = 12.1                   # his lantern moves into her hands
RISE = 16.3                   # lantern lifts
STARB = 18.6                  # it becomes a star
CUT = 19.0                    # -> her window, every night
WISH = 21.3                   # "Goodnight, love."
ANSWER = 23.1                 # the star shines back
HIMC = hexc('#3f6e9e'); HERC = hexc('#c76b8a')
SIT = dict(lean=0.1, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
STAR_B = (700, 930)           # where his light ends up on the hill shot

# ---------------------------------------------------------------- palettes per era
PAL = [dict(top='#8ec5ff', bot='#ffd9c8', hill='#a6d98f', hill2='#8cc97a', grass='#7cc36a', road='#d8c39a', tree='#ffb7cf', trunk='#7a5236'),
       dict(top='#3d97ea', bot='#bfe6ff', hill='#7cc47a', hill2='#5fb064', grass='#4caf50', road='#d2b98a', tree='#2e8b4f', trunk='#6a4630'),
       dict(top='#4a3f86', bot='#ff9a5a', hill='#9a5a3a', hill2='#7a4632', grass='#b0843a', road='#c79a6a', tree='#e0752e', trunk='#5a3626'),
       dict(top='#070b26', bot='#243566', hill='#3a4a78', hill2='#2e3c66', grass='#dfe6f2', road='#c4cede', tree='#2a2f48', trunk='#2a2f48')]

def era_w(t):
    """weights (i, j, k): blend from era i to j by k"""
    for n in range(3, 0, -1):
        if t >= ERAS[n] - 0.25:
            return n - 1, n, sstep(ERAS[n] - 0.25, ERAS[n] + 0.35, t)
    return 0, 0, 0.0

def pc(t, key):
    i, j, k = era_w(t)
    return mixc(hexc(PAL[i][key]), hexc(PAL[j][key]), k)

def era(t):
    n = 0
    for i, e in enumerate(ERAS):
        if t >= e: n = i
    return n

# ---------------------------------------------------------------- scrolling
_S = [0.0]
def _speed(t):
    if t < 8.0: return 120.0
    if t < 8.6: return lerp(120, 75, (t - 8.0) / 0.6)
    return 75.0 * (1 - sstep(9.6, STOP, t))
for _i in range(1, int(TOTAL * 30) + 2): _S.append(_S[-1] + _speed(_i / 30) / 30)
def scroll(t): return _S[min(len(_S) - 1, int(t * 30))]

def night(t): return sstep(7.6, 8.6, t)

# ---------------------------------------------------------------- props
def lantern(ctx, x, y, b, t, s=1.0, seed=0.0, sway=0.0, a=1.0):
    """paper lantern hanging from (x, y); b = brightness 0..1.4"""
    if a <= 0: return
    fl = 1 + 0.06 * math.sin(t * 13 + seed) + 0.04 * math.sin(t * 23 + seed * 3)
    bb = max(0.0, b * fl)
    cx = x + sway * 10; cy = y + 44 * s
    line(ctx, [(x, y), (cx, cy - 30 * s)], 2 * s, hexc('#2a1a10'), a)
    warmglow(ctx, cx, cy, 150 * s * min(1.3, bb + 0.15), 0.42 * min(1.2, bb) * a)
    body = mixc(hexc('#6e2a22'), hexc('#ff8c3a'), clamp(bb))
    hi = mixc(hexc('#8a3a2a'), hexc('#ffe2a0'), clamp(bb))
    ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(25 * s, 30 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, body, a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(14 * s, 22 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hi, a * 0.8); ctx.fill()
    for k in (-0.6, 0.0, 0.6):
        ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(max(1, 25 * s * abs(math.cos(k * 1.2))) if k else 1, 30 * s)
        ctx.arc(0, 0, 1, -math.pi / 2, math.pi / 2) if k >= 0 else ctx.arc(0, 0, 1, math.pi / 2, 1.5 * math.pi); ctx.restore()
        ctx.set_line_width(1.6 * s); setc(ctx, hexc('#5a1e18'), a * 0.5); ctx.stroke()
    rrect(ctx, cx - 11 * s, cy - 34 * s, 22 * s, 7 * s, 2 * s, hexc('#2a1a10'), a)
    rrect(ctx, cx - 11 * s, cy + 27 * s, 22 * s, 7 * s, 2 * s, hexc('#2a1a10'), a)
    line(ctx, [(cx, cy + 34 * s), (cx + 2 * s, cy + 50 * s)], 3 * s, hexc('#d1342f'), a)

def pole_lantern(ctx, hand, side, b, t, seed, a=1.0, sway=0.0):
    hx, hy = hand
    tip = (hx + side * 42, hy - 62)
    line(ctx, [(hx, hy + 8), tip], 4.5, hexc('#5a3e28'), a)
    lantern(ctx, tip[0], tip[1], b, t, 0.9, seed, sway, a)
    return tip

def veil(ctx, sk, a):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']; hip = sk['hip']
    ctx.new_path(); ctx.move_to(hx - f * hr * 0.2, hy - hr * 1.05)
    ctx.curve_to(hx - f * hr * 1.6, hy - hr * 0.6, hx - f * hr * 2.0, hip[1] - hr, hx - f * hr * 1.5, hip[1] + hr * 0.4)
    ctx.line_to(hx - f * hr * 0.2, hip[1] - hr * 0.4); ctx.close_path(); setc(ctx, hexc('#ffffff'), 0.55 * a); ctx.fill()
    for k in range(5):
        circle(ctx, hx - f * hr * 0.2 + f * k * hr * 0.25 - f * hr * 0.4, hy - hr * 0.95 - math.sin(k / 4 * math.pi) * hr * 0.2, hr * 0.14, hexc('#ffe3ef'), a)

def bow_tie(ctx, sk, a):
    sh = sk['sh']; u = sk['u']
    x, y = sh[0] + sk['f'] * 0.1 * u, sh[1] + 0.08 * u
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 0.16 * u, y - 0.09 * u); ctx.line_to(x - 0.16 * u, y + 0.09 * u); ctx.close_path()
    ctx.move_to(x, y); ctx.line_to(x + 0.16 * u, y - 0.09 * u); ctx.line_to(x + 0.16 * u, y + 0.09 * u); ctx.close_path(); setc(ctx, hexc('#141414'), a); ctx.fill()

def scarf(ctx, sk, col, a):
    sh = sk['sh']; u = sk['u']; f = sk['f']
    line(ctx, [(sh[0] - 0.2 * u, sh[1] + 0.02 * u), (sh[0] + 0.2 * u, sh[1] + 0.04 * u)], 0.2 * u, col, a)
    line(ctx, [(sh[0] - f * 0.05 * u, sh[1] + 0.05 * u), (sh[0] - f * 0.12 * u, sh[1] + 0.55 * u)], 0.14 * u, col, a)

def big_star(ctx, x, y, s, t, a=1.0, flare=0.0):
    if a <= 0: return
    tw = 1 + 0.12 * math.sin(t * 3.1) + 0.4 * flare
    glow(ctx, x, y, 120 * s * tw, hexc('#ffe9a8'), 0.45 * a)
    glow(ctx, x, y, 40 * s * tw, hexc('#ffffff'), 0.8 * a)
    star(ctx, x, y, 38 * s * tw, hexc('#fff6d6'), a)
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi / 4); star(ctx, 0, 0, 20 * s * tw, hexc('#ffffff'), 0.85 * a); ctx.restore()
    if flare > 0:
        for k in range(12):
            ang = k / 12 * 6.283 + t * 0.3
            r0, r1 = 50 * s, (70 + 70 * flare) * s
            line(ctx, [(x + math.cos(ang) * r0, y + math.sin(ang) * r0), (x + math.cos(ang) * r1, y + math.sin(ang) * r1)], 3 * s, hexc('#fff3c4'), 0.7 * flare * a)

def sky_stars(ctx, t, a, x0=0, x1=FW, y0=600, y1=1150, n=60, seed=7):
    if a <= 0: return
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); r = rnd.uniform(1.4, 3.6)
        tw = 0.6 + 0.4 * math.sin(t * rnd.uniform(1.5, 3.5) + i)
        circle(ctx, x, y, r, hexc('#ffffff'), a * tw)

# ---------------------------------------------------------------- world (road scene)
def world(ctx, t):
    s = scroll(t); nt = night(t)
    vgrad(ctx, 0, FLOOR, pc(t, 'top'), pc(t, 'bot'), -200, 1300)
    # sun / moon
    sun_y = kf(t, [(0, 1000), (2.7, 880), (5.4, 1060), (8.0, 1250)])
    if t < 8.4:
        sa = 1 - sstep(7.4, 8.2, t); col = mixc(hexc('#fff2c0'), hexc('#ff7a3a'), sstep(4.5, 6.5, t))
        glow(ctx, 760, sun_y, 120, col, 0.5 * sa); circle(ctx, 760, sun_y, 40, col, sa)
    sky_stars(ctx, t, nt, x0=100, x1=980, y0=760, y1=1200, n=70)
    if nt > 0:
        skyc = mixc(pc(t, 'top'), pc(t, 'bot'), 890 / FLOOR); circle(ctx, 300, 900, 34, hexc('#f3f0e0'), nt); circle(ctx, 315, 890, 30, skyc, nt)
    # far hills (parallax 0.2)
    for layer, (fac, base, amp, key) in enumerate([(0.15, 1120, 60, 'hill'), (0.35, 1190, 45, 'hill2')]):
        ctx.new_path(); ctx.move_to(-20, FLOOR + 5)
        for x in range(-20, FW + 41, 20):
            wx = x + s * fac
            ctx.line_to(x, base - amp * (0.6 * math.sin(wx * 0.004 + layer) + 0.4 * math.sin(wx * 0.011 + 2 * layer)))
        ctx.line_to(FW + 40, FLOOR + 5); ctx.close_path(); setc(ctx, pc(t, key)); ctx.fill()
        if era(t) == 3 or nt > 0:
            pass
    # trees (parallax 0.6)
    sp = 330; off = (s * 0.6) % sp
    for k in range(-1, 5):
        x = k * sp - off + 80; idx = int((s * 0.6 + x) // sp)
        rnd = random.Random(idx * 13 + 1); sc = rnd.uniform(0.8, 1.15); by = 1235
        line(ctx, [(x, by), (x, by - 120 * sc)], 14 * sc, pc(t, 'trunk'))
        line(ctx, [(x, by - 80 * sc), (x + 40 * sc, by - 130 * sc)], 7 * sc, pc(t, 'trunk'))
        line(ctx, [(x, by - 95 * sc), (x - 36 * sc, by - 140 * sc)], 7 * sc, pc(t, 'trunk'))
        i, j, kk = era_w(t)
        leaf_a = 1.0 if era(t) < 3 else 0.0
        leaf_a = lerp(1.0 if i < 3 else 0.0, 1.0 if j < 3 else 0.0, kk)
        if leaf_a > 0:
            for (dx, dy, r) in [(-30, -140, 46), (25, -150, 50), (0, -185, 52), (-50, -110, 34), (48, -112, 36)]:
                circle(ctx, x + dx * sc, by + dy * sc, r * sc, pc(t, 'tree'), leaf_a)
        snow_a = sstep(7.8, 8.6, t)
        if snow_a > 0:
            for (dx, dy, w_) in [(0, -122, 16), (20, -128, 22), (-18, -138, 22)]:
                line(ctx, [(x + dx * sc - w_ * sc / 2, by + dy * sc), (x + dx * sc + w_ * sc / 2, by + dy * sc - 4)], 5 * sc, hexc('#f4f7ff'), snow_a)
    # ground + road
    rect(ctx, -100, 1230, 1300, 700, pc(t, 'grass'))
    rect(ctx, -100, FLOOR - 26, 1300, 44, pc(t, 'road'))
    rect(ctx, -100, FLOOR + 18, 1300, 8, mixc(pc(t, 'grass'), hexc('#000000'), 0.15))
    rnd = random.Random(3); sp2 = 120; off2 = s % sp2
    for k in range(-1, 11):
        x = k * sp2 - off2
        idx = int((s + x) // sp2); r2 = random.Random(idx)
        yy = 1250 + r2.uniform(0, 18)
        e = era(t)
        if t < 5.4:   # flowers
            col = hexc(['#ffffff', '#ffd23f', '#ff7aa8'][idx % 3]) if t < 2.7 else hexc(['#ffd23f', '#ff6b4a', '#ffffff'][idx % 3])
            line(ctx, [(x, yy + 10), (x, yy - 4)], 3, mixc(pc(t, 'grass'), hexc('#000000'), 0.3)); circle(ctx, x, yy - 6, 6, col)
        elif t < 8.0:
            ctx.save(); ctx.translate(x, yy); ctx.rotate(idx * 0.7); ctx.new_path(); ctx.save(); ctx.scale(10, 5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
            setc(ctx, hexc(['#e0752e', '#c94a2a', '#e8b23a'][idx % 3])); ctx.fill(); ctx.restore()
        else:
            circle(ctx, x, yy + 2, 9, hexc('#ffffff'), 0.8)
        # lower foreground (below the road) tufts
        y3 = 1420 + r2.uniform(0, 260)
        x3 = x + r2.uniform(-40, 40)
        if t < 8.0:
            for d in (-8, 0, 8): line(ctx, [(x3, y3), (x3 + d, y3 - 18)], 3, mixc(pc(t, 'grass'), hexc('#000000'), 0.2))
        else:
            circle(ctx, x3, y3, 14, hexc('#ffffff'), 0.5)
    # footprints side by side in the snow behind them
    fa = sstep(8.2, 9.0, t)
    if fa > 0:
        for k in range(30):
            wx = k * 46 - (s % 46)
            if wx > HX - 40: continue
            for (dx, yy) in ((0, FLOOR - 8), (12, FLOOR + 6)):
                ctx.new_path(); ctx.save(); ctx.translate(wx + dx + (k % 2) * 6, yy); ctx.scale(9, 3.5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
                setc(ctx, hexc('#8a96b8'), 0.55 * fa); ctx.fill()
    # big foreground layer (parallax 1.35) fills the lower frame
    spf = 260; offf = (s * 1.35) % spf
    for k in range(-1, 6):
        x = k * spf - offf
        idx = int((s * 1.35 + x) // spf); r4 = random.Random(idx * 7 + 2)
        y = 1560 + r4.uniform(-20, 30); sc = r4.uniform(0.9, 1.3)
        if t < 8.0:
            gc = mixc(pc(t, 'grass'), hexc('#000000'), 0.32)
            for d in range(-3, 4):
                line(ctx, [(x + d * 9 * sc, y + 40), (x + d * 16 * sc + 6 * math.sin(t * 2 + d), y - (40 - abs(d) * 6) * sc)], 6 * sc, gc)
            if t < 5.4:
                fc = hexc(['#ffffff', '#ffd23f', '#ff7aa8'][idx % 3])
                for d in (-1, 1): circle(ctx, x + d * 22 * sc, y - 34 * sc, 9 * sc, fc)
        else:
            ctx.new_path(); ctx.save(); ctx.translate(x, y + 30); ctx.scale(110 * sc, 40 * sc); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
            setc(ctx, hexc('#eef2fa')); ctx.fill()
            ctx.new_path(); ctx.save(); ctx.translate(x - 20, y + 18); ctx.scale(60 * sc, 14 * sc); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
            setc(ctx, hexc('#ffffff'), 0.8); ctx.fill()
    # weather per era
    rnd = random.Random(5)
    for i in range(40):
        ph = (t * rnd.uniform(0.1, 0.18) + rnd.random()) % 1
        x = (rnd.uniform(-100, FW + 100) - s * 0.3 + 3000) % (FW + 200) - 100 + 30 * math.sin(t * 1.5 + i)
        y = 640 + ph * 900
        if t < 2.7: circle(ctx, x, y, 4, hexc('#ffc4d8'), 0.8 * (1 - sstep(2.4, 2.8, t)))
        elif 5.2 < t < 8.0:
            ctx.save(); ctx.translate(x, y); ctx.rotate(t * 2 + i); ctx.new_path(); ctx.save(); ctx.scale(8, 4); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
            setc(ctx, hexc('#e0752e'), 0.8 * sstep(5.2, 5.6, t) * (1 - sstep(7.7, 8.0, t))); ctx.fill(); ctx.restore()
    snow(ctx, t, sstep(7.8, 8.6, t))

def snow(ctx, t, a, n=70, y0=600, y1=1920):
    if a <= 0: return
    rnd = random.Random(9)
    for i in range(n):
        ph = (t * rnd.uniform(0.05, 0.1) + rnd.random()) % 1
        x = rnd.uniform(0, FW) + 24 * math.sin(t * 0.9 + i)
        circle(ctx, x, lerp(y0, y1, ph), rnd.uniform(2.5, 5.5), hexc('#ffffff'), 0.75 * a)

# ---------------------------------------------------------------- characters
def look(t):
    """age 0..1, hair colours"""
    e = era(t)
    i, j, k = era_w(t)
    g = lerp([0.0, 0.1, 0.45, 1.0][i], [0.0, 0.1, 0.45, 1.0][j], k)
    return g

def his_light(t):
    if t < 10.6: return 1.0
    if t < RISE:
        d = sstep(10.6, 12.6, t)
        fl = 0.18 * max(0, math.sin(t * 19)) * (1 - sstep(12.6, 13.2, t)) * (t > 10.6)
        return lerp(1.0, 0.18, d) + fl
    return lerp(0.18, 1.4, sstep(RISE, RISE + 1.6, t))

def walkers(ctx, t, B):
    s = scroll(t); ph = s * 0.045
    g = look(t)
    hair_h = mixc(hexc('#2a1a12'), hexc('#e8e9ee'), g); hair_s = mixc(hexc('#5a2e1a'), hexc('#eceef3'), g)
    moving = _speed(t) > 2
    old = sstep(7.8, 8.4, t)
    amp = lerp(1.0, 0.65, old) * (1 if moving else 0) * clamp(_speed(t) / 60)
    wed = 1 - sstep(2.45, 2.8, t)
    kid = sstep(2.5, 2.9, t) * (1 - sstep(5.1, 5.5, t))
    # ----- him
    hpose = walk_pose(ph, amp=amp, lean=0.06 + 0.08 * old)
    sitk = sstep(SIT_T, SIT_T + 0.8, t)
    if t > STOP - 0.3:
        hpose = lerp_pose(hpose if t < SIT_T else dict(STAND), SIT, sitk)
    fade = 1 - sstep(RISE + 0.5, RISE + 2.2, t)
    hstand_y = FLOOR - 1.89 * UH; hsit_y = FLOOR - 1.07 * UH - 6
    him = dict(x=HX, ground=FLOOR, u=UH, f=1, pose=hpose, coat=mixc(hexc('#1c1f2a'), HIMC, 1 - wed), skirt=False, buttons=(0, 0),
               hair=('short', hair_h), mouth='smile', brow='flat', alpha=fade)
    if t > SIT_T: him['hip'] = (HX - 8 * sitk, lerp(hstand_y, hsit_y, sitk))
    # hands
    if kid > 0.5: meet_h = (HX + 48, 1236)
    else: meet_h = (522, 1206)
    if t < SIT_T:
        him['fa_t'] = (lambda sk: meet_h)
        him['ba_t'] = (lambda sk: (sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 0.95 * sk['u']))
    else:
        him['fa_t'] = (lambda sk: (sk['hip'][0] + 0.85 * sk['u'], sk['hip'][1] - 0.05 * sk['u']))
        him['ba_t'] = (lambda sk: (sk['hip'][0] + 0.45 * sk['u'], sk['hip'][1] + 0.05 * sk['u']))
        if t > 12.9 and t < RISE + 0.8:   # reaches up to touch her hands
            him['fa_t'] = (lambda sk: (lerp(sk['hip'][0] + 0.85 * sk['u'], 506, sstep(12.9, 13.6, t)), lerp(sk['hip'][1] - 0.05 * sk['u'], 1178, sstep(12.9, 13.6, t))))
    if t > 13.2: him['eyes_closed'] = (t > RISE + 0.2) or (int(t * 0.8) % 3 == 0 and (t * 0.8) % 1 < 0.25)
    if t > 10.8: him['pose'] = dict(him['pose'], head=0.1)
    if wed > 0: him['front_extra'] = (lambda ctx, sk: bow_tie(ctx, sk, wed * fade))
    if old > 0 and wed == 0: him['front_extra'] = (lambda ctx, sk: scarf(ctx, sk, hexc('#c9a24a'), old * fade))
    # ----- her
    spose = walk_pose(ph + 0.4, amp=amp, lean=0.05 + 0.06 * old)
    if t > STOP - 0.3:
        bend = sstep(STOP, STOP + 0.8, t)
        spose = lerp_pose(dict(STAND) if t > STOP + 0.2 else spose, dict(STAND, lean=0.22, head=0.15), bend)
        if t > RISE: spose = dict(spose, lean=lerp(0.22, 0.02, sstep(RISE, RISE + 1.0, t)), head=lerp(0.15, -0.55, sstep(RISE, RISE + 1.4, t)))
    sx = SX if t < STOP else lerp(SX, 585, sstep(STOP, STOP + 0.8, t))
    her = dict(x=sx, ground=FLOOR, u=US, f=1 if t < STOP else -1, pose=spose, coat=mixc(hexc('#f4f1f6'), HERC, 1 - wed), skirt=True, skirt_len=0.3,
               buttons=(0, 0), hair=('bun', hair_s), mouth='smile', brow='up', glasses=old > 0.5)
    if t < STOP:
        her['ba_t'] = (lambda sk: meet_h if kid <= 0.5 else (SX - 48, 1236))
        her['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.95 * sk['u']))
    if wed > 0: her['back'] = (lambda ctx, sk: veil(ctx, sk, wed))
    if old > 0 and wed == 0: her['front_extra'] = (lambda ctx, sk: scarf(ctx, sk, hexc('#7d5ba6'), old))
    # lantern in her hands once she takes his
    LH = (522, 1172)
    if t >= TAKE:
        her['fa_t'] = (lambda sk: (LH[0] + 20, LH[1] + 10))
        her['ba_t'] = (lambda sk: (LH[0] + 30, LH[1] - 6))
    elif t >= STOP:
        her['fa_t'] = (lambda sk: (sk['sh'][0] - 0.4 * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
        her['ba_t'] = (lambda sk: (sk['sh'][0] + 0.2 * sk['u'], sk['sh'][1] + 1.05 * sk['u']))
    if t > RISE:
        her['fa_t'] = (lambda sk: (LH[0] + 20 + 30 * sstep(RISE, RISE + 1, t), LH[1] + 10 - 40 * sstep(RISE, RISE + 0.6, t) + 50 * sstep(RISE + 1.4, RISE + 2.4, t)))
        her['ba_t'] = (lambda sk: (LH[0] + 30 + 30 * sstep(RISE, RISE + 1, t), LH[1] - 6 - 40 * sstep(RISE, RISE + 0.6, t) + 60 * sstep(RISE + 1.4, RISE + 2.4, t)))
    if 13.0 < t < 17.0: her['brow'] = 'sad'
    if t > RISE + 1.8: her['mouth'] = 'smile'
    # her own lantern: planted in the snow after the stop
    plant = (700, FLOOR - 6)
    # ----- draw
    hb = 1.0 * his_light(t) if t < TAKE else 0
    rock = sstep(10.4, 11.0, t)
    if rock > 0:
        ctx.new_path(); ctx.save(); ctx.translate(HX - 14, FLOOR - 20); ctx.scale(62, 48); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
        setc(ctx, hexc('#59607a'), rock); ctx.fill()
        ctx.new_path(); ctx.save(); ctx.translate(HX - 14, FLOOR - 58); ctx.scale(48, 12); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f4f7ff'), rock); ctx.fill()
    hsk = draw_figure(ctx, alive(him, t, 1.0))
    if t < TAKE:
        if t < 11.6:
            pole_lantern(ctx, hsk['hand_b'], -1, his_light(t), t, 1.0, a=1.0, sway=math.sin(ph) * 0.4)
        else:   # he lifts the dim lantern towards her
            k = sstep(11.6, TAKE, t)
            hand = lerp2(hsk['hand_b'], (LH[0] - 4, LH[1] + 30), k)
            lantern(ctx, hand[0], hand[1] - 44, his_light(t), t, 0.9, 1.0)
    # child walking between them (1979)
    if kid > 0:
        c = dict(x=522, ground=FLOOR, u=36, f=1, pose=walk_pose(ph + 1.2, amp=amp), coat=hexc('#f0a43a'), skirt=False, buttons=(0, 0),
                 hair=('short', hexc('#5a2e1a')), headr=1.15, mouth='smile', brow='up', alpha=kid)
        c['ba_t'] = (lambda sk: (HX + 48, 1236)); c['fa_t'] = (lambda sk: (SX - 48, 1236))
        draw_figure(ctx, alive(c, t, 4.0))
    ssk = draw_figure(ctx, alive(her, t, 2.0))
    if t < STOP:
        pole_lantern(ctx, ssk['hand_f'], 1, 1.0, t, 2.0, sway=math.sin(ph + 1) * 0.4)
    else:
        k = sstep(STOP, STOP + 0.7, t)
        if k < 1:
            pole_lantern(ctx, lerp2(ssk['hand_f'], plant, k), 1, 1.0, t, 2.0)
    if t >= STOP + 0.6:
        line(ctx, [plant, (plant[0] + 30, plant[1] - 170)], 5, hexc('#5a3e28'))
        lantern(ctx, plant[0] + 30, plant[1] - 170, 0.9, t, 0.9, 2.0)
    # his lantern in her hands, then rising
    if t >= TAKE:
        if t < RISE:
            lantern(ctx, LH[0], LH[1] - 44, his_light(t), t, 0.9, 1.0)
        else:
            q = eio(clamp((t - RISE) / (STARB - RISE)))
            p = ((1 - q) ** 2 * LH[0] + 2 * (1 - q) * q * 470 + q * q * STAR_B[0], (1 - q) ** 2 * LH[1] + 2 * (1 - q) * q * 870 + q * q * STAR_B[1])
            sc = lerp(0.9, 0.55, q)
            if t < STARB:
                lantern(ctx, p[0], p[1] - 44 * sc, his_light(t), t, sc, 1.0)
            # golden motes from him rising after the lantern
            for k in range(14):
                ph2 = ((t - RISE) * 0.45 + k / 14) % 1
                if t - RISE < k * 0.08: continue
                mx = HX + 30 * math.sin(k * 2.1 + t) + (STAR_B[0] - HX) * ph2 * 0.6
                my = 1150 - ph2 * 380
                star(ctx, mx, my, 7 * (1 - ph2), hexc('#ffe9a8'), (1 - ph2) * 0.9 * (1 - sstep(STARB + 0.2, CUT, t)) * sstep(RISE + 0.4, RISE + 1.0, t))
    if t >= STARB - 0.1:
        big_star(ctx, STAR_B[0], STAR_B[1], 0.8, t, sstep(STARB - 0.1, STARB + 0.3, t))
        burst(ctx, STAR_B[0], STAR_B[1], clamp((t - STARB) / 0.9), 2.0)
    # bubbles
    if 12.9 < t < 15.0:
        B.append(((ssk['head'][0], ssk['head'][1] - ssk['hr'] * 1.4), ["Go on ahead, love."], sstep(12.9, 13.1, t) * (1 - sstep(14.8, 15.0, t))))
    if 15.1 < t < 16.9:
        B.append(((ssk['head'][0], ssk['head'][1] - ssk['hr'] * 1.4), ["I'll catch up."], sstep(15.1, 15.3, t) * (1 - sstep(16.7, 16.9, t))))

# ---------------------------------------------------------------- window scene (every night since)
WF = 1390
def room(ctx, t, B):
    lt = t - CUT
    vgrad(ctx, 0, WF, hexc('#1a1830'), hexc('#2a2440'), -200, 1300)
    # wallpaper stripes
    for k in range(-2, 14): rect(ctx, k * 90, 0, 3, WF, hexc('#ffffff'), 0.03)
    # window
    wx0, wy0, wx1, wy1 = 500, 820, 860, 1140
    rect(ctx, wx0 - 22, wy0 - 22, wx1 - wx0 + 44, wy1 - wy0 + 44, hexc('#4a3a2e'))
    ctx.save(); ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); ctx.clip()
    vgrad(ctx, wy0, wy1, hexc('#050a24'), hexc('#1f2d5a'), wx0, wx1)
    sky_stars(ctx, t, 0.9, wx0, wx1, wy0, wy1, n=40, seed=3)
    # rooftops far away
    for k in range(6):
        x = wx0 + k * 80; h = 40 + (k * 37) % 60
        rect(ctx, x, wy1 - h, 70, h, hexc('#0b1030')); rect(ctx, x + 20, wy1 - h + 15, 10, 12, hexc('#ffd27a'), 0.6)
    flare = sstep(ANSWER, ANSWER + 0.3, t) * (1 - sstep(ANSWER + 1.6, ANSWER + 2.6, t))
    big_star(ctx, 735, 895, 0.85, t, 1.0, flare)
    snow(ctx, t, 0.6, n=30, y0=wy0, y1=wy1)
    ctx.restore()
    rect(ctx, (wx0 + wx1) / 2 - 7, wy0, 14, wy1 - wy0, hexc('#4a3a2e')); rect(ctx, wx0, (wy0 + wy1) / 2 - 7, wx1 - wx0, 14, hexc('#4a3a2e'))
    rect(ctx, wx0 - 40, wy1 + 18, wx1 - wx0 + 80, 22, hexc('#6a5240'))
    # star light falling into the room
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(735, 895, 380, WF); gr.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.10 + 0.12 * flare); gr.add_color_stop_rgba(1, 1, 0.92, 0.7, 0)
    ctx.new_path(); ctx.move_to(wx0, wy0 + 60); ctx.line_to(wx0, wy1); ctx.line_to(470, WF); ctx.line_to(250, WF); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    # her lantern on the sill
    lantern(ctx, 610, wy1 - 60, 0.85, t, 0.75, 2.0)
    line(ctx, [(610, wy1 - 60), (610, wy1 + 18)], 4, hexc('#5a3e28'))
    # wedding photo standing on the sill
    px0, py0 = 742, wy1 + 18 - 96
    rrect(ctx, px0, py0, 80, 96, 6, hexc('#c9a24a')); rect(ctx, px0 + 7, py0 + 7, 66, 72, hexc('#f4ead6'))
    for (x, c) in ((px0 + 28, '#1c1f2a'), (px0 + 52, '#ffffff')):
        circle(ctx, x, py0 + 26, 7, hexc('#3d86f0')); line(ctx, [(x, py0 + 34), (x, py0 + 58)], 7, hexc(c)); line(ctx, [(x - 3, py0 + 58), (x - 4, py0 + 72)], 3, hexc('#15171e')); line(ctx, [(x + 3, py0 + 58), (x + 4, py0 + 72)], 3, hexc('#15171e'))
    circle(ctx, px0 + 55, py0 + 19, 5, hexc('#ffffff'), 0.8)
    atext(ctx, "1964", px0 + 40, py0 + 92, 14, hexc('#7a5a2a'))
    # floor
    rect(ctx, -100, WF, 1300, 600, hexc('#3a2a22'))
    for k in range(10): rect(ctx, -100 + k * 140, WF, 4, 600, hexc('#2a1e18'))
    rect(ctx, -100, WF, 1300, 10, hexc('#4a3628'))
    ctx.new_path(); ctx.save(); ctx.translate(470, WF + 120); ctx.scale(330, 60); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6a2e3a')); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(470, WF + 120); ctx.scale(290, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(4); setc(ctx, hexc('#c9a24a'), 0.6); ctx.stroke()
    # his empty chair with his scarf, then her chair
    def chair(x, col):
        rrect(ctx, x - 70, WF - 260, 26, 260, 8, hexc(col))
        rrect(ctx, x - 70, WF - 130, 150, 34, 10, hexc(col))
        rect(ctx, x + 62, WF - 100, 12, 100, mixc(hexc(col), hexc('#000000'), 0.3)); rect(ctx, x - 64, WF - 100, 12, 100, mixc(hexc(col), hexc('#000000'), 0.3))
    chair(150, '#5a4a6a')
    line(ctx, [(88, WF - 240), (140, WF - 232), (150, WF - 150)], 18, hexc('#c9a24a'))
    chair(345, '#6a4a3a')
    sp = dict(SIT, lean=-0.02, head=-0.42 + 0.06 * math.sin(lt * 0.8))
    d = dict(x=357, ground=WF, u=US, f=1, pose=sp, coat=HERC, skirt=True, skirt_len=0.3, buttons=(0, 0), hair=('bun', hexc('#eceef3')),
             glasses=True, mouth='smile', brow='up', hip=(357, WF - 132))
    d['fa_t'] = (lambda sk: (sk['hip'][0] + 0.7 * sk['u'], sk['hip'][1] - 0.15 * sk['u']))
    d['ba_t'] = (lambda sk: (sk['hip'][0] + 0.55 * sk['u'], sk['hip'][1] - 0.05 * sk['u']))
    if WISH < t < WISH + 2.2: d['mouth'] = 'o' if int(t * 6) % 2 else 'smile'
    if t > ANSWER + 0.4: d['blush'] = sstep(ANSWER + 0.4, ANSWER + 1.0, t)
    d['front_extra'] = (lambda ctx, sk: scarf(ctx, sk, hexc('#7d5ba6'), 1.0))
    sk = draw_figure(ctx, alive(d, t, 2.0))
    # blanket on her lap
    hp = sk['hip']
    rrect(ctx, hp[0] + 4, hp[1] - 16, 66, 30, 12, hexc('#c94a4a'))
    for k in range(3): rect(ctx, hp[0] + 14 + k * 20, hp[1] - 16, 6, 30, hexc('#e8d29a'), 0.6)
    warmglow(ctx, 610, 1100, 300, 0.08)
    if WISH < t < WISH + 2.4:
        B.append(((sk['head'][0] + 10, sk['head'][1] - sk['hr'] * 1.4), ["Goodnight, love."], sstep(WISH, WISH + 0.2, t) * (1 - sstep(WISH + 2.2, WISH + 2.4, t))))

def zoom_at(t):
    # (zoom, world anchor x, y, screen x, y)
    if t < CUT:
        k = sstep(STOP, 15.0, t)
        return lerp(1.5, 1.75, k), lerp(522, 540, k), lerp(FLOOR, FLOOR - 40, k), 540, 1450
    k = sstep(CUT, TOTAL, t)
    return lerp(1.52, 1.64, k), 565, WF, 540, 1650

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    z, cx, cy, sx, sy = zoom_at(t)
    B = []
    ctx.save(); ctx.translate(sx, sy); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < CUT:
        world(ctx, t); walkers(ctx, t, B)
    else:
        room(ctx, t, B)
    ctx.restore()
    for (tip, lines, a) in B:
        X, Y = (tip[0] - cx) * z + sx, (tip[1] - cy) * z + sy
        if a > 0: bubble(ctx, X, Y, lines, a, fs=44)
    d = abs(t - CUT)
    if d < 0.3: rect(ctx, 0, 0, FW, FH, hexc('#05060a'), 0.85 * (1 - d / 0.3))
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.88); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.65); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # year tag
    if t < STOP:
        n = era(t); lt = t - ERAS[n]; pop = 0.8 + 0.2 * eout(clamp(lt / 0.35))
        label(ctx, YEARS[n], 540, 742, 50 * pop, '#ffffff', sstep(0.0, 0.25, lt) * (1 - sstep(STOP - 0.5, STOP, t)) if n else 1 - sstep(STOP - 0.5, STOP, t), bg='#1b2440')
    # captions – top band only
    captions(ctx, t, "THEY CARRIED THEIR LIGHTS...", "...SIDE BY SIDE FOR 62 YEARS.", 0.0, 1.3, 9.4)
    captions(ctx, t, "UNTIL ONE WINTER NIGHT,", "HIS LIGHT BEGAN TO FADE.", 10.0, 10.6, 12.4, col2='#ff9a7a')
    captions(ctx, t, "SHE DIDN'T SAY GOODBYE.", "", 13.0, 13.0, 15.9)
    captions(ctx, t, "HIS LIGHT WENT ON AHEAD...", "...AND BECAME A STAR.", 16.7, 17.8, CUT - 0.5)
    captions(ctx, t, "NOW, EVERY NIGHT...", "SHE TALKS TO ONE STAR.", CUT + 0.2, CUT + 1.1, 24.2)
    if t > 24.8:
        thesis(ctx, t, 24.9, "TRUE LOVE DOESN'T SAY GOODBYE.", "IT SAYS", "\u201cI'LL CATCH UP.\u201d", "Tag the couple who showed you forever.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

W, H = FW, FH
SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
