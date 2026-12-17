from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'pr', 15.0)
U = 62
FLOOR = 1350
MOMC = hexc('#7a5fc0'); SONC = hexc('#3d7cc4'); DAUC = hexc('#e07a8a')
JAR = (660, FLOOR - 150)   # jar bottom-center on the side table
NEEDS = [(2.4, 'dau', 'BRACES', 0.5), (4.9, 'son', 'SOCCER CLEATS', 0.6), (7.6, 'dau', 'COLLEGE', 0.92), (10.4, 'son', 'WEDDING', 1.0)]

def fill(t):
    keys = [(0, 0.2), (2.0, 0.62), (2.5, 0.62), (2.95, 0.0), (4.5, 0.55), (5.0, 0.55), (5.45, 0.0), (7.2, 0.8), (7.7, 0.8), (8.15, 0.0),
            (10.0, 0.7), (10.5, 0.7), (10.95, 0.0), (13.5, 0.06), (16.8, 0.06), (19.4, 1.0)]
    return kf(t, keys)

def coins_in_jar(ctx, x, yb, w, h, f, t, glowk=0.0):
    rows = int(f * 13)
    rnd = random.Random(3)
    for r in range(rows):
        for c in range(5):
            cx_ = x - w / 2 + 14 + c * (w - 28) / 4 + rnd.uniform(-3, 3) + (6 if r % 2 else 0)
            cy_ = yb - 10 - r * (h - 26) / 13
            ctx.new_path(); ctx.save(); ctx.translate(cx_, cy_); ctx.scale(12, 4.5); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
            setc(ctx, hexc('#f2c14e') if (r + c) % 3 else hexc('#d9a532')); ctx.fill()
    if glowk > 0: glow(ctx, x, yb - h * 0.6, 160, hexc('#ffd27a'), 0.6 * glowk)

def jar(ctx, x, yb, f, t, label_a=1.0, glowk=0.0, rot=0.0):
    w, h = 120, 160
    ctx.save(); ctx.translate(x, yb); ctx.rotate(rot); ctx.translate(-x, -yb)
    rrect(ctx, x - w / 2, yb - h, w, h, 18, hexc('#cfe6ff'), 0.18)
    coins_in_jar(ctx, x, yb, w, h, f, t, glowk)
    ctx.new_path(); ctx.rectangle(x - w / 2, yb - h, w, h); ctx.set_line_width(4); setc(ctx, hexc('#e8f3ff'), 0.55); ctx.stroke()
    rect(ctx, x - w / 2 - 6, yb - h - 18, w + 12, 20, hexc('#b88a4a'))
    rect(ctx, x - w / 2 + 8, yb - h + 6, 8, h - 20, hexc('#ffffff'), 0.25)
    if label_a > 0:
        rrect(ctx, x - 46, yb - h * 0.62, 92, 40, 6, hexc('#f6efe2'), label_a)
        atext(ctx, "PARIS", x, yb - h * 0.62 + 31, 30, hexc('#2a2f48'), label_a)
    ctx.restore()

def tower(ctx, x, yb, h, col, a=1.0):
    # simple lattice tower silhouette
    w = h * 0.42
    ctx.new_path(); ctx.move_to(x - w / 2, yb); ctx.curve_to(x - w * 0.22, yb - h * 0.35, x - w * 0.08, yb - h * 0.7, x - 4, yb - h)
    ctx.line_to(x + 4, yb - h); ctx.curve_to(x + w * 0.08, yb - h * 0.7, x + w * 0.22, yb - h * 0.35, x + w / 2, yb); ctx.line_to(x + w * 0.3, yb)
    ctx.curve_to(x + w * 0.18, yb - h * 0.12, x - w * 0.18, yb - h * 0.12, x - w * 0.3, yb); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    for fy, fw in ((0.32, 0.36), (0.6, 0.2)):
        rect(ctx, x - w * fw, yb - h * fy, w * fw * 2, h * 0.025, col, a)
    line(ctx, [(x, yb - h), (x, yb - h - h * 0.08)], 3, col, a)

