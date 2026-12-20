from kit import *

# SIXTY YEARS LATE – 1966: a boy holds a folded yellow note at the locker next to hers; the bell rings
# first and he never gives it. Two lives run side by side (weddings, kids, grey hair, an empty chair),
# the note always glowing on his shelf. 2026, the 60-year class reunion: he finally hands it over.
# She takes out a pen, ticks YES and adds one word: "finally".
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'sx', 15.0)
FLOOR = 1400
BELL = 4.6
SPLIT = 7.2                                   # -> two lives
ERAS = [7.2, 9.1, 11.0, 12.9]
YEARS = ['1972', '1988', '2008', '2021']
HALL = 15.0                                   # -> reunion
GIVE = 17.9                                   # he holds the note out
CARD = 18.8                                   # close-up of the note
TICK = 20.2
WRITE = 20.8
BACK = 22.5                                   # wide again, her reaction
THESIS = 25.2
HIMC = hexc('#3f6e9e'); HERC = hexc('#c76b8a')
NOTE = hexc('#f3d36b'); NOTE_OLD = hexc('#e2c27a')
YOUNG_H = hexc('#3a2418'); HER_H = hexc('#7a4a2a')

def fig(x, ground, u, f, coat, hair, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def note_prop(ctx, x, y, s=1.0, a=1.0, col=NOTE, rot=0.0, glow_a=0.0):
    if a <= 0: return
    if glow_a > 0: glow(ctx, x, y, 70 * s, hexc('#ffe9a0'), glow_a * a)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -15 * s, -11 * s, 30 * s, 22 * s, 2 * s, col, a)
    line(ctx, [(-15 * s, -11 * s), (0, 0), (15 * s, -11 * s)], 1.6 * s, mixc(col, hexc('#6a4a10'), 0.5), a * 0.8)
    heart(ctx, 0, 6 * s, 4.5 * s, hexc('#d1342f'), a)
    ctx.restore()

def veil(ctx, sk, a):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']; hip = sk['hip']
    ctx.new_path(); ctx.move_to(hx - f * hr * 0.1, hy - hr * 1.0)
    ctx.curve_to(hx - f * hr * 1.5, hy - hr * 0.5, hx - f * hr * 1.8, hip[1] - hr, hx - f * hr * 1.3, hip[1] + hr * 0.2)
    ctx.line_to(hx - f * hr * 0.3, hip[1] - hr * 0.5); ctx.close_path(); setc(ctx, hexc('#ffffff'), 0.6 * a); ctx.fill()
    for k in range(4):
        circle(ctx, hx - f * hr * 0.5 + f * k * hr * 0.28, hy - hr * 0.98 - math.sin(k / 3 * math.pi) * hr * 0.18, hr * 0.14, hexc('#fff0f5'), a)

def bow_tie(ctx, sk, a):
    sh = sk['sh']; u = sk['u']
    x, y = sh[0] + sk['f'] * 0.1 * u, sh[1] + 0.08 * u
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 0.15 * u, y - 0.08 * u); ctx.line_to(x - 0.15 * u, y + 0.08 * u); ctx.close_path()
    ctx.move_to(x, y); ctx.line_to(x + 0.15 * u, y - 0.08 * u); ctx.line_to(x + 0.15 * u, y + 0.08 * u); ctx.close_path(); setc(ctx, hexc('#141414'), a); ctx.fill()

def cane(ctx, sk, a=1.0, ground=FLOOR):
    h = sk['hand_b']; line(ctx, [h, (h[0] + sk['f'] * 8, ground)], 5, hexc('#5a3e28'), a)
    ctx.new_path(); ctx.arc(h[0] - sk['f'] * 8, h[1], 8, math.pi, 2 * math.pi); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28'), a); ctx.stroke()

