from kit import *

# MARRY ME AGAIN – 1966: too poor for a ring, a young groom ties a red thread around his bride's finger
# ("One day, a real one."). Sixty years of kitchens (baby, homework, a radio dance, an old window seat) –
# the thread never comes off, she re-ties it when it frays. 2026: the grandkids secretly light up the
# yard, an old car pulls in, and the 88-year-old groom kneels with a real ring. It slides on beside the thread.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'mg', 15.0)
FLOOR = 1400
POCKET = 1.6          # he finds nothing in his pocket
SPOOL = 2.1           # red spool comes out
TIE0, TIE1 = 2.5, 3.6 # thread winds around her finger
MONT = 6.6
ERAS = [6.6, 8.3, 10.0, 11.7]
YEARS = ['1971', '1985', '2002', '2019']
YARD = 13.4
GRANDMA_OUT = 15.2
CAR_IN = 16.3
CAR_STOP = 17.4
STEP_OUT = 17.6
REACH = 19.4
KNEEL = 19.6
CARD = 20.8
RING0, RING1 = 21.3, 22.4
BACK = 23.6
THESIS = 25.2
HIMC = hexc('#c9b48a'); DRESS = hexc('#f4efe4')
HER_H = hexc('#5a3422'); HIS_H = hexc('#2a1a12')
RED = hexc('#e0263a')

