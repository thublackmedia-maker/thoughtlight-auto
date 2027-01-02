from kit import *

# SHE MET HIM HALFWAY – 1985: every day at noon a young man runs a hot stacked lunch tin across the market
# street to his wife's tailoring stall, where she always keeps a little stool free for him. The years pass
# (1994/2005/2014/2021), the walk gets slower, the clock later, the tin always steams. 2026, first snow:
# he is late for the first time, barely halfway with his cane. She closes her shop, picks up HIS stool and
# walks out to meet him. In the middle of the street she sets it down; he sits, she wraps her scarf round
# him, the lid comes off and the steam rises. Two trails of footprints meet in the snow.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'hw', 15.0)
GY = 1330                      # street level
U = 50
DOOR_X = 200                   # his front door
SEAT_X = 820                   # his stool at her stall
HER_X = 905                    # her stool at the sewing machine
POST_X = 425                   # the lamp-post clock – the middle of the street
ERAS = [5.3, 7.3, 9.3, 11.3]
YEARS = ['1994', '2005', '2014', '2021']
TIMES = ['12:10', '12:20', '12:30', '12:45']
REACH = [1.0, 0.84, 0.68, 0.52]
SNOW = 13.3
DOOROPEN = 13.6
WORRY = 15.0
STANDUP = 15.6
PICK = 16.5
SHUTTER = 16.8
HERWALK = 17.5
MEET = 21.2
HIM_MEET = 505
HER_MEET = 642
STOOL_DOWN = 21.5
SIT_T = 21.9
SCARF_T = 22.4
LID = 23.0
OFFER = 23.7
THESIS_T = 25.3
HIMC = hexc('#3f6e9e'); HERC = hexc('#c2456b'); SCARFC = hexc('#e9a23b')
WOOD = hexc('#9a6a3c'); WOOD_D = hexc('#6e4826')
SIT = dict(lean=0.02, head=0.0, bl=(1.57, 1.57), fl=(1.45, 1.45), ba=(-0.12, 0.2), fa=(0.6, 0.9))

def fit(ctx, s, y, size, col, a, maxw=980):
    if a <= 0: return
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    w = ctx.text_extents(s)[2]
    atext(ctx, s, FW / 2, y, size * min(1.0, maxw / max(1, w)), col, a)

def era(t):
    if t < ERAS[0]: return -1
    if t >= SNOW: return 9
    for i in range(3, -1, -1):
        if t >= ERAS[i]: return i
    return -1

def snow_amt(t): return sstep(SNOW - 0.05, SNOW + 0.05, t)

# ------------------------------------------------------------------ props
def stool(ctx, x, top_y, h, a=1.0, snow=0.0):
    if a <= 0: return
    for dx in (-19, 19):
        line(ctx, [(x + dx * 0.7, top_y + 4), (x + dx, top_y + h)], 5, WOOD_D, a)
    line(ctx, [(x - 16, top_y + h * 0.62), (x + 16, top_y + h * 0.62)], 3.5, WOOD_D, a)
    ctx.new_path(); ctx.save(); ctx.translate(x, top_y); ctx.scale(30, 8); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, WOOD, a); ctx.fill()
    rect(ctx, x - 30, top_y, 60, 6, WOOD_D, a)
    if snow > 0:
        ctx.new_path(); ctx.save(); ctx.translate(x, top_y - 3); ctx.scale(28, 6); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore(); setc(ctx, hexc('#ffffff'), a * snow); ctx.fill()

def tiffin(ctx, x, y, t, a=1.0, tiers=3, steam=1.0, lid_off=0.0, s=1.0):
    """hanging from the handle at (x, y)"""
    if a <= 0: return
    col = hexc('#c9ced8'); dk = hexc('#8b93a3')
    ctx.new_path(); ctx.arc(x, y + 8 * s, 10 * s, math.pi, 2 * math.pi); ctx.set_line_width(3 * s); setc(ctx, dk, a); ctx.stroke()
    line(ctx, [(x - 10 * s, y + 8 * s), (x - 12 * s, y + 8 * s + tiers * 13 * s)], 2.4 * s, dk, a)
    line(ctx, [(x + 10 * s, y + 8 * s), (x + 12 * s, y + 8 * s + tiers * 13 * s)], 2.4 * s, dk, a)
    for k in range(tiers):
        yy = y + 12 * s + k * 13 * s
        rrect(ctx, x - 13 * s, yy, 26 * s, 12 * s, 3 * s, col, a)
        rect(ctx, x - 13 * s, yy + 9 * s, 26 * s, 2 * s, dk, a * 0.8)
        rect(ctx, x - 9 * s, yy + 2 * s, 4 * s, 7 * s, hexc('#ffffff'), a * 0.5)
    if lid_off <= 0:
        rrect(ctx, x - 14 * s, y + 9 * s, 28 * s, 5 * s, 2 * s, dk, a)
    if steam > 0:
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            sx = x - 6 * s + k * 6 * s + 5 * s * math.sin(t * 3 + k * 2)
            circle(ctx, sx, y + 4 * s - ph * 44 * s, (3 + 4 * ph) * s, hexc('#ffffff'), 0.45 * steam * a * (1 - ph))

