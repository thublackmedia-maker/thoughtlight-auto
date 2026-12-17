from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'tc', 15.0)
U = 60
FLOOR = 1350
TCHC = hexc('#5a9a7a'); SAMC = hexc('#8a8a9a')
DESKS = [380, 560, 740]
KIDS = [(380, hexc('#e07a3a'), ('pony', BROWN), True), (560, SAMC, ('short', hexc('#2a1a10')), False), (740, hexc('#3d7cc4'), ('short', BROWN), False)]
LATER = 11.2; ARRIVE = 14.0; SAM = 20.6

def plant(ctx, x, y, h, wilt=0.0, bloom=0.0, col='#ff6b8b', scale=1.0, a=1.0):
    s = scale
    ctx.new_path(); ctx.move_to(x - 18 * s, y - 30 * s); ctx.line_to(x + 18 * s, y - 30 * s); ctx.line_to(x + 13 * s, y); ctx.line_to(x - 13 * s, y); ctx.close_path(); setc(ctx, hexc('#c0663a'), a); ctx.fill()
    rect(ctx, x - 20 * s, y - 34 * s, 40 * s, 7 * s, hexc('#a8552e'), a)
    if h <= 0: return
    green = mixc(hexc('#4fae5a'), hexc('#9a7a4a'), wilt)
    tipx = x + wilt * 22 * s; tipy = y - 34 * s - h * s * (1 - 0.45 * wilt)
    ctx.new_path(); ctx.move_to(x, y - 34 * s); ctx.curve_to(x, y - 34 * s - h * s * 0.5, tipx - wilt * 10, tipy + wilt * 10, tipx, tipy); ctx.set_line_width(4 * s); setc(ctx, green, a); ctx.stroke()
    for k in range(int(h / 22) + 1):
        ly = y - 34 * s - (k + 0.6) * 20 * s * (1 - 0.45 * wilt)
        if ly < tipy + 6: break
        for side in (-1, 1):
            ctx.save(); ctx.translate(x + wilt * 6 * k, ly); ctx.rotate(side * (0.9 + wilt * 0.7))
            ctx.new_path(); ctx.save(); ctx.scale(12 * s, 5 * s); ctx.arc(1, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, green, a); ctx.fill(); ctx.restore()
    if bloom > 0:
        for k in range(6):
            ang = k * 1.047 + 0.3
            circle(ctx, tipx + math.cos(ang) * 9 * s * bloom, tipy + math.sin(ang) * 9 * s * bloom, 7 * s * bloom, hexc(col), a)
        circle(ctx, tipx, tipy, 5 * s * bloom, hexc('#ffd27a'), a)

