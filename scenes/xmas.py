from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'xm', 15.0)
U = 60
FLOOR = 1350
SEATS = [340, 420, 500, 580, 660, 740]
PEOPLE = [('son', hexc('#3d7cc4'), ('short', BROWN), 1.0, False), ('dil', hexc('#4fa37a'), ('pony', hexc('#7a4a2a')), 0.95, True),
          ('gk1', hexc('#ff8a3d'), ('short', hexc('#7a4a2a')), 0.62, False), ('gk2', hexc('#ff7aa2'), ('pony', hexc('#7a4a2a')), 0.58, True),
          ('dau', hexc('#e9a23b'), ('pony', BROWN), 0.95, True)]
GMC = hexc('#c23b4b')
YEARS = [(0.0, '2016'), (2.4, '2019'), (4.8, '2022'), (7.2, '2025'), (9.6, '2026')]
GONE = {'son': 2.4, 'dil': 2.4, 'gk1': 2.4, 'gk2': 4.8, 'dau': 4.8}
CALLS = [(2.7, ["Sorry Mom,", "work again."]), (5.1, ["Flights are crazy.", "Next year!"]), (7.5, ["Next year,", "I promise!"])]
BACK = 19.2

def plates_n(t):
    if t < 7.2: return 6
    if t < 8.3: return 6
    if t < 9.6: return int(kf(t, [(8.3, 6), (9.2, 1)]))
    if t < 19.4: return 1
    return 1 + int(clamp((t - 19.4) / 1.2) * 5)

def room(ctx, t, door):
    vgrad(ctx, -600, FLOOR, hexc('#2a2148'), hexc('#3a2c58'), -700, 1800)
    for i in range(-6, 16): rect(ctx, i * 110, -600, 3, FLOOR + 600, hexc('#3a2f62'), 0.4)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#2a2252')); rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#4a3f7c'))
    # window with snow
    rect(ctx, 560, 600, 240, 260, hexc('#0b1030'))
    rnd = random.Random(1)
    for i in range(40):
        x = 560 + (rnd.uniform(0, 240) + 10 * math.sin(t + i)) % 240; y = 600 + (rnd.uniform(0, 260) + t * 40 * rnd.uniform(0.6, 1.2)) % 260
        circle(ctx, x, y, rnd.uniform(1.5, 3), hexc('#ffffff'), 0.85)
    rect(ctx, 676, 600, 8, 260, hexc('#4a3a52')); rect(ctx, 550, 590, 260, 12, hexc('#4a3a52')); rect(ctx, 550, 856, 260, 14, hexc('#4a3a52'))
    # tree
    tx = 920
    for i, (w, y) in enumerate([(200, FLOOR - 80), (160, FLOOR - 170), (120, FLOOR - 250), (80, FLOOR - 320)]):
        ctx.new_path(); ctx.move_to(tx - w / 2, y); ctx.line_to(tx + w / 2, y); ctx.line_to(tx, y - 120); ctx.close_path(); setc(ctx, hexc('#1f6b4a')); ctx.fill()
    rect(ctx, tx - 14, FLOOR - 80, 28, 80, hexc('#5a3e28'))
    star(ctx, tx, FLOOR - 450, 22, hexc('#ffd27a'))
    rnd = random.Random(7)
    for i in range(22):
        lx = tx + rnd.uniform(-80, 80); ly = rnd.uniform(FLOOR - 420, FLOOR - 100)
        if abs(lx - tx) < (ly - (FLOOR - 440)) * 0.32:
            on = (int(t * 3) + i) % 3 != 0
            col = [hexc('#ff5a5a'), hexc('#ffd27a'), hexc('#7ad1ff'), hexc('#9aff9a')][i % 4]
            circle(ctx, lx, ly, 5, col, 1.0 if on else 0.35)
            if on: glow(ctx, lx, ly, 16, col, 0.35)
    for i, (gx, c) in enumerate([(860, '#d1342f'), (960, '#3d7cc4'), (1010, '#e9a23b')]):
        rect(ctx, gx - 26, FLOOR - 46, 52, 46, hexc(c)); rect(ctx, gx - 4, FLOOR - 46, 8, 46, hexc('#ffd27a'))
    # door with wreath
    rect(ctx, 30, FLOOR - 300, 160, 300, hexc('#07080f'))
    if door > 0:
        rect(ctx, 40, FLOOR - 290, 140, 290, hexc('#16204a'), door)
        rnd = random.Random(3)
        for i in range(20):
            x = 40 + rnd.uniform(0, 140); y = FLOOR - 290 + (rnd.uniform(0, 290) + t * 50) % 290
            circle(ctx, x, y, 2.5, hexc('#ffffff'), 0.9 * door)
    lw = 140 * (1 - 0.82 * door)
    rect(ctx, 40, FLOOR - 290, lw, 290, hexc('#6a2a2a'))
    if lw > 60:
        ctx.new_path(); ctx.arc(40 + lw / 2, FLOOR - 200, 30, 0, 6.3); ctx.set_line_width(14); setc(ctx, hexc('#1f6b4a')); ctx.stroke()
        circle(ctx, 40 + lw / 2, FLOOR - 172, 7, hexc('#d1342f'))
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))
    # chair backs
    for x in SEATS: rect(ctx, x - 22, FLOOR - 210, 44, 12, hexc('#6b4a30')); rect(ctx, x - 20, FLOOR - 210, 8, 100, hexc('#5a3e28')); rect(ctx, x + 12, FLOOR - 210, 8, 100, hexc('#5a3e28'))