def cane(ctx, sk, a=1.0):
    h = sk['hand_b']; f = sk['f']
    line(ctx, [h, (h[0] + f * 8, GY)], 5, hexc('#5a3e28'), a)
    ctx.new_path(); ctx.arc(h[0] - f * 8, h[1], 8, math.pi, 2 * math.pi); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28'), a); ctx.stroke()

def scarf(ctx, sk, col, a=1.0, t=0.0, flutter=0.0):
    sh = sk['sh']; u = sk['u']; f = sk['f']
    line(ctx, [(sh[0] - 0.2 * u, sh[1] + 0.02 * u), (sh[0] + 0.2 * u, sh[1] + 0.04 * u)], 0.2 * u, col, a)
    w = flutter * math.sin(t * 7)
    line(ctx, [(sh[0] - f * 0.05 * u, sh[1] + 0.05 * u), (sh[0] - f * (0.2 + 0.25 * flutter) * u, sh[1] + (0.55 - 0.2 * flutter) * u + w * 6)], 0.14 * u, col, a)

def footprints(ctx, x0, x1, gy, a, seed=0):
    if a <= 0 or abs(x1 - x0) < 20: return
    n = int(abs(x1 - x0) / 26)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        dy = 5 if i % 2 else -3
        ctx.new_path(); ctx.save(); ctx.translate(x, gy + 14 + dy); ctx.scale(8, 3); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#a9b8d4'), 0.75 * a); ctx.fill()

def breath(ctx, sk, t, a=1.0, seed=0.0):
    if a <= 0: return
    ph = (t * 0.7 + seed) % 1.4
    if ph > 1: return
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']
    for k in range(3):
        circle(ctx, hx + f * (hr * 1.2 + ph * 40 + k * 7), hy + hr * 0.3 - ph * 10 - k * 3, 4 + ph * 8, hexc('#ffffff'), 0.35 * a * (1 - ph))

