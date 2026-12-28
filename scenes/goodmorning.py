from kit import *

# EVERY GOOD MORNING – from her first college morning, Dad sends the same 6:30 AM text. She barely
# replies; the yellow text bubbles float up and pile in the corner of her dorm like balloons (exam
# morning, rain morning, the morning after a breakup: "Proud of you anyway."). The night before
# graduation she pours every one of them into a thick yellow book. Graduation day she gives Dad the
# book; he opens it and every good morning flies out and fills his kitchen. Next morning, 6:30 AM,
# his phone buzzes: "Good morning, Dad."
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'gm', 15.0)

FL = 1400
SY = 1150
YEL = hexc('#ffd84a'); YEL_D = hexc('#e0a91c'); PINK = hexc('#ff9fbf'); PINK_D = hexc('#d9607f')
HERC = hexc('#3f8f8a'); HER_H = hexc('#3a2418')
DADC = hexc('#9a6a46'); DAD_H = mixc(hexc('#3a2418'), GREY, 0.75)

# timeline
A_END = 5.0
B1, B2, B3, C0, D0, E0 = 5.0, 7.5, 10.0, 12.8, 15.4, 22.6
GIVE = 17.2; TAKE = 17.6; OPEN = 18.6; BURST = 18.85
BUZZ = 23.2; THESIS = 25.0
CUTS = [B1, B2, B3, C0, D0, E0]

SITP = dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
NIGHT_PH = (515, FL - 104)     # phone on nightstand
DESK_PH = (365, FL - 156)      # phone on desk
BED_PH = (640, FL - 70)        # phone on the bed (2022)
BOOK = (250, FL - 156)         # the book on the desk (2023)

def girl(x, g, f, **kw):
    d = dict(x=x, ground=g, u=50, f=f, pose=dict(STAND), coat=HERC, skirt=False, buttons=(0, 0), hair=('pony', HER_H),
             mouth='smile', brow='flat', headr=1.05)
    d.update(kw); return d

def dad(x, g, f, **kw):
    d = dict(x=x, ground=g, u=54, f=f, pose=dict(STAND), coat=DADC, skirt=False, buttons=(0, 0), hair=('short', DAD_H),
             glasses=True, age=0.0, mouth='smile', brow='flat', headr=1.02)
    d.update(kw); return d

# ------------------------------------------------------------------ the text bubbles
def sun_icon(ctx, x, y, r, a=1.0, col=hexc('#ff9a1f')):
    for k in range(8):
        ang = k * math.pi / 4
        line(ctx, [(x + math.cos(ang) * r * 1.35, y + math.sin(ang) * r * 1.35), (x + math.cos(ang) * r * 1.85, y + math.sin(ang) * r * 1.85)], r * 0.32, col, a)
    circle(ctx, x, y, r, col, a)

def sms(ctx, x, y, txt, s=1.0, a=1.0, col=YEL, edge=YEL_D, fs=30, glowk=0.0):
    """a phone text bubble centred at x,y (with a little sun), scale s"""
    if a <= 0 or s <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(fs)
    tw = ctx.text_extents(txt)[4]
    w = tw + fs * 2.6; h = fs * 1.9
    if glowk > 0: glow(ctx, 0, 0, w * 0.7, col, 0.35 * glowk * a)
    ctx.new_path(); r = h / 2
    ctx.arc(-w / 2 + r, 0, r, math.pi / 2, 1.5 * math.pi); ctx.arc(w / 2 - r, 0, r, -math.pi / 2, math.pi / 2)
    ctx.close_path(); setc(ctx, col, a); ctx.fill_preserve(); ctx.set_line_width(3.5); setc(ctx, edge, a); ctx.stroke()
    # tail
    ctx.new_path(); ctx.move_to(-w / 2 + r * 0.6, h * 0.32); ctx.line_to(-w / 2 - 4, h * 0.62); ctx.line_to(-w / 2 + r * 1.4, h * 0.44); ctx.close_path()
    setc(ctx, col, a); ctx.fill()
    sun_icon(ctx, -w / 2 + fs * 1.05, 0, fs * 0.28, a)
    ctx.move_to(-w / 2 + fs * 1.9, fs * 0.36); setc(ctx, hexc('#3a2408'), a); ctx.show_text(txt)
    ctx.restore()

def blob(ctx, x, y, s=1.0, a=1.0, col=YEL, edge=YEL_D):
    """a small text bubble in the pile (no readable text)"""
    if a <= 0: return
    w, h = 74 * s, 40 * s
    rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2, col, a)
    ctx.new_path(); ctx.move_to(x - w / 2 + h * 0.5, y + h * 0.3); ctx.line_to(x - w / 2 - 3 * s, y + h * 0.62); ctx.line_to(x - w / 2 + h * 0.9, y + h * 0.4); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    circle(ctx, x - w / 2 + 14 * s, y, 5 * s, hexc('#ff9a1f'), a)
    line(ctx, [(x - w / 2 + 26 * s, y - 5 * s), (x + w / 2 - 12 * s, y - 5 * s)], 4 * s, hexc('#b07d10'), 0.7 * a)
    line(ctx, [(x - w / 2 + 26 * s, y + 6 * s), (x + w / 2 - 26 * s, y + 6 * s)], 4 * s, hexc('#b07d10'), 0.7 * a)

# pile slots in the top-right corner of the dorm ceiling (row 0 against the ceiling)
SLOTS = []
_r = random.Random(3)
for row, n in enumerate([9, 8, 7, 5, 3, 1]):
    for c in range(n):
        SLOTS.append((862 - c * 48 - (row % 2) * 24 + _r.uniform(-4, 4), 982 + row * 31 + _r.uniform(-3, 3)))
NS = 33
# arrival times of each slot and where its flight starts
ARR = [None] * len(SLOTS); SRC = [None] * len(SLOTS)
ARR[0] = 4.4
ARR[1] = 6.9
for i in range(2, 10): ARR[i] = 7.0 + (i - 2) * 0.06; SRC[i] = DESK_PH
ARR[10] = 9.25
for i in range(11, 22): ARR[i] = 9.35 + (i - 11) * 0.055; SRC[i] = NIGHT_PH
for i in range(22, 32): ARR[i] = 10.35 + (i - 22) * 0.05; SRC[i] = NIGHT_PH
ARR[32] = 12.45
HEROS = {0, 1, 10, 32}
DRAIN0 = 13.3

