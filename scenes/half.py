from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'hf', 15.0)
U = 60
FLOOR = 1350
HX, SX = 395, 685      # his seat, her seat
HIMC = hexc('#3d6fb0'); HERC = hexc('#d0607a')
ERAS = [(0.0, '1974', 'CHOCOLATE', '#2e3a6a'), (2.4, '1981', 'PIZZA', '#3a2e5a'), (4.8, '1993', 'SANDWICH', '#2e4a5a'), (7.2, '2006', 'BLANKET', '#40305a'),
        (9.6, '2015', 'CAKE', '#2e3a6a'), (12.0, '2024', 'SOUP', '#3a3460')]
ANNIV = 14.4

def era(t):
    e = ERAS[0]
    for x in ERAS:
        if t >= x[0]: e = x
    return e

def age(t): return sstep(0.0, 14.0, t)

def seated(t, x, col, hair, f, skirt, **kw):
    g = age(t)
    d = dict(x=0, ground=0, u=U, f=f, coat=col, skirt=skirt, skirt_len=0.2, buttons=(0, 0), hair=(hair[0], mixc(hair[1], GREY, g)), glasses=g > 0.55,
             mouth='smile', brow='flat', pose=dict(lean=0.08 + 0.12 * g, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    d['hip'] = (x, FLOOR - 78); d.update(kw)
    return alive(d, t, x * 0.011)

def piece(ctx, kind, x, y, big, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(1.5, 1.5); ctx.translate(-x, -y)
    _piece(ctx, kind, x, y, big, a); ctx.restore()

def _piece(ctx, kind, x, y, big, a=1.0):
    s = 1.0 if big else 0.45
    if kind == 'CHOCOLATE':
        rect(ctx, x - 30 * s, y - 14, 60 * s, 14, hexc('#5a3220'), a)
        for i in range(int(4 * s) + 1): line(ctx, [(x - 30 * s + i * 14, y - 14), (x - 30 * s + i * 14, y)], 1.5, hexc('#3a2010'), a)
        rect(ctx, x - 30 * s, y - 14, 60 * s, 5, hexc('#c23b3b'), a)
    elif kind == 'PIZZA':
        n = 5 if big else 1
        for i in range(n):
            ctx.save(); ctx.translate(x + (i - (n - 1) / 2) * 16, y - 4); ctx.new_path(); ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(0, -30); ctx.close_path()
            setc(ctx, hexc('#f2c14e'), a); ctx.fill(); circle(ctx, 0, -10, 3, hexc('#c23b3b'), a); rect(ctx, -12, -3, 24, 4, hexc('#c8853a'), a); ctx.restore()
    elif kind == 'SANDWICH':
        w = 70 * s
        ctx.new_path(); ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y); ctx.line_to(x + w / 2 if big else x - w / 2, y - 34); ctx.close_path(); setc(ctx, hexc('#e8c27a'), a); ctx.fill()
        line(ctx, [(x - w / 2 + 6, y - 8), (x + w / 2 - 6, y - 8)], 4, hexc('#6fbf5a'), a)
    elif kind == 'CAKE':
        w = 60 * s
        rect(ctx, x - w / 2, y - 30, w, 30, hexc('#f6e3c8'), a); rect(ctx, x - w / 2, y - 34, w, 8, hexc('#ff8fb0'), a)
        circle(ctx, x, y - 40, 5, hexc('#c23b3b'), a)
    elif kind == 'SOUP':
        w = 60 if big else 40
        ctx.new_path(); ctx.arc(x, y - 18, w / 2, 0, math.pi); ctx.close_path(); setc(ctx, hexc('#e9e4da'), a); ctx.fill()
        rect(ctx, x - w / 2 + 3, y - 20, w - 6, 5, hexc('#e08a3a') if big else hexc('#e08a3a'), a * (1.0 if big else 0.5))
        if big:
            for k in range(3):
                ph = (time_holder[0] * 0.8 + k / 3) % 1
                circle(ctx, x - 10 + k * 10, y - 34 - ph * 40, 4 + ph * 4, hexc('#dfe3ea'), 0.4 * (1 - ph) * a)
time_holder = [0.0]

def room(ctx, t, col):
    vgrad(ctx, -600, FLOOR, hexc(col), mixc(hexc(col), hexc('#5a4a80'), 0.35), -700, 1800)
    for i in range(-6, 16): rect(ctx, i * 110, -600, 3, FLOOR + 600, hexc('#ffffff'), 0.04)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#262b52')); rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#454b78'))
    rect(ctx, 700, 700, 200, 230, hexc('#0b1030')); circle(ctx, 840, 760, 22, hexc('#eef1ff'), 0.85)
    rect(ctx, 796, 700, 8, 230, hexc('#3a2a40')); rect(ctx, 690, 690, 220, 12, hexc('#3a2a40')); rect(ctx, 690, 926, 220, 14, hexc('#3a2a40'))
    # pendant lamp
    line(ctx, [(540, 500), (540, 980)], 3, hexc('#1a1a2a')); ctx.new_path(); ctx.move_to(500, 1010); ctx.line_to(580, 1010); ctx.line_to(560, 975); ctx.line_to(520, 975); ctx.close_path(); setc(ctx, hexc('#e8c27a')); ctx.fill()
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    warmglow(ctx, 540, 1100, 420, 0.2)

def table(ctx):
    rect(ctx, 420, FLOOR - 124, 240, 12, hexc('#7a5536')); rect(ctx, 432, FLOOR - 112, 10, 112, hexc('#5a3e28')); rect(ctx, 638, FLOOR - 112, 10, 112, hexc('#5a3e28'))

def couch(ctx):
    rrect(ctx, 360, FLOOR - 140, 360, 80, 18, hexc('#7a3f4f')); rrect(ctx, 350, FLOOR - 250, 380, 120, 18, hexc('#6a3343'))
    rect(ctx, 372, FLOOR - 60, 12, 60, hexc('#4a2a30')); rect(ctx, 696, FLOOR - 60, 12, 60, hexc('#4a2a30'))

CAM = [(0, 1.6, 540, 1450), (1.2, 1.4, 540, 1430), (14.2, 1.4, 540, 1430), (16.0, 1.55, 560, 1450), (22.6, 1.55, 560, 1450), (24.4, 1.3, 540, 1420), (30, 1.15, 540, 1400)]

def frame(ctx, t, cache):
    time_holder[0] = t
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    e0, yr, item, col = era(t)
    if t >= ANNIV: col = '#3a2e5a'
    ctx.save(); world()
    room(ctx, t, col)
    post = []; bubbles = []
    blanket = (item == 'BLANKET' and t < ANNIV)
    lt = t - e0
    if blanket:
        couch(ctx)
        hd = seated(t, 470, HIMC, ('short', BROWN), 1, False, pose=dict(lean=-0.1, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
        hd['hip'] = (470, FLOOR - 128)
        sd = seated(t, 610, HERC, ('bun', hexc('#7a4a2a')), -1, True, pose=dict(lean=-0.1, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
        sd['hip'] = (610, FLOOR - 128)
        if lt > 0.9: hd['eyes_closed'] = False; sd['eyes_closed'] = True
        hsk = draw_figure(ctx, hd); ssk = draw_figure(ctx, sd)
        # blanket shared unevenly: slides towards her
        k = sstep(0.6, 1.4, lt)
        bx0 = lerp(450, 520, k); bx1 = lerp(640, 720, k)
        ctx.new_path(); ctx.move_to(bx0, FLOOR - 190); ctx.curve_to(bx0 + 40, FLOOR - 210, bx1 - 40, FLOOR - 210, bx1, FLOOR - 190); ctx.line_to(bx1 + 10, FLOOR - 90); ctx.line_to(bx0 - 10, FLOOR - 90); ctx.close_path()
        setc(ctx, hexc('#c8a2c8')); ctx.fill()
        if lt > 1.2: post.append(('shiver', hsk['sh'], t))
    else:
        # chairs
        for x, back in ((HX - 40, -1), (SX + 40, 1)):
            rect(ctx, x - 6, FLOOR - 220, 12, 220, hexc('#4a3226'))
        hd = seated(t, HX, HIMC, ('short', BROWN), 1, False)
        sd = seated(t, SX, HERC, ('bun', hexc('#7a4a2a')), -1, True)
        if t < ANNIV:
            give = sstep(0.5, 1.1, lt) * (1 - sstep(1.4, 1.8, lt))
            hd['fa_t'] = (lambda sk, g_=give: (lerp(sk['sh'][0] + 0.6 * U, 590, g_), lerp(sk['sh'][1] + 0.9 * U, FLOOR - 138, g_)))
            sd['mouth'] = mouthing(t) if 0.3 < lt < 1.6 else 'smile'
            sd['pose'] = dict(sd['pose'], head=-0.15)
            hd['mouth'] = 'smile'
        else:
            # 50th anniversary: she cuts the cake and slides him the big piece
            sd['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.6 * U, 520, sstep(17.0, 17.6, t) * (1 - sstep(18.2, 18.6, t))), lerp(sk['sh'][1] + 0.9 * U, FLOOR - 138, sstep(17.0, 17.6, t))))
            if t > 18.6: hd['mouth'] = 'o' if t < 19.6 else 'smile'; hd['brow'] = 'up'
            if 20.0 < t < 22.6: sd['mouth'] = mouthing(t) if t < 21.4 else 'smile'
            if t > 22.6:
                hd['fa_t'] = (lambda sk: (540, FLOOR - 150)); sd['fa_t'] = (lambda sk: (544, FLOOR - 146))
            if t > 20.6: post.append(('tears', 'h', t - 20.6))
        table(ctx)
        hsk = draw_figure(ctx, hd); ssk = draw_figure(ctx, sd)
        cache['hsk'] = hsk
        if t < ANNIV:
            # pieces on the table: big one slides to her
            k = sstep(0.6, 1.2, lt)
            piece(ctx, item, lerp(480, 610, k), FLOOR - 124, True)
            piece(ctx, item, 455, FLOOR - 124, False)
        else:
            # cake
            ck = 1 - sstep(16.6, 17.0, t)
            if ck > 0:
                rect(ctx, 500, FLOOR - 176, 80, 52, hexc('#f6e3c8'), ck); rect(ctx, 500, FLOOR - 182, 80, 12, hexc('#ff8fb0'), ck)
                atext(ctx, "50", 540, FLOOR - 136, 30, hexc('#c23b3b'), ck)
            else:
                kk = sstep(17.4, 18.2, t)
                piece(ctx, 'CAKE', lerp(560, 488, kk), FLOOR - 124, True)
                piece(ctx, 'CAKE', 600, FLOOR - 124, False)
            if 20.0 < t < 22.5: bubbles.append((ssk['head'], ["I noticed.", "Every single time."], sstep(20.0, 20.15, t) * (1 - sstep(22.35, 22.5, t))))
            if t > 22.8: post.append(('hearts', (540, FLOOR - 320), t - 22.8))
            if 18.6 < t < 19.8: post.append(('q', hsk['head'], t - 18.6))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'shiver':
            for k in range(3): line(ctx, [(p[1][0] - 40 - k * 8, p[1][1] - 10 + k * 12), (p[1][0] - 52 - k * 8, p[1][1] - 6 + k * 12)], 2, hexc('#cfe6ff'), 0.7 * abs(math.sin(p[2] * 9 + k)))
        elif p[0] == 'tears': tear_drops(ctx, cache['hsk'], p[2], rate=0.9)
        elif p[0] == 'q': atext(ctx, "?", p[1][0] + 30, p[1][1] - 50, 48, hexc('#ffffff'), 1 - sstep(0.9, 1.2, p[2]))
        elif p[0] == 'hearts':
            for k in range(5):
                ph = (p[2] * 0.45 + k / 5) % 1
                heart(ctx, p[1][0] - 80 + k * 40, p[1][1] - ph * 180, 12, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    if t < ANNIV:
        la = sstep(e0, e0 + 0.2, t) * (1 - sstep(e0 + 1.9, e0 + 2.3, t))
        label(ctx, yr + "  ·  " + item, FW / 2, 560, 42, '#ffffff', la)
        if e0 > 0 and e0 - 0.15 < t < e0 + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - e0) / 0.15); ctx.fill()
    else:
        label(ctx, "50 YEARS", FW / 2, 560, 46, '#ffd27a', sstep(ANNIV, ANNIV + 0.3, t) * (1 - sstep(16.4, 16.8, t)), bg='#5a1a24')
        if ANNIV - 0.15 < t < ANNIV + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - ANNIV) / 0.15); ctx.fill()
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "FOR 50 YEARS HE TOOK...", FW / 2, 330, 64, hexc('#ffffff'), a1)
    a2 = sstep(1.4, 1.8, t) * (1 - sstep(14.2, 14.6, t))
    atext(ctx, "...THE SMALLER HALF.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(14.8, 15.2, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "HE THOUGHT SHE NEVER NOTICED.", FW / 2, 420, 58, hexc('#ff8a7a'), a3)
    if t > 25.0:
        thesis(ctx, t, 25.3, "HE ALWAYS TOOK THE SMALLER HALF.", "SHE ALWAYS", "NOTICED.", "Tag the one who gives you the bigger half.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