# ------------------------------------------------------------------ 1966 hallway
def hallway(ctx, t):
    vgrad(ctx, 600, FLOOR, hexc('#cfe3cf'), hexc('#a9cdb0'), -200, 1300)
    rect(ctx, -200, 600, 1500, 40, hexc('#86b393'))
    # pennant + clock
    ctx.new_path(); ctx.move_to(150, 770); ctx.line_to(420, 795); ctx.line_to(150, 820); ctx.close_path(); setc(ctx, hexc('#b3263a')); ctx.fill()
    ctx.select_font_face(ANTON); ctx.set_font_size(30); ctx.move_to(170, 807); setc(ctx, hexc('#fff3d0')); ctx.show_text("CLASS OF '66")
    # school bell
    shake = math.sin(t * 70) * 4 * (1 - sstep(BELL + 1.3, BELL + 1.6, t)) if t > BELL else 0
    bx, by = 900 + shake, 800
    rect(ctx, 890, 775, 20, 14, hexc('#444a55'))
    circle(ctx, bx, by, 30, hexc('#c8392b')); circle(ctx, bx - 8, by - 8, 9, hexc('#ee6a5c')); circle(ctx, bx, by, 6, hexc('#2a2a2a'))
    if BELL < t < BELL + 1.5:
        q = (t - BELL) * 3 % 1
        for s in (-1, 1):
            for k in range(3):
                ang = s * (0.5 + k * 0.4)
                r0 = 44 + 14 * q; r1 = 62 + 14 * q
                line(ctx, [(900 + s * r0 * math.cos(ang - s * 0.0), 800 - r0 * math.sin(abs(ang)) * 0.4),
                           (900 + s * r1 * math.cos(ang), 800 - r1 * math.sin(abs(ang)) * 0.4)], 4, hexc('#1b2133'), 1 - q)
    # lockers
    for i in range(9):
        x = 0 + i * 120; top = 860
        hero = i in (3, 4)
        c = hexc('#4f8f86') if not hero else hexc('#5aa198')
        rect(ctx, x + 4, top, 112, FLOOR - top - 30, c)
        rect(ctx, x + 4, top, 112, 8, mixc(c, hexc('#ffffff'), 0.25))
        for k in range(4): rect(ctx, x + 34, top + 30 + k * 14, 52, 5, mixc(c, hexc('#000000'), 0.35))
        rrect(ctx, x + 92, top + 230, 10, 44, 4, hexc('#c9c9c9'))
        rect(ctx, x + 40, top + 120, 40, 22, hexc('#e9e4d0'), 0.8)
        ctx.select_font_face(FONT); ctx.set_font_size(16); setc(ctx, hexc('#333333')); ctx.move_to(x + 44, top + 137); ctx.show_text(str(212 + i))
    rect(ctx, -200, FLOOR - 30, 1500, 30, hexc('#3d5f58'))
    # checkered floor
    for r in range(10):
        for c_ in range(-2, 12):
            y0 = FLOOR + r * 56; col = '#e8e2d2' if (r + c_) % 2 else '#b9b2a2'
            rect(ctx, c_ * 110 + (r % 2) * 0, y0, 110, 56, hexc(col))