def bob(i, t): return (2.5 * math.sin(t * 1.7 + i * 1.3), 2.0 * math.sin(t * 1.3 + i * 0.7))

def pile(ctx, t):
    if t >= D0: return
    for i in range(NS):
        if ARR[i] is None: continue
        sx, sy = SLOTS[i]; bx, by = bob(i, t)
        if t < C0:
            if t >= ARR[i]:
                blob(ctx, sx + bx, sy + by, 1.0, 1.0)
            elif i not in HEROS and SRC[i] and t > ARR[i] - 0.5:
                q = eio((t - (ARR[i] - 0.5)) / 0.5)
                p = bez(SRC[i], (sx, sy), q, 120)
                blob(ctx, p[0], p[1], 0.5 + 0.5 * q, 1.0)
        else:   # 2023: they drain into the book
            d0 = DRAIN0 + (NS - 1 - i) * 0.045
            if t < d0: blob(ctx, sx + bx, sy + by, 1.0, 1.0)
            elif t < d0 + 0.55:
                q = eio((t - d0) / 0.55); p = bez((sx, sy), (BOOK[0], BOOK[1] - 20), q, 90)
                blob(ctx, p[0], p[1], 1.0 - 0.6 * q, 1.0 - 0.3 * q)

def drained(t):
    n = 0
    for i in range(NS):
        if t > DRAIN0 + (NS - 1 - i) * 0.045 + 0.55: n += 1
    return n

# ------------------------------------------------------------------ props
def phone(ctx, x, y, lit=0.0, flat=True, a=1.0, buzz=0.0):
    if flat:
        dx = 2.5 * math.sin(buzz * 70) if buzz > 0 else 0
        rrect(ctx, x - 20 + dx, y - 7, 40, 9, 3, hexc('#1b2133'), a)
        if lit > 0:
            rect(ctx, x - 16 + dx, y - 8, 32, 3, hexc('#bfe4ff'), a * lit); glow(ctx, x, y - 10, 60, hexc('#bfe4ff'), 0.45 * lit * a)
    else:
        rrect(ctx, x - 9, y - 15, 18, 30, 4, hexc('#1b2133'), a)
        rrect(ctx, x - 7, y - 12, 14, 23, 3, hexc('#bfe4ff'), a * (0.4 + 0.6 * lit))
        if lit > 0: glow(ctx, x, y, 50, hexc('#bfe4ff'), 0.4 * lit * a)