def room(ctx, t, night, door):
    vgrad(ctx, -600, FLOOR, mixc(hexc('#2e4a5a'), hexc('#141c2e'), night), mixc(hexc('#3c5e6e'), hexc('#1c2640'), night), -700, 1800)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#2a3e4a'))
    rect(ctx, 100, 800, 420, 220, hexc('#2f4a3a')); rect(ctx, 92, 792, 436, 10, hexc('#8a6a40')); rect(ctx, 92, 1018, 436, 12, hexc('#8a6a40'))
    ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(54)
    ctx.move_to(140, 900); ctx.text_path("A  B  C   1+1=2"); setc(ctx, hexc('#e8efe8'), 0.8); ctx.fill()
    rect(ctx, 820, 740, 200, 240, hexc('#bfe0ff') if night < 0.5 else hexc('#0b1030'))
    rect(ctx, 916, 740, 8, 240, hexc('#4a3a52')); rect(ctx, 810, 730, 220, 12, hexc('#4a3a52')); rect(ctx, 810, 976, 220, 14, hexc('#4a3a52'))
    # door far left
    rect(ctx, -160, FLOOR - 300, 160, 300, hexc('#07080f'))
    if door > 0: rect(ctx, -150, FLOOR - 290, 140, 290, hexc('#ffe3b0'), door)
    rect(ctx, -150, FLOOR - 290, 140 * (1 - 0.82 * door), 290, hexc('#56392a'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2a36'), hexc('#0c0c14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a4a5a'))
    # teacher desk
    rect(ctx, 60, FLOOR - 130, 200, 14, hexc('#7a5536')); rect(ctx, 70, FLOOR - 116, 180, 116, hexc('#6a4a2e'))

def desk(ctx, x):
    rect(ctx, x - 60, FLOOR - 112, 120, 10, hexc('#c8a86a')); rect(ctx, x - 52, FLOOR - 102, 8, 102, hexc('#6b6f80')); rect(ctx, x + 44, FLOOR - 102, 8, 102, hexc('#6b6f80'))

def seated(t, x, col, hair, skirt, **kw):
    d = dict(x=0, ground=0, u=U * 0.55, f=-1, coat=col, skirt=skirt, skirt_len=0.12, buttons=(0, 0), hair=hair, mouth='smile', brow='flat', headr=1.12,
             pose=dict(lean=0.05, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    d['hip'] = (x + 40, FLOOR - 66); d.update(kw)
    return alive(d, t, x * 0.01)

CAM = [(0, 1.45, 540, 1440), (1.2, 1.25, 520, 1410), (2.6, 1.45, 560, 1440), (8.8, 1.45, 560, 1440), (9.4, 1.2, 480, 1400), (30, 1.12, 460, 1390)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    night = sstep(5.8, 6.1, t) * (1 - sstep(8.8, 9.1, t))
    door = sstep(ARRIVE - 0.2, ARRIVE + 0.2, t)
    ctx.save(); world()
    room(ctx, t, night, door)
    post = []; bubbles = []
    later = t >= LATER
    # plant states
    def kid_plant(i):
        if later: return 70 if i != 1 else 90, 0.0, 1.0
        base = 26 + 30 * sstep(0.4, 2.4, t)
        if i == 1:
            wilt = 1 - sstep(4.4, 5.4, t)
            h = 22 + 40 * sstep(4.4, 5.6, t) + 30 * sstep(6.4, 8.6, t)
            bloom = sstep(9.6, 10.4, t)
            return h, wilt, bloom
        return base + 10 * sstep(6, 9, t), 0.0, sstep(9.6, 10.4, t) * 0.8
    # ---------- kids (school year) ----------
    if not later:
        for i, (x, col, hair, sk_) in enumerate(KIDS):
            if 6.0 < t < 9.0 and i != 1: continue
            leave = 1 - sstep(10.4, 10.9, t) if i != 1 else 1.0
            kd = seated(t, x, col, hair, sk_, alpha=leave)
            if i == 1:
                kd['mouth'] = 'flat' if t < 4.6 else 'smile'; kd['brow'] = 'sad' if t < 4.6 else 'up'
                if 2.6 < t < 4.6: kd['pose'] = dict(kd['pose'], head=0.35, lean=0.2)
                if 4.4 < t < 5.6: kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
                if 6.0 < t < 9.0: kd['fa_t'] = (lambda sk: (x - 20 + 3 * math.sin(t * 14), FLOOR - 118)); kd['pose'] = dict(kd['pose'], head=0.3, lean=0.2)
                if 9.6 < t < 11.0:
                    kd = dict(x=x - 30, ground=FLOOR, u=U * 0.55, f=-1, pose=dict(STAND, lean=0.2), coat=col, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='up', headr=1.12)
                    kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] + 0.1 * sk['u'])); kd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
            if leave > 0.01:
                ksk = draw_figure(ctx, kd)
                if i == 1: cache['sam'] = ksk
            desk(ctx, x)
            h, wilt, bloom = kid_plant(i)
            plant(ctx, x - 20, FLOOR - 112, h, wilt, bloom, ['#ff6b8b', '#ffd27a', '#9a7fff'][i])
            if i != 1 and t < 2.6:
                rrect(ctx, x + 10, FLOOR - 140, 30, 26, 5, hexc('#3d7cc4') if i == 0 else hexc('#d1342f'))
        # teacher
        tx = kf(t, [(0, 880), (0.4, 800), (1.1, 760), (1.6, 620), (2.2, 440), (2.6, 440), (3.0, 640)])
        td = dict(x=tx, ground=FLOOR, u=U, f=-1, pose=walk_pose(t * 4, amp=0.4), coat=TCHC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', BROWN), mouth='smile', brow='flat')
        if t < 2.6:
            td['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * U, sk['sh'][1] + 0.3 * U))
            post.append(('water', 'can'))
        elif t < 6.0:
            td['x'] = kf(t, [(2.6, 440), (3.0, 650)]); td['f'] = -1
            td['pose'] = walk_pose(t * 4, amp=0.4) if t < 3.0 else dict(STAND, lean=0.3, head=0.25)
            if t > 3.6: td['brow'] = 'sad'
            if 4.0 < t < 5.0: td['fa_t'] = (lambda sk: (lerp(sk['sh'][0] - 0.3 * U, 600, sstep(4.0, 4.4, t)), FLOOR - 150))
        elif t < 9.0:
            td = dict(x=0, ground=0, u=U, f=-1, coat=TCHC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', BROWN), mouth='smile', brow='flat',
                      pose=dict(lean=0.25, head=0.2, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
            td['hip'] = (660, FLOOR - 76); td['fa_t'] = (lambda sk: (560, FLOOR - 120))
        else:
            td['x'] = 520; td['f'] = 1; td['pose'] = dict(STAND, lean=0.1)
            if t > 9.6: td['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * U, sk['sh'][1] + 0.1 * U)); td['ba_t'] = (lambda sk: (sk['sh'][0] + 0.8 * U, sk['sh'][1] + 0.0 * U))
        tsk = draw_figure(ctx, alive(td, t, 0.6))
        cache['tsk'] = tsk
        if t < 2.6:
            h = tsk['hand_f']; rrect(ctx, h[0] - 16, h[1] - 8, 30, 22, 5, hexc('#7aa5c8'))
            post.append(('stream', (h[0] - 18, h[1] - 4), t))
        if 3.9 < t < 5.0:
            h = tsk['hand_f']; ctx.new_path(); ctx.move_to(h[0] - 14, h[1]); ctx.line_to(h[0] + 14, h[1]); ctx.line_to(h[0] + 14, h[1] - 20); ctx.close_path(); setc(ctx, hexc('#e8c27a')); ctx.fill()
        if 2.6 < t < 4.4: post.append(('lab', 'NO LUNCH. AGAIN.', 560, FLOOR - 280, sstep(2.8, 3.0, t) * (1 - sstep(4.2, 4.4, t))))
        if 6.0 < t < 9.0:
            warmglow(ctx, 560, FLOOR - 200, 300, 0.25)
            post.append(('lab', 'AFTER SCHOOL', 560, FLOOR - 300, sstep(6.1, 6.3, t) * (1 - sstep(7.4, 7.7, t))))
        if 4.4 < t < 6.0 or 7.0 < t < 8.6:
            for k in range(6):
                ph = ((t * 1.4) + k / 6) % 1
                star(ctx, 525 + (k % 3) * 14, FLOOR - 150 - ph * 90, 4, hexc('#fff3c4'), 1 - ph)
        if 9.6 < t: post.append(('hearts', (520, FLOOR - 300), t - 9.6))
    else:
        # ---------- 30 years later ----------
        for i, x in enumerate(DESKS):
            desk(ctx, x)
        bloomk = [sstep(ARRIVE + 1.2 + i * 0.5, ARRIVE + 1.7 + i * 0.5, t) for i in range(5)]
        spots = [(330, '#ff6b8b'), (430, '#9a7fff'), (520, '#ffd27a'), (640, '#ff8a3d'), (760, '#7ad1ff')]
        # adults
        jobs = [('NURSE', hexc('#4fa3c4')), ('PILOT', hexc('#2a3a6a')), ('CHEF', hexc('#f4f4f4')), ('TEACHER', hexc('#c87a9a')), ('FIREFIGHTER', hexc('#c23b3b'))]
        for i, (job, col) in enumerate(jobs):
            ta = ARRIVE + i * 0.5
            if t < ta: continue
            tx_ = spots[i][0] + 60
            ax = kf(t, [(ta, -80), (ta + 1.0, tx_)])
            ad = dict(x=ax, ground=FLOOR, u=U * (0.95 + 0.05 * (i % 2)), f=1 if t < ta + 1.0 else -1, pose=walk_pose(t * 5, amp=0.45) if t < ta + 1.0 else dict(STAND, lean=0.05),
                      coat=col, skirt=i % 2 == 0, skirt_len=0.15, buttons=(0, 0), hair=(['pony', 'short', 'short', 'bun', 'short'][i], [BROWN, hexc('#2a1a10'), hexc('#7a4a2a'), BROWN, hexc('#2a1a10')][i]),
                      mouth='smile', brow='up')
            ad['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.55 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
            ask = draw_figure(ctx, alive(ad, t, i))
            h = ask['hand_f']
            plant(ctx, h[0], h[1] + 30, 60, 0.0, 1.0, spots[i][1], 1.0)
            post.append(('lab', job, ask['head'][0], ask['head'][1] - 60, sstep(ta + 1.0, ta + 1.3, t) * (1 - sstep(ta + 3.2, ta + 3.6, t)), 30))
        # teacher, old
        td = dict(x=kf(t, [(LATER, 200), (ARRIVE + 0.4, 200), (SAM + 0.8, 260)]), ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.25), coat=TCHC, skirt=True, skirt_len=0.2, buttons=(0, 0),
                  hair=('bun', GREY), glasses=True, mouth='flat', brow='sad')
        if t < ARRIVE:
            td['fa_t'] = (lambda sk: (160, FLOOR - 150))
        else:
            td['f'] = -1 if t < SAM else 1; td['mouth'] = 'o' if t < ARRIVE + 1.4 else 'smile'; td['brow'] = 'up'
            post.append(('tears', 't', t - ARRIVE - 0.6))
        if t > SAM + 1.8:
            td['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.05 * U)); td['ba_t'] = (lambda sk: (sk['sh'][0] + 0.8 * U, sk['sh'][1] - 0.1 * U))
        tsk = draw_figure(ctx, alive(td, t, 0.6))
        cache['tsk'] = tsk
        rect(ctx, 100, FLOOR - 196, 90, 66, hexc('#c89a5a')); atext(ctx, "RETIRING", 145, FLOOR - 154, 18, hexc('#3a2418'))
        # Sam arrives last with a tree
        if t > SAM:
            sx = kf(t, [(SAM, -80), (SAM + 1.0, 360)])
            sd = dict(x=sx, ground=FLOOR, u=U, f=-1 if t > SAM + 1.0 else 1, pose=walk_pose(t * 5, amp=0.45) if t < SAM + 1.0 else dict(STAND, lean=0.15), coat=hexc('#2a2f48'),
                      skirt=False, buttons=(0, 0), hair=('short', hexc('#2a1a10')), mouth='smile', brow='up')
            if t > SAM + 1.0: sd['f'] = -1
            sd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * U, sk['sh'][1] + 0.5 * U))
            if t > SAM + 1.8:
                sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * U, sk['sh'][1] + 0.05 * U)); sd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.85 * U, sk['sh'][1] - 0.1 * U))
            ssk = draw_figure(ctx, alive(sd, t, 3))
            cache['sam'] = ssk
            pt = (ssk['hand_f'][0], ssk['hand_f'][1] + 40) if t < SAM + 1.8 else (430, FLOOR)
            plant(ctx, pt[0], pt[1], 150, 0.0, 1.0, '#ffd27a', 1.25)
            if SAM + 1.0 < t < SAM + 3.0: bubbles.append((ssk['head'], ["You fed me when", "no one else did."], sstep(SAM + 1.0, SAM + 1.15, t) * (1 - sstep(SAM + 2.85, SAM + 3.0, t))))
            if t > SAM + 1.4: post.append(('tears', 's', t - SAM - 1.4))
        if t > ARRIVE + 3.0: post.append(('hearts', (400, FLOOR - 340), t - ARRIVE - 3.0))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'stream':
            (sx_, sy_), tt_ = p[1], p[2]
            for k in range(8):
                ph = ((tt_ * 3) + k / 8) % 1
                circle(ctx, sx_ - 10 - ph * 20, sy_ + ph * 50, 3, hexc('#9fd3ff'), 0.9)
        elif p[0] == 'tears': tear_drops(ctx, cache['tsk'] if p[1] == 't' else cache['sam'], p[2], rate=0.9)
        elif p[0] == 'hearts':
            for k in range(5):
                ph = (p[2] * 0.45 + k / 5) % 1
                heart(ctx, p[1][0] - 80 + k * 40, p[1][1] - ph * 180, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for p in post:
        if p[0] == 'lab' and p[4] > 0:
            X, Y = M(p[2], p[3]); label(ctx, p[1], X, Y, p[5] if len(p) > 5 else 40, '#ffffff', p[4])
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    if LATER <= t < LATER + 1.6:
        label(ctx, "30 YEARS LATER", FW / 2, 560, 44, '#ffffff', sstep(LATER, LATER + 0.2, t) * (1 - sstep(LATER + 1.3, LATER + 1.6, t)))
    if LATER - 0.15 < t < LATER + 0.15:
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - LATER) / 0.15); ctx.fill()
    a1 = sstep(0.3, 0.7, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "EVERY KID WAS A SEED TO HER...", FW / 2, 330, 60, hexc('#ffffff'), a1)
    a2 = sstep(1.3, 1.7, t) * (1 - sstep(LATER - 0.3, LATER, t))
    atext(ctx, "...EVEN THE ONE NO ONE WATERED.", FW / 2, 420, 56, hexc('#ffd27a'), a2)
    a3 = sstep(LATER + 0.4, LATER + 0.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "ON HER LAST DAY, THEY CAME BACK.", FW / 2, 420, 56, hexc('#ffd27a'), a3 * sstep(ARRIVE - 0.4, ARRIVE, t))
    atext(ctx, "HER LAST DAY. AN EMPTY CLASSROOM.", FW / 2, 420, 54, hexc('#ff8a7a'), a3 * (1 - sstep(ARRIVE - 0.4, ARRIVE, t)))
    if t > 25.0:
        thesis(ctx, t, 25.3, "SHE PLANTED US.", "THANK THE TEACHER", "WHO GREW YOU.", "Tag a teacher who changed your life.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