# ------------------------------------------------------------------ set
def sky_and_town(ctx, t):
    s = snow_amt(t)
    top = mixc(hexc('#7fc0ef'), hexc('#5c6a86'), s); bot = mixc(hexc('#ffe2a6'), hexc('#c3cbdc'), s)
    vgrad(ctx, -300, GY, top, bot, -600, 1700)
    if s < 1:
        glow(ctx, 540, 560, 420, hexc('#fff3c4'), 0.55 * (1 - s))
    # back row of market buildings
    rnd = random.Random(3)
    x = -160
    cols = ['#d88f5c', '#e4c27a', '#9dbb8a', '#d9a0a0', '#a7b6d9', '#e0b38c', '#c5a0c9', '#b9cf8e']
    i = 0
    while x < 1240:
        w = rnd.uniform(150, 210); h = rnd.uniform(380, 560)
        c = mixc(hexc(cols[i % len(cols)]), hexc('#8d97ab'), 0.55 * s)
        rect(ctx, x, GY - h, w, h, c)
        rect(ctx, x, GY - h, w, 14, mixc(c, hexc('#000000'), 0.25))
        if s > 0: rrect(ctx, x - 6, GY - h - 12, w + 12, 18, 8, hexc('#f4f7ff'), s)
        for r in range(int((h - 180) / 90)):
            for cc in range(2):
                wx = x + 30 + cc * (w - 90); wy = GY - h + 50 + r * 90
                lit = s > 0.5 and rnd.random() < 0.5
                rect(ctx, wx, wy, 34, 48, hexc('#ffd98a') if lit else mixc(hexc('#4a5a7a'), hexc('#2a3040'), s), 0.9)
                rect(ctx, wx - 4, wy + 48, 42, 5, mixc(c, hexc('#ffffff'), 0.3 + 0.6 * s))
        x += w + rnd.uniform(0, 12); i += 1
    # his house (left)
    hc = mixc(hexc('#e9d6b0'), hexc('#c6cad6'), 0.6 * s)
    rect(ctx, 40, GY - 330, 300, 330, hc)
    ctx.new_path(); ctx.move_to(20, GY - 330); ctx.line_to(190, GY - 430); ctx.line_to(360, GY - 330); ctx.close_path(); setc(ctx, mixc(hexc('#a4452e'), hexc('#8a6a66'), 0.5 * s)); ctx.fill()
    if s > 0:
        ctx.new_path(); ctx.move_to(20, GY - 330); ctx.line_to(190, GY - 432); ctx.line_to(360, GY - 330); ctx.line_to(330, GY - 322); ctx.line_to(190, GY - 408); ctx.line_to(50, GY - 322); ctx.close_path(); setc(ctx, hexc('#ffffff'), s); ctx.fill()
    rect(ctx, 260, GY - 250, 60, 70, hexc('#ffd98a') if s > 0.5 else hexc('#7fa7c9'))
    rect(ctx, 256, GY - 184, 68, 8, hexc('#7a4a2a'))
    for k in range(3): circle(ctx, 272 + k * 18, GY - 192, 10, hexc('#5aa35a') if s < 0.5 else hexc('#e9eef8'))
    o = sstep(DOOROPEN, DOOROPEN + 0.4, t) * (1 - sstep(15.0, 15.5, t)) if t > SNOW else 0.0
    if t < SNOW:
        o = 0.0
        for i, s0 in enumerate([0.0] + ERAS):
            o = max(o, sstep(s0 - 0.05 + (0.0 if i else 0.15), s0 + 0.25, t) * (1 - sstep(s0 + 0.7, s0 + 1.0, t)))
    rect(ctx, DOOR_X - 45, GY - 170, 90, 170, hexc('#ffe2a8') if o > 0 else hexc('#2a2030'))
    rect(ctx, DOOR_X - 45, GY - 170, 90 * (1 - 0.8 * o), 170, hexc('#6e3f2a'))
    circle(ctx, DOOR_X - 45 + 90 * (1 - 0.8 * o) - 14, GY - 85, 5, hexc('#d9a441'))
    rect(ctx, DOOR_X - 55, GY - 178, 110, 10, hexc('#5a3322'))

def stall(ctx, t, shutter):
    s = snow_amt(t)
    x0, x1 = 740, 1100
    rect(ctx, x0, GY - 380, x1 - x0, 380, mixc(hexc('#f0e2c8'), hexc('#cfd4e0'), 0.5 * s))
    # shelf of fabric rolls
    rect(ctx, 860, GY - 300, 200, 10, WOOD_D)
    for k, c in enumerate(['#d1342f', '#2e7d5b', '#3d7cc4', '#e9a23b', '#8e5aa6']):
        rrect(ctx, 872 + k * 36, GY - 352, 28, 52, 8, mixc(hexc(c), hexc('#9aa3b5'), 0.35 * s))
    # sign
    label(ctx, "TAILOR", 868, GY - 418, 40, '#fff3d0', 1.0, bg='#7a2a3a')
    # sewing table + machine
    rect(ctx, 945, GY - 110, 110, 12, WOOD)
    for lx in (953, 1043): rect(ctx, lx, GY - 98, 8, 98, WOOD_D)
    rrect(ctx, 965, GY - 166, 70, 50, 10, hexc('#2a2a30'))
    rrect(ctx, 963, GY - 180, 56, 22, 8, hexc('#2a2a30'))
    rect(ctx, 975, GY - 158, 4, 44, hexc('#c9ced8'))
    circle(ctx, 1029, GY - 150, 12, hexc('#c9a441'))
    # shutter coming down
    if shutter > 0:
        hgt = 380 * shutter
        rect(ctx, x0, GY - 380, x1 - x0, hgt, hexc('#8d96a8'))
        for k in range(int(hgt / 22)): rect(ctx, x0, GY - 380 + k * 22 + 18, x1 - x0, 3, hexc('#6f788c'))
    # awning
    for k in range(8):
        c = '#d1342f' if k % 2 == 0 else '#f6f1d0'
        ctx.new_path(); ctx.move_to(x0 - 20 + k * 42, GY - 390); ctx.line_to(x0 + 22 + k * 42, GY - 390); ctx.line_to(x0 + 28 + k * 44, GY - 335); ctx.line_to(x0 - 16 + k * 44, GY - 335); ctx.close_path(); setc(ctx, mixc(hexc(c), hexc('#aab2c4'), 0.35 * s)); ctx.fill()
    for k in range(8): circle(ctx, x0 + 6 + k * 44, GY - 335, 22, mixc(hexc('#d1342f' if k % 2 == 0 else '#f6f1d0'), hexc('#aab2c4'), 0.35 * s))
    if s > 0: rrect(ctx, x0 - 26, GY - 404, 360, 20, 10, hexc('#ffffff'), s)

