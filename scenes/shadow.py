from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'sh', 15.0)
U = 66
FLOOR = 1350
LAMP = (640, 760)
SISC = hexc('#d9534f'); BROC = hexc('#3d9bd6')
SHC = hexc('#04050c')

def sis_scale(t): return kf(t, [(0, 0.55), (11.5, 0.55), (11.8, 0.93)])
def bro_scale(t): return kf(t, [(0, 0.42), (4.5, 0.42), (4.7, 0.56), (9.0, 0.56), (9.2, 0.75), (11.5, 0.75), (11.8, 1.0)])

def room(ctx, t, door):
    vgrad(ctx, -600, FLOOR - 70, hexc('#2a2f55'), hexc('#353b68'), -700, 1800)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#262b52')); rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#454b78'))
    gr = cairo.RadialGradient(LAMP[0] - 120, FLOOR - 330, 0, LAMP[0] - 120, FLOOR - 330, 620)
    gr.add_color_stop_rgba(0, 1.0, 0.86, 0.62, 0.42); gr.add_color_stop_rgba(1, 1.0, 0.86, 0.62, 0)
    ctx.new_path(); ctx.rectangle(-700, -600, 2500, FLOOR - 70 + 600); ctx.set_source(gr); ctx.fill()
    # wall lamp
    rect(ctx, LAMP[0] - 4, LAMP[1] - 60, 8, 50, hexc('#2a2a3a')); ctx.new_path(); ctx.move_to(LAMP[0] - 34, LAMP[1]); ctx.line_to(LAMP[0] + 34, LAMP[1]); ctx.line_to(LAMP[0] + 18, LAMP[1] - 26); ctx.line_to(LAMP[0] - 18, LAMP[1] - 26); ctx.close_path(); setc(ctx, hexc('#e8c27a')); ctx.fill()
    # window w/ night
    rect(ctx, 340, 640, 170, 200, hexc('#0b1030')); circle(ctx, 470, 690, 20, hexc('#eef1ff'), 0.85)
    rect(ctx, 421, 640, 6, 200, hexc('#3a2a40')); rect(ctx, 332, 632, 186, 10, hexc('#3a2a40')); rect(ctx, 332, 836, 186, 12, hexc('#3a2a40'))

