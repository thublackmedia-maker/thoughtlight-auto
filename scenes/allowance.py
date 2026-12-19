from kit import *

# A YEAR OF ALLOWANCE – a boy notices Dad wears the same faded shirt to every game. For a whole year he
# says no to ice cream and toys, and the jersey he drew on his wall fills with crayon, one season at a time.
# Game night: a red "DAD 1" jersey. Dad pulls it on OVER the old shirt – the one he wore the day the boy was born.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'ya', 15.0)
FLOOR = 1360
SEAT = FLOOR - 110
UD = 72; UK = 48
OLDC = hexc('#9aa0a8'); REDC = hexc('#d1342f'); KIDC = hexc('#2e9d6a')
DAD_HAIR = ('short', hexc('#3a2418')); KID_HAIR = ('short', hexc('#6a4022'))
CUTS = [0.0, 5.0, 15.0, 19.6, 30.01]
SEASONS = ['SPRING', 'SUMMER', 'FALL', 'WINTER']
SIT = dict(lean=0.05, head=0.05, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9))
KNEEL = dict(lean=0.08, head=0.1, bl=(0.0, 1.4), fl=(1.45, 1.45), ba=(-0.1, 0.3), fa=(0.3, 0.6))
GIVE = 15.0 + 1.6        # box handed over
OPEN = 15.0 + 2.1        # jersey comes out
DRESS = 19.6             # pulls it on
PHOTO = 21.9
HUG = 24.2
DY = 200
CAMS = [(1.75, 595), (1.32, 545), (1.75, 595), (1.75, 595)]

def seg(t):
    for i in range(4):
        if t < CUTS[i + 1]: return i, t - CUTS[i]
    return 3, t - CUTS[3]

def head_tip(sk): return (sk['head'][0], sk['head'][1] - sk['hr'] * 1.3)

def zoom(ctx, z, cx=540, cy=1200):
    ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)

# ------------------------------------------------------------------ props
SHIRT = [(-0.12, -0.48), (-0.32, -0.44), (-0.54, -0.25), (-0.42, -0.08), (-0.32, -0.17), (-0.32, 0.5), (0.32, 0.5), (0.32, -0.17),
         (0.42, -0.08), (0.54, -0.25), (0.32, -0.44), (0.12, -0.48)]

def shirt_path(ctx, cx, cy, w):
    ctx.new_path(); ctx.move_to(cx + SHIRT[0][0] * w, cy + SHIRT[0][1] * w)
    for (x, y) in SHIRT[1:]: ctx.line_to(cx + x * w, cy + y * w)
    ctx.curve_to(cx + 0.08 * w, cy - 0.36 * w, cx - 0.08 * w, cy - 0.36 * w, cx - 0.12 * w, cy - 0.48 * w); ctx.close_path()

def jersey(ctx, cx, cy, w, a=1.0, back=True, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    shirt_path(ctx, 0, 0, w); setc(ctx, REDC, a); ctx.fill_preserve(); ctx.set_line_width(w * 0.025); setc(ctx, hexc('#8a1a1a'), a); ctx.stroke()
    for s in (-1, 1): line(ctx, [(s * 0.5 * w, -0.24 * w), (s * 0.41 * w, -0.1 * w)], w * 0.05, hexc('#ffffff'), a)
    ctx.new_path(); ctx.arc(0, -0.5 * w, 0.14 * w, 0.25 * math.pi, 0.75 * math.pi); ctx.set_line_width(w * 0.04); setc(ctx, hexc('#ffffff'), a); ctx.stroke()
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    for s, sz, y in (("DAD", 0.17, -0.14), ("1", 0.42, 0.34)) if back else (("1", 0.2, 0.0),):
        ctx.set_font_size(sz * w); ex = ctx.text_extents(s); ctx.move_to(-ex[2] / 2 - ex[0], y * w); ctx.text_path(s); setc(ctx, hexc('#ffffff'), a); ctx.fill()
    ctx.restore()

def wall_drawing(ctx, x, y, w, fill, t):
    # crayon drawing of the jersey on a sheet of paper, coloured in from the bottom as he saves
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.03)
    rect(ctx, -0.75 * w, -0.68 * w, 1.5 * w, 1.36 * w, hexc('#fbf7ec'))
    rect(ctx, -0.12 * w, -0.74 * w, 0.24 * w, 0.1 * w, hexc('#e8d8a8'), 0.85)     # tape
    if fill > 0:
        ctx.save(); ctx.new_path(); ctx.rectangle(-w, 0.5 * w - fill * 1.0 * w, 2 * w, fill * 1.0 * w + 2); ctx.clip()
        shirt_path(ctx, 0, 0, w); ctx.clip()
        for k in range(-20, 21):   # crayon hatching
            xx = k * 0.05 * w
            line(ctx, [(xx - 0.3 * w, 0.55 * w), (xx + 0.3 * w, -0.55 * w)], 0.045 * w, REDC, 0.9)
        ctx.restore()
    shirt_path(ctx, 0, 0, w); ctx.set_line_width(0.035 * w); setc(ctx, hexc('#2a2a3a')); ctx.stroke()
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(0.26 * w)
    ex = ctx.text_extents("1"); ctx.move_to(-ex[2] / 2 - ex[0], 0.2 * w); ctx.text_path("1"); setc(ctx, hexc('#2a2a3a') if fill < 0.6 else hexc('#ffffff')); ctx.fill()
    ctx.restore()