def table_front(ctx, t, n):
    rect(ctx, 290, FLOOR - 124, 500, 12, hexc('#f2ece0'))
    ctx.new_path(); ctx.move_to(290, FLOOR - 114); ctx.line_to(790, FLOOR - 114); ctx.line_to(800, FLOOR - 20); ctx.line_to(280, FLOOR - 20); ctx.close_path(); setc(ctx, hexc('#b8323f')); ctx.fill()
    for i in range(8): rect(ctx, 290 + i * 64, FLOOR - 114, 4, 94, hexc('#9a2a35'), 0.5)
    # center: turkey + small candles-free decor (pine + berries)
    ctx.new_path(); ctx.save(); ctx.translate(540, FLOOR - 138); ctx.scale(44, 22); ctx.arc(0, 0, 1, math.pi, 0); ctx.restore(); setc(ctx, hexc('#c8853a')); ctx.fill()
    for i in range(n):
        x = SEATS[i]
        ctx.new_path(); ctx.save(); ctx.translate(x, FLOOR - 127); ctx.scale(26, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff')); ctx.fill()
        ctx.new_path(); ctx.save(); ctx.translate(x, FLOOR - 128); ctx.scale(14, 3); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#e3ddd0')); ctx.fill()

def seated(t, x, col, hair, s, skirt, f, **kw):
    d = dict(x=0, ground=0, u=U * s, f=f, coat=col, skirt=skirt, skirt_len=0.1, buttons=(0, 0), hair=hair, mouth='smile', brow='flat',
             headr=1.12 if s < 0.7 else 1.0, pose=dict(lean=0.05, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.5), fa=(0.5, 0.8)))
    d['hip'] = (x, FLOOR - 108 - 20 * (1 - s)); d.update(kw)
    return alive(d, t, x * 0.013)