def fig(x, ground, u, f, coat, hair, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

KNEELP = dict(lean=0.06, head=0.12, bl=(-0.05, 1.55), fl=(1.45, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def thread_ring(ctx, h, u, a=1.0, prog=1.0, glow_a=0.0, frayed=0.0, t=0.0):
    """the red thread tied around her hand (drawn as a small red band + bow tails)"""
    if a <= 0: return
    x, y = h; r = 0.17 * u
    if glow_a > 0: glow(ctx, x, y, 2.6 * r + 3 * math.sin(t * 4), hexc('#ff4a5a'), glow_a * a)
    ctx.new_path(); ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * prog); ctx.set_line_width(max(2.5, 0.07 * u)); setc(ctx, RED, a); ctx.stroke()
    if prog >= 1:
        for s in (-1, 1):
            line(ctx, [(x + r * 0.2, y + r), (x + r * (0.5 + 0.4 * s * 0.5) + s * 0.1 * u, y + r + 0.22 * u)], max(2, 0.05 * u), RED, a)
        if frayed > 0:
            for k in range(3):
                line(ctx, [(x + r * 0.4, y + r + 0.1 * u), (x + r * 0.4 + (k - 1) * 0.08 * u, y + r + (0.3 + 0.05 * k) * u)], max(1.2, 0.02 * u), RED, a * frayed * 0.8)

def veil(ctx, sk, a):
    hx, hy = sk['head']; hr = sk['hr']
    for k in range(6):
        ang = math.pi * (1.15 + 0.7 * k / 5)
        circle(ctx, hx + math.cos(ang) * hr * 0.95, hy + math.sin(ang) * hr * 0.95, hr * 0.2, hexc(['#ffd27a', '#ffffff', '#ff9fb8'][k % 3]), a)

def bow_tie(ctx, sk, a, col='#141414'):
    sh = sk['sh']; u = sk['u']
    x, y = sh[0] + sk['f'] * 0.1 * u, sh[1] + 0.08 * u
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 0.15 * u, y - 0.08 * u); ctx.line_to(x - 0.15 * u, y + 0.08 * u); ctx.close_path()
    ctx.move_to(x, y); ctx.line_to(x + 0.15 * u, y - 0.08 * u); ctx.line_to(x + 0.15 * u, y + 0.08 * u); ctx.close_path(); setc(ctx, hexc(col), a); ctx.fill()

def cane(ctx, sk, ground, a=1.0):
    h = sk['hand_b']; line(ctx, [h, (h[0] + sk['f'] * 8, ground)], 5, hexc('#5a3e28'), a)
    ctx.new_path(); ctx.arc(h[0] - sk['f'] * 8, h[1], 8, math.pi, 2 * math.pi); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28'), a); ctx.stroke()

def bouquet(ctx, h, a=1.0, s=1.0):
    x, y = h
    for k, c in enumerate(['#ff7a9a', '#ffd27a', '#ffffff', '#ff9fb8', '#e0263a']):
        ang = -math.pi / 2 + (k - 2) * 0.45
        line(ctx, [(x, y), (x + math.cos(ang) * 22 * s, y + math.sin(ang) * 22 * s)], 2.5, hexc('#3f7a3a'), a)
        circle(ctx, x + math.cos(ang) * 26 * s, y + math.sin(ang) * 26 * s, 8 * s, hexc(c), a)

# ------------------------------------------------------------------ 1966 village wedding
def village(ctx, t):
    vgrad(ctx, -400, 1150, hexc('#f6dcae'), hexc('#f2c98e'), -300, 1400)
    for (bx, by, r) in [(150, 1150, 260), (520, 1170, 320), (950, 1150, 280)]:
        ctx.new_path(); ctx.arc(bx, by, r, math.pi, 2 * math.pi); setc(ctx, hexc('#b9b07a'), 0.8); ctx.fill()
    vgrad(ctx, 1150, FLOOR + 600, hexc('#a3a85e'), hexc('#7d8a44'), -300, 1400)
    # big tree on the left
    rect(ctx, 150, 860, 46, FLOOR - 860, hexc('#5a3e28'))
    for (x, y, r) in [(170, 800, 140), (60, 860, 110), (290, 860, 110), (120, 720, 100), (240, 720, 100)]:
        circle(ctx, x, y, r, hexc('#6f8a3e'))
    for (x, y, r) in [(140, 760, 60), (250, 800, 50)]: circle(ctx, x, y, r, hexc('#87a24c'), 0.7)
    # bunting from the tree to a pole on the right
    rect(ctx, 990, 900, 10, FLOOR - 900, hexc('#6a4a32'))
    pts = [(lerp(210, 995, i / 14), 930 + 50 * math.sin(i / 14 * math.pi)) for i in range(15)]
    line(ctx, pts, 2, hexc('#6a4a32'))
    for i, (x, y) in enumerate(pts[:-1]):
        ctx.new_path(); ctx.move_to(x + 6, y); ctx.line_to(x + 46, y + 4); ctx.line_to(x + 24, y + 44); ctx.close_path()
        setc(ctx, hexc(['#e0263a', '#f6f1d0', '#5aa198'][i % 3]), 0.9); ctx.fill()
    # small table: one little cake, a jug of wildflowers
    rect(ctx, 880, FLOOR - 110, 180, 12, hexc('#8a5a3a')); rect(ctx, 890, FLOOR - 98, 10, 98, hexc('#6a4a32')); rect(ctx, 1040, FLOOR - 98, 10, 98, hexc('#6a4a32'))
    rrect(ctx, 910, FLOOR - 150, 60, 40, 6, hexc('#fff3e0')); rect(ctx, 910, FLOOR - 132, 60, 6, hexc('#ff9fb8'))
    rrect(ctx, 1000, FLOOR - 160, 30, 50, 8, hexc('#7aa0b8'))
    for k in range(5): circle(ctx, 1000 + k * 8, FLOOR - 170 - (k % 2) * 12, 7, hexc(['#ffd27a', '#ffffff', '#ff7a9a'][k % 3]))
    rnd = random.Random(2)
    for i in range(30):
        x = rnd.uniform(-100, 1180); y = FLOOR + rnd.uniform(10, 300)
        circle(ctx, x, y, 3, hexc(rnd.choice(['#fff3c4', '#ffffff', '#ffb7cf'])), 0.8)

def scene_1966(ctx, t, cache):
    village(ctx, t)
    # guests: her mother (tissue), a fiddler, a little cousin with a flower
    mom = fig(300, FLOOR, 46, 1, hexc('#7a6a9a'), ('bun', hexc('#8a8a8a')), skirt=True, skirt_len=0.25, glasses=True, brow='up')
    if t > 4.2: mom['fa_t'] = (lambda sk: (sk['head'][0] + 0.4 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
    msk = draw_figure(ctx, alive(mom, t, 5))
    if t > 4.4: tear_drops(ctx, msk, t - 4.4, rate=1.2)
    fid = fig(800, FLOOR, 46, -1, hexc('#4f6f8f'), ('short', hexc('#3a2418')), pose=dict(STAND, head=0.25, lean=0.05 * math.sin(t * 3)), mouth='smile')
    fid['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.55 * sk['u'], sk['sh'][1] + 0.05 * sk['u']))
    bow = math.sin(t * 6) * 0.35
    fid['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * (0.2 + bow) * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    fsk = draw_figure(ctx, alive(fid, t, 6))
    hx, hy = fsk['hand_b']; rrect(ctx, hx - 50, hy - 6, 52, 20, 9, hexc('#9a5a2a'))
    hb = fsk['hand_f']; line(ctx, [(hb[0] - 30, hb[1] - 40), (hb[0] + 30, hb[1] + 30)], 2.5, hexc('#e9d9b0'))
    kidd = fig(390, FLOOR, 28, 1, hexc('#e9a23b'), ('pony', hexc('#3a2418')), skirt=True, mouth='o' if int(t * 2) % 2 else 'smile', brow='up')
    kidd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] - 0.3 * sk['u']))
    ksk = draw_figure(ctx, alive(kidd, t, 7)); bouquet(ctx, ksk['hand_f'], 1.0, 0.6)
    # bride
    her = fig(600, FLOOR, 54, -1, DRESS, ('pony', HER_H), skirt=True, skirt_len=0.35, brow='up', blush=0.4)
    HANDS = (548, FLOOR - 128)
    if t > SPOOL + 0.2:
        her['fa_t'] = (lambda sk: HANDS); her['blush'] = 0.4 + 0.5 * sstep(TIE0, TIE1, t)
    hsk = draw_figure(ctx, alive(her, t, 2)); veil(ctx, hsk, 1.0)
    # groom (patched borrowed shirt)
    me = fig(470, FLOOR, 56, 1, HIMC, ('short', HIS_H), brow='flat')
    if t < POCKET:
        me['fa_t'] = (lambda sk: (sk['hip'][0] + 0.3 * sk['u'], sk['hip'][1] - 0.05 * sk['u'])); me['brow'] = 'sad'; me['mouth'] = 'flat'
        me['pose'] = dict(STAND, head=0.2)
    elif t < SPOOL:
        me['fa_t'] = (lambda sk: (sk['hip'][0] + 0.35 * sk['u'], sk['hip'][1] - 0.1 * sk['u'])); me['mouth'] = 'flat'; me['brow'] = 'sad'
    else:
        w = 4 * math.sin((t - TIE0) * 14) if TIE0 < t < TIE1 else 0
        me['fa_t'] = (lambda sk: (HANDS[0] - 14 + w, HANDS[1] + 8 - abs(w)))
        me['ba_t'] = (lambda sk: (HANDS[0] - 36, HANDS[1] + 18))
        me['mouth'] = 'smile'; me['brow'] = 'up'; me['blush'] = 0.5
    gsk = draw_figure(ctx, alive(me, t, 1))
    sh, hp = gsk['sh'], gsk['hip']
    p = lerp2(hp, sh, 0.55); rect(ctx, p[0] - 9, p[1] - 8, 16, 14, hexc('#a88f62'))   # patch
    for k in range(3): line(ctx, [(p[0] - 9 + k * 6, p[1] - 8), (p[0] - 9 + k * 6, p[1] + 6)], 1.2, hexc('#6a5a3a'))
    # the red thread
    if POCKET <= t < TIE0:
        h = gsk['hand_f']; circle(ctx, h[0], h[1] - 6, 9, RED); circle(ctx, h[0], h[1] - 6, 4, hexc('#7a1420'))
    if t >= TIE0 - 0.1:
        prog = clamp((t - TIE0) / (TIE1 - TIE0))
        hh = hsk['hand_f']
        thread_ring(ctx, hh, 54, 1.0, prog, glow_a=0.45 * sstep(TIE1, TIE1 + 0.4, t), t=t)
        if prog < 1:
            line(ctx, [gsk['hand_b'], gsk['hand_f'], hh], 2.2, RED)
            circle(ctx, gsk['hand_b'][0], gsk['hand_b'][1] - 4, 8, RED)
    cache['groom'] = gsk; cache['bride'] = hsk
    if TIE1 + 0.4 < t < MONT:
        for k in range(5):
            ph = ((t - TIE1) * 0.45 + k / 5) % 1
            heart(ctx, 540 + 40 * math.sin(k * 2.3 + ph * 4), hsk['head'][1] - 30 - ph * 220, 12, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(TIE1 + 0.4, TIE1 + 0.9, t))

# ------------------------------------------------------------------ sixty years of kitchens
def era_k(t):
    n = 0
    for i, e in enumerate(ERAS):
        if t >= e: n = i
    return n, sstep(ERAS[n], ERAS[n] + 0.35, t)

WALLS = ['#cfe0c8', '#e9d3a8', '#c8d6e8', '#d8c8d8']

def kitchen(ctx, n, t):
    vgrad(ctx, -400, FLOOR, hexc(WALLS[n]), mixc(hexc(WALLS[n]), hexc('#000000'), 0.12), -300, 1400)
    for k in range(14): rect(ctx, -300 + k * 120, -400, 3, FLOOR + 400, hexc('#ffffff'), 0.12)
    rect(ctx, -300, FLOOR, 1700, 700, hexc(['#9a6a42', '#8a5a3a', '#7a5a4a', '#6a4a3a'][n]))
    for k in range(10): rect(ctx, -300, FLOOR + 30 + k * 70, 1700, 4, hexc('#000000'), 0.12)
    rect(ctx, -300, FLOOR - 16, 1700, 16, hexc('#3a2a1e'))
    # window (day / day / evening / snowy dusk)
    rect(ctx, 700, 860, 220, 230, hexc('#f6efe2'))
    sky = ['#9fd3ff', '#ffd9a0', '#ffb07a', '#4a5a8a'][n]
    rect(ctx, 712, 872, 196, 206, hexc(sky)); rect(ctx, 806, 872, 8, 206, hexc('#f6efe2')); rect(ctx, 712, 972, 196, 8, hexc('#f6efe2'))
    if n == 3:
        rnd = random.Random(9)
        for i in range(16):
            x = 712 + rnd.uniform(0, 196); y = 872 + (rnd.uniform(0, 206) + t * 40) % 206
            circle(ctx, x, y, 3, hexc('#ffffff'), 0.8)
    # framed wedding photo (it is always there)
    rect(ctx, 400, 880, 90, 110, hexc('#d9a441')); rect(ctx, 409, 889, 72, 92, hexc('#efe0c0'))
    circle(ctx, 433, 925, 10, HIS_H); circle(ctx, 457, 925, 10, HER_H); rect(ctx, 423, 937, 20, 30, hexc('#c9b48a')); rect(ctx, 447, 937, 20, 30, DRESS)
    line(ctx, [(455, 950), (445, 950)], 2, RED)
    # counter
    rect(ctx, 840, FLOOR - 140, 400, 18, hexc('#efe6d6')); rect(ctx, 850, FLOOR - 122, 380, 122, hexc(['#6f9a8a', '#c98a4a', '#7a8ab0', '#8a7a9a'][n]))

def era_people(ctx, t, n, a):
    if a <= 0: return
    grey = [0.0, 0.2, 0.6, 1.0][n]
    hh = mixc(HER_H, GREY, grey); mh = mixc(HIS_H, GREY, grey)
    G = FLOOR - 16
    if n == 0:   # 1971: a baby, groceries
        her = fig(600, G, 52, -1, hexc('#d98a8a'), ('pony', hh), skirt=True, skirt_len=0.2, alpha=a, brow='up')
        her['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.55 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        her['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.35 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
        hsk = draw_figure(ctx, alive(her, t, 2))
        h = hsk['hand_f']; rock = math.sin(t * 3) * 0.1
        ctx.save(); ctx.translate(h[0] + 10, h[1] - 8); ctx.rotate(rock)
        ctx.new_path(); ctx.save(); ctx.scale(34, 18); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#fff3e0'), a); ctx.fill()
        circle(ctx, -22, -6, 13, HEAD, a); ctx.restore()
        thread_ring(ctx, h, 52, a, 1.0, glow_a=0.55, t=t)
        me = fig(450, G, 54, 1, hexc('#6f7a9a'), ('short', mh), alpha=a, brow='up', mouth='smile')
        me['fa_t'] = (lambda sk: (sk['sh'][0] + 0.45 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        msk = draw_figure(ctx, alive(me, t, 1))
        h = msk['hand_f']; rrect(ctx, h[0] - 22, h[1] - 50, 44, 56, 6, hexc('#c9a26a'), a)
        circle(ctx, h[0] - 8, h[1] - 54, 9, hexc('#e9a23b'), a); line(ctx, [(h[0] + 8, h[1] - 50), (h[0] + 14, h[1] - 74)], 5, hexc('#5aa13a'), a)
    elif n == 1:   # 1985: homework at the table, she stirs, he holds her shoulders
        rect(ctx, 260, G - 90, 220, 14, hexc('#8a5a3a'), a); rect(ctx, 270, G - 76, 10, 76, hexc('#6a4a32'), a); rect(ctx, 460, G - 76, 10, 76, hexc('#6a4a32'), a)
        for j, (x, col) in enumerate([(300, '#3d7cc4'), (430, '#e9a23b')]):
            k = fig(x, G, 30 + j * 4, 1 if j == 0 else -1, hexc(col), ('short' if j == 0 else 'pony', hexc('#3a2418')), skirt=j == 1, alpha=a,
                    mouth='o' if int(t * 2 + j) % 2 else 'flat')
            k['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.7 * sk['u'], G - 96))
            draw_figure(ctx, alive(k, t, 8 + j))
        rect(ctx, 330, G - 100, 40, 10, hexc('#ffffff'), a); rect(ctx, 380, G - 100, 40, 10, hexc('#ffffff'), a)
        # stove + pot
        rrect(ctx, 770, FLOOR - 214, 90, 56, 10, hexc('#5a5a6a'), a)
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1; circle(ctx, 800 + k * 16 + 8 * math.sin(ph * 6), FLOOR - 230 - ph * 80, 8 + ph * 8, hexc('#ffffff'), 0.4 * (1 - ph) * a)
        her = fig(700, G, 52, 1, hexc('#4f9a8a'), ('pony', hh), skirt=True, skirt_len=0.2, alpha=a, brow='up')
        st = math.sin(t * 5) * 0.15
        her['fa_t'] = (lambda sk: (sk['sh'][0] + (0.95 + st) * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        hsk = draw_figure(ctx, alive(her, t, 2))
        h = hsk['hand_f']; line(ctx, [h, (h[0] + 10, h[1] + 40)], 4, hexc('#c9a26a'), a)
        thread_ring(ctx, h, 52, a, 1.0, glow_a=0.55, t=t)
        me = fig(590, G, 54, 1, hexc('#7a5a4a'), ('short', mh), alpha=a, mouth='smile', pose=dict(STAND, lean=0.08))
        me['fa_t'] = (lambda sk: (hsk['sh'][0] - 10, hsk['sh'][1] + 6))
        draw_figure(ctx, alive(me, t, 1))
    elif n == 2:   # 2002: a radio dance
        rrect(ctx, 820, FLOOR - 196, 100, 56, 10, hexc('#a3202f'), a); circle(ctx, 845, FLOOR - 168, 16, hexc('#2a2a2a'), a)
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            ctx.save(); ctx.translate(890 - ph * 100, FLOOR - 220 - ph * 140)
            circle(ctx, 0, 0, 7, hexc('#3a2a4a'), (1 - ph) * a); line(ctx, [(6, 0), (6, -24)], 3, hexc('#3a2a4a'), (1 - ph) * a); ctx.restore()
        sw = math.sin(t * 2.6)
        her = fig(600 + 10 * sw, G, 52, -1, hexc('#c76b8a'), ('bun', hh), skirt=True, skirt_len=0.25, alpha=a, brow='up', blush=0.5, pose=dict(STAND, lean=0.05 * sw))
        me = fig(480 + 10 * sw, G, 54, 1, hexc('#3f6e9e'), ('short', mh), alpha=a, glasses=True, mouth='smile', brow='up', pose=dict(STAND, lean=-0.05 * sw))
        J = (540 + 10 * sw, G - 175)
        her['fa_t'] = (lambda sk: (J[0] + 6, J[1])); me['fa_t'] = (lambda sk: (J[0] - 6, J[1] + 4))
        her['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
        me['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.7 * sk['u'], sk['sh'][1] + 0.7 * sk['u']))
        hsk = draw_figure(ctx, alive(her, t, 2)); draw_figure(ctx, alive(me, t, 1))
        thread_ring(ctx, hsk['hand_f'], 52, a, 1.0, glow_a=0.55, t=t, frayed=0.4)
    else:   # 2019: window seat, she re-ties the frayed thread; he rests a hand on her shoulder
        rrect(ctx, 600, G - 120, 130, 110, 16, hexc('#7a4a5a'), a); rrect(ctx, 590, G - 70, 150, 50, 14, hexc('#5a3a4a'), a)
        her = fig(0, G, 50, 1, hexc('#9a7ab8'), ('bun', hh), skirt=False, alpha=a, glasses=True, brow='up', mouth='smile',
                  pose=dict(lean=0.08, head=0.2, bl=(1.45, 1.45), fl=(1.5, 1.5), ba=(-0.1, 0.3), fa=(0.1, 0.3)), hip=(650, G - 72))
        tw = math.sin(t * 7) * 3
        her['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        her['ba_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'] + tw, sk['sh'][1] + 0.45 * sk['u'] - tw))
        hsk = draw_figure(ctx, alive(her, t, 2))
        thread_ring(ctx, hsk['hand_f'], 50, a, 1.0, glow_a=0.6, t=t, frayed=1.0)
        line(ctx, [hsk['hand_b'], hsk['hand_f']], 2, RED, a)
        me = fig(520, G, 52, 1, hexc('#4f6f5a'), ('short', mh), alpha=a, glasses=True, mouth='smile', pose=dict(STAND, lean=0.12, head=0.1))
        me['ba_t'] = (lambda sk: (sk['sh'][0] + 0.25 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
        me['fa_t'] = (lambda sk: (hsk['sh'][0] - 8, hsk['sh'][1] + 4))
        msk = draw_figure(ctx, alive(me, t, 1)); cane(ctx, msk, G, a)

def scene_montage(ctx, t):
    n, k = era_k(t)
    kitchen(ctx, n, t)
    if k < 1 and n > 0:
        era_people(ctx, t, n - 1, 1 - k)
    era_people(ctx, t, n, k if n > 0 else sstep(MONT, MONT + 0.3, t))

# ------------------------------------------------------------------ 2026 yard
LIGHTS = [(lerp(250, 1000, i / 17), 880 + 70 * math.sin(i / 17 * math.pi)) for i in range(18)]

def car(ctx, x, t, moving, lights_on):
    y = FLOOR
    bob = math.sin(t * 20) * 1.5 if moving else 0
    for wx in (x - 95, x + 95):
        circle(ctx, wx, y - 34, 34, hexc('#1a1a22')); circle(ctx, wx, y - 34, 14, hexc('#b9b9c2'))
        if moving:
            a_ = t * 12; line(ctx, [(wx - 12 * math.cos(a_), y - 34 - 12 * math.sin(a_)), (wx + 12 * math.cos(a_), y - 34 + 12 * math.sin(a_))], 3, hexc('#555560'))
    ctx.save(); ctx.translate(0, bob)
    rrect(ctx, x - 150, y - 120, 300, 80, 34, hexc('#7fb7a6'))
    ctx.new_path(); ctx.move_to(x - 85, y - 118); ctx.curve_to(x - 70, y - 200, x + 60, y - 200, x + 80, y - 118); ctx.close_path(); setc(ctx, hexc('#7fb7a6')); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 68, y - 122); ctx.curve_to(x - 58, y - 182, x - 10, y - 186, x - 6, y - 122); ctx.close_path(); setc(ctx, hexc('#2a3550')); ctx.fill()
    ctx.new_path(); ctx.move_to(x + 4, y - 122); ctx.curve_to(x + 6, y - 186, x + 50, y - 182, x + 64, y - 122); ctx.close_path(); setc(ctx, hexc('#2a3550')); ctx.fill()
    rect(ctx, x - 150, y - 84, 300, 8, hexc('#e9e4d0'))
    circle(ctx, x - 140, y - 96, 13, hexc('#fff3c4') if lights_on else hexc('#c9c2a0'))
    if lights_on: glow(ctx, x - 150, y - 96, 120, hexc('#fff3c4'), 0.5)
    # ribbon + tin cans on the bumper
    line(ctx, [(x + 150, y - 70), (x + 210, y - 30)], 2, hexc('#ffffff'))
    rrect(ctx, x + 200, y - 36, 20, 26, 3, hexc('#c9c9d0'))
    heart(ctx, x + 30, y - 100, 16, hexc('#e0263a'))
    ctx.restore()

def yard_bg(ctx, t):
    vgrad(ctx, -400, 1120, hexc('#2a2f6a'), hexc('#e68a6a'), -300, 1400)
    vgrad(ctx, 1120, FLOOR + 700, hexc('#3a5a3a'), hexc('#24381f'), -300, 1400)
    for i in range(14):
        x = 380 + i * 70; circle(ctx, x, 560 + (i * 37) % 120, 2, hexc('#ffffff'), 0.5 + 0.3 * math.sin(t * 2 + i))
    # house and porch on the left
    rect(ctx, -300, 780, 560, FLOOR - 780, hexc('#e9d9c0')); rect(ctx, -300, 760, 590, 30, hexc('#7a3a2a'))
    rect(ctx, 80, 1080, 130, FLOOR - 1080, hexc('#5a3a2a'))
    op = sstep(GRANDMA_OUT - 0.4, GRANDMA_OUT, t)
    rect(ctx, 80, 1080, 130, FLOOR - 1080, hexc('#ffd9a0'), op)
    rect(ctx, 80, 1080, 130 * (1 - 0.8 * op), FLOOR - 1080, hexc('#6a4a32'))
    rect(ctx, -100, 900, 120, 120, hexc('#ffd9a0')); rect(ctx, -44, 900, 8, 120, hexc('#e9d9c0'))
    # fence + tree on the right
    for k in range(12): rect(ctx, 300 + k * 70, FLOOR - 120, 16, 120, hexc('#d8cdb8'), 0.5)
    rect(ctx, 300, FLOOR - 96, 800, 10, hexc('#d8cdb8'), 0.5)
    rect(ctx, 1010, 880, 36, FLOOR - 880, hexc('#3a2a1e'))
    for (x, y, r) in [(1030, 820, 120), (940, 860, 80), (1100, 880, 90)]: circle(ctx, x, y, r, hexc('#2a4a2a'))

def string_lights(ctx, t, warm):
    on = clamp((t - YARD - 0.3) / 1.8)
    n_on = int(on * len(LIGHTS))
    line(ctx, [(230, 840)] + LIGHTS, 2, hexc('#1a1a2a'))
    for i, (x, y) in enumerate(LIGHTS):
        c = hexc(['#ffd27a', '#ff8fa3', '#fff3c4'][i % 3])
        if i < n_on:
            tw = 0.7 + 0.3 * math.sin(t * 2.5 + i * 1.3)
            glow(ctx, x, y + 12, 30 + 18 * warm, c, (0.35 + 0.3 * warm) * tw); circle(ctx, x, y + 12, 7, c)
        else:
            circle(ctx, x, y + 12, 6, hexc('#5a5a6a'))

def arch(ctx, t, a):
    if a <= 0: return
    for x in (440, 680): rect(ctx, x - 7, FLOOR - 400, 14, 400, hexc('#f4ead2'), a)
    for i in range(22):
        ang = math.pi + math.pi * i / 21
        x = 560 + 120 * math.cos(ang); y = FLOOR - 400 + 110 * math.sin(ang)
        circle(ctx, x, y, 16, hexc(['#ff9fb8', '#ffffff', '#ffd27a', '#ff7a9a'][i % 4]), a)
        if i % 3 == 0: circle(ctx, x + 8, y + 10, 9, hexc('#5a8a4a'), a)

def scene_yard(ctx, t, cache):
    yard_bg(ctx, t)
    warm = sstep(BACK, BACK + 1.0, t)
    string_lights(ctx, t, warm)
    arch(ctx, t, sstep(YARD + 0.6, YARD + 1.6, t))
    G = FLOOR
    # grandkids: one on a ladder, one with a chair, one with flowers -> then by the arch with petals
    set_up = t < GRANDMA_OUT
    gk = [('#3d7cc4', ('short', hexc('#3a2418'))), ('#e9a23b', ('pony', hexc('#7a4a2a'))), ('#2e7d5b', ('short', hexc('#d9a441')))]
    if set_up:
        lx = kf(t, [(YARD, 900), (YARD + 1.8, 380)])
        rect(ctx, lx - 30, G - 260, 8, 260, hexc('#b9b9c2')); rect(ctx, lx + 22, G - 260, 8, 260, hexc('#b9b9c2'))
        for k in range(5): rect(ctx, lx - 30, G - 40 - k * 52, 60, 6, hexc('#b9b9c2'))
        d = fig(lx, G - 160, 46, 1, hexc(gk[0][0]), gk[0][1], mouth='smile', brow='up')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))
        draw_figure(ctx, alive(d, t, 9))
        cx_ = kf(t, [(YARD, 1150), (YARD + 1.4, 820)])
        d = fig(cx_, G, 46, -1, hexc(gk[2][0]), gk[2][1], pose=walk_pose(t * 6, amp=0.7) if t < YARD + 1.4 else dict(STAND), mouth='o')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
        ssk = draw_figure(ctx, alive(d, t, 10)); h = ssk['hand_f']
        rect(ctx, h[0] - 24, h[1] - 10, 48, 8, hexc('#d8cdb8')); rect(ctx, h[0] - 22, h[1] - 10, 6, 50, hexc('#d8cdb8')); rect(ctx, h[0] + 16, h[1] - 10, 6, 50, hexc('#d8cdb8'))
    else:
        for j, x in ((0, 250), (2, 712)):
            d = fig(x, G, 46, 1 if x < 560 else -1, hexc(gk[j][0]), gk[j][1], brow='up',
                    mouth='o' if t < BACK else 'smile', pose=dict(STAND, lean=0.03 * math.sin(t * 3 + j)))
            if t > BACK: d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] - 0.9 * sk['u']))
            elif t > CAR_STOP: d['fa_t'] = (lambda sk: (sk['head'][0] + sk['f'] * 0.4 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
            draw_figure(ctx, alive(d, t, 9 + j))
    # grandma: led out by granddaughter (hands over her eyes)
    gx = kf(t, [(GRANDMA_OUT, 150), (GRANDMA_OUT + 1.2, 480)])
    if t > GRANDMA_OUT - 0.2:
        walking = t < GRANDMA_OUT + 1.2
        gm = fig(gx, G, 50, 1, hexc('#9a7ab8'), ('bun', GREY), skirt=True, skirt_len=0.25, glasses=True, brow='up', mouth='flat',
                 pose=walk_pose(t * 4, amp=0.4, lean=0.1) if walking else dict(STAND, lean=0.08), alpha=sstep(GRANDMA_OUT - 0.2, GRANDMA_OUT + 0.1, t))
        surprised = t > GRANDMA_OUT + 1.3
        if surprised and t < KNEEL:
            gm['mouth'] = 'o'; gm['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.45 * sk['u']))
        if t >= KNEEL and t < BACK:
            gm['mouth'] = 'o'; gm['blush'] = 0.8
            gm['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        if t >= BACK:
            gm['mouth'] = 'smile'; gm['blush'] = 0.9
            gm['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
            if t > THESIS: gm['pose'] = dict(STAND, lean=0.08 + 0.03 * math.sin((t - THESIS) * 1.6))
        gd = fig(gx - 70, G, 46, 1, hexc(gk[1][0]), gk[1][1], skirt=True, mouth='smile', brow='up',
                 pose=walk_pose(t * 4, amp=0.4) if walking else dict(STAND), alpha=sstep(GRANDMA_OUT - 0.2, GRANDMA_OUT + 0.1, t))
        if t < GRANDMA_OUT + 1.3:
            gd['fa_t'] = (lambda sk: (gx + 22, G - 168))
        else:
            gd['x'] = kf(t, [(GRANDMA_OUT + 1.3, gx - 70), (GRANDMA_OUT + 2.3, 360)])
            if t > BACK: gd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] - 0.9 * sk['u']))
        gsk = draw_figure(ctx, alive(gm, t, 2))
        draw_figure(ctx, alive(gd, t, 11))
        cache['grandma'] = gsk
        if t >= KNEEL - 0.05 and t < BACK + 0.2:
            pass
        if t > BACK:
            thread_ring(ctx, gsk['hand_f'], 50, 1.0, 1.0, glow_a=0.3, t=t, frayed=1.0)
            glow(ctx, gsk['hand_f'][0] + 6, gsk['hand_f'][1], 30, hexc('#ffd27a'), 0.6)
            circle(ctx, gsk['hand_f'][0] + 6, gsk['hand_f'][1] - 2, 5, hexc('#ffd27a'))
        if t > BACK + 0.6 and t < BACK + 3.2: tear_drops(ctx, gsk, t - BACK - 0.6, rate=1.2)
    # the old car
    if t > CAR_IN:
        x = kf(t, [(CAR_IN, 1320), (CAR_STOP, 940)])
        car(ctx, x, t, t < CAR_STOP, True)
    # grandpa steps out with a cane and a bouquet
    if t > STEP_OUT:
        a = sstep(STEP_OUT, STEP_OUT + 0.3, t)
        px = kf(t, [(STEP_OUT, 860), (REACH, 600)])
        gp = fig(px, G, 52, -1, hexc('#2a2f40'), ('short', GREY), glasses=True, brow='up', mouth='smile', alpha=a,
                 pose=walk_pose(t * 3.6, amp=0.4, lean=0.14) if t < REACH else dict(STAND, lean=0.14))
        gp['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.25 * sk['u'], sk['sh'][1] + 1.25 * sk['u']))
        gp['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.55 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        if KNEEL <= t < BACK + 0.6:
            q = sstep(KNEEL, KNEEL + 0.9, t) * (1 - sstep(BACK, BACK + 0.6, t))
            gp['pose'] = lerp_pose(dict(STAND, lean=0.14), KNEELP, q)
            gp['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.85 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
        if t >= BACK + 0.6:
            gp['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.6 * sk['u'], sk['sh'][1] - 0.2 * sk['u'])); gp['blush'] = 0.7
            if t > THESIS: gp['pose'] = dict(STAND, lean=0.12 - 0.03 * math.sin((t - THESIS) * 1.6))
        psk = draw_figure(ctx, alive(gp, t, 1))
        bow_tie(ctx, psk, a, '#e0263a')
        cane(ctx, psk, G, a)
        h = psk['hand_f']
        if t < KNEEL: bouquet(ctx, h, a)
        elif t < BACK:
            rrect(ctx, h[0] - 14, h[1] - 22, 28, 20, 4, hexc('#8e1b2a'), a)
            glow(ctx, h[0], h[1] - 26, 30, hexc('#ffd27a'), 0.7 * sstep(KNEEL + 0.6, KNEEL + 1.0, t))
            circle(ctx, h[0], h[1] - 26, 6, hexc('#ffd27a'), sstep(KNEEL + 0.6, KNEEL + 1.0, t))
        else: bouquet(ctx, (cache['grandma']['hand_b'][0], cache['grandma']['hand_b'][1]) if 'grandma' in cache else h, 1.0, 0.8)
        cache['grandpa'] = psk
    if t > BACK + 0.3:
        rnd = random.Random(21)
        for i in range(28):
            x0 = rnd.uniform(320, 820); ph = ((t - BACK) * rnd.uniform(0.18, 0.3) + rnd.random()) % 1
            circle(ctx, x0 + 30 * math.sin(t * 2 + i), 880 + ph * 560, 5, hexc(rnd.choice(['#ff9fb8', '#ffffff', '#ffd27a'])), 0.85 * sstep(BACK + 0.3, BACK + 0.8, t))
        for k in range(6):
            ph = ((t - BACK) * 0.35 + k / 6) % 1
            heart(ctx, 545 + 50 * math.sin(k * 2.1 + ph * 3), FLOOR - 240 - ph * 280, 14, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(BACK + 0.6, BACK + 1.1, t))

# ------------------------------------------------------------------ close-up: the ring beside the thread
def card(ctx, t):
    a = sstep(CARD, CARD + 0.35, t) * (1 - sstep(BACK - 0.35, BACK, t))
    if a <= 0: return
    rect(ctx, 0, 0, FW, FH, hexc('#120c18'), 0.78 * a)
    warmglow(ctx, 540, 1120, 560, 0.25 * a)
    s = 0.94 + 0.06 * eout(clamp((t - CARD) / 0.6))
    ctx.save(); ctx.translate(540, 1180); ctx.scale(s, s)
    HC = hexc('#232838'); HO = hexc('#4a5272')
    # her hand: sleeve, palm, fingers pointing up
    rrect(ctx, -170, 250, 300, 200, 30, hexc('#9a7ab8'), a)
    def finger(x0, y0, x1, y1, w):
        line(ctx, [(x0, y0), (x1, y1)], w + 8, HO, a); line(ctx, [(x0, y0), (x1, y1)], w, HC, a)
    rrect(ctx, -150, 40, 260, 240, 90, HO, a); rrect(ctx, -146, 44, 252, 232, 86, HC, a)
    for (x, top, w) in [(-110, -150, 52), (-40, -230, 56), (35, -205, 56), (100, -120, 48)]:
        finger(x, 90, x, top, w)
        for kk in (0.38, 0.7):
            yk = lerp(90, top, kk); line(ctx, [(x - 14, yk), (x + 14, yk + 3)], 3, hexc('#3d4460'), a)
    finger(110, 220, 210, 90, 56)
    # the frayed red thread on the ring finger (x=35)
    for k in range(3):
        yy = -10 + k * 18; line(ctx, [(5, yy + 8), (65, yy - 6)], 9, RED, a)
    for k in range(4):
        line(ctx, [(62, 30), (80 + k * 10, 70 + k * 16 + 4 * math.sin(t * 3 + k))], 3, RED, a * 0.9)
    # his hand from above, sliding the ring down
    q = eio(clamp((t - RING0) / (RING1 - RING0)))
    ry = lerp(-300, -70, q)
    land = sstep(RING1, RING1 + 0.3, t)
    hand_a = a * (1 - sstep(RING1 + 0.2, RING1 + 0.8, t))
    if hand_a > 0:
        ctx.save(); ctx.translate(0, (1 - hand_a / max(a, 1e-3)) * -120)
        rrect(ctx, -60, ry - 470, 210, 250, 40, hexc('#2a2f40'), hand_a); rect(ctx, -56, ry - 250, 202, 28, hexc('#f4ead2'), hand_a)
        rrect(ctx, -50, ry - 226, 190, 120, 50, HO, hand_a); rrect(ctx, -46, ry - 222, 182, 112, 46, HC, hand_a)
        finger(-4, ry - 130, 8, ry - 28, 38); finger(82, ry - 130, 62, ry - 26, 38)
        ctx.restore()
    # gold ring
    glow(ctx, 35, ry, 90 + 40 * land, hexc('#ffd27a'), (0.35 + 0.35 * land) * a)
    ctx.save(); ctx.translate(35, ry); ctx.scale(1, 0.38)
    ctx.new_path(); ctx.arc(0, 0, 40, 0, 6.3); ctx.set_line_width(16); setc(ctx, hexc('#e8b83a'), a); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 40, math.pi * 1.1, math.pi * 1.6); ctx.set_line_width(6); setc(ctx, hexc('#fff3c4'), a); ctx.stroke()
    ctx.restore()
    if land > 0:
        for k in range(10):
            ang = k / 10 * 6.283 + t * 0.6; r = 70 + 50 * eout(clamp((t - RING1) / 0.8))
            star(ctx, 35 + math.cos(ang) * r, ry + math.sin(ang) * r * 0.7, 9 * (1 - 0.5 * clamp((t - RING1) / 1.2)), hexc('#fff3c4'), land * a)
    ctx.restore()

# ------------------------------------------------------------------ camera + frame
def C(t, z, x, F):   # keyframe by zoom, centre x and the screen y where the floor should sit
    return (t, z, x, FLOOR - (F - 1060) / z)
CAM1 = [C(0, 1.5, 560, 1480), C(POCKET, 1.6, 545, 1490), (TIE0 - 0.3, 2.3, 545, 1290), (TIE1 + 0.2, 2.3, 545, 1290), C(TIE1 + 1.0, 1.55, 555, 1480), C(MONT, 1.52, 555, 1480)]
CAM2 = [C(MONT, 1.6, 580, 1470), C(YARD, 1.66, 585, 1470)]
CAM3 = [C(YARD, 1.25, 600, 1480), C(CAR_IN, 1.25, 610, 1480), C(STEP_OUT, 1.28, 620, 1480), C(REACH, 1.45, 570, 1490), C(KNEEL + 1.0, 1.7, 550, 1500),
        C(BACK, 1.7, 550, 1500), C(BACK + 1.2, 1.55, 555, 1490), C(THESIS, 1.55, 555, 1490), C(30, 1.4, 570, 1480)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.03, 0.03, 0.06); ctx.paint()
    if t < MONT:
        CC = CAM1
    elif t < YARD:
        CC = CAM2
    else:
        CC = CAM3
    z, cx, cy = cam(CC, t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < MONT: scene_1966(ctx, t, cache)
    elif t < YARD: scene_montage(ctx, t)
    else: scene_yard(ctx, t, cache)
    ctx.restore()
    if t < MONT: rect(ctx, 0, 0, FW, FH, hexc('#c8a060'), 0.14 * (1 - sstep(MONT - 0.3, MONT, t)))
    # scene-change dips
    for tc in (MONT, YARD):
        d = 1 - clamp(abs(t - tc) / 0.25)
        if d > 0: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.85 * d)
    bubbles = []
    if 3.9 < t < 6.1 and 'groom' in cache:
        bubbles.append((cache['groom']['head'], ["One day,", "a real one."], sstep(3.9, 4.1, t) * (1 - sstep(5.9, 6.1, t)), False))
    if KNEEL + 0.7 < t < CARD and 'grandpa' in cache:
        bubbles.append((cache['grandpa']['head'], ["Marry me", "again?"], sstep(KNEEL + 0.7, KNEEL + 0.85, t) * (1 - sstep(CARD - 0.15, CARD, t)), False))
    if BACK + 0.4 < t < THESIS + 0.3 and 'grandma' in cache:
        bubbles.append((cache['grandma']['head'], ["Still yes."], sstep(BACK + 0.4, BACK + 0.55, t) * (1 - sstep(THESIS + 0.1, THESIS + 0.3, t)), False))
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    card(ctx, t)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # year tags
    if t < MONT: label(ctx, "1966", 540, 570, 46, '#fff3d0', sstep(0.0, 0.3, t) * (1 - sstep(MONT - 0.4, MONT - 0.1, t)), bg='#6a3a1a')
    elif t < YARD:
        n, k = era_k(t); label(ctx, YEARS[n], 540, 570, 46, '#fff3d0', 1 - sstep(YARD - 0.4, YARD - 0.1, t), bg='#2a3a72')
    elif t < CARD: label(ctx, "2026", 540, 570, 46, '#fff3d0', sstep(YARD, YARD + 0.3, t) * (1 - sstep(CAR_IN - 0.3, CAR_IN, t)), bg='#8e1b2a')
    # captions (top band only)
    captions(ctx, t, "HE COULDN'T AFFORD A RING...", "...SO HE TIED A RED THREAD.", 0.0, 1.9, 6.0)
    captions(ctx, t, "SHE NEVER TOOK IT OFF.", "SHE RE-TIED IT WHEN IT FRAYED.", MONT + 0.2, 9.0, 13.0)
    captions(ctx, t, "60 YEARS LATER...", "THE GRANDKIDS HAD A PLAN.", YARD + 0.3, YARD + 1.0, 16.6)
    a4 = sstep(17.2, 17.6, t) * (1 - sstep(CARD - 0.5, CARD - 0.1, t))
    atext(ctx, "AND GRANDPA HAD A PROMISE.", FW / 2, 380, 64, hexc('#ffd27a'), a4)
    captions(ctx, t, "SIXTY YEARS LATE...", "...A REAL ONE.", CARD + 0.1, RING1, BACK - 0.5)
    a6 = sstep(BACK + 0.2, BACK + 0.6, t) * (1 - sstep(THESIS - 0.5, THESIS - 0.1, t))
    atext(ctx, "SHE KEPT THE THREAD ON, TOO.", FW / 2, 380, 64, hexc('#ffffff'), a6)
    if t > THESIS:
        thesis(ctx, t, THESIS, "THE RING WAS NEVER THE PROMISE.", "STAYING WAS.", None, "Tag a couple who'd still say yes.")
    vignette(ctx, 0.42)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