def lamppost(ctx, t, tm):
    s = snow_amt(t)
    rect(ctx, POST_X - 7, GY - 350, 14, 350, hexc('#2f3446'))
    rect(ctx, POST_X - 16, GY - 24, 32, 24, hexc('#2f3446'))
    cx, cy = POST_X, GY - 380
    circle(ctx, cx, cy, 40, hexc('#2f3446'))
    circle(ctx, cx, cy, 33, hexc('#f6f1e4'))
    if s > 0: rrect(ctx, cx - 30, cy - 50, 60, 14, 7, hexc('#ffffff'), s)
    hh, mm = tm
    am = mm / 60 * 2 * math.pi; ah = ((hh % 12) + mm / 60) / 12 * 2 * math.pi
    line(ctx, [(cx, cy), (cx + 25 * math.sin(am), cy - 25 * math.cos(am))], 3.2, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 16 * math.sin(ah), cy - 16 * math.cos(ah))], 4.6, hexc('#222222'))
    circle(ctx, cx, cy, 3, hexc('#222222'))

def clock_time(t):
    if t < ERAS[0]: return (12, kf(t, [(0, 0), (5.2, 4)]))
    e = era(t)
    if e < 4:
        base = [10, 20, 30, 45][e]; return (12, base + 2 * (t - ERAS[e]))
    return (12 if t < 16.0 else 13, kf(t, [(SNOW, 55), (16.0, 60), (21.0, 65)]) % 60 if t >= 16.0 else kf(t, [(SNOW, 55), (16.0, 60)]))

def street(ctx, t):
    s = snow_amt(t)
    rect(ctx, -300, GY, 1700, 34, mixc(hexc('#b9a68a'), hexc('#eef2fa'), s))
    vgrad(ctx, GY + 34, 2200, mixc(hexc('#8a8478'), hexc('#dfe5f0'), s), mixc(hexc('#6a655c'), hexc('#c6cfdf'), s), -300, 1400)
    rnd = random.Random(8)
    for i in range(60):   # cobbles
        x = rnd.uniform(-200, 1300); y = rnd.uniform(GY + 60, 1920)
        ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(26 + (y - GY) * 0.03, 8 + (y - GY) * 0.01); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
        setc(ctx, mixc(hexc('#7a746a'), hexc('#cdd5e4'), s), 0.5); ctx.fill()

def foreground(ctx, t):
    s = snow_amt(t)
    # market crates framing the bottom corners
    for (x, y, c) in [(150, 1530, '#e9a23b'), (260, 1580, '#d1342f'), (790, 1545, '#5aa35a'), (880, 1590, '#e4c27a')]:
        rrect(ctx, x, y, 160, 120, 10, WOOD)
        for k in range(3): rect(ctx, x, y + 22 + k * 34, 160, 6, WOOD_D)
        if s < 1:
            for k in range(6): circle(ctx, x + 22 + k * 24, y - 6 + (k % 2) * 6, 17, hexc(c), 1 - s)
        if s > 0: rrect(ctx, x - 6, y - 16, 172, 26, 12, hexc('#ffffff'), s)

def passersby(ctx, t):
    if t >= ERAS[0] - 0.05: return
    for i, (sp, off, col) in enumerate([(70, 0, '#7d5ba6'), (-55, 1300, '#2e7d5b'), (45, 800, '#d9a441')]):
        x = ((off + sp * t) % 1500) - 200
        d = dict(x=x, ground=GY - 30, u=36, f=1 if sp > 0 else -1, pose=walk_pose(t * 6 + i, amp=0.6), coat=mixc(hexc(col), hexc('#c9cfdc'), 0.45),
                 skirt=i == 1, buttons=(0, 0), hair=('short', BROWN) if i != 1 else ('bun', BROWN), mouth='smile', alpha=0.85)
        draw_figure(ctx, alive(d, t, i))
        if i == 0:
            h_ = None
        if i == 2:
            pass

# ------------------------------------------------------------------ characters
def hair_col(age):
    return mixc(hexc('#2a1a10'), hexc('#e3e4ea'), age)

