from kit import *

# HAVE A GOOD DAY, LOVE – every morning before her shift she left him the same message on an old
# answering machine. 46 years of the same red light. After she is gone the tape goes silent, but he
# still presses the button every morning. His granddaughter rescues the tape and sews the voice into a
# knitted heart. Christmas morning he presses it – and for a moment she is home again.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'vh', 15.0)

FL = 1350
TABLE = (400, 545, 1250)      # machine table x0, x1, top
MX = 472                      # machine centre x
SEAT_Y = 1290
CHAIR_X = 805
WIFE_C = hexc('#4fb39a'); WIFE_H = hexc('#3a2418')
HUS_C = hexc('#4f7cac'); HUS_OLD = hexc('#5b6f8a')
GD_C = hexc('#e0a23a'); GD_H = hexc('#5a3020')
RED = hexc('#e23b3b'); GOLD = hexc('#ffd27a')
MSG = "Have a good day, love."

S_B = 2.6        # he plays it, decades pass
ERAS = [(2.6, '1978', 0.0), (3.75, '1991', 0.2), (4.9, '2009', 0.6), (6.05, '2024', 0.95)]
S_C = 7.2        # 2026, silent
S_D = 13.6       # night desk: she rescues the tape
S_E = 18.6       # Christmas morning
PRESS = 21.2
GHOST = 21.7
TURN = 22.5
HUG = 23.6
THESIS = 25.4
CUTS = [S_B, ERAS[1][0], ERAS[2][0], ERAS[3][0], S_C, S_D, S_E]

SIT = dict(lean=0.0, head=0.0, bl=(1.57, 1.57), fl=(1.45, 1.45), ba=(-0.12, 0.2), fa=(0.6, 0.9))