CAM = [(0, 1.5, 540, 1440), (1.4, 1.18, 540, 1400), (9.6, 1.18, 540, 1400), (12.6, 1.45, 400, 1430), (14.0, 1.25, 300, 1410), (17.0, 1.2, 420, 1400),
       (19.2, 1.18, 540, 1400), (30, 1.06, 540, 1380)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    door = sstep(14.0, 14.3, t) * (1 - sstep(16.6, 17.0, t))
    ctx.save(); world()
    room(ctx, t, door)
    post = []; bubbles = []
    g = sstep(0.0, 9.6, t)
    # ---------- family at the table ----------
    for i, (nm, col, hair, s, sk_) in enumerate(PEOPLE):
        x = SEATS[i + 1]
        s2 = s if nm not in ('gk1', 'gk2') or t < BACK else s * 1.25
        if t < GONE[nm] + 0.4: a = 1 - sstep(GONE[nm], GONE[nm] + 0.4, t)
        elif t > BACK: a = sstep(BACK, BACK + 0.5, t)
        else: a = 0
        if a <= 0.01: continue
        d = seated(t, x, col, hair, s2, sk_, 1 if x < 540 else -1, alpha=a)
        if t > BACK + 1.5: d['mouth'] = 'smile'; d['brow'] = 'up'
        if t < 2.0 or t > BACK + 1.5:
            d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        draw_figure(ctx, d)
        if a < 1 and t < BACK: post.append(('poof', x, FLOOR - 180, 1 - a))
    # ---------- grandma ----------
    gm = dict(x=360, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.06 + 0.12 * g), coat=GMC, skirt=True, skirt_len=0.25, buttons=(0, 0),
              hair=('bun', mixc(hexc('#9a9aa0'), GREY, g)), glasses=True, mouth='smile', brow='flat')
    stand_behind = False
    if t < 2.4:
        gm = seated(t, SEATS[0], GMC, ('bun', hexc('#9a9aa0')), 1.0, True, 1, glasses=True)
        gm['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * U, sk['sh'][1] + 0.6 * U))
    elif t < 9.6:
        # sets plates along the table, then picks them up again
        k = (t - 2.4) % 2.4
        gx = kf(k, [(0, 330), (1.6, 760), (2.4, 330)])
        gm['x'] = gx; gm['f'] = 1 if k < 1.6 else -1; gm['pose'] = walk_pose(t * 4, amp=0.35); gm['pose']['lean'] = 0.1 + 0.1 * g
        gm['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * U, sk['sh'][1] + 0.7 * U))
        stand_behind = True
        if t > 4.8: gm['mouth'] = 'flat'
        if t > 7.2: gm['brow'] = 'sad'
    elif t < 14.0:
        gm = seated(t, SEATS[0], GMC, ('bun', GREY), 1.0, True, 1, glasses=True, mouth='flat', brow='sad')
        gm['pose'] = dict(gm['pose'], lean=0.25, head=0.3)
        if t > 12.8: gm['pose'] = dict(gm['pose'], head=-0.1); gm['brow'] = 'up'; gm['mouth'] = 'o'
    elif t < BACK:
        gx = kf(t, [(14.0, 340), (14.8, 230)])
        gm['x'] = gx; gm['f'] = -1; gm['hair'] = ('bun', GREY)
        if t < 14.8: gm['pose'] = walk_pose(t * 4, amp=0.35)
        else:
            gm['mouth'] = 'o' if t < 15.6 else 'smile'; gm['brow'] = 'up'
            gm['fa_t'] = (lambda sk: (sk['sh'][0] - 0.3 * U, sk['sh'][1] + 0.0 * U)); gm['ba_t'] = (lambda sk: (sk['sh'][0] - 0.25 * U, sk['sh'][1] + 0.05 * U))
            post.append(('tears', 'gm', t - 15.0))
        if t > 17.6: gm['alpha'] = 1 - sstep(17.6, 18.2, t)
    else:
        gm = seated(t, SEATS[0], GMC, ('bun', GREY), 1.0, True, 1, glasses=True, mouth='smile', brow='up', alpha=sstep(BACK, BACK + 0.5, t))
        post.append(('tears', 'gm', t - BACK))
    gsk = draw_figure(ctx, gm)
    cache['gsk'] = gsk
    if 2.4 < t < 9.6:
        h = gsk['hand_f']; ctx.new_path(); ctx.save(); ctx.translate(h[0], h[1] - 4); ctx.scale(22, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff')); ctx.fill()
    table_front(ctx, t, plates_n(t))
    # phone on the table with calls
    for (tc, lines) in CALLS:
        if tc < t < tc + 1.7:
            post.append(('phone', 700, FLOOR - 134, t - tc))
            bubbles.append(((700, FLOOR - 160), lines, sstep(tc, tc + 0.15, t) * (1 - sstep(tc + 1.55, tc + 1.7, t))))
    # ---------- the family at the door ----------
    if 14.2 < t < 18.4:
        a = sstep(14.2, 14.5, t) * (1 - sstep(17.6, 18.2, t))
        xs = [120, 70, 30, -10, -50]
        for i, (nm, col, hair, s, sk_) in enumerate(PEOPLE):
            s2 = s * 1.25 if nm in ('gk1', 'gk2') else s
            x = xs[i] + (60 if nm == 'gk1' else 0)
            d = dict(x=x if nm != 'gk1' else 170, ground=FLOOR, u=U * s2, f=1, pose=dict(STAND), coat=col, skirt=sk_, skirt_len=0.15, buttons=(0, 0), hair=hair,
                     mouth='smile', brow='up', alpha=a, headr=1.08 if s2 < 0.8 else 1.0)
            if nm == 'gk1':
                d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
            if nm == 'son':
                d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.2 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
            if t > 15.6 and nm in ('son', 'dau'):
                d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.0))
            ksk = draw_figure(ctx, alive(d, t, i))
            if nm == 'gk1':
                h = ksk['hand_f']; ctx.new_path(); ctx.save(); ctx.translate(h[0] + 6, h[1] - 2); ctx.scale(20, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#ffffff'), a); ctx.fill()
                if 15.2 < t < 17.2: bubbles.append((ksk['head'], ["We brought our own", "plates, Grandma!"], sstep(15.2, 15.35, t) * (1 - sstep(17.05, 17.2, t))))
            if nm == 'son':
                h = ksk['hand_b']; rect(ctx, h[0] - 18, h[1] - 4, 36, 30, hexc('#2ec4b6'), a); rect(ctx, h[0] - 3, h[1] - 4, 6, 30, hexc('#ffd27a'), a)
    if t > BACK + 0.3:
        for i in range(1, 6):
            tp = 19.4 + (i - 1) * 0.24
            if 0 < t - tp < 0.5: post.append(('spark', SEATS[i], FLOOR - 140, (t - tp) / 0.5))
        post.append(('hearts', (520, FLOOR - 330), t - BACK - 0.3))
    warmglow(ctx, 540, FLOOR - 200, 560, 0.12 + 0.1 * sstep(BACK, BACK + 1, t) - 0.06 * sstep(7.2, 9.6, t) * (1 - sstep(BACK, BACK + 1, t)))
    for p in post:
        if p[0] == 'poof':
            q = p[3]; ctx.new_path(); ctx.arc(p[1], p[2], 20 + q * 70, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#c9cfe6'), 0.5 * (1 - q)); ctx.stroke()
        elif p[0] == 'phone':
            rrect(ctx, p[1] - 8, p[2] - 4, 16, 8, 2, hexc('#14161f')); glow(ctx, p[1], p[2] - 4, 50, hexc('#9fd3ff'), 0.6)
        elif p[0] == 'tears':
            tear_drops(ctx, cache['gsk'], p[2], rate=0.9)
        elif p[0] == 'spark':
            q = p[3]
            for k in range(6): star(ctx, p[1] + math.cos(k) * 30 * q, p[2] - 20 * q + math.sin(k) * 20 * q, 6 * (1 - q), hexc('#fff3c4'), 1 - q)
        elif p[0] == 'hearts':
            for k in range(5):
                ph = (p[2] * 0.45 + k / 5) % 1
                heart(ctx, p[1][0] - 80 + k * 40, p[1][1] - ph * 180, 13, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(0, 0.5, p[2]))
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 30 * z, lines, a, fs=40)
    for (ty, yr) in YEARS:
        if ty <= t < ty + 1.3:
            label(ctx, "CHRISTMAS " + yr, FW / 2, 560, 42, '#ffffff', sstep(ty, ty + 0.2, t) * (1 - sstep(ty + 1.0, ty + 1.3, t)), bg='#5a1a24')
        if ty > 0 and ty - 0.2 < t < ty + 0.2:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 1 - abs(t - ty) / 0.2); ctx.fill()
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "EVERY CHRISTMAS SHE SETS THE TABLE...", FW / 2, 330, 52, hexc('#ffffff'), a1)
    a2 = sstep(1.5, 1.9, t) * (1 - sstep(9.6, 10.0, t))
    atext(ctx, "...BUT WHO STILL COMES?", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(10.2, 10.6, t) * (1 - sstep(13.8, 14.2, t))
    atext(ctx, "THIS YEAR SHE SET ONE PLATE.", FW / 2, 420, 60, hexc('#ff8a7a'), a3)
    if t > 25.0:
        thesis(ctx, t, 25.3, "SHE ALWAYS SETS YOUR PLATE.", "GO HOME", "FOR CHRISTMAS.", "Tag who you're going home to.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