def him(ctx, t, cache):
    e = era(t)
    tin_steam = 1.0; tiers = 3; lid = 0.0
    if e == -1:
        age = 0.0
        x = kf(t, [(0.3, DOOR_X + 20), (3.2, SEAT_X - 26)])
        if t < 3.2:
            pose = run_pose(t * 8.5); f = 1
        else:
            k = sstep(3.5, 4.1, t); pose = lerp_pose(STAND, SIT, k); f = 1; x = lerp(SEAT_X - 26, SEAT_X, k)
        d = dict(x=x, ground=GY, u=U, f=f, pose=pose, coat=HIMC, skirt=False, buttons=(0, 0), hair=('short', hair_col(age)),
                 mouth='smile' if t > 0.4 else 'o', brow='up')
        if t < 3.6:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
        else:
            k2 = sstep(4.3, 4.8, t)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.55 + 0.35 * k2) * sk['u'], sk['sh'][1] + (0.6 - 0.15 * k2) * sk['u']))
        cache['him_seat'] = t > 3.6
    elif e < 4:
        age = [0.15, 0.4, 0.7, 0.9][e]
        k = clamp((t - ERAS[e]) / 2.0)
        x = lerp(DOOR_X + 20, DOOR_X + 20 + REACH[e] * (SEAT_X - 46 - DOOR_X), k)
        amp = [0.9, 0.75, 0.55, 0.42][e]
        pose = walk_pose(t * [7.5, 6.5, 5.2, 4.4][e], amp=amp, lean=0.08 + 0.05 * e)
        d = dict(x=x, ground=GY, u=U, f=1, pose=pose, coat=mixc(HIMC, hexc('#6b7a8e'), 0.12 * e), skirt=False, buttons=(0, 0), hair=('short', hair_col(age)),
                 age=0.0, mouth='smile', brow='flat', glasses=e >= 1)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
        if e >= 2: d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] + 1.1 * sk['u']))
    else:
        age = 1.0
        if t < MEET:
            x = him_x(t)
            walking = t > 14.1 and not (16.4 < t < 17.2) and t < MEET - 0.1
            pose = walk_pose(t * 3.6, amp=0.36, lean=0.22) if walking else dict(STAND, lean=0.26, head=0.1)
            d = dict(x=x, ground=GY, u=U, f=1, pose=pose, coat=mixc(HIMC, hexc('#6b7a8e'), 0.4), skirt=False, buttons=(0, 0), hair=('short', hair_col(age)),
                     mouth='flat', brow='sad', glasses=True)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] + 1.1 * sk['u']))
            if t > 19.6: d['mouth'] = 'smile'; d['brow'] = 'up'
            if t < DOOROPEN + 0.5: d['alpha'] = sstep(DOOROPEN + 0.1, DOOROPEN + 0.5, t)
        else:
            k = sstep(SIT_T, SIT_T + 0.6, t)
            x = lerp(HIM_MEET, HIM_MEET + 28, k)
            pose = lerp_pose(dict(STAND, lean=0.2, head=0.1), SIT, k)
            d = dict(x=x, ground=GY, u=U, f=1, pose=pose, coat=mixc(HIMC, hexc('#6b7a8e'), 0.4), skirt=False, buttons=(0, 0), hair=('short', hair_col(age)),
                     mouth='smile', brow='up', glasses=True)
            if t < LID:
                d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
            else:
                k2 = sstep(OFFER, OFFER + 0.6, t)
                d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.55 + 0.45 * k2) * sk['u'], sk['sh'][1] + (0.6 - 0.3 * k2) * sk['u']))
            if t < SIT_T + 0.3: d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] + 1.1 * sk['u']))
            lid = sstep(LID, LID + 0.3, t)
    d = alive(d, t, 1)
    if d['pose'] == SIT or d['pose'].get('bl', (0, 0))[0] > 1.0:
        pass
    sk = draw_figure(ctx, d)
    a = d.get('alpha', 1.0)
    if 'ba_t' in d and (e >= 2) and not (e == 9 and t > SIT_T + 0.3): cane(ctx, sk, a)
    if e == 9:
        sc = sstep(SCARF_T, SCARF_T + 0.5, t)
        scarf(ctx, sk, hexc('#4f6fa8'), a)
        if sc > 0: scarf(ctx, sk, SCARFC, sc, t)
        breath(ctx, sk, t, a, 0.3)
    h = sk['hand_f']
    if e == 9 and t > LID:
        # tin in his lap, top tier passed to her
        tiffin(ctx, h[0], h[1] - 8, t, a, tiers=2 if t > OFFER else 3, steam=1.0, lid_off=1.0)
    else:
        tiffin(ctx, h[0], h[1] - 4, t, a, steam=tin_steam)
    if e == -1 and t > 4.6:
        tiffin(ctx, h[0], h[1] - 4, t, 0.0)
    cache['him'] = sk
    return sk

