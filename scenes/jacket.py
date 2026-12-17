from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'jk', 15.0)
U = 60
FLOOR = 1350
WINTERS = [(0.0, 'WINTER · AGE 6', 0.5, '#d1342f', 1), (2.6, 'WINTER · AGE 10', 0.65, '#2ec4b6', 2), (5.2, 'WINTER · AGE 14', 0.82, '#3d7cc4', 4), (7.8, 'WINTER · AGE 17', 0.95, '#ff8a3d', 6)]
LATER = 10.4; GIFT = 15.0; OUT = 20.4
RECEIPT = ["KIDS COAT ........ $89", "KIDS COAT ....... $120", "KIDS COAT ....... $145", "KIDS COAT ....... $160"]

def winter(t):
    w = WINTERS[0]
    for x in WINTERS:
        if t >= x[0]: w = x
    return w

def room(ctx, t, door):
    vgrad(ctx, -600, FLOOR, hexc('#2b3058'), hexc('#3a3f6a'), -700, 1800)
    for i in range(-6, 16): rect(ctx, i * 110, -600, 3, FLOOR + 600, hexc('#ffffff'), 0.04)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#262a52'))
    # front door with window, snow outside
    rect(ctx, 790, FLOOR - 310, 170, 310, hexc('#07080f'))
    if door > 0:
        rect(ctx, 800, FLOOR - 300, 150, 300, hexc('#cfdcf0'), door)
        rnd = random.Random(2)
        for i in range(24): circle(ctx, 800 + rnd.uniform(0, 150), FLOOR - 300 + (rnd.uniform(0, 300) + t * 60) % 300, 2.5, hexc('#ffffff'), door)
    lw = 150 * (1 - 0.82 * door)
    rect(ctx, 800, FLOOR - 300, lw, 300, hexc('#56392a'))
    if lw > 80:
        rect(ctx, 830, FLOOR - 270, 90, 80, hexc('#9fb8d8'))
        rnd = random.Random(3)
        for i in range(10): circle(ctx, 830 + rnd.uniform(0, 90), FLOOR - 270 + (rnd.uniform(0, 80) + t * 30) % 80, 2, hexc('#ffffff'))
    # coat hooks + rack
    rect(ctx, 260, 1030, 300, 14, hexc('#6b4a30'))
    for k in range(4): circle(ctx, 290 + k * 80, 1056, 7, hexc('#c9a35a'))
    # closet (left)
    rect(ctx, 40, FLOOR - 320, 180, 320, hexc('#5a4a3a')); rect(ctx, 50, FLOOR - 310, 160, 300, hexc('#6a5a48')); circle(ctx, 196, FLOOR - 160, 5, hexc('#c9a35a'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    # bench
    rect(ctx, 300, FLOOR - 66, 220, 12, hexc('#7a5536')); rect(ctx, 312, FLOOR - 54, 10, 54, hexc('#5a3e28')); rect(ctx, 498, FLOOR - 54, 10, 54, hexc('#5a3e28'))
    warmglow(ctx, 500, 1100, 460, 0.16)

def patches(ctx, sk, n, a=1.0):
    pts = [(-0.05, 0.35), (0.12, 0.7), (-0.1, 0.95), (0.08, 0.15), (-0.12, 0.6), (0.1, 1.05)]
    u = sk['u']
    sh, hp_ = sk['sh'], sk['hip']
    cols = ['#9a7a4a', '#6a8a6a', '#8a6a8a', '#a8845a', '#6a7a9a', '#9a5a4a']
    for i in range(min(n, len(pts))):
        fx, fy = pts[i]
        x = lerp(sh[0], hp_[0], fy * 0.9) + fx * u; y = lerp(sh[1], hp_[1], fy * 0.9)
        rect(ctx, x - 7, y - 7, 14, 14, hexc(cols[i]), a)
        for k in range(3): line(ctx, [(x - 7 + k * 5, y - 9), (x - 7 + k * 5, y - 5)], 1, hexc('#f4efe4'), a)

def receipt_card(ctx, X, Y, a, n):
    if a <= 0: return
    w, h = 520, 330
    ctx.save(); ctx.translate(X, Y); ctx.rotate(0.03)
    rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, 6, hexc('#000000'), 0.25 * a); rect(ctx, -w / 2, -h / 2, w, h, hexc('#f4f1e8'), a)
    for k in range(int(w / 20)):
        ctx.new_path(); ctx.move_to(-w / 2 + k * 20, h / 2); ctx.line_to(-w / 2 + k * 20 + 10, h / 2 + 10); ctx.line_to(-w / 2 + k * 20 + 20, h / 2); ctx.close_path(); setc(ctx, hexc('#f4f1e8'), a); ctx.fill()
    ctx.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(30)
    ctx.move_to(-w / 2 + 30, -h / 2 + 50); ctx.text_path("RECEIPTS (KEPT)"); setc(ctx, hexc('#2a2f48'), a); ctx.fill()
    ctx.set_font_size(28)
    for i in range(n):
        ctx.move_to(-w / 2 + 30, -h / 2 + 105 + i * 52); ctx.text_path(RECEIPT[i]); setc(ctx, hexc('#2a2f48'), a); ctx.fill()
    ctx.restore()

CAM = [(0, 1.5, 560, 1450), (1.2, 1.35, 540, 1430), (LATER, 1.35, 540, 1430), (LATER + 0.6, 1.4, 300, 1440), (GIFT, 1.4, 420, 1440), (OUT, 1.35, 560, 1430),
       (24.0, 1.2, 640, 1410), (30, 1.1, 600, 1400)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    door = 0.0
    for (w0, lab, s, col, np_) in WINTERS: door = max(door, sstep(w0 + 1.7, w0 + 1.9, t) * (1 - sstep(w0 + 2.4, w0 + 2.6, t)))
    door = max(door, sstep(OUT + 1.0, OUT + 1.3, t))
    ctx.save(); world()
    room(ctx, t, door)
    post = []; bubbles = []
    g = sstep(0.0, LATER, t)
    old_coat = mixc(hexc('#7a5a3a'), hexc('#8a7e6e'), g)
    if t < LATER:
        w0, lab, ks, ccol, np_ = winter(t)
        lt = t - w0
        dd = dict(x=560, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.06 + 0.1 * g), coat=old_coat, skirt=False, buttons=(0, 0), hair=('short', mixc(BROWN, GREY, g)),
                  mouth='smile', brow='flat', glasses=g > 0.6)
        if lt < 0.9: dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * U, sk['sh'][1] + 0.6 * U))
        if lt > 1.6:
            dd['x'] = kf(t, [(w0 + 1.6, 560), (w0 + 2.4, 900)]); dd['pose'] = walk_pose(t * 4.5, amp=0.4); dd['alpha'] = 1 - sstep(w0 + 2.2, w0 + 2.5, t)
            post.append(('shiver', None, t))
        dsk = draw_figure(ctx, alive(dd, t, 0.4))
        patches(ctx, dsk, np_, dd.get('alpha', 1.0))
        kd = dict(x=700, ground=FLOOR, u=U * ks, f=-1, pose=dict(STAND), coat=hexc(ccol), skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='up',
                  headr=1.12 if ks < 0.7 else 1.0)
        if lt > 0.6: kd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] - 0.9 * sk['u'] + 6 * math.sin(t * 10)))
        if lt > 1.6:
            kd['x'] = kf(t, [(w0 + 1.6, 700), (w0 + 2.4, 960)]); kd['pose'] = walk_pose(t * 5, amp=0.45); kd['f'] = 1; kd['alpha'] = 1 - sstep(w0 + 2.2, w0 + 2.5, t)
        ksk = draw_figure(ctx, alive(kd, t, 1))
        if lt < 0.9:
            # gift box being opened
            bx = 630
            rect(ctx, bx - 30, FLOOR - 50, 60, 50, hexc('#f6efe2')); rect(ctx, bx - 4, FLOOR - 50, 8, 50, hexc(ccol))
            if lt < 0.5: rect(ctx, bx - 34, FLOOR - 60, 68, 12, hexc('#e8e0cc'))
        post.append(('lab', lab, sstep(w0, w0 + 0.2, t) * (1 - sstep(w0 + 1.3, w0 + 1.6, t))))
        post.append(('tag', dsk, ksk, lt))
    else:
        # 20 years later: son clears the closet, finds the jacket with receipts
        dd = dict(x=0, ground=0, u=U, f=1, coat=hexc('#6a6f88'), skirt=False, buttons=(0, 0), hair=('short', GREY), glasses=True, mouth='smile', brow='flat',
                  pose=dict(lean=0.2, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
        dd['hip'] = (420, FLOOR - 80)
        standing_dad = t > GIFT + 1.4
        if standing_dad:
            dd = dict(x=460, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.18), coat=hexc('#6a6f88'), skirt=False, buttons=(0, 0), hair=('short', GREY), glasses=True,
                      mouth='smile', brow='up')
            newk = sstep(GIFT + 2.0, GIFT + 3.2, t)
            dd['coat'] = mixc(hexc('#6a6f88'), hexc('#2e5a9a'), newk)
            if t > OUT:
                dd['x'] = kf(t, [(OUT, 460), (OUT + 3.2, 920)]); dd['pose'] = walk_pose(t * 3.5, amp=0.35); dd['alpha'] = 1 - sstep(OUT + 2.8, OUT + 3.4, t)
            if GIFT + 3.2 < t < OUT: dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.05 * U)); dd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.8 * U, sk['sh'][1] - 0.1 * U))
        if GIFT < t < GIFT + 1.4:
            dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * U, sk['sh'][1] + 0.5 * U))
        dsk = draw_figure(ctx, alive(dd, t, 0.4))
        cache['dsk'] = dsk
        if t > GIFT + 0.6: post.append(('tears', 'd', t - GIFT - 0.6))
        sx = kf(t, [(LATER, 130), (GIFT - 0.6, 130), (GIFT, 560)])
        if t > OUT: sx = kf(t, [(OUT, 560), (OUT + 3.4, 1000)])
        sd = dict(x=sx, ground=FLOOR, u=U, f=-1, pose=dict(STAND, lean=0.15), coat=hexc('#ff8a3d'), skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='flat', brow='flat')
        if t < GIFT - 0.6:
            sd['f'] = -1
            sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * U, sk['sh'][1] + 0.3 * U))
            if t > LATER + 1.4: sd['mouth'] = 'o'; sd['brow'] = 'sad'; sd['f'] = 1; sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * U, sk['sh'][1] + 0.05 * U))
        elif t < GIFT:
            sd['pose'] = walk_pose(t * 5, amp=0.45); sd['f'] = 1
        else:
            sd['f'] = -1; sd['mouth'] = 'smile'; sd['brow'] = 'up'
            if t < GIFT + 1.4: sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.8 * U, sk['sh'][1] + 0.5 * U))
            if GIFT + 3.2 < t < OUT: sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * U, sk['sh'][1] + 0.05 * U)); sd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * U, sk['sh'][1] - 0.1 * U))
            if t > GIFT + 0.4:
                sd['coat'] = mixc(hexc('#ff8a3d'), old_coat, sstep(GIFT + 3.4, GIFT + 4.2, t))
            if t > OUT: sd['pose'] = walk_pose(t * 3.5, amp=0.35); sd['f'] = 1; sd['alpha'] = 1 - sstep(OUT + 2.8, OUT + 3.4, t)
        ssk = draw_figure(ctx, alive(sd, t, 1))
        cache['ssk'] = ssk
        if t > GIFT + 4.2: patches(ctx, ssk, 6, sd.get('alpha', 1.0))
        if t < GIFT - 0.6:
            h = ssk['hand_f']
            # the old patched jacket, held up
            ctx.new_path(); ctx.move_to(h[0] - 30, h[1]); ctx.line_to(h[0] + 30, h[1]); ctx.line_to(h[0] + 36, h[1] + 90); ctx.line_to(h[0] - 36, h[1] + 90); ctx.close_path()
            setc(ctx, old_coat); ctx.fill()
            for i, (px, py) in enumerate(((-14, 20), (12, 40), (-10, 64), (16, 74))): rect(ctx, h[0] + px - 7, h[1] + py - 7, 14, 14, hexc(['#9a7a4a', '#6a8a6a', '#8a6a8a', '#a8845a'][i]))
            if t > LATER + 1.2: post.append(('tears', 's', t - LATER - 1.2))
        if GIFT - 0.6 < t < GIFT + 1.6:
            bx = (ssk['hand_f'][0] if t < GIFT + 0.6 else 520)
            by = (ssk['hand_f'][1] + 10 if t < GIFT + 0.6 else FLOOR - 140)
            rect(ctx, bx - 34, by - 20, 68, 44, hexc('#2e5a9a')); rect(ctx, bx - 4, by - 20, 8, 44, hexc('#ffd27a'))
            if t < GIFT + 0.6: circle(ctx, bx, by - 24, 8, hexc('#ffd27a'))
        if GIFT + 0.4 < t < GIFT + 2.2: bubbles.append((ssk['head'], ["Your turn", "to be warm, Dad."], sstep(GIFT + 0.4, GIFT + 0.55, t) * (1 - sstep(GIFT + 2.05, GIFT + 2.2, t))))
        if t > GIFT + 3.4: post.append(('hearts', (520, FLOOR - 320), t - GIFT - 3.4))
        if t > OUT + 1.0: post.append(('snow', None, t))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, cache['dsk'] if p[1] == 'd' else cache['ssk'], p[2], rate=0.9)
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 34, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
        elif p[0] == 'tag':
            dsk, ksk, lt = p[1], p[2], p[3]
            if 0.5 < lt < 1.6:
                a = sstep(0.5, 0.7, lt) * (1 - sstep(1.4, 1.6, lt))
                X, Y = ksk['sh'][0] + 30, ksk['sh'][1] - 10
                rect(ctx, X, Y, 40, 24, hexc('#f6efe2'), a); line(ctx, [(X, Y + 12), (X - 14, Y + 4)], 1.5, hexc('#2a2a2a'), a)
                atext(ctx, "NEW", X + 20, Y + 19, 16, hexc('#2a8a4a'), a)
    ctx.restore()
    for p in post:
        if p[0] == 'lab' and p[2] > 0: label(ctx, p[1], FW / 2, 560, 42, '#ffffff', p[2])
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    if LATER + 1.3 < t < GIFT - 0.4:
        a = sstep(LATER + 1.3, LATER + 1.6, t) * (1 - sstep(GIFT - 0.7, GIFT - 0.4, t))
        n = 1 + int(clamp((t - LATER - 1.5) / 0.4) * 3)
        receipt_card(ctx, FW / 2, 820, a, min(4, n))
    if LATER <= t < LATER + 1.3:
        label(ctx, "20 YEARS LATER", FW / 2, 560, 44, '#ffffff', sstep(LATER, LATER + 0.2, t) * (1 - sstep(LATER + 1.0, LATER + 1.3, t)))
    for st in [2.6, 5.2, 7.8, LATER]:
        if st - 0.15 < t < st + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - st) / 0.15); ctx.fill()
    a1 = sstep(0.3, 0.7, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "EVERY WINTER, A NEW COAT FOR HIM...", FW / 2, 330, 54, hexc('#ffffff'), a1)
    a2 = sstep(1.3, 1.7, t) * (1 - sstep(LATER - 0.3, LATER, t))
    atext(ctx, "...ANOTHER PATCH FOR DAD.", FW / 2, 420, 62, hexc('#ffd27a'), a2)
    a3 = sstep(LATER + 0.4, LATER + 0.8, t) * (1 - sstep(GIFT - 0.4, GIFT, t))
    atext(ctx, "HE KEPT EVERY RECEIPT.", FW / 2, 420, 62, hexc('#ff8a7a'), a3)
    a4 = sstep(GIFT + 0.2, GIFT + 0.6, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "THIS WINTER, THE NEW COAT WAS HIS.", FW / 2, 420, 52, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "HE STAYED COLD", "SO YOU", "COULD BE WARM.", "Tag your dad.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