def furniture(ctx, t, door):
    # stove
    rect(ctx, 150, FLOOR - 140, 160, 140, hexc('#d9d6ce')); rect(ctx, 150, FLOOR - 146, 160, 8, hexc('#bdb8ad'))
    for k in range(4): circle(ctx, 178 + k * 36, FLOOR - 70, 9, hexc('#6c6f78'))
    rrect(ctx, 190, FLOOR - 196, 80, 52, 8, hexc('#7b8597')); rect(ctx, 182, FLOOR - 200, 96, 8, hexc('#5c6578'))
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        circle(ctx, 212 + k * 18 + 8 * math.sin(t * 2 + k), FLOOR - 214 - ph * 70, 6 + ph * 8, hexc('#dfe3ea'), 0.3 * (1 - ph))
    # door right
    rect(ctx, 920, FLOOR - 300, 150, 300, hexc('#07080f'))
    if door > 0: rect(ctx, 930, FLOOR - 290, 130, 290, hexc('#9fb8ff'), door * 0.7)
    rect(ctx, 930 + 130 * 0.82 * door, FLOOR - 290, 130 * (1 - 0.82 * door), 290, hexc('#56392a'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    # table + chair
    rect(ctx, 520, FLOOR - 120, 240, 14, hexc('#7a5536')); rect(ctx, 532, FLOOR - 106, 10, 106, hexc('#5a3e28')); rect(ctx, 738, FLOOR - 106, 10, 106, hexc('#5a3e28'))
    rect(ctx, 790, FLOOR - 64, 70, 10, hexc('#6b4a30')); rect(ctx, 852, FLOOR - 180, 10, 180, hexc('#4a3226'))

def box(ctx, x, t, open_k, dust):
    rect(ctx, x - 60, FLOOR - 84, 120, 84, hexc('#b98a4c')); rect(ctx, x - 60, FLOOR - 84, 120, 10, hexc('#9a7038'))
    if open_k > 0:
        ctx.save(); ctx.translate(x - 60, FLOOR - 84); ctx.rotate(-1.9 * open_k); rect(ctx, 0, -6, 60, 6, hexc('#a77c40')); ctx.restore()
    atext(ctx, "LATER", x, FLOOR - 34, 32, hexc('#3a2418'))
    if dust > 0:
        for k in range(8):
            rnd = random.Random(k); circle(ctx, x - 50 + rnd.uniform(0, 100), FLOOR - 90 - ((t * 8 + k * 13) % 60), 2, hexc('#d9d6ce'), 0.4 * dust)

def shadow_of(ctx, d, sk, scale_to, a, kid_shape=False):
    """draw a wall shadow of figure d, re-scaled to 'scale_to' units, cast from LAMP onto the wall."""
    sx = d['x'] if 'x' in d else sk['hip'][0]
    ratio = scale_to / d['u']
    sd = dict(d); sd['u'] = scale_to
    sd['x'] = sx + (sx - LAMP[0]) * 0.12 + 14
    sd['ground'] = FLOOR - 72
    sd['coat'] = SHC; sd['alpha'] = a; sd['headc'] = SHC
    sd['hair'] = (('pony' if kid_shape else d['hair'][0]), SHC)
    sd['eyes_closed'] = True; sd['mouth'] = None; sd['brow'] = None; sd['glasses'] = False
    for key in ('fa_t', 'ba_t'):
        if key in d and d[key] is not None:
            f0 = d[key]; sh0 = sk['sh']
            def mk(f0=f0, sh0=sh0):
                tgt = f0(sk)
                return lambda s2: (s2['sh'][0] + (tgt[0] - sh0[0]) * ratio, s2['sh'][1] + (tgt[1] - sh0[1]) * ratio)
            sd[key] = mk()
    if 'hip' in sd: del sd['hip']
    draw_figure(ctx, sd)

CAM = [(0, 1.5, 330, 1450), (1.6, 1.2, 480, 1400), (11.4, 1.2, 480, 1400), (12.4, 1.15, 540, 1390), (14.6, 1.35, 760, 1420), (17.6, 1.2, 520, 1400),
       (20.5, 1.35, 400, 1420), (23.0, 1.2, 460, 1400), (30, 1.08, 480, 1380)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    door = sstep(0.0, 0.01, t) * (1 - sstep(0.6, 0.9, t))
    ctx.save(); world()
    room(ctx, t, door)
    post = []
    FURN = lambda: furniture(ctx, t, door)
    ss = sis_scale(t); bs = bro_scale(t)
    box_open = sstep(15.0, 15.4, t)
    # ---------- define sister ----------
    sd = dict(x=240, ground=FLOOR, u=U * ss, f=-1, pose=dict(STAND), coat=SISC, skirt=True, skirt_len=0.15, buttons=(0, 0), hair=('pony', BROWN),
              mouth='flat', brow='flat', headr=1.12 if ss < 0.7 else 1.0)
    stool = False
    bd = dict(x=640, ground=FLOOR, u=U * bs, f=-1, pose=dict(STAND), coat=BROC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='flat',
              headr=1.12 if bs < 0.7 else 1.0)
    lab = None
    if t < 2.3:      # cooking on a stool
        stool = True; sd['ground'] = FLOOR - 46; sd['x'] = 300
        sd['fa_t'] = (lambda sk: (232 + 12 * math.sin(t * 6), FLOOR - 206 + 6 * math.cos(t * 6)))
        bd['x'] = 620; bd['f'] = -1; bd['mouth'] = 'smile'
        lab = ("MOM WORKS NIGHTS", 240, FLOOR - 330, sstep(0.3, 0.6, t) * (1 - sstep(2.0, 2.3, t)))
    elif t < 4.6:    # signs his report card
        sd['x'] = kf(t, [(2.3, 300), (2.7, 520)]); sd['f'] = 1
        if t < 2.7: sd['pose'] = walk_pose(t * 6, amp=0.45)
        bd['x'] = 690; bd['f'] = -1
        sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.45 * sk['u'] + 4 * math.sin(t * 14)))
        bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
        post.append(('paper', 610, FLOOR - 150 - 30 * sstep(2.6, 2.9, t), t))
        lab = ("PARENT SIGNATURE", 610, FLOOR - 330, sstep(2.6, 2.9, t) * (1 - sstep(4.3, 4.6, t)))
        sd['brow'] = 'flat'; sd['mouth'] = 'flat'
    elif t < 6.9:    # her toys into the LATER box
        sd['x'] = kf(t, [(4.6, 520), (5.2, 820)]); sd['f'] = 1
        if t < 5.2: sd['pose'] = walk_pose(t * 6, amp=0.45)
        drop = sstep(5.4, 5.9, t)
        sd['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.5 * sk['u'], 890, drop), lerp(sk['sh'][1] + 0.6 * sk['u'], FLOOR - 110, drop)))
        sd['mouth'] = 'flat'; sd['brow'] = 'sad'
        bd['x'] = 600; bd['f'] = -1; bd['pose'] = dict(STAND, lean=0.3, head=0.3)
        if drop < 1: post.append(('toys', 'hand'))
        post.append(('car', 560 + 30 * math.sin(t * 3), FLOOR - 10))
        lab = ("HER TOYS", 880, FLOOR - 260, sstep(5.0, 5.3, t) * (1 - sstep(6.5, 6.9, t)))
    elif t < 9.2:    # night homework, he sleeps on her shoulder
        sd = dict(sd, x=0, ground=0); sd['hip'] = (600, FLOOR - 78); sd['f'] = 1
        sd['pose'] = dict(lean=0.25, head=0.3, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
        sd['fa_t'] = (lambda sk: (680 + 4 * math.sin(t * 12), FLOOR - 128))
        bd = dict(bd, x=0, ground=0); bd['hip'] = (548, FLOOR - 70); bd['f'] = 1; bd['eyes_closed'] = True; bd['mouth'] = 'flat'
        bd['pose'] = dict(lean=0.45, head=0.6, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
        lab = ("HIS HOMEWORK", 680, FLOOR - 320, sstep(7.1, 7.4, t) * (1 - sstep(8.9, 9.2, t)))
        post.append(('book', 690, FLOOR - 126))
    elif t < 11.5:   # back from her diner shift with his first sneakers
        sd['x'] = kf(t, [(9.2, 1000), (9.9, 760)]); sd['f'] = -1
        if t < 9.9: sd['pose'] = walk_pose(t * 6, amp=0.45)
        sd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * sk['u'], sk['sh'][1] + 0.4 * sk['u'])); sd['mouth'] = 'smile'
        sd['apron'] = True
        bd['x'] = 600; bd['f'] = 1
        if t > 10.2: bd['mouth'] = 'o' if t < 10.6 else 'smile'; bd['brow'] = 'up'; bd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
        post.append(('shoebox', 700 - 30 * sstep(10.0, 10.4, t), FLOOR - 130))
        lab = ("HER FIRST PAYCHECK", 760, FLOOR - 330, sstep(9.6, 9.9, t) * (1 - sstep(11.1, 11.5, t)))
    elif t < 14.6:   # he grows up and graduates; she claps alone
        sd['x'] = 420; sd['f'] = 1
        clap = 6 * math.sin(t * 16)
        sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'] + clap, sk['sh'][1] + 0.1 * sk['u'])); sd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'] - clap, sk['sh'][1] + 0.1 * sk['u']))
        sd['mouth'] = 'smile'; sd['brow'] = 'up'
        bd['x'] = kf(t, [(11.6, 600), (12.6, 640), (14.0, 1000)]); bd['f'] = 1
        if t > 12.6: bd['pose'] = walk_pose(t * 5, amp=0.45)
        bd['grad'] = True
        if t > 12.2: post.append(('tears_s', t - 12.2))
        bd['alpha'] = 1 - sstep(13.6, 14.0, t)
    else:            # adult brother comes back, finds the LATER box; she is asleep at the table
        sd = dict(sd, x=0, ground=0); sd['hip'] = (600, FLOOR - 78); sd['f'] = 1; sd['eyes_closed'] = t < 18.6
        sd['pose'] = dict(lean=0.55, head=0.6, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
        sd['mouth'] = 'flat'; sd['brow'] = 'flat'
        if t > 18.6:
            sd['pose'] = dict(sd['pose'], lean=lerp(0.55, 0.1, sstep(18.6, 19.0, t)), head=lerp(0.6, 0.0, sstep(18.6, 19.0, t))); sd['brow'] = 'up'; sd['mouth'] = 'o'
        bd['x'] = kf(t, [(14.6, 1000), (15.0, 860), (16.6, 860), (17.4, 680)]); bd['f'] = 1 if t < 16.6 else -1
        if 14.6 < t < 15.0 or 16.6 < t < 17.4: bd['pose'] = walk_pose(t * 5, amp=0.45)
        if 15.0 < t < 16.6:
            bd['pose'] = dict(STAND, lean=0.35, head=0.3)
            bd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.6 * sk['u'])); bd['mouth'] = 'o'; bd['brow'] = 'sad'
            post.append(('found', t))
        if t > 16.6:
            bd['mouth'] = 'smile'; bd['brow'] = 'sad'
            bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
        if t > 17.4: post.append(('skates', 'bro'))
        if t > 18.6:
            # she stands, laces up, laughs and spins: her shadow becomes the child she never got to be
            if t > 19.4:
                sd = dict(x=kf(t, [(19.4, 600), (20.2, 470), (21.0, 360), (21.8, 470), (22.6, 560)]), ground=FLOOR, u=U * ss, f=-1 if t < 21.0 else 1, coat=SISC, skirt=True,
                          skirt_len=0.15, buttons=(0, 0), hair=('pony', BROWN), mouth='o' if int(t * 4) % 2 else 'smile', brow='up',
                          pose=dict(STAND, lean=-0.1 + 0.15 * math.sin(t * 6), bl=(-0.3 + 0.25 * math.sin(t * 6), 0.2), fl=(0.35 + 0.25 * math.sin(t * 6 + 1), 0.15)))
                sd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.8 * sk['u'], sk['sh'][1] - 0.4 * sk['u'])); sd['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.8 * sk['u'], sk['sh'][1] - 0.3 * sk['u']))
                sd['skates'] = True
                bd['x'] = 700; bd['f'] = -1; bd['mouth'] = 'smile'; bd['brow'] = 'up'
                bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.3 * sk['u'], sk['sh'][1] - 0.85 * sk['u'] + 8 * math.sin(t * 10)))
                if t > 23.0:
                    sd['x'] = 600; sd['f'] = 1; sd['pose'] = dict(STAND, lean=0.15)
                    sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.0)); sd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
                    bd['x'] = 690; bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.0)); bd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
                    post.append(('hearts', (620, FLOOR - 320), t - 23.0))
    # ---------- shadows on the wall ----------
    kidshadow = sstep(19.6, 20.6, t)
    sk_s = skeleton(sd)
    if t < 19.6 or True:
        adult = lerp(U * 1.3, U * 0.45, kidshadow)
        if 'hip' not in sd:
            sdx = dict(sd); sdx['x'] = sd['x'] + 80 * kidshadow
            shadow_of(ctx, sdx, skeleton(sdx), adult, 0.8, kid_shape=kidshadow > 0.5)
        else:
            sdd = dict(sd); sdd['u'] = adult; sdd['coat'] = SHC; sdd['headc'] = SHC; sdd['hair'] = ('pony', SHC); sdd['alpha'] = 0.8
            sdd['hip'] = (sd['hip'][0] + 14, FLOOR - 72 - 1.0 * adult); sdd['mouth'] = None; sdd['brow'] = None; sdd['eyes_closed'] = True; sdd['glasses'] = False
            for k_ in ('fa_t', 'ba_t'): sdd.pop(k_, None)
            draw_figure(ctx, sdd)
    if bd.get('alpha', 1) > 0.05 and 'hip' not in bd:
        bsk = skeleton(bd); shadow_of(ctx, bd, bsk, bd['u'] * 1.15, 0.55 * bd.get('alpha', 1))
    FURN()
    box(ctx, 900, t, box_open, sstep(12.0, 13.0, t) * (1 - sstep(14.8, 15.0, t)))
    # ---------- draw people ----------
    if stool: rect(ctx, 270, FLOOR - 46, 64, 10, hexc('#6b4a30')); rect(ctx, 276, FLOOR - 36, 8, 36, hexc('#4a3226')); rect(ctx, 320, FLOOR - 36, 8, 36, hexc('#4a3226'))
    if 9.2 < t < 11.5 or (14.6 < t):
        pass
    for k_ in ('apron', 'grad', 'skates'):
        pass
    bsk = draw_figure(ctx, alive(dict((k_, v) for k_, v in bd.items() if k_ not in ('grad',)), t, 1.1))
    ssk = draw_figure(ctx, alive(dict((k_, v) for k_, v in sd.items() if k_ not in ('apron', 'skates')), t, 2.2))
    if sd.get('apron'):
        rect(ctx, ssk['sh'][0] - 12, ssk['sh'][1] + 20, 24, 40, hexc('#f4f4f4'), 0.95)
    if bd.get('grad') and bd.get('alpha', 1) > 0:
        hd = bsk['head']; a = bd.get('alpha', 1)
        rect(ctx, hd[0] - 30, hd[1] - bsk['hr'] - 6, 60, 8, hexc('#14161f'), a); rect(ctx, hd[0] - 16, hd[1] - bsk['hr'] - 2, 32, 12, hexc('#14161f'), a)
        line(ctx, [(hd[0] + 26, hd[1] - bsk['hr'] - 4), (hd[0] + 30, hd[1] - bsk['hr'] + 20)], 2, hexc('#f2c14e'), a)
    if sd.get('skates'):
        for fk in ('foot_b', 'foot_f'):
            pass
        rect(ctx, ssk['hip'][0] - 30, FLOOR - 14, 60, 10, hexc('#ff6fa0'));
        for wx in (-22, -6, 10, 26): circle(ctx, ssk['hip'][0] + wx, FLOOR - 2, 5, hexc('#ffffff'))
    cache['ssk'] = ssk; cache['bsk'] = bsk
    for p in post:
        if p[0] == 'paper':
            rect(ctx, p[1] - 22, p[2] - 28, 44, 56, hexc('#f6efe2')); [line(ctx, [(p[1] - 14, p[2] - 18 + k * 9), (p[1] + 14, p[2] - 18 + k * 9)], 2, hexc('#9aa3b5')) for k in range(5)]
            atext(ctx, "A+", p[1], p[2] + 22, 20, hexc('#d1342f'))
        elif p[0] == 'toys':
            h = ssk['hand_f']; circle(ctx, h[0], h[1] - 10, 12, hexc('#ffcf9a')); rect(ctx, h[0] - 8, h[1], 16, 22, hexc('#ff6fa0'))
        elif p[0] == 'car':
            rrect(ctx, p[1] - 20, p[2] - 16, 40, 14, 5, hexc('#2ec4b6')); circle(ctx, p[1] - 12, p[2] - 2, 5, hexc('#14161f')); circle(ctx, p[1] + 12, p[2] - 2, 5, hexc('#14161f'))
        elif p[0] == 'book':
            rect(ctx, p[1] - 30, p[2] - 6, 60, 6, hexc('#f6efe2')); glow(ctx, p[1], p[2] - 20, 60, hexc('#ffe3a0'), 0.3)
        elif p[0] == 'shoebox':
            rect(ctx, p[1] - 26, p[2] - 16, 52, 30, hexc('#ff8a3d')); rect(ctx, p[1] - 28, p[2] - 20, 56, 7, hexc('#e06a20'))
        elif p[0] == 'found':
            q = sstep(15.2, 15.8, p[1])
            rect(ctx, 880, FLOOR - 120 - 50 * q, 40, 26, hexc('#ff6fa0'))
            for wx in (-14, 0, 14): circle(ctx, 900 + wx, FLOOR - 92 - 50 * q, 4, hexc('#ffffff'))
            if p[1] > 15.6:
                rect(ctx, 830, FLOOR - 210, 70, 52, hexc('#f6efe2')); atext(ctx, "ME:", 865, FLOOR - 186, 18, hexc('#2a2f48')); atext(ctx, "DANCER", 865, FLOOR - 166, 18, hexc('#d1342f'))
        elif p[0] == 'skates' and 'hand_f' in bsk and t < 19.4:
            h = bsk['hand_f']; rect(ctx, h[0] - 22, h[1] - 6, 44, 18, hexc('#ff6fa0'))
            for wx in (-14, 0, 14): circle(ctx, h[0] + wx, h[1] + 16, 4, hexc('#ffffff'))
    # lamp light
    warmglow(ctx, LAMP[0], LAMP[1] + 30, 420, 0.18)
    ctx.restore()
    ctx.save(); world()
    for p in post:
        if p[0] == 'tears_s': tear_drops(ctx, ssk, p[1], rate=0.9)
        if p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                heart(ctx, p[1][0] + k * 32, p[1][1] - ph * 170, 13, hexc('#ff6b8b'), (1 - ph) * 0.9)
    if 18.8 < t: tear_drops(ctx, ssk, t - 18.8, rate=0.8)
    if 19.6 < t < 21.0:
        for k in range(12):
            ph = ((t - 19.6) * 1.2 + k / 12) % 1
            star(ctx, ssk['hip'][0] + 60 + math.cos(k) * 90, 1000 - ph * 160, 5, hexc('#fff3c4'), (1 - ph) * 0.9)
    ctx.restore()
    if lab and lab[3] > 0:
        X, Y = M(lab[1], lab[2]); label(ctx, lab[0], X, Y, 44, '#ffffff', lab[3])
    # captions
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.6, 25.2, t))
    atext(ctx, "SHE WAS 10...", FW / 2, 330, 66, hexc('#ffffff'), a1)
    a2 = sstep(1.4, 1.8, t) * (1 - sstep(11.6, 12.0, t))
    atext(ctx, "...BUT HER SHADOW WASN'T.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(12.2, 12.6, t) * (1 - sstep(19.3, 19.7, t))
    atext(ctx, "SHE NEVER GOT TO BE A KID.", FW / 2, 420, 64, hexc('#ff8a7a'), a3)
    a4 = sstep(20.4, 20.8, t) * (1 - sstep(24.6, 25.2, t))
    atext(ctx, "UNTIL HE GAVE IT BACK.", FW / 2, 420, 64, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "SHE GREW UP FIRST", "SO YOU DIDN'T", "HAVE TO.", "Tag your big sister.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