def buzz_rings(ctx, x, y, k, a=1.0):
    if k <= 0 or k > 1: return
    for j in range(2):
        q = (k * 2 + j * 0.5) % 1
        ctx.new_path(); ctx.arc(x, y - 6, 18 + q * 40, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(3); setc(ctx, hexc('#ffffff'), a * (1 - q) * 0.8); ctx.stroke()

def dorm_window(ctx, t, mood):
    x0, y0, w, h = 230, 1000, 200, 180
    skies = {'dawn': ('#5b6fb8', '#ffc39a'), 'rain': ('#55657a', '#8a98a8'), 'grey': ('#6c7c96', '#b9c3d4'), 'night': ('#0d1330', '#26305a')}
    s0, s1 = skies[mood]
    vgrad(ctx, y0, y0 + h, hexc(s0), hexc(s1), x0, x0 + w)
    if mood == 'dawn':
        circle(ctx, x0 + 170, y0 + h - 30, 34, hexc('#ffe2a8')); glow(ctx, x0 + 170, y0 + h - 30, 120, hexc('#ffb36b'), 0.35)
    if mood == 'night':
        circle(ctx, x0 + 60, y0 + 60, 24, hexc('#f4efd8')); circle(ctx, x0 + 70, y0 + 54, 22, hexc('#0d1330'))
        rnd = random.Random(5)
        for k in range(10): circle(ctx, x0 + rnd.uniform(10, w - 10), y0 + rnd.uniform(10, h - 60), 1.8, hexc('#ffffff'), 0.5 + 0.4 * math.sin(t * 3 + k))
    # far campus roofs
    for k, (bx, bw, bh) in enumerate(((x0, 90, 50), (x0 + 80, 70, 80), (x0 + 150, 90, 40))):
        rect(ctx, bx, y0 + h - bh, bw, bh, hexc('#2a3050') if mood == 'night' else hexc('#5a5a7a'), 0.9)
        if mood == 'night': rect(ctx, bx + 16, y0 + h - bh + 14, 10, 10, hexc('#ffd27a'), 0.8)
    if mood == 'rain':
        rnd = random.Random(9)
        for k in range(26):
            xx = x0 + rnd.uniform(0, w); yy = y0 + (rnd.uniform(0, h) + t * 520) % h
            line(ctx, [(xx, yy), (xx - 4, yy + 18)], 2, hexc('#d8e6f4'), 0.7)
    # frame
    for (fx, fy, fw, fh) in ((x0 - 10, y0 - 10, w + 20, 10), (x0 - 10, y0 + h, w + 20, 12), (x0 - 10, y0, 10, h), (x0 + w, y0, 10, h), (x0 + w / 2 - 4, y0, 8, h)):
        rect(ctx, fx, fy, fw, fh, hexc('#e9e2d2'))

def dorm(ctx, t, mood, light=1.0):
    # wall, ceiling, floor
    wall = {'dawn': '#3c4a78', 'rain': '#3a4458', 'grey': '#3f4a64', 'night': '#1e2440'}[mood]
    vgrad(ctx, 400, FL, mixc(hexc(wall), hexc('#000000'), 0.25), hexc(wall), -400, 1500)
    rect(ctx, -400, 400, 1900, 560, hexc('#151a2c'))
    rect(ctx, -400, 956, 1900, 10, hexc('#5a6488'))
    dorm_window(ctx, t, mood)
    # string lights + photo + pennant on the wall
    for k in range(9):
        x = 470 + k * 50; y = 1010 + 12 * math.sin(k * 0.9)
        circle(ctx, x, y, 5, hexc('#ffd27a'), 0.9 if mood == 'night' else 0.6)
        if mood == 'night': glow(ctx, x, y, 26, hexc('#ffd27a'), 0.25)
    rect(ctx, 760, 1150, 96, 74, hexc('#e9e2d2')); rect(ctx, 767, 1157, 82, 60, hexc('#7fb0d8'))
    circle(ctx, 793, 1181, 11, HEAD); circle(ctx, 823, 1176, 13, HEAD); rect(ctx, 786, 1192, 14, 25, BODY); rect(ctx, 816, 1189, 16, 28, BODY)
    ctx.new_path(); ctx.move_to(470, 1060); ctx.line_to(600, 1080); ctx.line_to(470, 1100); ctx.close_path(); setc(ctx, hexc('#c2433a')); ctx.fill()
    # floor + rug
    rect(ctx, -400, FL, 1900, 700, hexc('#5a4632'))
    for k in range(16): rect(ctx, -400 + k * 120, FL, 3, 700, hexc('#4a3826'), 0.6)
    ctx.new_path(); ctx.save(); ctx.translate(560, FL + 30); ctx.scale(260, 26); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#7a5a8a'), 0.9); ctx.fill()
    # desk under the window
    rect(ctx, 130, FL - 150, 300, 16, hexc('#a8794a')); rect(ctx, 140, FL - 134, 12, 134, hexc('#7a5530')); rect(ctx, 408, FL - 134, 12, 134, hexc('#7a5530'))
    rect(ctx, 150, FL - 134, 110, 70, hexc('#8a6238'))
    # desk lamp
    line(ctx, [(170, FL - 150), (178, FL - 230), (220, FL - 250)], 6, hexc('#2c3150'))
    ctx.new_path(); ctx.move_to(205, FL - 262); ctx.line_to(250, FL - 246); ctx.line_to(232, FL - 222); ctx.close_path(); setc(ctx, hexc('#2c3150')); ctx.fill()
    if light > 0:
        glow(ctx, 238, FL - 200, 160, hexc('#ffd27a'), 0.35 * light)
    # nightstand
    rect(ctx, 470, FL - 100, 92, 100, hexc('#8a6238')); rect(ctx, 476, FL - 70, 80, 4, hexc('#6a4a2a'))
    circle(ctx, 516, FL - 50, 4, hexc('#d9a441'))
    # bed
    rect(ctx, 572, FL - 150, 14, 150, hexc('#6a4a2a'))                 # headboard
    rect(ctx, 580, FL - 64, 360, 30, hexc('#e8e2d6'))                  # mattress
    rect(ctx, 580, FL - 34, 360, 14, hexc('#7a5530'))
    for xx in (586, 926): rect(ctx, xx, FL - 20, 10, 20, hexc('#6a4a2a'))
    rrect(ctx, 592, FL - 86, 84, 26, 12, hexc('#f6f2ea'))              # pillow

def blanket(ctx, sleeper=True):
    ctx.new_path(); ctx.move_to(650, FL - 60)
    if sleeper: ctx.curve_to(700, FL - 110, 830, FL - 100, 930, FL - 70)
    else: ctx.curve_to(720, FL - 72, 840, FL - 72, 930, FL - 66)
    ctx.line_to(940, FL - 30); ctx.line_to(650, FL - 30); ctx.close_path(); setc(ctx, hexc('#d86a7a')); ctx.fill()
    for k in range(4): line(ctx, [(690 + k * 60, FL - 82 + (8 if not sleeper else 0)), (690 + k * 60, FL - 34)], 3, hexc('#c0566a'), 0.7)

def sleeper_head(ctx, x, y, eyes_closed=True, a=1.0):
    hr = 23
    circle(ctx, x - 18, y + 4, 14, HER_H, a)
    circle(ctx, x, y, hr, HEAD, a)
    ctx.save(); ctx.new_path(); ctx.arc(x, y, hr, 0, 6.3); ctx.clip(); circle(ctx, x - 14, y - 14, hr * 0.92, HER_H, a); ctx.restore()
    ctx.new_path(); ctx.arc(x, y, hr, 0, 6.3); ctx.set_line_width(3); setc(ctx, HEAD_O, a); ctx.stroke()
    if eyes_closed: line(ctx, [(x + 6, y - 2), (x + 14, y)], 3, hexc('#0d1a33'), a)
    else: circle(ctx, x + 10, y - 2, 3, hexc('#0d1a33'), a)
    line(ctx, [(x + 8, y + 10), (x + 15, y + 9)], 2.6, hexc('#0d1a33'), a)

def books(ctx, x, y, n, a=1.0):
    cols = ['#c2433a', '#3d7cc4', '#e9a23b', '#2e7d5b', '#8a5ab5', '#d86a7a']
    for k in range(n):
        w = 90 - (k % 3) * 8
        rect(ctx, x - w / 2 + (k % 2) * 6, y - 16 * (k + 1), w, 15, hexc(cols[k % 6]), a)

def umbrella(ctx, x, y, ang=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    line(ctx, [(0, 0), (0, -110)], 5, hexc('#2a2a2a'), a)
    ctx.new_path(); ctx.move_to(-10, -100); ctx.line_to(0, -16); ctx.line_to(10, -100); ctx.close_path(); setc(ctx, hexc('#e9a23b'), a); ctx.fill()
    ctx.new_path(); ctx.arc(-8, 0, 8, 0, math.pi); ctx.set_line_width(4); setc(ctx, hexc('#2a2a2a'), a); ctx.stroke()
    ctx.restore()

def yellow_book(ctx, x, y, thick, a=1.0, ribbon=0.0, title=True, w=120):
    """book lying on a surface, bottom at y"""
    if thick <= 0: return
    rect(ctx, x - w / 2, y - thick, w, thick, hexc('#f6efd8'), a)
    for k in range(int(thick / 5)): line(ctx, [(x - w / 2 + 4, y - 3 - k * 5), (x + w / 2 - 4, y - 3 - k * 5)], 1, hexc('#d8ceb0'), a)
    rect(ctx, x - w / 2 - 4, y - thick - 8, w + 8, 9, YEL, a); rect(ctx, x - w / 2 - 4, y - 2, w + 8, 4, YEL_D, a)
    rect(ctx, x - w / 2 - 6, y - thick - 8, 8, thick + 10, YEL_D, a)
    if ribbon > 0:
        rect(ctx, x - 6, y - thick - 9, 12, thick + 11, hexc('#d1342f'), a * ribbon)
        heart(ctx, x, y - thick - 12, 12 * ribbon, hexc('#d1342f'), a)

def book_face(ctx, x, y, w, a=1.0, rot=0.0):
    """the cover seen face-on"""
    h = w * 1.25
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w / 2, -h / 2, w, h, 6, YEL, a); rect(ctx, -w / 2, -h / 2, w * 0.1, h, YEL_D, a)
    sun_icon(ctx, w * 0.05, -h * 0.18, w * 0.09, a)
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    for j, (s_, fs) in enumerate((("GOOD MORNING,", w * 0.13), ("KIDDO", w * 0.2))):
        ctx.set_font_size(fs); ex = ctx.text_extents(s_)
        ctx.move_to(w * 0.05 - ex[2] / 2 - ex[0], h * 0.08 + j * w * 0.22); ctx.text_path(s_); setc(ctx, hexc('#5a3a08'), a); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ dorm scenes
def scene_hook(ctx, t, cache):
    dorm(ctx, t, 'dawn', light=0.0)
    pile(ctx, t)
    # the phone wakes at 6:30
    lit = sstep(0.55, 0.7, t) * (1 - sstep(4.2, 4.6, t))
    phone(ctx, *NIGHT_PH, lit=lit, buzz=(t - 0.55) if 0.55 < t < 1.4 else 0)
    buzz_rings(ctx, NIGHT_PH[0], NIGHT_PH[1], (t - 0.55) / 0.9)
    # clock on the nightstand
    rrect(ctx, 482, FL - 136, 30, 34, 5, hexc('#1b2133'))
    blanket(ctx, True)
    lift = 6 * sstep(2.2, 2.6, t) * (1 - sstep(3.6, 4.2, t))
    sleeper_head(ctx, 632, FL - 92 - lift, eyes_closed=not (2.5 < t < 3.6))
    # her arm reaches out from the blanket and swipes it away
    sh = (668, FL - 76)
    if t < 2.3: hand = None
    elif t < 3.0: hand = lerp2((700, FL - 66), (NIGHT_PH[0] + 14, NIGHT_PH[1] - 12), eio((t - 2.3) / 0.7))
    elif t < 3.35: hand = lerp2((NIGHT_PH[0] + 14, NIGHT_PH[1] - 12), (NIGHT_PH[0] + 60, NIGHT_PH[1] - 70), eio((t - 3.0) / 0.35))
    elif t < 4.0: hand = lerp2((NIGHT_PH[0] + 60, NIGHT_PH[1] - 70), (680, FL - 70), eio((t - 3.35) / 0.65))
    else: hand = None
    if hand:
        el = ((sh[0] + hand[0]) / 2 + 6, max(sh[1], hand[1]) + 12)
        line(ctx, [sh, el, hand], 10, BODY); circle(ctx, hand[0], hand[1], 6.5, BODY)
    hero_text(ctx, t, NIGHT_PH, "Good morning, kiddo.", 0.9, 3.2, ARR[0], 0, (520, FL - 290))
    if 2.5 < t < 3.4: cache['sleep'] = dict(head=(632, FL - 92 - lift), hr=23)

def hero_text(ctx, t, src, txt, t0, t1, t2, slot, hold, col=YEL, edge=YEL_D):
    """pops out of the phone at t0, holds readable until t1, flies into the pile slot by t2"""
    if t < t0 or t > t2: return
    if t < t0 + 0.5:
        q = eout((t - t0) / 0.5); p = lerp2(src, hold, q); s = 0.3 + 0.7 * q
    elif t < t1:
        p = (hold[0], hold[1] - 6 * math.sin((t - t0) * 2)); s = 1.0
    else:
        q = eio((t - t1) / (t2 - t1)); p = bez((hold[0], hold[1] - 6 * math.sin((t1 - t0) * 2)), SLOTS[slot], q, 60); s = 1.0 - 0.72 * q
    sms(ctx, p[0], p[1], txt, s, 1.0, col, edge, glowk=1.0 if t < t1 else 0.0)

def desk_girl(ctx, t, k, cache, look=0.0, night=False):
    chair_x = 470
    rect(ctx, chair_x - 30, FL - 74, 62, 10, hexc('#2c3150')); rect(ctx, chair_x + 24, FL - 150, 8, 86, hexc('#2c3150'))
    for dx in (-24, 22): line(ctx, [(chair_x + dx, FL - 64), (chair_x + dx, FL)], 6, hexc('#2c3150'))
    g = girl(chair_x, FL, -1, pose=dict(SITP, lean=0.12 - 0.1 * look, head=0.2 - 0.45 * look), hip=(chair_x - 4, FL - 74),
             mouth='smile' if look > 0.5 else 'flat', brow='up' if look > 0.5 else 'flat')
    g['fa_t'] = (lambda sk: (395, FL - 160)); g['ba_t'] = (lambda sk: (405, FL - 156))
    if night: g['coat'] = hexc('#6a5aa8')
    sk = draw_figure(ctx, alive(g, t, 0.4)); cache['her'] = sk
    return sk

def scene_b1(ctx, t, cache):
    k = t - B1
    dorm(ctx, t, 'dawn', light=1.0)
    pile(ctx, t)
    books(ctx, 205, FL - 150, 6)
    lit = sstep(0.3, 0.4, k) * (1 - sstep(2.3, 2.5, k))
    phone(ctx, *DESK_PH, lit=lit, buzz=(k - 0.3) if 0.3 < k < 1.0 else 0)
    buzz_rings(ctx, DESK_PH[0], DESK_PH[1], (k - 0.3) / 0.8)
    desk_girl(ctx, t, k, cache, look=sstep(0.8, 1.1, k) * (1 - sstep(1.9, 2.2, k)))
    hero_text(ctx, t, DESK_PH, "Big exam? You got this.", B1 + 0.4, B1 + 1.75, ARR[1], 1, (420, FL - 310))

def scene_b2(ctx, t, cache):
    k = t - B2
    dorm(ctx, t, 'rain', light=0.0)
    pile(ctx, t)
    blanket(ctx, False)
    lit = sstep(0.3, 0.4, k) * (1 - sstep(1.9, 2.1, k))
    phone(ctx, *NIGHT_PH, lit=lit, buzz=(k - 0.3) if 0.3 < k < 1.0 else 0)
    buzz_rings(ctx, NIGHT_PH[0], NIGHT_PH[1], (k - 0.3) / 0.8)
    turn = k > 0.6
    grab = sstep(1.2, 1.6, k)
    g = girl(350, FL, 1 if turn else -1, pose=dict(STAND, head=-0.12 if turn else 0.05), mouth='o' if 0.7 < k < 1.3 else ('smile' if turn else 'flat'),
             brow='up' if turn else 'sad', coat=hexc('#c2433a'))
    um_free = (452, FL)
    def bag(ctx, sk):
        sh, hp = sk['sh'], sk['hip']; f = sk['f']
        rrect(ctx, lerp(sh[0], hp[0], 0.4) - f * 30 - 14, lerp(sh[1], hp[1], 0.3) - 4, 28, 44, 8, hexc('#2e5b8a'))
    g['back'] = bag
    if grab > 0: g['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 20, sk['sh'][1] + 60), (um_free[0] - 4, FL - 110), eio(min(1, grab * 1.6)) if k < 1.6 else 1.0) if k < 1.6 else (sk['sh'][0] + 40, sk['sh'][1] + 20))
    sk = draw_figure(ctx, alive(g, t, 0.9)); cache['her'] = sk
    if k < 1.6: umbrella(ctx, um_free[0], um_free[1], -0.12)
    else:
        h = sk['hand_f']; umbrella(ctx, h[0] + 4, h[1] + 108, 0.05)
    hero_text(ctx, t, NIGHT_PH, "Rain today. Umbrella!", B2 + 0.4, B2 + 1.65, ARR[10], 10, (560, FL - 310))

def scene_b3(ctx, t, cache):
    k = t - B3
    dorm(ctx, t, 'grey', light=0.0)
    pile(ctx, t)
    blanket(ctx, False)
    # crumpled tissues on the bed and the floor
    for (x, y) in ((800, FL - 66), (830, FL - 62), (760, FL - 64), (600, FL + 12), (650, FL + 18)):
        circle(ctx, x, y, 10, hexc('#f4f4f4')); circle(ctx, x + 6, y - 4, 7, hexc('#ffffff'))
    held = k > 1.45
    lit = sstep(0.85, 0.95, k)
    if not held:
        phone(ctx, *BED_PH, lit=lit, buzz=(k - 0.85) if 0.85 < k < 1.5 else 0)
        buzz_rings(ctx, BED_PH[0], BED_PH[1], (k - 0.85) / 0.8)
    look = sstep(1.0, 1.3, k)
    g = girl(715, FL, -1, pose=dict(SITP, lean=0.34 - 0.24 * look, head=0.4 - 0.5 * look), hip=(715, FL - 68),
             mouth='sad' if k < 1.8 else 'smile', brow='sad' if k < 2.2 else 'up', coat=hexc('#6c7aa0'))
    if not held:
        if k < 1.1: g['fa_t'] = (lambda sk: (sk['hip'][0] - 0.75 * sk['u'], sk['hip'][1] - 0.1 * sk['u']))
        else: g['fa_t'] = (lambda sk: lerp2((sk['hip'][0] - 0.75 * sk['u'], sk['hip'][1] - 0.1 * sk['u']), (BED_PH[0] + 6, BED_PH[1] - 8), eio((k - 1.1) / 0.35)))
        g['ba_t'] = (lambda sk: (sk['hip'][0] - 0.5 * sk['u'], sk['hip'][1] - 0.05 * sk['u']))
    else:
        q = eio((k - 1.45) / 0.45)
        g['fa_t'] = (lambda sk: lerp2((BED_PH[0] + 6, BED_PH[1] - 8), (sk['sh'][0] - 0.25 * sk['u'], sk['sh'][1] + 0.3 * sk['u']), q))
        g['ba_t'] = (lambda sk: lerp2((sk['hip'][0] - 0.5 * sk['u'], sk['hip'][1]), (sk['sh'][0] - 0.2 * sk['u'], sk['sh'][1] + 0.36 * sk['u']), q))
    sk = draw_figure(ctx, alive(g, t, 0.2)); cache['her'] = sk
    if held:
        h = sk['hand_f']; phone(ctx, h[0], h[1], lit=1.0, flat=False)
    if k < 1.6: tear_drops(ctx, sk, k, rate=1.6, a=0.9)
    if k > 2.0:
        q = clamp((k - 2.0) / 0.8)
        hx, hy = sk['head']; heart(ctx, hx - 30, hy - 40 - q * 50, 14, hexc('#ff6b8b'), (1 - q))
    hero_text(ctx, t, BED_PH, "Proud of you anyway, kiddo.", B3 + 0.95, B3 + 2.15, ARR[32], 32, (600, FL - 228))

def scene_c(ctx, t, cache):
    k = t - C0
    dorm(ctx, t, 'night', light=1.0)
    # moving boxes on the floor
    for (x, w, h, lab) in ((830, 110, 70, True), (900, 80, 50, False), (850, 80, 46, False)):
        pass
    rect(ctx, 780, FL - 70, 110, 70, hexc('#c99a5c')); rect(ctx, 780, FL - 70, 110, 8, hexc('#a87a40'))
    rect(ctx, 800, FL - 116, 80, 46, hexc('#d4a868')); rect(ctx, 800, FL - 116, 80, 6, hexc('#a87a40'))
    blanket(ctx, False)
    # laptop
    rect(ctx, 330, FL - 156, 70, 6, hexc('#9aa0b0'))
    ctx.new_path(); ctx.move_to(332, FL - 156); ctx.line_to(318, FL - 212); ctx.line_to(324, FL - 214); ctx.line_to(338, FL - 156); ctx.close_path(); setc(ctx, hexc('#9aa0b0')); ctx.fill()
    glow(ctx, 360, FL - 190, 110, hexc('#bfe4ff'), 0.25)
    pile(ctx, t)
    th = 6 + drained(t) * 1.25
    yellow_book(ctx, BOOK[0], BOOK[1] - 2, th, ribbon=sstep(15.0, 15.25, t))
    if t > DRAIN0 + 0.2 and drained(t) < NS:
        glow(ctx, BOOK[0], BOOK[1] - 20, 90, YEL, 0.35)
    look = 1.0 if k < 0.5 else 0.6
    desk_girl(ctx, t, k, cache, look=0.0, night=True)

# ------------------------------------------------------------------ dad's kitchen
TBL = (430, 780); TOP = FL - 108
DADX = 720

def kitchen(ctx, t, dawn=0.0, day=1.0):
    vgrad(ctx, 400, FL, hexc('#8a5a3a'), hexc('#c98f5e'), -400, 1500)
    rect(ctx, -400, 400, 1900, 560, hexc('#2a1a12'))
    rect(ctx, -400, 956, 1900, 10, hexc('#e9c89a'))
    # window above the table
    x0, y0, w, h = 500, 1000, 250, 175
    if day > 0.5: vgrad(ctx, y0, y0 + h, hexc('#7fb6e8'), hexc('#cfe8f4'), x0, x0 + w)
    else: vgrad(ctx, y0, y0 + h, hexc('#4a5aa8'), hexc('#ffb88a'), x0, x0 + w)
    if day <= 0.5:
        circle(ctx, x0 + 190, y0 + h - 24, 30, hexc('#ffe2a8')); glow(ctx, x0 + 190, y0 + h - 24, 140, hexc('#ffb36b'), 0.4)
    ctx.new_path(); ctx.move_to(x0 - 10, y0 + h)
    for xx in range(x0, x0 + w + 1, 20): ctx.line_to(xx, y0 + h - 30 - 18 * math.sin(xx * 0.05))
    ctx.line_to(x0 + w + 10, y0 + h); ctx.close_path(); setc(ctx, hexc('#4a7a4a')); ctx.fill()
    for (fx, fy, fw, fh) in ((x0 - 10, y0 - 10, w + 20, 10), (x0 - 10, y0 + h, w + 20, 12), (x0 - 10, y0, 10, h), (x0 + w, y0, 10, h), (x0 + w / 2 - 4, y0, 8, h)):
        rect(ctx, fx, fy, fw, fh, hexc('#f2e6d0'))
    # curtains
    for s in (-1, 1):
        cx = x0 - 30 if s < 0 else x0 + w + 6
        rect(ctx, cx, y0 - 20, 26, h + 40, hexc('#e06a4a'))
    # cabinets on the right
    rect(ctx, 830, 990, 200, 120, hexc('#e9dcc4')); rect(ctx, 928, 990, 4, 120, hexc('#b8a888'))
    rect(ctx, 830, FL - 140, 200, 140, hexc('#e9dcc4')); rect(ctx, 820, FL - 152, 220, 14, hexc('#7a5530'))
    circle(ctx, 918, 1060, 5, hexc('#7a5530')); circle(ctx, 942, 1060, 5, hexc('#7a5530'))
    # fridge photo wall left: kid drawings
    rect(ctx, 330, 1040, 66, 52, hexc('#ffffff')); sun_icon(ctx, 350, 1058, 8); line(ctx, [(340, 1080), (386, 1080)], 3, hexc('#3d7cc4'))
    rect(ctx, 345, 1104, 56, 64, hexc('#f6efd8')); circle(ctx, 373, 1124, 11, HEAD); rect(ctx, 367, 1135, 12, 24, BODY)
    # door (left)
    rect(ctx, 160, FL - 300, 140, 300, hexc('#5a3a22')); rect(ctx, 170, FL - 290, 120, 290, hexc('#7a5032'))
    circle(ctx, 276, FL - 150, 6, hexc('#d9a441'))
    # floor
    rect(ctx, -400, FL, 1900, 700, hexc('#a06a3e'))
    for k in range(20): rect(ctx, -400 + k * 100, FL, 3, 700, hexc('#80522c'), 0.5)
    # dad's chair
    rect(ctx, DADX + 26, FL - 160, 10, 160, hexc('#5a3a22')); rect(ctx, DADX - 34, FL - 74, 70, 10, hexc('#6a4a2a'))
    line(ctx, [(DADX - 28, FL - 64), (DADX - 28, FL)], 6, hexc('#5a3a22'))

def table_front(ctx):
    rect(ctx, TBL[0], TOP, TBL[1] - TBL[0], 14, hexc('#c48a52')); rect(ctx, TBL[0], TOP + 14, TBL[1] - TBL[0], 8, hexc('#9a6a3a'))
    for x in (TBL[0] + 16, TBL[1] - 26): rect(ctx, x, TOP + 22, 10, FL - TOP - 22, hexc('#8a5a32'))

def mug(ctx, x, t, steam=True):
    rrect(ctx, x - 14, TOP - 30, 28, 30, 4, hexc('#f2f2f2')); ctx.new_path(); ctx.arc(x + 16, TOP - 16, 8, -1.4, 1.4); ctx.set_line_width(4); setc(ctx, hexc('#f2f2f2')); ctx.stroke()
    if steam:
        for j in range(2):
            ph = (t * 0.5 + j * 0.5) % 1
            line(ctx, [(x - 4 + j * 8, TOP - 36 - ph * 40), (x + 2 + j * 8 + 5 * math.sin(t * 3 + j), TOP - 52 - ph * 40)], 3, hexc('#ffffff'), 0.4 * (1 - ph))

FLY = []
_r2 = random.Random(21)
for i in range(46):
    FLY.append(((_r2.uniform(230, 900), _r2.uniform(990, 1170)), _r2.uniform(0, 0.7), _r2.uniform(0.85, 1.1)))
LEGIBLE = [("Good morning, kiddo.", (430, 1000), 0.0), ("Proud of you anyway.", (660, 1045), 0.15), ("You got this.", (480, 1085), 0.3), ("Umbrella!", (760, 985), 0.4)]
BOOK_T = (600, TOP)

def burst(ctx, t, n_keep=46, legible=True, a=1.0):
    k = t - BURST
    if k < 0: return
    for i, (dst, dl, sc) in enumerate(FLY[:n_keep]):
        q = clamp((k - dl * 0.8) / 0.9)
        if q <= 0: continue
        p = bez((BOOK_T[0], BOOK_T[1] - 20), dst, eout(q), 180)
        bx, by = bob(i, t)
        blob(ctx, p[0] + bx * q, p[1] + by * q, (0.4 + 0.6 * q) * sc, a)
    if legible:
        for j, (txt, dst, dl) in enumerate(LEGIBLE):
            q = clamp((k - 0.2 - dl) / 0.9)
            if q <= 0: continue
            p = bez((BOOK_T[0], BOOK_T[1] - 20), dst, eout(q), 160)
            sms(ctx, p[0], p[1] + 4 * math.sin(t * 1.6 + j), txt, 0.85 * (0.35 + 0.65 * q), a, fs=28)

def scene_d(ctx, t, cache):
    k = t - D0
    kitchen(ctx, t, day=1.0)
    # dad at the table
    turned = k > 0.5
    teary = BURST + 0.4 < t < 22.4
    d = dad(DADX, FL, -1, pose=dict(SITP, lean=0.08 if t < OPEN else 0.14, head=0.08 if not turned else -0.05), hip=(DADX - 2, FL - 74),
            mouth='smile' if turned else 'flat', brow='up' if turned else 'flat')
    if t < TAKE:
        d['fa_t'] = (lambda sk: (DADX - 80, TOP - 18)); d['ba_t'] = (lambda sk: (DADX - 70, TOP - 6))
    elif t < TAKE + 0.4:
        d['fa_t'] = (lambda sk: lerp2((600, TOP - 40), (BOOK_T[0] + 50, TOP - 8), eio((t - TAKE) / 0.4))); d['ba_t'] = (lambda sk: (DADX - 70, TOP - 6))
    else:
        d['fa_t'] = (lambda sk: (BOOK_T[0] + 50, TOP - 8)); d['ba_t'] = (lambda sk: (BOOK_T[0] + 66, TOP - 4))
    if teary: d['mouth'] = 'o' if t < 20.4 else 'smile'; d['brow'] = 'sad' if t < 21.0 else 'up'
    dsk = draw_figure(ctx, alive(d, t, 1.4)); cache['dad'] = dsk
    if teary: tear_drops(ctx, dsk, t - BURST - 0.4, rate=1.1, a=0.85)
    mug(ctx, 700 - 70 - 40, t)
    table_front(ctx)
    # her: enters in cap and gown with the book
    if k < 1.2:
        x = kf(k, [(0, 235), (1.2, 405)]); pose = walk_pose(t * 5, amp=0.55)
    else:
        x = 405; pose = dict(STAND, lean=0.06 if t > GIVE else 0.0, head=-0.05)
    g = girl(x, FL, 1, pose=pose, gown=True, hat='grad', mouth='smile', brow='up', coat=None)
    if t < GIVE:
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    elif t < TAKE + 0.4:
        g['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] + 0.55 * sk['u']), (590, TOP - 40), eio((t - GIVE) / 0.4)))
    elif t < 21.3:
        g['fa_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']))
    else:   # hand on her heart
        q = eio((t - 21.3) / 0.5)
        g['fa_t'] = (lambda sk: lerp2((sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.9 * sk['u']), (sk['sh'][0] + 0.32 * sk['u'], sk['sh'][1] + 0.3 * sk['u']), q))
    gsk = draw_figure(ctx, alive(g, t, 0.3)); cache['her'] = gsk
    # the book: in her hands, handed over, lying on the table, opened
    if t < TAKE + 0.4:
        h = gsk['hand_f'] if t < TAKE else lerp2(gsk['hand_f'], (BOOK_T[0], TOP - 30), eio((t - TAKE) / 0.4))
        book_face(ctx, h[0] + 8, h[1] - 6, 62, rot=0.08)
    elif t < OPEN:
        yellow_book(ctx, BOOK_T[0], TOP, 38, ribbon=1.0 - sstep(OPEN - 0.4, OPEN, t), w=110)
    else:
        q = sstep(OPEN, OPEN + 0.3, t)
        yellow_book(ctx, BOOK_T[0], TOP, 38, w=110)
        # cover swings open
        ctx.save(); ctx.translate(BOOK_T[0] - 59, TOP - 46); ctx.scale(1.0 - 2.0 * q, 1)
        rect(ctx, 0, -4, 118, 9, YEL); ctx.restore()
        glow(ctx, BOOK_T[0], TOP - 50, 160, YEL, 0.5 * q * (1 - 0.5 * sstep(BURST + 1.5, BURST + 3, t)))
    burst(ctx, t)
    if t > 21.6:
        for j in range(4):
            ph = ((t - 21.6) * 0.5 + j / 4) % 1
            heart(ctx, 560 + 50 * math.sin(j * 2.3 + ph * 4), 1180 - ph * 140, 13, hexc('#ff6b8b'), (1 - ph) * 0.85)

def scene_e(ctx, t, cache):
    k = t - E0
    kitchen(ctx, t, day=0.0)
    # last night's good mornings still float near the ceiling
    for i in range(14):
        (dx, dy), _, sc = FLY[i]
        bx, by = bob(i, t)
        blob(ctx, dx + bx, min(dy, 1080) + by, sc, 0.95)
    hold = t > BUZZ + 0.9
    d = dad(DADX, FL, -1, pose=dict(SITP, lean=0.06, head=-0.08 if not hold else 0.0), hip=(DADX - 2, FL - 74), mouth='flat', brow='flat')
    if t < BUZZ + 0.5:
        d['fa_t'] = (lambda sk: (DADX - 90, TOP - 18)); d['ba_t'] = (lambda sk: (DADX - 72, TOP - 6))
    elif t < BUZZ + 1.0:
        d['fa_t'] = (lambda sk: lerp2((DADX - 90, TOP - 18), (650, TOP - 14), eio((t - BUZZ - 0.5) / 0.5))); d['ba_t'] = (lambda sk: (DADX - 72, TOP - 6))
    else:
        q = eio((t - BUZZ - 1.0) / 0.6)
        q2 = sstep(BUZZ + 2.2, BUZZ + 2.8, t)
        def ft(sk, q=q, q2=q2):
            near = (sk['head'][0] - 0.75 * sk['u'], sk['head'][1] + 0.35 * sk['u'])
            chest = (sk['sh'][0] - 0.2 * sk['u'], sk['sh'][1] + 0.35 * sk['u'])
            return lerp2(lerp2((650, TOP - 14), near, q), chest, q2)
        d['fa_t'] = ft
        d['ba_t'] = (lambda sk: lerp2((DADX - 72, TOP - 6), (sk['sh'][0] - 0.25 * sk['u'], sk['sh'][1] + 0.5 * sk['u']), q2))
        d['mouth'] = 'o' if t < BUZZ + 1.8 else 'smile'; d['brow'] = 'up'
        if t > BUZZ + 2.6: d['eyes_closed'] = True
    dsk = draw_figure(ctx, alive(d, t, 1.4)); cache['dad'] = dsk
    mug(ctx, 590, t)
    yellow_book(ctx, 500, TOP, 34, ribbon=1.0, w=100)
    if not hold or t < BUZZ + 1.0:
        lit = sstep(BUZZ, BUZZ + 0.1, t)
        phone(ctx, 650, TOP - 2, lit=lit, buzz=(t - BUZZ) if BUZZ < t < BUZZ + 0.9 else 0)
        buzz_rings(ctx, 650, TOP - 2, (t - BUZZ) / 0.8)
    else:
        h = dsk['hand_f']; phone(ctx, h[0], h[1], lit=1.0, flat=False)
    table_front(ctx)
    if t > BUZZ + 0.1:
        q = eout(clamp((t - BUZZ - 0.1) / 0.5))
        p = lerp2((650, TOP - 10), (560, 1060), q)
        sms(ctx, p[0], p[1] - 5 * math.sin(t * 1.8), "Good morning, Dad.", 0.3 + 0.75 * q, 1.0, PINK, PINK_D, glowk=1.0)
    if t > BUZZ + 2.8:
        for j in range(5):
            ph = ((t - BUZZ - 2.8) * 0.45 + j / 5) % 1
            heart(ctx, dsk['head'][0] - 40 + 60 * math.sin(j * 2.1 + ph * 3), dsk['head'][1] - 50 - ph * 120, 13, hexc('#ff6b8b'), (1 - ph) * 0.85)

# ------------------------------------------------------------------ camera + text
def keycam(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t <= t1:
            q = eio((t - t0) / (t1 - t0)); return tuple(lerp(x, y, q) for x, y in zip(a, b))
    return keys[-1][1:]

CAMK = [(0, 2.07, 600, 1265), (2.4, 2.13, 590, 1270), (3.4, 1.90, 610, 1235), (4.6, 1.74, 590, 1215), (A_END, 1.74, 590, 1215),
        (B1, 1.79, 470, 1225), (B2 - 0.01, 1.85, 475, 1228),
        (B2, 1.77, 520, 1220), (B3 - 0.01, 1.79, 530, 1222),
        (B3, 1.74, 600, 1215), (B3 + 1.5, 1.85, 610, 1228), (C0 - 0.01, 1.85, 610, 1228),
        (C0, 1.74, 570, 1215), (C0 + 1.0, 1.74, 570, 1215), (D0 - 0.01, 1.96, 420, 1250),
        (D0, 1.68, 540, 1225), (GIVE, 1.74, 550, 1232), (OPEN, 1.85, 590, 1240), (BURST + 0.5, 1.68, 560, 1215), (E0 - 0.01, 1.68, 560, 1215),
        (E0, 1.96, 640, 1250), (BUZZ + 2.6, 2.02, 645, 1252), (THESIS + 1.5, 1.74, 600, 1225), (TOTAL, 1.68, 590, 1220)]

def cam(t):
    # cuts: never interpolate across a segment boundary
    seg_keys = []
    bounds = [0, A_END, B2, B3, C0, D0, E0, TOTAL + 1]
    for a, b in zip(bounds, bounds[1:]):
        if a <= t < b:
            seg_keys = [k for k in CAMK if a <= k[0] < b or (k[0] == b - 0.01)]
            break
    if not seg_keys: seg_keys = CAMK[-3:]
    return keycam(seg_keys, t)

def texts(ctx, t, cache, M, z):
    def bub(key, lines, t0, t1, thought=False, fs=40, dx=0):
        if key in cache and cache[key] and t0 < t < t1:
            X, Y = M(*cache[key]['head']); hr = cache[key]['hr'] * z
            bubble(ctx, X + dx, Y - hr - 24, lines, sstep(t0, t0 + 0.15, t) * (1 - sstep(t1 - 0.2, t1, t)), fs=fs, thought=thought)
    if t < A_END: bub('sleep', ["Mmm..."], 2.6, 3.5, thought=True)
    if D0 < t < E0:
        bub('her', ["I made you", "something, Dad."], D0 + 1.3, TAKE + 0.5)
        bub('dad', ["You kept...", "all of them?"], BURST + 0.9, BURST + 2.3)
        bub('her', ["Every single one."], BURST + 2.4, E0 - 0.3)
    BH = 640 + 110 * sstep(THESIS, THESIS + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.05, 0.68); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    def lab(s, t0, t1, bg='#2a4a7a'):
        if t0 <= t < t1: label(ctx, s, FW / 2, 222, 42, '#fff3d0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)), bg=bg)
    lab("FALL 2019 · 6:30 AM", 0, A_END)
    lab("2020 · 6:30 AM", B1, B2); lab("2021 · 6:30 AM", B2, B3); lab("2022 · 6:30 AM", B3, C0)
    lab("MAY 2023 · 2 AM", C0, D0, bg='#3a2a6a')
    lab("JUNE 2023", D0, E0, bg='#7a4a1a')
    lab("THE NEXT MORNING · 6:30 AM", E0, THESIS - 0.2, bg='#7a4a1a')
    captions(ctx, t, "EVERY MORNING AT 6:30...", "DAD SENT HER THE SAME TEXT.", 0.15, 0.9, A_END - 0.6)
    captions(ctx, t, "SHE BARELY REPLIED.", "THE TEXTS PILED UP.", B1 + 0.1, B1 + 0.9, B3 - 0.6)
    captions(ctx, t, "SOME MORNINGS...", "SHE NEEDED THEM MOST.", B3 + 0.1, B3 + 0.9, C0 - 0.6, col2='#ff8a7a')
    captions(ctx, t, "SHE NEVER DELETED ONE.", "NOT ONE.", C0 + 0.1, C0 + 0.9, D0 - 0.6)
    captions(ctx, t, "GRADUATION DAY.", "SHE HAD A GIFT FOR DAD.", D0 + 0.1, D0 + 0.8, OPEN - 0.5)
    captions(ctx, t, "1,461 GOOD MORNINGS.", "EVERY ONE HE EVER SENT.", OPEN + 0.1, BURST + 0.6, E0 - 0.6)
    captions(ctx, t, "THE NEXT MORNING...", "HIS PHONE BUZZED.", E0 + 0.1, BUZZ + 0.2, THESIS - 0.6)
    if t > THESIS - 0.1:
        thesis(ctx, t, THESIS, "SAVE THE TEXTS.", "THEY'RE LOVE", "IN SMALL LETTERS.", "Text your dad good morning today.")

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < A_END: scene_hook(ctx, t, cache)
    elif t < B2: scene_b1(ctx, t, cache)
    elif t < B3: scene_b2(ctx, t, cache)
    elif t < C0: scene_b3(ctx, t, cache)
    elif t < D0: scene_c(ctx, t, cache)
    elif t < E0: scene_d(ctx, t, cache)
    else: scene_e(ctx, t, cache)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    texts(ctx, t, cache, M, z)
    for c in CUTS:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