def giftbox(ctx, x, y, s=1.0, a=1.0, lid=0.0):
    rrect(ctx, x - 36 * s, y - 26 * s, 72 * s, 52 * s, 4 * s, hexc('#3a6fd1'), a)
    rect(ctx, x - 6 * s, y - 26 * s, 12 * s, 52 * s, hexc('#ffd23f'), a)
    ly = y - 30 * s - 60 * s * lid; lx = x + 50 * s * lid
    ctx.save(); ctx.translate(lx, ly); ctx.rotate(0.9 * lid)
    rrect(ctx, -40 * s, -6 * s, 80 * s, 12 * s, 3 * s, hexc('#2c58ad'), a * (1 - sstep(0.6, 1.0, lid)))
    for sg in (-1, 1): circle(ctx, sg * 10 * s, -12 * s, 9 * s, hexc('#ffd23f'), a * (1 - sstep(0.6, 1.0, lid)))
    ctx.restore()

def old_shirt_details(sk, worn_red=False):
    def f(ctx, s):
        u = s['u']; sh, hip = s['sh'], s['hip']
        if worn_red:
            # grey collar + grey hem of the old shirt peeking out under the jersey, number on the chest
            line(ctx, [(sh[0] - 0.2 * u, sh[1] + 0.02 * u), (sh[0] + 0.2 * u, sh[1] + 0.02 * u)], 0.14 * u, OLDC)
            line(ctx, [(hip[0] - 0.27 * u, hip[1] - 0.06 * u), (hip[0] + 0.27 * u, hip[1] - 0.06 * u)], 0.12 * u, OLDC)
            p = lerp2(hip, sh, 0.55)
            ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(0.34 * u)
            ex = ctx.text_extents("1"); ctx.move_to(p[0] + s['f'] * 0.05 * u - ex[2] / 2 - ex[0], p[1] + 0.12 * u); ctx.text_path("1"); setc(ctx, hexc('#ffffff')); ctx.fill()
        else:
            p = lerp2(hip, sh, 0.45)   # a stitched patch on the faded shirt
            rect(ctx, p[0] + s['f'] * 0.02 * u - 0.09 * u, p[1] - 0.08 * u, 0.18 * u, 0.16 * u, hexc('#7a6a5a'))
            for k in range(3): line(ctx, [(p[0] - 0.1 * u + k * 0.09 * u, p[1] - 0.1 * u), (p[0] - 0.1 * u + k * 0.09 * u, p[1] - 0.06 * u)], 0.02 * u, hexc('#3a3a3a'))
    return f

def dad(x, ground, f, pose, t, red=False, **kw):
    d = dict(x=x, ground=ground, u=UD, f=f, pose=pose, coat=REDC if red else OLDC, skirt=False, buttons=(0, 0), hair=DAD_HAIR, mouth='smile', brow='flat')
    d['front_extra'] = old_shirt_details(None, red)
    d.update(kw)
    return alive(d, t, 1.0)

def kid(x, ground, f, pose, t, **kw):
    d = dict(x=x, ground=ground, u=UK, f=f, pose=pose, coat=KIDC, skirt=False, buttons=(0, 0), hair=KID_HAIR, headr=1.15, mouth='smile', brow='up')
    d.update(kw)
    return alive(d, t, 2.0)

