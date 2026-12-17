from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'lb', 15.0)
U = 60
FLOOR = 1350
MOMC = hexc('#c8607a'); SONC = hexc('#3d7cc4')
SCENES_T = [(0.0, 'kitchen', None), (2.4, 'caf', 'AGE 7'), (4.2, 'caf', 'AGE 10'), (6.0, 'caf', 'AGE 15'), (9.6, 'drive', 'AGE 18'), (12.4, 'office', '15 YEARS LATER'),
            (15.4, 'momk', None)]
NOTES = [(0.6, 2.2, "You've got this!"), (2.9, 4.0, "Proud of you!"), (4.6, 5.8, "Eat your veggies ;)"), (6.5, 7.4, "Love you, kiddo"),
         (10.0, 11.4, "Wherever you go,\nyou've got this."), (13.4, 15.0, "You've got this!"), (17.2, 19.6, "Thank you for\nevery note, Mom.")]

def scene(t):
    s = SCENES_T[0]
    for x in SCENES_T:
        if t >= x[0]: s = x
    return s

def note(ctx, X, Y, s, a, rot=-0.04, sc=1.0, crumple=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(X, Y); ctx.rotate(rot); ctx.scale(sc * (1 - 0.6 * crumple), sc * (1 - 0.6 * crumple))
    w, h = 460, 230
    rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, 8, hexc('#000000'), 0.25 * a)
    rrect(ctx, -w / 2, -h / 2, w, h, 8, hexc('#fbf7ec'), a)
    for i in range(5): line(ctx, [(-w / 2 + 20, -h / 2 + 40 + i * 40), (w / 2 - 20, -h / 2 + 40 + i * 40)], 1.5, hexc('#a9c6e8'), 0.6 * a)
    if crumple > 0:
        rnd = random.Random(2)
        for i in range(8): line(ctx, [(rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, h / 2)), (rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, h / 2))], 2, hexc('#c9c2b0'), crumple * a)
    ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    lines = s.split('\n'); fs = 50 if len(lines) == 1 else 44
    ctx.set_font_size(fs)
    for i, ln in enumerate(lines):
        ex = ctx.text_extents(ln); ctx.move_to(-ex[4] / 2, (i - (len(lines) - 1) / 2) * fs * 1.2 + fs * 0.3)
        ctx.text_path(ln); setc(ctx, hexc('#2a3a7a'), a); ctx.fill()
    heart(ctx, w / 2 - 50, h / 2 - 36, 16, hexc('#ff6b8b'), a)
    ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(26)
    ctx.move_to(w / 2 - 170, h / 2 - 26); ctx.text_path("- Mom" if 'Thank' not in s else "- Your kid"); setc(ctx, hexc('#2a3a7a'), a); ctx.fill()
    ctx.restore()

def lunchbox(ctx, x, y, open_k, col='#d1342f', a=1.0):
    rrect(ctx, x - 40, y - 46, 80, 46, 8, hexc(col), a); rect(ctx, x - 14, y - 56, 28, 8, hexc('#2a2a2a'), a)
    if open_k > 0:
        ctx.save(); ctx.translate(x - 40, y - 46); ctx.rotate(-1.6 * open_k); rrect(ctx, 0, -10, 80, 12, 4, hexc(col), a); ctx.restore()
        rect(ctx, x - 12, y - 44, 24, 18, hexc('#fbf7ec'), a)

