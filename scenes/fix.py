from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'fx', 15.0)
U = 60
FLOOR = 1350
GPC = hexc('#7a6a4a'); KIDC = hexc('#3d9bd6')
STAGES = [(0.0, 'AGE 6 · TOY TRUCK', 0.5), (3.2, 'AGE 10 · BIKE', 0.66), (6.4, 'AGE 16 · FIRST HEARTBREAK', 0.88)]
OLD = 10.0; BACK = 14.6

def stage(t):
    s = STAGES[0]
    for x in STAGES:
        if t >= x[0]: s = x
    return s

def room(ctx, t):
    vgrad(ctx, -600, FLOOR, hexc('#2a2a40'), hexc('#3a3a56'), -700, 1800)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#26263a'))
    # pegboard
    rect(ctx, 360, 840, 420, 240, hexc('#a8845a'))
    for i in range(14):
        for j in range(8): circle(ctx, 375 + i * 30, 855 + j * 30, 2.5, hexc('#7a5a3a'))
    line(ctx, [(400, 880), (400, 980)], 6, hexc('#5a6070')); rect(ctx, 388, 870, 24, 18, hexc('#d1342f'))   # hammer
    line(ctx, [(460, 880), (470, 990)], 5, hexc('#9aa3b5')); line(ctx, [(520, 880), (520, 970)], 4, hexc('#2ec4b6'))
    ctx.new_path(); ctx.arc(600, 920, 26, 0.6, 5.7); ctx.set_line_width(6); setc(ctx, hexc('#9aa3b5')); ctx.stroke()
    # framed photo (grandpa + kid) and later the golden heart
    rect(ctx, 680, 880, 70, 56, hexc('#6b4a30')); rect(ctx, 686, 886, 58, 44, hexc('#f2b880'))
    circle(ctx, 704, 912, 8, hexc('#7a6a4a')); circle(ctx, 724, 916, 6, hexc('#3d9bd6'))
    if t > 9.2:
        heart(ctx, 640, 1030, 26, hexc('#ff6b8b')); line(ctx, [(640, 1010), (632, 1030), (646, 1042), (638, 1056)], 3, hexc('#ffd27a'))
    # lamp
    line(ctx, [(560, 500), (560, 760)], 3, hexc('#1a1a2a')); ctx.new_path(); ctx.move_to(520, 800); ctx.line_to(600, 800); ctx.line_to(580, 760); ctx.line_to(540, 760); ctx.close_path(); setc(ctx, hexc('#e8c27a')); ctx.fill()
    # garage door left
    rect(ctx, -400, 700, 340, FLOOR - 700, hexc('#5a6078'))
    for k in range(6): rect(ctx, -400, 720 + k * 105, 340, 6, hexc('#3a4058'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2a30'), hexc('#0c0c12'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a4a5a'))
    warmglow(ctx, 560, 1000, 480, 0.22)

def bench(ctx):
    rect(ctx, 400, FLOOR - 132, 340, 16, hexc('#8a6a40')); rect(ctx, 412, FLOOR - 116, 14, 116, hexc('#5a3e28')); rect(ctx, 712, FLOOR - 116, 14, 116, hexc('#5a3e28'))
    rect(ctx, 430, FLOOR - 50, 280, 10, hexc('#5a3e28'))

def truck(ctx, x, y, fixed):
    rrect(ctx, x - 34, y - 30, 68, 22, 4, hexc('#f2c21e')); rect(ctx, x + 10, y - 46, 24, 18, hexc('#f2c21e')); rect(ctx, x + 14, y - 42, 14, 10, hexc('#bfe0ff'))
    circle(ctx, x - 20, y - 6, 9, hexc('#14161f'))
    if fixed: circle(ctx, x + 20, y - 6, 9, hexc('#14161f'))
    else: circle(ctx, x + 48, y + 6, 9, hexc('#14161f'))

def bike(ctx, x, y, fixed):
    for wx in (-50, 50):
        ctx.new_path(); ctx.arc(x + wx, y - 34, 30, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#14161f')); ctx.stroke()
    line(ctx, [(x - 50, y - 34), (x - 10, y - 80), (x + 30, y - 80), (x + 50, y - 34), (x, y - 34), (x - 10, y - 80)], 5, hexc('#c23b3b'))
    line(ctx, [(x + 30, y - 80), (x + 36, y - 96)], 4, hexc('#14161f')); line(ctx, [(x - 14, y - 86), (x - 2, y - 86)], 5, hexc('#14161f'))
    if fixed: line(ctx, [(x - 50, y - 30), (x, y - 30)], 2, hexc('#9aa3b5'))
    else: line(ctx, [(x - 50, y - 30), (x - 30, y - 6), (x - 10, y + 2)], 2, hexc('#9aa3b5'))

def paper_heart(ctx, x, y, split, gold):
    for side in (-1, 1):
        ctx.save(); ctx.translate(x + side * split * 18, y + split * 6); ctx.rotate(side * split * 0.3)
        ctx.new_path(); ctx.rectangle(-40 if side < 0 else 0, -40, 40, 80); ctx.clip()
        heart(ctx, 0, 0, 30, hexc('#ff6b8b')); ctx.restore()
    if gold > 0: line(ctx, [(x, y - 22), (x - 6, y - 4), (x + 6, y + 8), (x, y + 24)], 4, hexc('#ffd27a'), gold)

def radio(ctx, x, y, on):
    rrect(ctx, x - 50, y - 60, 100, 60, 10, hexc('#7a4a2a')); circle(ctx, x - 18, y - 30, 18, hexc('#d9c8a8')); circle(ctx, x + 26, y - 40, 7, hexc('#d9c8a8'))
    rect(ctx, x + 10, y - 22, 34, 10, hexc('#ffd27a') if on else hexc('#3a2a20'))
    if on: glow(ctx, x + 27, y - 17, 40, hexc('#ffd27a'), 0.6)
    line(ctx, [(x + 30, y - 60), (x + 50, y - 110)], 2, hexc('#9aa3b5'))

CAM = [(0, 1.6, 560, 1450), (1.2, 1.4, 560, 1430), (30, 1.25, 560, 1410)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    ctx.save(); world()
    room(ctx, t)
    post = []; bubbles = []
    g = sstep(0.0, OLD + 0.5, t)
    s0, lab, ks = stage(t)
    lt = t - s0
    shake = 3.0 * math.sin(t * 40) if t > OLD else 0.0
    # grandpa
    if t < OLD:
        gd = dict(x=370, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.2 + 0.08 * g), coat=GPC, skirt=False, buttons=(0, 0), hair=('short', mixc(hexc('#9a9aa0'), GREY, g)),
                  glasses=True, mouth='smile', brow='flat')
        work = sstep(0.6, 0.8, lt) * (1 - sstep(2.2, 2.4, lt))
        gd['fa_t'] = (lambda sk, w=work: (lerp(sk['sh'][0] + 0.6 * U, 560 + 6 * math.sin(t * 16), w), lerp(sk['sh'][1] + 0.9 * U, FLOOR - 150, w)))
        if s0 == 6.4 and lt > 2.2: gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.2 * U))
    else:
        gd = dict(x=0, ground=0, u=U, f=1, coat=GPC, skirt=False, buttons=(0, 0), hair=('short', GREY), glasses=True, mouth='flat', brow='sad',
                  pose=dict(lean=0.3, head=0.25, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
        gd['hip'] = (420, FLOOR - 80)
        if t < BACK: gd['fa_t'] = (lambda sk: (540 + shake, FLOOR - 150 + shake))
        else:
            gd['pose'] = dict(gd['pose'], lean=0.15, head=0.05)
            if t > 17.4: gd['mouth'] = 'smile'; gd['brow'] = 'up'
            if t > 20.6: gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.1 * U))
            if t > 18.0: post.append(('tears', 'g', t - 18.0))
        rect(ctx, 390, FLOOR - 76, 70, 10, hexc('#6b4a30')); rect(ctx, 398, FLOOR - 66, 8, 66, hexc('#4a3226')); rect(ctx, 444, FLOOR - 66, 8, 66, hexc('#4a3226'))
    gsk = draw_figure(ctx, alive(gd, t, 0.4))
    cache['gsk'] = gsk
    # kid / grandson
    if t < OLD:
        kd = dict(x=800, ground=FLOOR, u=U * ks, f=-1, pose=dict(STAND), coat=KIDC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='flat', brow='sad',
                  headr=1.12 if ks < 0.7 else 1.0)
        if lt > 2.2: kd['mouth'] = 'smile'; kd['brow'] = 'up'
        if s0 == 6.4:
            kd['pose'] = dict(STAND, head=0.35); kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
            if lt > 2.4: kd['pose'] = dict(STAND, head=0.0); kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.2 * sk['u'])); kd['mouth'] = 'smile'
            if lt < 2.4: post.append(('tears', 'k', lt))
        if lt > 2.3 and s0 < 6.4: kd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] - 0.9 * sk['u'] + 6 * math.sin(t * 12)))
        ksk = draw_figure(ctx, alive(kd, t, 1.2))
        cache['ksk'] = ksk
    elif t > BACK:
        kx = kf(t, [(BACK, 1100), (BACK + 1.0, 700)])
        kd = dict(x=kx, ground=FLOOR, u=U, f=-1, pose=walk_pose(t * 5, amp=0.45) if t < BACK + 1.0 else dict(STAND, lean=0.2), coat=KIDC, skirt=False, buttons=(0, 0),
                  hair=('short', BROWN), mouth='smile', brow='flat')
        if BACK + 1.0 < t < 18.2:
            kd['fa_t'] = (lambda sk: (600 + 5 * math.sin(t * 14), FLOOR - 150)); kd['ba_t'] = (lambda sk: (590, FLOOR - 140))
        if t > 20.6:
            kd['x'] = kf(t, [(20.6, 700), (21.4, 520)]); kd['pose'] = walk_pose(t * 4, amp=0.3) if t < 21.4 else dict(STAND, lean=0.15)
            if t > 21.4: kd['fa_t'] = (lambda sk: (gsk['sh'][0] + 10, gsk['sh'][1] + 4)); kd['f'] = -1
        ksk = draw_figure(ctx, alive(kd, t, 1.2))
        cache['ksk'] = ksk
        if 18.6 < t < 20.4: bubbles.append((ksk['head'], ["You taught me,", "Grandpa."], sstep(18.6, 18.75, t) * (1 - sstep(20.25, 20.4, t))))
    bench(ctx)
    # objects on the bench
    if s0 == 0.0 and t < OLD: truck(ctx, 570, FLOOR - 132, lt > 1.8)
    if s0 == 3.2: bike(ctx, 570, FLOOR - 132 + 0, lt > 1.8)
    if s0 == 6.4 and t < OLD:
        split = 1 - sstep(0.8, 1.6, lt)
        hx = kf(lt, [(0, 730), (0.6, 570), (2.4, 570), (2.9, 720)])
        hy = kf(lt, [(0, FLOOR - 200), (0.6, FLOOR - 180), (2.4, FLOOR - 180), (2.9, FLOOR - 220)])
        paper_heart(ctx, hx, hy, split, sstep(1.4, 2.0, lt))
        if 1.4 < lt < 2.4:
            for k in range(6):
                ph = (lt * 1.5 + k / 6) % 1
                star(ctx, hx - 20 + (k % 3) * 20, hy + 20 - ph * 80, 4, hexc('#ffd27a'), 1 - ph)
    if t >= OLD:
        on = t > 17.4
        radio(ctx, 580, FLOOR - 132, on)
        if t < BACK and 11.6 < t < 12.6:
            q = (t - 11.6); circle(ctx, lerp(545, 520, q), lerp(FLOOR - 150, FLOOR - 4, min(1, q * 1.6)), 4, hexc('#9aa3b5'))
        if on:
            post.append(('notes', (580, FLOOR - 240), t - 17.4))
    if t > 21.6: post.append(('hearts', (480, FLOOR - 330), t - 21.6))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, cache['gsk'] if p[1] == 'g' else cache['ksk'], p[2], rate=0.9)
        elif p[0] == 'notes':
            for k in range(5):
                ph = ((p[2] * 0.4) + k / 5) % 1
                xx = p[1][0] - 50 + k * 26 + 12 * math.sin(p[2] * 2 + k); yy = p[1][1] - ph * 200
                circle(ctx, xx, yy, 6, hexc('#ffd27a'), (1 - ph)); line(ctx, [(xx + 5, yy), (xx + 5, yy - 22)], 2, hexc('#ffd27a'), (1 - ph))
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 34, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    if t < OLD:
        label(ctx, lab, FW / 2, 560, 40, '#ffffff', sstep(s0, s0 + 0.2, t) * (1 - sstep(s0 + 1.6, s0 + 1.9, t)))
    else:
        label(ctx, "40 YEARS LATER", FW / 2, 560, 42, '#ffffff', sstep(OLD, OLD + 0.2, t) * (1 - sstep(OLD + 1.4, OLD + 1.7, t)))
    for st in [3.2, 6.4, OLD]:
        if st - 0.15 < t < st + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - st) / 0.15); ctx.fill()
    a1 = sstep(0.3, 0.7, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "GRANDPA COULD FIX ANYTHING...", FW / 2, 330, 60, hexc('#ffffff'), a1)
    a2 = sstep(6.8, 7.2, t) * (1 - sstep(9.8, 10.2, t))
    atext(ctx, "...EVEN A BROKEN HEART.", FW / 2, 420, 62, hexc('#ffd27a'), a2)
    a3 = sstep(10.8, 11.2, t) * (1 - sstep(14.4, 14.8, t))
    atext(ctx, "THEN HIS HANDS STARTED TO SHAKE.", FW / 2, 420, 56, hexc('#ff8a7a'), a3)
    a4 = sstep(17.6, 18.0, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "SO HE FIXED IT FOR HIM.", FW / 2, 420, 62, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "THE HANDS THAT FIXED YOUR WORLD", "WILL NEED", "YOURS ONE DAY.", "Call your grandpa today.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
