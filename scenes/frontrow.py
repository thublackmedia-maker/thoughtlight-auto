from kit import *

# FRONT ROW – a kid at his Christmas show keeps checking the door; his spotlight only
# lights up when the two people he waited for finally walk in.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'fr', 15.0)
STAGE = 1180          # stage floor (kids stand here)
AUD = 1430            # audience floor (mom & grandma stand here)
KU = 40               # kid size
AU = 52               # adult size
KIDS = [(300, '#d1342f', ('short', hexc('#7a4a2a'))), (420, '#2e7d5b', ('pony', hexc('#3a2418'))),
        (540, '#8a5a3a', ('short', BROWN)), (660, '#3d7cc4', ('pony', hexc('#d9a441'))), (780, '#e9a23b', ('short', hexc('#3a2418')))]
HERO_X = 540
DOOR_OPEN = 13.0
ARRIVE = 14.6          # hero sees them
SEATS = [300, 380, 480, 580, 680, 780, 880]
EMPTY = (300, 380)
MOMC = hexc('#4fb39a'); GMAC = hexc('#7d5ba6')

def spot(t):
    return 0.12 + 0.88 * sstep(ARRIVE, ARRIVE + 0.35, t)

def walls(ctx, t):
    vgrad(ctx, -400, 680, hexc('#07080f'), hexc('#121528'), -600, 1700)
    # lighting truss
    rect(ctx, -100, 590, 1300, 10, hexc('#24283c'))
    for x in (180, 360, 540, 720, 900):
        rrect(ctx, x - 22, 598, 44, 34, 8, hexc('#2c3150'))
        c = hexc('#ffd27a') if (x == 540 and t > ARRIVE) else hexc('#e6e0d0')
        circle(ctx, x, 634, 10, c, 0.8 if x != 540 else 0.4 + 0.6 * spot(t))
    # stage back wall
    vgrad(ctx, 680, STAGE, hexc('#1d2a5a'), hexc('#2a3a72'), -100, 1200)
    rnd = random.Random(4)
    for i in range(16):   # paper snowflakes hanging
        x = 170 + i * 50 + rnd.uniform(-10, 10); y = 760 + rnd.uniform(0, 260); s = rnd.uniform(9, 16)
        line(ctx, [(x, 680), (x, y - s)], 1.2, hexc('#9fb0e0'), 0.5)
        for k in range(3):
            a = k * math.pi / 3 + 0.2 * math.sin(t * 0.8 + i)
            line(ctx, [(x - s * math.cos(a), y - s * math.sin(a)), (x + s * math.cos(a), y + s * math.sin(a))], 2.4, hexc('#ffffff'), 0.85)
    label(ctx, "WINTER SHOW", 540, 812, 46, '#ffe9b0', 1.0, bg='#6a1f2a')
    # clock: 6:00 -> 6:25
    cx, cy = 860, 860; m = kf(t, [(0, 0), (12.8, 25), (30, 40)])
    circle(ctx, cx, cy, 38, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, 38, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    am = m / 60 * 2 * math.pi; ah = (6 + m / 60) / 12 * 2 * math.pi
    line(ctx, [(cx, cy), (cx + 28 * math.sin(am), cy - 28 * math.cos(am))], 3.5, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 18 * math.sin(ah), cy - 18 * math.cos(ah))], 5, hexc('#222222'))
    # stage floor + front edge
    rect(ctx, -100, STAGE, 1300, 18, hexc('#b07a46'))
    for i in range(12): rect(ctx, -100 + i * 110, STAGE, 3, 18, hexc('#8a5a32'), 0.6)
    rect(ctx, -100, STAGE + 18, 1300, 70, hexc('#5a3a22'))
    # curtains + valance
    for side in (-1, 1):
        x0 = 0 if side < 0 else 930
        rect(ctx, x0 - (100 if side < 0 else 0), 640, 250, STAGE - 640 + 18, hexc('#8e1b2a'))
        for k in range(6): rect(ctx, x0 - (100 if side < 0 else 0) + 12 + k * 40, 640, 10, STAGE - 622, hexc('#6e1220'), 0.7)
    rect(ctx, -100, 630, 1300, 70, hexc('#a3202f'))
    for k in range(14): circle(ctx, -60 + k * 90, 700, 34, hexc('#a3202f'))
    rect(ctx, -100, 628, 1300, 8, hexc('#d9a441'))
    # audience hall
    vgrad(ctx, STAGE + 88, 2300, hexc('#0d0f1c'), hexc('#05060c'), -600, 1700)
    # side door (left)
    o = sstep(DOOR_OPEN, DOOR_OPEN + 0.4, t)
    rect(ctx, -10, AUD - 280, 150, 280, hexc('#05060a'))
    if o > 0:
        rect(ctx, 0, AUD - 270, 130, 270, hexc('#ffe2a8'), o)
        gr = cairo.LinearGradient(130, 0, 520, 0); gr.add_color_stop_rgba(0, 1, 0.88, 0.6, 0.28 * o); gr.add_color_stop_rgba(1, 1, 0.88, 0.6, 0)
        ctx.new_path(); ctx.move_to(130, AUD - 270); ctx.line_to(520, AUD - 120); ctx.line_to(520, AUD + 60); ctx.line_to(130, AUD); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    dw = 130 * (1 - 0.85 * o)
    rect(ctx, 0, AUD - 270, dw, 270, hexc('#3a3046'))
    if dw > 40: circle(ctx, dw - 16, AUD - 130, 6, hexc('#d9a441'))
    rect(ctx, -10, AUD, 1300, 6, hexc('#1a1d30'))

