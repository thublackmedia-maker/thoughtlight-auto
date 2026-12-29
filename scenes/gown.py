from kit import *

# THE GOWN FITS HIM – 1994: a 14-year-old hangs his school bag on a nail at a brick yard and starts
# carrying bricks so his little sisters can stay in school. 30 years of bricks, gloves pile up under the
# bag, his daughter grows up beside the wall. 2026 graduation: she crosses the stage, walks down into the
# hall, puts her cap and gown on him and gives him back the old school bag.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'gn', 15.0)
B_START = 7.6            # montage 2001 / 2010 / 2018
C_START = 12.6           # 2026 graduation hall
YEARS = [(B_START, '2001'), (9.27, '2010'), (10.93, '2018')]
# yard
FLOOR = 1320; POST_X = 195; NAIL_Y = 1150; GLOVE_Y = 1238
PILE_X = 760; WALL_X0, WALL_X1 = 340, 560
# hall
STAGE = 1150; HALL = 1400; STEP_X0, STEP_X1 = 860, 1010
DEAN_X = 520; DAD_X = 720; SEAT_Y = HALL - 62
DIPLOMA = 13.9; WALK_OFF = 14.8; STEPS0 = 15.9; STEPS1 = 16.8; ARRIVE = 17.6
DAD_UP = 17.75; CAP0 = 18.4; CAP1 = 19.0; GOWN0 = 18.9; GOWN1 = 19.5
BAG_OUT = 21.2; BAG_TAKE = 21.8; HUG = 23.4; THESIS_T = 24.8
BAGC = hexc('#2f6fd0'); BAGF = hexc('#8d97a6')
BRICK = hexc('#b5523b'); BRICK_D = hexc('#86372a')
DADC = hexc('#5a6270'); GIRLC = hexc('#b48ad6')
SIT = dict(lean=0.06, head=0.0, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))

def yidx(t):
    i = 0
    for k, (t0, _) in enumerate(YEARS):
        if t >= t0: i = k
    return i

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

