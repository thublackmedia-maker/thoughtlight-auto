from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'tk', 15.0)
FLOOR = 1350
CARX = 640
UC = 44          # in-car figure scale
US = 58          # standing figure scale
DADC = hexc('#4f7fc0'); SONC = hexc('#e07a3a'); CARC = hexc('#5b6f8f'); SCARC = hexc('#c23b3b')

# ---------------- speed / scroll ----------------
STOPS = [(1.7, 3.0, 'SCHOOL'), (4.1, 5.4, 'PRACTICE'), (6.5, 8.3, '3 AM'), (9.4, 11.0, 'COLLEGE')]
def speed(t):
    v = 820.0
    for (a, b, _) in STOPS:
        v *= 1 - sstep(a - 0.45, a, t) * (1 - sstep(b, b + 0.45, t))
    if 13.6 < t: v *= 1 - 0.45 * sstep(13.6, 16.0, t)
    v *= 1 - sstep(16.4, 17.2, t) * (1 - sstep(24.0, 24.8, t))
    if 16.2 < t < 17.0: v *= 0.75 + 0.25 * math.sin(t * 40)
    return v
_TS = np.arange(0, TOTAL + 1.0, 1 / 240.0)
_S = np.concatenate([[0], np.cumsum([speed(x) / 240.0 for x in _TS[:-1]])])
def S(t): return float(np.interp(t, _TS, _S))
LMX = {name: S(a) + CARX - 360 for (a, b, name) in STOPS}

def fuel(t):
    f = 1.0
    for (a, b, _) in STOPS: f -= 0.2 * sstep(b - 0.4, b + 0.1, t)
    f -= 0.12 * sstep(13.0, 16.0, t); f -= 0.08 * sstep(16.0, 17.0, t)
    f += 1.0 * sstep(20.9, 22.3, t)
    return clamp(f)

def kid_scale(t): return kf(t, [(0, 0.46), (3.6, 0.46), (3.8, 0.6), (5.9, 0.6), (6.1, 0.8), (8.8, 0.8), (9.0, 0.96)])

SKY = [(0, '#6f9fd6', '#bcd6ef', 0.0), (5.6, '#6f9fd6', '#bcd6ef', 0.0), (6.3, '#0b1030', '#1e2550', 0.62), (8.4, '#0b1030', '#1e2550', 0.62),
       (9.1, '#5f93cf', '#cde0f2', 0.0), (12.5, '#6c8fc8', '#f0c890', 0.05), (14.5, '#3a3f78', '#e88a5a', 0.25), (16.4, '#0b1030', '#1e2550', 0.66),
       (23.6, '#0b1030', '#1e2550', 0.64), (25.6, '#3a3f78', '#f2a46a', 0.2), (30, '#4d5d9c', '#ffc890', 0.1)]
