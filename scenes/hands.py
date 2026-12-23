from kit import *

# HER HANDS SANG – at a night concert the whole crowd sings, but Dad stands inside a grey glass
# bell jar where no note can reach him. Flashback 2014: a six-year-old practises her first sign
# from a library book and shows it to him when he gets home from work – "I love you" – and the
# glass gets its first tiny crack. Tonight, when the slow song starts, she turns her back on the
# stage and signs every word to him. Each sign becomes a glowing note that goes through the glass,
# until it shatters, the colour comes back to him and he sings along – then signs her first words back.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'hs', 15.0)
W, H = FW, FH
GROUND = 1500
DAD_X, DAU_X = 700, 430
DU, KU = 74, 62            # dad, teen daughter
DAD_C = hexc('#3d6a8a'); DAU_C = hexc('#e2546f')
DAU_HAIR = ('pony', hexc('#5a3420'))
JAR_RX, JAR_RY = 205, 365

# beats
CUT_B = 6.0                # 2014 kitchen
ENTER = 7.4                # dad comes home
SIGN1 = 9.0                # her first sign
CRACK1 = 9.75
CUT_C = 11.6               # tonight – the slow song
TURN = 12.9                # she turns her back on the stage
SIGN0 = 14.0               # she starts signing
SHATTER = 17.6
SINGS = 18.2
SIGNBACK = 20.6
THESIS = 24.8
FADE = 0.4