def spotlight(ctx, t):
    s = spot(t)
    col = mixc(hexc('#aeb6c8'), hexc('#ffd27a'), sstep(ARRIVE, ARRIVE + 0.35, t))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(0, 640, 0, STAGE)
    gr.add_color_stop_rgba(0, col[0], col[1], col[2], 0.05 + 0.25 * s); gr.add_color_stop_rgba(1, col[0], col[1], col[2], 0.05 + 0.35 * s)
    ctx.new_path(); ctx.move_to(530, 640); ctx.line_to(550, 640); ctx.line_to(HERO_X + 95, STAGE); ctx.line_to(HERO_X - 95, STAGE); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.save(); ctx.translate(HERO_X, STAGE + 6); ctx.scale(100, 14); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, col, 0.2 + 0.5 * s); ctx.fill()
    if t > ARRIVE:
        q = clamp((t - ARRIVE) / 0.9)
        if q < 1:
            for k in range(14):
                a = k / 14 * 6.283
                star(ctx, HERO_X + math.cos(a) * 140 * eout(q), STAGE - 80 + math.sin(a) * 110 * eout(q), 10 * (1 - q), hexc('#fff3c4'), 1 - q)

def kid(t, i, x, col, hair):
    hero = (x == HERO_X)
    sing = int(t * 3.2 + i) % 2
    d = dict(x=x, ground=STAGE, u=KU, f=1 if x < 540 else -1, pose=dict(STAND), coat=hexc(col), skirt=hair[0] == 'pony', skirt_len=0.15, buttons=(0, 0),
             hair=hair, headr=1.15, mouth='o' if sing else 'smile', brow='up')
    if not hero:
        d['pose'] = dict(STAND, lean=0.03 * math.sin(t * 3 + i))
        return alive(d, t, i)
    d['f'] = -1
    if t < ARRIVE:
        look = 1.0 if (int(t / 1.6) % 2 == 0 or t > 8.5) else 0.0
        d['f'] = -1 if look else 1
        d['mouth'] = ('o' if sing else 'flat') if t < 8.5 else 'flat'
        d['brow'] = 'sad' if t > 3.0 else 'flat'
        d['pose'] = dict(STAND, lean=0.02, head=0.08 * look - (0.18 if t > 8.5 else 0.0))
    else:
        k = t - ARRIVE
        hop = abs(math.sin(k * 5.5)) * 22 * (1 - sstep(4.0, 5.0, k)) if k < 5 else abs(math.sin(k * 3.2)) * 8
        d['ground'] = STAGE - hop; d['mouth'] = 'o' if (k < 1.0 or sing) else 'smile'; d['brow'] = 'up'
        wave = math.sin(k * 9) * 0.25
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.2 * sk['u'], sk['sh'][1] - (0.3 + 0.5 * wave) * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * (0.55 + 0.3 * wave) * sk['u'], sk['sh'][1] - 1.35 * sk['u']))
    return alive(d, t, i)

def antlers(ctx, sk, a=1.0):
    hx, hy = sk['head']; hr = sk['hr']; c = hexc('#7a4f2a')
    for s in (-1, 1):
        bx = hx + s * hr * 0.45
        line(ctx, [(bx, hy - hr * 0.8), (bx + s * hr * 0.35, hy - hr * 1.7)], hr * 0.16, c, a)
        line(ctx, [(bx + s * hr * 0.18, hy - hr * 1.2), (bx + s * hr * 0.6, hy - hr * 1.35)], hr * 0.13, c, a)
    circle(ctx, hx + sk['f'] * hr * 0.98, hy + hr * 0.12, hr * 0.2, hexc('#ff3b3b'), a)
    if sk.get('glow'): glow(ctx, hx + sk['f'] * hr * 0.98, hy + hr * 0.12, hr * 0.8, hexc('#ff6b6b'), 0.5)