def her(ctx, t, cache):
    e = era(t)
    age = 0.0 if e == -1 else ([0.15, 0.4, 0.7, 0.9][e] if e < 4 else 1.0)
    hair = ('bun', hair_col(age * 0.95))
    coat = mixc(HERC, hexc('#9d8a96'), 0.1 * max(0, e if e < 4 else 4))
    d = dict(x=HER_X, ground=GY, u=U * 0.95, f=-1, pose=dict(SIT), coat=coat, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=hair,
             mouth='smile', brow='flat', glasses=e >= 1)
    carry = False
    if e == -1:
        if t < 1.6:
            d['pose'] = dict(SIT, head=0.25); d['f'] = 1; d['mouth'] = 'flat'
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.55 * sk['u'] + 4 * math.sin(t * 20)))
        else:
            d['brow'] = 'up'
            if 2.2 < t < 3.4:   # pats his stool
                d['fa_t'] = (lambda sk: (SEAT_X + 10, GY - 0.98 * U - 8 - 10 * abs(math.sin(t * 9))))
            if t > 4.6: d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
    elif e < 4:
        k = t - ERAS[e]
        d['pose'] = dict(SIT, head=0.12 if k < 0.8 else 0.0)
        d['brow'] = 'up'
    else:
        if t < STANDUP:
            d['pose'] = dict(SIT, head=-0.05); d['brow'] = 'sad'; d['mouth'] = 'flat'
        elif t < PICK:
            k = sstep(STANDUP, STANDUP + 0.5, t)
            d['pose'] = lerp_pose(SIT, STAND, k); d['x'] = lerp(HER_X, HER_X - 20, k); d['brow'] = 'sad'; d['mouth'] = 'flat'
        elif t < HERWALK:
            k = sstep(PICK, PICK + 0.5, t)
            d['x'] = lerp(HER_X - 20, SEAT_X + 40, k); d['pose'] = walk_pose(t * 6, amp=0.5 * (1 - k) + 0.1) if k < 1 else dict(STAND)
            d['brow'] = 'flat'; d['mouth'] = 'flat'; carry = t > PICK + 0.35
        elif t < MEET:
            d['x'] = kf(t, [(HERWALK, SEAT_X + 40), (MEET, HER_MEET)])
            d['pose'] = walk_pose(t * 6.2, amp=0.55, lean=0.12); d['brow'] = 'up'; carry = True
            d['mouth'] = 'smile' if t > 19.6 else 'flat'
        else:
            d['x'] = HER_MEET; d['brow'] = 'up'; d['mouth'] = 'smile'
            kd = sstep(STOOL_DOWN - 0.2, STOOL_DOWN + 0.3, t) * (1 - sstep(STOOL_DOWN + 0.35, STOOL_DOWN + 0.7, t))
            d['pose'] = dict(STAND, lean=0.35 * kd + 0.06, head=0.1)
            carry = t < STOOL_DOWN + 0.2
            if SCARF_T - 0.1 < t < SCARF_T + 0.7:
                d['fa_t'] = (lambda sk: (cache['him']['sh'][0] + 14, cache['him']['sh'][1] + 4) if 'him' in cache else sk['sh'])
            if t > OFFER + 0.3:
                d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    if carry:
        d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.05 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))
    d = alive(d, t, 4)
    sk = draw_figure(ctx, d)
    if e == 9 and t >= STANDUP:
        sc_out = sstep(SCARF_T, SCARF_T + 0.5, t)
        if sc_out < 1: scarf(ctx, sk, SCARFC, 1 - sc_out, t, flutter=0.6 if HERWALK < t < MEET else 0.0)
        breath(ctx, sk, t, 1.0, 0.9)
    if carry:
        h = sk['hand_b']; stool(ctx, h[0], h[1] - 2, 0.98 * U, 1.0)
    if e == 9 and t > OFFER + 0.3:
        h = sk['hand_f']; tiffin(ctx, h[0], h[1] - 6, t, sstep(OFFER + 0.3, OFFER + 0.5, t), tiers=1, lid_off=1.0)
    cache['her'] = sk
    return sk