def scene_1966(ctx, t):
    hallway(ctx, t)
    # friends run in from the right after the bell
    for j, (col, hair) in enumerate([('#e9a23b', ('pony', hexc('#3a2418'))), ('#7d5ba6', ('short', hexc('#d9a441')))]):
        if t > BELL + 0.2:
            k = t - BELL - 0.2
            x = kf(k, [(0, 1180 + j * 90), (0.9, 860 + j * 110), (1.4, 860 + j * 110), (3.0, 1300 + j * 110)])
            fdir = -1 if k < 1.15 else 1
            mov = (k < 0.9) or (k > 1.4)
            d = fig(x, FLOOR, 52, fdir, hexc(col), hair, skirt=hair[0] == 'pony', pose=run_pose(t * 7) if mov else dict(STAND), mouth='o' if k < 1.4 else 'smile', brow='up')
            draw_figure(ctx, alive(d, t, j + 4))
    # her
    hk = t - BELL - 0.9
    hx = 700 if hk < 0.5 else kf(hk, [(0.5, 700), (2.6, 1250)])
    her = fig(hx, FLOOR, 54, -1 if t < BELL + 1.1 else 1, HERC, ('pony', HER_H), skirt=True, skirt_len=0.2, mouth='smile', brow='up')
    if t < BELL:
        her['pose'] = dict(STAND, head=-0.05)
        her['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))   # holds her books
    elif hk > 0.5:
        her['pose'] = walk_pose(t * 6, amp=0.8)
    hsk = draw_figure(ctx, alive(her, t, 2))
    if t < BELL + 1.1:
        h = hsk['hand_f']; rect(ctx, h[0] - 16, h[1] - 34, 30, 40, hexc('#2e5c9a')); rect(ctx, h[0] - 12, h[1] - 30, 24, 34, hexc('#d1342f'))
    # him
    step = sstep(3.6, 4.4, t) * (1 - sstep(BELL + 0.3, BELL + 1.2, t))
    me = fig(430 + 50 * step, FLOOR, 56, 1, HIMC, ('short', YOUNG_H), blush=0.6 + 0.4 * sstep(2, 4, t), brow='up' if t < BELL + 1.0 else 'sad')
    me['pose'] = walk_pose(t * 5, amp=0.4) if 3.6 < t < 4.4 else dict(STAND, head=0.05 if t < BELL + 1 else -0.18)
    if t < 3.6:
        me['fa_t'] = (lambda sk: (sk['hip'][0] - 0.55 * sk['u'], sk['hip'][1] - 0.15 * sk['u']))      # note hidden behind his back
        me['mouth'] = 'flat'
    elif t < BELL + 1.4:
        lift = sstep(3.6, 4.2, t)
        me['fa_t'] = (lambda sk: (sk['sh'][0] + (0.3 + 0.9 * lift) * sk['u'], sk['sh'][1] + (0.7 - 0.6 * lift) * sk['u']))
        me['mouth'] = 'o' if t > BELL else 'smile'
    else:
        down = sstep(BELL + 1.4, BELL + 2.2, t)
        me['fa_t'] = (lambda sk: (sk['hip'][0] + 0.25 * sk['u'], sk['hip'][1] - (0.1 - 0.0 * down) * sk['u']))
        me['mouth'] = 'sad'
    msk = draw_figure(ctx, alive(me, t, 1))
    h = msk['hand_f']
    if t < BELL + 2.4: note_prop(ctx, h[0], h[1] - 4, 1.1, 1 - sstep(BELL + 2.1, BELL + 2.4, t))
    if 1.6 < t < 3.5:
        a = sstep(1.6, 1.8, t) * (1 - sstep(3.3, 3.5, t))
        bubble(ctx, msk['head'][0], msk['head'][1] - 50, ["Just give it", "to her..."], a, fs=40, thought=True)
    label(ctx, "1966", 540, 830, 46, '#fff3d0', 1.0, bg='#2a3a72')
    return msk

# ------------------------------------------------------------------ two lives (split screen)
def era_k(t):
    """index of current era and crossfade weight from the previous one"""
    n = 0
    for i, e in enumerate(ERAS):
        if t >= e: n = i
    return n, sstep(ERAS[n], ERAS[n] + 0.35, t)

def room(ctx, side, n):
    x0 = 0 if side < 0 else 540
    if side < 0: vgrad(ctx, 600, FLOOR, hexc('#5d6f9a'), hexc('#7d8fb8'), x0, x0 + 540)
    else: vgrad(ctx, 600, FLOOR, hexc('#d99a7e'), hexc('#efc0a2'), x0, x0 + 540)
    for k in range(9): rect(ctx, x0 + 20 + k * 60, 640, 3, FLOOR - 640, hexc('#ffffff'), 0.06)
    rect(ctx, x0, FLOOR, 540, 520, hexc('#6a4a32') if side < 0 else hexc('#8a5a3a'))
    for k in range(6): rect(ctx, x0, FLOOR + 40 + k * 80, 540, 4, hexc('#000000'), 0.15)
    rect(ctx, x0, FLOOR - 14, 540, 14, hexc('#3a2a1e'))
    if side > 0:   # her window
        rect(ctx, 720, 900, 150, 190, hexc('#f6e7d2')); rect(ctx, 730, 910, 130, 170, hexc('#8ec5ff') if n < 3 else hexc('#253566'))
        rect(ctx, 792, 910, 6, 170, hexc('#f6e7d2')); rect(ctx, 730, 992, 130, 6, hexc('#f6e7d2'))
        if n == 3: circle(ctx, 825, 950, 12, hexc('#f3f0e0'))

def shelf(ctx, t, n, take):
    rect(ctx, 150, 1020, 200, 12, hexc('#4a3424'))
    for k, (c, h) in enumerate([('#b3263a', 70), ('#2e5c9a', 62), ('#d9a441', 74), ('#2e7d5b', 66)]):
        rect(ctx, 170 + k * 26, 1020 - h, 22, h, hexc(c))
    if take < 0.5:
        note_prop(ctx, 304, 1004, 1.0, 1.0, mixc(NOTE, NOTE_OLD, n / 3), rot=-0.2, glow_a=0.35 + 0.15 * math.sin(t * 4))

def photo(ctx, x, y, a, couple=True):
    rect(ctx, x - 40, y - 50, 80, 100, hexc('#d9a441'), a); rect(ctx, x - 32, y - 42, 64, 84, hexc('#f4ead2'), a)
    circle(ctx, x - 12, y - 10, 9, HIMC if couple else HERC, a); circle(ctx, x + 12, y - 10, 9, hexc('#9a8a7a'), a)
    rect(ctx, x - 20, y + 2, 16, 24, hexc('#3a3a4a'), a); rect(ctx, x + 4, y + 2, 16, 24, hexc('#6a6a7a'), a)

def armchair(ctx, x, a, col):
    rrect(ctx, x - 60, FLOOR - 120, 120, 100, 18, col, a); rrect(ctx, x - 70, FLOOR - 70, 140, 50, 14, mixc(col, hexc('#000000'), 0.2), a)
    rect(ctx, x - 60, FLOOR - 22, 10, 22, hexc('#3a2a1e'), a); rect(ctx, x + 50, FLOOR - 22, 10, 22, hexc('#3a2a1e'), a)

def life(ctx, t, side, n, a):
    if a <= 0: return
    ME = 260 if side < 0 else 820            # main character
    PA = ME + 110 if side < 0 else ME - 110
    f_me = 1 if side < 0 else -1
    grey = [0.0, 0.15, 0.6, 1.0][n]
    if side < 0: hair = ('short', mixc(YOUNG_H, GREY, grey)); col = HIMC
    else: hair = ('bun', mixc(HER_H, GREY, grey)) if n >= 2 else ('pony', HER_H); col = HERC
    lean = [0.0, 0.0, 0.04, 0.12][n]
    if n == 0:   # wedding
        me = fig(ME, FLOOR - 14, 52, f_me, hexc('#1f2a44') if side < 0 else hexc('#f6f2ea'), hair, skirt=side > 0, skirt_len=0.3, alpha=a, brow='up')
        pa = fig(PA, FLOOR - 14, 50 if side < 0 else 54, -f_me, hexc('#f6f2ea') if side < 0 else hexc('#2a2f40'), ('pony', hexc('#c48a4a')) if side < 0 else ('short', hexc('#5a3a22')),
                 skirt=side < 0, skirt_len=0.3, alpha=a, brow='up')
        me['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.9 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        pa['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.9 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        for d, bride in ((me, side > 0), (pa, side < 0)):
            sk = draw_figure(ctx, alive(d, t, 1 + side))
            if bride: veil(ctx, sk, a)
            else: bow_tie(ctx, sk, a)
        rnd = random.Random(3 + side)
        for i in range(14):
            x = (0 if side < 0 else 540) + rnd.uniform(30, 510); y = 700 + ((t * 90 + rnd.uniform(0, 600)) % 650)
            circle(ctx, x, y, 5, hexc(rnd.choice(['#ffb7cf', '#fff3c4', '#ffffff'])), 0.8 * a)
    elif n in (1, 2):
        me = fig(ME, FLOOR - 14, 52, f_me, col, hair, skirt=side > 0, skirt_len=0.2, alpha=a, pose=dict(STAND, lean=lean), glasses=n == 2)
        pc_ = hexc('#7a8a6a') if side < 0 else hexc('#4a5a7a')
        pa = fig(PA, FLOOR - 14, 50 if side < 0 else 54, -f_me, pc_, ('pony', mixc(hexc('#c48a4a'), GREY, grey)) if side < 0 else ('short', mixc(hexc('#5a3a22'), GREY, grey)),
                 skirt=side < 0, skirt_len=0.2, alpha=a, pose=dict(STAND, lean=lean))
        draw_figure(ctx, alive(pa, t, 3 + side))
        if n == 1:   # a kid between them
            kx = (ME + PA) / 2
            kd = fig(kx, FLOOR - 14 - abs(math.sin(t * 6)) * 14, 30, f_me if side < 0 else -f_me, hexc('#e9a23b') if side < 0 else hexc('#2e7d5b'), ('short', hexc('#3a2418')), alpha=a, mouth='o' if int(t * 3) % 2 else 'smile')
            draw_figure(ctx, alive(kd, t, 5 + side))
        else:
            photo(ctx, (ME + PA) / 2, 900, a, couple=False)
        if side < 0 and n == 2:   # he looks back up at the shelf
            me['pose'] = dict(STAND, lean=lean, head=-0.25)
        draw_figure(ctx, alive(me, t, 2 + side))
    else:        # 2021, alone
        armchair(ctx, PA, a, hexc('#7a4a5a') if side < 0 else hexc('#4a6a7a'))
        photo(ctx, PA, 860, a)
        heart(ctx, PA + 36, 800, 10, hexc('#ff6b8b'), a)
        me = fig(ME, FLOOR - 14, 50, f_me, col, hair, skirt=side > 0, skirt_len=0.25, alpha=a, pose=dict(STAND, lean=lean, head=0.1), glasses=True, mouth='flat', brow='sad')
        if side < 0:
            me['ba_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
            me['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
        else:
            me['f'] = 1    # looking out of her window
            me['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        sk = draw_figure(ctx, alive(me, t, 2 + side))
        if side < 0:
            cane(ctx, sk, a, FLOOR - 14); h = sk['hand_f']; note_prop(ctx, h[0] + 6, h[1] - 8, 1.1, a, NOTE_OLD, glow_a=0.5)
        else:
            h = sk['hand_f']; rrect(ctx, h[0] - 4, h[1] - 18, 22, 24, 4, hexc('#f4ead2'), a)
            for k in range(3):
                ph = (t * 0.6 + k / 3) % 1; circle(ctx, h[0] + 7 + 6 * math.sin(ph * 6), h[1] - 26 - ph * 50, 4 + ph * 6, hexc('#ffffff'), 0.35 * (1 - ph) * a)

def scene_split(ctx, t):
    n, k = era_k(t)
    ctx.save(); ctx.translate(540, 1150); ctx.scale(1.3, 1.3); ctx.translate(-540, -1150)
    for side in (-1, 1):
        ctx.save(); ctx.rectangle(0 if side < 0 else 540, 0, 540, FH); ctx.clip()
        room(ctx, side, n)
        if side < 0: shelf(ctx, t, n, 1.0 if n == 3 else 0.0)
        if k < 1 and n > 0: life(ctx, t, side, n - 1, 1 - k)
        life(ctx, t, side, n, k if n > 0 else 1.0)
        ctx.restore()
    ctx.restore()
    rect(ctx, 535, 600, 10, FH - 600, hexc('#fff6e0'))
    # year tag
    label(ctx, YEARS[n], 540, 790, 50, '#fff3d0', 1.0, bg='#2a3a72')

# ------------------------------------------------------------------ 2026 reunion
def reunion_bg(ctx, t, warm):
    vgrad(ctx, 600, FLOOR, hexc('#2c2550'), hexc('#4a3a6a'), -200, 1300)
    rect(ctx, -200, FLOOR, 1500, 600, hexc('#a8743e'))
    for k in range(14): rect(ctx, -200 + k * 110, FLOOR, 4, 600, hexc('#7a5228'), 0.6)
    vgrad(ctx, FLOOR, FLOOR + 400, hexc('#000000', 0.0), hexc('#000000', 0.35), -200, 1300)
    # banner
    rect(ctx, 120, 940, 840, 96, hexc('#f4ead2')); rect(ctx, 120, 940, 840, 10, hexc('#d9a441')); rect(ctx, 120, 1026, 840, 10, hexc('#d9a441'))
    ctx.select_font_face(ANTON); ctx.set_font_size(52); s = "CLASS OF '66  ·  60 YEARS"; ex = ctx.text_extents(s)
    ctx.move_to(540 - ex[2] / 2 - ex[0], 1008); setc(ctx, hexc('#8e1b2a')); ctx.show_text(s)
    # string lights
    for row, y0 in enumerate((870, 1080)):
        pts = []
        for i in range(23):
            x = -20 + i * 52; y = y0 + 30 * math.sin(i / 22 * math.pi * 3) ** 2
            pts.append((x, y))
        line(ctx, pts, 2, hexc('#1a1a2a'))
        for i, (x, y) in enumerate(pts):
            tw = 0.6 + 0.4 * math.sin(t * 2.5 + i * 1.3 + row)
            c = hexc(['#ffd27a', '#ff8fa3', '#9fd3ff', '#c9f29b'][i % 4])
            glow(ctx, x, y + 10, 26 + 14 * warm, c, (0.3 + 0.3 * warm) * tw)
            circle(ctx, x, y + 10, 6, c)
    # punch table
    rect(ctx, 800, FLOOR - 120, 260, 16, hexc('#f4ead2')); rect(ctx, 800, FLOOR - 104, 260, 104, hexc('#e9e1cc'))
    ctx.new_path(); ctx.arc(930, FLOOR - 120, 46, 0, math.pi); setc(ctx, hexc('#d1342f'), 0.85); ctx.fill()
    for k in range(3): rrect(ctx, 840 + k * 24, FLOOR - 146, 16, 26, 3, hexc('#ffffff'), 0.8)

def scene_reunion(ctx, t, cache):
    warm = sstep(BACK, BACK + 1.0, t)
    reunion_bg(ctx, t, warm)
    # two old classmates chatting in the back right
    for j, (x, col, hair) in enumerate([(1000, '#4f7a5a', ('short', GREY)), (1060, '#9a6a3a', ('bun', GREY))]):
        d = fig(x, FLOOR - 170, 38, -1 if j == 0 else 1, hexc(col), hair, skirt=j == 1, glasses=True, alpha=0.7, mouth='o' if int(t * 2 + j) % 2 else 'smile')
        d['f'] = -1 if j == 1 else 1
        draw_figure(ctx, alive(d, t, 7 + j))
    # her at the table
    turned = t > 17.0
    her = fig(700, FLOOR, 52, -1 if turned else 1, hexc('#9a7ab8'), ('bun', GREY), skirt=True, skirt_len=0.25, glasses=True, pose=dict(STAND, lean=0.06), brow='up')
    if not turned: her['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
    if GIVE + 0.4 < t < BACK:
        her['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.35 * sk['u'])); her['mouth'] = 'o'
    if t >= BACK:
        k = t - BACK
        laugh = k < 2.0
        her['mouth'] = 'o' if (laugh and int(t * 6) % 2) else 'smile'; her['blush'] = 0.9
        her['x'] = kf(k, [(0, 700), (1.2, 620)])
        her['pose'] = dict(STAND, lean=0.08 + (0.05 * math.sin(t * 12) if laugh else 0), head=0.1)
        her['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))     # arm through his
    # him walking in with the cane
    mx = kf(t, [(HALL, 90), (17.8, 480)])
    walking = t < 17.8
    me = fig(mx, FLOOR, 54, 1, HIMC, ('short', GREY), glasses=True, pose=walk_pose(t * 4.2, amp=0.45, lean=0.12) if walking else dict(STAND, lean=0.12, head=-0.05), brow='up',
             mouth='flat' if t < GIVE else 'smile')
    me['ba_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
    if t < GIVE - 0.6: me['fa_t'] = (lambda sk: (sk['hip'][0] + 0.25 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
    elif t < BACK:
        g = sstep(GIVE - 0.6, GIVE, t)
        me['fa_t'] = (lambda sk: (sk['sh'][0] + (0.3 + 0.85 * g) * sk['u'], sk['sh'][1] + (0.75 - 0.5 * g) * sk['u']))
    else:
        me['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.35 * sk['u']) if t - BACK < 1.6 else (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        me['blush'] = 0.8
    if t > THESIS:   # slow sway together
        sw = math.sin((t - THESIS) * 1.6)
        me['pose'] = dict(STAND, lean=0.1 + 0.03 * sw, head=0.05); her['pose'] = dict(STAND, lean=0.1 - 0.03 * sw, head=0.1)
    msk = draw_figure(ctx, alive(me, t, 1))
    cane(ctx, msk)
    hsk = draw_figure(ctx, alive(her, t, 2))
    if not turned:
        h = hsk['hand_f']; rrect(ctx, h[0] - 6, h[1] - 22, 16, 26, 3, hexc('#ff8a7a'), 0.9)
    if GIVE - 0.6 < t < BACK:
        h = msk['hand_f']; note_prop(ctx, h[0] + 4, h[1] - 6, 1.1, 1.0, NOTE_OLD, glow_a=0.6)
    if t >= BACK:
        h = hsk['hand_f']; note_prop(ctx, h[0] - 10, h[1] - 30, 1.1, 1.0, NOTE_OLD, rot=0.2, glow_a=0.4)
        if t - BACK < 2.4: tear_drops(ctx, msk, t - BACK, rate=1.4)
        for k in range(7):
            ph = ((t - BACK) * 0.4 + k / 7) % 1
            x = 560 + 70 * math.sin(k * 2.1 + ph * 3); y = msk['head'][1] - 30 - ph * 330
            heart(ctx, x, y, 14 + 4 * (k % 2), hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(BACK + 0.3, BACK + 0.8, t))
    return msk, hsk

def card(ctx, t):
    a = sstep(CARD, CARD + 0.35, t) * (1 - sstep(BACK - 0.35, BACK, t))
    if a <= 0: return
    rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.62 * a)
    s = 0.9 + 0.1 * eout(clamp((t - CARD) / 0.5))
    ctx.save(); ctx.translate(540, 1080); ctx.scale(s, s); ctx.rotate(-0.03)
    glow(ctx, 0, 0, 520, hexc('#ffe9a0'), 0.25 * a)
    rrect(ctx, -330, -230, 660, 460, 10, hexc('#ead8a2'), a)
    for k in range(9): rect(ctx, -300, -150 + k * 44, 600, 2, hexc('#9ab0d0'), 0.6 * a)
    rect(ctx, -260, -230, 3, 460, hexc('#e08a8a'), 0.7 * a)
    rect(ctx, -330, -6, 660, 6, hexc('#c9b27a'), 0.6 * a)     # old fold line
    for (x, y, r) in [(250, -170, 30), (-280, 180, 24)]: circle(ctx, x, y, r, hexc('#c9a865'), 0.35 * a)   # age stains
    ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(50); setc(ctx, hexc('#1f3a7a'), a)
    for i, s_ in enumerate(["Will you go out", "with me?"]):
        ex = ctx.text_extents(s_); ctx.move_to(-ex[2] / 2 - ex[0], -110 + i * 66); ctx.show_text(s_)
    ctx.set_font_size(46)
    for bx, word in ((-200, "YES"), (90, "NO")):
        ctx.new_path(); ctx.rectangle(bx, 30, 46, 46); ctx.set_line_width(4); setc(ctx, hexc('#1f3a7a'), a); ctx.stroke()
        ctx.move_to(bx + 60, 70); ctx.show_text(word)
    ctx.set_font_size(30); ctx.move_to(130, 160); ctx.show_text("- spring '66");
    # red tick in YES
    q = clamp((t - TICK) / 0.45)
    if q > 0:
        p0, p1, p2 = (-194, 50), (-176, 70), (-140, 14)
        pts = [p0, lerp2(p0, p1, min(1, q * 2))] if q < 0.5 else [p0, p1, lerp2(p1, p2, (q - 0.5) * 2)]
        line(ctx, pts, 9, hexc('#d1342f'), a)
    # "(finally)" revealed left to right
    w = clamp((t - WRITE) / 1.0)
    if w > 0:
        ctx.save(); ctx.rectangle(-300, 80, 600 * w + 10, 140); ctx.clip()
        ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(54)
        ctx.move_to(-250, 160); ctx.rotate(-0.05); setc(ctx, hexc('#d1342f'), a); ctx.show_text("(finally!)")
        ctx.restore()
    # pen
    if TICK - 0.4 < t < WRITE + 1.4:
        pa = sstep(TICK - 0.4, TICK - 0.1, t) * (1 - sstep(WRITE + 1.1, WRITE + 1.4, t))
        if t < WRITE: px, py = (lerp(-194, -140, clamp((t - TICK) / 0.45)), lerp(50, 14, clamp((t - TICK - 0.22) / 0.23))) if t > TICK else (-194, 50)
        else: px, py = -250 + 300 * w, 150 + 6 * math.sin(t * 30)
        ctx.save(); ctx.translate(px, py); ctx.rotate(0.95)
        rrect(ctx, -5, -95, 14, 95, 5, hexc('#2a2a3a'), pa); ctx.new_path(); ctx.move_to(-5, 0); ctx.line_to(9, 0); ctx.line_to(2, 14); ctx.close_path(); setc(ctx, hexc('#d1342f'), pa); ctx.fill()
        ctx.restore()
        # her hand holding the pen
        circle(ctx, px + 80, py - 58, 16, hexc('#15171e'), pa)
    ctx.restore()

# ------------------------------------------------------------------ camera + frame
CAM = [(0, 1.22, 540, 1110), (BELL, 1.27, 580, 1130), (SPLIT, 1.25, 620, 1125)]
CAMR = [(HALL, 1.15, 500, 1120), (17.0, 1.2, 520, 1140), (GIVE, 1.35, 580, 1180), (BACK, 1.35, 580, 1180), (BACK + 0.6, 1.4, 570, 1195), (THESIS, 1.4, 570, 1195), (THESIS + 1.5, 1.28, 560, 1120), (30, 1.28, 560, 1120)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.03, 0.03, 0.06); ctx.paint()
    if t < SPLIT:
        z, cx, cy = cam(CAM, t)
        ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
        scene_1966(ctx, t)
        ctx.restore()
        # sepia memory tint
        rect(ctx, 0, 0, FW, FH, hexc('#c8a060'), 0.12)
    elif t < HALL:
        scene_split(ctx, t)
    else:
        z, cx, cy = cam(CAMR, t)
        ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
        scene_reunion(ctx, t, cache)
        ctx.restore()
        card(ctx, t)
    # scene transitions: quick dip
    for tt in (SPLIT, HALL):
        d = abs(t - tt)
        if d < 0.3: rect(ctx, 0, 0, FW, FH, hexc('#fff6e0') if tt == SPLIT else hexc('#05060c'), (1 - d / 0.3) * 0.9)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.94); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.8); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # captions (top band only)
    captions(ctx, t, "HE WROTE HER ONE NOTE...", "...AND NEVER GAVE IT TO HER.", 0.0, 1.0, 6.7)
    captions(ctx, t, "LIFE TOOK THEM DIFFERENT WAYS.", "HE NEVER THREW THE NOTE AWAY.", 7.4, 9.6, 12.6)
    a = sstep(12.9, 13.3, t) * (1 - sstep(14.6, 15.0, t))
    atext(ctx, "BY 2021, BOTH WERE ALONE.", FW / 2, 380, 66, hexc('#ff8a7a'), a)
    captions(ctx, t, "2026. THE 60-YEAR REUNION.", "THIS TIME HE BROUGHT IT.", 15.3, 16.3, 18.5)
    captions(ctx, t, "SIXTY YEARS LATE, HE ASKED.", "SHE ANSWERED IN INK.", 18.9, 20.2, 22.3)
    captions(ctx, t, "SHE CHECKED YES...", "...AND ADDED ONE WORD.", 22.7, 23.4, 24.7)
    if t > THESIS:
        thesis(ctx, t, THESIS, "HIS NOTE WAITED 60 YEARS.", "YOURS DOESN'T", "HAVE TO.", "Tag the one you still need to tell.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