# ------------------------------------------------------------------ living room (night, game on TV)
def tv(ctx, t, goal=None):
    ctx.save(); ctx.translate(-40, 0)
    rrect(ctx, 690, 1040, 250, 160, 10, hexc('#121418'))
    x0, y0, w, h = 702, 1052, 226, 136
    vgrad(ctx, y0, y0 + h, hexc('#2f8a3e'), hexc('#3fa64e'), x0, x0 + w)
    for k in range(5): rect(ctx, x0 + k * w / 5, y0, w / 10, h, hexc('#ffffff'), 0.05)
    ctx.new_path(); ctx.rectangle(x0 + 4, y0 + 4, w - 8, h - 8); ctx.set_line_width(2); setc(ctx, hexc('#ffffff'), 0.7); ctx.stroke()
    line(ctx, [(x0 + w / 2, y0 + 4), (x0 + w / 2, y0 + h - 4)], 2, hexc('#ffffff'), 0.7)
    ctx.new_path(); ctx.arc(x0 + w / 2, y0 + h / 2, 22, 0, 6.3); ctx.set_line_width(2); setc(ctx, hexc('#ffffff'), 0.7); ctx.stroke()
    rnd = random.Random(3)
    for k in range(10):
        px = x0 + 20 + (rnd.uniform(0, w - 40) + 30 * math.sin(t * 1.3 + k)) % (w - 40); py = y0 + 18 + rnd.uniform(0, h - 36) + 8 * math.cos(t * 1.7 + k)
        circle(ctx, px, py, 5, hexc('#d1342f') if k % 2 else hexc('#f2f2f2'))
    bx = x0 + w / 2 + 70 * math.sin(t * 1.1); by = y0 + h / 2 + 30 * math.sin(t * 1.9)
    circle(ctx, bx, by, 3.5, hexc('#ffffff'))
    if goal is not None and 0 <= goal < 1.6:
        for k in range(18):
            q = goal / 1.6
            star(ctx, x0 + w / 2 + math.cos(k * 0.7) * 120 * eout(q), y0 + h / 2 + math.sin(k * 1.3) * 70 * eout(q), 7 * (1 - q),
                 hexc(['#ffd23f', '#ffffff', '#ff6b8b'][k % 3]), 1 - q)
    rect(ctx, 790, 1200, 50, 20, hexc('#121418'))
    rrect(ctx, 650, 1220, 330, 140, 8, hexc('#6a4a32')); rect(ctx, 665, 1240, 140, 100, hexc('#5a3e28')); rect(ctx, 825, 1240, 140, 100, hexc('#5a3e28'))
    ctx.restore()

def living(ctx, t, glowk=1.0):
    vgrad(ctx, -400, FLOOR, hexc('#2a2440'), hexc('#3c3352'), -400, FW + 400)
    for k in range(9): rect(ctx, -100 + k * 150, 600, 70, FLOOR - 600, hexc('#4a3f62'), 0.35)   # wallpaper stripes
    rect(ctx, -400, FLOOR - 40, FW + 800, 40, hexc('#2a2236'))
    # lamp
    rect(ctx, 85, 1000, 8, FLOOR - 1000, hexc('#1b1726')); ctx.new_path(); ctx.move_to(50, 1000); ctx.line_to(128, 1000); ctx.line_to(112, 940); ctx.line_to(66, 940); ctx.close_path()
    setc(ctx, hexc('#f4d9a0')); ctx.fill(); warmglow(ctx, 89, 990, 260, 0.22)
    # shelf + framed photo (Dad in the grey shirt holding a baby)
    ctx.save(); ctx.translate(170, 0)
    rect(ctx, 180, 950, 260, 12, hexc('#6a4a32'))
    rrect(ctx, 214, 868, 84, 82, 6, hexc('#c9a66a')); rect(ctx, 222, 876, 68, 66, hexc('#e9dcc0'))
    circle(ctx, 248, 896, 9, HEAD); rect(ctx, 240, 905, 16, 30, OLDC); circle(ctx, 262, 918, 8, hexc('#f4e9f2'))
    rrect(ctx, 330, 900, 40, 50, 4, hexc('#8a6a9a')); circle(ctx, 400, 930, 18, hexc('#4a7a44'))
    ctx.restore()
    # couch
    rrect(ctx, 150, SEAT - 130, 400, 150, 30, hexc('#7a5a8a')); rrect(ctx, 130, SEAT - 30, 440, 80, 24, hexc('#8a6a9a'))
    rrect(ctx, 120, SEAT - 70, 60, 120, 20, hexc('#6a4a7a')); rrect(ctx, 520, SEAT - 70, 60, 120, 20, hexc('#6a4a7a'))
    rect(ctx, 160, SEAT + 50, 14, 60, hexc('#3a2a4a')); rect(ctx, 526, SEAT + 50, 14, 60, hexc('#3a2a4a'))
    tv(ctx, t, (t - 1.2) if t < 3 else (t - (HUG + 1.0)))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.RadialGradient(815, 1120, 0, 815, 1120, 600); gr.add_color_stop_rgba(0, 0.3, 0.6, 0.45, 0.18 * glowk); gr.add_color_stop_rgba(1, 0.3, 0.6, 0.45, 0)
    ctx.set_source(gr); ctx.paint(); ctx.restore()
    vgrad(ctx, FLOOR, FH + 200, hexc('#5a3e2e'), hexc('#2e1f18'), -400, FW + 400)
    rrect(ctx, 200, FLOOR + 40, 620, 120, 50, hexc('#8a3a3a'), 0.6)

