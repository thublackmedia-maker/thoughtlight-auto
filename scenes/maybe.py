from kit import *

# SHE ALWAYS SAID MAYBE – a little girl draws herself as a nurse, but every dream ends with a grey
# "maybe" cloud and the drawing goes over her shoulder into the bin. Her big brother quietly catches
# every one and files it in a shoebox. The cloud grows with her (drawings, a D-, a 58%). 2026: she gets
# in – and still says maybe. He hands her the shoebox: every dream she threw away, and at the bottom a
# stethoscope engraved "YES". The cloud pops.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'mb', 15.0)
FLOOR = 1380
DESK0, DESK1, DESKT = 250, 560, 1270
SEAT = 1305
CHX = 610             # girl's chair / hip x
BROX = 860            # brother stands here (montage)
DR0, DR1, DRT = 880, 1010, 1220   # dresser
BOXW, BOXH = 90, 46
BOXC = (940, DRT - BOXH / 2)
GIRLC = '#e0607a'; BROC = hexc('#3f8f7a'); HAIRG = hexc('#4a2a1a'); HAIRB = hexc('#2a1a12')
# eras: start, label, girl u, brother u, girl coat, kind of paper, cloud text
ERAS = [(0.0, '2012', 40, 52, '#f07a8a', 'nurse', 'maybe.'),
        (6.6, '2016', 46, 56, '#e8a03a', 'nurse2', 'maybe...'),
        (9.05, '2020', 52, 58, '#7d6bd0', 'grade', 'maybe not.'),
        (11.5, '2024', 56, 60, '#3e8fbf', 'score', "maybe I'm not smart enough"),
        (14.0, '2026', 57, 60, GIRLC, 'letter', "maybe it's a mistake...")]
T26 = 14.0
TAKE = 18.8           # she takes the shoebox
LID = 19.1
FAN = 19.3            # drawings fly out
STETH = 21.3          # stethoscope lifted
POP = 23.0            # the maybe-cloud pops
HUG = 23.75
THESIS_T = 25.2

def era(t):
    i = 0
    for k, e in enumerate(ERAS):
        if t >= e[0]: i = k
    return i, ERAS[i], t - ERAS[i][0]

def seglen(i): return (ERAS[i + 1][0] if i + 1 < len(ERAS) else TOTAL) - ERAS[i][0]

# ---- timing of the toss inside each childhood/teen era (local seconds) ----
def toss_times(i):
    if i == 0: return dict(hold=1.5, crumple=3.8, toss=4.25, catch=4.85, unfold=5.0, turn=5.5, drop=5.65, filed=6.15)
    return dict(hold=0.0, crumple=0.85, toss=1.15, catch=1.65, unfold=99, turn=1.75, drop=1.85, filed=2.25)

def filed(t):
    n = 0
    for i in range(4):
        tt = toss_times(i)
        if t >= ERAS[i][0] + tt['filed']: n += 1
    return n

# ---------------- set ----------------
SKY = {0: ('#8fc8f0', '#d8eefa'), 1: ('#f2a46a', '#ffd9a0'), 2: ('#5a5d9a', '#c58aa8'), 3: ('#0d1230', '#1d2650'), 4: ('#9fd4f5', '#fff1cf')}

