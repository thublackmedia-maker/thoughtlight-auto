from kit import *

# THREE MINUTES BEFORE SLEEP – 1958: newlyweds keep one rule before sleep: each says one thing
# they loved about the day, and every sentence becomes a firefly that lives in a glass jar.
# Year after year (a crib, two kids, an empty nest, a night apart on the phone, grey hair) the jars
# fill the shelves above their bed. 2026: her voice is almost gone; he still says his, she can
# only whisper one word – the brightest firefly of all, and every jar lights up around them.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'tm', 15.0)
W, H = FW, FH
FLOOR = 1430
MT = 1300                  # mattress top
BED_X0, BED_X1 = 200, 860
HER_X, HIS_X = 440, 640
U = 56
FIREFLY = hexc('#f4ff9e'); FF_GLOW = hexc('#d8ff6a')
HERC0 = hexc('#e06b84'); HISC0 = hexc('#3f6fb0')
HER_HAIR0 = ('bun', hexc('#4a2a1a')); HIS_HAIR0 = ('short', hexc('#2a1a10'))
# segments: (start, year)
SEGS = [(0.0, '1958'), (7.4, '1963'), (9.1, '1978'), (10.8, '1994'), (12.5, '2003'), (14.3, '2015'), (16.2, '2026')]
JARS_AT = [0, 3, 9, 15, 19, 24, 27]      # jars on the shelves in each segment
FOLD = dict(lean=0.04, head=0.02, bl=(1.5, 2.75), fl=(1.62, 2.85), ba=(0.3, 0.5), fa=(0.6, 0.9))
# 2026 beats
HIS_SAY = (17.6, 19.8)
WHISPER = (21.0, 23.6)
BRIGHT = 21.7
FLARE = 22.3

def seg(t):
    i = 0
    for k, (t0, _) in enumerate(SEGS):
        if t >= t0: i = k
    return i

def sat(t): return t - SEGS[seg(t)][0]

# ------------------------------------------------------------------ props
def jar(ctx, x, y, n, t, seed=0, a=1.0, bright=1.0, w=40, h=54, open_=0.0):
    """glass jar standing on y (bottom), n fireflies inside"""
    if a <= 0: return
    warmglow(ctx, x, y - h / 2, 70, 0.10 * a * bright * min(1, 0.3 + n / 6), (0.85, 1.0, 0.45))
    rrect(ctx, x - w / 2, y - h, w, h, 9, hexc('#cfe8ff'), 0.16 * a)
    rnd = random.Random(seed)
    for k in range(n):
        ph = rnd.uniform(0, 6.3); sp = rnd.uniform(0.6, 1.4)
        fx = x + (w / 2 - 8) * math.sin(t * sp + ph); fy = y - h / 2 + (h / 2 - 10) * math.sin(t * sp * 0.7 + ph * 2)
        fl = 0.6 + 0.4 * math.sin(t * 5 * sp + ph)
        glow(ctx, fx, fy, 12, FF_GLOW, 0.45 * fl * a * bright)
        circle(ctx, fx, fy, 2.6, FIREFLY, a * (0.7 + 0.3 * fl))
    ctx.new_path(); ctx.save()
    rrect_path = (x - w / 2, y - h, w, h)
    ctx.restore()
    ctx.new_path(); ctx.rectangle(x - w / 2 + 4, y - h + 8, 5, h - 16); setc(ctx, hexc('#ffffff'), 0.35 * a); ctx.fill()
    # outline
    r = 9; x0, y0 = x - w / 2, y - h
    ctx.new_path(); ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); ctx.arc(x0 + w - r, y0 + r, r, 1.5 * math.pi, 0)
    ctx.arc(x0 + w - r, y0 + h - r, r, 0, 0.5 * math.pi); ctx.arc(x0 + r, y0 + h - r, r, 0.5 * math.pi, math.pi); ctx.close_path()
    ctx.set_line_width(2.5); setc(ctx, hexc('#d9ecff'), 0.7 * a); ctx.stroke()
    # lid
    ctx.save(); ctx.translate(x + w / 2 - 2 + 8 * open_, y - h - 16 * open_); ctx.rotate(0.35 * open_)
    rrect(ctx, -w + 2, -9, w + 4, 11, 3, hexc('#c99a4a'), a); rect(ctx, -w + 4, -7, w, 2, hexc('#f0c878'), a)
    ctx.restore()