# ------------------------------------------------------------------ props
def brick(ctx, x, y, w=34, h=15, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rect(ctx, -w / 2, -h / 2, w, h, BRICK, a); rect(ctx, -w / 2, h / 2 - 3, w, 3, BRICK_D, a); rect(ctx, -w / 2, -h / 2, w, 2, hexc('#d9785c'), a)
    ctx.restore()

def shoulder_bricks(ctx, sk, a=1.0, n=3):
    u, f = sk['u'], sk['f']; s = sk['sh']
    bx, by = s[0] - f * 0.05 * u, s[1] - 0.2 * u
    for i in range(n):
        brick(ctx, bx + f * 0.04 * u * (i % 2), by - i * 0.36 * u, 0.85 * u, 0.36 * u, a, rot=f * 0.08)

def schoolbag(ctx, x, y, s, fade=0.0, a=1.0, strap=True):
    """(x, y) = hanging point (top of strap)"""
    c = mixc(BAGC, BAGF, fade); cd = mixc(c, hexc('#000000'), 0.3)
    if strap:
        ctx.new_path(); ctx.move_to(x - 0.25 * s, y + 0.35 * s); ctx.curve_to(x - 0.2 * s, y - 0.05 * s, x + 0.2 * s, y - 0.05 * s, x + 0.25 * s, y + 0.35 * s)
        ctx.set_line_width(0.08 * s); setc(ctx, cd, a); ctx.stroke()
    rrect(ctx, x - 0.45 * s, y + 0.3 * s, 0.9 * s, 0.95 * s, 0.16 * s, c, a)
    rrect(ctx, x - 0.45 * s, y + 0.3 * s, 0.9 * s, 0.42 * s, 0.16 * s, cd, a)
    rrect(ctx, x - 0.08 * s, y + 0.62 * s, 0.16 * s, 0.12 * s, 0.03 * s, hexc('#e8c35a'), a)
    rrect(ctx, x - 0.3 * s, y + 0.9 * s, 0.6 * s, 0.25 * s, 0.06 * s, cd, a * 0.7)
    if fade > 0.3:
        for k in range(4): circle(ctx, x - 0.3 * s + k * 0.2 * s, y + 1.0 * s + 0.05 * s * (k % 2), 0.03 * s, hexc('#d8d0c0'), a * 0.6 * fade)

def glove(ctx, x, y, s, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    c = hexc('#c9a26b'); cd = hexc('#8f6c3e')
    rrect(ctx, -0.22 * s, 0, 0.44 * s, 0.5 * s, 0.12 * s, c, a)
    for k in range(4): rrect(ctx, -0.22 * s + k * 0.11 * s, 0.42 * s, 0.1 * s, 0.26 * s, 0.05 * s, c, a)
    rect(ctx, -0.22 * s, 0, 0.44 * s, 0.1 * s, cd, a)
    ctx.restore()

def diploma(ctx, x, y, s, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -0.55 * s, -0.11 * s, 1.1 * s, 0.22 * s, 0.1 * s, hexc('#fbf6e8'), a)
    rect(ctx, -0.06 * s, -0.12 * s, 0.12 * s, 0.24 * s, hexc('#c8323c'), a)
    ctx.restore()

def gown_cloth(ctx, x, y, s, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(-0.3 * s, -0.5 * s); ctx.line_to(0.3 * s, -0.5 * s); ctx.line_to(0.55 * s, 0.6 * s); ctx.line_to(-0.55 * s, 0.6 * s); ctx.close_path()
    setc(ctx, hexc('#0d0f16'), a); ctx.fill()
    line(ctx, [(0.1 * s, -0.48 * s), (0.18 * s, 0.4 * s)], 0.1 * s, hexc('#e3b23c'), a)
    ctx.restore()

# ------------------------------------------------------------------ yard (1994 and montage)
def wall_rows(t):
    if t < B_START: return 4 + int(sstep(5.7, 6.0, t))
    return [12, 18, 18][yidx(t)]

def yard(ctx, t):
    b = t >= B_START; yi = yidx(t) if b else -1
    sky0 = ['#f2a65a', '#f5b86e', '#e8a36a', '#d99a7a'][yi + 1]; sky1 = ['#fde3b0', '#fdebc4', '#fbe0b8', '#f5d6bc'][yi + 1]
    vgrad(ctx, 0, 1200, hexc(sky0), hexc(sky1), -600, 1700)
    circle(ctx, 760, 930, 60, hexc('#fff1c8'), 0.9); glow(ctx, 760, 930, 200, hexc('#fff1c8'), 0.35)
    # far hills + town
    ctx.new_path(); ctx.move_to(-400, 1190)
    for i in range(12): ctx.line_to(-400 + i * 170, 1150 + 30 * math.sin(i * 1.7))
    ctx.line_to(1700, 1200); ctx.line_to(-400, 1200); ctx.close_path(); setc(ctx, hexc('#c98d63'), 0.6); ctx.fill()
    if not b:   # the school on the hill, where his sisters go
        sx, sy = 880, 1172
        rect(ctx, sx - 70, sy - 70, 140, 70, hexc('#f2e6d0')); ctx.new_path(); ctx.move_to(sx - 82, sy - 70); ctx.line_to(sx, sy - 112); ctx.line_to(sx + 82, sy - 70); ctx.close_path(); setc(ctx, hexc('#a3453a')); ctx.fill()
        for k in range(3): rect(ctx, sx - 52 + k * 40, sy - 52, 22, 22, hexc('#7fb6e8'))
        line(ctx, [(sx, sy - 112), (sx, sy - 160)], 3, hexc('#5a3e28')); rect(ctx, sx, sy - 160, 28, 18, hexc('#e8483c'))
    else:
        for k, (x, h) in enumerate([(760, 160), (900, 230), (1040, 190)]):
            if yi >= 1 or k == 1:
                rect(ctx, x - 50, 1190 - h, 100, h, hexc('#a7836a'), 0.55)
                for r in range(h // 40):
                    for c in range(2): rect(ctx, x - 30 + c * 40, 1190 - h + 15 + r * 40, 18, 18, hexc('#fde3b0'), 0.5)
    # ground
    vgrad(ctx, 1190, FLOOR, hexc('#c49a6c'), hexc('#a97c52'), -600, 1700)
    vgrad(ctx, FLOOR, 2300, hexc('#9a6e46'), hexc('#6e4a2c'), -600, 1700)
    rnd = random.Random(3)
    for i in range(30): circle(ctx, rnd.uniform(-100, 1200), rnd.uniform(FLOOR + 20, 1900), rnd.uniform(3, 8), hexc('#5a3a22'), 0.35)
    # foreground: sand heap, shovel, loose bricks, a wheelbarrow
    ctx.new_path(); ctx.move_to(120, 1560); ctx.curve_to(200, 1440, 330, 1430, 420, 1560); ctx.close_path(); setc(ctx, hexc('#d8b27a')); ctx.fill()
    line(ctx, [(330, 1450), (395, 1555)], 7, hexc('#7a5434')); ctx.new_path(); ctx.move_to(310, 1420); ctx.line_to(350, 1405); ctx.line_to(345, 1455); ctx.close_path(); setc(ctx, hexc('#8a8f98')); ctx.fill()
    for (bx, by, r) in [(520, 1470, 0.2), (560, 1478, -0.1), (900, 1520, 0.3), (180, 1650, -0.2), (620, 1700, 0.1)]:
        brick(ctx, bx, by, 46, 20, rot=r)
    wx, wy = 820, 1640
    ctx.new_path(); ctx.move_to(wx - 120, wy - 80); ctx.line_to(wx + 60, wy - 80); ctx.line_to(wx + 30, wy - 10); ctx.line_to(wx - 100, wy - 10); ctx.close_path(); setc(ctx, hexc('#4f7a8a')); ctx.fill()
    for k in range(3): brick(ctx, wx - 80 + k * 46, wy - 92, 44, 20)
    line(ctx, [(wx + 50, wy - 70), (wx + 190, wy - 40)], 8, hexc('#5a3e28')); line(ctx, [(wx - 100, wy - 10), (wx - 110, wy + 30)], 7, hexc('#3a3a3a'))
    circle(ctx, wx + 20, wy + 6, 26, hexc('#2a2a2a')); circle(ctx, wx + 20, wy + 6, 9, hexc('#9a9a9a'))
    # the growing wall
    rows = wall_rows(t)
    for r in range(rows):
        y = FLOOR - 8 - r * 17
        off = 17 if r % 2 else 0
        x = WALL_X0 - off
        while x < WALL_X1:
            x0 = max(x, WALL_X0); x1 = min(x + 34, WALL_X1)
            if x1 - x0 > 4: brick(ctx, (x0 + x1) / 2, y, x1 - x0 - 1.5, 15)
            x += 34
    if rows >= 12:   # a window frame
        rect(ctx, 400, FLOOR - 160, 70, 70, hexc('#3a2a20')); rect(ctx, 406, FLOOR - 154, 58, 58, hexc('#9fcfee'))
    if b and yi >= 1:   # roof
        top = FLOOR - 8 - rows * 17 + 8
        ctx.new_path(); ctx.move_to(WALL_X0 - 30, top); ctx.line_to((WALL_X0 + WALL_X1) / 2, top - 110); ctx.line_to(WALL_X1 + 30, top); ctx.close_path()
        setc(ctx, hexc('#6e3a2e')); ctx.fill()
    # brick pile
    for r, n in enumerate([6, 5, 4, 3]):
        for k in range(n): brick(ctx, PILE_X - (n - 1) * 18 + k * 36, FLOOR - 8 - r * 16, 34, 15)
    # post with nails
    rect(ctx, POST_X - 11, NAIL_Y - 120, 22, FLOOR - NAIL_Y + 120, hexc('#7a5434')); rect(ctx, POST_X - 11, NAIL_Y - 120, 6, FLOOR - NAIL_Y + 120, hexc('#9a714a'))
    circle(ctx, POST_X, NAIL_Y, 4, hexc('#3a3a3a')); circle(ctx, POST_X, GLOVE_Y, 4, hexc('#3a3a3a'))
    ng = [1, 3, 6, 9][yi + 1]
    for k in range(ng): glove(ctx, POST_X - 14 + (k % 3) * 12, GLOVE_Y - 2 + (k // 3) * 9, 46, 1.0, rot=-0.25 + 0.2 * (k % 3))
    circle(ctx, POST_X, GLOVE_Y, 4, hexc('#3a3a3a'))

def bag_on_nail(t):
    return t > 0.75

def yard_people(ctx, t, bubbles, M, z):
    fade = [0.0, 0.25, 0.5, 0.75][(yidx(t) + 1) if t >= B_START else 0]
    teen_holding = False
    if t < B_START:
        # ---- 1994: the boy
        u = 40; hair = ('short', hexc('#2a1a10'))
        if t < 1.1:
            x, f, pose = 250, -1, dict(STAND, head=0.05)
        elif t < 2.4:
            x = kf(t, [(1.1, 250), (2.4, 700)]); f = 1; pose = walk_pose(t * 6.5, amp=0.7)
        elif t < 2.8:
            x, f = 700, 1; pose = dict(STAND, lean=0.35 * math.sin(math.pi * (t - 2.4) / 0.4))
        elif t < 3.6:
            x = kf(t, [(2.8, 700), (3.6, 610)]); f = -1; pose = walk_pose(t * 6, amp=0.5)
        elif t < 5.6:
            x, f, pose = 610, -1, dict(STAND)
        elif t < 6.1:
            x, f, pose = kf(t, [(5.6, 610), (5.9, 585)]), -1, dict(STAND, lean=0.12)
        else:
            x = kf(t, [(6.1, 585), (7.6, 700)]); f = 1; pose = walk_pose(t * 6.5, amp=0.7)
        # little sisters walk to school behind him
        sx = kf(t, [(2.2, -80), (6.9, 1160)])
        if 2.2 < t < 6.9:
            for j, (dx, col) in enumerate([(0, '#e86a8a'), (-46, '#f2b33a')]):
                d = fig(sx + dx, FLOOR - 26, 29, 1, walk_pose(t * 7 + j, amp=0.6), t, 5 + j, coat=hexc(col), skirt=True, skirt_len=0.2,
                        hair=('pony', hexc('#2a1a10')), headr=1.12, brow='up')
                d['back'] = (lambda c_: lambda ctx, sk: rrect(ctx, sk['sh'][0] - sk['f'] * 0.62 * sk['u'], sk['sh'][1] - 0.05 * sk['u'], 0.42 * sk['u'], 0.62 * sk['u'], 0.12 * sk['u'], c_))(hexc('#3b6fd0') if j == 0 else hexc('#3aa07a'))
                if 4.0 < t < 5.6 and j == 0:
                    d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.3 * sk['u'], sk['sh'][1] - (1.25 + 0.2 * math.sin(t * 10)) * sk['u']))
                    d['f'] = 1; d['mouth'] = 'o'
                draw_figure(ctx, d)
        carrying = 2.8 <= t < 5.75
        if 3.6 <= t < 5.6: f = 1 if sx > x else -1
        d = fig(x, FLOOR, u, f, pose, t, 1, hair=hair, headr=1.12, brow='flat', mouth='smile' if 3.9 < t < 5.6 else 'flat')
        d['coat'] = hexc('#e8e2d0'); d['skirt'] = False
        if t < 1.1:
            d['fa_t'] = (lambda sk: (POST_X + 10, NAIL_Y + (8 if t > 0.75 else 30)))
        if carrying:
            d['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.12 * sk['u'], sk['sh'][1] - 0.3 * sk['u']))
            if 3.9 < t < 5.4:
                d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.35 * sk['u'], sk['sh'][1] - (1.2 + 0.2 * math.sin(t * 11)) * sk['u']))
        if 5.6 <= t < 6.1:
            d['fa_t'] = (lambda sk: (WALL_X1 - 30, FLOOR - 80)); d['ba_t'] = (lambda sk: (WALL_X1 - 20, FLOOR - 84))
        sk = draw_figure(ctx, d)
        if carrying: shoulder_bricks(ctx, sk)
        if 5.6 <= t < 5.75: brick(ctx, WALL_X1 - 26, FLOOR - 84, 34, 15)
        if t < 0.75:
            h = sk['hand_f']; schoolbag(ctx, h[0], h[1] - 4, 54, 0.0)
        if 3.9 < t < 5.4:
            a = sstep(3.9, 4.05, t) * (1 - sstep(5.25, 5.4, t))
            bubbles.append((sk['head'], ["Study hard!"], a, False))
    else:
        yi = yidx(t); t0 = YEARS[yi][0]; k = t - t0
        u = [48, 52, 54][yi]; hair = ('short', hexc(['#2a1a10', '#4a4040', '#9a9aa0'][yi]))
        # dad carries bricks to the wall in every year
        if yi < 2:
            x = kf(k, [(0, 720), (1.6, 600)]); f = -1; pose = walk_pose(t * 5.5, amp=0.55)
        else:
            x = 590; f = -1; pose = dict(STAND, lean=0.08)
        d = fig(x, FLOOR, u, f, pose, t, 2, hair=hair, hat='work', coat=hexc('#6f7a86'), brow='flat', mouth='flat')
        if yi < 2:
            d['ba_t'] = (lambda sk: (sk['sh'][0] - sk['f'] * 0.12 * sk['u'], sk['sh'][1] - 0.3 * sk['u']))
        else:
            d['fa_t'] = (lambda sk: (WALL_X1 - 10, FLOOR - 8 - 17 * 17 + 6 * math.sin(t * 6)))
        if yi == 1 and k > 0.9:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.9 * sk['u'], sk['sh'][1] + 0.1 * sk['u'])); d['mouth'] = 'smile'
        # 2010: his little girl reads on the brick pile
        if yi == 1:
            g = fig(PILE_X - 40, FLOOR, 28, -1, dict(SIT), t, 7, hip=(PILE_X - 40, FLOOR - 70), coat=hexc('#f08ab0'), skirt=True, skirt_len=0.2,
                    hair=('pony', hexc('#2a1a10')), headr=1.15, brow='up', mouth='smile')
            g['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.75 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
            g['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] + 0.45 * sk['u']))
            gsk = draw_figure(ctx, g)
            h = gsk['hand_f']
            rrect(ctx, h[0] - 22, h[1] - 18, 22, 28, 3, hexc('#ffffff')); rrect(ctx, h[0], h[1] - 18, 22, 28, 3, hexc('#f4f0e2'))
            line(ctx, [(h[0], h[1] - 18), (h[0], h[1] + 10)], 2, hexc('#c04040'))
        sk = draw_figure(ctx, d)
        if yi < 2: shoulder_bricks(ctx, sk)
        else: brick(ctx, sk['hand_f'][0] + 6, sk['hand_f'][1] + 4, 34, 15)
        # 2018: the teenage daughter looks at his old bag on the nail
        if yi == 2:
            tg = fig(277, FLOOR, 44, -1, dict(STAND, head=0.04), t, 8, coat=hexc('#ffffff'), skirt=True, skirt_len=0.25, hair=('pony', hexc('#2a1a10')),
                     brow='up', mouth='flat')
            tg['coat'] = hexc('#eef2f8')
            tg['fa_t'] = (lambda sk: (POST_X + 22, NAIL_Y + 34))
            tg['back'] = (lambda ctx, sk: rrect(ctx, sk['sh'][0] + 0.18 * sk['u'], sk['sh'][1] + 0.05 * sk['u'], 0.4 * sk['u'], 0.55 * sk['u'], 0.08 * sk['u'], hexc('#3a5fa0')))
            tsk = draw_figure(ctx, tg)
            if k > 0.5:
                a = sstep(0.5, 0.65, k)
                bubbles.append((tsk['head'], ["Was this yours?"], a, False))
    if bag_on_nail(t) and not teen_holding:
        schoolbag(ctx, POST_X, NAIL_Y - 4, 54, fade)

# ------------------------------------------------------------------ graduation hall 2026
def hall(ctx, t):
    vgrad(ctx, 300, STAGE, hexc('#1a2350'), hexc('#2c3a74'), -600, 1700)
    for k in range(9):
        x = -60 + k * 150
        rect(ctx, x, 560, 16, STAGE - 560, hexc('#24306a'), 0.8)
    # banner
    rect(ctx, 110, 985, 360, 72, hexc('#7a1f2e')); rect(ctx, 110, 985, 360, 6, hexc('#e3b23c')); rect(ctx, 110, 1051, 360, 6, hexc('#e3b23c'))
    atext(ctx, "CLASS OF 2026", 290, 1040, 44, hexc('#ffe9b0'))
    # garlands of little lights
    for k in range(24):
        x = -40 + k * 50; y = 950 + 16 * math.sin(k * 0.9)
        circle(ctx, x, y, 5, hexc('#ffd27a'), 0.6 + 0.3 * math.sin(t * 3 + k)); glow(ctx, x, y, 22, hexc('#ffd27a'), 0.25)
    # podium
    rrect(ctx, 640, STAGE - 120, 90, 120, 8, hexc('#5a3a22')); rect(ctx, 630, STAGE - 128, 110, 14, hexc('#7a5434'))
    # stage
    rect(ctx, -200, STAGE, STEP_X0 + 200, 16, hexc('#b07a46'))
    rect(ctx, -200, STAGE + 16, STEP_X0 + 200, HALL - STAGE - 16, hexc('#4a2e1a'))
    for k in range(5):
        y = STAGE + k * 50; x = STEP_X0 + k * 30
        rect(ctx, x, y, 2000, 50, hexc('#5a3a22')); rect(ctx, x, y, 2000, 10, hexc('#b07a46'))
    vgrad(ctx, HALL, 2400, hexc('#141a33'), hexc('#070912'), -600, 1700)

def step_ground(x):
    if x <= STEP_X0: return STAGE
    if x >= STEP_X1: return HALL
    k = int((x - STEP_X0) / 30)
    return STAGE + (k + 1) * 50

def crowd(ctx, t, front):
    rise = sstep(GOWN1 + 0.2, GOWN1 + 1.2, t)
    rnd = random.Random(11)
    if front:   # front-row neighbours (backs), left of dad
        for i, x in enumerate([230, 340, 450, 560]):
            y = HALL - 150 - 22 * rise
            rrect(ctx, x - 36, y + 26, 72, 120 + 22 * rise, 24, hexc('#262c4c')); circle(ctx, x, y, 28, hexc('#262c4c'))
            ctx.new_path(); ctx.arc(x, y, 28, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#8a96d0'), 0.6); ctx.stroke()
            if rise > 0.3:
                for s in (-1, 1):
                    ph = math.sin(t * 9 + i + s)
                    line(ctx, [(x + s * 26, y + 40), (x + s * (22 + 6 * ph), y - 40)], 9, hexc('#262c4c'), rise)
        return
    for row, (y, r, dark) in enumerate([(1580, 36, '#232844'), (1740, 42, '#1c2038'), (1910, 48, '#161a2c')]):
        for k in range(10):
            x = 40 + k * 118 + (59 if row % 2 else 0) + rnd.uniform(-10, 10)
            yy = y - 24 * rise * (0.6 + 0.4 * ((k + row) % 2))
            rrect(ctx, x - r * 1.4, yy + 10, r * 2.8, 200, r, hexc(dark)); circle(ctx, x, yy, r, hexc(dark))
            ctx.new_path(); ctx.arc(x, yy, r, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#6f7ab0'), 0.5); ctx.stroke()
            if rise > 0.3 and (k + row) % 2 == 0:
                ph = math.sin(t * 8 + k)
                line(ctx, [(x + r, yy + 30), (x + r + 6 * ph, yy - 50)], 10, hexc(dark), rise)
                line(ctx, [(x - r, yy + 30), (x - r - 6 * ph, yy - 50)], 10, hexc(dark), rise)

def chairs(ctx):
    for x in [230, 340, 450, 560, DAD_X]:
        rrect(ctx, x - 38, HALL - 66, 76, 14, 6, hexc('#3a2a48'))
        rect(ctx, x - 34, HALL - 54, 6, 54, hexc('#2a1e36')); rect(ctx, x + 28, HALL - 54, 6, 54, hexc('#2a1e36'))
    rrect(ctx, DAD_X - 50, HALL - 160, 12, 104, 5, hexc('#3a2a48'))

def daughter_pos(t):
    if t < DIPLOMA - 0.2:
        x = kf(t, [(C_START, 120), (DIPLOMA - 0.2, 440)]); return x, STAGE, 1, True
    if t < WALK_OFF: return 440, STAGE, 1, False
    if t < STEPS0:
        x = kf(t, [(WALK_OFF, 440), (STEPS0, STEP_X0 - 10)]); return x, STAGE, 1, True
    if t < STEPS1:
        x = lerp(STEP_X0 - 10, STEP_X1 + 10, (t - STEPS0) / (STEPS1 - STEPS0)); return x, step_ground(x), 1, True
    if t < ARRIVE:
        x = kf(t, [(STEPS1, STEP_X1 + 10), (ARRIVE, 840)]); return x, HALL, -1, True
    if t < HUG: return 840, HALL, -1, False
    x = kf(t, [(HUG, 840), (HUG + 0.6, 800)]); return x, HALL, -1, t < HUG + 0.6

def hall_people(ctx, t, bubbles, cache):
    # dean
    dn = fig(DEAN_X, STAGE, 50, -1, dict(STAND), t, 4, gown=True, hat='grad', hair=('short', GREY), glasses=True, mouth='smile', brow='up')
    if DIPLOMA - 0.6 < t < DIPLOMA + 0.4:
        dn['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    elif DIPLOMA + 0.4 <= t < WALK_OFF + 0.4:
        dn['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] - (0.9 + 0.15 * math.sin(t * 9)) * sk['u']))
    dsk = draw_figure(ctx, dn)
    if t < DIPLOMA: diploma(ctx, dsk['hand_f'][0], dsk['hand_f'][1], 44)
    # daughter
    x, g, f, walking = daughter_pos(t)
    has_gown = t < GOWN0; has_cap = t < CAP0
    pose = walk_pose(t * 6, amp=0.55, climb=0.4 if STEPS0 < t < STEPS1 else 0.0) if walking else dict(STAND)
    gd = fig(x, g, 50, f, pose, t, 6, hair=('pony', hexc('#2a1a10')), headr=1.05, brow='up', mouth='smile')
    if has_gown: gd['gown'] = True
    else: gd['coat'] = GIRLC; gd['skirt'] = True; gd['skirt_len'] = 0.28
    if has_cap: gd['hat'] = 'grad'
    holding_bag = BAG_OUT <= t < BAG_TAKE
    if t < BAG_OUT:   # the 1994 bag on her shoulder all along
        gd['back'] = (lambda ctx, sk: schoolbag(ctx, sk['sh'][0] - sk['f'] * 0.32 * sk['u'], sk['sh'][1] + 0.05 * sk['u'], 0.78 * sk['u'], 0.7))
    if DIPLOMA - 0.2 <= t < WALK_OFF:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.35 * sk['u'])) if t < DIPLOMA + 0.3 else \
            (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - 1.3 * sk['u']))
    if CAP0 - 0.2 < t < CAP0 + 0.2:
        gd['fa_t'] = (lambda sk: (sk['head'][0] + 0.1 * sk['u'], sk['head'][1] - 0.6 * sk['u']))
    if GOWN0 - 0.1 < t < GOWN1:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.1 * sk['u'], sk['sh'][1] - 0.5 * sk['u']))
        gd['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.9 * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
    if holding_bag:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.2 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    if t >= HUG + 0.3:
        gd['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 1.05 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
        gd['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.95 * sk['u'], sk['sh'][1] + 0.25 * sk['u']))
        gd['eyes_closed'] = True; gd['brow'] = 'sad'
    gsk = draw_figure(ctx, gd)
    if DIPLOMA <= t < GOWN0 - 0.1:
        h = gsk['hand_f'] if t < WALK_OFF else gsk['hand_b']
        diploma(ctx, h[0], h[1], 44, rot=0.0 if t < WALK_OFF else 1.2)
    if holding_bag:
        h = gsk['hand_f']; schoolbag(ctx, h[0], h[1] - 6, 0.78 * 50, 0.7)
    cache['girl'] = gsk
    if GOWN1 + 0.2 < t < 21.4:
        a = sstep(GOWN1 + 0.2, GOWN1 + 0.35, t) * (1 - sstep(21.25, 21.4, t))
        bubbles.append((gsk['head'], ["It was always", "yours, Dad."], a, False))

def dad_hall(ctx, t, bubbles, cache):
    u = 54; hair = ('short', hexc('#a4a4aa'))
    gowned = t >= GOWN1; capped = t >= CAP1
    standing = t >= DAD_UP
    if not standing:
        d = fig(DAD_X, HALL, u, 1, dict(SIT), t, 3, hip=(DAD_X, SEAT_Y), hair=hair, brow='up', mouth='smile')
        if DIPLOMA + 0.2 < t < WALK_OFF + 0.8:   # clapping for her
            gap = 0.15 + 0.15 * abs(math.sin(t * 9))
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + (0.8 - gap) * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
        if t > STEPS0: d['mouth'] = 'o' if t > ARRIVE - 0.5 else 'smile'
    else:
        k = t - DAD_UP
        x = DAD_X if t < HUG else kf(t, [(HUG, DAD_X), (HUG + 0.6, 745)])
        hs = skeleton(dict(x=x, ground=HALL, u=u, f=1, pose=dict(STAND)))['hip']
        pose = lerp_pose(SIT, dict(STAND), eio(k / 0.45)) if k < 0.45 else dict(STAND, head=0.05)
        if HUG < t < HUG + 0.6: pose = walk_pose(t * 5, amp=0.3)
        d = fig(x, HALL, u, 1, pose, t, 3, hair=hair, brow='sad' if t > GOWN1 else 'up', mouth='o' if t < GOWN1 + 0.6 else 'smile')
        if k < 0.45: d['hip'] = (x, lerp(SEAT_Y, hs[1], eio(k / 0.45)))
        if BAG_TAKE <= t < HUG + 0.3:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.35 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
        elif GOWN1 + 0.6 < t < BAG_TAKE - 0.3:   # hand to his face
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
        if t >= HUG + 0.3:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.0 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 1.05 * sk['u']))
            d['eyes_closed'] = True
    if gowned: d['gown'] = True
    else: d['coat'] = DADC; d['vest'] = True
    if capped: d['hat'] = 'grad'
    sk = draw_figure(ctx, d)
    if not gowned:   # work gloves in his back pocket
        hp = sk['hip']; glove(ctx, hp[0] - 0.28 * u, hp[1] - 0.15 * u, 0.7 * u, 1.0, rot=0.5)
    if t >= BAG_TAKE:
        if t < HUG + 0.3: h = sk['hand_f']; schoolbag(ctx, h[0], h[1] - 8, 0.78 * u, 0.7)
        else: h = sk['hand_b']; schoolbag(ctx, h[0], h[1] - 6, 0.78 * u, 0.7)
    if t > GOWN1 + 0.3: tear_drops(ctx, sk, t - GOWN1 - 0.3, rate=1.4)
    if GOWN1 - 0.05 < t < GOWN1 + 0.9: burst(ctx, sk['sh'][0], sk['sh'][1] + 0.4 * u, (t - GOWN1 + 0.05) / 0.95, 1.6)
    cache['dad'] = sk
    if BAG_TAKE + 0.2 < t < HUG:
        a = sstep(BAG_TAKE + 0.2, BAG_TAKE + 0.35, t) * (1 - sstep(HUG - 0.15, HUG, t))
        bubbles.append((sk['head'], ["My school bag..."], a, False))

def flying(ctx, t, cache):
    g = cache.get('girl'); d = cache.get('dad')
    if not g or not d: return
    if CAP0 <= t < CAP1:
        q = eio((t - CAP0) / (CAP1 - CAP0))
        A = (g['head'][0], g['head'][1] - g['hr'] * 0.95); B = (d['head'][0], d['head'][1] - d['hr'] * 0.95)
        p = bez(A, B, q, 140)
        draw_mortar(ctx, p[0], p[1], lerp(g['hr'], d['hr'], q), 1, 1.0, ang=math.sin(q * 6.283) * 0.4)
    if GOWN0 <= t < GOWN1:
        q = eio((t - GOWN0) / (GOWN1 - GOWN0))
        A = (g['sh'][0] + g['f'] * 0.9 * g['u'], g['head'][1] - 1.2 * g['u']); B = (d['sh'][0], d['sh'][1] + 0.5 * d['u'])
        p = bez(A, B, q, 200)
        gown_cloth(ctx, p[0], p[1] + 0.4 * 54, 1.2 * 54, 1.0, rot=-0.5 * math.sin(math.pi * q))

# ------------------------------------------------------------------ camera
CAM_Y = [(0, 1.45, 520, 1135), (7.5, 1.5, 520, 1135)]
CAM_B = [(B_START, 1.45, 520, 1135), (C_START, 1.5, 510, 1135)]
CAM_C = [(C_START, 1.2, 430, 1200), (15.4, 1.2, 600, 1210), (17.0, 1.4, 790, 1230), (18.2, 1.6, 790, 1235),
         (24.5, 1.6, 790, 1235), (26.0, 1.3, 700, 1255), (30, 1.25, 700, 1255)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    if t < B_START: z, cx, cy = cam(CAM_Y, t)
    elif t < C_START: z, cx, cy = cam(CAM_B, t)
    else: z, cx, cy = cam(CAM_C, t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    bubbles = []
    if t < C_START:
        yard(ctx, t)
        yard_people(ctx, t, bubbles, M, z)
        warmglow(ctx, 760, 930, 600, 0.10)
    else:
        hall(ctx, t)
        warmglow(ctx, 540, STAGE - 120, 520, 0.12)
        crowd(ctx, t, True)
        chairs(ctx)
        hall_people(ctx, t, bubbles, cache)
        dad_hall(ctx, t, bubbles, cache)
        flying(ctx, t, cache)
        crowd(ctx, t, False)
        if t > GOWN1:
            a = sstep(GOWN1, GOWN1 + 1.0, t)
            warmglow(ctx, 790, HALL - 120, 360, 0.18 * a)
            for k in range(10):
                ph = ((t - GOWN1) * 0.25 + k / 10) % 1
                sx = 640 + (k * 53) % 320 + 20 * math.sin(t + k); sy = HALL - 40 - ph * 360
                star(ctx, sx, sy, 7 * (1 - ph), hexc('#ffe9a8'), a * (1 - ph))
    ctx.restore()
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    # scene-change dips
    for tc in (B_START, C_START):
        d_ = abs(t - tc)
        if d_ < 0.3:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 0.6 * (1 - d_ / 0.3)); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # year labels
    if t < B_START:
        label(ctx, "1994", FW / 2, 560, 46, '#ffe9b0', sstep(0.0, 0.3, t) * (1 - sstep(B_START - 0.3, B_START, t)))
    elif t < C_START:
        yi = yidx(t); t0 = YEARS[yi][0]; t1 = YEARS[yi + 1][0] if yi < 2 else C_START
        label(ctx, YEARS[yi][1], FW / 2, 560, 46, '#ffe9b0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)))
    # captions (top band)
    captions(ctx, t, "HE LEFT SCHOOL AT 14...", "...SO HIS SISTERS COULD STAY.", 0.0, 1.2, 7.1)
    captions(ctx, t, "HE NEVER WENT BACK.", "BUT HE KEPT THE BAG.", B_START + 0.2, B_START + 1.1, C_START - 0.5)
    captions(ctx, t, "2026. HER GRADUATION.", "HE CAME STRAIGHT FROM WORK.", C_START + 0.2, C_START + 1.1, 15.4)
    a = sstep(15.9, 16.3, t) * (1 - sstep(17.9, 18.3, t))
    atext(ctx, "SHE DIDN'T GO BACK", FW / 2, 330, 64, hexc('#ffffff'), a)
    atext(ctx, "TO HER SEAT.", FW / 2, 420, 64, hexc('#ffffff'), a)
    captions(ctx, t, "SHE PUT HER GOWN...", "...ON HIM.", 18.5, 19.3, 24.2)
    if t > THESIS_T:
        thesis(ctx, t, THESIS_T, "THIS DEGREE", "HAS TWO NAMES", "ON IT.", "Tag who gave up a dream for yours.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