# ------------------------------------------------------------------ A: Dad's old shirt (0–5)
def setA(ctx, lt, t, B):
    living(ctx, t)
    cheer = (1.2 < lt < 2.6)
    d = dad(380, FLOOR, 1, dict(SIT, lean=0.12 if not cheer else 0.0), t, hip=(380, SEAT - 4), mouth='o' if cheer else 'smile', brow='up' if cheer else 'flat')
    if cheer:
        w = math.sin(lt * 14) * 0.15
        d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.45 + w) * UD, sk['sh'][1] - 1.35 * UD)); d['ba_t'] = (lambda sk: (sk['sh'][0] - (0.05 - w) * UD, sk['sh'][1] - 1.4 * UD))
    else:
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.6 * UD, sk['sh'][1] + 0.85 * UD))
    draw_figure(ctx, d)
    k = kid(610, FLOOR, -1, dict(STAND, head=-0.08), t, mouth='flat' if lt > 2.8 else 'smile', brow='flat' if lt > 2.8 else 'up')
    if lt > 2.9: k['fa_t'] = (lambda sk: (sk['head'][0] + 0.1 * UK, sk['head'][1] + 0.55 * UK))   # hand on chin, thinking
    ksk = draw_figure(ctx, k)
    B.append((head_tip(ksk), ["Same shirt", "again, Dad?"], sstep(3.0, 3.15, lt) * (1 - sstep(4.6, 4.8, lt)), True))

