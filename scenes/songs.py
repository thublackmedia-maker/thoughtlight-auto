from kit import *

# HE SANG IT BACK – every morning in 1996 a young mom sang her boy the same little kitchen song
# ("Little bird, fly home...") and folded him a paper bird. 2026: she works alone at a grey laundromat
# counter; nobody sings any more. 9 AM a paper bird carrying one golden note flies in the door; 11 AM
# another; 2 PM another – each note colours one part of the grey room and the regulars start humming.
# 5 PM the last bird lands on her hand: the grown son is in the doorway, singing her song back.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'sg', 15.0)
B_START = 5.4                       # 2026 laundromat
BIRDS = [(9.6, 11.0), (13.7, 14.8), (16.3, 17.2), (18.0, 19.3)]   # (enter, land)
JUMPS = [(13.2, 13.6, 9, 11), (15.8, 16.2, 11, 14), (17.5, 17.9, 14, 17)]   # clock spins (t0, t1, h0, h1)
DOOR_SON = 19.6
WALK0, WALK1 = 21.2, 22.5
HUG = 22.6
THESIS_T = 24.9
FLOOR = 1360
CTOP = 1272                          # counter top
MOM_X = 850
LAND = [(748, CTOP - 4), (790, CTOP - 4), (832, CTOP - 4)]
REGION = [((415, 1130), 330), ((480, 1240), 300), ((560, 850), 480)]   # what each note colours (world)
APRON = hexc('#9a7cc9'); SONC = hexc('#2f6b5a'); SCARF = hexc('#d6453d')
GOLD = hexc('#ffd27a')

def fig(x, ground, u, f, pose, t, seed, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=pose, coat=None, skirt=False, buttons=(0, 0), mouth='smile', brow='flat')
    d.update(kw)
    return alive(d, t, seed)

SIT = dict(lean=0.04, head=0.0, bl=(1.5, 1.5), fl=(1.58, 1.5), ba=(0.4, 0.6), fa=(0.6, 0.9))

def note(ctx, x, y, s, col, a=1.0):
    if a <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.25)
    ctx.new_path(); ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(0, 0, s, 0, 6.3); ctx.restore(); setc(ctx, col, a); ctx.fill()
    ctx.restore()
    line(ctx, [(x + s * 1.05, y - s * 0.2), (x + s * 1.05, y - s * 3.4)], s * 0.38, col, a)
    line(ctx, [(x + s * 1.05, y - s * 3.4), (x + s * 2.1, y - s * 2.4)], s * 0.38, col, a)

def pbird(ctx, x, y, s, flap, f=1, a=1.0, col='#fbf6ea', carry=True, rot=0.0):
    """origami paper bird; flap -1..1 (wing tip up/down); carries a small golden note"""
    if a <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(f, 1)
    c = hexc(col); sh = mixc(c, hexc('#b9ae96'), 0.55)
    # back wing
    ctx.new_path(); ctx.move_to(-0.1 * s, -0.05 * s); ctx.line_to(0.35 * s, -0.05 * s); ctx.line_to(-0.25 * s, (-0.9 * flap - 0.1) * s); ctx.close_path(); setc(ctx, sh, a); ctx.fill()
    # body + tail + head
    ctx.new_path(); ctx.move_to(-0.95 * s, -0.35 * s); ctx.line_to(-0.2 * s, 0.12 * s); ctx.line_to(0.55 * s, 0.1 * s); ctx.line_to(0.95 * s, -0.42 * s)
    ctx.line_to(0.75 * s, -0.08 * s); ctx.line_to(0.1 * s, -0.12 * s); ctx.close_path(); setc(ctx, c, a); ctx.fill()
    ctx.new_path(); ctx.move_to(0.95 * s, -0.42 * s); ctx.line_to(1.12 * s, -0.3 * s); ctx.line_to(0.85 * s, -0.28 * s); ctx.close_path(); setc(ctx, hexc('#e9a23b'), a); ctx.fill()
    # front wing
    ctx.new_path(); ctx.move_to(-0.15 * s, -0.08 * s); ctx.line_to(0.45 * s, -0.08 * s); ctx.line_to(-0.05 * s, (-1.0 * flap - 0.05) * s); ctx.close_path(); setc(ctx, mixc(c, hexc('#ffffff'), 0.4), a); ctx.fill()
    ctx.new_path(); ctx.move_to(-0.15 * s, -0.08 * s); ctx.line_to(0.45 * s, -0.08 * s); ctx.line_to(-0.05 * s, (-1.0 * flap - 0.05) * s); ctx.close_path()
    ctx.set_line_width(0.05 * s); setc(ctx, sh, a); ctx.stroke()
    ctx.restore()
    if carry:
        line(ctx, [(x, y + 0.1 * s), (x, y + 0.45 * s)], 1.5, hexc('#c9a24a'), a)
        glow(ctx, x + 4, y + 0.7 * s, 26, GOLD, 0.45 * a)
        note(ctx, x - 2, y + 0.85 * s, 0.17 * s, GOLD, a)

