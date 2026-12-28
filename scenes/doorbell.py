from kit import *

# HE NEVER RANG THE BELL – the night before her biggest pitch she can't sleep (a grey storm cloud
# follows her around the flat). 5:52 AM, her doorbell camera: an old car stops, Dad tiptoes up the
# path with a coffee and a folded note, sets them on the mat, lifts a finger to the bell... stops,
# "Shh... let her sleep", gives the lens a thumbs-up and tiptoes away. 7:04 AM she finds the coffee
# still warm and the note: "You were born ready. – Dad". She replays the clip; the cloud turns into
# a sun. 9 AM she owns the room with his note on the podium.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'db', 15.0)

SY = 1150
FL = 1400
A0, B0, C0, D0 = 0.0, 6.2, 14.2, 19.6
THESIS = 25.0
CUTS = [B0, C0, D0]
SUNPOP = C0 + 4.2

HERC = hexc('#c2566e'); HER_H = hexc('#2a1a12')
DADC = hexc('#7a6a3a'); DAD_H = mixc(hexc('#3a2418'), GREY, 0.8)
CUP = hexc('#f4efe4'); SLEEVE = hexc('#b8834a')

def her(x, g, f, **kw):
    d = dict(x=x, ground=g, u=50, f=f, pose=dict(STAND), coat=HERC, skirt=False, buttons=(0, 0), hair=('pony', HER_H),
             mouth='flat', brow='flat', headr=1.05)
    d.update(kw); return d

def dad(x, g, f, u=54, **kw):
    d = dict(x=x, ground=g, u=u, f=f, pose=dict(STAND), coat=DADC, skirt=False, buttons=(0, 0), hair=('short', DAD_H),
             glasses=True, hat='beanie', mouth='smile', brow='flat', headr=1.02)
    d.update(kw); return d

# ------------------------------------------------------------------ small props
def coffee(ctx, x, y, s=1.0, a=1.0, steam=0.0, t=0.0):
    """paper cup standing on y (bottom), centre x"""
    ctx.new_path(); ctx.move_to(x - 13 * s, y - 40 * s); ctx.line_to(x + 13 * s, y - 40 * s); ctx.line_to(x + 10 * s, y); ctx.line_to(x - 10 * s, y); ctx.close_path()
    setc(ctx, CUP, a); ctx.fill()
    rect(ctx, x - 12.5 * s, y - 28 * s, 25 * s, 13 * s, SLEEVE, a)
    rrect(ctx, x - 15 * s, y - 46 * s, 30 * s, 8 * s, 3 * s, hexc('#3a2a20'), a)
    if steam > 0:
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1
            xx = x - 6 * s + j * 6 * s + 5 * s * math.sin(ph * 6 + j)
            line(ctx, [(xx, y - 50 * s - ph * 40 * s), (xx + 4 * s * math.sin(ph * 9), y - 62 * s - ph * 40 * s)], 3 * s, hexc('#ffffff'), a * steam * (1 - ph) * 0.7)

