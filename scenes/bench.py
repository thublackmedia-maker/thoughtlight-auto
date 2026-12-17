from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'bn', 15.0)
U = 60
FLOOR = 1350
WC = hexc('#3d6fb0'); FC = hexc('#c87a3a')
ERAS = [(0.0, '1962', 0.5, 'ice'), (2.6, '1975', 0.95, 'ball'), (5.2, '1994', 1.0, 'checkers'), (7.8, '2015', 1.0, 'pigeons'), (10.4, '2026', 1.0, 'alone')]
BOY = 16.4

def era(t):
    e = ERAS[0]
    for x in ERAS:
        if t >= x[0]: e = x
    return e

def age(t): return sstep(5.0, 10.4, t)

def park(ctx, t, yr):
    sky = {'1962': ('#2f5a9a', '#bcd6ef'), '1975': ('#3a5a8a', '#f0dcb0'), '1994': ('#2f5694', '#c6daf0'), '2015': ('#3a4a7a', '#f0c890'), '2026': ('#3a4060', '#d8b894')}[yr]
    vgrad(ctx, 200, FLOOR, hexc(sky[0]), hexc(sky[1]), -700, 1800); rect(ctx, -700, -800, 2500, 1000, hexc(sky[0]))
    for i in range(5):
        rect(ctx, -200 + i * 300, 1000 - (i % 2) * 60, 180, 280, hexc('#9aa8c8'), 0.5)
    # tree
    rect(ctx, 820, FLOOR - 420, 34, 420, hexc('#6b4a30'))
    leaf = {'1962': '#3f9a5a', '1975': '#4faa5a', '1994': '#3f9a5a', '2015': '#e08a3a', '2026': '#c8703a'}[yr]
    for (dx, dy, r) in ((0, -470, 110), (-80, -420, 85), (80, -420, 85), (0, -380, 90)): circle(ctx, 837 + dx, FLOOR + dy, r, hexc(leaf))
    if yr in ('2015', '2026'):
        rnd = random.Random(4)
        for i in range(16):
            x = 600 + (rnd.uniform(0, 500) - t * 30) % 500; y = FLOOR - 500 + (rnd.uniform(0, 500) + t * 60) % 500
            ctx.save(); ctx.translate(x, y); ctx.rotate(t * 2 + i); ctx.new_path(); ctx.save(); ctx.scale(8, 4); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc(leaf), 0.9); ctx.fill(); ctx.restore()
    # lamp post
    rect(ctx, 220, FLOOR - 380, 10, 380, hexc('#2a2f45')); rrect(ctx, 206, FLOOR - 404, 38, 28, 8, hexc('#fff1c8'))
    rect(ctx, -700, FLOOR - 30, 2500, 30, hexc('#7aa55a') if yr != '2026' else hexc('#9a9a5a'))
    vgrad(ctx, FLOOR, 2700, hexc('#5a6070'), hexc('#2a2e38'), -700, 1800)
    # bench
    rect(ctx, 400, FLOOR - 96, 280, 12, hexc('#8a5a32')); rect(ctx, 400, FLOOR - 170, 280, 10, hexc('#8a5a32')); rect(ctx, 400, FLOOR - 146, 280, 10, hexc('#8a5a32'))
    for x in (414, 660): rect(ctx, x, FLOOR - 170, 8, 170, hexc('#2a2a2a'))
    # plaque appears at the end
    if t > 22.0:
        rect(ctx, 520, FLOOR - 140, 50, 18, hexc('#c9a35a')); atext(ctx, "FRANK", 545, FLOOR - 126, 12, hexc('#3a2418'))