def wtext(ctx, s, x, y, size, col, a=1.0, font=ANTON, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    ex = ctx.text_extents(s); ctx.move_to(-ex[2] / 2 - ex[0], 0); ctx.text_path(s); setc(ctx, col, a); ctx.fill(); ctx.restore()

def note(ctx, x, y, s, col, a=1.0, double=False):
    if a <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.25)
    ctx.new_path(); ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(0, 0, s, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
    ctx.restore()
    line(ctx, [(x + s * 1.05, y - s * 0.2), (x + s * 1.05, y - s * 3.4)], s * 0.38, col, a)
    if double:
        circle(ctx, x + s * 3.0, y - s * 0.5, s, col, a)
        line(ctx, [(x + s * 4.05, y - s * 0.7), (x + s * 4.05, y - s * 3.9)], s * 0.38, col, a)
        line(ctx, [(x + s * 1.05, y - s * 3.4), (x + s * 4.05, y - s * 3.9)], s * 0.7, col, a)
    else:
        line(ctx, [(x + s * 1.05, y - s * 3.4), (x + s * 2.1, y - s * 2.4)], s * 0.38, col, a)

def handsign(ctx, x, y, s, f, shape, col, a=1.0, lit=0.0):
    """a small hand seen from the front at (x,y): 'ily' (thumb, index, pinky up), 'open', 'fist', 'point'"""
    if a <= 0: return
    if lit > 0: glow(ctx, x, y - s * 0.6, s * 4.2, hexc('#ffe29a'), 0.55 * lit * a)
    rrect(ctx, x - s * 0.62, y - s * 0.55, s * 1.24, s * 1.15, s * 0.4, col, a)
    up = {'ily': (1, 0, 0, 1), 'open': (1, 1, 1, 1), 'fist': (0, 0, 0, 0), 'point': (1, 0, 0, 0)}[shape]
    for i, u_ in enumerate(up):
        fx = x + f * (-s * 0.42 + i * s * 0.28)
        ln = (1.15 if i in (1, 2) else 0.95) * s if u_ else 0.22 * s
        line(ctx, [(fx, y - s * 0.45), (fx, y - s * 0.45 - ln)], s * 0.24, col, a)
    th = shape in ('ily', 'open')
    if th: line(ctx, [(x + f * s * 0.5, y - s * 0.05), (x + f * s * 1.15, y - s * 0.55)], s * 0.25, col, a)
    else: line(ctx, [(x + f * s * 0.5, y - s * 0.05), (x + f * s * 0.7, y - s * 0.3)], s * 0.25, col, a)

# ------------------------------------------------------------------ the bell jar of silence
def jar_center(x): return (x, GROUND - JAR_RY * 0.5)

def jar_path(ctx, x, rx=JAR_RX, ry=JAR_RY):
    ctx.new_path(); ctx.save(); ctx.translate(x, GROUND); ctx.scale(rx, ry); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore(); ctx.close_path()

def jar_point(x, ang, rx=JAR_RX, ry=JAR_RY):   # ang: pi (left, ground) .. 1.5pi (top)
    return (x + rx * math.cos(ang), GROUND + ry * math.sin(ang))

def jar_inside(px, py, x):
    return py < GROUND and ((px - x) / JAR_RX) ** 2 + ((py - GROUND) / JAR_RY) ** 2 < 1.0

def jar_tint(ctx, x, a):
    if a <= 0: return
    ctx.save(); jar_path(ctx, x); ctx.clip()
    ctx.set_source_rgba(0.22, 0.24, 0.29, 0.45 * a); ctx.paint()
    ctx.restore()

def jar_glass(ctx, x, t, a, cracks=()):
    if a <= 0: return
    jar_path(ctx, x); setc(ctx, hexc('#c9d6ea'), 0.07 * a); ctx.fill()
    jar_path(ctx, x); ctx.set_line_width(5); setc(ctx, hexc('#dfe8f6'), 0.55 * a); ctx.stroke()
    # highlight streak
    ctx.new_path(); ctx.save(); ctx.translate(x, GROUND); ctx.scale(JAR_RX * 0.82, JAR_RY * 0.9)
    ctx.arc(0, 0, 1, math.pi * 1.18, math.pi * 1.42); ctx.restore(); ctx.set_line_width(9); setc(ctx, hexc('#ffffff'), 0.32 * a); ctx.stroke()
    # knob on top + base ring
    rrect(ctx, x - 16, GROUND - JAR_RY - 22, 32, 26, 10, hexc('#dfe8f6'), 0.5 * a)
    rrect(ctx, x - JAR_RX - 14, GROUND - 8, JAR_RX * 2 + 28, 16, 8, hexc('#9aa6bb'), 0.5 * a)
    for (ang, ln, seed, q) in cracks:
        if q <= 0: continue
        px, py = jar_point(x, ang)
        rnd = random.Random(seed); pts = [(px, py)]
        cx_, cy_ = jar_center(x); dx, dy = cx_ - px, cy_ - py; d = math.hypot(dx, dy); dx, dy = dx / d, dy / d
        for k in range(5):
            step = ln * q / 5
            nx_, ny_ = pts[-1][0] + dx * step + rnd.uniform(-1, 1) * step * 0.6, pts[-1][1] + dy * step + rnd.uniform(-1, 1) * step * 0.6
            pts.append((nx_, ny_))
            if k == 2:
                bx, by = pts[-1]
                line(ctx, [(bx, by), (bx + rnd.uniform(-1, 1) * ln * 0.35 * q, by - ln * 0.3 * q)], 2.5, hexc('#ffffff'), 0.85 * a)
        line(ctx, pts, 3.0, hexc('#ffffff'), 0.9 * a)
        glow(ctx, px, py, 26, hexc('#ffe29a'), 0.5 * a * q)

def shards(ctx, x, t):
    k = t - SHATTER
    if not (0 <= k < 1.6): return
    rnd = random.Random(21)
    flash = 1 - sstep(0.0, 0.5, k)
    if flash > 0: glow(ctx, x, GROUND - 160, 420, hexc('#fff3c4'), 0.75 * flash)
    for i in range(34):
        ang = math.pi + rnd.uniform(0.05, 0.95) * math.pi
        px, py = jar_point(x, ang)
        vx = (px - x) * rnd.uniform(1.2, 2.6); vy = -rnd.uniform(120, 420)
        X = px + vx * k; Y = py + vy * k + 520 * k * k
        r = rnd.uniform(8, 20); rot = rnd.uniform(0, 6) + k * rnd.uniform(-6, 6)
        al = 1 - sstep(0.8, 1.6, k)
        ctx.save(); ctx.translate(X, Y); ctx.rotate(rot)
        ctx.new_path(); ctx.move_to(0, -r); ctx.line_to(r * 0.7, r * 0.6); ctx.line_to(-r * 0.6, r * 0.4); ctx.close_path()
        setc(ctx, hexc('#e9f1ff'), 0.75 * al); ctx.fill(); ctx.restore()
        if i % 3 == 0: star(ctx, X, Y, 9 * al, hexc('#fff3c4'), al)

# ------------------------------------------------------------------ concert set
STAGE_TOP = 1090
def concert_bg(ctx, t, slow):
    vgrad(ctx, 600, GROUND, hexc('#0b0718'), hexc('#1a0f33'), -300, 1400)
    # backdrop glow behind stage (left)
    hue = mixc(hexc('#ff4fa0'), hexc('#7a5cff'), slow)
    glow(ctx, 60, 960, 560, hue, 0.45)
    # truss + lamps, beams sweeping across the crowd
    rect(ctx, -100, 690, 520, 12, hexc('#2a2440'))
    cols = [hexc('#ff4fa0'), hexc('#4fd1ff'), hexc('#ffd24f'), hexc('#9b6bff')]
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    for i, lx in enumerate((20, 130, 240, 350)):
        c = mixc(cols[i], hexc('#9b6bff'), slow * 0.6)
        sw = math.sin(t * (0.9 - 0.5 * slow) + i * 1.7) * (0.35 - 0.2 * slow)
        ang = 0.55 + i * 0.12 + sw
        L_ = 1300
        ex, ey = lx + math.cos(ang) * L_, 702 + math.sin(ang) * L_
        gr = cairo.LinearGradient(lx, 702, ex, ey); gr.add_color_stop_rgba(0, c[0], c[1], c[2], 0.32); gr.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
        nx, ny = -math.sin(ang), math.cos(ang)
        ctx.new_path(); ctx.move_to(lx - nx * 6, 702 - ny * 6); ctx.line_to(lx + nx * 6, 702 + ny * 6)
        ctx.line_to(ex + nx * 150, ey + ny * 150); ctx.line_to(ex - nx * 150, ey - ny * 150); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    ctx.restore()
    for i, lx in enumerate((20, 130, 240, 350)):
        rrect(ctx, lx - 18, 700, 36, 26, 7, hexc('#3a3456')); circle(ctx, lx, 728, 9, mixc(cols[i], hexc('#ffffff'), 0.5))
    # stage platform + speakers + band silhouettes
    rect(ctx, -100, STAGE_TOP, 380, 24, hexc('#3a2f52'))
    rect(ctx, -100, STAGE_TOP + 24, 380, 190, hexc('#140e22'))
    for sx in (232,):
        rrect(ctx, sx - 34, STAGE_TOP - 150, 68, 150, 6, hexc('#120d1e'))
        for yy in (STAGE_TOP - 110, STAGE_TOP - 45): circle(ctx, sx, yy, 22, hexc('#2c2440')); circle(ctx, sx, yy, 9, hexc('#0a0712'))
    sil = hexc('#07040d')
    singer = dict(x=150, ground=STAGE_TOP, u=40, f=1, pose=dict(STAND, lean=0.05 * math.sin(t * 2.0), head=-0.1), body=sil, bodyb=sil, headc=sil, eyes=False,
                  hair=('short', sil))
    singer['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
    ssk = draw_figure(ctx, singer)
    line(ctx, [(178, STAGE_TOP), (180, STAGE_TOP - 120)], 4, sil); circle(ctx, 182, STAGE_TOP - 124, 7, sil)
    gtr = dict(x=50, ground=STAGE_TOP, u=40, f=1, pose=dict(STAND, lean=-0.05 + 0.04 * math.sin(t * 3.0)), body=sil, bodyb=sil, headc=sil, eyes=False)
    gsk = draw_figure(ctx, gtr)
    hx, hy = gsk['hip']; line(ctx, [(hx - 20, hy + 6), (hx + 52, hy - 34)], 9, sil); circle(ctx, hx - 8, hy + 4, 18, sil)
    # rim light on band
    ctx.new_path(); ctx.arc(ssk['head'][0], ssk['head'][1], ssk['hr'], -1.2, 0.4); ctx.set_line_width(3); setc(ctx, hue, 0.8); ctx.stroke()

def crowd(ctx, t, slow, phones):
    rnd = random.Random(7)
    hue = mixc(hexc('#ff4fa0'), hexc('#7a5cff'), slow)
    for row, (y, r, dark, x0) in enumerate([(GROUND - 250, 24, '#1d1430', 300), (GROUND - 180, 28, '#170f27', 270)]):
        for k in range(11):
            x = x0 + k * 74 + rnd.uniform(-12, 12)
            bob = math.sin(t * (4.2 - 2.6 * slow) + k * 1.3 + row) * (7 - 4 * slow)
            yy = y + bob
            if rnd.random() < 0.4:   # raised arm
                ang = -1.9 + 0.25 * math.sin(t * (3 - 1.8 * slow) + k)
                hx_, hy_ = x + math.cos(ang) * r * 3.4, yy + 10 + math.sin(ang) * r * 3.4
                line(ctx, [(x + r * 0.6, yy + 14), (hx_, hy_)], r * 0.45, hexc(dark))
                if phones and rnd.random() < 0.6:
                    rrect(ctx, hx_ - 9, hy_ - 16, 18, 28, 4, hexc('#fff1c4'), 0.9); glow(ctx, hx_, hy_ - 2, 46, hexc('#fff1c4'), 0.35 * phones)
            rrect(ctx, x - r * 1.5, yy + 12, r * 3.0, 260, r, hexc(dark)); circle(ctx, x, yy, r, hexc(dark))
            ctx.new_path(); ctx.arc(x, yy, r, math.pi * 0.9, math.pi * 1.5); ctx.set_line_width(3); setc(ctx, hue, 0.5); ctx.stroke()
    rect(ctx, -100, GROUND, 1400, 500, hexc('#0c0816'))

def front_heads(ctx, t, slow):   # backs of heads in front of us (bottom of frame)
    rnd = random.Random(3)
    for k in range(7):
        x = -20 + k * 185 + rnd.uniform(-20, 20); y = 1790 + rnd.uniform(-30, 40) + math.sin(t * (3.6 - 2.2 * slow) + k) * 6
        r = rnd.uniform(58, 72)
        rrect(ctx, x - r * 1.6, y + r * 0.6, r * 3.2, 400, r * 0.8, hexc('#06040b')); circle(ctx, x, y, r, hexc('#06040b'))
        ctx.new_path(); ctx.arc(x, y, r, math.pi * 1.05, math.pi * 1.55); ctx.set_line_width(4); setc(ctx, hexc('#7a5cff'), 0.35); ctx.stroke()

STAGE_NOTE_COLS = ['#ff6fb0', '#5fd8ff', '#ffd24f', '#b48bff', '#7dffb0']
def stage_notes(ctx, t, t_end, jar_a):
    """colourful notes from the stage drift right; the ones that reach the jar bounce off and fade"""
    for i in range(26):
        ph0 = i * 0.37
        life = 3.4
        k = ((t - ph0) % (26 * 0.37)) / life
        if k > 1 or t < ph0: continue
        born = t - k * life
        if born > t_end: continue
        rnd = random.Random(i * 13)
        y0 = rnd.uniform(930, 1330)
        x = lerp(260, 1120, k); y = y0 + math.sin(k * 6 + i) * 30 - k * 60
        col = hexc(STAGE_NOTE_COLS[i % 5])
        a = sstep(0, 0.08, k) * (1 - sstep(0.85, 1.0, k))
        if jar_a > 0.2 and jar_inside(x, y, DAD_X):
            continue
        if jar_a > 0.2 and jar_inside(x + 22, y, DAD_X):
            ctx.new_path(); ctx.arc(x + 22, y, 22, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#dfe8f6'), 0.5 * a * jar_a); ctx.stroke()
        note(ctx, x, y, 11, col, 0.9 * a, double=(i % 3 == 0))

def dad_fig(t, x, coat, mood, sing=False, alpha=1.0, seed=1):
    d = dict(x=x, ground=GROUND, u=DU, f=-1, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=('short', hexc('#2a1a12')),
             mouth='flat', brow='flat', alpha=alpha)
    if mood == 'sad': d['brow'] = 'sad'; d['mouth'] = 'flat'; d['pose'] = dict(STAND, head=-0.14)
    if mood == 'smile': d['brow'] = 'up'; d['mouth'] = 'smile'
    if sing: d['mouth'] = 'o' if int(t * 3.0) % 2 else 'smile'; d['brow'] = 'up'; d['pose'] = dict(STAND, lean=0.05 * math.sin(t * 2.2), head=0.1)
    return alive(d, t, seed)

def dau_fig(t, x, f, mood='smile', hands=None, u=KU, coat=DAU_C, seed=2, hop=0.0):
    d = dict(x=x, ground=GROUND - hop, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=DAU_HAIR, headr=1.1,
             mouth='smile', brow='up')
    if mood == 'sing': d['mouth'] = 'o' if int(t * 4) % 2 else 'smile'
    if hands: d['fa_t'], d['ba_t'] = hands
    return alive(d, t, seed)

SHAPES = ['open', 'ily', 'point', 'fist', 'open', 'point', 'ily', 'open']
def sign_targets(t):
    """daughter's hands drawing signs in the air in front of her chest (she faces right)"""
    k = t - SIGN0; i = int(k / 0.55)
    ph = (k / 0.55) % 1
    poses = [((1.0, 0.1), (0.6, 0.45)), ((1.2, -0.5), (0.7, 0.3)), ((0.8, 0.35), (1.15, -0.25)), ((1.2, -0.3), (0.75, 0.15)),
             ((0.9, 0.0), (1.2, -0.55)), ((1.1, 0.2), (0.6, 0.5))]
    a, b = poses[i % len(poses)], poses[(i + 1) % len(poses)]
    e = eio(clamp(ph * 1.6))
    fa = (lerp(a[0][0], b[0][0], e), lerp(a[0][1], b[0][1], e)); ba = (lerp(a[1][0], b[1][0], e), lerp(a[1][1], b[1][1], e))
    return ((lambda sk: (sk['sh'][0] + fa[0] * sk['u'], sk['sh'][1] + fa[1] * sk['u'])),
            (lambda sk: (sk['sh'][0] + ba[0] * sk['u'], sk['sh'][1] + ba[1] * sk['u']))), SHAPES[i % 8], SHAPES[(i + 3) % 8]

NOTE_T = [SIGN0 + 0.25 + i * 0.42 for i in range(16)]   # golden notes from her hands
def gold_notes(ctx, t, src, dst):
    hits = []
    for i, t0 in enumerate(NOTE_T):
        k = (t - t0) / 1.15
        if t0 > SHATTER - 0.9: break
        if k < 0: continue
        hit_ang = math.pi * (1.05 + 0.32 * ((i * 0.37) % 1.0))
        hits.append((hit_ang, 46 + (i % 3) * 14, i, clamp((t - (t0 + 0.6)) * 3)))
        if k > 1: continue
        p = bez(src, (dst[0] + 30, dst[1] - 60 - (i % 3) * 22), eio(k), 120 + (i % 4) * 30)
        a = sstep(0, 0.1, k) * (1 - sstep(0.85, 1.0, k))
        glow(ctx, p[0], p[1], 40, hexc('#ffd27a'), 0.55 * a)
        note(ctx, p[0], p[1], 12, hexc('#ffe29a'), a, double=(i % 2 == 0))
    return [h for h in hits if (h[3] > 0)]

def cam_t(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

CAM_A = [(0, 1.0, 540, 1080), (1.5, 1.0, 540, 1080), (5.8, 1.16, 620, 1138)]
CAM_C = [(CUT_C, 1.1, 570, 1118), (SIGN0, 1.2, 575, 1150), (SHATTER, 1.3, 580, 1177), (SIGNBACK, 1.3, 580, 1177), (24.0, 1.3, 580, 1177), (30, 1.22, 575, 1156)]

def cam_apply(ctx, z, cx, cy):
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)

def set_concert(ctx, t, cache):
    bubbles = []
    first = t < CUT_B
    z, cx, cy = cam_t(CAM_A if first else CAM_C, t)
    slow = 0.0 if first else sstep(CUT_C, CUT_C + 1.0, t)
    cam_apply(ctx, z, cx, cy)
    concert_bg(ctx, t, slow)
    crowd(ctx, t, slow, phones=sstep(SINGS, SINGS + 2.0, t) if not first else 0.0)
    jar_a = 1.0 if t < SHATTER else 0.0
    stage_notes(ctx, t, SIGN0 if not first else 99, jar_a)
    # daughter
    if first:
        hop = abs(math.sin(t * 5.0)) * 14
        hands = ((lambda sk: (sk['sh'][0] + sk['f'] * 0.95 * sk['u'], sk['sh'][1] - 1.15 * sk['u'])), None)
        d = dau_fig(t, DAU_X, -1, 'sing', hands, hop=hop)
        if t > 3.6:   # she glances back at dad
            d['f'] = 1; d['mouth'] = 'smile'; d['fa_t'] = None; d['ground'] = GROUND; d['brow'] = 'flat'
    else:
        if t < TURN:
            d = dau_fig(t, DAU_X, -1, 'sing')
            if t > CUT_C + 0.6: d['f'] = 1 if int((t - CUT_C) / 0.5) % 2 else -1; d['brow'] = 'sad'; d['mouth'] = 'flat'
        elif t < SIGN0:
            d = dau_fig(t, DAU_X, 1, 'smile'); d['brow'] = 'up'
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
        else:
            hands, s1, s2 = sign_targets(t)
            if t > SIGNBACK + 0.3:
                hands = ((lambda sk: (sk['sh'][0] + 1.2 * sk['u'], sk['sh'][1] - 0.4 * sk['u'])), (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.45 * sk['u'])))
                s1, s2 = 'ily', 'open'
            d = dau_fig(t, DAU_X, 1, 'sing', hands)
            if t > SIGNBACK + 0.3: d['mouth'] = 'smile'
    dsk = draw_figure(ctx, d)
    if not first and t > SIGN0:
        handsign(ctx, dsk['hand_f'][0], dsk['hand_f'][1], 18, 1, s1, DAU_C, 1.0, lit=0.8)
        handsign(ctx, dsk['hand_b'][0], dsk['hand_b'][1], 18, 1, s2, mixc(DAU_C, hexc('#000000'), 0.15), 1.0, lit=0.5)
    # dad
    col_back = sstep(SHATTER, SHATTER + 1.0, t)
    coat = mixc(hexc('#5b606c'), DAD_C, col_back)
    if first: dd = dad_fig(t, DAD_X, coat, 'sad' if t > 2.2 else 'flat')
    elif t < SHATTER: dd = dad_fig(t, DAD_X, coat, 'sad' if t < TURN + 0.4 else 'flat')
    else: dd = dad_fig(t, DAD_X, coat, 'smile', sing=t > SINGS)
    if first and t > 3.6: dd['mouth'] = 'smile'; dd['brow'] = 'flat'
    if not first and TURN + 0.4 < t < SHATTER: dd['brow'] = 'up'
    if t > SIGNBACK:   # signs back: hand up near his face
        dd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.05 * sk['u'], sk['sh'][1] - 0.5 * sk['u']))
    if not first and SHATTER + 0.6 < t < SIGNBACK:   # hand on his heart
        dd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.25 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    dsk2 = draw_figure(ctx, dd)
    if t > SIGNBACK:
        q = sstep(SIGNBACK, SIGNBACK + 0.3, t)
        handsign(ctx, dsk2['hand_f'][0], dsk2['hand_f'][1] - 4, 21, -1, 'ily', coat, q, lit=0.9 * q)
    if not first and t > SINGS + 0.6: tear_drops(ctx, dsk2, t - SINGS - 0.6, rate=1.0)
    jar_tint(ctx, DAD_X, jar_a)
    cracks = []
    if not first:
        cracks.append((math.pi * 1.22, 50, 99, 1.0))    # the old crack from 2014
        if t > SIGN0:
            src = dsk['hand_f']; dst = (dsk2['head'][0], dsk2['head'][1])
            cracks += gold_notes(ctx, t, (src[0], src[1] - 20), dst)
    jar_glass(ctx, DAD_X, t, jar_a, cracks if t < SHATTER else ())
    shards(ctx, DAD_X, t)
    if t > SHATTER:   # the music finally reaches him: coloured notes swirl round his head
        for i in range(10):
            ph = ((t - SHATTER) * 0.45 + i / 10) % 1
            ang = i / 10 * 6.283 + (t - SHATTER) * 0.8
            hx, hy = dsk2['head']
            note(ctx, hx + math.cos(ang) * (95 + 50 * ph), hy - 110 + math.sin(ang) * 45 - ph * 120, 10, hexc(STAGE_NOTE_COLS[i % 5]),
                 (1 - ph) * sstep(SHATTER + 0.2, SHATTER + 0.8, t))
    if t > SIGNBACK + 0.5:
        for k in range(5):
            ph = ((t - SIGNBACK) * 0.4 + k / 5) % 1
            p = bez((DAD_X - 60, GROUND - 260), (DAU_X + 40, GROUND - 240), ph, 140)
            heart(ctx, p[0], p[1], 15, hexc('#ff6b8b'), (1 - ph) * 0.9 * sstep(SIGNBACK + 0.5, SIGNBACK + 1.2, t))
    front_heads(ctx, t, slow)
    ctx.restore()
    return bubbles