# ------------------------------------------------------------------ B: one year of saving (5–15)
WX0, WX1, WY0, WY1 = 150, 470, 880, 1190
def outside(ctx, si, sl, t):
    ctx.save(); ctx.new_path(); ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); ctx.clip()
    sky = [('#9fd3f5', '#d8f0ff'), ('#6ec0f0', '#bfe8ff'), ('#f3b77a', '#f8dcb0'), ('#9aa6b8', '#d6dde8')][si]
    vgrad(ctx, WY0, WY1, hexc(sky[0]), hexc(sky[1]), WX0, WX1)
    gcol = ['#8fd07a', '#6fbf5a', '#c99a5a', '#f4f6fa'][si]
    rect(ctx, WX0, WY1 - 70, WX1 - WX0, 70, hexc(gcol))
    rect(ctx, WX0, WY1 - 95, WX1 - WX0, 25, hexc('#8a8f9a'))          # street
    if si == 0:     # blossom tree + ice cream truck passing
        rect(ctx, 200, 960, 14, 140, hexc('#6a4a32'))
        for (dx, dy, r) in ((0, -10, 40), (-30, 15, 30), (30, 12, 32)): circle(ctx, 207 + dx, 960 + dy, r, hexc('#ffc0d6'))
        tx = lerp(560, 60, sl / 2.5)
        rrect(ctx, tx, 1030, 160, 70, 10, hexc('#fff2f8')); rect(ctx, tx, 1030, 160, 14, hexc('#ff8fb3'))
        rrect(ctx, tx + 120, 1050, 40, 30, 4, hexc('#9fd3ff'))
        circle(ctx, tx + 30, 1100, 14, hexc('#2a2a2a')); circle(ctx, tx + 125, 1100, 14, hexc('#2a2a2a'))
        cx, cy = tx + 60, 1010      # cone sign on the roof
        ctx.new_path(); ctx.move_to(cx - 14, cy); ctx.line_to(cx + 14, cy); ctx.line_to(cx, cy + 26); ctx.close_path(); setc(ctx, hexc('#e0a85a')); ctx.fill()
        circle(ctx, cx, cy - 6, 15, hexc('#ff9ec0')); circle(ctx, cx, cy - 20, 11, hexc('#fff3c4'))
    elif si == 1:   # toy shop across the street
        rect(ctx, 190, 940, 250, 160, hexc('#f4d27a')); rect(ctx, 190, 940, 250, 26, hexc('#d1342f'))
        for k in range(6): rect(ctx, 190 + k * 42, 940, 21, 26, hexc('#ffffff'), 0.85)
        rect(ctx, 215, 985, 200, 100, hexc('#bfe8ff'))
        rb = 315; bob = 4 * math.sin(t * 4)       # toy robot in the shop window
        rrect(ctx, rb - 22, 1015 + bob, 44, 44, 6, hexc('#9aa6c8')); rrect(ctx, rb - 16, 990 + bob, 32, 26, 5, hexc('#b9c4e0'))
        circle(ctx, rb - 7, 1002 + bob, 4, hexc('#ff4b4b')); circle(ctx, rb + 7, 1002 + bob, 4, hexc('#ff4b4b')); line(ctx, [(rb, 990 + bob), (rb, 978 + bob)], 3, hexc('#6a7390'))
        circle(ctx, rb, 976 + bob, 4, hexc('#ffd23f'))
        rect(ctx, 230, 1000, 46, 22, hexc('#d1342f')); rect(ctx, 352, 1030, 46, 40, hexc('#3d7cc4'))
    elif si == 2:   # falling leaves
        rect(ctx, 400, 950, 14, 150, hexc('#6a4a32')); circle(ctx, 407, 950, 46, hexc('#e07a2a')); circle(ctx, 380, 975, 30, hexc('#d1562a'))
        rnd = random.Random(8)
        for k in range(16):
            x = WX0 + rnd.uniform(0, 320) + 20 * math.sin(t * 2 + k); y = WY0 + ((t * 60 + rnd.uniform(0, 300)) % 300)
            ctx.save(); ctx.translate(x, y); ctx.rotate(t * 2 + k); ctx.scale(1, 0.55); circle(ctx, 0, 0, 7, hexc(['#e07a2a', '#d1562a', '#f2b33a'][k % 3])); ctx.restore()
    else:           # snow
        rect(ctx, 250, 1000, 120, 100, hexc('#c9a27a')); ctx.new_path(); ctx.move_to(240, 1000); ctx.line_to(310, 950); ctx.line_to(380, 1000); ctx.close_path(); setc(ctx, hexc('#f4f6fa')); ctx.fill()
        rect(ctx, 296, 1040, 26, 26, hexc('#ffd98a'))
        rnd = random.Random(9)
        for k in range(40):
            x = WX0 + (rnd.uniform(0, 320) + 12 * math.sin(t * 1.5 + k)) ; y = WY0 + ((t * 40 + rnd.uniform(0, 300)) % 300)
            circle(ctx, x, y, rnd.uniform(2, 4.5), hexc('#ffffff'), 0.9)
    ctx.restore()
    rect(ctx, WX0 - 14, WY0 - 14, WX1 - WX0 + 28, 14, hexc('#f4f0e6')); rect(ctx, WX0 - 14, WY1, WX1 - WX0 + 28, 18, hexc('#f4f0e6'))
    rect(ctx, WX0 - 14, WY0, 14, WY1 - WY0, hexc('#f4f0e6')); rect(ctx, WX1, WY0, 14, WY1 - WY0, hexc('#f4f0e6'))
    rect(ctx, (WX0 + WX1) / 2 - 5, WY0, 10, WY1 - WY0, hexc('#f4f0e6')); rect(ctx, WX0, (WY0 + WY1) / 2 - 4, WX1 - WX0, 8, hexc('#f4f0e6'))