def bird_pos(i, t):
    """screen-world position of bird i, flap, alpha, landed"""
    b0, b1 = BIRDS[i]
    if t < b0: return None
    A = (195, 1090)
    B = LAND[i] if i < 3 else (MOM_X - 80, 1206)
    if t < b1:
        q = (t - b0) / (b1 - b0)
        p = bez(A, (B[0], B[1] - 30), eio(q), 170 + 40 * i)
        return p, math.sin(t * 16), sstep(b0, b0 + 0.15, t), False
    return (B[0], B[1] - 30), 0.15, 1.0, True

def clock_hours(t):
    if t < B_START: return 7.5
    h = kf(t, [(B_START, 8.9), (9.6, 9.0)])
    for (a, b, h0, h1) in JUMPS:
        if t >= a: h = h0 + (h1 - h0) * eio((t - a) / (b - a))
    return h

def wall_clock(ctx, cx, cy, h):
    circle(ctx, cx, cy, 44, hexc('#f2ece0')); ctx.new_path(); ctx.arc(cx, cy, 44, 0, 6.3); ctx.set_line_width(6); setc(ctx, hexc('#3a3a46')); ctx.stroke()
    for k in range(12):
        a = k / 12 * 6.283; line(ctx, [(cx + 34 * math.sin(a), cy - 34 * math.cos(a)), (cx + 39 * math.sin(a), cy - 39 * math.cos(a))], 3, hexc('#555555'))
    am = (h % 1) * 6.283; ah = (h % 12) / 12 * 6.283
    line(ctx, [(cx, cy), (cx + 31 * math.sin(am), cy - 31 * math.cos(am))], 3.5, hexc('#222222'))
    line(ctx, [(cx, cy), (cx + 20 * math.sin(ah), cy - 20 * math.cos(ah))], 5.5, hexc('#222222'))
    circle(ctx, cx, cy, 4, hexc('#c83a3a'))