SHELF_Y = [760, 870, 980]
def jar_slot(i):
    r = i // 9; c = i % 9
    return 292 + c * 62, SHELF_Y[r]

def shelves(ctx, t):
    i = seg(t); n = JARS_AT[i]; prev = JARS_AT[i - 1] if i > 0 else 0
    dt = sat(t)
    fl = sstep(FLARE, FLARE + 0.6, t)
    for r, y in enumerate(SHELF_Y):
        if n > r * 9 or (r == 0 and t > 0):
            rect(ctx, 262, y, 556, 12, hexc('#8a5a34')); rect(ctx, 262, y + 12, 556, 5, hexc('#5a3a22'))
            for bx in (290, 790): rect(ctx, bx - 4, y + 12, 8, 24, hexc('#5a3a22'))
    for k in range(n):
        x, y = jar_slot(k)
        pop = 1.0 if k < prev else eout(clamp((dt - 0.15 - (k - prev) * 0.07) / 0.3))
        if pop <= 0: continue
        ctx.save(); ctx.translate(x, y); ctx.scale(pop, pop); ctx.translate(-x, -y)
        jar(ctx, x, y, 5 + (k * 7) % 4, t, seed=k + 10, bright=1.0 + 1.5 * fl, open_=fl)
        ctx.restore()

def room(ctx, t):
    i = seg(t)
    late = sstep(16.0, 16.6, t)
    vgrad(ctx, 600, FLOOR, mixc(hexc('#1b2346'), hexc('#121831'), late), mixc(hexc('#2a3566'), hexc('#1a2246'), late), -200, 1300)
    # wallpaper dots
    rnd = random.Random(3)
    for k in range(70):
        x = rnd.uniform(0, 1080); y = rnd.uniform(640, FLOOR - 40)
        circle(ctx, x, y, 3, hexc('#3a4680'), 0.5)
    # window with moon (right)
    x0, y0, w, h = 880, 700, 170, 230
    vgrad(ctx, y0, y0 + h, hexc('#0a1030'), hexc('#1c2a5c'), x0, x0 + w)
    rs = random.Random(8)
    for k in range(14): circle(ctx, x0 + rs.uniform(8, w - 8), y0 + rs.uniform(8, h - 8), rs.uniform(1, 2.2), hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 2 + k))
    circle(ctx, x0 + 118, y0 + 62, 26, hexc('#f6efd2')); circle(ctx, x0 + 130, y0 + 54, 24, hexc('#0f1638'))
    for (xx, yy, ww, hh) in [(x0 - 10, y0 - 10, w + 20, 12), (x0 - 10, y0 + h - 2, w + 20, 14), (x0 - 10, y0 - 10, 12, h + 20), (x0 + w - 2, y0 - 10, 12, h + 20),
                             (x0 + w / 2 - 5, y0, 10, h), (x0, y0 + h / 2 - 5, w, 10)]:
        rect(ctx, xx, yy, ww, hh, hexc('#e8dcc4'))
    # curtain
    rect(ctx, x0 - 26, y0 - 24, 30, h + 60, hexc('#8e3a4a')); rect(ctx, x0 + w - 4, y0 - 24, 30, h + 60, hexc('#8e3a4a'))
    # framed photos on the wall left of the bed (appear over the years)
    if i >= 3:
        for (px, py, kind) in [(70, 880, 'grad'), (150, 960, 'kids')]:
            rect(ctx, px - 36, py - 44, 72, 88, hexc('#c99a4a')); rect(ctx, px - 30, py - 38, 60, 76, hexc('#e9e2d0'))
            if kind == 'grad':
                circle(ctx, px, py - 6, 12, hexc('#3d86f0')); rect(ctx, px - 14, py - 26, 28, 6, hexc('#222222')); line(ctx, [(px - 10, py + 8), (px - 10, py + 30)], 6, hexc('#222222')); line(ctx, [(px + 10, py + 8), (px + 10, py + 30)], 6, hexc('#222222'))
            else:
                circle(ctx, px - 12, py, 9, hexc('#3d86f0')); circle(ctx, px + 12, py + 4, 8, hexc('#3d86f0')); rect(ctx, px - 24, py + 14, 48, 18, hexc('#e06b84'))
    # floor + rug
    rect(ctx, -200, FLOOR, 1500, 520, hexc('#2a1d18'))
    for k in range(12): rect(ctx, -200 + k * 130, FLOOR, 3, 520, hexc('#1c130f'), 0.7)
    ctx.new_path(); ctx.save(); ctx.translate(540, FLOOR + 110); ctx.scale(420, 60); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6a2e3a'), 0.9); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(540, FLOOR + 110); ctx.scale(380, 48); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.set_line_width(0.05); setc(ctx, hexc('#d9a441'), 0.6); ctx.stroke()
    # two pairs of slippers side by side under the bed edge
    for (sx, col) in [(420, '#e58aa0'), (520, '#6a8fd0')]:
        for dx in (0, 34):
            ctx.new_path(); ctx.save(); ctx.translate(sx + dx, FLOOR + 70); ctx.scale(15, 30); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc(col)); ctx.fill()
            ctx.new_path(); ctx.save(); ctx.translate(sx + dx, FLOOR + 58); ctx.scale(12, 12); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f6f2ea'), 0.8); ctx.fill()