def setB(ctx, lt, t, B):
    si = min(3, int(lt / 2.5)); sl = lt - si * 2.5
    vgrad(ctx, -400, FLOOR, hexc('#cfe0f0'), hexc('#e4eef8'), -400, FW + 400)
    rect(ctx, -400, FLOOR - 50, FW + 800, 50, hexc('#b8c8dc'))
    outside(ctx, si, sl, t)
    # desk + shoebox bank
    DX = 780; DT = FLOOR - 160
    rect(ctx, DX - 170, DT, 340, 20, hexc('#9a6a42')); rect(ctx, DX - 160, DT + 20, 16, 140, hexc('#7a5232')); rect(ctx, DX + 144, DT + 20, 16, 140, hexc('#7a5232'))
    rect(ctx, DX + 40, DT + 20, 104, 90, hexc('#8a5c38'))
    rrect(ctx, DX - 20, DT - 62, 130, 62, 4, hexc('#e8d2b0')); rect(ctx, DX - 24, DT - 70, 138, 12, hexc('#d4b88e'))
    rect(ctx, DX + 30, DT - 68, 34, 6, hexc('#3a2a1a'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(24)
    ex = ctx.text_extents("FOR DAD"); ctx.move_to(DX + 45 - ex[2] / 2 - ex[0], DT - 22); ctx.text_path("FOR DAD"); setc(ctx, hexc('#c0262d')); ctx.fill()
    # the wall drawing fills a quarter per season
    fill = 0.25 * si + 0.25 * sstep(1.75, 2.3, sl)
    wall_drawing(ctx, 760, 990, 150, fill, t)
    # kid: at the window (temptation), shakes head, walks to the desk, drops a coin, colours the drawing
    walk = sstep(0.8, 1.35, sl)
    kx = lerp(380, 690, walk)
    walking = 0.8 < sl < 1.35
    shake = 0.12 * math.sin(sl * 18) if 0.25 < sl < 0.75 else 0.0
    k = kid(kx, FLOOR, -1 if sl < 0.8 else 1, walk_pose(sl * 8, amp=0.6) if walking else dict(STAND, head=shake), t, u=56,
            mouth='flat' if sl < 0.8 else 'smile', brow='flat' if sl < 0.8 else 'up')
    if si == 0 and sl < 0.8: k['fa_t'] = (lambda sk: (sk['sh'][0] - 0.35 * UK, sk['sh'][1] + 0.9 * UK))
    if 1.35 <= sl < 1.75:
        k['fa_t'] = (lambda sk: (DX + 47, DT - 92))
    elif sl >= 1.75:
        dx = 18 * math.sin(sl * 26)
        k['fa_t'] = (lambda sk: (720 + dx, 1080 - 120 * fill + 40))     # colouring
    ksk = draw_figure(ctx, k)
    if 1.35 <= sl < 1.75:
        q = (sl - 1.35) / 0.4
        circle(ctx, DX + 47, DT - 96 + 30 * q * q, 9, hexc('#ffd23f')); circle(ctx, DX + 47, DT - 96 + 30 * q * q, 5, hexc('#e0a92a'))
    if sl >= 1.75:
        h = ksk['hand_f']; line(ctx, [(h[0], h[1]), (h[0] + 10, h[1] - 26)], 8, REDC)
    if 1.75 < sl < 2.3: burst(ctx, DX + 47, DT - 70, (sl - 1.75) / 0.55, sc=0.6)

def season_tag(ctx, i, lt):
    pop = 0.8 + 0.2 * eout(clamp(lt / 0.35))
    label(ctx, SEASONS[i], 175, 744, 50 * pop, '#ffffff', sstep(0.0, 0.25, lt) * (1 - sstep(2.3, 2.5, lt)), bg='#1b2440')

# ------------------------------------------------------------------ C: game night, the gift (15–19.6)
def setC(ctx, lt, t, B):
    living(ctx, t)
    d = dad(380, FLOOR, 1, dict(SIT, lean=0.12), t, hip=(380, SEAT - 4), brow='flat', mouth='smile')
    walk = sstep(0.1, 1.3, lt)
    kx = lerp(1000, 610, walk)
    walking = 0.1 < lt < 1.3
    has_box = lt < GIVE - 15.0 + 0.3
    if lt > 0.9: d['pose'] = dict(SIT, lean=0.05, head=0.08); d['brow'] = 'up'; d['mouth'] = 'o'
    lid = sstep(OPEN - 15.0, OPEN - 15.0 + 0.4, lt)
    up = sstep(OPEN - 15.0 + 0.2, OPEN - 15.0 + 0.7, lt)
    if not has_box:
        if up <= 0:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * UD, sk['sh'][1] + 0.6 * UD)); d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * UD, sk['sh'][1] + 0.7 * UD))
        else:
            jy = SEAT - 60 - 50 * up
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 2.3 * UD, jy - 30)); d['ba_t'] = (lambda sk: (sk['sh'][0] + 1.25 * UD, jy - 30))
            d['mouth'] = 'o' if lt < 3.2 else 'smile'; d['pose'] = dict(SIT, lean=0.0, head=-0.05)
    dsk = draw_figure(ctx, d)
    k = kid(kx, FLOOR, -1, walk_pose(lt * 7, amp=0.6) if walking else dict(STAND, lean=0.03), t, mouth='smile', brow='up')
    if has_box:
        k['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * UK, sk['sh'][1] + 0.5 * UK - (0.3 * UK if lt > 1.3 else 0)))
        k['ba_t'] = (lambda sk: (sk['sh'][0] - 0.6 * UK, sk['sh'][1] + 0.6 * UK - (0.3 * UK if lt > 1.3 else 0)))
    else:
        k['fa_t'] = (lambda sk: (sk['sh'][0] - 0.25 * UK, sk['sh'][1] + 0.55 * UK)); k['ba_t'] = (lambda sk: (sk['sh'][0] - 0.1 * UK, sk['sh'][1] + 0.8 * UK))
    ksk = draw_figure(ctx, k)
    if has_box:
        h = ksk['hand_f']; giftbox(ctx, h[0] - 10, h[1] - 8, 1.0)
    else:
        bx, by = dsk['sh'][0] + 0.8 * UD, SEAT - 40
        giftbox(ctx, bx, by, 1.0, lid=lid)
        if up > 0:
            jx = dsk['sh'][0] + 1.75 * UD; jy = SEAT - 60 - 50 * up
            jersey(ctx, jx, jy + 20, 140, a=sstep(0.0, 0.15, up), back=True)
            if OPEN - 15.0 + 0.6 < lt < OPEN - 15.0 + 1.6: burst(ctx, jx, jy, (lt - (OPEN - 15.0 + 0.6)) / 1.0, sc=2.0)
    if lt > 3.0: tear_drops(ctx, dsk, lt - 3.0, rate=1.3)
    B.append((head_tip(ksk), ["For you, Dad."], sstep(1.4, 1.55, lt) * (1 - sstep(2.3, 2.45, lt)), False))

# ------------------------------------------------------------------ D: over the old one (19.6–30)
def setD(ctx, lt, t, B):
    living(ctx, t)
    on = sstep(0.0, 0.32, lt)          # jersey slides down over his head
    red = lt > 0.3
    hug = sstep(HUG - DRESS, HUG - DRESS + 0.7, lt)
    if hug <= 0:
        d = dad(440, FLOOR, 1, dict(STAND), t, red=red, brow='up', mouth='smile')
        if lt < 0.35:
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.55 * UD, sk['head'][1] - 0.4 * UD + 1.0 * UD * on))
            d['ba_t'] = (lambda sk: (sk['head'][0] - 0.55 * UD, sk['head'][1] - 0.4 * UD + 1.0 * UD * on))
        elif lt < 2.2:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.35 * UD, sk['sh'][1] + 0.35 * UD))   # pats the chest
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.3 * UD, sk['sh'][1] + 0.25 * UD)); d['pose'] = dict(STAND, head=0.12); d['eyes_closed'] = 2.6 < lt < 4.0
        dsk = draw_figure(ctx, d)
        if lt < 0.35:
            jersey(ctx, dsk['sh'][0] + 0.04 * UD, dsk['sh'][1] - 1.1 * UD + 1.45 * UD * on, 120, a=1 - sstep(0.25, 0.35, lt), back=False)
        k = kid(640, FLOOR, -1, dict(STAND), t, mouth='o' if 0.8 < lt < 2.2 else 'smile', brow='up')
        if 0.8 < lt < 2.2: k['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * UK, sk['sh'][1] - 0.2 * UK))
        ksk = draw_figure(ctx, k)
        B.append((head_tip(ksk), ["Over the", "old one?"], sstep(0.8, 0.95, lt) * (1 - sstep(2.0, 2.15, lt)), False))
    else:
        dx = lerp(440, 545, hug)
        d = dad(dx, FLOOR, 1, lerp_pose(dict(STAND), KNEEL, hug), t, red=True, brow='up', mouth='smile', eyes_closed=lt > HUG - DRESS + 1.0)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.1 * UD, sk['sh'][1] + 0.05 * UD))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.95 * UD, sk['sh'][1] - 0.15 * UD))
        kd = kid(640, FLOOR, -1, dict(STAND, lean=0.08), t, mouth='smile', brow='up', eyes_closed=lt > HUG - DRESS + 1.2)
        kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * UK, sk['sh'][1] - 0.5 * UK)); kd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * UK, sk['sh'][1] - 0.3 * UK))
        kd['hide_fa'] = False
        draw_figure(ctx, kd)
        dsk = draw_figure(ctx, d)
        if lt > HUG - DRESS + 0.8:
            for j in range(6):
                ph = ((lt - (HUG - DRESS + 0.8)) * 0.35 + j / 6) % 1
                heart(ctx, 590 + 80 * math.sin(j * 2.1 + ph * 3), 1110 - 200 * ph, 15, hexc('#ff6b8b'), (1 - ph) * 0.85 * sstep(HUG - DRESS + 0.8, HUG - DRESS + 1.4, lt))