def fig(x, u, f, coat, hair, ground=FL, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def fit(ctx, s, size, maxw=990):
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    return size if w <= maxw else size * maxw / w

def ftext(ctx, s, y, size, col, a):
    atext(ctx, s, FW / 2, y, fit(ctx, s, size), hexc(col) if isinstance(col, str) else col, a)

# ------------------------------------------------------------------ props
def machine(ctx, t, light=0.0, spin=False, dust=None):
    x, y = MX, TABLE[2]
    rrect(ctx, x - 64, y - 60, 128, 60, 9, hexc('#2b2c33'))
    rect(ctx, x - 64, y - 60, 128, 8, hexc('#3d3f49'))
    # cassette window with two reels
    rrect(ctx, x - 54, y - 46, 62, 34, 5, hexc('#5c4c3c'))
    rect(ctx, x - 50, y - 42, 54, 26, hexc('#efe3c8'))
    for rx in (x - 36, x - 10):
        circle(ctx, rx, y - 29, 9, hexc('#3a2a1a'))
        a0 = t * 7 if spin else 0.6
        for k in range(3):
            ang = a0 + k * 2.094
            line(ctx, [(rx, y - 29), (rx + 7 * math.cos(ang), y - 29 + 7 * math.sin(ang))], 2, hexc('#efe3c8'))
    # red message light + play button
    circle(ctx, x + 32, y - 40, 7, mixc(hexc('#4a2a2a'), RED, light))
    if light > 0.05: glow(ctx, x + 32, y - 40, 34, hexc('#ff5a4a'), 0.55 * light)
    rrect(ctx, x + 18, y - 26, 32, 15, 4, hexc('#c9c2b4'))
    star(ctx, x + 34, y - 18.5, 0, RED)
    ctx.new_path(); ctx.move_to(x + 30, y - 23); ctx.line_to(x + 40, y - 18.5); ctx.line_to(x + 30, y - 14); ctx.close_path(); setc(ctx, hexc('#3a3a3a')); ctx.fill()
    if dust is not None and 0 <= dust < 1.2:
        for k in range(6):
            ph = dust + k * 0.05
            circle(ctx, x + 20 + k * 6 + ph * 20, y - 30 - ph * 40, 3 + ph * 5, hexc('#b8b8b8'), 0.35 * max(0, 1 - ph))

def msg_ribbon(ctx, A, B, p, lift, a=1.0, size=36, col=GOLD):
    """her words fly out as a golden ribbon of letters and settle into one readable line centred on B"""
    if p <= 0 or a <= 0: return
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    total = ctx.text_extents(MSG)[4]
    n = len(MSG); x0 = B[0] - total / 2
    if p > 0.75: rrect(ctx, x0 - 16, B[1] - size * 1.05, total + 32, size * 1.45, size * 0.5, hexc('#2a1a08'), 0.45 * a * sstep(0.75, 1.0, p))
    for i, ch in enumerate(MSG):
        adv = ctx.text_extents(MSG[:i])[4] if i else 0.0
        tgt = (x0 + adv, B[1])
        s_ = clamp(p * 1.7 - i / n * 0.7)
        if s_ <= 0: continue
        x, y = bez(A, tgt, eout(s_), lift)
        if s_ < 1: glow(ctx, x + size * 0.2, y - size * 0.3, size * 0.8, col, 0.25 * a)
        ctx.move_to(x, y); ctx.text_path(ch); setc(ctx, hexc('#3a2200'), 0.6 * a); ctx.set_line_width(3); ctx.stroke_preserve()
        setc(ctx, col, a); ctx.fill()

def knit_heart(ctx, x, y, s, a=1.0, pulse=0.0):
    s = s * (1 + 0.12 * pulse)
    heart(ctx, x, y, s, hexc('#c8283a'), a)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(5):
        yy = -0.6 + k * 0.22
        ctx.new_path(); ctx.move_to(-0.55 + abs(yy + 0.2) * 0.3, yy); ctx.line_to(0.55 - abs(yy + 0.2) * 0.3, yy)
        ctx.set_dash([0.08, 0.06]); ctx.set_line_width(0.045); setc(ctx, hexc('#ff6b7a'), 0.8 * a); ctx.stroke()
    ctx.set_dash([])
    ctx.restore()
    if pulse > 0: glow(ctx, x, y - s * 0.2, s * 2.6, hexc('#ffb0b8'), 0.5 * pulse * a)

def cardigan(ctx, a=1.0):
    # folded teal cardigan over the arm of her chair
    rrect(ctx, CHAIR_X - 52, SEAT_Y - 22, 70, 26, 8, WIFE_C, a)
    rect(ctx, CHAIR_X - 48, SEAT_Y - 12, 62, 4, mixc(WIFE_C, hexc('#000000'), 0.25), a)
    for k in range(3): circle(ctx, CHAIR_X - 40 + k * 20, SEAT_Y - 17, 2.5, hexc('#f3e6c8'), a)

def armchair(ctx, col='#8a4a3a'):
    c = hexc(col); d = mixc(c, hexc('#000000'), 0.25)
    rrect(ctx, CHAIR_X + 20, SEAT_Y - 150, 44, 170, 16, d)            # back (chair faces left)
    rrect(ctx, CHAIR_X - 60, SEAT_Y - 4, 124, 40, 12, c)               # seat
    rrect(ctx, CHAIR_X - 70, SEAT_Y - 40, 26, 80, 10, d)               # front arm
    for dx in (-56, 52): rect(ctx, CHAIR_X + dx, SEAT_Y + 36, 8, FL - SEAT_Y - 36, hexc('#4a2e1e'))

def machine_table(ctx, cloth='#d8c8a8'):
    x0, x1, top = TABLE
    rect(ctx, x0, top, x1 - x0, 12, hexc('#8a5a32'))
    rect(ctx, x0 + 6, top + 12, x1 - x0 - 12, 20, hexc(cloth), 0.7)
    for x in (x0 + 10, x1 - 20): rect(ctx, x, top + 12, 10, FL - top - 12, hexc('#6a4226'))

def wall_photo(ctx, mode):
    x, y = CHAIR_X, 1000
    rect(ctx, x - 50, y - 44, 100, 84, hexc('#c9a46a')); rect(ctx, x - 43, y - 37, 86, 70, hexc('#f4ead2') if mode != 'grey' else hexc('#cfcac0'))
    circle(ctx, x - 14, y - 12, 9, HEAD); circle(ctx, x + 16, y - 12, 9, HEAD)
    rect(ctx, x - 20, y - 2, 12, 26, HUS_C); rect(ctx, x + 10, y - 2, 12, 26, WIFE_C)
    if mode in ('grey', 'xmas'):   # a black ribbon on the corner after she is gone
        line(ctx, [(x + 30, y - 44), (x + 50, y - 24)], 6, hexc('#151515'))

def kitchen(ctx, t, mode, warm=0.0):
    """mode: dawn (1978 early), past (warm morning), grey (2026), xmas (Christmas morning)"""
    wall = {'dawn': ('#6b6f9a', '#a08aa0'), 'past': ('#f3d9a4', '#f7e7c4'), 'grey': ('#767b8a', '#8a8d98'), 'xmas': ('#8e8a94', '#a39c9a')}[mode]
    c0, c1 = hexc(wall[0]), hexc(wall[1])
    if mode == 'xmas': c0 = mixc(c0, hexc('#f4d4a0'), warm); c1 = mixc(c1, hexc('#f8e4bc'), warm)
    vgrad(ctx, 600, FL, c0, c1, -200, 1300)
    # window
    x0, y0, w, h = 520, 915, 170, 135
    frame_c = hexc('#efe6d4') if mode in ('past', 'xmas') else hexc('#b9bcc6')
    rect(ctx, x0 - 12, y0 - 12, w + 24, h + 24, frame_c)
    if mode == 'dawn':
        vgrad(ctx, y0, y0 + h, hexc('#2a2e66'), hexc('#ff9f8a'), x0, x0 + w); circle(ctx, x0 + 120, y0 + h - 6, 20, hexc('#ffd27a'), 0.8)
    elif mode == 'past':
        vgrad(ctx, y0, y0 + h, hexc('#8fd0f0'), hexc('#fff1c8'), x0, x0 + w); circle(ctx, x0 + 120, y0 + 50, 22, hexc('#fff3b0'))
    elif mode == 'grey':
        vgrad(ctx, y0, y0 + h, hexc('#9aa0ae'), hexc('#c2c5cc'), x0, x0 + w)
        for i in range(14): line(ctx, [(x0 + (i * 37) % w, y0 + (i * 53 + t * 180) % h), (x0 + (i * 37) % w - 6, y0 + (i * 53 + t * 180) % h + 16)], 2, hexc('#e8ecf2'), 0.5)
    else:
        vgrad(ctx, y0, y0 + h, hexc('#a8c8e8'), hexc('#f4f0f0'), x0, x0 + w)
        for i in range(18):
            yy = y0 + (i * 41 + t * 40) % h; xx = x0 + (i * 29) % w + 6 * math.sin(t + i)
            circle(ctx, xx, yy, 3, hexc('#ffffff'), 0.9)
        # fairy lights along the window frame
        for i in range(9):
            col = ('#ff6b6b', '#ffd27a', '#7ad0ff', '#8aff9a')[i % 4]
            xx = x0 - 8 + i * (w + 16) / 8; yy = y0 - 12 + 10 * math.sin(i * 0.9)
            circle(ctx, xx, yy, 5, hexc(col)); glow(ctx, xx, yy, 18, hexc(col), 0.35 + 0.25 * math.sin(t * 4 + i))
    rect(ctx, x0 + w / 2 - 5, y0, 10, h, frame_c)
    # wall clock
    cx, cy = 400, 960
    circle(ctx, cx, cy, 30, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, 30, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    hh, mm = {'dawn': (5, 10), 'past': (7, 30), 'grey': (7, 30), 'xmas': (8, 0)}[mode]
    am = mm / 60 * 6.283; ah = (hh % 12 + mm / 60) / 12 * 6.283
    line(ctx, [(cx, cy), (cx + 22 * math.sin(am), cy - 22 * math.cos(am))], 3, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 14 * math.sin(ah), cy - 14 * math.cos(ah))], 5, hexc('#222222'))
    # door on the left
    rect(ctx, 228, 1040, 130, FL - 1040, hexc('#3a2a1a'))
    rect(ctx, 236, 1048, 114, FL - 1048, hexc('#6a4a2e')); circle(ctx, 338, 1210, 6, hexc('#d9a441'))
    # floor
    rect(ctx, -200, FL - 6, 1500, 8, hexc('#5a3a22'))
    fc = ('#b07a46', '#7a5030') if mode in ('past', 'dawn') else (('#6e5a4a', '#3e3229') if mode == 'grey' else ('#9a7048', '#5e4028'))
    vgrad(ctx, FL, 2100, hexc(fc[0]), hexc(fc[1]), -200, 1300)
    for i in range(12): rect(ctx, -200 + i * 130, FL, 3, 800, hexc('#000000'), 0.1)
    wall_photo(ctx, mode)
    armchair(ctx, '#8a4a3a' if mode in ('past', 'dawn') else ('#6a4a44' if mode == 'grey' else '#8a4a3a'))
    machine_table(ctx)