def bed_back(ctx, t):
    # headboard (left) + pillows
    rrect(ctx, BED_X0 - 30, 1110, 40, FLOOR - 1110, 10, hexc('#7a4a2a'))
    rrect(ctx, BED_X0 - 36, 1096, 52, 26, 10, hexc('#8e5a34'))
    # mattress
    rrect(ctx, BED_X0, MT, BED_X1 - BED_X0, 46, 12, hexc('#eae4d6'))
    rect(ctx, BED_X0 + 6, MT + 30, BED_X1 - BED_X0 - 12, 6, hexc('#cfc6b2'))
    rrect(ctx, BED_X0 + 8, MT - 34, 120, 38, 16, hexc('#f6f2ea'))

def bed_front(ctx, t):
    # quilt hanging over the side + frame + legs + footboard
    rrect(ctx, BED_X0 + 130, MT + 8, BED_X1 - BED_X0 - 140, 62, 10, hexc('#5a7fc0'))
    for k in range(6): rect(ctx, BED_X0 + 160 + k * 90, MT + 8, 4, 62, hexc('#4a6aa6'))
    rect(ctx, BED_X0, MT + 66, BED_X1 - BED_X0, 24, hexc('#7a4a2a'))
    for bx in (BED_X0 + 10, BED_X1 - 30): rect(ctx, bx, MT + 90, 20, FLOOR - MT - 90, hexc('#5a3a22'))
    rrect(ctx, BED_X1 - 16, 1220, 34, FLOOR - 1220, 10, hexc('#7a4a2a'))
    rrect(ctx, BED_X1 - 22, 1206, 46, 24, 10, hexc('#8e5a34'))

NS_X = 960
def nightstand(ctx, t, lamp=1.0):
    rect(ctx, NS_X - 64, 1250, 128, FLOOR - 1250, hexc('#6a4228')); rect(ctx, NS_X - 70, 1244, 140, 12, hexc('#8a5a34'))
    rect(ctx, NS_X - 50, 1290, 100, 4, hexc('#4a2e1c')); circle(ctx, NS_X, 1320, 5, hexc('#d9a441'))
    # lamp
    line(ctx, [(NS_X + 30, 1244), (NS_X + 30, 1150)], 6, hexc('#c99a4a'))
    ctx.new_path(); ctx.move_to(NS_X + 2, 1160); ctx.line_to(NS_X + 58, 1160); ctx.line_to(NS_X + 48, 1110); ctx.line_to(NS_X + 12, 1110); ctx.close_path(); setc(ctx, hexc('#f2d9a6')); ctx.fill()
    warmglow(ctx, NS_X + 30, 1150, 260, 0.22 * lamp)

def crib(ctx, t, a=1.0):
    x0, x1, y0 = 30, 170, 1250
    rect(ctx, x0, y0, x1 - x0, 8, hexc('#e8dcc4'), a); rect(ctx, x0, y0 + 110, x1 - x0, 10, hexc('#e8dcc4'), a)
    for k in range(8): rect(ctx, x0 + 4 + k * 18, y0, 5, 120, hexc('#e8dcc4'), a)
    for bx in (x0, x1 - 8): rect(ctx, bx, y0 - 10, 8, FLOOR - y0 + 10, hexc('#d8ccb4'), a)
    circle(ctx, 90, y0 + 92, 14, hexc('#3d86f0'), a); rrect(ctx, 100, y0 + 86, 46, 22, 10, hexc('#ffd1dc'), a)