def photo_overlay(ctx, t):
    a = sstep(PHOTO, PHOTO + 0.4, t) * (1 - sstep(24.1, 24.5, t))
    if a <= 0: return
    s = 0.85 + 0.15 * eout(clamp((t - PHOTO) / 0.5)) + 0.03 * (t - PHOTO)
    ctx.save(); ctx.translate(540, 900); ctx.scale(s, s); ctx.rotate(-0.04)
    rrect(ctx, -200, -170, 400, 330, 10, hexc('#000000'), 0.35 * a)
    rrect(ctx, -195, -175, 390, 320, 8, hexc('#fbf7ec'), a)
    rect(ctx, -175, -160, 350, 230, hexc('#e2c8a2'), a)
    ctx.save(); ctx.new_path(); ctx.rectangle(-175, -160, 350, 230); ctx.clip()
    rect(ctx, -175, 40, 350, 40, hexc('#b89a72'), a)
    # young dad in the same grey shirt, cradling a newborn
    yd = dict(x=-30, ground=60, u=52, f=1, pose=dict(STAND, head=0.25), coat=OLDC, skirt=False, buttons=(0, 0), hair=DAD_HAIR, mouth='smile', brow='up', alpha=a,
              eyes_closed=True)
    yd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.55 * 52, sk['sh'][1] + 0.55 * 52)); yd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.35 * 52, sk['sh'][1] + 0.75 * 52))
    sk = draw_figure(ctx, yd)
    bx, by = sk['sh'][0] + 0.55 * 52, sk['sh'][1] + 0.4 * 52
    ctx.new_path(); ctx.save(); ctx.translate(bx, by); ctx.scale(34, 20); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#cfe6ff'), a); ctx.fill()
    circle(ctx, bx + 22, by - 8, 13, HEAD, a)
    for k in range(4): heart(ctx, 90 + 20 * k, -120 + 18 * math.sin(k + t * 2), 9, hexc('#ff8fa3'), 0.7 * a)
    ctx.restore()
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(40)
    ex = ctx.text_extents("DAY ONE"); ctx.move_to(-ex[2] / 2 - ex[0], 125); ctx.text_path("DAY ONE"); setc(ctx, hexc('#3a2a1a'), a); ctx.fill()
    ctx.restore()