def room(ctx, t, i):
    night = 1.0 if i == 3 else (0.4 if i == 2 else 0.0)
    wall = mixc(hexc('#f1dcc0'), hexc('#4a4a68'), 0.55 * night)
    wall2 = mixc(hexc('#e6caa8'), hexc('#3a3a58'), 0.55 * night)
    vgrad(ctx, -300, FLOOR, wall2, wall, -200, 1300)
    # wallpaper stripes
    for k in range(-4, 30):
        rect(ctx, k * 52, -300, 18, FLOOR + 300, mixc(wall, hexc('#ffffff'), 0.15), 0.35)
    # skirting
    rect(ctx, -200, FLOOR - 26, 1500, 26, mixc(hexc('#c9a27a'), hexc('#3a3046'), 0.5 * night))
    # window
    ctx.save(); ctx.translate(100, 100)
    s0, s1 = SKY[i]
    rect(ctx, 168, 788, 284, 274, hexc('#f8f1e6'))
    vgrad(ctx, 800, 1050, hexc(s0), hexc(s1), 180, 440)
    if i == 3:
        rnd = random.Random(3)
        for k in range(14): circle(ctx, 190 + rnd.uniform(0, 240), 815 + rnd.uniform(0, 200), rnd.uniform(1.5, 3), hexc('#ffffff'), 0.6 + 0.3 * math.sin(t * 3 + k))
        circle(ctx, 390, 850, 22, hexc('#fff4cf')); circle(ctx, 400, 843, 20, hexc(s0))
    elif i == 1:
        circle(ctx, 330, 1010, 44, hexc('#ffe7a0'), 0.95)
    elif i in (0, 4):
        circle(ctx, 250 + 6 * math.sin(t * 0.3), 860, 30, hexc('#fff6c8'), 0.9)
        cloud(ctx, 360 + 8 * math.sin(t * 0.4), 930, 34, 0.9)
    rect(ctx, 306, 800, 8, 250, hexc('#f8f1e6')); rect(ctx, 180, 921, 260, 8, hexc('#f8f1e6'))
    rect(ctx, 156, 1056, 308, 16, hexc('#e9dcc8'))
    # curtains
    for x0 in (138, 438):
        rect(ctx, x0, 776, 44, 300, hexc('#c75c5c'))
        for k in range(3): rect(ctx, x0 + 6 + k * 13, 776, 4, 300, hexc('#a94848'), 0.7)
    rect(ctx, 128, 770, 364, 10, hexc('#6a4a32'))
    ctx.restore()
    ctx.save(); ctx.translate(40, 85)
    # posters / props that change with the years
    if i <= 1:   # crayon sun pinned on the wall
        rect(ctx, 600, 860, 120, 100, hexc('#fffaf0')); circle(ctx, 660, 905, 22, hexc('#ffc23a'))
        for k in range(8):
            a = k / 8 * 6.283; line(ctx, [(660 + 28 * math.cos(a), 905 + 28 * math.sin(a)), (660 + 40 * math.cos(a), 905 + 40 * math.sin(a))], 4, hexc('#ffb020'))
        circle(ctx, 660, 853, 5, hexc('#dd3333'))
    else:        # anatomy heart poster + calendar
        rect(ctx, 596, 840, 130, 160, hexc('#fbf5ea')); rect(ctx, 596, 840, 130, 26, hexc('#2f6f9a'))
        heart(ctx, 661, 945, 46, hexc('#d84a5a')); line(ctx, [(661, 905), (661, 880)], 6, hexc('#8a2a3a'))
        circle(ctx, 661, 836, 5, hexc('#2a2a2a'))
    if i >= 3:
        rect(ctx, 760, 870, 90, 100, hexc('#ffffff')); rect(ctx, 760, 870, 90, 22, hexc('#d84a5a'))
        for r in range(3):
            for c in range(4):
                line(ctx, [(770 + c * 20, 905 + r * 20), (782 + c * 20, 917 + r * 20)], 2.5, hexc('#d84a5a'), 0.8)
    ctx.restore()
    # floor
    vgrad(ctx, FLOOR, 2100, hexc('#a87650'), hexc('#6e4a30'), -200, 1300)
    for k in range(12):
        y = FLOOR + 18 + k * k * 9
        rect(ctx, -200, y, 1500, 3, hexc('#5a3a22'), 0.45)
    # rug
    ctx.new_path(); ctx.save(); ctx.translate(600, FLOOR + 110); ctx.scale(430, 60); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#c4586a'), 0.9); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(600, FLOOR + 110); ctx.scale(380, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(0.06); setc(ctx, hexc('#f3d7a0'), 0.8); ctx.stroke()
    # foreground props on the floor by era
    if i == 0:
        for k, (bx, c) in enumerate([(300, '#3d7cc4'), (340, '#e9a23b'), (318, '#2e9d6b')]):
            rrect(ctx, bx, FLOOR + 160 - (40 if k == 2 else 0), 38, 38, 6, hexc(c))
    elif i in (2, 3):
        rrect(ctx, 270, FLOOR + 100, 110, 120, 22, hexc('#3a4a7a')); rrect(ctx, 290, FLOOR + 130, 70, 40, 10, hexc('#2c3a64'))
    elif i == 4:
        rrect(ctx, 250, FLOOR + 90, 150, 110, 14, hexc('#7a5a3a')); rect(ctx, 250, FLOOR + 130, 150, 8, hexc('#5a3e28'))

def desk(ctx, t, i):
    c = hexc('#8a5a36'); d = hexc('#6a4226')
    rect(ctx, DESK0, DESKT, DESK1 - DESK0, 16, c)
    rect(ctx, DESK0 + 10, DESKT + 16, 14, FLOOR - DESKT - 16, d); rect(ctx, DESK1 - 24, DESKT + 16, 14, FLOOR - DESKT - 16, d)
    rect(ctx, DESK0 + 10, DESKT + 16, DESK1 - DESK0 - 20, 40, mixc(c, d, 0.5))
    # books stack grows
    nb = [0, 1, 3, 5, 2][i]
    cols = ['#2f6f9a', '#c75c5c', '#4f9a6a', '#e0a23a', '#7d6bd0']
    for k in range(nb): rrect(ctx, DESK0 + 20 + (k % 2) * 4, DESKT - 13 - k * 13, 120 - k * 6, 12, 3, hexc(cols[k]))
    if i == 0:   # crayon cup
        rrect(ctx, 430, DESKT - 34, 30, 34, 4, hexc('#4f9a6a'))
        for k, cc in enumerate(['#ee3333', '#3366cc', '#ffbb00']): line(ctx, [(437 + k * 8, DESKT - 34), (436 + k * 9, DESKT - 52)], 5, hexc(cc))
    if i >= 2:   # lamp
        line(ctx, [(470, DESKT), (470, DESKT - 70), (500, DESKT - 110)], 6, hexc('#2a2a36'))
        ctx.new_path(); ctx.move_to(482, DESKT - 120); ctx.line_to(530, DESKT - 112); ctx.line_to(512, DESKT - 82); ctx.close_path(); setc(ctx, hexc('#2f6f9a')); ctx.fill()
        if i == 3: glow(ctx, 512, DESKT - 60, 170, hexc('#ffe2a0'), 0.45)
    if i == 3:   # coffee mug
        rrect(ctx, 520, DESKT - 30, 24, 30, 4, hexc('#ffffff')); smoke(ctx, 532, DESKT - 34, (t * 0.6) % 1.6)