def stools(ctx, t):
    e = era(t)
    h = 0.98 * U
    # her own stool at the machine (only while she sits there)
    if not (e == 9 and t > STANDUP + 0.4):
        stool(ctx, HER_X + 4, GY - h * 0.95, h * 0.95)
    # his stool: at the stall until she picks it up, then in the street
    if e != 9 or t < PICK + 0.35:
        stool(ctx, SEAT_X, GY - h, h, snow=0.0)
    elif t > STOOL_DOWN + 0.2:
        stool(ctx, HIM_MEET + 30, GY - h, h)

def him_x(t):
    if t >= MEET: return HIM_MEET
    return kf(t, [(14.1, DOOR_X + 10), (16.4, 330), (17.2, 340), (MEET, HIM_MEET)])

def her_x(t):
    if t < PICK: return SEAT_X + 40
    if t < HERWALK: return SEAT_X + 40
    return kf(t, [(HERWALK, SEAT_X + 40), (MEET, HER_MEET)])

def hearts(ctx, t, x, y):
    if t < LID + 0.2: return
    for k in range(7):
        ph = ((t - LID) * 0.32 + k / 7) % 1
        hx = x + 30 * math.sin(ph * 6 + k) + (k - 3) * 8
        heart(ctx, hx, y - ph * 300, 12 + 6 * ph, hexc('#ff7a93'), 0.85 * (1 - ph) * sstep(LID + 0.2, LID + 0.8, t))

def snowfall(ctx, t, a):
    if a <= 0: return
    rnd = random.Random(21)
    for i in range(120):
        sp = rnd.uniform(0.05, 0.11); ph = (t * sp + rnd.random()) % 1
        x = rnd.uniform(-60, FW + 60) + 22 * math.sin(t * 0.9 + i)
        circle(ctx, x, lerp(560, 1920, ph), rnd.uniform(2.2, 5.2), hexc('#ffffff'), 0.8 * a)