def door_open(ctx, o, light='#ffd9a0'):
    if o <= 0: return
    rect(ctx, 236, 1048, 114, FL - 1048, hexc(light), 0.85 * o)
    dw = 114 * (1 - 0.8 * o)
    rect(ctx, 236, 1048, dw, FL - 1048, hexc('#6a4a2e'))

# ------------------------------------------------------------------ A: 1978, before her shift
def scene_a(ctx, t, cache):
    kitchen(ctx, t, 'dawn')
    warmglow(ctx, 520, 1100, 520, 0.08)
    press = sstep(0.35, 0.6, t) * (1 - sstep(2.0, 2.3, t))
    rec = 1.0 if 0.6 < t < 2.2 and int(t * 4) % 2 == 0 else 0.0
    machine(ctx, t, light=rec, spin=0.6 < t < 2.2)
    if 0.6 < t < 2.2: text_center(ctx, "REC", MX + 32, TABLE[2] - 52, 14, RED, shadow=False)
    w = fig(585, 52, -1, WIFE_C, ('pony', WIFE_H), skirt=True, skirt_len=0.2, mouth='o' if 0.6 < t < 2.2 and int(t * 7) % 2 else 'smile', brow='up')
    w['pose'] = dict(STAND, lean=0.14, head=0.12)
    w['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']), (MX + 20, TABLE[2] - 64), press))
    w['back'] = lambda ctx, sk: rrect(ctx, sk['sh'][0] + 4, sk['sh'][1] + 10, 30, 40, 8, hexc('#7a4a2a'))   # work bag
    ws = draw_figure(ctx, alive(w, t, 1))
    # nurse badge
    sh, hp = ws['sh'], ws['hip']; bx, by = lerp(sh[0], hp[0], 0.4) - 8, lerp(sh[1], hp[1], 0.4)
    rect(ctx, bx - 7, by, 14, 18, hexc('#ffffff'))
    if 0.6 < t < 2.5:
        cache['bub'] = (ws['head'], [MSG], sstep(0.6, 0.8, t) * (1 - sstep(2.3, 2.5, t)), False)

