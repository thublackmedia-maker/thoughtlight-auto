from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'en', 15.0)
U = 60
FLOOR = 1350
MOMC = hexc('#b8603a'); SONC = hexc('#3d7cc4'); TCHC = hexc('#5a9a7a')
PTN = 2.4; NIGHTS = 6.6; GRAD = 12.8
CARDS = [(0.6, 2.2, 'APPLE', 'táo'), (7.0, 7.9, 'TEACHER', ''), (8.0, 8.9, 'HOMEWORK', ''), (9.0, 10.2, 'PROUD', '')]

def card(ctx, X, Y, word, a, sub='', rot=0.0, sc=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(X, Y); ctx.rotate(rot); ctx.scale(sc, sc)
    w, h = 440, 250
    rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, 14, hexc('#000000'), 0.25 * a); rrect(ctx, -w / 2, -h / 2, w, h, 14, hexc('#fbf7ec'), a)
    rect(ctx, -w / 2, -h / 2 + 30, w, 3, hexc('#e06a6a'), 0.6 * a)
    atext(ctx, word, 0, 34, 86, hexc('#2a3a7a'), a)
    ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(26)
    ctx.move_to(w / 2 - 150, h / 2 - 24); ctx.text_path("(practice x100)"); setc(ctx, hexc('#7a7a8a'), a); ctx.fill()
    ctx.restore()

def bg(ctx, kind, t):
    if kind == 'kitchen':
        vgrad(ctx, -600, FLOOR, hexc('#1c2040'), hexc('#2a2e52'), -700, 1800)
        rect(ctx, 700, 700, 200, 220, hexc('#0b1030')); circle(ctx, 840, 760, 22, hexc('#eef1ff'), 0.85)
        rect(ctx, 796, 700, 8, 220, hexc('#4a3a52')); rect(ctx, 690, 690, 220, 12, hexc('#4a3a52')); rect(ctx, 690, 916, 220, 14, hexc('#4a3a52'))
        rect(ctx, 400, FLOOR - 120, 280, 12, hexc('#7a5536')); rect(ctx, 412, FLOOR - 108, 10, 108, hexc('#5a3e28')); rect(ctx, 658, FLOOR - 108, 10, 108, hexc('#5a3e28'))
        line(ctx, [(540, 600), (540, 960)], 3, hexc('#1a1a2a')); ctx.new_path(); ctx.move_to(500, 990); ctx.line_to(580, 990); ctx.line_to(560, 955); ctx.line_to(520, 955); ctx.close_path(); setc(ctx, hexc('#e8c27a')); ctx.fill()
        warmglow(ctx, 540, 1100, 380, 0.28)
    elif kind == 'class':
        vgrad(ctx, -600, FLOOR, hexc('#2e4a5a'), hexc('#3c5e6e'), -700, 1800)
        rect(ctx, 100, 800, 420, 220, hexc('#2f4a3a')); rect(ctx, 92, 792, 436, 10, hexc('#8a6a40')); rect(ctx, 92, 1018, 436, 12, hexc('#8a6a40'))
        rect(ctx, 400, FLOOR - 120, 300, 12, hexc('#c8a86a')); rect(ctx, 412, FLOOR - 108, 10, 108, hexc('#6b6f80')); rect(ctx, 678, FLOOR - 108, 10, 108, hexc('#6b6f80'))
    else:
        vgrad(ctx, -600, FLOOR, hexc('#1a1430'), hexc('#2a2048'), -700, 1800)
        rect(ctx, -700, 600, 2500, 40, hexc('#8a1a2a'));
        for k in range(14): rect(ctx, -400 + k * 110, 640, 50, 120, hexc('#7a1424'))
        label(ctx, "CLASS OF 2026", 640, 720, 40, '#ffd27a', 0.9, bg='#2a2048')
        rect(ctx, 480, FLOOR - 240, 1000, 240, hexc('#3a2a20')); rect(ctx, 480, FLOOR - 246, 1000, 8, hexc('#5a4030'))
        rect(ctx, 700, FLOOR - 400, 80, 160, hexc('#5a4030')); rect(ctx, 690, FLOOR - 408, 100, 12, hexc('#6a5040'))
        gr = cairo.RadialGradient(740, FLOOR - 400, 0, 740, FLOOR - 400, 360); gr.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35); gr.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
        ctx.new_path(); ctx.rectangle(300, 400, 900, 1000); ctx.set_source(gr); ctx.fill()
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))