def sky(t):
    for (t0, a0, b0, d0), (t1, a1, b1, d1) in zip(SKY, SKY[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return mixc(hexc(a0), hexc(a1), k), mixc(hexc(b0), hexc(b1), k), lerp(d0, d1, k)
    return hexc(SKY[-1][1]), hexc(SKY[-1][2]), SKY[-1][3]

# ---------------- props ----------------
CS = 1.45
BODY_PTS = [(-130, -28), (130, -28), (133, -62), (96, -71), (60, -73), (30, -113), (-96, -115), (-126, -76)]
WIN_F = [(52, -76), (27, -107), (-22, -108), (-22, -76)]
WIN_B = [(-31, -76), (-31, -108), (-90, -110), (-114, -78)]
def car_path(ctx, x, g, pts, s=CS):
    ctx.move_to(x + pts[0][0] * s, g + pts[0][1] * s)
    for (px, py) in pts[1:]: ctx.line_to(x + px * s, g + py * s)
    ctx.close_path()

def wheel(ctx, x, y, r, rot):
    circle(ctx, x, y, r, hexc('#15171f')); circle(ctx, x, y, r * 0.55, hexc('#9aa3b5'))
    for k in range(5):
        a = rot + k * 1.2566
        line(ctx, [(x, y), (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5)], 3, hexc('#5a6070'))

def car_body(ctx, x, g, col, rot, head=0.0, tail=0.0, hazard=0.0, a=1.0):
    s = CS
    ctx.new_path(); car_path(ctx, x, g, BODY_PTS); car_path(ctx, x, g, WIN_F); car_path(ctx, x, g, WIN_B)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); setc(ctx, col, a); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    for pts in (WIN_F, WIN_B):
        ctx.new_path(); car_path(ctx, x, g, pts); setc(ctx, hexc('#bfe0ff'), 0.16 * a); ctx.fill()
    rect(ctx, x - 128 * s, g - 50 * s, 258 * s, 4, hexc('#ffffff'), 0.25 * a)
    line(ctx, [(x - 26 * s, g - 74 * s), (x - 26 * s, g - 32 * s)], 3, hexc('#000000'), 0.25 * a)
    rrect(ctx, x - 14 * s, g - 58 * s, 16, 6, 3, hexc('#d9dee8'), a)
    for wx in (-82, 84):
        circle(ctx, x + wx * s, g - 22 * s, 30 * s, hexc('#0d0f16'), a)
    for wx in (-82, 84): wheel(ctx, x + wx * s, g - 22 * s, 22 * s, rot)
    rrect(ctx, x + 124 * s, g - 60 * s, 12, 14, 4, hexc('#fff3c4'), a)
    rrect(ctx, x - 136 * s, g - 60 * s, 10, 14, 4, hexc('#e0303a'), a)
    if hazard > 0:
        for hx in (x + 128 * s, x - 132 * s): glow(ctx, hx, g - 54 * s, 60, hexc('#ffae2a'), 0.8 * hazard)
    rect(ctx, x - 122 * s, g - 66 * s, 8, 10, hexc('#20242e'), a)          # fuel cap
    return dict(front=(x + 10 * s, g - 34 * s), back=(x - 62 * s, g - 34 * s), cap=(x - 118 * s, g - 61 * s), door=(x - 40 * s, g - 40 * s),
                head=(x + 136 * s, g - 53 * s), tail=(x - 136 * s, g - 53 * s))

def seated(t, x, y, u, col, hair, f=1, **kw):
    d = dict(x=0, ground=0, u=u, f=f, coat=col, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat',
             pose=dict(lean=0.05, head=0.0, bl=(1.5, 0.15), fl=(1.55, 0.1), ba=(0.5, 0.6), fa=(0.7, 0.9)))
    d['hip'] = (x, y); d.update(kw)
    return alive(d, t, x * 0.01)

def gascan(ctx, x, y, rot, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -20, -28, 40, 46, 6, hexc('#d1342f'), a); rect(ctx, -12, -36, 16, 9, hexc('#a82822'), a)
    line(ctx, [(10, -26), (30, -44)], 6, hexc('#2a2a2a'), a); rect(ctx, -14, -16, 28, 4, hexc('#ffffff'), 0.4 * a)
    ctx.restore()
    c, s_ = math.cos(rot), math.sin(rot)
    return (x + 30 * c + 44 * s_, y + 30 * s_ - 44 * c)

def gauge(ctx, X, Y, f, t, a=1.0, sc=1.0):
    if a <= 0: return
    R = 78 * sc
    rrect(ctx, X - R - 22, Y - R - 18, 2 * R + 44, R + 58, 22, hexc('#0e1226'), 0.82 * a)
    for i in range(11):
        ang = math.pi + i / 10 * math.pi
        r0 = R * (0.78 if i % 5 else 0.68)
        line(ctx, [(X + math.cos(ang) * r0, Y + math.sin(ang) * r0), (X + math.cos(ang) * R, Y + math.sin(ang) * R)], 3 if i % 5 else 5,
             hexc('#ff5a4a') if i < 2 else hexc('#e8ecff'), a)
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(26 * sc)
    for s_, xx in (('E', X - R * 0.55), ('F', X + R * 0.55)):
        ex = ctx.text_extents(s_); ctx.move_to(xx - ex[2] / 2, Y - R * 0.18); ctx.text_path(s_); setc(ctx, hexc('#ff6b5a') if s_ == 'E' else hexc('#e8ecff'), a); ctx.fill()
    ang = math.pi + f * math.pi + 0.02 * math.sin(t * 9)
    line(ctx, [(X, Y), (X + math.cos(ang) * R * 0.86, Y + math.sin(ang) * R * 0.86)], 6, hexc('#ffb347'), a)
    circle(ctx, X, Y, 9, hexc('#ffb347'), a)
    # pump icon + low warning
    lowk = 1.0 if f < 0.12 else 0.0
    blink = (0.5 + 0.5 * math.sin(t * 10)) * lowk
    cx_, cy_ = X, Y + 28 * sc
    rect(ctx, cx_ - 9, cy_ - 2, 18, 22, mixc(hexc('#6f7892'), hexc('#ff3b30'), lowk), a)
    rect(ctx, cx_ - 6, cy_ + 1, 12, 7, hexc('#0e1226'), a)
    if blink > 0: glow(ctx, cx_, cy_ + 9, 46, hexc('#ff3b30'), 0.8 * blink * a)

def streetlight(ctx, x, on):
    rect(ctx, x - 4, FLOOR - 330, 8, 330, hexc('#2a2f45')); line(ctx, [(x, FLOOR - 326), (x + 48, FLOOR - 340)], 6, hexc('#2a2f45'))
    rrect(ctx, x + 30, FLOOR - 344, 40, 12, 5, hexc('#fff1c8') if on else hexc('#4a4f60'))

def house(ctx, x, w, h, col, roof, win_on):
    rect(ctx, x, FLOOR - 40 - h, w, h, col)
    ctx.new_path(); ctx.move_to(x - 14, FLOOR - 40 - h); ctx.line_to(x + w / 2, FLOOR - 40 - h - h * 0.55); ctx.line_to(x + w + 14, FLOOR - 40 - h); ctx.close_path(); setc(ctx, roof); ctx.fill()
    for i in range(2):
        rect(ctx, x + 16 + i * (w - 56), FLOOR - 40 - h + 22, 24, 26, hexc('#ffd98a') if win_on else hexc('#2a3256'))

def landmark(ctx, name, x, t, night):
    if name == 'SCHOOL':
        rect(ctx, x - 120, FLOOR - 250, 240, 210, hexc('#a3503f')); rect(ctx, x - 130, FLOOR - 262, 260, 16, hexc('#7d3a2e'))
        for i in range(3): rect(ctx, x - 96 + i * 70, FLOOR - 220, 44, 46, hexc('#ffe7b0'))
        rect(ctx, x - 22, FLOOR - 140, 44, 100, hexc('#5a2b20')); line(ctx, [(x + 90, FLOOR - 262), (x + 90, FLOOR - 340)], 4, hexc('#dddddd'))
        rect(ctx, x + 92, FLOOR - 340, 44, 26, hexc('#3d6fd6'))
        return FLOOR - 300
    if name == 'PRACTICE':
        line(ctx, [(x - 110, FLOOR - 40), (x - 110, FLOOR - 190), (x + 110, FLOOR - 190), (x + 110, FLOOR - 40)], 8, hexc('#f2f2f2'))
        for i in range(9): line(ctx, [(x - 100 + i * 25, FLOOR - 186), (x - 100 + i * 25, FLOOR - 44)], 1.5, hexc('#ffffff'), 0.4)
        for j in range(6): line(ctx, [(x - 106, FLOOR - 180 + j * 24), (x + 106, FLOOR - 180 + j * 24)], 1.5, hexc('#ffffff'), 0.4)
        return FLOOR - 230
    if name == '3 AM':
        rect(ctx, x - 130, FLOOR - 240, 260, 200, hexc('#3c3550')); ctx.new_path(); ctx.move_to(x - 150, FLOOR - 240); ctx.line_to(x, FLOOR - 330); ctx.line_to(x + 150, FLOOR - 240); ctx.close_path(); setc(ctx, hexc('#2a2438')); ctx.fill()
        for i in range(3): rect(ctx, x - 100 + i * 75, FLOOR - 210, 46, 40, [hexc('#ff4fa3'), hexc('#4fd1ff'), hexc('#b26bff')][(i + int(t * 3)) % 3])
        rect(ctx, x - 20, FLOOR - 140, 40, 100, hexc('#ffd98a')); glow(ctx, x, FLOOR - 160, 90, hexc('#ffd98a'), 0.5)
        return FLOOR - 360
    if name == 'COLLEGE':
        rect(ctx, x - 150, FLOOR - 270, 300, 230, hexc('#d9d2c2')); ctx.new_path(); ctx.move_to(x - 165, FLOOR - 270); ctx.line_to(x, FLOOR - 340); ctx.line_to(x + 165, FLOOR - 270); ctx.close_path(); setc(ctx, hexc('#c8bfac')); ctx.fill()
        for i in range(5): rect(ctx, x - 130 + i * 62, FLOOR - 258, 16, 210, hexc('#f4efe4'))
        rect(ctx, x - 160, FLOOR - 52, 320, 12, hexc('#bdb5a3'))
        return FLOOR - 370
    return FLOOR - 300

LABELS = {'SCHOOL': 'SCHOOL', 'PRACTICE': 'PRACTICE', '3 AM': '3 AM. NO QUESTIONS.', 'COLLEGE': 'COLLEGE'}

CAM = [(0, 1.55, 640, 1440), (1.4, 1.15, 560, 1380), (6.2, 1.15, 560, 1380), (6.8, 1.3, 520, 1400), (8.4, 1.15, 560, 1380), (11.0, 1.15, 560, 1380),
       (12.2, 1.05, 700, 1370), (13.6, 1.12, 620, 1380), (16.8, 1.3, 640, 1400), (19.0, 1.45, 640, 1420), (19.8, 1.12, 420, 1380), (21.0, 1.25, 460, 1400),
       (22.6, 1.3, 520, 1400), (24.0, 1.2, 600, 1390), (30.0, 1.05, 640, 1360)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    top, bot, dark = sky(t)
    night = dark > 0.3
    sc = S(t)
    ctx.save(); world()
    vgrad(ctx, -800, FLOOR, top, bot, -600, 1900)
    if dark > 0.2:
        rnd = random.Random(2)
        for i in range(60): circle(ctx, rnd.uniform(-600, 1900), rnd.uniform(-500, 900), rnd.uniform(1, 2.2), hexc('#ffffff'), 0.7 * clamp((dark - 0.2) / 0.3))
        circle(ctx, 1150, 300, 40, hexc('#eef1ff'), 0.85 * clamp((dark - 0.2) / 0.3))
    # far hills (parallax .15) and houses (.45)
    off = -sc * 0.15
    ctx.new_path(); ctx.move_to(-800, FLOOR - 120)
    for i in range(0, 40):
        xx = -800 + i * 90; ctx.line_to(xx, FLOOR - 160 - 70 * math.sin((xx - off) * 0.004) - 40 * math.sin((xx - off) * 0.011))
    ctx.line_to(2800, FLOOR); ctx.line_to(-800, FLOOR); ctx.close_path(); setc(ctx, mixc(hexc('#2c3a6e'), top, 0.35)); ctx.fill()
    hp_ = 0.45; base = -sc * hp_
    k0 = int((-base - 900) // 260)
    for k in range(k0, k0 + 14):
        hx = base + k * 260; rnd = random.Random(k)
        house(ctx, hx, rnd.uniform(150, 200), rnd.uniform(110, 170), mixc(hexc('#3b4677'), top, 0.25), mixc(hexc('#283158'), top, 0.2), night and rnd.random() < 0.5)
    # sidewalk + streetlights (parallax 1)
    rect(ctx, -900, FLOOR - 40, 3000, 40, hexc('#3a405a') if not night else hexc('#262a3c'))
    lights = []
    k0 = int((sc - 900) // 420)
    for k in range(k0, k0 + 8):
        lx = k * 420 - sc + 200
        streetlight(ctx, lx, night)
        if night: lights.append((lx + 50, FLOOR - 330, 380, 0.85));
    # landmarks
    for (a, b, name) in STOPS:
        lx = LMX[name] - sc
        if -600 < lx < 1900:
            top_y = landmark(ctx, name, lx, t, night)
            if name == '3 AM': lights.append((lx, FLOOR - 160, 300, 0.7))
            cache.setdefault('lm', {})[name] = (lx, top_y)
    # road
    rect(ctx, -900, FLOOR, 3000, 170, hexc('#2b2d38'))
    for k in range(int((sc - 900) // 160), int((sc - 900) // 160) + 22):
        rect(ctx, k * 160 - sc, FLOOR + 82, 80, 8, hexc('#e8d27a'), 0.7)
    vgrad(ctx, FLOOR + 170, 2700, hexc('#1c1e28'), hexc('#0c0d12'), -900, 2100)
    post = []
    rot = sc / (22 * CS)
    # ---------- kids at stops (behind car) ----------
    ks = kid_scale(t)
    for (a, b, name) in STOPS:
        if not (a - 0.1 < t < b + 1.2): continue
        lx = LMX[name] - sc
        if name == '3 AM':
            # teen walks from the party house to the car
            q = sstep(a + 0.2, a + 1.2, t)
            x = lerp(lx, CARX - 140, q); al = 1 - sstep(a + 1.15, a + 1.35, t)
            kd = dict(x=x, ground=FLOOR - 20, u=US * 0.8, f=1, pose=walk_pose(t * 5, amp=0.4) if 0 < q < 1 else dict(STAND, head=0.3), coat=SONC, skirt=False,
                      buttons=(0, 0), hair=('short', BROWN), mouth='sad', brow='sad', alpha=al)
            if al > 0: draw_figure(ctx, alive(kd, t, 2))
        else:
            q = sstep(a + 0.1, a + 0.8, t)
            x = lerp(CARX - 140, lx + 40, q)
            al = 1 - sstep(b + 0.6, b + 1.1, t)
            kd = dict(x=x, ground=FLOOR - 20, u=US * ks, f=-1 if q < 1 else 1, pose=walk_pose(t * 5, amp=0.45) if 0 < q < 1 else dict(STAND), coat=SONC, skirt=False,
                      buttons=(0, 0), hair=('short', BROWN), mouth='smile', brow='flat', headr=1.12 if ks < 0.7 else 1.0, alpha=al)
            if q >= 1 and t < b + 0.9:
                kd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] - 0.95 * sk['u'] + 8 * math.sin(t * 12)))
            if al > 0:
                sk = draw_figure(ctx, alive(kd, t, 2))
                if name == 'PRACTICE': circle(ctx, sk['hip'][0] + 26, FLOOR - 32, 11, hexc('#f4f4f4'), al); circle(ctx, sk['hip'][0] + 26, FLOOR - 32, 4, hexc('#222222'), al)
                if name == 'COLLEGE':
                    rect(ctx, sk['hip'][0] - 70, FLOOR - 80, 54, 60, hexc('#c89a5a'), al); rect(ctx, sk['hip'][0] - 66, FLOOR - 136, 46, 56, hexc('#b98a4c'), al)
        lab = LABELS[name]; lm = cache.get('lm', {}).get(name)
        la = sstep(a - 0.2, a + 0.2, t) * (1 - sstep(b + 0.5, b + 0.9, t))
        if lm and la > 0: post.append(('label', lab, lm[0], lm[1], la))
    # ---------- son's own car overtakes (12.0-13.8) ----------
    if 11.8 < t < 14.0:
        q = (t - 11.8) / 2.2
        sxp = lerp(-500, 2000, eio(q))
        sd = seated(t, sxp + 10 * CS, FLOOR + 18 - 43 * CS, UC, SONC, ('short', BROWN), mouth='smile')
        draw_figure(ctx, sd)
        car_body(ctx, sxp, FLOOR + 18, SCARC, rot * 1.8)
    # ---------- son arrives at night (19.4+) ----------
    son_car_x = None
    if t > 19.3:
        son_car_x = kf(t, [(19.3, -700), (20.3, CARX - 520)]) - (sc - S(19.3)) * 0
        son_car_x -= (sc - S(24.0)) if t > 24.0 else 0
        if t < 20.4:
            sd = seated(t, son_car_x + 10 * CS, FLOOR + 18 - 43 * CS, UC, SONC, ('short', BROWN), mouth='flat')
            draw_figure(ctx, sd)
        car_body(ctx, son_car_x, FLOOR + 18, SCARC, (son_car_x + 700) / (22 * CS))
        if t < 24.0:
            hx = son_car_x + 136 * CS
            post.append(('beam', hx, FLOOR + 18 - 53 * CS, sstep(19.3, 19.5, t)))
            lights.append((hx + 160, FLOOR - 40, 420, 0.9))
    # ---------- dad's car with passengers ----------
    cb = dict(front=(CARX + 10 * CS, FLOOR - 34 * CS), back=(CARX - 62 * CS, FLOOR - 34 * CS))
    g = sstep(4.0, 16.0, t)
    dad_hair = ('short', mixc(BROWN, GREY, g))
    dad_out = 21.9 < t < 23.5
    son_out = 20.2 < t < 23.5
    dad_seat = cb['front'] if t < 23.5 else cb['back']
    if not dad_out:
        dd = seated(t, dad_seat[0], dad_seat[1] + 18 - 9 * CS, UC, DADC, dad_hair, glasses=g > 0.5, mouth='smile', brow='flat')
        if 14.5 < t < 23.5: dd['mouth'] = 'flat'; dd['brow'] = 'sad'
        if 17.6 < t < 19.6:
            dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.2 * sk['u'])); dd['pose'] = dict(dd['pose'], head=0.35)
        if t > 20.9: dd['brow'] = 'up'; dd['mouth'] = 'o' if t < 21.9 else 'smile'
        if t > 23.5: dd['mouth'] = 'smile'; dd['brow'] = 'up'; dd['eyes_closed'] = t > 26
        if t < 23.5 and t < 17.2: dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        dsk = draw_figure(ctx, dd)
        if 17.6 < t < 19.6:
            h = dsk['hand_f']; rrect(ctx, h[0] - 6, h[1] - 18, 12, 20, 3, hexc('#14161f'))
            post.append(('phone', h[0], h[1] - 8)); lights.append((h[0], h[1] - 8, 160, 0.5))
        if 26 < t: post.append(('tear', dsk, t))
    kid_in = (t < 1.75) or (3.5 < t < 4.15) or (5.9 < t < 6.5) or (7.7 < t < 9.45)
    if kid_in:
        kd = seated(t, cb['back'][0], cb['back'][1] + 18 - 9 * CS, UC * ks, SONC, ('short', BROWN), headr=1.12 if ks < 0.7 else 1.0)
        if 7.7 < t < 9.45: kd['mouth'] = 'flat'; kd['brow'] = 'sad'; kd['pose'] = dict(kd['pose'], head=0.3)
        draw_figure(ctx, kd)
    if t >= 23.5:
        sd = seated(t, cb['front'][0], cb['front'][1] + 18 - 9 * CS, UC, SONC, ('short', BROWN), mouth='smile', brow='up')
        sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        draw_figure(ctx, sd)
    haz = (1.0 if (17.2 < t < 23.6 and int(t * 2.2) % 2 == 0) else 0.0)
    info = car_body(ctx, CARX, FLOOR + 18, CARC, rot, hazard=haz)
    # wheel/road jiggle & exhaust puffs
    if speed(t) > 40:
        for k in range(3):
            ph = (t * 2.2 + k / 3) % 1
            circle(ctx, info['tail'][0] - 20 - ph * 90, info['tail'][1] + 40 - ph * 30, 6 + ph * 14, hexc('#c9ccd3'), 0.25 * (1 - ph))
    if 16.1 < t < 17.3:
        for k in range(4):
            ph = ((t - 16.1) * 1.6 + k / 4) % 1
            circle(ctx, info['tail'][0] - 30 - ph * 70, info['tail'][1] + 30 - ph * 60, 10 + ph * 20, hexc('#5a5d66'), 0.5 * (1 - ph))
    lights.append((info['head'][0] + 120, FLOOR - 40, 380, 0.8 if night and t < 17.2 or t > 23.6 else 0.0))
    if 17.2 < t < 23.6 and haz: lights.append((CARX, FLOOR - 60, 300, 0.35))
    # ---------- refill scene: son + gas can, dad steps out ----------
    if son_out:
        sxp = kf(t, [(20.2, son_car_x + 40 if son_car_x else CARX - 480), (20.9, info['cap'][0] - 58)])
        if t > 22.2: sxp = kf(t, [(22.2, info['cap'][0] - 58), (22.6, CARX - 120)])
        sdd = dict(x=sxp, ground=FLOOR - 20, u=US, f=1, pose=walk_pose(t * 5, amp=0.45) if (20.2 < t < 20.9 or 22.2 < t < 22.6) else dict(STAND),
                   coat=SONC, skirt=False, buttons=(0, 0), hair=('short', BROWN), mouth='flat', brow='sad')
        pour = sstep(20.9, 21.15, t) * (1 - sstep(22.0, 22.2, t))
        sdd['fa_t'] = (lambda sk, p=pour: (lerp(sk['sh'][0] + 0.5 * sk['u'], info['cap'][0] - 36, p), lerp(sk['sh'][1] + 1.05 * sk['u'], info['cap'][1] - 8, p)))
        if t > 22.0: sdd['mouth'] = 'smile'; sdd['brow'] = 'up'
        if 22.6 < t < 23.5:
            sdd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] + 0.1 * sk['u'])); sdd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] - 0.05 * sk['u']))
        ssk = draw_figure(ctx, alive(sdd, t, 5))
        if t < 22.2:
            h = ssk['hand_f']; nz = gascan(ctx, h[0], h[1] + 18, 0.9 * pour)
            if pour > 0.6:
                post.append(('stream', nz, info['cap']))
    if dad_out:
        dxp = kf(t, [(21.9, CARX - 20), (22.5, CARX - 40)])
        ddd = dict(x=dxp, ground=FLOOR - 20, u=US, f=-1, pose=dict(STAND, lean=0.12), coat=DADC, skirt=False, buttons=(0, 0), hair=dad_hair, glasses=True,
                   mouth='smile', brow='up')
        if t > 22.6:
            ddd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.8 * sk['u'], sk['sh'][1] + 0.1 * sk['u'])); ddd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] - 0.05 * sk['u']))
        dsk2 = draw_figure(ctx, alive(ddd, t, 6))
        post.append(('tear', dsk2, t - 21.9))
        if t > 22.8: post.append(('hearts', (dsk2['head'][0] - 40, dsk2['head'][1] - 40), t - 22.8))
    ctx.restore()

    # ---------- lighting ----------
    if dark > 0.02:
        darkmask(ctx, M, z, dark, lights, t)
    ctx.save(); world()
    for p in post:
        if p[0] == 'beam':
            _, hx, hy, a = p
            ctx.new_path(); ctx.move_to(hx, hy - 8); ctx.line_to(hx + 520, hy - 70); ctx.line_to(hx + 520, hy + 90); ctx.close_path()
            gr = cairo.LinearGradient(hx, hy, hx + 520, hy); gr.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35 * a); gr.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
            ctx.set_source(gr); ctx.fill()
        elif p[0] == 'phone':
            glow(ctx, p[1], p[2], 40, hexc('#9fd3ff'), 0.6); rrect(ctx, p[1] - 4, p[2] - 8, 8, 14, 2, hexc('#cfe9ff'), 0.9)
        elif p[0] == 'stream':
            (nx, ny), (cx_, cy_) = p[1], p[2]
            for k in range(8):
                ph = ((t * 3) + k / 8) % 1
                circle(ctx, lerp(nx, cx_, ph), lerp(ny, cy_, ph) - 20 * math.sin(ph * math.pi), 3.5, hexc('#ffcf5a'), 0.9)
        elif p[0] == 'tear':
            tear_drops(ctx, p[1], p[2], rate=0.9)
        elif p[0] == 'hearts':
            for k in range(3):
                ph = (p[2] * 0.6 + k / 3) % 1
                heart(ctx, p[1][0] + k * 30, p[1][1] - ph * 120, 12, hexc('#ff6b8b'), (1 - ph) * 0.9)
    if night or t > 23.6:
        hx, hy = info['head']
        a = 1.0 if (t < 17.2 or t > 23.6) else 0.0
        if a > 0:
            ctx.new_path(); ctx.move_to(hx, hy - 8); ctx.line_to(hx + 560, hy - 80); ctx.line_to(hx + 560, hy + 100); ctx.close_path()
            gr = cairo.LinearGradient(hx, hy, hx + 560, hy); gr.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.3 * clamp(dark * 2)); gr.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
            ctx.set_source(gr); ctx.fill()
    if 21.0 < t < 22.6:
        for k in range(8):
            ph = ((t * 1.6) + k / 8) % 1
            star(ctx, info['cap'][0] + 10 + (k % 4) * 14, info['cap'][1] - ph * 120, 5, hexc('#fff3c4'), (1 - ph))
    ctx.restore()
    for p in post:
        if p[0] == 'label':
            X, Y = M(p[2], p[3]); label(ctx, p[1], X, Y - 10, 46, '#ffffff', p[4], bg='#151a30')
    # ---------- gauge HUD ----------
    gx, gy = M(CARX, FLOOR - 250)
    ga = (1 - sstep(25.0, 25.6, t))
    gauge(ctx, gx, gy - 60, fuel(t), t, ga, 1.3)
    # ---------- captions / thesis ----------
    captions(ctx, t, "HE DROVE YOU EVERYWHERE...", "...BUT WHO FILLS HIS TANK?", 0.5, 2.0, 25.0)
    if t > 25.0:
        thesis(ctx, t, 25.3, "HE DROVE YOU EVERYWHERE.", "NOW IT'S YOUR TURN", "TO DRIVE HOME TO HIM.", "Call your dad today.")
    vignette(ctx, 0.5)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