# ------------------------------------------------------------------ 2014 kitchen
KG = GROUND
GIRL_X = 360
def set_kitchen(ctx, t, cache):
    z, cx, cy = cam_t([(CUT_B, 1.12, 560, 1160), (SIGN1, 1.22, 590, 1220), (CUT_C, 1.26, 590, 1230)], t)
    cam_apply(ctx, z, cx, cy)
    vgrad(ctx, 600, KG, hexc('#3a2a24'), hexc('#4a3428'), -300, 1400)
    for i in range(12): rect(ctx, -100 + i * 120, 600, 4, KG - 600, hexc('#33241e'), 0.6)
    # window with night + moon
    rrect(ctx, 120, 820, 230, 250, 10, hexc('#20283f')); rrect(ctx, 132, 832, 206, 226, 6, hexc('#0f1630'))
    circle(ctx, 280, 890, 26, hexc('#f4ecc8')); line(ctx, [(235, 832), (235, 1058)], 8, hexc('#20283f')); line(ctx, [(132, 945), (338, 945)], 8, hexc('#20283f'))
    for (sx, sy) in ((170, 870), (200, 1010), (310, 1000)): star(ctx, sx, sy, 5, hexc('#f4ecc8'), 0.8)
    # fridge with drawings
    rrect(ctx, 470, 830, 170, KG - 830, 14, hexc('#d9d4c8')); rect(ctx, 470, 1060, 170, 5, hexc('#a9a499'))
    rect(ctx, 488, 900, 60, 50, hexc('#ffffff')); circle(ctx, 506, 918, 9, hexc('#ffcf3a')); line(ctx, [(495, 942), (540, 940)], 4, hexc('#3fa85a'))
    rect(ctx, 560, 960, 60, 70, hexc('#ffffff')); heart(ctx, 590, 1000, 18, hexc('#e2546f'))
    rect(ctx, 600, 890, 6, 60, hexc('#8a8576'))
    # door (right)
    o = sstep(ENTER - 0.5, ENTER, t) * (1 - sstep(ENTER + 1.4, ENTER + 1.9, t))
    rect(ctx, 860, KG - 380, 190, 380, hexc('#14100e'))
    if o > 0: rect(ctx, 870, KG - 370, 170, 370, hexc('#2b3554'), o)
    dw = 170 * (1 - 0.8 * o)
    rect(ctx, 870, KG - 370, dw, 370, hexc('#7a5236'));
    if dw > 60: circle(ctx, 870 + dw - 22, KG - 160, 8, hexc('#d9a441'))
    # hanging lamp + warm pool
    line(ctx, [(330, 600), (330, 900)], 3, hexc('#1a1210'))
    ctx.new_path(); ctx.move_to(285, 940); ctx.line_to(375, 940); ctx.line_to(350, 900); ctx.line_to(310, 900); ctx.close_path(); setc(ctx, hexc('#c4672f')); ctx.fill()
    warmglow(ctx, 330, 1200, 420, 0.22)
    # floor
    vgrad(ctx, KG, 2000, hexc('#5a3a26'), hexc('#2c1c12'), -300, 1400)
    for i in range(14): line(ctx, [(-100 + i * 110, KG), (-300 + i * 150, 2000)], 3, hexc('#3e281a'), 0.6)
    # table + library book
    rect(ctx, 170, KG - 110, 330, 16, hexc('#8a5a32')); rect(ctx, 190, KG - 94, 12, 94, hexc('#6a4224')); rect(ctx, 466, KG - 94, 12, 94, hexc('#6a4224'))
    bx, by = 330, KG - 112
    ctx.new_path(); ctx.move_to(bx - 80, by); ctx.line_to(bx, by - 8); ctx.line_to(bx + 80, by); ctx.line_to(bx + 80, by - 10); ctx.line_to(bx, by - 18); ctx.line_to(bx - 80, by - 10); ctx.close_path()
    setc(ctx, hexc('#f6f1e4')); ctx.fill()
    rect(ctx, bx - 84, by - 4, 168, 6, hexc('#2f6fb0'))
    # girl, 6
    sign_up = sstep(SIGN1, SIGN1 + 0.35, t)
    g = dict(x=GIRL_X, ground=KG, u=42, f=-1 if t < ENTER + 0.4 else 1, pose=dict(STAND), coat=hexc('#ffb347'), skirt=True, skirt_len=0.2, buttons=(0, 0),
             hair=('pony', hexc('#5a3420')), headr=1.2, mouth='flat', brow='flat')
    practise = t < ENTER
    if practise:
        g['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] - (0.6 + 0.25 * math.sin(t * 4)) * sk['u']))
        g['pose'] = dict(STAND, head=-0.15)
    elif t < SIGN1:
        g['mouth'] = 'o'; g['brow'] = 'up'
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
    else:
        g['mouth'] = 'smile'; g['brow'] = 'up'
        g['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.2 * sk['u'], sk['sh'][1] - lerp(0.2, 1.0, sign_up) * sk['u']))
    gsk = draw_figure(ctx, alive(g, t, 4))
    if practise:
        shp = ['open', 'ily', 'fist', 'ily'][int(t * 1.6) % 4]
        handsign(ctx, gsk['hand_f'][0], gsk['hand_f'][1], 12, gsk['f'], shp, hexc('#ffb347'))
    if t > SIGN1:
        handsign(ctx, gsk['hand_f'][0], gsk['hand_f'][1], 14, 1, 'ily', hexc('#ffb347'), 1.0, lit=sign_up)
    # dad home from work, lunchbox, inside his bell jar
    k = t - ENTER
    dx = kf(t, [(ENTER, 960), (ENTER + 1.4, 700)]) if t > ENTER else 960
    a = sstep(ENTER, ENTER + 0.25, t)
    if a > 0:
        d = dict(x=dx, ground=KG, u=DU, f=-1, pose=walk_pose(t * 6, amp=0.6) if k < 1.4 else dict(STAND, head=-0.05), coat=hexc('#c77d2e'), skirt=False,
                 buttons=(0, 0), hair=('short', hexc('#2a1a12')), hat='work', mouth='flat', brow='sad', alpha=a)
        drop = t > CRACK1 + 0.2
        if not drop: d['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.15 * sk['u'], sk['sh'][1] + 1.35 * sk['u']))
        if t > SIGN1 + 0.3: d['brow'] = 'up'; d['mouth'] = 'o' if t < CRACK1 + 0.5 else 'smile'
        if t > CRACK1 + 0.5: d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.25 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        dsk = draw_figure(ctx, alive(d, t, 5))
        if not drop:
            hb = dsk['hand_b']; rrect(ctx, hb[0] - 24, hb[1], 48, 34, 6, hexc('#c43a2f'), a); line(ctx, [(hb[0] - 10, hb[1] + 2), (hb[0] + 10, hb[1] + 2)], 4, hexc('#2a2a2a'), a)
        else:
            q = clamp((t - CRACK1 - 0.2) / 0.3)
            lx = dx + 30; ly = lerp(KG - 70, KG - 34, q * q)
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(0.5 * q); rrect(ctx, -24, 0, 48, 34, 6, hexc('#c43a2f'), a); ctx.restore()
        if t > CRACK1 + 0.6: tear_drops(ctx, dsk, t - CRACK1 - 0.6, rate=1.2, a=a)
        jar_tint(ctx, dx, a * 0.9)
        cr = [(math.pi * 1.22, 50, 99, sstep(CRACK1, CRACK1 + 0.25, t))] if t > CRACK1 else []
        # the light from her sign travels to the glass
        if SIGN1 + 0.3 < t < CRACK1 + 0.1:
            q = (t - SIGN1 - 0.3) / (CRACK1 - SIGN1 - 0.3)
            src = (gsk['hand_f'][0], gsk['hand_f'][1] - 14); dst = jar_point(dx, math.pi * 1.22)
            p = bez(src, dst, eio(q), 60)
            glow(ctx, p[0], p[1], 36, hexc('#ffd27a'), 0.8); heart(ctx, p[0], p[1] + 6, 14, hexc('#ffe29a'))
        jar_glass(ctx, dx, t, a, cr)
        if t > CRACK1:
            warmglow(ctx, dx, KG - 200, 260, 0.12 * sstep(CRACK1, CRACK1 + 0.5, t), col=(1.0, 0.85, 0.5))
    ctx.restore()
    # gloss tag for the sign
    la = sstep(SIGN1 + 0.25, SIGN1 + 0.5, t) * (1 - sstep(CUT_C - 0.3, CUT_C, t))
    if la > 0:
        X = (gsk['hand_f'][0] - cx) * z + FW / 2; Y = (gsk['hand_f'][1] - cy) * z + 1060
        label(ctx, '"I LOVE YOU, DAD"', X + 40, Y - 70, 40, '#ffe9b0', la, bg='#6a1f2a')
    return []

SETS = [(0.0, set_concert), (CUT_B, set_kitchen), (CUT_C, set_concert)]

def year_label(t):
    if CUT_B + 0.2 < t < CUT_C: return "2014", sstep(CUT_B + 0.2, CUT_B + 0.5, t)
    if CUT_C + 0.2 < t < SIGN0: return "TONIGHT", sstep(CUT_C + 0.2, CUT_C + 0.5, t) * (1 - sstep(SIGN0 - 0.3, SIGN0, t))
    return None, 0

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.03, 0.02, 0.05); ctx.paint()
    idx = 0
    for i, (t0, _) in enumerate(SETS):
        if t >= t0: idx = i
    if idx > 0 and t < SETS[idx][0] + FADE:
        SETS[idx - 1][1](ctx, t, cache)
        ctx.push_group()
        bubbles = SETS[idx][1](ctx, t, cache)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(sstep(SETS[idx][0], SETS[idx][0] + FADE, t))
    else:
        bubbles = SETS[idx][1](ctx, t, cache)
    for (tip, lines, a, th) in bubbles:
        if a > 0: bubble(ctx, tip[0], tip[1], lines, a, fs=44, thought=th)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.03, 0.02, 0.05, 0.94); gr.add_color_stop_rgba(0.8, 0.03, 0.02, 0.05, 0.78); gr.add_color_stop_rgba(1, 0.03, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    yl, ya = year_label(t)
    if yl and ya > 0: label(ctx, yl, FW / 2, 548, 44, '#ffe9b0', ya, bg='#6a1f2a')
    captions(ctx, t, "THE WHOLE CROWD WAS SINGING...", "...DAD COULDN'T HEAR A NOTE.", -0.4, 1.3, 5.5)
    captions(ctx, t, "AT 6, SHE LEARNED HER FIRST SIGN.", "JUST TO TELL HIM ONE THING.", 6.3, 7.3, 11.1)
    captions(ctx, t, "TONIGHT, THE SLOW SONG CAME ON.", "SHE TURNED AWAY FROM THE STAGE.", 11.8, 12.8, 14.3)
    captions(ctx, t, "EVERY WORD. EVERY BEAT.", "SHE SANG IT WITH HER HANDS.", 14.6, 15.5, 17.5)
    captions(ctx, t, "FOR THE FIRST TIME,", "DAD SANG ALONG.", 18.0, 18.6, 19.85)
    captions(ctx, t, "THEN HE SIGNED BACK", "HER VERY FIRST WORDS.", 20.45, 20.5, 24.3)
    if t > THESIS:
        thesis(ctx, t, THESIS + 0.1, "HE COULDN'T HEAR THE SONG.", "SO SHE BECAME", "HIS MUSIC.", "Tag who always finds a way to reach you.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