def seat(t, x, y, col, hair, s, f, **kw):
    d = dict(x=0, ground=0, u=U * s, f=f, coat=col, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat', headr=1.12 if s < 0.7 else 1.0,
             pose=dict(lean=0.1, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    d['hip'] = (x, y); d.update(kw)
    return alive(d, t, x * 0.01)

CAM = [(0, 1.5, 540, 1450), (1.2, 1.35, 540, 1430), (GRAD, 1.35, 540, 1430), (GRAD + 0.3, 1.1, 560, 1400), (30, 1.06, 560, 1390)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    kind = 'kitchen' if t < PTN or NIGHTS <= t < GRAD else ('class' if t < NIGHTS else 'stage')
    ctx.save(); world()
    bg(ctx, kind, t)
    post = []; bubbles = []
    g = sstep(0, GRAD, t)
    mhair = ('bun', mixc(hexc('#1a1010'), GREY, g * 0.8))
    if kind == 'kitchen':
        asleep = t > 10.6
        md = seat(t, 450, FLOOR - 78, MOMC, mhair, 1.0, 1, skirt=True, skirt_len=0.2, mouth=mouthing(t) if not asleep else 'flat', glasses=g > 0.5)
        md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * U, sk['sh'][1] + 0.35 * U))
        if asleep:
            md['pose'] = dict(md['pose'], lean=0.7, head=0.6); md['eyes_closed'] = True; md.pop('fa_t')
        msk = draw_figure(ctx, md)
        n = 3 if t < PTN else int(6 + (t - NIGHTS) * 6)
        rnd = random.Random(5)
        for k in range(min(n, 40)):
            x = 520 + rnd.uniform(0, 120); y = FLOOR - 126 - (k // 6) * 4
            ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(-0.3, 0.3)); rect(ctx, -14, -3, 28, 6, hexc('#fbf7ec')); ctx.restore()
        if NIGHTS <= t:
            post.append(('lab', 'EVERY NIGHT', sstep(NIGHTS, NIGHTS + 0.2, t) * (1 - sstep(NIGHTS + 1.0, NIGHTS + 1.3, t))))
        if t > 11.0:
            sx = kf(t, [(11.0, 900), (11.6, 640)])
            sd = dict(x=sx, ground=FLOOR, u=U * 0.9, f=-1, pose=walk_pose(t * 4, amp=0.4) if t < 11.6 else dict(STAND, lean=0.25), coat=SONC, skirt=False, buttons=(0, 0),
                      hair=('short', hexc('#1a1010')), mouth='flat', brow='sad')
            if t > 11.8: sd['fa_t'] = (lambda sk: (msk['sh'][0] + 20, msk['sh'][1] - 10))
            draw_figure(ctx, alive(sd, t, 1))
            if t > 11.9:
                ctx.new_path(); ctx.move_to(msk['sh'][0] - 40, msk['sh'][1] - 10); ctx.curve_to(msk['sh'][0] + 20, msk['sh'][1] - 30, msk['sh'][0] + 60, msk['sh'][1], msk['sh'][0] + 50, msk['sh'][1] + 60)
                ctx.line_to(msk['sh'][0] - 50, msk['sh'][1] + 60); ctx.close_path(); setc(ctx, hexc('#9a8fbf'), sstep(11.9, 12.2, t)); ctx.fill()
    elif kind == 'class':
        lt = t - PTN
        td = seat(t, 720, FLOOR - 78, TCHC, ('bun', BROWN), 1.0, -1, skirt=True, skirt_len=0.2)
        if 1.6 < lt < 2.4: td['brow'] = 'up'; td['mouth'] = 'o'
        draw_figure(ctx, td)
        md = seat(t, 400, FLOOR - 78, MOMC, mhair, 1.0, 1, skirt=True, skirt_len=0.2, mouth='smile')
        if 0.4 < lt < 2.0: md['mouth'] = mouthing(t)
        if lt > 2.4: md['brow'] = 'sad'
        msk = draw_figure(ctx, md)
        kd = seat(t, 300, FLOOR - 70, SONC, ('short', hexc('#1a1010')), 0.55, 1, mouth='flat', brow='sad')
        if lt > 1.4:
            kd['fa_t'] = (lambda sk: (sk['head'][0] + 6 if 'head' in sk else sk['sh'][0], sk['sh'][1] - 0.6 * sk['u'])); kd['ba_t'] = kd['fa_t']; kd['pose'] = dict(kd['pose'], head=0.4, lean=0.3)
        ksk = draw_figure(ctx, kd)
        if 0.4 < lt < 2.2: bubbles.append((msk['head'], ["My son... he is", "good boy... yes?"], sstep(0.4, 0.55, lt) * (1 - sstep(2.05, 2.2, lt))))
        if lt > 1.4: post.append(('blush', ksk))
        post.append(('lab', 'PARENT-TEACHER NIGHT', sstep(0.0, 0.2, lt) * (1 - sstep(1.1, 1.4, lt))))
    else:
        lt = t - GRAD
        # audience (front row, backs to us is hard in profile: seated facing right toward stage)
        for i, (x, col) in enumerate(((120, hexc('#4a5a7a')), (230, MOMC), (340, hexc('#5a7a5a')), (450, hexc('#7a5a7a')))):
            ad = seat(t, x, FLOOR - 78, col, mhair if i == 1 else ('short', hexc('#2a1a10')), 1.0, 1)
            if i == 1:
                ad['glasses'] = True; ad['skirt'] = True; ad['skirt_len'] = 0.2
                if lt > 3.0: ad['brow'] = 'up'; ad['mouth'] = 'o' if lt < 6.0 else 'smile'
                if lt > 6.4:
                    ad = dict(x=230, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.05), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=mhair, glasses=True, mouth='smile', brow='up')
                    ad['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * U, sk['sh'][1] - 0.1 * U)); ad['ba_t'] = (lambda sk: (sk['sh'][0] + 0.4 * U, sk['sh'][1] - 0.05 * U))
                msk = draw_figure(ctx, ad); cache['msk'] = msk
                if lt > 3.4: post.append(('tears', msk, lt - 3.4))
            else:
                if lt > 7.0: ad['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * U + 5 * math.sin(t * 16 + i), sk['sh'][1] + 0.1 * U)); ad['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * U - 5 * math.sin(t * 16 + i), sk['sh'][1] + 0.1 * U))
                draw_figure(ctx, ad)
        for i, x in enumerate((120, 230, 340, 450)): rect(ctx, x - 40, FLOOR - 76, 70, 10, hexc('#3a3a4a'))
        if lt < 9.6:
            sd = dict(x=800, ground=FLOOR - 240, u=U, f=-1, pose=dict(STAND), coat=hexc('#1a1a2a'), skirt=False, buttons=(0, 0), hair=('short', hexc('#1a1010')), mouth='smile', brow='flat')
            if 1.0 < lt < 6.0: sd['mouth'] = mouthing(t)
            if 6.0 < lt: sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.4 * U, sk['sh'][1] - 0.9 * U)); sd['brow'] = 'up'
            ssk = draw_figure(ctx, alive(sd, t, 2))
            hd = ssk['head']; rect(ctx, hd[0] - 30, hd[1] - ssk['hr'] - 6, 60, 8, hexc('#14161f')); rect(ctx, hd[0] - 16, hd[1] - ssk['hr'] - 2, 32, 12, hexc('#14161f'))
            line(ctx, [(hd[0] - 26, hd[1] - ssk['hr'] - 4), (hd[0] - 30, hd[1] - ssk['hr'] + 20)], 2, hexc('#ffd27a'))
            if 6.0 < lt: h = ssk['hand_f']; rect(ctx, h[0] - 16, h[1] - 12, 32, 22, hexc('#fbf7ec'))
            cache['ssk'] = ssk
            if 1.0 < lt < 3.0: bubbles.append((ssk['head'], ["My mom learned English", "from flashcards at night..."], sstep(1.0, 1.15, lt) * (1 - sstep(2.85, 3.0, lt))))
            if 3.1 < lt < 5.4: bubbles.append((ssk['head'], ["...so she could talk", "to my teachers."], sstep(3.1, 3.25, lt) * (1 - sstep(5.25, 5.4, lt))))
            if 7.6 < lt < 9.4: bubbles.append((ssk['head'], ["I'm proud of YOU, Mom."], sstep(7.6, 7.75, lt) * (1 - sstep(9.25, 9.4, lt))))
            if lt > 5.6: post.append(('tears', ssk, lt - 5.6))
        else:
            sx = kf(t, [(GRAD + 9.6, 520), (GRAD + 10.4, 310)])
            sd = dict(x=sx, ground=FLOOR, u=U, f=-1, pose=walk_pose(t * 5, amp=0.4) if t < GRAD + 10.4 else dict(STAND, lean=0.15), coat=hexc('#1a1a2a'), skirt=False,
                      buttons=(0, 0), hair=('short', hexc('#1a1010')), mouth='smile', brow='up')
            if t > GRAD + 10.4: sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * U, sk['sh'][1] + 0.05 * U)); sd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * U, sk['sh'][1] - 0.1 * U))
            draw_figure(ctx, alive(sd, t, 2))
            post.append(('hearts', (270, FLOOR - 330), t - GRAD - 10.4))
        post.append(('lab', 'GRADUATION DAY', sstep(GRAD, GRAD + 0.2, t) * (1 - sstep(GRAD + 1.0, GRAD + 1.3, t))))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, p[1], p[2], rate=0.9)
        elif p[0] == 'blush':
            for k in range(3): line(ctx, [(p[1]['head'][0] - 30 + k * 30, p[1]['head'][1] - 40), (p[1]['head'][0] - 26 + k * 30, p[1]['head'][1] - 56)], 3, hexc('#ff8a7a'), 0.8)
        elif p[0] == 'hearts' and p[2] > 0:
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 34, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for p in post:
        if p[0] == 'lab' and p[2] > 0: label(ctx, p[1], FW / 2, 560, 42, '#ffffff', p[2])
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=38)
    for (a0, a1_, w, sub) in CARDS:
        if a0 - 0.1 < t < a1_ + 0.3:
            card(ctx, FW / 2, 820, w, sstep(a0, a0 + 0.15, t) * (1 - sstep(a1_, a1_ + 0.2, t)), rot=0.03 if len(w) % 2 else -0.03)
    if GRAD + 6.0 < t < GRAD + 7.6:
        card(ctx, FW / 2, 820, 'PROUD', sstep(GRAD + 6.0, GRAD + 6.2, t) * (1 - sstep(GRAD + 7.3, GRAD + 7.6, t)), rot=-0.03)
    for st in [PTN, NIGHTS, GRAD]:
        if st - 0.15 < t < st + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - st) / 0.15); ctx.fill()
    a1 = sstep(0.3, 0.7, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "SHE LEARNED ENGLISH AT NIGHT...", FW / 2, 330, 58, hexc('#ffffff'), a1)
    a2 = sstep(1.3, 1.7, t) * (1 - sstep(PTN + 1.2, PTN + 1.5, t))
    atext(ctx, "...ONE CARD AT A TIME.", FW / 2, 420, 62, hexc('#ffd27a'), a2)
    a3 = sstep(PTN + 1.6, PTN + 2.0, t) * (1 - sstep(GRAD - 0.3, GRAD, t))
    atext(ctx, "HE WAS EMBARRASSED OF HER ACCENT.", FW / 2, 420, 52, hexc('#ff8a7a'), a3)
    a4 = sstep(GRAD + 5.6, GRAD + 6.0, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "NOW HE'S PROUD OF IT.", FW / 2, 420, 62, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "SHE LEARNED A WHOLE LANGUAGE", "JUST TO BE PART", "OF YOUR WORLD.", "Tag a parent who learned for you.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