# ------------------------------------------------------------------ A: 1996 kitchen
def kitchen(ctx, t, bubbles, cache):
    vgrad(ctx, 600, FLOOR, hexc('#f3c98e'), hexc('#e9b277'), -600, 1700)
    for k in range(-6, 22): rect(ctx, k * 70, 600, 3, FLOOR - 600, hexc('#e0a868'), 0.5)
    # window with morning sun
    rrect(ctx, 640, 760, 300, 250, 10, hexc('#ffffff')); vgrad(ctx, 775, 995, hexc('#bfe4ff'), hexc('#ffe8b0'), 655, 925)
    circle(ctx, 860, 830, 40, hexc('#fff3c4')); glow(ctx, 860, 830, 160, hexc('#fff1c8'), 0.5)
    rect(ctx, 787, 775, 6, 220, hexc('#ffffff')); rect(ctx, 655, 882, 270, 6, hexc('#ffffff'))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    gr = cairo.LinearGradient(640, 1000, 760, 1360); gr.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.18); gr.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.new_path(); ctx.move_to(655, 995); ctx.line_to(925, 995); ctx.line_to(1060, FLOOR); ctx.line_to(560, FLOOR); ctx.close_path(); ctx.set_source(gr); ctx.fill(); ctx.restore()
    # calendar 1996 + kid drawing
    rect(ctx, 470, 800, 110, 130, hexc('#ffffff')); rect(ctx, 470, 800, 110, 30, hexc('#d1342f'))
    text_center(ctx, "1996", 525, 824, 22, (1, 1, 1, 1), 1.0, shadow=False)
    for r in range(4):
        for c in range(5): rect(ctx, 480 + c * 19, 842 + r * 20, 12, 12, hexc('#d8d0c0'))
    # stove + pot
    rect(ctx, 90, 1130, 260, FLOOR - 1130, hexc('#f4f4f0')); rect(ctx, 90, 1120, 260, 16, hexc('#3a3a3a'))
    for x in (150, 290): circle(ctx, x, 1290, 14, hexc('#8a8a8a'))
    rrect(ctx, 130, 1060, 110, 62, 10, hexc('#c0392b')); rect(ctx, 118, 1060, 134, 10, hexc('#a52a1f'))
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1; circle(ctx, 165 + k * 22 + 10 * math.sin(ph * 6 + k), 1040 - ph * 120, 8 + ph * 14, hexc('#ffffff'), 0.4 * (1 - ph))
    # table + bowl
    rect(ctx, 560, 1232, 340, 16, hexc('#9a5a32')); rect(ctx, 580, 1248, 14, FLOOR - 1248, hexc('#7a4626')); rect(ctx, 866, 1248, 14, FLOOR - 1248, hexc('#7a4626'))
    ctx.new_path(); ctx.arc(650, 1212, 34, 0, math.pi); ctx.close_path(); setc(ctx, hexc('#ffffff')); ctx.fill()
    rect(ctx, 612, 1210, 76, 6, hexc('#f4d28a'))
    # stool
    rect(ctx, 690, 1268, 90, 12, hexc('#7a4626')); rect(ctx, 700, 1280, 10, FLOOR - 1280, hexc('#5a3218')); rect(ctx, 760, 1280, 10, FLOOR - 1280, hexc('#5a3218'))
    # boy on stool, facing mom (left)
    bx = 735
    kd = fig(bx, FLOOR, 36, -1, dict(SIT, lean=-0.05, head=0.15), t, 1, hip=(bx, 1262), coat=hexc('#3d7cc4'), hair=('short', hexc('#5a3020')),
             mouth='o' if (t > 2.0 and int(t * 3) % 2) else 'smile', brow='up', headr=1.15)
    kd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    ksk = draw_figure(ctx, kd)
    # mom at stove turns to him, singing
    turn = sstep(0.8, 1.2, t)
    mx = kf(t, [(0, 400), (2.4, 400), (3.2, 520), (5.4, 520)])
    md = fig(mx, FLOOR, 58, 1 if turn > 0.5 else -1, dict(STAND, head=-0.08), t, 2, coat=APRON, skirt=True, skirt_len=0.3, hair=('pony', hexc('#3a2418')),
             mouth='o' if int(t * 3.2) % 2 else 'smile', brow='up')
    if 2.4 < t < 3.2: md['pose'] = walk_pose(t * 7, amp=0.5)
    if t < 0.9: md['fa_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))      # stirring
    if 3.2 < t < 4.0: md['fa_t'] = (lambda sk: (lerp(sk['sh'][0] + 0.9 * sk['u'], 690, sstep(3.2, 3.7, t)), lerp(sk['sh'][1] + 0.6 * sk['u'], 1224, sstep(3.2, 3.7, t))))
    if t > 4.0: md['fa_t'] = (lambda sk: (ksk['head'][0] + 0.1 * ksk['u'], ksk['head'][1] - 0.55 * ksk['u']))   # ruffles his hair
    msk = draw_figure(ctx, md)
    cache['mom'] = msk
    # paper bird she leaves by his bowl
    if t > 3.2:
        p = (msk['hand_f'][0], msk['hand_f'][1] - 6) if t < 3.75 else (700, 1222)
        pbird(ctx, p[0], p[1], 34, 0.2, f=-1, carry=False)
        if t > 3.75: glow(ctx, 700, 1215, 50, hexc('#fff3c4'), 0.35)
    # notes floating from her mouth to him
    if t > 0.4:
        hx, hy = msk['head']
        for k in range(6):
            ph = (t * 0.45 + k / 6) % 1
            if t - 0.4 < ph / 0.45: continue
            p = bez((hx + 30, hy - 10), (ksk['head'][0], ksk['head'][1] - 30), ph, 120)
            note(ctx, p[0], p[1] + 8 * math.sin(t * 3 + k), 9, GOLD, math.sin(math.pi * ph))
    if 1.0 < t < 5.2:
        bubbles.append(((msk['head'][0], msk['head'][1] - 30), ["Little bird, fly home..."], sstep(1.0, 1.2, t) * (1 - sstep(5.0, 5.2, t)), False))

# ------------------------------------------------------------------ B: 2026 laundromat
def machine(ctx, x, y, w, h, t, spin, i):
    rrect(ctx, x, y, w, h, 10, hexc('#e9edf2')); rect(ctx, x, y, w, 22, hexc('#c9d0da'))
    circle(ctx, x + w - 22, y + 11, 5, hexc('#5fd08a') if spin else hexc('#8a8a8a'))
    cx, cy, r = x + w / 2, y + 22 + (h - 22) / 2, min(w, h - 22) * 0.36
    circle(ctx, cx, cy, r + 8, hexc('#9aa4b2')); circle(ctx, cx, cy, r, hexc('#5a7fb0'))
    if spin:
        rnd = random.Random(i)
        cols = ['#e0607e', '#ffd27a', '#3f9a5a', '#ffffff', '#e9a23b']
        for k in range(4):
            a = t * 4.5 + k * 1.57 + i
            circle(ctx, cx + math.cos(a) * r * 0.45, cy + math.sin(a) * r * 0.45 + r * 0.15, r * 0.32, hexc(cols[(k + i) % 5]), 0.95)
    ctx.new_path(); ctx.arc(cx - r * 0.3, cy - r * 0.3, r * 0.35, 3.4, 4.6); ctx.set_line_width(5); setc(ctx, hexc('#ffffff'), 0.6); ctx.stroke()

def door(ctx, t):
    o = max(sstep(DOOR_SON - 0.1, DOOR_SON + 0.35, t) * (1 - sstep(WALK1, WALK1 + 0.5, t)) * 0.9,
            max([sstep(b0 - 0.15, b0, t) * (1 - sstep(b0 + 0.35, b0 + 0.6, t)) * 0.35 for b0, _ in BIRDS]))
    rect(ctx, 118, 990, 166, FLOOR - 990, hexc('#3a3a46'))
    rect(ctx, 130, 1002, 142, FLOOR - 1002, hexc('#ffe2a8') if o > 0.02 else hexc('#a9c6d8'))
    if o > 0.02:
        gr = cairo.LinearGradient(272, 0, 700, 0); gr.add_color_stop_rgba(0, 1, 0.88, 0.6, 0.32 * o); gr.add_color_stop_rgba(1, 1, 0.88, 0.6, 0)
        ctx.new_path(); ctx.move_to(272, 1002); ctx.line_to(700, 1150); ctx.line_to(700, FLOOR + 80); ctx.line_to(272, FLOOR); ctx.close_path(); ctx.set_source(gr); ctx.fill()
    dw = 142 * (1 - o)
    rect(ctx, 130, 1002, dw, FLOOR - 1002, hexc('#8fb3c8'))
    if dw > 40:
        rect(ctx, 140, 1012, dw - 20, 160, hexc('#d6ecf6'), 0.6)
        rrect(ctx, 130 + dw - 30, 1180, 12, 50, 5, hexc('#c0c0c0'))
    # bell above the door
    sw = 0.0
    for b0, _ in BIRDS + [(DOOR_SON, 0)]:
        if 0 < t - b0 < 1.2: sw = math.sin((t - b0) * 18) * 0.5 * (1 - (t - b0) / 1.2)
    ctx.save(); ctx.translate(290, 980); ctx.rotate(sw)
    line(ctx, [(0, 0), (0, 16)], 3, hexc('#7a6a3a'))
    ctx.new_path(); ctx.move_to(-14, 40); ctx.curve_to(-14, 12, 14, 12, 14, 40); ctx.close_path(); setc(ctx, hexc('#d9a441')); ctx.fill()
    ctx.restore()

def laundromat(ctx, t, bubbles, cache):
    vgrad(ctx, 600, FLOOR, hexc('#f4e4c4'), hexc('#ead2a8'), -600, 1700)
    rect(ctx, -600, 600, 2300, 26, hexc('#c9a878'))
    rect(ctx, -600, 1100, 2300, 10, hexc('#d9b98a'))
    for x in range(-100, 1300, 300):
        rrect(ctx, x, 640, 170, 16, 8, hexc('#ffffff'), 0.8); glow(ctx, x + 85, 650, 150, hexc('#ffffff'), 0.15)
    # sign + clock + window
    rrect(ctx, 330, 820, 190, 90, 14, hexc('#d1342f'))
    ctx.new_path(); ctx.move_to(395, 840); ctx.line_to(375, 852); ctx.line_to(383, 866); ctx.line_to(392, 862); ctx.line_to(392, 892); ctx.line_to(428, 892); ctx.line_to(428, 862); ctx.line_to(437, 866); ctx.line_to(445, 852); ctx.line_to(425, 840); ctx.close_path(); setc(ctx, hexc('#ffffff')); ctx.fill()
    for (bx, by, br) in ((470, 850, 12), (488, 878, 8), (462, 890, 6)): ctx.new_path(); ctx.arc(bx, by, br, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#ffffff')); ctx.stroke()
    wall_clock(ctx, 860, 900, clock_hours(t))
    rrect(ctx, 610, 790, 150, 130, 8, hexc('#ffffff')); vgrad(ctx, 802, 908, hexc('#9fd0f0'), hexc('#dff1ff'), 622, 748)
    rect(ctx, 682, 802, 5, 106, hexc('#ffffff'))
    # plant on the wall shelf
    rect(ctx, 900, 1010, 110, 10, hexc('#8a5a3a')); rrect(ctx, 930, 970, 44, 40, 6, hexc('#c0643a'))
    for k in range(5): line(ctx, [(952, 975), (930 + k * 12, 930 + (k % 2) * 14)], 6, hexc('#3f9a5a'))
    # dryers (top row) + washers (bottom row)
    for i, x in enumerate((300, 415, 530)):
        machine(ctx, x, 960, 110, 170, t, t > BIRDS[0][1] + 1.2, i)
        machine(ctx, x, 1145, 110, 215, t, t > BIRDS[0][1] + 1.2 or i == 2, i + 3)
    door(ctx, t)
    floor_y = FLOOR
    # bench + old man reading
    hum = t > BIRDS[1][1] + 1.1
    rect(ctx, 296, 1290, 170, 14, hexc('#8a5a3a')); rect(ctx, 306, 1304, 10, FLOOR - 1304, hexc('#5a3a22')); rect(ctx, 446, 1304, 10, FLOOR - 1304, hexc('#5a3a22'))
    om = fig(345, FLOOR, 50, 1, dict(SIT, head=0.25 if not hum else -0.1, lean=0.05), t, 4, hip=(345, 1284), coat=hexc('#7a5a3a'), hair=('short', GREY), glasses=True,
             mouth=('o' if int(t * 2.6) % 2 else 'smile') if hum else 'flat', brow='flat')
    om['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    om['ba_t'] = (lambda sk: (sk['sh'][0] + 0.7 * sk['u'], sk['sh'][1] + 0.5 * sk['u']))
    if t > HUG: om['fa_t'] = om['ba_t'] = (lambda sk: (sk['sh'][0] + 0.55 * sk['u'], sk['sh'][1] - 0.2 * sk['u']))
    osk = draw_figure(ctx, om)
    if t <= HUG:
        h = osk['hand_f']; ctx.save(); ctx.translate(h[0] + 8, h[1] - 10); ctx.rotate(-0.1)
        rect(ctx, -6, -48, 64, 60, hexc('#f4f1e6')); [rect(ctx, 2, -40 + k * 10, 46, 3, hexc('#9a9a9a')) for k in range(5)]; ctx.restore()
    # woman with a basket by the washers
    wd = fig(700, FLOOR, 52, -1, dict(STAND, head=0.1 if not hum else -0.12), t, 5, coat=hexc('#e0607e'), skirt=True, hair=('pony', hexc('#2a1a10')),
             mouth=('o' if int(t * 2.6 + 1) % 2 else 'smile') if hum else 'flat', brow='flat')
    wd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.85 * sk['u'])); wd['ba_t'] = wd['fa_t']
    if t > HUG: wd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.1 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))   # hand on heart
    wsk = draw_figure(ctx, wd)
    if t <= HUG:
        h = wsk['hand_f']; rrect(ctx, h[0] - 46, h[1] - 6, 70, 46, 8, hexc('#d9b27a')); [line(ctx, [(h[0] - 42 + k * 14, h[1]), (h[0] - 42 + k * 14, h[1] + 36)], 2, hexc('#a8844a')) for k in range(5)]
        for k, c in enumerate(('#3d7cc4', '#ffd27a', '#ffffff')): circle(ctx, h[0] - 30 + k * 18, h[1] - 8, 11, hexc(c))
    if hum:
        for sk_, s0 in ((osk, 0.0), (wsk, 0.5)):
            hx, hy = sk_['head']
            for k in range(2):
                ph = (t * 0.5 + k / 2 + s0) % 1
                note(ctx, hx + 26 * sk_['f'] + ph * 30 * sk_['f'], hy - 40 - ph * 80, 8, GOLD, math.sin(math.pi * ph) * sstep(BIRDS[1][1] + 1.1, BIRDS[1][1] + 1.6, t))
    # mom behind counter, then walks out for the hug
    son_in = t > DOOR_SON
    mxp = kf(t, [(WALK0, MOM_X), (WALK1, 545)])
    md = fig(mxp, FLOOR, 58, -1, dict(STAND, head=0.18, lean=0.04), t, 2, coat=APRON, skirt=True, skirt_len=0.3, hair=('bun', GREY), glasses=True,
             mouth='flat', brow='sad')
    if t < BIRDS[0][0] + 0.2:   # folding towels, head down
        k_ = math.sin(t * 2.2)
        md['fa_t'] = (lambda sk: (sk['sh'][0] - (0.7 + 0.2 * k_) * sk['u'], CTOP - 10))
        md['ba_t'] = (lambda sk: (sk['sh'][0] - (0.35 - 0.2 * k_) * sk['u'], CTOP - 8))
    else:
        md['pose'] = dict(STAND, head=-0.12, lean=0.0); md['brow'] = 'up'
        md['mouth'] = 'o' if t < BIRDS[0][1] + 0.8 else ('o' if int(t * 2.8) % 2 and t > BIRDS[2][1] else 'smile')
        md['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], CTOP - 8)); md['ba_t'] = (lambda sk: (sk['sh'][0] - 0.25 * sk['u'], CTOP - 6))
        if BIRDS[3][0] + 0.6 < t < DOOR_SON + 0.3:
            md['fa_t'] = (lambda sk: (MOM_X - 80, 1216))   # holds out her hand for the last bird
        if DOOR_SON + 0.3 <= t < WALK0:
            md['mouth'] = 'o'; md['fa_t'] = (lambda sk: (sk['head'][0] - 0.35 * sk['u'], sk['head'][1] + 0.4 * sk['u']))   # hand to mouth
        if WALK0 <= t < WALK1: md['pose'] = walk_pose(t * 6, amp=0.55); md['mouth'] = 'smile'
        if t >= WALK1:
            md['pose'] = dict(STAND, head=-0.2, lean=0.1); md['mouth'] = 'smile'; md['eyes_closed'] = t > HUG + 0.4
            md['fa_t'] = (lambda sk: (sk['sh'][0] - 1.15 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
            md['ba_t'] = (lambda sk: (sk['sh'][0] - 0.9 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
    if t > DOOR_SON + 0.6 and t < WALK0 + 2.0: md['brow'] = 'sad'
    msk = draw_figure(ctx, md)
    cache['mom'] = msk
    if DOOR_SON + 0.7 < t < 24.6: tear_drops(ctx, msk, t - DOOR_SON - 0.7, rate=1.3)
    # counter (in front of mom while she is behind it)
    rect(ctx, 712, CTOP, 300, 14, hexc('#7a5a3a')); rect(ctx, 720, CTOP + 14, 284, FLOOR - CTOP - 14, hexc('#5a8a8a'))
    for k in range(3): rect(ctx, 738 + k * 90, CTOP + 40, 60, 60, hexc('#4a7676'))
    # towels + photo frame
    for k, c in enumerate(('#f4f1e6', '#9fd3ff', '#f4f1e6', '#e9a23b')): rrect(ctx, 870, CTOP - 18 - k * 16, 74, 16, 5, hexc(c))
    rect(ctx, 952, CTOP - 66, 44, 58, hexc('#c9a24a')); rect(ctx, 958, CTOP - 60, 32, 46, hexc('#bfe4ff'))
    circle(ctx, 974, CTOP - 44, 8, HEAD); line(ctx, [(974, CTOP - 36), (974, CTOP - 20)], 5, BODY)
    # birds
    for i in range(4):
        bp = bird_pos(i, t)
        if not bp: continue
        (x, y), fl, a, landed = bp
        if i == 3 and landed: x, y = msk['hand_f'][0], msk['hand_f'][1] - 22
        if i == 3 and t > WALK0: continue
        carry = not landed or t < BIRDS[i][1] + 0.25
        pbird(ctx, x, y, 40 if landed else 50, fl, f=1, a=a, carry=carry and i < 3, rot=0.0 if landed else -0.12)
        if i == 3 and not landed: glow(ctx, x, y + 20, 40, GOLD, 0.5)
        if landed and i < 3:
            q = (t - BIRDS[i][1] - 0.25) / 0.9
            if 0 <= q < 1:   # its note flies to the part of the room it colours
                (rx, ry), _ = REGION[i]
                p = bez((x, y + 24), (rx, ry), eio(q), 140)
                glow(ctx, p[0], p[1], 46, GOLD, 0.6); note(ctx, p[0], p[1], 12, GOLD)
            if 1 <= q < 1.8: burst(ctx, REGION[i][0][0], REGION[i][0][1], (q - 1) / 0.8, sc=2.2)
    # son in the doorway, singing
    if son_in:
        sx = kf(t, [(DOOR_SON, 200), (WALK0, 200), (WALK1 - 0.1, 465)])
        a = sstep(DOOR_SON, DOOR_SON + 0.3, t)
        sd = fig(sx, FLOOR, 64, 1, dict(STAND, head=-0.05), t, 7, coat=SONC, skirt=False, hair=('short', hexc('#3a2418')),
                 mouth='o' if (int(t * 3) % 2 and t < WALK0) else 'smile', brow='up', alpha=a)
        if WALK0 <= t < WALK1 - 0.1: sd['pose'] = walk_pose(t * 6.5, amp=0.7)
        if t < WALK0: sd['ba_t'] = (lambda sk: (sk['sh'][0] - 0.3 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))
        if t >= WALK1:
            sd['pose'] = dict(STAND, head=0.15, lean=0.12); sd['eyes_closed'] = t > HUG + 0.6
            sd['fa_t'] = (lambda sk: (msk['sh'][0] - 0.15 * sk['u'], msk['sh'][1] + 0.3 * sk['u']))
            sd['ba_t'] = (lambda sk: (msk['head'][0] - 0.1 * sk['u'], msk['head'][1] + 0.4 * sk['u']))
        def scarf(ctx_, sk):
            sh = sk['sh']; line(ctx_, [(sh[0] - 0.2 * sk['u'], sh[1] + 0.05 * sk['u']), (sh[0] + 0.25 * sk['u'], sh[1] + 0.05 * sk['u'])], 0.22 * sk['u'], SCARF, a)
            line(ctx_, [(sh[0] - 0.12 * sk['f'] * sk['u'], sh[1] + 0.1 * sk['u']), (sh[0] - 0.2 * sk['f'] * sk['u'], sh[1] + 0.7 * sk['u'])], 0.16 * sk['u'], SCARF, a)
        sd['front_extra'] = scarf
        ssk = draw_figure(ctx, sd)
        cache['son_sh'] = ssk['sh']
        if t < WALK0:   # travel bag
            h = ssk['hand_b']; rrect(ctx, h[0] - 34, h[1], 68, 50, 10, hexc('#5a3a22'), a)
        else:
            rrect(ctx, 170, FLOOR - 50, 68, 50, 10, hexc('#5a3a22'))
        if t > DOOR_SON + 0.2:
            hx, hy = ssk['head']
            for k in range(5):
                ph = (t * 0.5 + k / 5) % 1
                p = bez((hx + 30, hy - 20), (msk['head'][0], msk['head'][1] - 40), ph, 160)
                note(ctx, p[0], p[1], 10, GOLD, math.sin(math.pi * ph) * a * (1 - sstep(HUG + 1.5, HUG + 2.5, t)))
        if DOOR_SON + 0.3 < t < WALK0:
            bubbles.append(((hx, hy - 30), ["Little bird, fly home..."], sstep(DOOR_SON + 0.3, DOOR_SON + 0.5, t) * (1 - sstep(WALK0 - 0.2, WALK0, t)), False))
    if BIRDS[0][1] + 1.0 < t < BIRDS[0][1] + 2.6:
        bubbles.append(((msk['head'][0], msk['head'][1] - 30), ["That's... my song."], sstep(BIRDS[0][1] + 1.0, BIRDS[0][1] + 1.2, t) * (1 - sstep(BIRDS[0][1] + 2.4, BIRDS[0][1] + 2.6, t)), True))
    if t > HUG + 0.3:
        for k in range(6):
            ph = ((t - HUG) * 0.35 + k / 6) % 1
            heart(ctx, 570 + 60 * math.sin(k * 2.1 + ph * 3), 1080 - ph * 260, 14, hexc('#ff6b8b'), math.sin(math.pi * ph) * 0.9 * sstep(HUG + 0.3, HUG + 1.0, t))

def colour_mask(ctx, t, M, z):
    """grey world (desaturated + dim) except where the notes have coloured it"""
    if t < B_START: return
    full = sstep(DOOR_SON - 0.1, DOOR_SON + 1.0, t)
    if full >= 1: return
    s_ = 0.5
    mask = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(FW * s_), int(FH * s_))
    mc = cairo.Context(mask); mc.set_source_rgba(0, 0, 0, 1.0 - full); mc.paint()
    mc.set_operator(cairo.OPERATOR_DEST_OUT)
    for i, ((wx, wy), R) in enumerate(REGION):
        q = sstep(BIRDS[i][1] + 1.15, BIRDS[i][1] + 2.0, t)
        if q <= 0: continue
        X, Y = M(wx, wy); r = R * z * s_ * (0.3 + 0.7 * eout(q))
        gr = cairo.RadialGradient(X * s_, Y * s_, 0, X * s_, Y * s_, r)
        gr.add_color_stop_rgba(0, 0, 0, 0, 1); gr.add_color_stop_rgba(0.6, 0, 0, 0, 0.85); gr.add_color_stop_rgba(1, 0, 0, 0, 0)
        mc.set_source(gr); mc.paint_with_alpha(q)
    # the birds themselves and their notes are always in colour
    for i in range(4):
        bp = bird_pos(i, t)
        if bp:
            X, Y = M(*bp[0]); gr = cairo.RadialGradient(X * s_, Y * s_, 0, X * s_, Y * s_, 60 * z * s_)
            gr.add_color_stop_rgba(0, 0, 0, 0, 1); gr.add_color_stop_rgba(1, 0, 0, 0, 0); mc.set_source(gr); mc.paint()
    pat = cairo.SurfacePattern(mask); m = cairo.Matrix(); m.scale(s_, s_); pat.set_matrix(m); pat.set_filter(cairo.FILTER_BILINEAR)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.92); ctx.mask(pat); ctx.restore()
    ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.set_source_rgba(0.72, 0.74, 0.8, 1.0); ctx.mask(pat); ctx.restore()

CAM_A = [(0, 1.5, 500, 1080), (5.4, 1.6, 540, 1095)]
CAM_B = [(B_START, 1.3, 620, 1022), (9.2, 1.36, 660, 1040), (9.6, 1.3, 570, 1022), (19.4, 1.3, 570, 1022), (20.4, 1.36, 480, 1040),
         (21.2, 1.36, 480, 1040), (23.0, 1.5, 520, 1110), (30, 1.55, 520, 1120)]

def cam(CAM, t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def floor_tiles(ctx):
    for r in range(14):
        for c in range(-6, 22):
            rect(ctx, c * 80, FLOOR + r * 80, 80, 80, hexc('#e8e4da') if (r + c) % 2 else hexc('#3a4a5a'))

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    bubbles = []
    z, cx, cy = cam(CAM_A if t < B_START else CAM_B, t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
    ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
    if t < B_START:
        rect(ctx, -600, FLOOR, 2300, 1200, hexc('#a8683a'))
        for k in range(-6, 22): rect(ctx, k * 90, FLOOR, 3, 1200, hexc('#8a5228'), 0.6)
        kitchen(ctx, t, bubbles, cache)
        warmglow(ctx, 600, 1150, 700, 0.10)
    else:
        floor_tiles(ctx)
        laundromat(ctx, t, bubbles, cache)
        warmglow(ctx, 560, 1150, 700, 0.12 * sstep(DOOR_SON, DOOR_SON + 1.0, t))
    ctx.restore()
    colour_mask(ctx, t, M, z)
    for (tip, lines, a, th) in bubbles:
        if a > 0:
            X, Y = M(*tip); bubble(ctx, X, Y - 40 * z, lines, a, fs=42, thought=th)
    d_ = abs(t - B_START)
    if d_ < 0.3:
        ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, 0.85 * (1 - d_ / 0.3)); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 640); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.92); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.75); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 640); ctx.set_source(gr); ctx.fill()
    # time labels
    if t < B_START: label(ctx, "1996", FW / 2, 560, 46, '#ffe9b0', 1 - sstep(B_START - 0.3, B_START, t))
    elif t < BIRDS[0][0]: label(ctx, "2026", FW / 2, 560, 46, '#cfe0ff', sstep(B_START, B_START + 0.3, t) * (1 - sstep(BIRDS[0][0] - 0.3, BIRDS[0][0], t)))
    else:
        marks = [(BIRDS[0][0], "9 AM"), (JUMPS[0][1], "11 AM"), (JUMPS[1][1], "2 PM"), (JUMPS[2][1], "5 PM"), (DOOR_SON + 1.5, None)]
        for (a0, s), (a1, _) in zip(marks, marks[1:]):
            if s and a0 <= t < a1 + 0.3:
                label(ctx, s, FW / 2, 560, 46, '#ffe9b0', sstep(a0, a0 + 0.25, t) * (1 - sstep(a1 - 0.25, a1, t)))
    # captions (top band only)
    captions(ctx, t, "SHE SANG TO HIM EVERY MORNING.", "THE SAME LITTLE SONG.", 0.2, 1.3, 4.9)
    captions(ctx, t, "30 YEARS LATER...", "NOBODY SANG ANYMORE.", B_START + 0.3, B_START + 1.3, 9.2, col2='#9fd3ff')
    captions(ctx, t, "THEN A PAPER BIRD", "FLEW IN THE DOOR.", 9.7, 10.4, 13.0)
    captions(ctx, t, "EVERY FEW HOURS, ANOTHER.", "EACH ONE CARRIED HER SONG.", 13.7, 14.6, 17.4)
    captions(ctx, t, "THE LAST ONE", "BROUGHT HIM HOME.", 18.0, DOOR_SON + 0.1, 20.9)
    captions(ctx, t, "HE SANG IT BACK.", "EVERY SINGLE WORD.", 21.2, 21.9, THESIS_T - 0.5)
    if t > THESIS_T:
        k_ = sstep(THESIS_T, THESIS_T + 0.8, t)
        gr = cairo.LinearGradient(0, 0, 0, 820); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.6 * k_); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.7 * k_); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
        ctx.new_path(); ctx.rectangle(0, 0, FW, 820); ctx.set_source(gr); ctx.fill()
        thesis(ctx, t, THESIS_T, "SHE SANG TO YOU FIRST.", "NOW SING IT", "BACK TO HER.", "Call the one who sang you to sleep.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