def note_card(ctx, x, y, s=1.0, a=1.0, rot=0.0):
    """small folded note (tent) standing on y"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-22, 0); ctx.line_to(-14, -26); ctx.line_to(14, -26); ctx.line_to(22, 0); ctx.close_path(); setc(ctx, hexc('#fff6d8'), a); ctx.fill()
    line(ctx, [(-14, -26), (14, -26)], 2, hexc('#d9c48a'), a)
    heart(ctx, 0, -12, 6, hexc('#e0485a'), a)
    ctx.restore()

def thumb(ctx, x, y, s, f, col=BODY, a=1.0):
    """thumbs-up fist at x,y"""
    rrect(ctx, x - 0.55 * s, y - 0.45 * s, 1.1 * s, 0.95 * s, 0.35 * s, col, a)
    rrect(ctx, x - f * 0.05 * s - 0.2 * s, y - 1.15 * s, 0.4 * s, 0.85 * s, 0.2 * s, col, a)

def pointer(ctx, x, y, s, f, col=BODY, a=1.0):
    rrect(ctx, x - 0.5 * s, y - 0.45 * s, 1.0 * s, 0.9 * s, 0.35 * s, col, a)
    rrect(ctx, x + f * 0.2 * s - (0 if f > 0 else 0.9 * s), y - 0.42 * s, 0.9 * s, 0.32 * s, 0.16 * s, col, a)

def storm(ctx, x, y, s, t, sun=0.0, a=1.0, words=True):
    """grey worry cloud that becomes a sun"""
    if a <= 0: return
    ca = a * (1 - sstep(0.0, 0.5, sun))
    if ca > 0:
        cs = s * (1 - 0.4 * sstep(0.0, 0.5, sun))
        ctx.new_path(); cloud(ctx, x, y, cs, ca, hexc('#7d8494'))
        ctx.new_path(); cloud(ctx, x + 4, y - 6, cs * 0.92, ca * 0.6, hexc('#9aa1b0'))
        rnd = random.Random(2)
        for k in range(7):
            xx = x - cs * 0.8 + k * cs * 0.27; ph = (t * 1.6 + rnd.random()) % 1
            line(ctx, [(xx, y + cs * 0.65 + ph * cs * 0.7), (xx - 4, y + cs * 0.65 + ph * cs * 0.7 + 14)], 3, hexc('#9fc0e8'), ca * (1 - ph))
        if words and s > 60:
            ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); fs = cs * 0.3; ctx.set_font_size(fs)
            msg = "WHAT IF I FAIL?"; ex = ctx.text_extents(msg)
            ctx.move_to(x - ex[2] / 2 - ex[0], y + cs * 0.3); setc(ctx, hexc('#ffffff'), ca * 0.95); ctx.show_text(msg)
    sa = a * sstep(0.3, 0.8, sun)
    if sa > 0:
        r = s * 0.42 * (0.6 + 0.4 * eout(sstep(0.3, 1.0, sun)))
        glow(ctx, x, y + 10, r * 3.2, hexc('#ffc24a'), 0.45 * sa)
        for k in range(10):
            ang = k * math.pi / 5 + t * 0.4
            line(ctx, [(x + math.cos(ang) * r * 1.3, y + 10 + math.sin(ang) * r * 1.3), (x + math.cos(ang) * r * 1.8, y + 10 + math.sin(ang) * r * 1.8)], r * 0.22, hexc('#ffb21f'), sa)
        circle(ctx, x, y + 10, r, hexc('#ffd84a'), sa)
        circle(ctx, x - r * 0.3, y + 10 - r * 0.1, r * 0.09, hexc('#7a4a10'), sa); circle(ctx, x + r * 0.3, y + 10 - r * 0.1, r * 0.09, hexc('#7a4a10'), sa)
        ctx.new_path(); ctx.arc(x, y + 10 + r * 0.1, r * 0.4, 0.2 * math.pi, 0.8 * math.pi); ctx.set_line_width(r * 0.08); setc(ctx, hexc('#7a4a10'), sa); ctx.stroke()

def sms(ctx, x, y, txt, a=1.0, fs=30, col=hexc('#3d8cff')):
    if a <= 0: return
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(fs)
    tw = ctx.text_extents(txt)[4]; w = tw + fs * 1.4; h = fs * 1.8
    pop = 0.8 + 0.2 * eout(clamp(a * 1.5))
    ctx.save(); ctx.translate(x, y); ctx.scale(pop, pop)
    rrect(ctx, -w / 2, -h / 2, w, h, h / 2, col, a)
    ctx.new_path(); ctx.move_to(w / 2 - h * 0.5, h * 0.3); ctx.line_to(w / 2 + 6, h * 0.6); ctx.line_to(w / 2 - h * 0.9, h * 0.42); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    ctx.move_to(-tw / 2, fs * 0.36); setc(ctx, hexc('#ffffff'), a); ctx.show_text(txt)
    ctx.restore()

# ------------------------------------------------------------------ A: the night before
def flat_room(ctx, t):
    vgrad(ctx, 500, FL, hexc('#151a33'), hexc('#232b4e'), -400, 1500)
    # window with city
    x0, y0, w, h = 120, 1000, 230, 220
    vgrad(ctx, y0, y0 + h, hexc('#0a0f26'), hexc('#1e2850'), x0, x0 + w)
    circle(ctx, x0 + 60, y0 + 55, 22, hexc('#f4efd8')); circle(ctx, x0 + 70, y0 + 49, 20, hexc('#0d1330'))
    rnd = random.Random(7)
    for k, (bx, bw, bh) in enumerate(((x0, 60, 90), (x0 + 55, 50, 140), (x0 + 100, 70, 70), (x0 + 165, 65, 120))):
        rect(ctx, bx, y0 + h - bh, bw, bh, hexc('#2a3158'))
        for j in range(5):
            if rnd.random() < 0.6: rect(ctx, bx + 8 + (j % 2) * 22, y0 + h - bh + 12 + (j // 2) * 26, 10, 12, hexc('#ffd27a'), 0.85)
    for (fx, fy, fw, fh) in ((x0 - 10, y0 - 10, w + 20, 10), (x0 - 10, y0 + h, w + 20, 14), (x0 - 10, y0, 10, h), (x0 + w, y0, 10, h), (x0 + w / 2 - 4, y0, 8, h)):
        rect(ctx, fx, fy, fw, fh, hexc('#cfc6b4'))
    # wall clock 11:48
    cx, cy = 235, 935
    circle(ctx, cx, cy, 34, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, 34, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#5a3e28')); ctx.stroke()
    m = 48 + t * 0.6
    am = m / 60 * 2 * math.pi; ah = (11 + m / 60) / 12 * 2 * math.pi
    line(ctx, [(cx, cy), (cx + 25 * math.sin(am), cy - 25 * math.cos(am))], 3.5, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 16 * math.sin(ah), cy - 16 * math.cos(ah))], 5, hexc('#222222'))
    # calendar with the day circled
    rect(ctx, 760, 990, 150, 160, hexc('#f4f0e6')); rect(ctx, 760, 990, 150, 34, hexc('#c2433a'))
    for r_ in range(3):
        for c_ in range(4): rect(ctx, 772 + c_ * 34, 1036 + r_ * 36, 24, 24, hexc('#d8d2c4'))
    ctx.new_path(); ctx.arc(840, 1084, 24, 0, 6.3); ctx.set_line_width(5); setc(ctx, hexc('#e0303a')); ctx.stroke()
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(26)
    ctx.move_to(774, 1016); setc(ctx, hexc('#ffffff')); ctx.show_text("PITCH 9 AM")
    # floor
    rect(ctx, -400, FL, 1900, 700, hexc('#3e3328'))
    for k in range(16): rect(ctx, -400 + k * 120, FL, 3, 700, hexc('#30271e'), 0.6)
    # desk with glowing laptop
    rect(ctx, 600, FL - 140, 300, 14, hexc('#8a6238')); rect(ctx, 612, FL - 126, 10, 126, hexc('#6a4a2a')); rect(ctx, 878, FL - 126, 10, 126, hexc('#6a4a2a'))
    ctx.new_path(); ctx.move_to(700, FL - 140); ctx.line_to(820, FL - 140); ctx.line_to(812, FL - 222); ctx.line_to(708, FL - 222); ctx.close_path(); setc(ctx, hexc('#2c3150')); ctx.fill()
    rect(ctx, 716, FL - 214, 88, 66, hexc('#cfe6ff'), 0.9); glow(ctx, 760, FL - 180, 170, hexc('#9fd3ff'), 0.3)
    rect(ctx, 726, FL - 204, 50, 8, hexc('#3d6fb0')); rect(ctx, 726, FL - 188, 66, 5, hexc('#8aa8d0')); rect(ctx, 726, FL - 178, 60, 5, hexc('#8aa8d0'))
    for k in range(4):   # crumpled drafts on the floor
        circle(ctx, 640 + k * 70 + 10 * math.sin(k), FL - 10, 11, hexc('#f0ece2'), 0.9)
    # couch
    rrect(ctx, 80, FL - 120, 300, 90, 20, hexc('#5a4a7a')); rrect(ctx, 70, FL - 170, 320, 70, 26, hexc('#6a5a8a'))
    rect(ctx, 100, FL - 30, 14, 30, hexc('#3a2a20')); rect(ctx, 346, FL - 30, 14, 30, hexc('#3a2a20'))

def scene_a(ctx, t, cache):
    flat_room(ctx, t)
    warmglow(ctx, 760, FL - 200, 380, 0.08, col=(0.5, 0.7, 1.0))
    # pacing 0 .. 3.3, then stops, texts Dad
    if t < 3.3:
        ph = t * 1.9
        x = 470 + 150 * math.sin(ph * 0.5)
        f = 1 if math.cos(ph * 0.5) > 0 else -1
        d = her(x, FL, f, pose=walk_pose(t * 6.2, amp=0.6, lean=0.1), brow='sad', mouth='flat')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.75 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    else:
        x = 470 + 150 * math.sin(3.3 * 1.9 * 0.5); f = 1
        d = her(x, FL, f, pose=dict(STAND, head=0.25, lean=0.06), brow='sad', mouth='flat')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.65 * sk['u'], sk['sh'][1] + 0.15 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + sk['f'] * 0.5 * sk['u'], sk['sh'][1] + 0.3 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 1))
    h = sk['hand_f']
    if t < 3.3:   # her slides printout
        rect(ctx, h[0] - 14, h[1] - 22, 28, 36, hexc('#ffffff')); rect(ctx, h[0] - 9, h[1] - 14, 18, 4, hexc('#3d6fb0'))
    else:
        rrect(ctx, h[0] - 9, h[1] - 15, 18, 30, 4, hexc('#1b2133')); rrect(ctx, h[0] - 7, h[1] - 12, 14, 23, 3, hexc('#bfe4ff'))
        glow(ctx, h[0], h[1], 60, hexc('#bfe4ff'), 0.4)
        k = sstep(3.9, 4.2, t)
        if k > 0:
            sms(ctx, h[0] + 140, h[1] - 30 - 20 * k, "Dad, can't sleep.", k, fs=26)
        k2 = sstep(4.9, 5.2, t)
        if k2 > 0:
            sms(ctx, h[0] + 140, h[1] + 34, "I'm so scared.", k2, fs=26)
    hx, hy = sk['head']
    storm(ctx, hx, hy - 2.3 * sk['u'] - 10, 100 + 12 * sstep(0.5, 5.5, t), t)
    cache['her'] = sk

# ------------------------------------------------------------------ B: the doorbell camera (5:52 AM)
STREET = 1010; MAT = 1418

def U(g): return 34 + (g - STREET) / (MAT - STREET) * 62

def bow(x, y, k=0.10):
    """fake fish-eye: horizontal lines bow towards the edges"""
    return y + k * ((x - 540) / 540) ** 2 * (y - 960)

def hline(ctx, y, w, col, a=1.0, k=0.10, x0=-60, x1=1140):
    pts = [(x, bow(x, y, k)) for x in range(int(x0), int(x1) + 1, 40)]
    line(ctx, pts, w, col, a)

def car(ctx, x, y, s, lights=1.0, door=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if lights > 0:
        gr = cairo.LinearGradient(120, 0, 520, 0); gr.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.55 * lights); gr.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        ctx.new_path(); ctx.move_to(118, -52); ctx.line_to(520, -110); ctx.line_to(520, 30); ctx.line_to(118, -34); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    rrect(ctx, -130, -78, 260, 50, 16, hexc('#8a3a30'))
    ctx.new_path(); ctx.move_to(-80, -76); ctx.line_to(-56, -122); ctx.line_to(52, -122); ctx.line_to(84, -76); ctx.close_path(); setc(ctx, hexc('#7a3028')); ctx.fill()
    ctx.new_path(); ctx.move_to(-66, -80); ctx.line_to(-50, -114); ctx.line_to(-6, -114); ctx.line_to(-6, -80); ctx.close_path(); setc(ctx, hexc('#9fb8cf')); ctx.fill()
    ctx.new_path(); ctx.move_to(4, -80); ctx.line_to(4, -114); ctx.line_to(46, -114); ctx.line_to(72, -80); ctx.close_path(); setc(ctx, hexc('#9fb8cf')); ctx.fill()
    rect(ctx, -130, -46, 260, 5, hexc('#d8d0c0'), 0.8)
    circle(ctx, 124, -58, 9, hexc('#fff2c0')); circle(ctx, -126, -58, 7, hexc('#ff5a4a'), 0.9)
    for wx in (-78, 80):
        circle(ctx, wx, -26, 26, hexc('#1a1a1e')); circle(ctx, wx, -26, 11, hexc('#9a9aa4'))
    if door > 0:
        ctx.new_path(); ctx.move_to(4, -76); ctx.line_to(4 + 10 * door, -124); ctx.line_to(4 + 70 * door, -110); ctx.line_to(4 + 70 * door, -32); ctx.close_path(); setc(ctx, hexc('#6a2820')); ctx.fill()
    ctx.restore()

def porch_world(ctx, t, dawn=0.0):
    # pre-dawn sky + houses across the street
    vgrad(ctx, 560, STREET - 40, mixc(hexc('#141c34'), hexc('#3a4a7a'), dawn), mixc(hexc('#2a3456'), hexc('#d89a8a'), dawn), -100, 1180)
    for k, (bx, bw, bh) in enumerate(((-40, 260, 150), (250, 220, 190), (500, 260, 140), (790, 330, 170))):
        rect(ctx, bx, STREET - 40 - bh, bw, bh, hexc('#1e2440'))
        ctx.new_path(); ctx.move_to(bx - 10, STREET - 40 - bh); ctx.line_to(bx + bw / 2, STREET - 40 - bh - 60); ctx.line_to(bx + bw + 10, STREET - 40 - bh); ctx.close_path(); setc(ctx, hexc('#171b32')); ctx.fill()
        if k in (1, 3): rect(ctx, bx + 40, STREET - 40 - bh + 40, 30, 34, hexc('#ffd27a'), 0.7)
    # street lamp
    rect(ctx, 1000, STREET - 200, 8, 200, hexc('#2a2e40')); circle(ctx, 1004, STREET - 202, 12, hexc('#ffe2a8'))
    glow(ctx, 1004, STREET - 200, 160, hexc('#ffd27a'), 0.25)
    # street + kerb
    rect(ctx, -100, STREET - 40, 1300, 44, hexc('#2c2f3a'))
    hline(ctx, STREET - 18, 3, hexc('#c8c8a0'), 0.5)
    rect(ctx, -100, STREET + 4, 1300, 8, hexc('#6a6a70'))
    # lawn
    vgrad(ctx, STREET + 10, MAT + 30, hexc('#22382a'), hexc('#2e4a34'), -100, 1200)
    # path (trapezoid to the porch)
    ctx.new_path(); ctx.move_to(300, STREET + 10); ctx.line_to(380, STREET + 10); ctx.line_to(700, MAT - 40); ctx.line_to(420, MAT - 40); ctx.close_path()
    setc(ctx, hexc('#8a8478')); ctx.fill()
    for j in range(7):
        q = (j + 1) / 8; y = lerp(STREET + 10, MAT - 40, q)
        line(ctx, [(lerp(300, 420, q), y), (lerp(380, 700, q), y)], 2, hexc('#6a6458'), 0.8)
    # porch boards + step
    rect(ctx, -100, MAT - 40, 1300, 900, hexc('#6a5038'))
    for j in range(9): hline(ctx, MAT - 40 + j * 60, 3, hexc('#4a3626'), 0.8, k=0.18)
    rect(ctx, -100, MAT - 46, 1300, 10, hexc('#8a6a4a'))
    # mat
    ctx.new_path(); ctx.move_to(390, MAT - 30); ctx.line_to(700, MAT - 30); ctx.line_to(740, MAT + 34); ctx.line_to(350, MAT + 34); ctx.close_path()
    setc(ctx, hexc('#6a3a26')); ctx.fill()
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(36)
    # plant pots
    for (px, s) in ((150, 1.0), (930, 1.1)):
        rrect(ctx, px - 50 * s, MAT - 10, 100 * s, 90 * s, 12, hexc('#9a5a3a'))
        for k in range(6): circle(ctx, px - 40 * s + k * 16 * s, MAT - 20 - 20 * math.sin(k * 1.3), 26 * s, hexc('#2e5a3a'))

def dad_path(p):
    x = 352 + 205 * p + 40 * math.sin(math.pi * p)
    g = lerp(STREET + 8, MAT - 4, p)
    return x, g

def scene_b(ctx, t, cache):
    k = t - B0
    porch_world(ctx, t, dawn=0.15 * sstep(0, 8, k))
    # car arrives 0..1.0
    cx = kf(k, [(0.0, -260), (1.0, 230)])
    lights = 1.0 if k < 1.1 else 1.0 - sstep(1.1, 1.5, k)
    car(ctx, cx, STREET - 6, 0.8, lights=lights, door=sstep(1.1, 1.4, k) * (1 - sstep(1.7, 2.0, k)))
    cache['car'] = cx
    if k < 1.25: return
    # Dad: path walk 1.3..3.0, crouch 3.0..3.9, stand, reach 3.9..4.7, shh 4.7..5.9, thumbs 5.9..6.9, away 6.9..
    if k < 3.0:
        p = eio((k - 1.3) / 1.7) if k > 1.3 else 0.0
        x, g = dad_path(p); u = U(g)
        bob = abs(math.sin(k * 7.5)) * 0.12 * u
        d = dad(x, g - bob, 1, u=u, pose=walk_pose(k * 7.5, amp=0.55, lean=0.2), mouth='flat', brow='up')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.5 * sk['u'], sk['sh'][1] + 0.75 * sk['u']))
        hold = True
    else:
        x, g = dad_path(1.0); u = U(g)
        q = sstep(3.0, 3.4, k) * (1 - sstep(3.6, 3.95, k))
        pose = lerp_pose(dict(STAND, lean=0.06), dict(lean=0.55, head=-0.25, bl=(1.15, 2.1), fl=(1.0, 1.9), ba=(0.4, 0.4), fa=(0.9, 0.3)), q)
        d = dad(x, g, 1, u=u, pose=pose, mouth='flat', brow='up')
        hold = k < 3.45
        if k < 3.95:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.75 + 0.4 * q) * sk['u'], sk['sh'][1] + (0.55 + 0.6 * q) * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + (0.5 + 0.5 * q) * sk['u'], sk['sh'][1] + (0.75 + 0.45 * q) * sk['u']))
        elif k < 4.75:   # reaches for the bell (the camera)
            r = sstep(3.95, 4.55, k)
            d['pose'] = dict(STAND, lean=0.06 + 0.1 * r, head=-0.2 * r)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.4 + 1.0 * r) * sk['u'], sk['sh'][1] - (0.1 + 0.85 * r) * sk['u']))
            d['mouth'] = 'flat'
        elif k < 5.95:   # stops – finger to his lips
            d['pose'] = dict(STAND, lean=0.02, head=-0.05)
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.75 * sk['hr'], sk['head'][1] + 0.35 * sk['hr']))
            d['mouth'] = 'flat'; d['brow'] = 'flat'
        elif k < 6.95:   # thumbs-up to the lens
            d['pose'] = dict(STAND, lean=0.0, head=-0.1)
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] - 0.35 * sk['u']))
            d['mouth'] = 'smile'; d['brow'] = 'up'
        else:            # tiptoes away
            p = 1.0 - eio((k - 6.95) / 1.6)
            x, g = dad_path(p); u = U(g); bob = abs(math.sin(k * 7.5)) * 0.12 * u
            d = dad(x, g - bob, -1, u=u, pose=walk_pose(k * 7.5, amp=0.55, lean=0.2), mouth='smile', brow='up')
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.2 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 4))
    cache['dad'] = sk
    hf = sk['hand_f']; u = sk['u']
    if hold:
        coffee(ctx, hf[0], hf[1] + 0.3 * u, s=u / 60, steam=1.0, t=t)
        hb = sk['hand_b']; note_card(ctx, hb[0], hb[1] + 0.1 * u, s=u / 60)
    if k >= 3.45:   # left on the mat
        coffee(ctx, 600, MAT + 4, s=1.25, steam=1.0, t=t); note_card(ctx, 520, MAT + 6, s=1.3, rot=-0.08)
    if 3.95 <= k < 4.75:
        r = sstep(3.95, 4.55, k)
        pointer(ctx, hf[0], hf[1], (0.2 + 0.25 * r) * u, 1)
    elif 5.95 <= k < 6.95:
        thumb(ctx, hf[0], hf[1], 0.32 * u, 1)
    elif 4.75 <= k < 5.95:
        rrect(ctx, hf[0] - 0.05 * u, hf[1] - 0.45 * u, 0.1 * u, 0.5 * u, 0.05 * u, BODY)

def cam_feed(ctx, t):
    """doorbell-camera look over the whole frame: desaturate, cool tint, barrel vignette, scanlines, HUD"""
    ctx.save(); ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.78); ctx.paint(); ctx.restore()
    ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.set_source_rgba(0.78, 0.95, 0.92, 1.0); ctx.paint(); ctx.restore()
    gr = cairo.RadialGradient(FW / 2, 1050, 380, FW / 2, 1050, 1000); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0, 0.85)
    ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source(gr); ctx.fill()
    for y in range(640, FH, 6): rect(ctx, 0, y, FW, 2, hexc('#000000'), 0.07)
    roll = (t * 260) % 1300 + 600
    rect(ctx, 0, roll, FW, 30, hexc('#ffffff'), 0.03)
    # HUD (top of the feed, well inside the safe area)
    k = t - B0
    sec = 41 + int(k * 1.7)
    if int(t * 2) % 2 == 0: circle(ctx, 76, 704, 11, hexc('#ff3b3b'))
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(30)
    ctx.move_to(98, 715); setc(ctx, hexc('#ffffff'), 0.92); ctx.show_text("REC   FRONT DOOR")
    s = "5:52:%02d AM" % min(59, sec); ex = ctx.text_extents(s)
    ctx.move_to(FW - 60 - ex[4], 715); setc(ctx, hexc('#ffffff'), 0.92); ctx.show_text(s)
    # lens corners
    for (x, y, sx, sy) in ((40, 670, 1, 1), (FW - 40, 670, -1, 1), (40, 1420, 1, -1), (FW - 40, 1420, -1, -1)):
        line(ctx, [(x, y + sy * 50), (x, y), (x + sx * 50, y)], 4, hexc('#ffffff'), 0.6)

# ------------------------------------------------------------------ C: 7:04 AM, the doorstep
def front_door(ctx, t, open_=0.0):
    vgrad(ctx, 500, FL, hexc('#e8c9a0'), hexc('#f3dcb8'), -400, 1500)   # house wall in morning light
    for j in range(14): rect(ctx, -400, 560 + j * 64, 1900, 3, hexc('#d4b48a'), 0.7)
    # morning sun from the left
    warmglow(ctx, 80, 900, 700, 0.25)
    # door frame + open doorway (dark hall behind)
    rect(ctx, 400, FL - 380, 280, 380, hexc('#efe6d6'))
    rect(ctx, 420, FL - 362, 240, 362, hexc('#3a3048'))
    warmglow(ctx, 540, FL - 180, 220, 0.12)
    dw = 240 * (1 - 0.8 * open_)
    rect(ctx, 420, FL - 362, dw, 362, hexc('#4a6a8a'))
    if dw > 80:
        rect(ctx, 440, FL - 340, dw - 40, 140, hexc('#5a7a9a')); rect(ctx, 440, FL - 180, dw - 40, 150, hexc('#5a7a9a'))
        circle(ctx, 420 + dw - 22, FL - 190, 8, hexc('#d9a441'))
    # the doorbell camera beside the door
    rrect(ctx, 700, FL - 230, 34, 70, 12, hexc('#2c3150')); circle(ctx, 717, FL - 208, 9, hexc('#111522')); circle(ctx, 717, FL - 178, 7, hexc('#7fd3ff'))
    glow(ctx, 717, FL - 178, 26, hexc('#7fd3ff'), 0.4)
    # porch light
    rrect(ctx, 352, FL - 300, 26, 40, 6, hexc('#2c2f3a'))
    # floor, mat, plant
    rect(ctx, -400, FL, 1900, 700, hexc('#8a6a4a'))
    for k in range(16): rect(ctx, -400 + k * 120, FL, 3, 700, hexc('#6a5038'), 0.6)
    ctx.new_path(); ctx.save(); ctx.translate(540, FL + 14); ctx.scale(170, 16); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6a3a26')); ctx.fill()
    rrect(ctx, 790, FL - 90, 90, 90, 12, hexc('#9a5a3a'))
    for k in range(6): circle(ctx, 800 + k * 15, FL - 100 - 20 * math.sin(k * 1.3), 24, hexc('#3e7a4a'))

def scene_c(ctx, t, cache):
    k = t - C0
    front_door(ctx, t, open_=sstep(0.0, 0.7, k))
    picked = k > 1.35
    if not picked:
        coffee(ctx, 600, FL + 14, s=0.9, steam=1.0, t=t); note_card(ctx, 520, FL + 16, s=0.9, rot=-0.08)
    x = kf(k, [(0.2, 520), (0.9, 545)])
    if k < 0.9:
        d = her(x, FL, 1, pose=walk_pose(k * 6, amp=0.4), brow='flat', mouth='flat')
    elif k < 3.2:
        q = sstep(0.95, 1.25, k) * (1 - sstep(1.45, 1.8, k))
        pose = lerp_pose(dict(STAND, head=0.2), dict(lean=0.5, head=-0.2, bl=(1.1, 2.0), fl=(0.95, 1.8), ba=(0.4, 0.4), fa=(0.9, 0.3)), q)
        d = her(x, FL, 1, pose=pose, brow='up', mouth='o' if k < 1.3 else 'smile')
        if k < 1.8: d['fa_t'] = (lambda sk: (sk['sh'][0] + (0.6 + 0.5 * q) * sk['u'], sk['sh'][1] + (0.5 + 0.7 * q) * sk['u']))
        else:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.8 * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.6 * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
            d['pose'] = dict(STAND, head=0.25)
    else:   # watches the clip on her phone
        d = her(x, FL, 1, pose=dict(STAND, head=0.18), brow='up', mouth='smile' if k > 4.0 else 'flat')
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] - 0.05 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.45 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 2))
    cache['her'] = sk
    hf, hb = sk['hand_f'], sk['hand_b']
    if picked and k < 3.2:
        note_card(ctx, hf[0], hf[1] + 6, s=0.9, rot=-0.3)
        if k > 1.8: coffee(ctx, hb[0], hb[1] + 18, s=0.9, steam=1.0, t=t)
    if k >= 3.2:
        coffee(ctx, hb[0], hb[1] + 18, s=0.9, steam=1.0, t=t)
        rrect(ctx, hf[0] - 9, hf[1] - 15, 18, 30, 4, hexc('#1b2133')); rrect(ctx, hf[0] - 7, hf[1] - 12, 14, 23, 3, hexc('#bfe4ff'))
        if k > 3.8: tear_drops(ctx, sk, k - 3.8, rate=1.4)
        if k > 4.2:
            for j in range(4):
                ph = ((k - 4.2) * 0.5 + j / 4) % 1
                heart(ctx, sk['head'][0] + 30 + 40 * math.sin(j * 2 + ph * 3), sk['head'][1] - 40 - ph * 110, 12, hexc('#ff6b8b'), (1 - ph) * 0.85)
    hx, hy = sk['head']
    storm(ctx, hx, hy - 2.1 * sk['u'] - 10, 58, t, sun=sstep(SUNPOP - 0.2, SUNPOP + 0.8, t), words=False)

def note_closeup(ctx, t):
    k = t - C0
    a = sstep(1.6, 1.85, k) * (1 - sstep(3.05, 3.3, k))
    if a <= 0: return
    rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.5 * a)
    ctx.save(); ctx.translate(FW / 2, 1010); ctx.rotate(-0.04); s = 0.9 + 0.1 * eout(a)
    ctx.scale(s, s)
    rect(ctx, -330 + 10, -190 + 12, 660, 380, hexc('#000000'), 0.35 * a)
    rect(ctx, -330, -190, 660, 380, hexc('#fff6d8'), a)
    line(ctx, [(-330, 0), (330, 0)], 2, hexc('#e6d6a8'), a)
    for j in range(4): line(ctx, [(-280, -90 + j * 70), (280, -90 + j * 70)], 1.5, hexc('#c9d6ee'), 0.7 * a)
    ctx.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    for (s_, y) in (("You were born", -60), ("ready.", 24)):
        ex = ctx.text_extents(s_); ctx.move_to(-ex[4] / 2, y); setc(ctx, hexc('#1f2a5a'), a); ctx.show_text(s_)
    ctx.set_font_size(54); s_ = "- Dad"; ex = ctx.text_extents(s_); ctx.move_to(150 - ex[4] / 2, 120); setc(ctx, hexc('#1f2a5a'), a); ctx.show_text(s_)
    heart(ctx, 250, 104, 20, hexc('#e0485a'), a)
    # tiny sun doodle
    for j in range(8):
        ang = j * math.pi / 4
        line(ctx, [(-230 + math.cos(ang) * 30, 110 + math.sin(ang) * 30), (-230 + math.cos(ang) * 44, 110 + math.sin(ang) * 44)], 4, hexc('#e0a01c'), a)
    circle(ctx, -230, 110, 22, hexc('#ffd24a'), a)
    ctx.restore()

def clip_inset(ctx, t, M, z, cache):
    """the doorbell clip playing on her phone, as a pop-out screen above her hand"""
    k = t - C0
    a = sstep(3.3, 3.6, k)
    if a <= 0 or 'her' not in cache: return
    hx, hy = M(*cache['her']['hand_f'])
    ctx.push_group(); _a = a; a = 1.0
    w, h = 300, 210
    x0 = clamp(hx + 30, 40, FW - 40 - w); y0 = hy - h - 60
    line(ctx, [(hx + 6, hy - 20), (x0 + 30, y0 + h)], 3, hexc('#ffffff'), 0.6 * a)
    rrect(ctx, x0 - 8, y0 - 8, w + 16, h + 16, 22, hexc('#1b2133'), a)
    vgrad(ctx, y0, y0 + h * 0.55, hexc('#47566a'), hexc('#5d6e80'), x0, x0 + w)
    rect(ctx, x0, y0 + h * 0.55, w, h * 0.45, hexc('#4a5848'), a)
    # mini dad giving the thumbs-up
    d = dad(x0 + w * 0.42, y0 + h - 12, 1, u=34, pose=dict(STAND), mouth='smile', brow='up', alpha=a)
    d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] - 0.35 * sk['u']))
    s2 = draw_figure(ctx, d); hf = s2['hand_f']; thumb(ctx, hf[0], hf[1], 0.32 * 34, 1, a=a)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.new_path(); ctx.rectangle(x0, y0, w, h); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.7 * a); ctx.fill(); ctx.restore()
    circle(ctx, x0 + 20, y0 + 20, 7, hexc('#ff3b3b'), a)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(20)
    ctx.move_to(x0 + 34, y0 + 27); setc(ctx, hexc('#ffffff'), 0.9 * a); ctx.show_text("5:52 AM")
    # replay arrow
    ctx.new_path(); ctx.arc(x0 + w - 30, y0 + 26, 12, 0.3, 5.6); ctx.set_line_width(4); setc(ctx, hexc('#ffffff'), 0.9 * a); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(_a)

# ------------------------------------------------------------------ D: 9 AM, the pitch
def meeting_room(ctx, t):
    vgrad(ctx, 500, FL, hexc('#dfe4ea'), hexc('#eef1f4'), -400, 1500)
    # tall windows with city skyline in daylight
    for wx in (-260, 860):
        vgrad(ctx, 880, FL - 60, hexc('#8fc0ea'), hexc('#d6ecfa'), wx, wx + 300)
        for j in range(4): rect(ctx, wx + 20 + j * 70, FL - 60 - 120 - (j % 2) * 80, 50, 120 + (j % 2) * 80, hexc('#a8c4dc'))
        rect(ctx, wx, 870, 300, 10, hexc('#9aa4b0')); rect(ctx, wx + 145, 870, 8, FL - 920, hexc('#9aa4b0'))
    # screen with the slide
    rect(ctx, 200, 930, 440, 280, hexc('#2c3150'))
    rect(ctx, 212, 942, 416, 256, hexc('#ffffff'))
    ctx.select_font_face(ANTON, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(36)
    ctx.move_to(236, 990); setc(ctx, hexc('#2c3150')); ctx.show_text("OUR NEXT STEP")
    prog = sstep(D0 + 0.6, D0 + 2.6, t)
    bars = [50, 80, 110, 160]
    for j, bh in enumerate(bars):
        hh = bh * clamp(prog * 4 - j)
        rect(ctx, 250 + j * 80, 1180 - hh, 50, hh, hexc('#ffb21f') if j == 3 else hexc('#5a8ad0'))
    if prog > 0.9:
        line(ctx, [(260, 1110), (350, 1080), (430, 1050), (520, 990)], 5, hexc('#2eaa6a'))
        ctx.new_path(); ctx.move_to(520, 975); ctx.line_to(542, 984); ctx.line_to(524, 1000); ctx.close_path(); setc(ctx, hexc('#2eaa6a')); ctx.fill()
    # floor
    rect(ctx, -400, FL, 1900, 700, hexc('#8a8f9a'))
    # podium with his coffee and note
    ctx.new_path(); ctx.move_to(800, FL - 170); ctx.line_to(920, FL - 170); ctx.line_to(905, FL); ctx.line_to(815, FL); ctx.close_path(); setc(ctx, hexc('#5a4632')); ctx.fill()
    rect(ctx, 792, FL - 176, 136, 12, hexc('#7a5a3a'))
    coffee(ctx, 890, FL - 176, s=0.9, steam=0.6, t=t)
    note_card(ctx, 830, FL - 176, s=1.0)

def coworkers(ctx, t, clap=0.0):
    seats = [(140, '#3a5a8a', 'short'), (330, '#6a4a7a', 'pony'), (520, '#2e6a5a', 'short'), (720, '#8a5a3a', 'bun'), (910, '#4a4a5a', 'short')]
    for i, (x, c, hair) in enumerate(seats):
        y = FL + 140
        nod = 0.08 * math.sin(t * 3 + i) if t > D0 + 2.6 else 0
        ctx.save(); ctx.translate(x, y); ctx.rotate(nod * 0.3)
        rrect(ctx, -46, -10, 92, 160, 36, hexc(c))
        circle(ctx, 0, -46, 34, HEAD)
        if hair == 'bun': circle(ctx, 0, -84, 15, BROWN)
        if hair == 'pony': circle(ctx, 0, -40, 20, BROWN)
        ctx.new_path(); ctx.arc(0, -46, 34, math.pi * 1.05, math.pi * 1.95); ctx.set_line_width(10); setc(ctx, BROWN if hair != 'short' or i % 2 else hexc('#2a2a2a')); ctx.stroke()
        ctx.restore()
        if clap > 0:
            ph = abs(math.sin(t * 11 + i * 1.7))
            for s in (-1, 1):
                hx = x + s * (14 + 14 * ph); hy = y - 120 - 10 * i % 3
                line(ctx, [(x + s * 40, y + 6), (hx, hy)], 12, hexc(c), clap)
                circle(ctx, hx, hy, 11, BODY, clap)
    # chair backs
    for (x, c, hair) in seats: rrect(ctx, x - 58, FL + 210, 116, 120, 20, hexc('#2c2f3a'))

def scene_d(ctx, t, cache):
    k = t - D0
    meeting_room(ctx, t)
    x = 720
    if k < 3.6:   # presents, gesturing to the screen
        g = math.sin(k * 2.2)
        d = her(x, FL, -1, pose=dict(STAND, lean=0.02, head=-0.05), mouth='o' if int(k * 5) % 2 else 'smile', brow='up')
        d['fa_t'] = (lambda sk: (sk['sh'][0] - (1.15 + 0.15 * g) * sk['u'], sk['sh'][1] - (0.55 + 0.2 * g) * sk['u']))
    else:         # turns to the room – thumbs-up to the lens, like Dad did
        d = her(x, FL, 1, pose=dict(STAND, head=-0.08), mouth='smile', brow='up', blush=0.6)
        d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.95 * sk['u'], sk['sh'][1] - 0.35 * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 5))
    cache['her'] = sk
    if k >= 3.6: thumb(ctx, sk['hand_f'][0], sk['hand_f'][1], 0.32 * sk['u'], 1)
    hx, hy = sk['head']
    storm(ctx, hx, hy - 2.1 * sk['u'] - 10, 64, t, sun=1.0, words=False)
    if k > 3.0:
        for j in range(8):
            ph = ((k - 3.0) * 0.4 + j / 8) % 1
            star(ctx, 540 + 420 * math.sin(j * 1.9), 1300 - ph * 320, 9 * (1 - ph), hexc('#ffd84a'), (1 - ph) * sstep(3.0, 3.5, k))
    coworkers(ctx, t, clap=sstep(3.1, 3.4, k) * (1 - sstep(5.0, 5.6, k)))

# ------------------------------------------------------------------ camera + text
def keycam(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t <= t1:
            q = eio((t - t0) / (t1 - t0)); return tuple(lerp(x, y, q) for x, y in zip(a, b))
    return keys[-1][1:]

CAMK = [(0, 1.55, 560, 1215), (3.3, 1.65, 520, 1225), (B0 - 0.01, 1.8, 510, 1240),
        (B0, 1.12, 560, 1130), (C0 - 0.01, 1.14, 560, 1135),
        (C0, 1.75, 545, 1225), (C0 + 1.5, 1.9, 560, 1245), (C0 + 3.2, 1.85, 590, 1230), (D0 - 0.01, 1.9, 590, 1235),
        (D0, 1.45, 540, 1225), (D0 + 3.4, 1.55, 560, 1245), (THESIS, 1.5, 560, 1255), (TOTAL, 1.42, 555, 1245)]

def cam(t):
    bounds = [0, B0, C0, D0, TOTAL + 1]
    for a, b in zip(bounds, bounds[1:]):
        if a <= t < b:
            seg = [k_ for k_ in CAMK if a <= k_[0] < b or k_[0] == b - 0.01]
            return keycam(seg, t)
    return CAMK[-1][1:]

def texts(ctx, t, cache, M, z):
    def bub(key, lines, t0, t1, thought=False, fs=40):
        if key in cache and cache[key] and t0 < t < t1:
            X, Y = M(*cache[key]['head']); hr = cache[key]['hr'] * z
            bubble(ctx, X, Y - hr - 24, lines, sstep(t0, t0 + 0.15, t) * (1 - sstep(t1 - 0.2, t1, t)), fs=fs, thought=thought)
    if B0 < t < C0: bub('dad', ["Shh...", "let her sleep."], B0 + 4.75, B0 + 5.95, fs=38)
    if D0 < t < TOTAL: bub('her', ["That one was", "for you, Dad."], D0 + 3.8, THESIS - 0.2)
    BH = 640 + 110 * sstep(THESIS, THESIS + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.05, 0.68); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    def lab(s, t0, t1, bg='#2a4a7a'):
        if t0 <= t < t1: label(ctx, s, FW / 2, 222, 42, '#fff3d0', sstep(t0, t0 + 0.2, t) * (1 - sstep(t1 - 0.2, t1, t)), bg=bg)
    lab("11:48 PM · THE NIGHT BEFORE", 0, B0, bg='#3a2a6a')
    lab("7:04 AM", C0, D0, bg='#7a4a1a')
    lab("9:00 AM · THE PITCH", D0, THESIS - 0.2, bg='#7a4a1a')
    captions(ctx, t, "HER BIGGEST PITCH WAS AT 9 AM.", "SHE COULDN'T SLEEP.", 0.15, 0.9, B0 - 0.6, col2='#ff8a7a')
    captions(ctx, t, "5:52 AM. HER DOORBELL CAMERA...", "...CAUGHT SOMEONE.", B0 + 0.1, B0 + 0.9, B0 + 3.4)
    captions(ctx, t, "HE DROVE 2 HOURS...", "...AND NEVER RANG THE BELL.", B0 + 4.05, B0 + 4.7, C0 - 0.6)
    captions(ctx, t, "SHE OPENED THE DOOR.", "THE COFFEE WAS STILL WARM.", C0 + 0.1, C0 + 0.8, C0 + 1.5)
    captions(ctx, t, "SHE WATCHED THE CLIP...", "...AND THE CLOUD WAS GONE.", C0 + 3.35, C0 + 4.2, D0 - 0.5)
    captions(ctx, t, "SHE WALKED IN WITH HIS NOTE.", "SHE OWNED THE ROOM.", D0 + 0.1, D0 + 0.9, THESIS - 0.6)
    if t > THESIS - 0.1:
        thesis(ctx, t, THESIS, "SOME LOVE DOESN'T KNOCK.", "IT JUST", "SHOWS UP.", "Tag the one who always shows up for you.")

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(FW / 2, SY); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < B0: scene_a(ctx, t, cache)
    elif t < C0: scene_b(ctx, t, cache)
    elif t < D0: scene_c(ctx, t, cache)
    else: scene_d(ctx, t, cache)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + SY)
    if B0 <= t < C0: cam_feed(ctx, t)
    if C0 <= t < D0:
        clip_inset(ctx, t, M, z, cache)
        note_closeup(ctx, t)
    texts(ctx, t, cache, M, z)
    for c in CUTS:
        d = abs(t - c)
        if d < 0.14: rect(ctx, 0, 0, FW, FH, hexc('#05060c'), 0.55 * (1 - d / 0.14))
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
