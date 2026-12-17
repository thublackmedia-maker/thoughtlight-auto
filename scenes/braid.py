from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'br', 15.0)
U = 60
FLOOR = 1350
DADC = hexc('#3d6fb0'); GIRLC = hexc('#e07a9a')
HAIRC = hexc('#6a3a1a')
STAGES = [(0.0, 'AGE 5', 0.47, 0.0), (3.0, 'AGE 7', 0.55, 0.45), (6.0, 'AGE 10', 0.68, 0.85), (9.0, 'AGE 15', 0.9, 1.0)]
WED = 14.6

def stage(t):
    s = STAGES[0]
    for x in STAGES:
        if t >= x[0]: s = x
    return s

def braid(ctx, x0, y0, length, q, t, prog=1.0, f=1, a=1.0):
    n = 7; seg = length / n
    rnd = random.Random(int(q * 10) + 3)
    shown = int(n * prog + 0.999)
    for i in range(shown):
        y = y0 + i * seg; jitter = (1 - q) * 10
        x = x0 - f * (3 + i * 1.5) + rnd.uniform(-jitter, jitter)
        w = 11 - i * 0.6
        ctx.save(); ctx.translate(x, y + seg / 2); ctx.rotate((0.5 if i % 2 else -0.5) * (0.4 + 0.6 * q) + rnd.uniform(-1, 1) * (1 - q) * 0.6)
        ctx.new_path(); ctx.save(); ctx.scale(w, seg * 0.62); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, HAIRC, a); ctx.fill()
        ctx.restore()
        if q < 0.6:
            for k in range(2):
                ang = rnd.uniform(0, 6.3); line(ctx, [(x, y + seg / 2), (x + math.cos(ang) * 16 * (1 - q), y + seg / 2 + math.sin(ang) * 16 * (1 - q))], 1.6, HAIRC, a)
    if shown >= n:
        circle(ctx, x0 - f * 12, y0 + length + 2, 5, hexc('#ff6fa0') if q > 0.4 else hexc('#9aa3b5'), a)