def bg(ctx, kind, t):
    pal = {'kitchen': ('#2c2445', '#3a2e52'), 'caf': ('#2b3a5a', '#3a4c6e'), 'drive': ('#7fa6d6', '#d6e8f5'), 'office': ('#262f4a', '#323d5e'), 'momk': ('#2c2445', '#3a2e52')}[kind]
    vgrad(ctx, -600, FLOOR, hexc(pal[0]), hexc(pal[1]), -700, 1800)
    if kind in ('kitchen', 'momk'):
        rect(ctx, 700, 700, 200, 220, hexc('#ffe3b0') if kind == 'kitchen' else hexc('#0b1030'))
        if kind == 'momk': circle(ctx, 840, 760, 22, hexc('#eef1ff'), 0.85)
        rect(ctx, 796, 700, 8, 220, hexc('#4a3a52')); rect(ctx, 690, 690, 220, 12, hexc('#4a3a52')); rect(ctx, 690, 916, 220, 14, hexc('#4a3a52'))
        rect(ctx, 150, FLOOR - 140, 200, 140, hexc('#d9d6ce')); rect(ctx, 150, 980, 200, 120, hexc('#c9c2b0'))
        rect(ctx, 440, FLOOR - 120, 260, 12, hexc('#7a5536')); rect(ctx, 452, FLOOR - 108, 10, 108, hexc('#5a3e28')); rect(ctx, 678, FLOOR - 108, 10, 108, hexc('#5a3e28'))
    elif kind == 'caf':
        for i in range(3): rect(ctx, 120 + i * 320, 760, 200, 120, hexc('#6f8fc0'))
        rect(ctx, 300, FLOOR - 110, 480, 12, hexc('#c9d2e0')); rect(ctx, 320, FLOOR - 98, 10, 98, hexc('#8a96b0')); rect(ctx, 750, FLOOR - 98, 10, 98, hexc('#8a96b0'))
        rrect(ctx, 860, FLOOR - 120, 70, 120, 8, hexc('#4a5a7a')); rect(ctx, 852, FLOOR - 128, 86, 10, hexc('#3a4a6a'))
    elif kind == 'drive':
        rect(ctx, 100, 900, 360, FLOOR - 900, hexc('#d9c8a8')); ctx.new_path(); ctx.move_to(70, 900); ctx.line_to(280, 760); ctx.line_to(490, 900); ctx.close_path(); setc(ctx, hexc('#8a4a3a')); ctx.fill()
        rect(ctx, 250, FLOOR - 160, 70, 160, hexc('#6b4a30'))
        rect(ctx, -700, FLOOR - 30, 2500, 30, hexc('#7aa55a'))
    elif kind == 'office':
        for i in range(4): rect(ctx, 100 + i * 230, 720, 160, 220, hexc('#1a2240'));
        rect(ctx, 400, FLOOR - 120, 340, 12, hexc('#9aa3b5')); rect(ctx, 412, FLOOR - 108, 10, 108, hexc('#6a7388')); rect(ctx, 718, FLOOR - 108, 10, 108, hexc('#6a7388'))
        rect(ctx, 600, FLOOR - 200, 100, 70, hexc('#14161f')); rect(ctx, 606, FLOOR - 194, 88, 58, hexc('#3a6ab0')); rect(ctx, 640, FLOOR - 130, 20, 10, hexc('#14161f'))
        for k in range(4): rect(ctx, 440 + k * 6, FLOOR - 140 - k * 4, 90, 6, hexc('#f6efe2'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))