# ------------------------------------------------------------------ camera + frame
CAM = [(0, 1.32, 562, 1020), (5.2, 1.36, 566, 1022), (5.3, 1.32, 562, 1020), (13.2, 1.32, 562, 1020), (13.3, 1.32, 562, 1020),
       (18.4, 1.32, 562, 1020), (21.2, 1.9, 600, 1122), (25.0, 2.0, 600, 1128), (30, 1.94, 600, 1125)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / max(1e-6, (t1 - t0))); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    e = era(t)
    ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    sky_and_town(ctx, t)
    shutter = sstep(SHUTTER, SHUTTER + 0.7, t) if e == 9 else 0.0
    stall(ctx, t, shutter)
    lamppost(ctx, t, clock_time(t))
    street(ctx, t)
    passersby(ctx, t)
    if e == 9:
        if t > 14.3: footprints(ctx, DOOR_X + 20, him_x(t) - 20, GY, 1.0)
        if t > HERWALK + 0.2: footprints(ctx, SEAT_X + 20, her_x(t) + 20, GY, 1.0)
    if e == 9 and t > MEET - 0.5:
        warmglow(ctx, (HIM_MEET + HER_MEET) / 2, GY - 110, 360, 0.18 * sstep(MEET - 0.5, MEET + 1.5, t))
    stools(ctx, t)
    hs = him(ctx, t, cache)
    rs = her(ctx, t, cache)
    if e == 9: hearts(ctx, t, hs['hand_f'][0] + 10, hs['hand_f'][1] - 40)
    if e == -1 and t > 4.4:
        hearts_t = t - 4.4
        for k in range(4):
            ph = (hearts_t * 0.4 + k / 4) % 1
            heart(ctx, (SEAT_X + HER_X) / 2 + 20 * math.sin(ph * 6 + k), GY - 180 - ph * 200, 12, hexc('#ff7a93'), 0.8 * (1 - ph) * sstep(4.4, 4.9, t))
    # year / time tags (world space, under the caption band)
    if e == -1: label(ctx, "1985   12:00", 560, 792, 46, '#fff3d0', 1.0 - sstep(4.9, 5.2, t), bg='#2a3a72')
    elif e < 4: label(ctx, "%s   %s" % (YEARS[e], TIMES[e]), 560, 792, 46, '#fff3d0', 1.0, bg='#2a3a72')
    elif t < 18.4: label(ctx, "2026   12:55", 560, 792, 46, '#fff3d0', 1.0 - sstep(18.0, 18.4, t), bg='#2a3a72')
    foreground(ctx, t)
    ctx.restore()
    snowfall(ctx, t, snow_amt(t))
    # bubbles
    if e == -1 and 1.9 < t < 3.6:
        X, Y = M(*rs['head']); bubble(ctx, X - 40, Y - 40 * z, ["Saved your seat!"], sstep(1.9, 2.1, t) * (1 - sstep(3.4, 3.6, t)), fs=40)
    if e == 9 and WORRY < t < 16.9:
        X, Y = M(*rs['head']); bubble(ctx, X - 60, Y - 40 * z, ["He's never late..."], sstep(WORRY, WORRY + 0.2, t) * (1 - sstep(16.7, 16.9, t)), fs=40, thought=True)
    # flash cuts between eras
    for b in ERAS + [SNOW]:
        d_ = abs(t - b)
        if d_ < 0.16: rect(ctx, 0, 0, FW, FH, hexc('#000000'), 0.55 * (1 - d_ / 0.16))
    gh = 660 + 80 * sstep(THESIS_T, THESIS_T + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, gh); gr.add_color_stop_rgba(0, 0.03, 0.04, 0.08, 0.9); gr.add_color_stop_rgba(0.8, 0.03, 0.04, 0.08, 0.72); gr.add_color_stop_rgba(1, 0.03, 0.04, 0.08, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, gh); ctx.set_source(gr); ctx.fill()
    # captions – top band only
    a1 = sstep(0.0, 0.25, t) * (1 - sstep(4.8, 5.2, t)); a2 = sstep(1.2, 1.6, t) * (1 - sstep(4.8, 5.2, t))
    fit(ctx, "EVERY DAY AT NOON, FOR 41 YEARS,", 330, 64, hexc('#ffffff'), a1)
    fit(ctx, "HE CARRIED HER LUNCH ACROSS TOWN.", 420, 64, hexc('#ffd27a'), a2)
    a1 = sstep(5.5, 5.9, t) * (1 - sstep(12.7, 13.1, t)); a2 = sstep(6.6, 7.0, t) * (1 - sstep(12.7, 13.1, t))
    fit(ctx, "EVERY YEAR HE WALKED A LITTLE SLOWER.", 330, 64, hexc('#ffffff'), a1)
    fit(ctx, "THE LUNCH WAS NEVER COLD.", 420, 64, hexc('#ffd27a'), a2)
    a1 = sstep(13.5, 13.9, t) * (1 - sstep(16.9, 17.2, t)); a2 = sstep(14.3, 14.7, t) * (1 - sstep(16.9, 17.2, t))
    fit(ctx, "2026. THE FIRST SNOW.", 330, 64, hexc('#ffffff'), a1)
    fit(ctx, "FOR THE FIRST TIME, HE WAS LATE.", 420, 64, hexc('#9fc3ff'), a2)
    a1 = sstep(17.4, 17.8, t) * (1 - sstep(21.0, 21.4, t)); a2 = sstep(18.4, 18.8, t) * (1 - sstep(21.0, 21.4, t))
    fit(ctx, "SO SHE CLOSED HER SHOP...", 330, 64, hexc('#ffffff'), a1)
    fit(ctx, "...AND WENT TO MEET HIM.", 420, 64, hexc('#ffd27a'), a2)
    a1 = sstep(21.6, 22.0, t) * (1 - sstep(24.7, 25.1, t)); a2 = sstep(22.6, 23.0, t) * (1 - sstep(24.7, 25.1, t))
    fit(ctx, "SHE ALWAYS SAVED HIS SEAT.", 330, 64, hexc('#ffffff'), a1)
    fit(ctx, "TODAY SHE CARRIED IT TO HIM.", 420, 64, hexc('#ffd27a'), a2)
    if t > THESIS_T:
        b1 = sstep(THESIS_T, THESIS_T + 0.6, t); b2 = sstep(THESIS_T + 1.2, THESIS_T + 1.8, t); b3 = sstep(THESIS_T + 2.4, THESIS_T + 3.0, t)
        fit(ctx, "WHEN THE ROAD GETS TOO LONG,", 330, 66, hexc('#ffffff'), b1)
        fit(ctx, "LOVE MEETS YOU", 450, 84, hexc('#ffd27a'), b2)
        fit(ctx, "HALFWAY.", 548, 84, hexc('#ffd27a'), b2)
        fit(ctx, "TAG WHO WOULD MEET YOU HALFWAY.", 640, 42, hexc('#ffffff'), b3)
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