# ------------------------------------------------------------------ B: he plays it – decades pass
def era_of(t):
    e = ERAS[0]
    for er in ERAS:
        if t >= er[0]: e = er
    return e

def scene_b(ctx, t, cache):
    kitchen(ctx, t, 'past')
    warmglow(ctx, 520, 1100, 560, 0.12)
    t0, yr, age = era_of(t)
    k = t - t0
    press = sstep(0.05, 0.25, k) * (1 - sstep(0.55, 0.75, k))
    light = 1.0 if k < 0.2 else 0.0
    machine(ctx, t, light=light if int(t * 5) % 2 == 0 or k > 0.2 else 0.0, spin=k > 0.25)
    hair = mixc(hexc('#2a1a10'), GREY, age)
    h = fig(590, 56, -1, mixc(HUS_C, HUS_OLD, age), ('short', hair), mouth='smile', brow='up', glasses=age > 0.5)
    h['pose'] = dict(STAND, lean=0.12 + 0.06 * age, head=0.05 + 0.05 * age)
    h['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.45 * sk['u'], sk['sh'][1] + 0.95 * sk['u']), (MX + 34, TABLE[2] - 30), press))
    h['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    hs = draw_figure(ctx, alive(h, t, 2))
    mx, my = hs['hand_b']      # coffee mug in the other hand
    rrect(ctx, mx - 12, my - 22, 24, 26, 5, hexc('#ffffff')); ctx.new_path(); ctx.arc(mx + 14, my - 10, 7, -1.4, 1.4); ctx.set_line_width(4); setc(ctx, hexc('#ffffff')); ctx.stroke()
    for j in range(2):
        ph = (t * 0.7 + j * 0.5) % 1
        circle(ctx, mx - 4 + j * 8, my - 30 - ph * 40, 4 + ph * 4, hexc('#ffffff'), 0.35 * (1 - ph))
    p = clamp((k - 0.12) / 0.55)
    msg_ribbon(ctx, (MX, TABLE[2] - 60), (575, 1000), p, 60)
    if k > 0.5: hs_ = hs; heart(ctx, hs['head'][0] + 30, hs['head'][1] - 60 - (k - 0.5) * 30, 12, hexc('#ff6b8b'), clamp(1 - (k - 0.5)))
    cache['year'] = yr

# ------------------------------------------------------------------ C: 2026 – the tape is silent
def scene_c(ctx, t, cache):
    kitchen(ctx, t, 'grey')
    k = t - S_C
    cardigan(ctx)
    presses = [(0.7, 1.0), (2.0, 2.3)]
    press = 0.0
    for a0, a1 in presses: press = max(press, sstep(a0, a0 + 0.2, k) * (1 - sstep(a1, a1 + 0.25, k)))
    flick = 0.5 if 0.92 < k < 1.0 else 0.0
    machine(ctx, t, light=flick, dust=(k - 0.9) if k > 0.9 else None)
    h = fig(600, 56, -1, HUS_OLD, ('short', GREY), mouth='flat', brow='sad', glasses=True)
    droop = sstep(2.6, 3.4, k)
    h['pose'] = dict(STAND, lean=0.2 + 0.05 * droop, head=0.12 + 0.2 * droop)
    h['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.35 * sk['u'], sk['sh'][1] + 1.05 * sk['u']), (MX + 34, TABLE[2] - 30), press))
    h['ba_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
    hs = draw_figure(ctx, alive(h, t, 2))
    hb = hs['hand_b']; line(ctx, [hb, (hb[0] + 14, FL)], 6, hexc('#5a3e28'))    # cane
    # granddaughter at the door
    o = sstep(3.4, 3.9, k)
    door_open(ctx, o, '#c9ccd6')
    if k > 3.6:
        g = fig(300, 48, 1, GD_C, ('pony', GD_H), mouth='flat', brow='sad', alpha=sstep(3.6, 4.0, k))
        g['pose'] = dict(STAND, lean=0.04)
        if k > 4.6: g['fa_t'] = (lambda sk: (sk['head'][0] + 0.3 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
        gs = draw_figure(ctx, alive(g, t, 4))
        if k > 5.0: tear_drops(ctx, gs, k - 5.0, rate=1.0)
    if 3.0 < k < 5.6:
        cache['bub'] = (hs['head'], ["Just once more,", "love..."], sstep(3.0, 3.2, k) * (1 - sstep(5.4, 5.6, k)), True)

# ------------------------------------------------------------------ D: night – she sews the voice into a heart
def scene_d(ctx, t, cache):
    k = t - S_D
    vgrad(ctx, 600, FL, hexc('#1c2040'), hexc('#2a2f55'), -200, 1300)
    # window with night + stars
    rect(ctx, 600, 900, 190, 150, hexc('#3a3f66')); vgrad(ctx, 908, 1042, hexc('#070a1c'), hexc('#1a2350'), 608, 782)
    for i in range(12): circle(ctx, 620 + (i * 53) % 150, 918 + (i * 37) % 110, 2, hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 3 + i))
    circle(ctx, 740, 945, 16, hexc('#f6f0d0'))
    # calendar
    rect(ctx, 440, 930, 80, 90, hexc('#f4f1ea')); rect(ctx, 440, 930, 80, 22, RED)
    text_center(ctx, "DEC", 480, 948, 16, hexc('#ffffff'), shadow=False); text_center(ctx, "24", 480, 1002, 40, hexc('#222222'), shadow=False)
    rect(ctx, -200, FL - 6, 1500, 8, hexc('#2a1a10')); vgrad(ctx, FL, 2100, hexc('#3a2c2a'), hexc('#1e1614'), -200, 1300)
    # desk
    top = 1240
    # girl sits on a chair facing right
    rect(ctx, 270, SEAT_Y + 8, 68, 12, hexc('#5a3a2a')); rect(ctx, 272, SEAT_Y + 20, 8, FL - SEAT_Y - 20, hexc('#5a3a2a')); rect(ctx, 326, SEAT_Y + 20, 8, FL - SEAT_Y - 20, hexc('#5a3a2a'))
    rect(ctx, 266, SEAT_Y - 92, 10, FL - SEAT_Y + 92, hexc('#5a3a2a'))
    g = fig(0, 48, 1, GD_C, ('pony', GD_H), hip=(306, SEAT_Y), mouth='flat', brow='up')
    sew = math.sin(k * 6)
    g['pose'] = dict(SIT, lean=0.18, head=0.22)
    g['fa_t'] = (lambda sk: (452 + 10 * sew, top - 44 - 14 * max(0, sew)))
    g['ba_t'] = (lambda sk: (436, top - 30))
    if k > 3.4: g['mouth'] = 'smile'
    gs = draw_figure(ctx, alive(g, t, 4))
    rect(ctx, 380, top, 500, 14, hexc('#7a4a2a'))
    for x in (392, 856): rect(ctx, x, top + 14, 12, FL - top - 14, hexc('#5a3420'))
    # lamp
    line(ctx, [(850, top), (850, 1120), (800, 1090)], 6, hexc('#2a2a2a'))
    ctx.new_path(); ctx.move_to(770, 1100); ctx.line_to(830, 1080); ctx.line_to(812, 1060); ctx.line_to(778, 1072); ctx.close_path(); setc(ctx, hexc('#c94a3a')); ctx.fill()
    warmglow(ctx, 600, top - 40, 380, 0.22)
    # cassette
    rrect(ctx, 520, top - 30, 70, 30, 4, hexc('#2b2c33')); rect(ctx, 530, top - 24, 50, 14, hexc('#efe3c8'))
    circle(ctx, 543, top - 17, 5, hexc('#3a2a1a')); circle(ctx, 567, top - 17, 5, hexc('#3a2a1a'))
    text_center(ctx, "1978", 555, top - 2, 10, hexc('#ffffff'), shadow=False)
    # laptop with waveform
    rrect(ctx, 650, top - 104, 150, 96, 6, hexc('#3a3d48')); rect(ctx, 660, top - 96, 130, 80, hexc('#0e1430'))
    ctx.new_path(); ctx.move_to(630, top - 4); ctx.line_to(820, top - 4); ctx.line_to(808, top - 12); ctx.line_to(642, top - 12); ctx.close_path(); setc(ctx, hexc('#5a5e6a')); ctx.fill()
    prog = sstep(0.6, 3.0, k)
    for i in range(30):
        if i / 30 > prog: break
        amp = (0.3 + 0.7 * abs(math.sin(i * 1.7) * math.sin(i * 0.5))) * 30
        line(ctx, [(664 + i * 4.2, top - 56 - amp / 2), (664 + i * 4.2, top - 56 + amp / 2)], 2.5, GOLD)
    glow(ctx, 725, top - 56, 90, hexc('#9fd3ff'), 0.2)
    # golden thread: cassette -> laptop -> heart
    if 0.4 < k < 3.2: wisp(ctx, (555, top - 30), (700, top - 100), clamp((k - 0.4) / 1.2), sc=0.8)
    if 1.8 < k < 4.0: wisp(ctx, (700, top - 100), (452, top - 50), clamp((k - 1.8) / 1.4), sc=0.9)
    # the knitted heart in her hands
    knit_heart(ctx, 456, top - 40, 34, pulse=sstep(3.2, 3.5, k) * (1 - sstep(3.9, 4.4, k)))
    nx, ny = gs['hand_f']
    line(ctx, [(nx, ny), (nx + 6, ny - 26)], 2, hexc('#d8d8d8'))   # needle
    if 3.2 < k < 4.6: burst(ctx, 456, top - 50, (k - 3.2) / 1.2, sc=1.2)

# ------------------------------------------------------------------ E: Christmas morning
def scene_e(ctx, t, cache):
    warm = sstep(PRESS, PRESS + 1.5, t)
    kitchen(ctx, t, 'xmas', warm)
    # small tree by the door
    tx, ty = 290, 1240
    for j, (wd, yy) in enumerate([(70, 0), (56, -40), (40, -76)]):
        ctx.new_path(); ctx.move_to(tx - wd, FL - 10 + yy - 60); ctx.line_to(tx, FL - 10 + yy - 130); ctx.line_to(tx + wd, FL - 10 + yy - 60); ctx.close_path(); setc(ctx, hexc('#2e7d4f')); ctx.fill()
    star(ctx, tx, FL - 218, 14, GOLD)
    for j in range(7): circle(ctx, tx - 40 + (j * 23) % 80, FL - 90 - (j * 31) % 100, 5, hexc(('#ff6b6b', '#ffd27a', '#7ad0ff')[j % 3]))
    rect(ctx, tx - 8, FL - 70, 16, 64, hexc('#6a4226'))
    cardigan(ctx)
    machine(ctx, t, light=0.0)
    # her glowing silhouette in her chair
    ga = sstep(GHOST, GHOST + 1.0, t)
    if ga > 0:
        warmglow(ctx, CHAIR_X, SEAT_Y - 80, 260, 0.35 * ga, (1.0, 0.8, 0.45))
        wv = sstep(TURN + 0.3, TURN + 0.8, t)
        w = fig(0, 52, -1, mixc(WIFE_C, GOLD, 0.35), ('bun', mixc(GREY, GOLD, 0.3)), hip=(CHAIR_X + 6, SEAT_Y - 6), skirt=True, skirt_len=0.25,
                mouth='smile', brow='up', glasses=True, alpha=0.62 * ga, headc=mixc(HEAD, GOLD, 0.35))
        w['pose'] = dict(SIT, head=-0.05)
        w['fa_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.9 * sk['u']), (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] - 0.5 * sk['u'] + 0.15 * sk['u'] * math.sin(t * 6)), wv))
        draw_figure(ctx, alive(w, t, 5))
        for j in range(8):
            ph = (t * 0.3 + j / 8) % 1
            star(ctx, CHAIR_X - 70 + (j * 37) % 140, SEAT_Y - 20 - ph * 220, 6 * (1 - ph), hexc('#fff3c4'), ga * (1 - ph))
    # grandpa
    turned = t > TURN
    h = fig(615, 56, 1 if turned else -1, HUS_OLD, ('short', GREY), mouth='flat', brow='up', glasses=True)
    h['pose'] = dict(STAND, lean=0.16, head=0.08)
    if t > PRESS + 0.2: h['mouth'] = 'o'
    if turned: h['mouth'] = 'smile' if t > TURN + 0.9 else 'o'; h['pose'] = dict(STAND, lean=0.1, head=-0.05)
    give = sstep(S_E + 0.6, S_E + 1.4, t)
    take = t > S_E + 1.6
    # granddaughter
    hugk = sstep(HUG, HUG + 0.8, t)
    gx = lerp(470, 545, hugk)
    g = fig(gx, 48, 1, GD_C, ('pony', GD_H), mouth='smile', brow='up')
    g['pose'] = dict(STAND, lean=0.06 + 0.12 * hugk)
    if not take:
        g['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] + 0.9 * sk['u']), (sk['sh'][0] + 1.2 * sk['u'], sk['sh'][1] + 0.3 * sk['u']), give))
    elif t < HUG:
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.8 * sk['u']))
    # his hand: takes the heart, then holds it to his chest
    hold = sstep(S_E + 1.6, S_E + 2.0, t)
    def his_hand(sk):
        base = (sk['sh'][0] + sk['f'] * 0.35 * sk['u'], sk['sh'][1] + 1.05 * sk['u'])
        if not take: return lerp2(base, (gx + 80, 1175), give * 0.9)
        chest = (sk['sh'][0] + sk['f'] * 0.62 * sk['u'], sk['sh'][1] + 0.38 * sk['u'])
        return lerp2((gx + 80, 1175), chest, hold)
    h['fa_t'] = his_hand
    hs = draw_figure(ctx, alive(h, t, 2))
    if hugk > 0:
        g['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.8 * sk['u']), (hs['sh'][0] - 6, hs['sh'][1] + 14), hugk))
        g['ba_t'] = (lambda sk: lerp2((sk['sh'][0] - 0.2 * sk['u'], sk['sh'][1] + 1.1 * sk['u']), (hs['hip'][0] - 4, hs['hip'][1] - 20), hugk))
    gs = draw_figure(ctx, alive(g, t, 4))
    # the heart
    pulse = sstep(PRESS, PRESS + 0.15, t) * (1 - sstep(PRESS + 0.5, PRESS + 1.2, t))
    if take: hx, hy = hs['hand_f']
    else: hx, hy = gs['hand_f']
    knit_heart(ctx, hx, hy + 6, 26, pulse=pulse)
    if t > PRESS: burst(ctx, hx, hy, (t - PRESS) / 1.0, sc=1.4)
    # her words fly out of the heart, over to her chair
    p = clamp((t - PRESS - 0.1) / 1.2)
    fade = 1 - sstep(TURN + 0.5, TURN + 0.8, t)
    msg_ribbon(ctx, (hx, hy), (720, 1000), p, 160, a=fade)
    if t > PRESS + 1.2 and turned: tear_drops(ctx, hs, t - PRESS - 1.2, rate=1.2)
    if t > HUG + 0.6:
        for j in range(7):
            ph = ((t - HUG) * 0.35 + j / 7) % 1
            heart(ctx, 640 + 120 * math.sin(j * 2.3) * 0.6, 1100 - ph * 240, 14, hexc('#ff6b8b'), (1 - ph) * sstep(HUG + 0.6, HUG + 1.2, t))
    if S_E + 0.9 < t < PRESS - 0.2:
        cache['bub'] = (gs['head'], ["Press it, Grandpa."], sstep(S_E + 0.9, S_E + 1.1, t) * (1 - sstep(PRESS - 0.4, PRESS - 0.2, t)), False)
    if TURN + 0.8 < t < THESIS:
        cache['bub2'] = (hs['head'], ["Good morning,", "love."], sstep(TURN + 0.8, TURN + 1.0, t) * (1 - sstep(THESIS - 0.3, THESIS, t)), False)

# ------------------------------------------------------------------ camera + frame
CAM = [(0, 1.8, 540, 1130), (S_B - 0.01, 1.86, 545, 1132), (S_B, 1.8, 545, 1130), (S_C - 0.01, 1.86, 550, 1132),
       (S_C, 1.65, 560, 1125), (S_D - 0.01, 1.72, 565, 1128), (S_D, 1.7, 535, 1150), (S_E - 0.01, 1.78, 540, 1152),
       (S_E, 1.62, 600, 1125), (PRESS, 1.66, 605, 1127), (TURN + 1.0, 1.62, 620, 1125), (30, 1.66, 620, 1127)]

def cam(t):
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / max(1e-3, t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1080)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1080); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < S_B: scene_a(ctx, t, cache)
    elif t < S_C: scene_b(ctx, t, cache)
    elif t < S_D: scene_c(ctx, t, cache)
    elif t < S_E: scene_d(ctx, t, cache)
    else: scene_e(ctx, t, cache)
    ctx.restore()
    for key in ('bub', 'bub2'):
        if key in cache:
            tip, lines, a, th = cache.pop(key)
            if a > 0:
                X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=40, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 680); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.78, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 680); ctx.set_source(gr); ctx.fill()
    def cap(q1, q2, t1, t2, tend, col2='#ffd27a'):
        a1 = sstep(t1, t1 + 0.35, t) * (1 - sstep(tend, tend + 0.3, t)); a2 = sstep(t2, t2 + 0.4, t) * (1 - sstep(tend, tend + 0.3, t))
        if q1: ftext(ctx, q1, 330, 64, '#ffffff', a1)
        if q2: ftext(ctx, q2, 420, 64, col2, a2)
    if t < S_B:
        ftext(ctx, "EVERY MORNING BEFORE HER SHIFT...", 330, 64, '#ffffff', 1 - sstep(S_B - 0.35, S_B - 0.05, t))
        cap(None, "...SHE LEFT HIM ONE MESSAGE.", 0, 1.0, S_B - 0.35)
        label(ctx, "1978", FW / 2, 545, 44, '#ffe9b0', 1 - sstep(S_B - 0.35, S_B - 0.05, t))
    elif t < S_C:
        cap("SAME WORDS. SAME RED LIGHT.", "FOR 46 YEARS.", S_B + 0.05, S_B + 1.2, S_C - 0.3)
        label(ctx, cache.get('year', '1978'), FW / 2, 545, 44, '#ffe9b0', 1 - sstep(S_C - 0.3, S_C - 0.05, t))
    elif t < S_D:
        cap("2026. THE TAPE WENT SILENT.", "HE STILL PRESSED IT EVERY MORNING.", S_C + 0.1, S_C + 1.6, S_D - 0.3, '#ff8a7a')
        label(ctx, "2026", FW / 2, 545, 44, '#ffe9b0', sstep(S_C, S_C + 0.3, t) * (1 - sstep(S_D - 0.35, S_D - 0.05, t)))
    elif t < S_E:
        cap("HIS GRANDDAUGHTER SAVED THE TAPE...", "...AND SEWED HER VOICE INTO A HEART.", S_D + 0.1, S_D + 1.8, S_E - 0.3)
    elif t < THESIS - 0.2:
        cap("CHRISTMAS MORNING. HE PRESSED IT...", "...AND SHE WAS HOME AGAIN.", S_E + 0.1, PRESS + 0.5, THESIS - 0.5)
    else:
        thesis(ctx, t, THESIS, "ONE DAY, A VOICE IS ALL YOU HAVE.", "SAVE IT", "WHILE YOU CAN.", "Call someone today, just to hear their voice.")
    for c in CUTS:
        d = abs(t - c)
        if d < 0.12: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.12))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

W, H = FW, FH
SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