SETS = [setA, setB, setC, setD]

def frame(ctx, t, cache):
    i, lt = seg(t)
    ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.paint()
    B = []
    z = 1.0 + 0.05 * clamp(lt / (CUTS[i + 1] - CUTS[i]))
    ZB, CX = CAMS[i]
    ctx.save(); ctx.translate(540, FLOOR + DY); ctx.scale(ZB, ZB); ctx.translate(-CX, -FLOOR); zoom(ctx, z, 540, 1250)
    SETS[i](ctx, lt, t, B)
    ctx.restore()
    def S(p):
        x, y = (p[0] - 540) * z + 540, (p[1] - 1250) * z + 1250
        return ((x - CX) * ZB + 540, (y - FLOOR) * ZB + FLOOR + DY)
    for (tip, lines, a, th) in B:
        if a > 0:
            X, Y = S(tip); bubble(ctx, X, Y, lines, a, fs=42, thought=th)
    for c in CUTS[1:4]:
        d = abs(t - c)
        if d < 0.22: rect(ctx, 0, 0, FW, FH, hexc('#05060a'), 0.8 * (1 - d / 0.22))
    photo_overlay(ctx, t)
    gr = cairo.LinearGradient(0, 0, 0, 680); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 680); ctx.set_source(gr); ctx.fill()
    if i == 1: season_tag(ctx, min(3, int(lt / 2.5)), lt - min(3, int(lt / 2.5)) * 2.5)
    # captions – top band only
    captions(ctx, t, "DAD WORE THE SAME OLD SHIRT...", "...TO EVERY SINGLE GAME.", 0.0, 1.3, 4.5)
    captions(ctx, t, "SO HE STARTED SAVING.", "NO ICE CREAM.", 5.2, 6.0, 7.3)
    captions(ctx, t, "NO NEW TOYS.", "", 7.7, 7.7, 9.8)
    captions(ctx, t, "EVERY COIN. EVERY WEEK.", "", 10.2, 10.2, 12.3)
    captions(ctx, t, "ONE WHOLE YEAR.", "", 12.7, 12.7, 14.6, )
    captions(ctx, t, "GAME NIGHT.", "HE HAD NO IDEA.", 15.3, 16.2, 19.1)
    captions(ctx, t, "HE PUT IT ON OVER THE OLD ONE.", "", 19.9, 19.9, 21.5)
    captions(ctx, t, "\u201cI WORE THE OLD ONE", "THE DAY YOU WERE BORN.\u201d", 21.9, 22.5, 24.4)
    if t > 25.0:
        thesis(ctx, t, 25.1, "HE SAVED FOR A YEAR.", "DAD WILL WEAR IT", "FOREVER.", "Tag a dad who never buys himself anything.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