def cane(ctx, a=1.0):
    line(ctx, [(NS_X - 80, FLOOR), (NS_X - 64, 1270)], 7, hexc('#5a3e28'), a)
    ctx.new_path(); ctx.arc(NS_X - 52, 1272, 12, math.pi, 2 * math.pi); ctx.set_line_width(7); setc(ctx, hexc('#5a3e28'), a); ctx.stroke()

def phone(ctx, x, y, a=1.0):
    rrect(ctx, x - 9, y - 16, 18, 32, 4, hexc('#22252e'), a); rect(ctx, x - 6, y - 12, 12, 22, hexc('#9fd3ff'), a)
    glow(ctx, x, y, 30, hexc('#9fd3ff'), 0.35 * a)

def firefly(ctx, x, y, s, t, a=1.0):
    fl = 0.75 + 0.25 * math.sin(t * 11)
    glow(ctx, x, y, 26 * s, FF_GLOW, 0.6 * a * fl)
    circle(ctx, x, y, 4.5 * s, FIREFLY, a)

def fly(ctx, t, t0, A, B, dur=1.0, s=1.0):
    """a firefly travelling from A to B starting at t0; returns True once landed"""
    p = (t - t0) / dur
    if p < 0: return False
    if p >= 1: return True
    q = eio(p)
    x, y = bez(A, B, q, 140)
    x += 10 * math.sin(p * 14)
    for k in range(6):
        qq = q - (k + 1) * 0.025
        if qq < 0: break
        tx, ty = bez(A, B, qq, 140)
        circle(ctx, tx + 10 * math.sin((p - (k + 1) * 0.025) * 14), ty, 3.2 * s * (1 - k / 7), FIREFLY, 0.5 * (1 - k / 6))
    firefly(ctx, x, y, s * (1.6 - 0.6 * q) if p < 0.2 else s, t)
    return False

NS_JAR = (NS_X - 22, 1244)

# ------------------------------------------------------------------ people
def her(t, i):
    x = HER_X; hip = (x, MT - 2)
    old = i >= 5
    d = dict(x=x, ground=MT, u=U, f=1, pose=dict(FOLD), hip=hip, coat=HERC0 if i < 4 else hexc('#b86a8a'), skirt=True, skirt_len=0.1, buttons=(0, 0),
             hair=HER_HAIR0 if not old else ('bun', GREY), mouth='smile', brow='up', glasses=old, age=1.0 if old else 0.0)
    if i == 6:   # in bed, propped on pillows, legs under the blanket
        d.update(x=290, hip=(290, MT - 4), pose=dict(lean=-0.25, head=0.18, bl=(1.55, 0.02), fl=(1.6, 0.0), ba=(0.5, 0.5), fa=(0.9, 0.5)),
                 coat=hexc('#a98cc8'), skirt=False, brow='flat', mouth='flat')
    return d

def him(t, i):
    x = HIS_X
    old = i >= 5
    d = dict(x=x, ground=MT, u=U, f=-1, pose=dict(FOLD), hip=(x, MT - 2), coat=HISC0 if i < 4 else hexc('#4a7a6a'), skirt=False, buttons=(0, 0),
             hair=HIS_HAIR0 if not old else ('short', GREY), mouth='smile', brow='up', glasses=old, age=1.0 if old else 0.0)
    if i == 6:
        d.update(x=445, hip=(445, MT - 2), coat=hexc('#7a5a3a'), pose=dict(FOLD, lean=0.12, head=0.05))
    return d

def blanket(ctx, t):
    ctx.new_path(); ctx.move_to(248, MT - 20)
    ctx.curve_to(330, MT - 52, 420, MT - 46, 500, MT - 36); ctx.curve_to(560, MT - 30, 590, MT - 10, 610, MT + 10); ctx.line_to(248, MT + 10); ctx.close_path()
    setc(ctx, hexc('#5a7fc0')); ctx.fill()
    line(ctx, [(256, MT - 22), (330, MT - 48), (420, MT - 44), (500, MT - 34)], 5, hexc('#7fa2dc'))