def chair(ctx, x):
    c = hexc('#b07a46'); d = hexc('#8a5a32')
    rect(ctx, x - 34, SEAT, 76, 12, c)
    rect(ctx, x - 30, SEAT + 12, 8, FLOOR - SEAT - 12, d); rect(ctx, x + 30, SEAT + 12, 8, FLOOR - SEAT - 12, d)
    rect(ctx, x + 32, SEAT - 110, 9, 122, d); rect(ctx, x + 20, SEAT - 104, 22, 10, c)

def dresser(ctx):
    c = hexc('#e8d6b8'); d = hexc('#b8a080')
    rect(ctx, DR0, DRT, DR1 - DR0 + 200, FLOOR - DRT, c)
    for k in range(3):
        y = DRT + 10 + k * 50
        rect(ctx, DR0 + 10, y, 200, 42, mixc(c, d, 0.3)); circle(ctx, DR0 + 60, y + 21, 5, hexc('#8a6a44'))
    rect(ctx, DR0 - 6, DRT - 8, 230, 10, d)

def shoebox(ctx, x, y, n, lid=0.0, a=1.0, rot=0.0):
    """x,y = center of box; n = papers inside; lid 0 closed -> 1 open"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    # papers sticking out
    for k in range(min(n, 12)):
        ph = k * 1.7
        rect(ctx, -36 + (k * 13) % 60, -BOXH / 2 - 6 - (k % 3) * 4 - (8 if lid > 0.5 else 0), 22, 20, hexc('#fffdf5'), a)
        rect(ctx, -36 + (k * 13) % 60, -BOXH / 2 - 6 - (k % 3) * 4 - (8 if lid > 0.5 else 0), 22, 3, hexc(['#d84a5a', '#3d7cc4', '#2e9d6b'][k % 3]), 0.7 * a)
    rrect(ctx, -BOXW / 2, -BOXH / 2, BOXW, BOXH, 4, hexc('#d9774a'), a)
    rect(ctx, -BOXW / 2 + 6, -BOXH / 2 + 8, BOXW - 12, 3, hexc('#b85a32'), a)
    rrect(ctx, -26, -6, 52, 22, 4, hexc('#fff3dc'), a)
    heart(ctx, 0, 6, 9, hexc('#d84a5a'), a)
    # lid
    if lid < 0.02:
        rrect(ctx, -BOXW / 2 - 4, -BOXH / 2 - 10, BOXW + 8, 13, 3, hexc('#e88a5c'), a)
    else:
        if lid < 0.98: rrect(ctx, -BOXW / 2 - 4, -BOXH / 2 - 10 - 50 * eout(lid), BOXW + 8, 13, 3, hexc('#e88a5c'), a * (1 - lid))
    ctx.restore()

def sheet(ctx, x, y, kind, s=1.0, a=1.0, rot=0.0, ball=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if ball > 0.02:
        w = lerp(74, 26, ball) * s; h = lerp(92, 26, ball) * s
        if ball > 0.7:
            circle(ctx, 0, 0, 14 * s, hexc('#f4f0e4'), a)
            for k in range(4): line(ctx, [(-8 * s + k * 5 * s, -9 * s), (-2 * s + k * 4 * s, 8 * s)], 1.6, hexc('#b8b0a0'), a)
            ctx.restore(); return
        rrect(ctx, -w / 2, -h / 2, w, h, 6 * ball * s, hexc('#fffdf5'), a)
        ctx.restore(); return
    w, h = 74 * s, 92 * s
    rect(ctx, -w / 2 + 3, -h / 2 + 4, w, h, hexc('#000000'), 0.15 * a)
    rect(ctx, -w / 2, -h / 2, w, h, hexc('#fffdf5'), a)
    if kind in ('nurse', 'nurse2', 'doodle'):
        # crayon stick nurse with a red-cross cap and a heart
        c = hexc('#3d6fd0'); cx_ = -6 * s; hy = -18 * s
        circle(ctx, cx_, hy, 9 * s, hexc('#ffd0b0'), a)
        rect(ctx, cx_ - 10 * s, hy - 16 * s, 20 * s, 8 * s, hexc('#ffffff'), a)
        line(ctx, [(cx_ - 10 * s, hy - 8 * s), (cx_ + 10 * s, hy - 8 * s)], 1.5, hexc('#888888'), a)
        rect(ctx, cx_ - 1.5 * s, hy - 15 * s, 3 * s, 6 * s, hexc('#ee3333'), a); rect(ctx, cx_ - 3 * s, hy - 13.5 * s, 6 * s, 3 * s, hexc('#ee3333'), a)
        line(ctx, [(cx_, hy + 9 * s), (cx_, hy + 30 * s)], 3 * s, c, a)
        line(ctx, [(cx_ - 14 * s, hy + 14 * s), (cx_, hy + 16 * s), (cx_ + 14 * s, hy + 10 * s)], 3 * s, c, a)
        line(ctx, [(cx_ - 9 * s, hy + 44 * s), (cx_, hy + 30 * s), (cx_ + 9 * s, hy + 44 * s)], 3 * s, c, a)
        heart(ctx, 20 * s, -22 * s, 7 * s, hexc('#ee3333'), a)
        if kind == 'nurse2': circle(ctx, 20 * s, 18 * s, 6 * s, hexc('#ffc23a'), a)
    elif kind in ('grade', 'score'):
        for k in range(6): line(ctx, [(-28 * s, -30 * s + k * 9 * s), (26 * s, -30 * s + k * 9 * s)], 1.4, hexc('#9aa6c0'), a)
        ctx.select_font_face(ANTON); ctx.set_font_size(34 * s)
        txt = 'D-' if kind == 'grade' else '58%'
        ex = ctx.text_extents(txt); ctx.move_to(-ex[2] / 2 - ex[0], 30 * s); setc(ctx, hexc('#d62a2a'), a); ctx.show_text(txt)
        ctx.new_path(); ctx.arc(0, 18 * s, 27 * s, 0, 6.3); ctx.set_line_width(2.5 * s); setc(ctx, hexc('#d62a2a'), a); ctx.stroke()
    elif kind == 'letter':
        rect(ctx, -w / 2, -h / 2, w, 14 * s, hexc('#2f6f9a'), a)
        for k in range(4): line(ctx, [(-28 * s, -20 * s + k * 8 * s), (26 * s, -20 * s + k * 8 * s)], 1.4, hexc('#9aa6c0'), a)
        ctx.save(); ctx.translate(0, 24 * s); ctx.rotate(-0.18)
        rrect(ctx, -30 * s, -12 * s, 60 * s, 22 * s, 4, hexc('#2e9d6b'), a)
        ctx.select_font_face(ANTON); ctx.set_font_size(14 * s); ex = ctx.text_extents('ACCEPTED')
        ctx.move_to(-ex[2] / 2 - ex[0], 5 * s); setc(ctx, hexc('#ffffff'), a); ctx.show_text('ACCEPTED'); ctx.restore()
    ctx.restore()

def maybe_cloud(ctx, x, y, txt, fs, a, dark, pop=0.0, lo=140, hi=990):
    if a <= 0.01: return x
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(fs)
    tw = ctx.text_extents(txt)[4]
    w = tw + fs * 1.3; h = fs * 1.9
    x = clamp(x, lo + w / 2, hi - w / 2)
    sc = 1 + 0.25 * eout(pop)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    col = mixc(hexc('#c9ccd6'), hexc('#7d8290'), dark); edge = mixc(hexc('#9aa0ad'), hexc('#545866'), dark)
    al = a * (1 - pop)
    ctx.new_path()
    n = max(3, int(w / (fs * 0.9)))
    for k in range(n + 1):
        px = -w / 2 + w * k / n
        ctx.new_sub_path(); ctx.arc(px, -h * 0.22, h * 0.42, 0, 6.3)
        ctx.new_sub_path(); ctx.arc(px, h * 0.22, h * 0.36, 0, 6.3)
    ctx.new_sub_path(); ctx.rectangle(-w / 2, -h * 0.3, w, h * 0.6)
    setc(ctx, edge, al); ctx.save(); ctx.translate(0, 4); ctx.fill_preserve(); ctx.restore(); ctx.new_path()
    for k in range(n + 1):
        px = -w / 2 + w * k / n
        ctx.new_sub_path(); ctx.arc(px, -h * 0.22, h * 0.42, 0, 6.3)
        ctx.new_sub_path(); ctx.arc(px, h * 0.22, h * 0.36, 0, 6.3)
    ctx.new_sub_path(); ctx.rectangle(-w / 2, -h * 0.3, w, h * 0.6)
    setc(ctx, col, al); ctx.fill()
    ctx.move_to(-tw / 2, fs * 0.36); setc(ctx, hexc('#2a2e38'), al); ctx.show_text(txt)
    ctx.restore()
    return x

def cloud_dots(ctx, sk, cx, cy, a):
    hx, hy = sk['head']; hr = sk['hr']
    for k, r in enumerate([5, 8]):
        q = (k + 1) / 3.0
        circle(ctx, lerp(hx, cx, q), lerp(hy - hr * 1.1, cy + 30, q), r, hexc('#c9ccd6'), a)

# ---------------- characters ----------------
SIT = dict(lean=0.12, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.3, 0.6), fa=(0.7, 0.9))

def girl_fig(t, i, e, s):
    u = e[2]
    d = dict(x=CHX, ground=FLOOR, u=u, f=-1, coat=hexc(e[4]), skirt=True, skirt_len=0.1, buttons=(0, 0),
             hair=('pony', HAIRG), mouth='flat', brow='sad', headr=1.12 if i == 0 else 1.0)
    if i < 4:
        d['pose'] = dict(SIT); d['hip'] = (CHX, SEAT - 4)
    return d

def bro_fig(t, i, e, x, f):
    u = e[3]
    return dict(x=x, ground=FLOOR, u=u, f=f, coat=BROC, skirt=False, buttons=(0, 0), hair=('short', HAIRB), mouth='smile', brow='flat',
                pose=dict(STAND), glasses=(i >= 3))

def flash(ctx, t):
    a = 0.0
    for e in ERAS[1:]:
        a = max(a, 1 - clamp(abs(t - e[0]) / 0.22))
    if a > 0: rect(ctx, 0, 0, FW, FH, hexc('#fff6e0'), 0.75 * a)

CAM = [(0, 1.55, 640, 1070), (STETH - 0.1, 1.55, 640, 1070), (STETH + 0.7, 1.85, 690, 1100), (POP + 0.4, 1.85, 690, 1100),
       (POP + 1.4, 1.6, 670, 1080), (30, 1.66, 672, 1085)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

# gallery positions for the drawings that fly out of the box (2 rows of 5 on the wall)
GAL = [(340 + k * 100, 915 - 30 * math.sin(math.pi * k / 6), 0.12 * math.sin(k * 2.1)) for k in range(7)]

def scene_young(ctx, t, i, e, s, cache):
    tt = toss_times(i)
    # brother
    bx = BROX; bf = -1; bpose = dict(STAND)
    if i == 0:
        if s < 3.4: bx = 1250
        else: bx = kf(s, [(3.4, 1170), (4.3, BROX)])
        if 3.4 <= s < 4.3: bpose = walk_pose((s - 3.4) * 9)
    if s >= tt['turn']: bf = 1
    bd = bro_fig(t, i, e, bx, bf); bd['pose'] = bpose
    if s >= tt['crumple'] - 0.1 and s < tt['turn']:
        r = sstep(tt['crumple'] - 0.1, tt['toss'] + 0.2, s)
        bd['fa_t'] = (lambda sk, r=r: (sk['sh'][0] - (0.45 + 0.5 * r) * sk['u'], sk['sh'][1] - (0.2 + 0.7 * r) * sk['u']))
        bd['brow'] = 'up'
    elif tt['turn'] <= s < tt['filed'] + 0.1:
        bd['fa_t'] = (lambda sk: (lerp(sk['sh'][0], BOXC[0], 0.9), BOXC[1] - 30 + 22 * sstep(tt['drop'], tt['filed'], s)))
    bd = alive(bd, t, 2)
    held = None
    # girl
    gd = girl_fig(t, i, e, s)
    if i == 0 and s < tt['hold']:
        gd['fa_t'] = (lambda sk: (DESK1 - 18 + 10 * math.sin(t * 9), DESKT - 6 + 3 * math.cos(t * 13)))
        gd['mouth'] = 'smile'; gd['brow'] = 'up'; gd['pose'] = dict(SIT, lean=0.2, head=0.25)
    elif s < tt['toss']:
        # holds the page up to look at it, then crumples it
        gd['fa_t'] = (lambda sk: (sk['sh'][0] - 1.3 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
        if s >= tt['crumple'] - 0.25: gd['ba_t'] = (lambda sk: (sk['sh'][0] - 1.1 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
        gd['pose'] = dict(SIT, head=-0.05)
        if i == 0 and s < 2.5: gd['mouth'] = 'o' if int(t * 7) % 2 else 'smile'; gd['brow'] = 'up'
    else:
        # tossed over her shoulder without looking
        k = sstep(tt['toss'], tt['toss'] + 0.25, s)
        gd['fa_t'] = (lambda sk, k=k: (sk['sh'][0] + lerp(-0.6, 0.5, k) * sk['u'], sk['sh'][1] - lerp(0.2, 1.1, k) * sk['u']))
        gd['pose'] = dict(SIT, head=0.25, lean=0.18); gd['mouth'] = 'sad'
    gd = alive(gd, t, 1)
    chair(ctx, CHX)
    gsk = draw_figure(ctx, gd)
    bsk = draw_figure(ctx, bd)
    # paper
    kind = e[5]
    if s < tt['toss']:
        if not (i == 0 and s < tt['hold']):
            h = gsk['hand_f']; ball = sstep(tt['crumple'], tt['crumple'] + 0.3, s)
            sheet(ctx, h[0] - 30 * (1 - ball), h[1] - 30 * (1 - ball), kind, s=0.95 + 0.15 * (e[2] / 56), ball=ball)
        else:
            sheet(ctx, DESK1 - 60, DESKT - 3, kind, s=0.9, rot=0, ball=0, a=0)   # flat on desk (side view: hidden)
            rect(ctx, DESK1 - 120, DESKT - 3, 90, 3, hexc('#fffdf5'))
    elif s < tt['catch']:
        q = (s - tt['toss']) / (tt['catch'] - tt['toss'])
        p = bez(gsk['hand_f'], bsk['hand_f'], eio(q), 160)
        sheet(ctx, p[0], p[1], kind, ball=1.0, rot=q * 6)
    elif s < tt['drop'] + 0.45:
        h = bsk['hand_f']
        unf = 1 - sstep(tt['unfold'], tt['unfold'] + 0.4, s) if i == 0 else 1.0
        if unf < 0.2:
            sheet(ctx, h[0], h[1] - 30, kind, s=0.7, rot=0.1)
        else:
            sheet(ctx, h[0], h[1] - 4, kind, ball=unf)
    # cloud
    if not (i == 0 and s < 2.6):
        ca = sstep(2.6, 2.85, s) if i == 0 else 1.0
        pop_in = sstep(0, 0.3, s) if i > 0 else 1.0
        fs = [30, 33, 36, 38][i] * (0.8 + 0.2 * pop_in)
        hx, hy = gsk['head']
        cx = hx + 40; cy = hy - gsk['hr'] - 70 - i * 6
        cx = maybe_cloud(ctx, cx, cy, e[6], fs, ca, i / 3.0)
        cloud_dots(ctx, gsk, cx, cy, ca)
    cache['bubbles'] = []
    if i == 0 and 1.6 < s < 2.55:
        cache['bubbles'].append((gsk['head'], ["I'll be a nurse..."], sstep(1.6, 1.75, s) * (1 - sstep(2.4, 2.55, s))))
    if bsk['hand_f'] and s >= tt['catch'] and s < tt['turn']:
        burst(ctx, bsk['hand_f'][0], bsk['hand_f'][1], (s - tt['catch']) / 0.5, 0.6)

def scene_2026(ctx, t, s, cache):
    i = 4; e = ERAS[4]
    gx = 640 + 8 * sstep(HUG - 0.1, HUG + 0.35, t)
    # brother: waits, fetches the box, carries it over
    bx = 800; bf = -1; bpose = dict(STAND)
    if t >= 16.7: bf = 1
    if t >= 17.55: bf = -1
    bx = kf(t, [(17.5, 800), (18.3, 740), (HUG - 0.1, 740), (HUG + 0.35, 732)])
    if 17.55 <= t < 18.3: bpose = walk_pose((t - 17.55) * 8, amp=0.7)
    bd = bro_fig(t, i, e, bx, bf); bd['pose'] = bpose
    gd = dict(x=gx, ground=FLOOR, u=e[2], f=1, coat=hexc(e[4]), skirt=True, skirt_len=0.1, buttons=(0, 0), hair=('pony', HAIRG),
              mouth='flat', brow='sad', pose=dict(STAND))
    # box position
    boxp = None; lid = 0.0; boxrot = 0.0
    if t < 17.0:
        boxp = BOXC
    elif t < TAKE:
        lift = sstep(17.0, 17.4, t)
        boxp = None  # set from brother hands after drawing
    # brother arms
    if 16.8 <= t < 17.4:
        bd['fa_t'] = (lambda sk: (BOXC[0] - 20, BOXC[1] - 8)); bd['ba_t'] = (lambda sk: (BOXC[0] - 38, BOXC[1] + 4))
    elif 17.4 <= t < TAKE + 0.25:
        ext = sstep(18.2, 18.6, t)
        bd['fa_t'] = (lambda sk, ext=ext: (sk['sh'][0] - (0.55 + 0.35 * ext) * sk['u'], sk['sh'][1] + (0.55 - 0.15 * ext) * sk['u']))
        bd['ba_t'] = (lambda sk, ext=ext: (sk['sh'][0] - (0.25 + 0.35 * ext) * sk['u'], sk['sh'][1] + (0.6 - 0.15 * ext) * sk['u']))
        bd['mouth'] = 'smile'
    elif t >= HUG:
        k = sstep(HUG, HUG + 0.4, t)
        bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.0 * sk['u']))
        bd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
        bd['eyes_closed'] = t > HUG + 0.6; bd['pose'] = dict(STAND, lean=0.05, head=-0.02)
    if TAKE <= t < HUG: bd['mouth'] = 'smile'; bd['brow'] = 'up'
    # girl arms / face
    if t < TAKE - 0.2:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        gd['pose'] = dict(STAND, head=0.12)
        if t > 16.8: gd['pose'] = dict(STAND, head=-0.05)
    elif t < STETH:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        gd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.62 * sk['u']))
        gd['pose'] = dict(STAND, head=0.18)
        if t > FAN + 0.3: gd['mouth'] = 'o'; gd['brow'] = 'up'; gd['pose'] = dict(STAND, head=-0.12)
    elif t < POP + 0.3:
        r = sstep(STETH, STETH + 0.5, t)
        gd['fa_t'] = (lambda sk, r=r: (sk['sh'][0] + (0.85 - 0.05 * r) * sk['u'], sk['sh'][1] + (0.55 - 0.6 * r) * sk['u']))
        gd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
        gd['mouth'] = 'o'; gd['brow'] = 'up'; gd['pose'] = dict(STAND, head=0.1)
    elif t < HUG:
        r = sstep(POP + 0.3, POP + 0.6, t)
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
        gd['ba_t'] = (lambda sk, r=r: (sk['sh'][0] + lerp(0.45, -0.15, r) * sk['u'], sk['sh'][1] + lerp(0.7, 1.35, r) * sk['u']))
        gd['mouth'] = 'smile'; gd['brow'] = 'up'
    else:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] - 0.05 * sk['u']))
        gd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.15 * sk['u'], sk['sh'][1] + 1.35 * sk['u']))
        gd['mouth'] = 'smile'; gd['brow'] = 'up'; gd['eyes_closed'] = t > HUG + 0.6; gd['pose'] = dict(STAND, lean=0.05, head=-0.02)
    if t < 15.6: gd['mouth'] = 'smile' if t < 14.9 else 'flat'
    if t < 15.6 and t > 14.25: gd['brow'] = 'up' if t < 14.9 else 'sad'
    gd = alive(gd, t, 1); bd = alive(bd, t, 2)
    chair(ctx, 470)
    n = filed(t) + 8
    if t < 17.0: shoebox(ctx, BOXC[0], BOXC[1], n)
    gsk = draw_figure(ctx, gd)
    bsk = draw_figure(ctx, bd)
    # box in hands
    if 17.0 <= t < TAKE:
        hb, hf = bsk['hand_b'], bsk['hand_f']
        c = ((hb[0] + hf[0]) / 2, (hb[1] + hf[1]) / 2 - 10)
        if t < 17.4: c = lerp2(BOXC, c, sstep(17.0, 17.4, t))
        shoebox(ctx, c[0], c[1], n)
    elif t >= TAKE:
        hb, hf = gsk['hand_b'], gsk['hand_f']
        if t < STETH: c = ((hb[0] + hf[0]) / 2, (hb[1] + hf[1]) / 2 - 12)
        else: c = (hb[0] + (8 if t < POP + 0.3 else -6), hb[1] - (14 if t < POP + 0.3 else 4))
        lid = sstep(LID, LID + 0.35, t)
        shoebox(ctx, c[0], c[1], max(0, n - 10 * int(t > FAN)), lid=lid)
        cache['boxc'] = c
    # letter
    if t < TAKE - 0.2:
        h = gsk['hand_f']; la = 1 - sstep(TAKE - 0.5, TAKE - 0.2, t)
        sheet(ctx, h[0] + 6, h[1] - 40, 'letter', s=1.0, a=la, rot=0.05)
    # stethoscope
    if t >= STETH:
        if t < POP + 0.4:
            h = gsk['hand_f']
            r = sstep(STETH, STETH + 0.2, t)
            line(ctx, [(h[0] - 8, h[1] - 6), (h[0] - 16, h[1] - 26)], 4, hexc('#2a2a36'), r)
            line(ctx, [(h[0] + 6, h[1] - 6), (h[0] + 12, h[1] - 26)], 4, hexc('#2a2a36'), r)
            ctx.new_path(); ctx.move_to(h[0], h[1]); ctx.curve_to(h[0] - 30, h[1] + 40, h[0] + 30, h[1] + 50, h[0] + 6, h[1] + 72)
            ctx.set_line_width(5); setc(ctx, hexc('#2a2a36'), r); ctx.stroke()
            circle(ctx, h[0] + 6, h[1] + 80, 10, hexc('#c8ced8'), r); circle(ctx, h[0] + 6, h[1] + 80, 6, hexc('#9aa2b0'), r)
            tag(ctx, h[0] + 30, h[1] + 86, r)
            glow(ctx, h[0] + 30, h[1] + 86, 40, hexc('#ffe7a0'), 0.4 * r * (0.7 + 0.3 * math.sin(t * 6)))
        else:
            sh = gsk['sh']; u = gsk['u']
            p = (sh[0] + 0.12 * u, sh[1] + 0.75 * u)
            line(ctx, [(sh[0] - 0.12 * u, sh[1] - 0.05 * u), (sh[0] - 0.05 * u, sh[1] + 0.4 * u), p], 4, hexc('#2a2a36'))
            line(ctx, [(sh[0] + 0.18 * u, sh[1] - 0.02 * u), (sh[0] + 0.2 * u, sh[1] + 0.4 * u), p], 4, hexc('#2a2a36'))
            circle(ctx, p[0], p[1] + 6, 9, hexc('#c8ced8')); tag(ctx, p[0] + 18, p[1] + 10, 1.0, sc=0.7)
    # drawings fly out to the wall
    if t >= FAN:
        bc = cache.get('boxc', BOXC)
        for k, (gx_, gy_, rot) in enumerate(GAL):
            q = clamp((t - FAN - k * 0.13) / 0.8)
            if q <= 0: continue
            p = bez((bc[0], bc[1] - 20), (gx_, gy_ + 4 * math.sin(t * 1.5 + k)), eout(q), 120)
            kinds = ['nurse', 'nurse2', 'doodle']
            sheet(ctx, p[0], p[1], kinds[k % 3], s=lerp(0.35, 0.8, eout(q)), rot=rot * q + (1 - q) * 2.0)
            if t > POP: glow(ctx, p[0], p[1], 70, hexc('#ffe7a0'), 0.18 * sstep(POP, POP + 0.6, t))
    # cloud (still says maybe) – pops at POP
    if t > 15.0 and t < POP + 0.35:
        ca = sstep(15.0, 15.3, t)
        hx, hy = gsk['head']
        cx = hx + 10; cy = hy - gsk['hr'] - 78
        pop = sstep(POP, POP + 0.3, t)
        z_, ccx, _ = cam(t)
        cx = maybe_cloud(ctx, cx, cy, e[6], 38, ca, 1.0, pop=pop, lo=max(140, ccx - 540 / z_ + 15), hi=min(990, ccx + 540 / z_ - 15))
        if pop < 0.3: cloud_dots(ctx, gsk, cx, cy, ca * (1 - pop))
        cache['cloudc'] = (cx, cy)
    if t >= POP:
        cx, cy = cache.get('cloudc', (600, 1000))
        burst(ctx, cx, cy, (t - POP) / 0.8, 2.2)
        rnd = random.Random(9); dt = t - POP
        for k in range(40):
            vx = rnd.uniform(-260, 260); vy = rnd.uniform(-420, -120); c = ['#ffd27a', '#ff6b8b', '#6fd3ff', '#7ee08a', '#ffffff'][k % 5]
            x = cx + vx * dt; y = cy + vy * dt + 260 * dt * dt
            if y < FLOOR:
                ctx.save(); ctx.translate(x, y); ctx.rotate(dt * rnd.uniform(3, 9)); rect(ctx, -5, -3, 10, 6, hexc(c), clamp(1.6 - dt * 0.35)); ctx.restore()
    if t > HUG + 0.5:
        tear_drops(ctx, gsk, t - HUG - 0.5, rate=1.3); tear_drops(ctx, bsk, t - HUG - 0.8, rate=1.0)
    cache['bubbles'] = []
    if HUG + 0.15 < t < 25.0:
        cache['bubbles'].append((bsk['head'], ["I always knew."], sstep(HUG + 0.15, HUG + 0.3, t) * (1 - sstep(24.85, 25.0, t))))

def tag(ctx, x, y, a=1.0, sc=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    line(ctx, [(-24, -8), (-14, -4)], 2, hexc('#b08a3a'), a)
    rrect(ctx, -14, -14, 44, 26, 5, hexc('#e8c25a'), a)
    ctx.select_font_face(ANTON); ctx.set_font_size(18); ex = ctx.text_extents('YES')
    ctx.move_to(8 - ex[2] / 2 - ex[0], 6); setc(ctx, hexc('#5a3e10'), a); ctx.show_text('YES')
    ctx.restore()

def engraving(ctx, t):
    a = sstep(STETH + 0.3, STETH + 0.7, t) * (1 - sstep(24.6, 25.0, t))
    if a <= 0: return
    atext(ctx, "AT THE BOTTOM, ENGRAVED:", FW / 2, 330, 62, hexc('#ffffff'), a)
    b = sstep(STETH + 0.9, STETH + 1.3, t) * (1 - sstep(24.6, 25.0, t))
    atext(ctx, "MAYBE", 380, 455, 78, hexc('#9aa0ad'), b)
    s = sstep(STETH + 1.3, STETH + 1.6, t)
    if s > 0: line(ctx, [(285, 425), (285 + 190 * s, 425)], 9, hexc('#ff4a4a'), b)
    c = sstep(STETH + 1.7, STETH + 2.0, t) * (1 - sstep(24.6, 25.0, t))
    atext(ctx, "\u2192", 560, 452, 70, hexc('#ffffff'), c)
    atext(ctx, "YES", 730, 465, 100, hexc('#ffd27a'), c)

def frame(ctx, t, cache):
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.05, 0.04, 0.05); ctx.paint()
    i, e, s = era(t)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, t, i)
    desk(ctx, t, i)
    dresser(ctx)
    if i < 4:
        shoebox(ctx, BOXC[0], BOXC[1], filed(t))
        scene_young(ctx, t, i, e, s, cache)
    else:
        scene_2026(ctx, t, s, cache)
    if i == 3: pass
    if t > POP: warmglow(ctx, 680, 1150, 600, 0.12 * sstep(POP, POP + 1.0, t))
    if t > HUG + 0.4:
        for k in range(6):
            ph = ((t - HUG) * 0.35 + k / 6) % 1
            heart(ctx, 680 + 40 * math.sin(k * 2 + ph * 4), 1120 - ph * 230, 12, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(HUG + 0.4, HUG + 1.0, t))
    ctx.restore()
    for (tip, lines, a) in cache.get('bubbles', []):
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42)
    flash(ctx, t)
    # top band for captions
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.03, 0.02, 0.04, 0.9); gr.add_color_stop_rgba(0.78, 0.03, 0.02, 0.04, 0.72); gr.add_color_stop_rgba(1, 0.03, 0.02, 0.04, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # year labels
    for k, ee in enumerate(ERAS):
        a0 = ee[0]; a1 = a0 + (1.9 if k > 0 else 6.2)
        la = sstep(a0 + 0.05, a0 + 0.3, t) * (1 - sstep(a1, a1 + 0.25, t))
        if k == 0: la = 1 - sstep(a1, a1 + 0.25, t)
        label(ctx, ee[1], FW / 2, 740, 54, '#5a3a1a', la, bg='#ffe7b0')
    # captions
    captions(ctx, t, "SHE ADDED ONE WORD", "TO EVERY DREAM...", 0.0, 0.9, 4.2)
    captions(ctx, t, "HER BIG BROTHER", "KEPT EVERY ONE.", 4.6, 5.3, 6.3)
    captions(ctx, t, "THE \"MAYBE\" GREW WITH HER.", "HE NEVER SAID A WORD.", 6.9, 9.4, 13.6)
    captions(ctx, t, "SHE GOT IN.", "SHE STILL SAID MAYBE.", 14.4, 15.4, 17.9)
    captions(ctx, t, "HE'D KEPT EVERY DREAM", "SHE EVER THREW AWAY.", 18.3, 19.4, STETH - 0.2)
    engraving(ctx, t)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "SOMEONE BELIEVED IN YOU", "LONG BEFORE", "YOU DID.", "Tag your biggest believer.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