def seat(t, x, col, hair, s, f, **kw):
    d = dict(x=0, ground=0, u=U * s, f=f, coat=col, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat', headr=1.12 if s < 0.7 else 1.0,
             pose=dict(lean=0.05, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    d['hip'] = (x, FLOOR - 104 - 4 * (1 - s)); d.update(kw)
    return alive(d, t, x * 0.01)

def hat(ctx, x, y, a=1.0):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(26, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#4a3a2a'), a); ctx.fill()
    rrect(ctx, x - 16, y - 18, 32, 18, 6, hexc('#4a3a2a'), a); rect(ctx, x - 16, y - 6, 32, 4, hexc('#8a2a2a'), a)

def checkers(ctx, x, y, a=1.0):
    rect(ctx, x - 30, y - 6, 60, 6, hexc('#2a2a2a'), a)
    for i in range(6): rect(ctx, x - 30 + i * 10, y - 10, 10, 4, hexc('#c23b3b') if i % 2 else hexc('#f4f4f4'), a)

CAM = [(0, 1.5, 540, 1450), (1.2, 1.35, 540, 1430), (10.4, 1.35, 540, 1430), (13.0, 1.55, 520, 1460), (BOY, 1.3, 600, 1430), (30, 1.15, 580, 1410)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    e0, yr, s, act = era(t)
    lt = t - e0
    ctx.save(); world()
    park(ctx, t, yr)
    post = []; bubbles = []
    g = age(t)
    wh = ('short', mixc(BROWN, GREY, g)); fh = ('short', mixc(hexc('#c87a2a'), GREY, g))
    wd = seat(t, 480, WC, wh, s, 1, glasses=g > 0.6)
    if act != 'alone':
        fd = seat(t, 610, FC, fh, s, -1, glasses=g > 0.6)
        wd['mouth'] = mouthing(t) if int(t * 0.8) % 2 else 'smile'; fd['mouth'] = 'smile' if int(t * 0.8) % 2 else mouthing(t)
        if act == 'ice':
            wd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - 0.1 * sk['u'])); fd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.4 * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
        if act == 'checkers':
            wd['fa_t'] = (lambda sk: (540 + 4 * math.sin(t * 5), FLOOR - 112)); fd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.2 * U, sk['sh'][1] + 0.4 * U))
        if act == 'pigeons':
            wd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.2 * U, sk['sh'][1] + 0.9 * U + 4 * math.sin(t * 6)))
        wsk = draw_figure(ctx, wd); fsk = draw_figure(ctx, fd)
        if act == 'ice':
            for sk_ in (wsk, fsk):
                h = sk_['hand_f']; ctx.new_path(); ctx.move_to(h[0] - 6, h[1] - 4); ctx.line_to(h[0] + 6, h[1] - 4); ctx.line_to(h[0], h[1] + 14); ctx.close_path(); setc(ctx, hexc('#d9a24a')); ctx.fill()
                circle(ctx, h[0], h[1] - 8, 8, hexc('#ff9ab8'))
        if act == 'ball':
            for k, sk_ in enumerate((wsk, fsk)):
                h = sk_['hand_f']; circle(ctx, h[0], h[1], 10, hexc('#8a5a32'))
            bx = lerp(wsk['hand_f'][0], fsk['hand_f'][0], (math.sin(t * 3) + 1) / 2); by = FLOOR - 250 - 60 * abs(math.cos(t * 3))
            circle(ctx, bx, by, 7, hexc('#f4f4f4'))
        if act == 'checkers': checkers(ctx, 545, FLOOR - 96)
        if act == 'pigeons':
            for k in range(4):
                px = 470 + k * 50 + 6 * math.sin(t * 3 + k); py = FLOOR - 8
                ctx.new_path(); ctx.save(); ctx.translate(px, py - 10); ctx.scale(14, 9); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8a90a0')); ctx.fill()
                circle(ctx, px + 12, py - 18 + 3 * abs(math.sin(t * 6 + k)), 6, hexc('#7a8090'))
        if act in ('pigeons',): post.append(('crumbs', wsk['hand_f'], t))
    else:
        # 2026: alone. two coffees. Frank's hat on the bench.
        wd['mouth'] = 'flat'; wd['brow'] = 'sad'; wd['pose'] = dict(wd['pose'], lean=0.2, head=0.2)
        if t < 11.6:
            wd = dict(x=kf(t, [(10.4, 150), (11.6, 480)]), ground=FLOOR, u=U, f=1, pose=walk_pose(t * 3, amp=0.3), coat=WC, skirt=False, buttons=(0, 0), hair=wh, glasses=True,
                      mouth='flat', brow='flat')
            wd['pose']['lean'] = 0.3
            wd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.2 * U, sk['sh'][1] + 1.3 * U))
        elif 12.2 < t < 13.6:
            wd['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.4 * U, 610, sstep(12.2, 12.8, t)), FLOOR - 112))
        elif 14.0 < t < BOY:
            wd['fa_t'] = (lambda sk: (600, FLOOR - 118)); wd['pose'] = dict(wd['pose'], head=0.35)
        if t > BOY + 1.0:
            wd['pose'] = dict(wd['pose'], head=-0.05, lean=0.1); wd['brow'] = 'up'; wd['mouth'] = 'o' if t < BOY + 2.6 else 'smile'
        if t > BOY + 4.6:
            wd['fa_t'] = (lambda sk: (560 + 4 * math.sin(t * 5), FLOOR - 112))
        wsk = draw_figure(ctx, alive(wd, t, 0.4))
        cache['wsk'] = wsk
        if t < 11.6:
            h = wsk['hand_b']; line(ctx, [(h[0], h[1]), (h[0] + 4, FLOOR)], 4, hexc('#4a3226'))
        # coffees
        if t > 11.6:
            for x in (530, 610 if t > 12.8 else None):
                if x is None: continue
                rrect(ctx, x - 9, FLOOR - 118, 18, 22, 3, hexc('#f6efe2')); rect(ctx, x - 9, FLOOR - 110, 18, 5, hexc('#8a5a32'))
                for k in range(2):
                    ph = (t * 0.6 + k / 2 + x) % 1
                    circle(ctx, x, FLOOR - 126 - ph * 30, 3 + ph * 4, hexc('#ffffff'), 0.35 * (1 - ph))
        hat_on_boy = t > BOY + 5.2
        if not hat_on_boy:
            hat(ctx, 640, FLOOR - 104)
        if t > 13.0 and t < BOY: post.append(('tears', 'w', t - 13.0))
        # Frank's grandson
        if t > BOY:
            bx = kf(t, [(BOY, 1100), (BOY + 1.2, 700), (BOY + 4.2, 700), (BOY + 4.6, 660)])
            bd = dict(x=bx, ground=FLOOR, u=U * 0.55, f=-1, pose=walk_pose(t * 6, amp=0.5) if t < BOY + 1.2 or BOY + 4.2 < t < BOY + 4.6 else dict(STAND), coat=FC,
                      skirt=False, buttons=(0, 0), hair=('short', hexc('#c87a2a')), mouth='smile', brow='up', headr=1.12)
            if t > BOY + 4.6:
                bd = seat(t, 640, FC, ('short', hexc('#c87a2a')), 0.55, -1)
                bd['fa_t'] = (lambda sk: (566, FLOOR - 112))
            bd['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] + 0.6 * sk['u'])) if t < BOY + 4.6 else None
            if bd['ba_t'] is None: del bd['ba_t']
            bsk = draw_figure(ctx, alive(bd, t, 3))
            if t < BOY + 4.6:
                h = bsk['hand_b']; rect(ctx, h[0] - 20, h[1] - 6, 40, 30, hexc('#2a2a2a')); rect(ctx, h[0] - 16, h[1] - 2, 8, 8, hexc('#c23b3b')); rect(ctx, h[0], h[1] + 8, 8, 8, hexc('#c23b3b'))
            else:
                checkers(ctx, 560, FLOOR - 96)
            if hat_on_boy:
                hd = bsk['head']; hat(ctx, hd[0], hd[1] - bsk['hr'] + 4)
            if BOY + 1.3 < t < BOY + 3.0: bubbles.append((bsk['head'], ["Grandpa Frank said", "you'd be here."], sstep(BOY + 1.3, BOY + 1.45, t) * (1 - sstep(BOY + 2.85, BOY + 3.0, t))))
            if BOY + 3.1 < t < BOY + 4.4: bubbles.append((bsk['head'], ["Can I play?"], sstep(BOY + 3.1, BOY + 3.25, t) * (1 - sstep(BOY + 4.25, BOY + 4.4, t))))
            if t > BOY + 2.0: post.append(('tears', 'w', t - BOY - 2.0))
            if t > BOY + 5.4: post.append(('hearts', (600, FLOOR - 320), t - BOY - 5.4))
        if 13.6 < t < BOY: post.append(('lab', 'HIS SPOT', 640, FLOOR - 190, sstep(13.6, 13.9, t) * (1 - sstep(15.6, 15.9, t))))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, cache['wsk'], p[2], rate=0.9)
        elif p[0] == 'crumbs':
            for k in range(5):
                ph = (p[2] * 1.5 + k / 5) % 1
                circle(ctx, p[1][0] + k * 6, lerp(p[1][1], FLOOR - 4, ph), 2.5, hexc('#e8c27a'), 1 - ph * 0.5)
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 34, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for p in post:
        if p[0] == 'lab' and p[4] > 0:
            X, Y = M(p[2], p[3]); label(ctx, p[1], X, Y, 36, '#ffffff', p[4])
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    label(ctx, "SUNDAY · " + yr, FW / 2, 560, 42, '#ffffff', sstep(e0, e0 + 0.2, t) * (1 - sstep(e0 + 1.6, e0 + 1.9, t)))
    for (st, y_, s_, a_) in ERAS[1:]:
        if st - 0.15 < t < st + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - st) / 0.15); ctx.fill()
    a1 = sstep(0.3, 0.7, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "SAME BENCH, EVERY SUNDAY...", FW / 2, 330, 62, hexc('#ffffff'), a1)
    a2 = sstep(1.3, 1.7, t) * (1 - sstep(10.2, 10.5, t))
    atext(ctx, "...FOR 64 YEARS.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(11.0, 11.4, t) * (1 - sstep(BOY + 0.6, BOY + 1.0, t))
    atext(ctx, "ONE SUNDAY, ONLY ONE CAME.", FW / 2, 420, 60, hexc('#ff8a7a'), a3)
    a4 = sstep(BOY + 4.8, BOY + 5.2, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "THEN SOMEONE NEW SAT DOWN.", FW / 2, 420, 60, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "CALL YOUR OLDEST FRIEND.", "SOME SUNDAYS", "DON'T COME BACK.", "Tag your best friend.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