def kids(ctx, t):
    out = []
    for j, (x, col, hair) in enumerate([(505, '#e9a23b', ('pony', hexc('#4a2a1a'))), (575, '#2e9a6a', ('short', hexc('#2a1a10')))]):
        d = dict(x=x, ground=MT, u=30, f=1 if j == 0 else -1, pose=dict(FOLD), hip=(x, MT - 2), coat=hexc(col), skirt=j == 0, skirt_len=0.1,
                 buttons=(0, 0), hair=hair, headr=1.15, mouth='smile', brow='up')
        out.append(draw_figure(ctx, alive(d, t, 5 + j)))
    return out

# ------------------------------------------------------------------ camera
CAM = [(0, 1.25, 600, 1130), (6.8, 1.28, 590, 1130), (7.4, 1.14, 590, 1100), (15.9, 1.17, 590, 1100), (16.2, 1.3, 480, 1130),
       (21.0, 1.38, 450, 1135), (22.2, 1.38, 450, 1135), (24.6, 1.18, 560, 1110), (30, 1.15, 580, 1105)]

def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

SY = 1250   # screen y of the camera focus

def frame(ctx, t, cache):
    i = seg(t); dt = sat(t)
    z, cx, cy = cam(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, t)
    shelves(ctx, t)
    nightstand(ctx, t, lamp=1.0 - 0.5 * (i == 6))
    if i == 1: crib(ctx, t)
    if i >= 5: cane(ctx)
    bed_back(ctx, t)
    bubbles = []
    hs = hm = None
    # how many fireflies are in the nightstand jar right now
    nsn = 0
    if i == 6:
        hd = her(t, i)
        hd['eyes_closed'] = t > 23.4 or (t < 20.6 and int(t * 0.8) % 3 == 0)
        if WHISPER[0] < t < 23.4: hd['mouth'] = 'o' if int(t * 3) % 2 else 'smile'; hd['brow'] = 'up'
        elif t >= 23.4: hd['mouth'] = 'smile'; hd['brow'] = 'up'
        hd['fa_t'] = (lambda sk: (sk['sh'][0] + 1.15 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))   # hand resting on the blanket towards him
        hd['front_extra'] = (lambda c_, sk: blanket(c_, t))
        hs = draw_figure(ctx, alive(hd, t, 1))
    # fold-leg sitters are drawn after the back of the bed
    if i == 4:   # she is away: her cardigan folded on her side
        rrect(ctx, HER_X - 40, MT - 22, 80, 24, 8, hexc('#e06b84'))
        rrect(ctx, HER_X - 30, MT - 30, 60, 12, 6, hexc('#c85a72'))
    elif i < 6:
        hd = her(t, i)
        talk = (i == 0 and 4.3 < t < 6.2) or (i in (1, 2, 3, 5) and 0.75 < dt < 1.15)
        if talk: hd['mouth'] = 'o' if int(t * 7) % 2 else 'smile'
        if i == 0 and t < 1.5: hd['pose'] = dict(FOLD, head=-0.06)
        hs = draw_figure(ctx, alive(hd, t, 1))
    md = him(t, i)
    talk = (i == 0 and 2.0 < t < 3.8) or (i in (1, 2, 3, 5) and 0.25 < dt < 0.65) or (i == 6 and HIS_SAY[0] < t < HIS_SAY[1] - 0.4)
    if talk: md['mouth'] = 'o' if int(t * 7) % 2 else 'smile'
    if i == 4:   # on the phone with her
        md['x'] = 600; md['hip'] = (600, MT - 2)
        md['fa_t'] = (lambda sk: (sk['head'][0] - 0.05 * sk['u'] * sk['f'], sk['head'][1] + 0.15 * sk['u']))
        md['pose'] = dict(FOLD, head=0.12); md['mouth'] = 'smile'; md['brow'] = 'up'
    if i == 6:
        md['brow'] = 'flat' if t < WHISPER[0] else 'up'
        if t > 20.0: md['fa_t'] = (lambda sk: (hs['hand_f'][0] + 8, hs['hand_f'][1] - 6))
        if t > BRIGHT: md['mouth'] = 'o' if t < BRIGHT + 0.8 else 'smile'
    hm = draw_figure(ctx, alive(md, t, 2))
    if i == 4:
        phone(ctx, hm['hand_f'][0] - 4, hm['hand_f'][1] - 10)
    if i == 2: kids(ctx, t)
    if i == 6 and t > FLARE + 0.2: tear_drops(ctx, hm, t - FLARE - 0.2, rate=1.2)
    bed_front(ctx, t)
    # ----- fireflies from words to the nightstand jar
    flying = []
    if i == 0:
        mh = (hm['head'][0] - 14, hm['head'][1] + 8); mh2 = (hs['head'][0] + 14, hs['head'][1] + 8)
        if fly(ctx, t, 3.0, mh, (NS_JAR[0], NS_JAR[1] - 30), 1.1): nsn += 1
        if fly(ctx, t, 5.3, mh2, (NS_JAR[0], NS_JAR[1] - 30), 1.3): nsn += 1
        if 2.0 < t < 4.0: bubbles.append((hm['head'], ["You hummed", "while cooking."], sstep(2.0, 2.2, t) * (1 - sstep(3.8, 4.0, t))))
        if 4.3 < t < 6.5: bubbles.append((hs['head'], ["You waited for me", "in the rain."], sstep(4.3, 4.5, t) * (1 - sstep(6.3, 6.5, t))))
    elif i in (1, 2, 3, 5):
        mh = (hm['head'][0] - 14, hm['head'][1] + 8); mh2 = (hs['head'][0] + 14, hs['head'][1] + 8)
        if fly(ctx, t, SEGS[i][0] + 0.45, mh, (NS_JAR[0], NS_JAR[1] - 30), 0.75, 0.8): nsn += 1
        if fly(ctx, t, SEGS[i][0] + 0.95, mh2, (NS_JAR[0], NS_JAR[1] - 30), 0.75, 0.8): nsn += 1
        if i == 2:
            for j, kx in enumerate((505, 575)):
                if fly(ctx, t, SEGS[i][0] + 0.6 + j * 0.3, (kx, MT - 70), (NS_JAR[0], NS_JAR[1] - 30), 0.7, 0.6): nsn += 1
    elif i == 4:
        pp = (hm['hand_f'][0] - 4, hm['hand_f'][1] - 24)
        if 0.3 < dt < 1.6: bubbles.append((pp, ["The rain smelled", "like you."], sstep(0.3, 0.45, dt) * (1 - sstep(1.45, 1.6, dt))))
        if fly(ctx, t, SEGS[i][0] + 0.7, pp, (NS_JAR[0], NS_JAR[1] - 30), 0.8, 0.8): nsn += 1
        if fly(ctx, t, SEGS[i][0] + 1.0, (hm['head'][0] - 14, hm['head'][1] + 8), (NS_JAR[0], NS_JAR[1] - 30), 0.75, 0.8): nsn += 1
    elif i == 6:
        mh = (hm['head'][0] - 14, hm['head'][1] + 8)
        if HIS_SAY[0] < t < HIS_SAY[1]: bubbles.append((hm['head'], ["You squeezed", "my hand today."], sstep(HIS_SAY[0], HIS_SAY[0] + 0.2, t) * (1 - sstep(HIS_SAY[1] - 0.2, HIS_SAY[1], t))))
        if fly(ctx, t, 18.7, mh, (NS_JAR[0], NS_JAR[1] - 30), 1.1): nsn += 1
        if WHISPER[0] < t < WHISPER[1]: bubbles.append((hs['head'], ["...you."], sstep(WHISPER[0], WHISPER[0] + 0.3, t) * (1 - sstep(WHISPER[1] - 0.3, WHISPER[1], t)), 34))
    # nightstand jar (the first one, 1958)
    jar(ctx, NS_JAR[0], NS_JAR[1], 2 + (0 if i == 0 else 0) + nsn + (3 if i > 0 else 0), t, seed=3, bright=1.0 + 1.5 * sstep(FLARE, FLARE + 0.6, t),
        open_=sstep(FLARE, FLARE + 0.6, t))
    # ----- 2026: her word becomes the brightest firefly, every jar answers
    if i == 6 and t > BRIGHT:
        k = t - BRIGHT
        sx, sy = hs['head'][0] + 30, hs['head'][1] - 10
        bx, by = lerp(sx, 450, eout(k / 1.6)), lerp(sy, 1040, eout(k / 1.6)) + 8 * math.sin(k * 3)
        big = 1.0 + 1.6 * sstep(0, 0.6, k)
        warmglow(ctx, bx, by, 380 * sstep(0, 1.0, k), 0.35, (0.9, 1.0, 0.5))
        firefly(ctx, bx, by, big * 1.6, t)
        if k < 1.0:
            q = k
            for j in range(12):
                aa = j / 12 * 6.283
                star(ctx, bx + math.cos(aa) * 120 * eout(q), by + math.sin(aa) * 120 * eout(q), 9 * (1 - q), hexc('#fff8c4'), 1 - q)
    if i == 6 and t > FLARE:
        k = t - FLARE
        rnd = random.Random(21)
        for j in range(70):
            sx, sy = jar_slot(j % 27) if j < 60 else NS_JAR
            sy -= 30
            st = rnd.uniform(0, 1.4)
            if k < st: continue
            p = k - st
            ox = 430 + rnd.uniform(-60, 60); oy = 1140 + rnd.uniform(-40, 40)
            R = rnd.uniform(150, 420); om = rnd.uniform(0.25, 0.55) * (1 if j % 2 else -1); a0 = rnd.uniform(0, 6.3)
            tx = ox + R * math.cos(a0 + om * p); ty = oy + R * 0.55 * math.sin(a0 + om * p) - 60
            e = eout(p / 1.8)
            x = lerp(sx, tx, e); y = lerp(sy, ty, e)
            fl = 0.6 + 0.4 * math.sin(t * 6 + j)
            glow(ctx, x, y, 16, FF_GLOW, 0.5 * fl)
            circle(ctx, x, y, 3.2, FIREFLY, 0.8 + 0.2 * fl)
        warmglow(ctx, 440, 1150, 520, 0.16 * sstep(0, 1.2, k), (0.85, 1.0, 0.5))
    ctx.restore()
    # time-jump flash
    for (t0, _) in SEGS[1:]:
        if t0 - 0.12 < t < t0 + 0.22:
            k = 1 - abs(t - t0) / (0.12 if t < t0 else 0.22)
            ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1.0, 0.95, 0.75, 0.16 * k); ctx.fill()
    for b in bubbles:
        tip, lines, a = b[0], b[1], b[2]; fs = b[3] if len(b) > 3 else 42
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 36 * z, lines, a, fs=fs)
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # year label (under the captions, above the room)
    if t < 24.8:
        ya = min(sstep(SEGS[i][0] + 0.05, SEGS[i][0] + 0.3, t) if i > 0 else sstep(0.2, 0.6, t), 1 - sstep(24.4, 24.8, t))
        label(ctx, SEGS[i][1], FW / 2, 560, 54, '#ffe9b0', ya, bg='#2a2f52')
    # captions (top band only)
    captions(ctx, t, "THEIR ONE RULE BEFORE SLEEP:", "ONE THING YOU LOVED TODAY.", 0.2, 1.2, 6.9)
    captions(ctx, t, "YEAR AFTER YEAR,", "NOT ONE NIGHT SKIPPED.", 7.6, 8.3, 12.1)
    a = sstep(12.6, 13.0, t) * (1 - sstep(14.0, 14.3, t))
    atext(ctx, "NOT EVEN NIGHTS APART.", FW / 2, 380, 66, hexc('#ffd27a'), a)
    a = sstep(14.5, 14.9, t) * (1 - sstep(15.8, 16.1, t))
    atext(ctx, "THE JARS KEPT FILLING.", FW / 2, 380, 66, hexc('#ffffff'), a)
    captions(ctx, t, "HER VOICE WAS ALMOST GONE.", "HE STILL SAID HIS.", 16.4, 17.5, 20.0)
    captions(ctx, t, "SHE HAD ONE WORD LEFT.", "THE BRIGHTEST ONE YET.", 20.3, 21.9, 24.6)
    if t > 25.0:
        thesis(ctx, t, 25.1, "SMALL WORDS, EVERY NIGHT,", "FOR A", "LIFETIME.", "Tag who you say goodnight to.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