def postcard(ctx, x, y, a, fade, rot=0.0, sc=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rect(ctx, -62, -44, 124, 88, hexc('#ffffff'), a)
    vgrad(ctx, -38, 38, mixc(hexc('#f7a86a'), hexc('#9a9aa0'), fade), mixc(hexc('#ffd9a0'), hexc('#c8c8c8'), fade), -56, 56)
    rect(ctx, -56, 38, 112, 0, hexc('#000000'))
    tower(ctx, 0, 34, 66, mixc(hexc('#3a2a4a'), hexc('#777777'), fade), a)
    ctx.restore()
    circle(ctx, x, y - 44, 5, hexc('#d1342f'), a)

def ticket(ctx, x, y, a, sc=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -48, 220, 96, 10, hexc('#f6efe2'), a); rect(ctx, 40, -48, 3, 96, hexc('#c8bfac'), a)
    atext(ctx, "PARIS", -35, 14, 44, hexc('#2a2f48'), a)
    ctx.new_path(); ctx.move_to(70, -8); ctx.line_to(96, 0); ctx.line_to(70, 8); ctx.line_to(76, 0); ctx.close_path(); setc(ctx, hexc('#3d7cc4'), a); ctx.fill()
    rect(ctx, 62, -2, 16, 4, hexc('#3d7cc4'), a)
    ctx.restore()

def room(ctx, t, door):
    vgrad(ctx, -600, FLOOR, hexc('#1d2448'), hexc('#2a3260'), -700, 1800)
    for i in range(-6, 16): rect(ctx, i * 110, -600, 3, FLOOR + 600, hexc('#2f3868'), 0.35)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#222a52')); rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#3a4270'))
    # window
    rect(ctx, 860, 640, 210, 250, hexc('#0b1030')); circle(ctx, 1000, 700, 24, hexc('#eef1ff'), 0.85)
    rect(ctx, 960, 640, 8, 250, hexc('#3a2a40')); rect(ctx, 850, 630, 230, 12, hexc('#3a2a40')); rect(ctx, 850, 886, 230, 14, hexc('#3a2a40'))
    # door left
    rect(ctx, 34, FLOOR - 300, 160, 300, hexc('#07080f'))
    if door > 0: rect(ctx, 44, FLOOR - 290, 140, 290, hexc('#ffd59a'), door)
    rect(ctx, 44, FLOOR - 290, 140 * (1 - 0.82 * door), 290, hexc('#56392a'))
    # floor
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    # side table
    rect(ctx, 560, FLOOR - 150, 200, 14, hexc('#7a5536')); rect(ctx, 572, FLOOR - 136, 10, 136, hexc('#5a3e28')); rect(ctx, 738, FLOOR - 136, 10, 136, hexc('#5a3e28'))
    # armchair
    rrect(ctx, 300, FLOOR - 150, 180, 70, 16, hexc('#7a3f4f')); rrect(ctx, 290, FLOOR - 250, 40, 180, 14, hexc('#6a3343')); rect(ctx, 312, FLOOR - 80, 12, 80, hexc('#4a2a30')); rect(ctx, 460, FLOOR - 80, 12, 80, hexc('#4a2a30'))

def kid(who, t, x, s, f, **kw):
    d = dict(x=x, ground=FLOOR, u=U * s, f=f, pose=dict(STAND), coat=SONC if who == 'son' else DAUC, skirt=(who == 'dau'), skirt_len=0.15, buttons=(0, 0),
             hair=('short', BROWN) if who == 'son' else ('pony', BROWN), mouth='smile', brow='flat', headr=1.12 if s < 0.7 else 1.0)
    d.update(kw); return alive(d, t, 1.7 if who == 'son' else 2.9)

CAM = [(0, 1.55, 620, 1440), (1.5, 1.2, 600, 1390), (12.6, 1.2, 600, 1390), (14.2, 1.45, 600, 1420), (15.8, 1.45, 600, 1420), (16.6, 1.15, 480, 1380),
       (19.8, 1.3, 560, 1400), (22.6, 1.4, 540, 1410), (23.5, 1.4, 540, 1410), (24.0, 1.1, 540, 1380), (30, 1.02, 540, 1370)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    paris = t >= 23.75
    post = []
    if not paris:
        ctx.save(); world()
        door = sstep(16.0, 16.3, t) * (1 - sstep(17.6, 17.9, t))
        room(ctx, t, door)
        g = sstep(1.0, 13.0, t)
        f = fill(t)
        fade = clamp(sum(sstep(tn + 0.2, tn + 0.8, t) for (tn, w, n, s) in NEEDS) / 4.0)
        # postcard on the wall: taken down at 14.6, found again at 17.9
        if t < 14.6: postcard(ctx, 660, 860, 1.0, fade * 0.85)
        elif t < 17.9: rect(ctx, 600, FLOOR - 158, 120, 6, hexc('#ffffff'), 0.7)  # face-down card on table
        # ---- mom ----
        sleeping = 15.8 < t < 20.0
        if t < 15.6 or t > 20.0 and t < 23.8:
            mx = 520
            need = None
            for (tn, who, nm, s) in NEEDS:
                if tn - 0.6 < t < tn + 0.75: need = (tn, who, nm, s)
            md = dict(x=mx, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.04 + 0.14 * g), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0),
                      hair=('bun', mixc(BROWN, GREY, g)), glasses=g > 0.55, mouth='smile', brow='flat')
            hold = 0.0
            if need:
                tn = need[0]; hold = sstep(tn - 0.5, tn - 0.25, t) * (1 - sstep(tn + 0.5, tn + 0.75, t))
                md['f'] = -1
            drop = (t < 2.0) or (3.1 < t < 4.4) or (5.6 < t < 7.1) or (8.3 < t < 9.9) or (11.1 < t < 13.3)
            if drop and not need:
                md['fa_t'] = (lambda sk: (JAR[0] - 4, JAR[1] - 186 + 6 * math.sin(t * 7)))
            if 13.4 < t < 14.6:
                md['fa_t'] = (lambda sk: (JAR[0] - 30, JAR[1] - 120)); md['brow'] = 'sad'; md['mouth'] = 'flat'
            if 14.6 < t < 15.6:
                md['brow'] = 'sad'; md['mouth'] = 'flat'; md['pose'] = dict(md['pose'], head=0.35)
                md['fa_t'] = (lambda sk: (lerp(660, 620, sstep(14.6, 15.0, t)), lerp(860, FLOOR - 168, sstep(14.6, 15.0, t))))
            if t > 20.0:
                md = dict(x=0, ground=0, u=U, f=1, coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', GREY), glasses=True,
                          pose=dict(lean=0.2, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)), mouth='o', brow='up')
                md['hip'] = (400, FLOOR - 92)
                if t > 21.2:
                    md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * U, sk['sh'][1] + 0.15 * U)); md['ba_t'] = (lambda sk: (sk['sh'][0] + 0.75 * U, sk['sh'][1] + 0.25 * U))
                if t > 21.9: md['mouth'] = 'smile'
            if hold > 0 and need:
                tn, who, nm, s = need
                md['fa_t'] = (lambda sk, h_=hold: (lerp(sk['sh'][0] - 0.6 * U, 455, h_), lerp(sk['sh'][1] + 0.9 * U, FLOOR - 230, h_))); md['ba_t'] = (lambda sk, h_=hold: (lerp(sk['sh'][0] + 0.2 * U, 500, h_), lerp(sk['sh'][1] + 1.0 * U, FLOOR - 190, h_)))
            msk = draw_figure(ctx, alive(md, t, 0.6))
            cache['msk'] = msk
            if t > 21.0: post.append(('tears', msk, t - 21.0))
        elif t < 20.0:
            # asleep in the armchair
            md = dict(x=0, ground=0, u=U, f=1, coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', GREY), glasses=True, eyes_closed=True,
                      pose=dict(lean=-0.1, head=0.5, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.6), fa=(0.4, 0.9)), mouth='flat', brow='flat')
            md['hip'] = (400, FLOOR - 92)
            if t < 15.8:
                md = dict(md, eyes_closed=False)
            msk = draw_figure(ctx, md)
            for k in range(2):
                ph = (t * 0.5 + k / 2) % 1
                X, Y = msk['head'][0] + 30 + ph * 30, msk['head'][1] - 40 - ph * 60
                atext(ctx, "z", X, Y, 26 + ph * 10, hexc('#c9cfe6'), 0.7 * (1 - ph))
        # ---- jar (tilted while pouring) ----
        jrot = 0.0; jx, jy = JAR
        for (tn, who, nm, s) in NEEDS:
            k = sstep(tn - 0.45, tn - 0.15, t) * (1 - sstep(tn + 0.45, tn + 0.7, t))
            if k > 0:
                jx = lerp(JAR[0], 470, k); jy = lerp(JAR[1], FLOOR - 170, k); jrot = -1.0 * k
                if 0.6 < k and tn - 0.2 < t < tn + 0.45:
                    post.append(('coinstream', (jx - 130, jy - 90), (345, FLOOR - 150), t))
        glowk = sstep(18.4, 19.4, t) * (1 - sstep(22.5, 23.4, t))
        jar(ctx, jx, jy, fill(t), t, 1.0, glowk, jrot)
        if t > 19.0 and t < 23.6:
            ctx.save(); ctx.translate(JAR[0] + 80, JAR[1] - 22); ctx.rotate(-0.1); rect(ctx, -38, -24, 76, 48, hexc('#f6efe2')); rect(ctx, -38, -24, 76, 4, hexc('#d1342f')); ctx.restore()
        if 18.0 < t < 19.6:
            for k in range(10):
                ph = ((t * 1.8) + k / 10) % 1
                star(ctx, JAR[0] - 50 + (k % 5) * 25, JAR[1] - 20 - ph * 220, 5, hexc('#fff3c4'), (1 - ph))
        # ---- kids with needs ----
        for (tn, who, nm, s) in NEEDS:
            if tn - 0.9 < t < tn + 1.4:
                kx = kf(t, [(tn - 0.9, 120), (tn - 0.45, 300)])
                al = clamp((kx - 110) / 60) * (1 - sstep(tn + 1.1, tn + 1.4, t))
                kd = kid(who, t, kx, s, 1, alpha=al, pose=walk_pose(t * 5.5, amp=0.5) if t < tn - 0.45 else dict(STAND))
                kd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.55 * sk['u'])); kd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.65 * sk['u']))
                if t > tn + 0.5: kd['mouth'] = 'o' if t < tn + 0.7 else 'smile'; kd['brow'] = 'up'
                ksk = draw_figure(ctx, kd)
                hb = ksk['hand_f']
                if t > tn + 0.1:
                    for c in range(min(5, int((t - tn) * 12))): circle(ctx, hb[0] + (c % 3 - 1) * 9, hb[1] - 4 - (c // 3) * 6, 7, hexc('#f2c14e'), al)
                if t > tn + 0.55:
                    q = clamp((t - tn - 0.55) / 0.5)
                    if q < 1: post.append(('poof', ksk['sh'], q))
                    if nm == 'BRACES': rect(ctx, ksk['head'][0] + 2, ksk['head'][1] + 8, 16, 3, hexc('#c9cfe6'), al)
                    if nm == 'COLLEGE':
                        hd = ksk['head']; rect(ctx, hd[0] - 26, hd[1] - ksk['hr'] - 6, 52, 7, hexc('#14161f'), al); rect(ctx, hd[0] - 14, hd[1] - ksk['hr'] - 2, 28, 10, hexc('#14161f'), al)
                        line(ctx, [(hd[0] + 22, hd[1] - ksk['hr'] - 4), (hd[0] + 26, hd[1] - ksk['hr'] + 18)], 2, hexc('#f2c14e'), al)
                    if nm == 'WEDDING': rrect(ctx, ksk['sh'][0] - 6, ksk['sh'][1] + 6, 12, 8, 2, hexc('#f4f4f4'), al)
                    if nm == 'SOCCER CLEATS':
                        for fx in (ksk['fl'][1] if 'fl' in ksk else None,):
                            pass
                post.append(('need', nm, ksk['head'][0], ksk['head'][1] - 70, sstep(tn - 0.5, tn - 0.3, t) * (1 - sstep(tn + 0.9, tn + 1.2, t))))
        # ---- grown kids return (16.1+) ----
        if t > 16.1 and t < 23.6:
            for who, x0, x1, tin in (('dau', 110, 700, 16.1), ('son', 110, 820, 16.4)):
                if t < tin: continue
                xx = kf(t, [(tin, x0), (tin + 1.1, x1)])
                kd = kid(who, t, xx, 0.95 if who == 'dau' else 1.0, -1 if t > tin + 1.1 else 1, alpha=clamp((xx - 110) / 60),
                         pose=walk_pose(t * 5, amp=0.45) if t < tin + 1.1 else dict(STAND))
                if 17.4 < t < 18.0 and who == 'dau': kd['mouth'] = 'o'; kd['brow'] = 'sad'
                pour = sstep(18.0, 18.2, t) * (1 - sstep(19.4, 19.6, t))
                if pour > 0:
                    kd['fa_t'] = (lambda sk: (JAR[0] + 40 + (0 if who == 'dau' else 60), JAR[1] - 200)); kd['pose'] = dict(kd['pose'], lean=0.15)
                if t > 20.3:
                    kd['mouth'] = 'smile'; kd['brow'] = 'up'
                if t > 21.6:
                    kd['x'] = kf(t, [(21.6, x1), (22.2, 520 if who == 'dau' else 610)])
                    kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
                ksk = draw_figure(ctx, kd)
                if pour > 0.5:
                    hb = ksk['hand_f']; post.append(('coinstream', (hb[0], hb[1]), (JAR[0] + (5 if who == 'dau' else 20), JAR[1] - 170), t))
                if 17.4 < t < 18.4 and who == 'dau':
                    post.append(('bubble', ksk['head'], ["Paris...?"], 1.0))
        if 20.6 < t < 23.6:
            k = sstep(20.6, 21.0, t)
            post.append(('ticket', lerp(JAR[0] + 80, 430, k), lerp(JAR[1] - 22, FLOOR - 340, k), sstep(20.6, 20.8, t), lerp(0.4, 0.8, k)))
        if t > 21.9: post.append(('hearts', (520, FLOOR - 330), t - 21.9))
        ctx.restore()
    else:
        # ---------- PARIS ----------
        ctx.save(); world()
        vgrad(ctx, -600, FLOOR, hexc('#4a3f8c'), hexc('#ffb07a'), -700, 1800)
        circle(ctx, 760, 1030, 110, hexc('#ffd79a'), 0.9)
        for k in range(10):
            rnd = random.Random(k); rect(ctx, -200 + k * 150, FLOOR - rnd.uniform(90, 200), 130, 300, hexc('#5b4a7a'), 0.8)
        tower(ctx, 700, FLOOR - 40, 760, hexc('#2a2040'))
        rect(ctx, -700, FLOOR - 40, 2500, 40, hexc('#3a2e52')); vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800)
        md = dict(x=430, ground=FLOOR - 20, u=U, f=1, pose=dict(STAND, lean=0.1), coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', GREY), glasses=True,
                  mouth='smile', brow='up')
        md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * U, sk['sh'][1] - 0.6 * U))
        msk = draw_figure(ctx, alive(md, t, 0.6))
        for who, x in (('dau', 300), ('son', 200)):
            kd = kid(who, t, x, 0.95 if who == 'dau' else 1.0, 1, ground=FLOOR - 20)
            if who == 'dau': kd['fa_t'] = (lambda sk: (msk['sh'][0] - 20, msk['sh'][1] + 10))
            else: kd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
            draw_figure(ctx, kd)
        h = msk['hand_f']
        post.append(('card', h[0] + 10, h[1] - 40))
        post.append(('tears', msk, t - 23.75))
        post.append(('hearts', (420, FLOOR - 340), t - 23.75))
        ctx.restore()
    # ---------- screen overlays ----------
    ctx.save(); world()
    for p in post:
        if p[0] == 'coinstream':
            (ax, ay), (bx, by), tt_ = p[1], p[2], p[3]
            for k in range(9):
                ph = ((tt_ * 2.6) + k / 9) % 1
                x = lerp(ax, bx, ph); y = lerp(ay, by, ph) - math.sin(ph * math.pi) * 40
                ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(9, 9 * abs(math.cos(tt_ * 9 + k))); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f2c14e')); ctx.fill()
        elif p[0] == 'poof':
            sh, q = p[1], p[2]
            ctx.new_path(); ctx.arc(sh[0], sh[1] - 10, 20 + q * 120, 0, 6.3); ctx.set_line_width(4); setc(ctx, hexc('#fff3c4'), 0.6 * (1 - q)); ctx.stroke()
        elif p[0] == 'tears':
            tear_drops(ctx, p[1], p[2], rate=1.0)
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 34, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
        elif p[0] == 'card':
            postcard(ctx, p[1], p[2], 1.0, 0.0, -0.08, 0.7)
    ctx.restore()
    for p in post:
        if p[0] == 'need':
            X, Y = M(p[2], p[3]); label(ctx, p[1], X, Y, 44, '#ffffff', p[4], bg='#151a30')
        elif p[0] == 'ticket':
            X, Y = M(p[1], p[2]); ticket(ctx, X, Y, p[3], p[4] * z * 1.4)
        elif p[0] == 'bubble':
            X, Y = M(*p[1]); bubble(ctx, X, Y - 30 * z, p[2], p[3], fs=40)
    if 23.45 < t < 24.1:
        a = math.sin(math.pi * (t - 23.45) / 0.65)
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(1, 0.97, 0.9, a); ctx.fill()
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(25.6, 26.2, t))
    atext(ctx, "SHE SAVED FOR PARIS...", FW / 2, 330, 64, hexc('#ffffff'), a1)
    a2 = sstep(1.6, 2.0, t) * (1 - sstep(13.6, 14.0, t))
    atext(ctx, "...FOR 30 YEARS.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(14.2, 14.6, t) * (1 - sstep(22.9, 23.4, t))
    atext(ctx, "SHE NEVER WENT.", FW / 2, 420, 64, hexc('#ff8a7a'), a3)
    if t > 26.0:
        thesis(ctx, t, 26.2, "SHE SPENT HER DREAMS", "ON YOURS.", "", "What did your mom give up for you?")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