def audience(ctx, t):
    rnd = random.Random(11)
    # rows behind (lower on screen), backs of heads + phones
    for row, (y, r, dark) in enumerate([(1590, 34, '#262a44'), (1750, 40, '#1f2238'), (1930, 46, '#191b2e')]):
        for k in range(10):
            x = 40 + k * 118 + (59 if row % 2 else 0) + rnd.uniform(-10, 10)
            rrect(ctx, x - r * 1.4, y + 10, r * 2.8, 170, r, hexc(dark)); circle(ctx, x, y, r, hexc(dark))
            ctx.new_path(); ctx.arc(x, y, r, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#6f7ab0'), 0.5); ctx.stroke()
            if rnd.random() < 0.35:
                px, py = x + 20, y - 60
                rrect(ctx, px - 14, py - 22, 28, 44, 5, hexc('#9fd3ff'), 0.85); glow(ctx, px, py, 60, hexc('#9fd3ff'), 0.25)
    # front row chair backs and parents
    for x in SEATS:
        if x not in EMPTY:
            circle(ctx, x, AUD - 120, 28, hexc('#2c3150')); rrect(ctx, x - 36, AUD - 100, 72, 90, 24, hexc('#2c3150'))
            ctx.new_path(); ctx.arc(x, AUD - 120, 28, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#8a96d0'), 0.6); ctx.stroke()
            if (x // 100) % 2 == 0:
                rrect(ctx, x + 8, AUD - 200, 26, 40, 5, hexc('#9fd3ff'), 0.9); glow(ctx, x + 21, AUD - 180, 60, hexc('#9fd3ff'), 0.3)

def chairs(ctx, t):
    for x in SEATS:
        rrect(ctx, x - 38, AUD - 70, 76, 64, 10, hexc('#3a2a48'))
        rect(ctx, x - 38, AUD - 70, 76, 6, hexc('#5a466c'))
    for x in EMPTY:
        if t < ARRIVE:   # faint glow on the empty seats
            glow(ctx, x, AUD - 40, 70, hexc('#c9d3ff'), 0.12 + 0.08 * math.sin(t * 2))

def mom_gma(ctx, t, cache):
    if t < DOOR_OPEN + 0.2: return
    k = t - DOOR_OPEN
    a = sstep(0.2, 0.5, k)
    # mom hurries in, grandma follows with cane
    mx = kf(k, [(0.2, 60), (1.5, 300)]); gx = kf(k, [(0.5, 40), (2.2, 210)])
    mom = dict(x=mx, ground=AUD, u=AU, f=1, pose=run_pose(t * 7) if k < 1.5 else dict(STAND), coat=MOMC, skirt=False, buttons=(0, 0),
               hair=('pony', hexc('#3a2418')), mouth='o', brow='up', alpha=a)
    if k >= 1.5:
        mom['mouth'] = 'smile'
        if k < 6.0: mom['fa_t'] = (lambda sk: (sk['sh'][0] + (0.5 + 0.2 * math.sin(t * 9)) * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
        elif k < 9.0: mom['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.35 * sk['u']))   # wipes a tear
        else: mom['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
        mom['pose'] = dict(STAND, head=-0.15)
    gma = dict(x=gx, ground=AUD, u=AU * 0.95, f=1, pose=walk_pose(t * 5, amp=0.45) if k < 2.2 else dict(STAND, lean=0.12, head=-0.12), coat=GMAC,
               skirt=True, skirt_len=0.25, buttons=(0, 0), hair=('bun', GREY), glasses=True, mouth='smile', brow='up', alpha=a)
    gma['ba_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
    if k > 2.4: gma['fa_t'] = (lambda sk: (sk['sh'][0] + 1.05 * sk['u'], sk['sh'][1] - 0.95 * sk['u']))
    gsk = draw_figure(ctx, alive(gma, t, 3))
    h = gsk['hand_b']; line(ctx, [h, (h[0] + 6, AUD)], 5, hexc('#5a3e28'), a)
    if k > 2.4:
        h = gsk['hand_f']; rrect(ctx, h[0] - 6, h[1] - 44, 26, 40, 5, hexc('#9fd3ff'), a); glow(ctx, h[0] + 7, h[1] - 24, 50, hexc('#9fd3ff'), 0.35 * a)
    if k < 3.0: sweat(ctx, gsk, t, a * (1 - sstep(2.4, 3.0, k)))
    msk = draw_figure(ctx, alive(mom, t, 1))
    # name badge + lanyard on scrubs
    sh = msk['sh']; hp = msk['hip']
    bx, by = lerp(sh[0], hp[0], 0.45) + 4, lerp(sh[1], hp[1], 0.45)
    line(ctx, [(sh[0] - 6, sh[1] + 4), (bx, by)], 2, hexc('#ffd27a'), a); rect(ctx, bx - 8, by, 16, 20, hexc('#ffffff'), a)
    if 7.0 < k < 9.5: tear_drops(ctx, msk, k - 7.0, rate=1.2, a=a)
    cache['mom'] = msk

CAM = [(0, 1.0, 540, 1080), (2.0, 1.12, 540, 1060), (8.4, 1.12, 540, 1060), (11.8, 1.75, HERO_X - 40, 1060), (12.8, 1.75, HERO_X - 40, 1060),
       (13.2, 1.45, 300, 1240), (14.3, 1.45, 300, 1250), (14.7, 1.3, 430, 1150), (16.8, 1.25, 440, 1160), (18.5, 1.05, 540, 1100), (30, 1.0, 540, 1100)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    # keep the focus point at screen y 1060 so the caption band at the top stays clear
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    walls(ctx, t)
    spotlight(ctx, t)
    warmglow(ctx, 540, STAGE - 150, 520, 0.10 + 0.08 * sstep(ARRIVE, ARRIVE + 1, t))
    bubbles = []
    for i, (x, col, hair) in enumerate(KIDS):
        d = kid(t, i, x, col, hair)
        if x == HERO_X and t < ARRIVE: d['coat'] = mixc(hexc(col), hexc('#6c6f80'), 0.25 * sstep(3.0, 8.0, t))
        sk = draw_figure(ctx, d)
        if x == HERO_X:
            sk['glow'] = t > ARRIVE; antlers(ctx, sk); cache['hero'] = sk
            if 9.0 < t < 12.6: bubbles.append((sk['head'], ["Mom said", "she'd make it..."], sstep(9.0, 9.2, t) * (1 - sstep(12.4, 12.6, t)), True))
            if ARRIVE + 0.3 < t < ARRIVE + 2.6: bubbles.append((sk['head'], ["THAT'S MY MOM!!"], sstep(ARRIVE + 0.3, ARRIVE + 0.45, t) * (1 - sstep(ARRIVE + 2.4, ARRIVE + 2.6, t)), False))
        else:
            if int(t * 3.2 + i) % 2 and (t > ARRIVE or t < 8.5):   # music notes from the singing kids
                ph = (t * 0.7 + i * 0.3) % 1
                hx, hy = sk['head']
                ctx.save(); ctx.translate(hx + 20 + ph * 30, hy - 40 - ph * 90)
                circle(ctx, 0, 0, 7, hexc('#ffe9b0'), 1 - ph); line(ctx, [(6, 0), (6, -26)], 3, hexc('#ffe9b0'), 1 - ph); ctx.restore()
    audience(ctx, t)
    mom_gma(ctx, t, cache)
    chairs(ctx, t)
    if t > ARRIVE + 0.5:   # hearts drifting from the stage to mom
        for k in range(6):
            ph = ((t - ARRIVE) * 0.35 + k / 6) % 1
            p = bez((HERO_X - 30, STAGE - 170), (300, AUD - 260), ph, 180)
            heart(ctx, p[0], p[1], 14, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(ARRIVE + 0.5, ARRIVE + 1.2, t))
    ctx.restore()
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.75); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # captions (top band only)
    captions(ctx, t, "HE KEPT LOOKING AT THE DOOR...", "...TWO SEATS STAYED EMPTY.", 0.3, 1.4, 8.2)
    a3 = sstep(8.6, 9.0, t) * (1 - sstep(12.6, 12.9, t))
    atext(ctx, "THE SONG WAS ALMOST OVER.", FW / 2, 400, 66, hexc('#ff8a7a'), a3)
    captions(ctx, t, "THEN THE DOOR OPENED.", "STILL IN HER WORK CLOTHES.", 13.1, 14.0, 18.0)
    a4 = sstep(18.4, 18.8, t) * (1 - sstep(24.4, 24.9, t))
    atext(ctx, "HE FORGOT EVERY WORD.", FW / 2, 330, 64, hexc('#ffffff'), a4)
    a5 = sstep(19.6, 20.0, t) * (1 - sstep(24.4, 24.9, t))
    atext(ctx, "HE SANG ANYWAY. FOR HER.", FW / 2, 420, 64, hexc('#ffd27a'), a5)
    if t > 25.0:
        thesis(ctx, t, 25.1, "THEY DON'T NEED A PERFECT SHOW.", "THEY NEED YOU", "IN THE CROWD.", "Tag who always showed up for you.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