def seat(t, x, col, hair, s, f, **kw):
    d = dict(x=0, ground=0, u=U * s, f=f, coat=col, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat', headr=1.12 if s < 0.7 else 1.0,
             pose=dict(lean=0.1, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    d['hip'] = (x, FLOOR - 70 - 10 * (1 - s)); d.update(kw)
    return alive(d, t, x * 0.01)

CAM = [(0, 1.5, 520, 1450), (1.4, 1.3, 540, 1420), (30, 1.3, 540, 1420)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    s0, kind, lab = scene(t)
    lt = t - s0
    ctx.save(); world()
    bg(ctx, kind, t)
    post = []; bubbles = []
    if kind == 'kitchen':
        md = dict(x=400, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.2), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', BROWN), mouth='smile', brow='flat')
        md['fa_t'] = (lambda sk: (540 + 8 * math.sin(t * 14), FLOOR - 132))
        draw_figure(ctx, alive(md, t, 0.5))
        rect(ctx, 520, FLOOR - 126, 40, 6, hexc('#fbf7ec')); lunchbox(ctx, 620, FLOOR - 120, 1.0 - sstep(1.9, 2.2, t))
        kd = dict(x=760, ground=FLOOR, u=U * 0.47, f=-1, pose=dict(STAND), coat=SONC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='up', headr=1.12)
        draw_figure(ctx, alive(kd, t, 1))
    elif kind == 'caf':
        s = 0.5 if lab == 'AGE 7' else (0.65 if lab == 'AGE 10' else 0.88)
        sd = seat(t, 450, SONC, ('short', BROWN), s, 1)
        teen = lab == 'AGE 15'
        reading = sstep(0.3, 0.6, lt)
        sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + lerp(0.8, 0.1, reading) * sk['u']))
        if teen:
            sd['mouth'] = 'flat'; sd['brow'] = 'sad'
            if lt > 1.6:
                q = sstep(1.6, 2.4, lt)
                sd['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.6 * sk['u'], 880, q), lerp(sk['sh'][1], FLOOR - 160, q)))
        ssk = draw_figure(ctx, sd)
        lunchbox(ctx, 520, FLOOR - 110, sstep(0.1, 0.3, lt), '#3d7cc4' if teen else '#d1342f')
        if teen:
            for i, (fx, c) in enumerate(((640, '#7a5fc0'), (730, '#4fa37a'))):
                fd = seat(t, fx, hexc(c), ('short', hexc('#2a1a10')), 0.88, -1)
                if 0.8 < lt < 2.6:
                    fd['mouth'] = 'o' if int(t * 8 + i) % 2 else 'smile'; fd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
                draw_figure(ctx, fd)
            if 0.8 < lt < 2.4: post.append(('haha', (690, FLOOR - 260), lt))
            if lt > 2.3:
                q = clamp((lt - 2.3) / 0.4)
                circle(ctx, lerp(880, 895, q), lerp(FLOOR - 160, FLOOR - 110, q), 10, hexc('#fbf7ec'), 1 - sstep(0.9, 1.0, q))
        if not teen:
            post.append(('smile', ssk['head'], lt))
    elif kind == 'drive':
        cxp = kf(t, [(s0, 760), (s0 + 1.8, 760), (s0 + 2.8, 1500)])
        rrect(ctx, cxp - 130, FLOOR - 96, 270, 64, 18, hexc('#c23b3b')); rrect(ctx, cxp - 70, FLOOR - 140, 150, 50, 16, hexc('#c23b3b')); rect(ctx, cxp - 56, FLOOR - 134, 122, 36, hexc('#bfe0ff'))
        for wx in (-75, 85): circle(ctx, cxp + wx, FLOOR - 28, 24, hexc('#14161f'))
        if lt < 1.8:
            sd = dict(x=640, ground=FLOOR, u=U, f=1, pose=dict(STAND), coat=SONC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='flat')
            sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.1 * U, sk['sh'][1] - 0.4 * U)); ssk = draw_figure(ctx, alive(sd, t, 1))
            h = ssk['hand_f']; rrect(ctx, h[0] - 6, h[1] - 16, 12, 20, 3, hexc('#14161f'))
            rrect(ctx, 560, FLOOR - 90, 60, 70, 8, hexc('#3a4a7a'))
        md = dict(x=kf(t, [(s0, 400), (s0 + 0.6, 520)]), ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.25), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0),
                  hair=('bun', mixc(BROWN, GREY, 0.4)), mouth='smile', brow='sad')
        if lt < 1.2: md['fa_t'] = (lambda sk: (590, FLOOR - 70))
        if lt > 2.0: md['ba_t'] = (lambda sk: (sk['sh'][0] + 0.75 * U, sk['sh'][1] - 0.95 * U + 10 * math.sin(t * 11)))
        draw_figure(ctx, alive(md, t, 0.5))
    elif kind == 'office':
        sd = seat(t, 480, SONC, ('short', BROWN), 1.0, 1, mouth='flat', brow='sad')
        sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * U, sk['sh'][1] + 0.1 * U))
        if lt > 1.0: sd['mouth'] = 'smile'
        ssk = draw_figure(ctx, sd)
        if lt < 1.0: post.append(('stress', ssk['head'], t))
        h = ssk['hand_f']; rect(ctx, h[0] - 16, h[1] - 6, 32, 20, hexc('#5a3e28'))
        if lt > 1.2: post.append(('tears', ssk, lt - 1.2))
    elif kind == 'momk':
        md = seat(t, 560, MOMC, ('bun', GREY), 1.0, 1, glasses=True, mouth='flat', brow='flat')
        md['pose'] = dict(md['pose'], lean=0.25)
        if lt > 1.6: md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.65 * U, sk['sh'][1] + 0.1 * U)); md['mouth'] = 'o' if lt < 2.4 else 'smile'; md['brow'] = 'up'
        msk = draw_figure(ctx, md)
        lunchbox(ctx, 640, FLOOR - 120, sstep(1.2, 1.5, lt))
        if lt > 2.4: post.append(('tears', msk, lt - 2.4))
        sx = kf(t, [(s0, 110), (s0 + 0.9, 720)])
        sd = dict(x=sx, ground=FLOOR, u=U, f=1 if lt < 0.9 else -1, pose=walk_pose(t * 5, amp=0.45) if lt < 0.9 else dict(STAND, lean=0.15), coat=SONC, skirt=False,
                  buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='up')
        if 0.9 < lt < 1.3: sd['fa_t'] = (lambda sk: (650, FLOOR - 130))
        if lt > 4.6:
            sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.8 * U, sk['sh'][1] + 0.1 * U))
            post.append(('oldnote', 620, FLOOR - 190, sstep(4.6, 4.9, lt)))
        if lt > 6.4:
            sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * U, sk['sh'][1] + 0.05 * U)); sd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.85 * U, sk['sh'][1] - 0.1 * U))
            post.append(('hearts', (600, FLOOR - 320), lt - 6.4))
        ssk = draw_figure(ctx, alive(sd, t, 1))
        if lt > 3.0: post.append(('tears', ssk, lt - 3.0))
        if 4.6 < lt < 6.2: bubbles.append((ssk['head'], ["I kept one.", "Every bad day."], sstep(4.7, 4.85, lt) * (1 - sstep(6.05, 6.2, lt))))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, p[1], p[2], rate=0.9)
        elif p[0] == 'haha':
            for k in range(2): atext(ctx, "HA", p[1][0] + k * 60, p[1][1] - 20 * k - 10 * math.sin(p[2] * 9 + k), 30, hexc('#ffd27a'), 0.9)
        elif p[0] == 'stress':
            for k in range(3): line(ctx, [(p[1][0] - 30 + k * 30, p[1][1] - 50), (p[1][0] - 26 + k * 30, p[1][1] - 70)], 3, hexc('#ff8a7a'), 0.8)
        elif p[0] == 'oldnote':
            ctx.save(); ctx.translate(p[1], p[2]); ctx.rotate(0.1); rect(ctx, -26, -18, 52, 36, hexc('#e9dfc6'), p[3])
            for k in range(3): line(ctx, [(-20, -8 + k * 9), (18, -8 + k * 9)], 1.5, hexc('#2a3a7a'), p[3] * 0.7)
            line(ctx, [(-26, 0), (26, 4)], 1, hexc('#b8ad94'), p[3]); ctx.restore()
        elif p[0] == 'hearts':
            for k in range(5):
                ph = (p[2] * 0.45 + k / 5) % 1
                heart(ctx, p[1][0] - 80 + k * 40, p[1][1] - ph * 180, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    # the notes, big on screen
    for (a0, a1_, s) in NOTES:
        if a0 - 0.1 < t < a1_ + 0.4:
            a = sstep(a0, a0 + 0.2, t) * (1 - sstep(a1_, a1_ + 0.25, t))
            cr = 0.0
            if s == "Love you, kiddo": cr = sstep(7.3, 7.7, t); a = sstep(a0, a0 + 0.2, t) * (1 - sstep(7.6, 7.9, t))
            if s.startswith("Wherever"): pass
            yy = 820
            note(ctx, FW / 2, yy, s, a, rot=-0.04 if int(a0) % 2 else 0.04, sc=lerp(0.8, 1.0, sstep(a0, a0 + 0.25, t)), crumple=cr)
    if lab:
        label(ctx, lab, FW / 2, 560, 44, '#ffffff', sstep(s0, s0 + 0.2, t) * (1 - sstep(s0 + 1.3, s0 + 1.6, t)))
    for (st, k, l) in SCENES_T[1:]:
        if st - 0.15 < t < st + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - st) / 0.15); ctx.fill()
    a1 = sstep(0.3, 0.7, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "EVERY DAY, A NOTE IN HIS LUNCH...", FW / 2, 330, 56, hexc('#ffffff'), a1)
    a2 = sstep(1.3, 1.7, t) * (1 - sstep(6.0, 6.4, t))
    atext(ctx, "...FOR 12 YEARS.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(7.8, 8.2, t) * (1 - sstep(12.2, 12.6, t))
    atext(ctx, "THEN HE STOPPED READING THEM.", FW / 2, 420, 58, hexc('#ff8a7a'), a3)
    a4 = sstep(13.0, 13.4, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "BUT HE KEPT ONE.", FW / 2, 420, 64, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "SHE WROTE ONE EVERY DAY.", "WRITE HER", "ONE BACK.", "Tag the mom who packed your lunch.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