def room(ctx, t):
    vgrad(ctx, -600, FLOOR, hexc('#2b3462'), hexc('#3a4475'), -700, 1800)
    for i in range(-6, 16): rect(ctx, i * 110, -600, 3, FLOOR + 600, hexc('#ffffff'), 0.04)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#262d5a')); rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#454c7c'))
    # mirror
    rrect(ctx, 690, 930, 150, 220, 70, hexc('#8a6a40')); rrect(ctx, 700, 940, 130, 200, 62, hexc('#9fc3e6'))
    line(ctx, [(730, 980), (760, 950)], 6, hexc('#ffffff'), 0.4); line(ctx, [(725, 1010), (790, 950)], 4, hexc('#ffffff'), 0.25)
    # dresser
    rect(ctx, 660, FLOOR - 150, 210, 150, hexc('#7a5536')); rect(ctx, 672, FLOOR - 136, 186, 56, hexc('#6a4a2e')); rect(ctx, 672, FLOOR - 72, 186, 56, hexc('#6a4a2e'))
    circle(ctx, 765, FLOOR - 108, 5, hexc('#d9b26a')); circle(ctx, 765, FLOOR - 44, 5, hexc('#d9b26a'))
    # shelf + tablet tutorial
    rect(ctx, 180, 1060, 220, 10, hexc('#6b4a30'))
    rrect(ctx, 220, 960, 140, 96, 8, hexc('#14161f')); rect(ctx, 228, 968, 124, 80, hexc('#2a3a6a') if t < 12.0 else hexc('#1a1f2e'))
    if t < 12.0:
        ctx.new_path(); ctx.move_to(280, 990); ctx.line_to(304, 1004); ctx.line_to(280, 1018); ctx.close_path(); setc(ctx, hexc('#ffffff')); ctx.fill()
        atext(ctx, "HOW TO BRAID", 290, 1044, 14, hexc('#ffd27a'))
    # clock
    circle(ctx, 120, 860, 40, hexc('#f6efe2')); ctx.new_path(); ctx.arc(120, 860, 40, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#6b4a30')); ctx.stroke()
    line(ctx, [(120, 860), (120 + 18 * math.cos(t * 0.6), 860 + 18 * math.sin(t * 0.6))], 4, hexc('#2a1a10')); line(ctx, [(120, 860), (120 + 30 * math.cos(t * 4), 860 + 30 * math.sin(t * 4))], 2.5, hexc('#2a1a10'))
    # door (left) for wedding exit
    rect(ctx, -60, FLOOR - 300, 160, 300, hexc('#07080f'))
    door = sstep(21.2, 21.6, t)
    if door > 0: rect(ctx, -50, FLOOR - 290, 140, 290, hexc('#fff1d0'), door)
    rect(ctx, -50, FLOOR - 290, 140 * (1 - 0.82 * door), 290, hexc('#56392a'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    # stool
    rect(ctx, 520, FLOOR - 64, 80, 10, hexc('#6b4a30')); rect(ctx, 528, FLOOR - 54, 8, 54, hexc('#4a3226')); rect(ctx, 584, FLOOR - 54, 8, 54, hexc('#4a3226'))
    if door > 0: warmglow(ctx, 20, FLOOR - 150, 500, 0.3 * door, (1.0, 0.95, 0.8))

CAM = [(0, 2.0, 520, 1500), (1.2, 1.8, 510, 1490), (8.8, 1.8, 510, 1490), (9.4, 1.4, 500, 1430), (14.4, 1.4, 500, 1430), (15.2, 1.75, 520, 1480), (20.0, 1.75, 520, 1480), (21.0, 1.2, 380, 1410),
       (24.0, 1.2, 360, 1410), (30, 1.1, 420, 1400)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    ctx.save(); world()
    room(ctx, t)
    post = []; bubbles = []
    g = sstep(0.0, 14.6, t)
    s0, lab, gs, q = stage(t)
    lt = t - s0
    wed = t >= WED
    if wed: gs = 0.95
    # ---------- girl on the stool ----------
    gd = dict(x=0, ground=0, u=U * gs, f=1, coat=GIRLC if not wed else hexc('#f6f2ea'), skirt=True, skirt_len=0.3 if wed else 0.12, buttons=(0, 0), hair=('short', HAIRC),
              mouth='smile', brow='flat', headr=1.12 if gs < 0.7 else 1.0, pose=dict(lean=0.02, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    gd['hip'] = (560, FLOOR - 64 - 10)
    walking = wed and t > 20.0
    if walking:
        gd = dict(x=kf(t, [(20.0, 560), (20.6, 520), (24.0, 40)]), ground=FLOOR, u=U * gs, f=-1, coat=hexc('#f6f2ea'), skirt=True, skirt_len=0.32, buttons=(0, 0), hair=('short', HAIRC),
                  mouth='smile', brow='up', pose=walk_pose(t * 3, amp=0.3) if t > 20.6 else dict(STAND))
        gd['alpha'] = clamp((gd['x'] - 20) / 80)
    if not wed and s0 == 0.0 and 1.0 < lt < 1.6: gd['mouth'] = 'o'; gd['brow'] = 'sad'
    if not wed and s0 == 9.0:
        gd['fa_t'] = (lambda sk: (sk['head'][0] - 6 if 'head' in sk else sk['sh'][0], sk['sh'][1] - 0.55 * sk['u']))
        if 10.2 < lt: gd['pose'] = dict(gd['pose'], head=-0.25); gd['f'] = 1
    if wed and not walking:
        if 15.0 < t < 17.2: gd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] + 0.2 * sk['u'])); gd['pose'] = dict(gd['pose'], head=-0.2)
        if t > 18.0: post.append(('tears', 'g', t - 18.0))
    gsk = draw_figure(ctx, alive(gd, t, 2.1))
    cache['gsk'] = gsk
    # braid
    hd = gsk['head']; hr = gsk['hr']
    if not walking:
        bq = q
        prog = 1.0
        if not wed and s0 < 9.0: prog = clamp((lt - 0.4) / 1.4)
        if wed: bq = 1.0; prog = clamp((t - 17.4) / 2.2) if t < 19.6 else 1.0
        if prog > 0: braid(ctx, hd[0] - hr * 0.85, hd[1] - hr * 0.2, 40 + 50 * gs, bq, t, prog)
        if wed and t > 17.2:
            # veil
            ctx.new_path(); ctx.move_to(hd[0] - 4, hd[1] - hr); ctx.curve_to(hd[0] - 50, hd[1], hd[0] - 60, hd[1] + 80, hd[0] - 46, hd[1] + 120); ctx.line_to(hd[0] - 10, hd[1] + 40); ctx.close_path()
            setc(ctx, hexc('#ffffff'), 0.45 * sstep(19.6, 20.0, t)); ctx.fill()
    else:
        braid(ctx, hd[0] + hr * 0.85, hd[1] - hr * 0.2, 88, 1.0, t, 1.0, f=-1, a=gd['alpha'])
    if not wed and s0 == 9.0 and lt > 0.6:
        bubbles.append((gsk['head'], ["I got it, Dad."], sstep(9.6, 9.75, t) * (1 - sstep(10.85, 11.0, t))))
    if wed and 15.2 < t < 17.0:
        bubbles.append((gsk['head'], ["Dad... will you", "braid it one more time?"], sstep(15.2, 15.35, t) * (1 - sstep(16.85, 17.0, t))))
        h = gsk['hand_f']; circle(ctx, h[0], h[1], 6, hexc('#ff6fa0'))
    # ---------- dad ----------
    dd = dict(x=470, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.12 + 0.1 * g), coat=DADC, skirt=False, buttons=(0, 0), hair=('short', mixc(BROWN, GREY, g)),
              glasses=g > 0.6, mouth='flat', brow='flat')
    braiding = (not wed and s0 < 9.0 and 0.3 < lt < 2.0) or (wed and 17.2 < t < 19.7)
    if braiding:
        wob = 5 * math.sin(t * 11)
        dd['fa_t'] = (lambda sk: (hd[0] - hr * 0.9 + wob, hd[1] + 6)); dd['ba_t'] = (lambda sk: (hd[0] - hr * 1.1 - wob, hd[1] + 16))
        dd['mouth'] = 'o' if (not wed and s0 == 0.0) else 'flat'; dd['brow'] = 'sad' if not wed and s0 == 0.0 else 'flat'
        if wed: dd['mouth'] = 'smile'; dd['brow'] = 'sad'
    if not wed and lt > 2.0 and s0 < 9.0:
        dd['mouth'] = 'smile'; dd['brow'] = 'up'
        if s0 == 6.0: dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * U, sk['sh'][1] - 0.75 * U))
    if not wed and s0 == 9.0:
        dd['x'] = kf(t, [(9.0, 300), (9.5, 430), (11.2, 430), (12.2, 250)]); dd['f'] = 1 if t < 11.2 else -1
        if t < 9.5 or 11.2 < t < 12.2: dd['pose'] = walk_pose(t * 4.5, amp=0.4)
        dd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * U, sk['sh'][1] + 0.5 * U)); dd['mouth'] = 'smile' if t < 10.6 else 'flat'; dd['brow'] = 'flat' if t < 10.6 else 'sad'
        if t > 12.2:
            dd['x'] = kf(t, [(12.2, 250), (12.8, 720)]); dd['f'] = 1; dd['pose'] = walk_pose(t * 4.5, amp=0.4) if t < 12.8 else dict(STAND, lean=0.3)
            if t > 12.8: dd['fa_t'] = (lambda sk: (765, FLOOR - 108))
    if wed and t > 19.7 and not walking:
        dd['mouth'] = 'smile'; dd['brow'] = 'up'
    if walking:
        dd['x'] = gd['x'] + 70; dd['f'] = -1; dd['pose'] = walk_pose(t * 3, amp=0.3) if t > 20.6 else dict(STAND)
        dd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.5 * U, sk['sh'][1] + 0.5 * U)); dd['alpha'] = clamp((dd['x'] - 20) / 80)
        dd['mouth'] = 'smile'; dd['brow'] = 'up'
    if wed:
        dd['coat'] = hexc('#2a2f48')
    dsk = draw_figure(ctx, alive(dd, t, 0.9))
    cache['dsk'] = dsk
    if wed and t > 18.4 and not walking: post.append(('tears', 'd', t - 18.4))
    if braiding or (not wed and s0 == 9.0 and t < 12.8):
        h = dsk['hand_f']; rect(ctx, h[0] - 3, h[1] - 16, 6, 22, hexc('#ff6fa0'))
    if not wed and s0 == 0.0 and 1.0 < lt < 1.8: post.append(('ow', gsk['head'], lt))
    if wed and 17.4 < t < 20.0:
        for k in range(8):
            ph = ((t * 1.4) + k / 8) % 1
            star(ctx, hd[0] - hr - 20 + (k % 4) * 12, hd[1] + 90 - ph * 140, 5, hexc('#fff3c4'), (1 - ph))
    if walking and t > 21.6: post.append(('hearts', (dsk['head'][0] - 40, dsk['head'][1] - 60), t - 21.6))
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears': tear_drops(ctx, cache['gsk'] if p[1] == 'g' else cache['dsk'], p[2], rate=0.9)
        elif p[0] == 'ow': atext(ctx, "OW!", p[1][0] + 40, p[1][1] - 40, 34, hexc('#ff8a7a'), 1 - sstep(0.6, 0.8, p[2] - 1.0))
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 30, p[1][1] - ph * 160, 12, hexc('#ff6b8b'), (1 - ph) * 0.9)
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    if not wed:
        label(ctx, lab, FW / 2, 560, 44, '#ffffff', sstep(s0, s0 + 0.2, t) * (1 - sstep(s0 + 1.4, s0 + 1.7, t)))
        if s0 > 0 and s0 - 0.15 < t < s0 + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - s0) / 0.15); ctx.fill()
    else:
        label(ctx, "HER WEDDING DAY", FW / 2, 560, 44, '#ffd27a', sstep(WED, WED + 0.3, t) * (1 - sstep(WED + 1.4, WED + 1.7, t)), bg='#5a1a24')
        if WED - 0.15 < t < WED + 0.15:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - WED) / 0.15); ctx.fill()
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "A SINGLE DAD...", FW / 2, 330, 66, hexc('#ffffff'), a1)
    a2 = sstep(1.4, 1.8, t) * (1 - sstep(8.8, 9.2, t))
    atext(ctx, "...WHO COULDN'T BRAID.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(10.0, 10.4, t) * (1 - sstep(14.4, 14.8, t))
    atext(ctx, "THEN SHE STOPPED NEEDING HIM.", FW / 2, 420, 58, hexc('#ff8a7a'), a3)
    a4 = sstep(17.4, 17.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "SHE SAVED THE LAST ONE FOR HIM.", FW / 2, 420, 58, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "HE LEARNED TO BRAID FOR HER.", "SOME DADS", "JUST SHOW UP.", "Tag a dad who learned for you.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
