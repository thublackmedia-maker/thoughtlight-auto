from kit import *

# THE CARDBOARD CASTLE – a little girl draws the same castle every day; her two big brothers have $3.40
# and a toy flyer that says $129. So they save delivery boxes, and for six nights after she falls asleep
# they cut, tape and crayon a castle in the living room. Her birthday morning she walks out of her room
# into it. 2046: the grown-up her keeps the cardboard door framed on her wall – and her own little girl
# is already dragging a box over.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'cb', 15.0)

FL = 1400             # floor line (feet)
WALLB = 1385          # where wall meets floor
CX = 470              # castle centre
EXIT = 4.4            # sister leaves for bed
IDEA = 5.3
NIGHTS = [(6.4, '6 NIGHTS TO HER BIRTHDAY'), (8.8, '4 NIGHTS LEFT'), (11.2, '2 NIGHTS LEFT'), (13.6, 'LAST NIGHT. 3 AM.')]
NSEG = 2.4
MORN = 16.0
DOOR_M = 16.5         # her door opens
SEE = 17.3            # she sees it
RUN = 19.0            # runs into it
INSIDE = 19.8
WAKE = 20.2
HUG = 21.6
JUMP = 23.3           # 2046
THESIS = 25.6

SISC = hexc('#e85d8a'); SIS_H = hexc('#5a3418')
BIGC = hexc('#2e6fb5'); LITC = hexc('#e9a23b'); BRO_H = hexc('#3a2418')
CARD = hexc('#c8955a'); CARD_D = hexc('#a87542'); CARD_L = hexc('#dcae74')
PINK = hexc('#ff7fb0'); PURP = hexc('#9b6cd8')

SIT = dict(lean=0.0, head=0.0, bl=(1.5, 1.5), fl=(1.6, 1.6), ba=(-0.12, 0.2), fa=(0.12, 0.25))
FLOORSIT = dict(lean=-0.12, head=0.35, bl=(1.45, 0.05), fl=(1.5, 0.1), ba=(-0.12, 0.2), fa=(0.12, 0.25))
KNEEL = dict(lean=0.15, head=0.15, bl=(-0.05, 1.55), fl=(1.35, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def fig(x, ground, u, f, coat, hair, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d
def sis(x, f, ground=FL, **kw): return fig(x, ground, 42, f, SISC, ('pony', SIS_H), skirt=True, skirt_len=0.15, headr=1.15, **kw)
def big(x, f, **kw): return fig(x, FL, 56, f, BIGC, ('short', BRO_H), headr=1.05, **kw)
def lit(x, f, **kw): return fig(x, FL, 48, f, LITC, ('short', hexc('#5a3418')), headr=1.1, **kw)

def build(t):
    """castle progress 0..4"""
    if t < NIGHTS[0][0]: return 0.0
    for i, (t0, _) in enumerate(NIGHTS):
        if t < t0 + NSEG: return i + clamp((t - t0 - 0.2) / (NSEG - 0.6))
    return 4.0

def night(t):
    for i, (t0, _) in enumerate(NIGHTS):
        if t0 <= t < t0 + NSEG: return i, t - t0
    return None, 0

# ------------------------------------------------------------------ props
def tape(ctx, x, y, w, h, rot=0.3, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); rect(ctx, -w / 2, -h / 2, w, h, hexc('#efe4c4'), 0.8 * a); ctx.restore()

def mini_castle(ctx, x, y, s, a=1.0):
    """crayon castle drawing (on paper)"""
    c = PINK
    rect(ctx, x - 0.5 * s, y - 0.5 * s, s, 0.5 * s, c, a)
    rect(ctx, x - 0.7 * s, y - 0.75 * s, 0.25 * s, 0.75 * s, c, a); rect(ctx, x + 0.45 * s, y - 0.75 * s, 0.25 * s, 0.75 * s, c, a)
    for sx in (-0.575, 0.575):
        ctx.new_path(); ctx.move_to(x + (sx - 0.16) * s, y - 0.75 * s); ctx.line_to(x + sx * s, y - 1.05 * s); ctx.line_to(x + (sx + 0.16) * s, y - 0.75 * s); ctx.close_path(); setc(ctx, PURP, a); ctx.fill()
    rrect(ctx, x - 0.12 * s, y - 0.3 * s, 0.24 * s, 0.3 * s, 0.1 * s, hexc('#6a3a2a'), a)
    star(ctx, x + 0.3 * s, y - 0.95 * s, 0.1 * s, hexc('#ffd27a'), a)

def paper(ctx, x, y, w, h, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rect(ctx, -w / 2, -h / 2, w, h, hexc('#fbf7ee'), a)
    mini_castle(ctx, 0, h * 0.36, w * 0.52, a)
    tape(ctx, 0, -h / 2, w * 0.35, 8, 0.0, a)
    ctx.restore()

def flyer(ctx, x, y, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12)
    rect(ctx, -44, -58, 88, 112, hexc('#ffffff'), a)
    rect(ctx, -44, -58, 88, 22, hexc('#d1342f'), a)
    text_center(ctx, "TOYS", 0, -41, 15, (1, 1, 1, 1), a, shadow=False)
    mini_castle(ctx, 0, 18, 42, a)
    text_center(ctx, "$129", 0, 48, 22, hexc('#d1342f'), a, shadow=False)
    ctx.restore()

def coins(ctx, x, y, a=1.0):
    for k, (dx, dy) in enumerate([(-8, 2), (6, 0), (0, -7), (12, -8)]):
        circle(ctx, x + dx, y + dy, 8, hexc('#e0b040'), a); circle(ctx, x + dx, y + dy, 5, hexc('#f5d670'), a)

def scissors(ctx, x, y, ph, a=1.0):
    o = 0.25 + 0.2 * math.sin(ph)
    for s in (-1, 1):
        ang = s * o
        line(ctx, [(x, y), (x + 38 * math.cos(ang), y + 38 * math.sin(ang))], 4, hexc('#c9ccd3'), a)
        ctx.new_path(); ctx.arc(x - 12 * math.cos(-ang), y - 12 * math.sin(-ang) + s * 4, 7, 0, 6.3); ctx.set_line_width(4); setc(ctx, hexc('#d1342f'), a); ctx.stroke()

def taperoll(ctx, x, y, a=1.0):
    ctx.new_path(); ctx.arc(x, y, 14, 0, 6.3); ctx.set_line_width(9); setc(ctx, hexc('#efe4c4'), a); ctx.stroke()

def crayon(ctx, x, y, col, rot=0.6, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rect(ctx, -4, -26, 8, 26, col, a); ctx.new_path(); ctx.move_to(-4, -26); ctx.line_to(0, -36); ctx.line_to(4, -26); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    rect(ctx, -4, -18, 8, 8, hexc('#ffffff'), 0.5 * a)
    ctx.restore()

def box(ctx, x, gy, w, h, col=None, a=1.0, flap=0.0):
    col = col or CARD
    rect(ctx, x - w / 2, gy - h, w, h, col, a)
    rect(ctx, x - w / 2, gy - h, w, 6, CARD_D, a)
    rect(ctx, x - 6, gy - h, 12, h * 0.5, hexc('#efe4c4'), 0.7 * a)
    # arrows print
    line(ctx, [(x + w * 0.22, gy - h * 0.3), (x + w * 0.22, gy - h * 0.6)], 3, hexc('#7a5530'), 0.7 * a)
    line(ctx, [(x + w * 0.22 - 7, gy - h * 0.52), (x + w * 0.22, gy - h * 0.6), (x + w * 0.22 + 7, gy - h * 0.52)], 3, hexc('#7a5530'), 0.7 * a)
    if flap > 0:
        for s in (-1, 1):
            ctx.new_path(); ctx.move_to(x + s * w / 2, gy - h); ctx.line_to(x + s * (w / 2 + 30 * flap), gy - h - 26 * flap); ctx.line_to(x + s * (w / 2 - 20), gy - h - 30 * flap); ctx.line_to(x + s * (w / 2 - 40), gy - h); ctx.close_path(); setc(ctx, CARD_L, a); ctx.fill()

# ------------------------------------------------------------------ the castle
def castle(ctx, t, B, cx=CX, gy=FL + 10, behind=None, glowk=0.0):
    if B <= 0.001: return
    p1 = clamp(B); p2 = clamp(B - 1); p3 = clamp(B - 2); p4 = clamp(B - 3)
    MW, MH = 270, 210 * (0.35 + 0.65 * eout(p1))
    TW, TH = 82, MH + 95 * eout(p2)
    # interior (dark) visible through the door + windows
    rect(ctx, cx - MW / 2, gy - MH, MW, MH, hexc('#3a2414'))
    if behind: behind(ctx)
    door_w, door_h = 104 * eout(p2), 140 * eout(p2)
    ctx.save()
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    ctx.new_path()
    ctx.rectangle(cx - MW / 2, gy - MH, MW, MH)
    for sx in (-1, 1):
        ctx.rectangle(cx + sx * (MW / 2 + TW / 2) - TW / 2, gy - TH, TW, TH)
    def arch(x, y, w, h):
        if w < 2 or h < 2: return
        r = w / 2; ctx.move_to(x - r, y); ctx.line_to(x - r, y - h + r); ctx.arc(x, y - h + r, r, math.pi, 2 * math.pi); ctx.line_to(x + r, y); ctx.close_path()
    arch(cx, gy, door_w, door_h)
    ww, wh = 34 * eout(p2), 48 * eout(p2)
    for sx in (-1, 1):
        arch(cx + sx * (MW / 2 + TW / 2), gy - TH + 92, ww, wh)
        arch(cx + sx * 88, gy - MH + 82, ww * 0.9, wh * 0.8)
    setc(ctx, CARD); ctx.fill()
    ctx.restore()
    # tower interiors (window holes show dark)
    # cardboard texture: corrugation lines + tape
    for sx in (-1, 1):
        tx = cx + sx * (MW / 2 + TW / 2)
        line(ctx, [(tx - TW / 2, gy - TH), (tx - TW / 2, gy)], 3, CARD_D)
        line(ctx, [(tx + TW / 2, gy - TH), (tx + TW / 2, gy)], 3, CARD_D)
        tape(ctx, cx + sx * MW / 2, gy - MH * 0.6, 40, 12, 1.3)
    line(ctx, [(cx - MW / 2, gy - MH), (cx + MW / 2, gy - MH)], 4, CARD_D)
    # bricks crayoned in (stage 3)
    if p3 > 0:
        rnd = random.Random(9); bricks = []
        for row in range(7):
            y = gy - 20 - row * 28
            for k in range(-5, 6):
                x = cx + k * 50 + (25 if row % 2 else 0)
                bricks.append((x, y))
        for row in range(10):
            y = gy - 20 - row * 28
            for sx in (-1, 1): bricks.append((cx + sx * (MW / 2 + TW / 2) + (0 if row % 2 else 14) - 7, y))
        n = int(len(bricks) * p3)
        rnd.shuffle(bricks)
        ctx.save(); ctx.new_path()
        ctx.rectangle(cx - MW / 2, gy - MH, MW, MH)
        for sx in (-1, 1): ctx.rectangle(cx + sx * (MW / 2 + TW / 2) - TW / 2, gy - TH, TW, TH)
        ctx.clip()
        for i, (x, y) in enumerate(bricks[:n]):
            if abs(x - cx) < door_w / 2 + 22 and y > gy - door_h - 16: continue
            col = PINK if i % 3 else PURP
            ctx.new_path(); ctx.rectangle(x - 20, y - 11, 40, 20); ctx.set_line_width(3.5); setc(ctx, col, 0.8); ctx.stroke()
        ctx.restore()
    # stage 4: crenellations, cone roofs, flags, sign
    if p4 > 0:
        q = eout(p4)
        for k in range(5):
            x = cx - MW / 2 + 14 + k * 61
            rect(ctx, x, gy - MH - 26 * q, 30, 26 * q + 2, CARD)
        for sx in (-1, 1):
            tx = cx + sx * (MW / 2 + TW / 2)
            ctx.new_path(); ctx.move_to(tx - TW / 2 - 10, gy - TH); ctx.line_to(tx, gy - TH - 110 * q); ctx.line_to(tx + TW / 2 + 10, gy - TH); ctx.close_path(); setc(ctx, PINK); ctx.fill()
            ctx.new_path(); ctx.move_to(tx - TW / 2 - 10, gy - TH); ctx.line_to(tx, gy - TH - 110 * q); ctx.line_to(tx - 6, gy - TH); ctx.close_path(); setc(ctx, hexc('#e0609a')); ctx.fill()
            if q > 0.7:
                top = gy - TH - 110 * q
                line(ctx, [(tx, top), (tx, top - 46)], 3, hexc('#5a3e28'))
                wv = 4 * math.sin(t * 5 + sx)
                ctx.new_path(); ctx.move_to(tx, top - 46); ctx.line_to(tx + 34, top - 38 + wv); ctx.line_to(tx, top - 28); ctx.close_path(); setc(ctx, hexc('#ffd27a') if sx < 0 else PURP); ctx.fill()
        label(ctx, "MAY'S CASTLE", cx, gy - door_h - 14, 26, '#ffffff', q, bg='#9b6cd8')
        star(ctx, cx + 100, gy - MH + 30, 14, hexc('#ffd27a'), q)
    if glowk > 0:
        for k in range(12):
            ph = (t * 0.5 + k / 12) % 1
            a = math.sin(math.pi * ph) * glowk
            star(ctx, cx - 220 + (k * 137) % 440, gy - 60 - ph * 380, 9, hexc('#fff3c4'), a)

# ------------------------------------------------------------------ room
def room(ctx, t, morning):
    wall0, wall1 = (hexc('#3a3f63'), hexc('#4b5078')) if not morning else (hexc('#e7d6c0'), hexc('#f2e6d3'))
    vgrad(ctx, -600, WALLB, wall0, wall1, -600, 1700)
    # wallpaper dots
    for i in range(14):
        for j in range(10):
            circle(ctx, -40 + i * 90 + (45 if j % 2 else 0), 680 + j * 75, 4, hexc('#ffffff'), 0.06 if not morning else 0.18)
    rect(ctx, -600, WALLB - 22, 2300, 22, hexc('#d8c9b0') if morning else hexc('#2a2d46'))
    # floor
    vgrad(ctx, WALLB, 2400, hexc('#8a5a36') if morning else hexc('#3a2a22'), hexc('#6a4026') if morning else hexc('#22180f'), -600, 1700)
    for i in range(16): line(ctx, [(-600 + i * 140, WALLB), (-900 + i * 190, 2400)], 2, hexc('#000000'), 0.12)
    ctx.new_path(); ctx.save(); ctx.translate(CX, FL + 40); ctx.scale(400, 62); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    setc(ctx, hexc('#b34a5a') if morning else hexc('#5a2a36')); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(CX, FL + 40); ctx.scale(360, 50); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_line_width(0.06); setc(ctx, hexc('#ffd27a'), 0.5); ctx.stroke()
    # window over the couch
    wx, wy, ww, wh = 790, 790, 220, 260
    sky0, sky1 = (hexc('#0b1430'), hexc('#1c2b5a')) if not morning else (hexc('#9fd3ff'), hexc('#fff0c8'))
    vgrad(ctx, wy, wy + wh, sky0, sky1, wx, wx + ww)
    if not morning:
        circle(ctx, wx + 160, wy + 60, 26, hexc('#fff3c4'), 0.9); circle(ctx, wx + 172, wy + 52, 24, sky0, 1.0)
        rnd = random.Random(3)
        for k in range(14):
            x = wx + rnd.uniform(10, ww - 10); y = wy + ((rnd.uniform(0, wh) + t * 40) % wh)
            circle(ctx, x, y, 3, hexc('#ffffff'), 0.7)
    else:
        circle(ctx, wx + 60, wy + 70, 40, hexc('#fff6d6'), 0.95)
    for k in (0, 1):
        rect(ctx, wx + ww / 2 - 5, wy, 10, wh, hexc('#f4ead2')); rect(ctx, wx, wy + wh / 2 - 5, ww, 10, hexc('#f4ead2'))
    ctx.new_path(); ctx.rectangle(wx - 8, wy - 8, ww + 16, wh + 16); ctx.set_line_width(12); setc(ctx, hexc('#f4ead2')); ctx.stroke()
    # her drawings taped on the wall – the same castle every day
    for k in range(5):
        paper(ctx, 250 + k * 80, 900 + (k % 2) * 34, 72, 58, (-0.08 + 0.05 * k) * (1 if k % 2 else -1))
    # her door (left)
    dx0, dy0, dw, dh = 40, WALLB - 350, 150, 350
    o = sstep(DOOR_M, DOOR_M + 0.4, t) * (1 - sstep(JUMP - 0.1, JUMP, t)) if morning else (sstep(EXIT - 0.2, EXIT + 0.1, t) * (1 - sstep(EXIT + 0.7, EXIT + 1.0, t)))
    rect(ctx, dx0 - 10, dy0 - 10, dw + 20, dh + 10, hexc('#f4ead2') if morning else hexc('#5a5f80'))
    rect(ctx, dx0, dy0, dw, dh, hexc('#ffe9c4') if morning else hexc('#14162a'))
    pw = dw * (1 - 0.8 * o)
    rect(ctx, dx0, dy0, pw, dh, hexc('#c98f5a') if morning else hexc('#6a4a3a'))
    if pw > 60:
        circle(ctx, dx0 + pw - 18, dy0 + dh * 0.55, 7, hexc('#d9a441'))
        rrect(ctx, dx0 + pw / 2 - 52, dy0 + 70, 104, 46, 8, hexc('#fbf7ee'))
        text_center(ctx, "MAY", dx0 + pw / 2, dy0 + 104, 26, PINK, 1.0, shadow=False)
        heart(ctx, dx0 + pw / 2 + 40, dy0 + 84, 9, PINK)
    # couch
    rrect(ctx, 700, 1150, 360, 140, 30, hexc('#4a5a92') if morning else hexc('#2a3358'))
    rrect(ctx, 680, 1260, 400, 120, 26, hexc('#5a6aa8') if morning else hexc('#323c66'))
    rrect(ctx, 670, 1210, 60, 170, 24, hexc('#4a5a92') if morning else hexc('#2a3358'))
    rrect(ctx, 1030, 1210, 60, 170, 24, hexc('#4a5a92') if morning else hexc('#2a3358'))
    rect(ctx, 700, 1378, 14, 24, hexc('#2a1a10')); rect(ctx, 1046, 1378, 14, 24, hexc('#2a1a10'))
    # floor lamp by the couch
    line(ctx, [(1120, 1000), (1120, WALLB + 4)], 6, hexc('#2a2a2a'))
    ctx.new_path(); ctx.move_to(1080, 1000); ctx.line_to(1160, 1000); ctx.line_to(1144, 950); ctx.line_to(1096, 950); ctx.close_path(); setc(ctx, hexc('#f6e2b0')); ctx.fill()

def box_pile(ctx, t, B):
    n = 4 - int(min(4, B + 0.4))
    specs = [(250, 0, 150, 110), (240, 110, 120, 90), (262, 200, 100, 80), (250, 280, 80, 60)]
    for i, (x, dy, w, h) in enumerate(specs[:n]):
        box(ctx, x, WALLB + 6 - dy, w, h)

# ------------------------------------------------------------------ camera
CAM = [(0, 1.38, 660, 1170), (4.2, 1.42, 650, 1172), (6.3, 1.38, 600, 1170), (6.5, 1.4, 475, 1175), (15.9, 1.48, 475, 1180),
       (16.0, 1.15, 540, 1140), (16.8, 1.15, 540, 1140), (17.6, 1.45, 330, 1175), (18.9, 1.47, 330, 1175), (19.6, 1.35, 470, 1175),
       (21.3, 1.3, 560, 1170), (22.2, 1.4, 720, 1180), (23.3, 1.4, 720, 1180)]
def cam(t):
    if t <= CAM[0][0]: return CAM[0][1:]
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

# ------------------------------------------------------------------ characters
def hook_chars(ctx, t, bubbles):
    # brothers on the couch with the flyer and coins
    bd = big(820, -1, pose=dict(SIT, head=0.1), hip=(820, 1285), mouth='flat', brow='sad')
    ld = lit(930, -1, pose=dict(SIT, head=0.15), hip=(940, 1290), mouth='flat', brow='sad')
    bd['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
    ld['fa_t'] = (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 0.55 * sk['u']))
    if t > IDEA - 0.4:   # they look at the box pile
        bd['brow'] = 'up'; ld['brow'] = 'up'; bd['pose']['head'] = -0.05
        if t > IDEA: bd['mouth'] = 'smile'; ld['mouth'] = 'o'
    bsk = draw_figure(ctx, alive(bd, t, 1)); lsk = draw_figure(ctx, alive(ld, t, 2))
    if t < IDEA + 0.3:
        h = bsk['hand_f']; flyer(ctx, h[0] - 30, h[1] + 4)
        h = lsk['hand_f']; coins(ctx, h[0], h[1] - 10)
    if 2.6 < t < 4.4:
        bubbles.append((lsk['head'], ["We have $3.40..."], sstep(2.6, 2.8, t) * (1 - sstep(4.2, 4.4, t)), False, 36))
    if t > IDEA:
        q = t - IDEA; burst(ctx, bsk['head'][0] - 10, bsk['head'][1] - 70, q / 0.8, 1.4)
        if q > 0.2:
            circle(ctx, bsk['head'][0] - 10, bsk['head'][1] - 70, 16, hexc('#ffd27a'), min(1, q * 3) * (1 - sstep(6.0, 6.3, t)))
            glow(ctx, bsk['head'][0] - 10, bsk['head'][1] - 70, 50, hexc('#ffd27a'), 0.5 * (1 - sstep(6.0, 6.3, t)))
    # the sister colours on the rug, then goes to bed
    if t < EXIT + 0.9:
        if t < EXIT:
            sd = sis(400, 1, pose=dict(KNEEL, head=0.35), mouth='smile', brow='up')
            ph = math.sin(t * 9)
            sd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'] + 6 * ph, FL - 14))
            ssk = draw_figure(ctx, alive(sd, t, 3))
            paper(ctx, ssk['hip'][0] + 62, FL - 2, 84, 60, 0.0)
            h = ssk['hand_f']; crayon(ctx, h[0], h[1] + 2, PINK, 0.5)
            if 0.9 < t < 2.5:
                bubbles.append((ssk['head'], ["One day I'll live", "in a castle!"], sstep(0.9, 1.1, t) * (1 - sstep(2.3, 2.5, t)), False, 36))
        else:
            k = t - EXIT
            x = kf(k, [(0, 400), (0.9, 150)])
            sd = sis(x, -1, pose=walk_pose(t * 10, amp=0.7), mouth='smile', alpha=1 - sstep(0.6, 0.9, k))
            draw_figure(ctx, alive(sd, t, 3))

def night_chars(ctx, t, bubbles):
    i, k = night(t)
    if i is None: return
    a = sstep(0, 0.2, k) * (1 - sstep(NSEG - 0.2, NSEG, k))
    ph = t * 10
    if i == 0:   # cutting + taping walls
        bd = big(265, 1, pose=dict(KNEEL), mouth='o' if int(t * 3) % 2 else 'smile', brow='flat', alpha=a)
        bd['fa_t'] = (lambda sk: (CX - 150 + 8 * math.sin(ph), FL - 120 + 10 * math.sin(ph * 0.5)))
        ld = lit(690, -1, mouth='smile', brow='up', alpha=a)
        ld['fa_t'] = (lambda sk: (CX + 150, FL - 140 + 8 * math.sin(ph * 0.7)))
        bsk = draw_figure(ctx, alive(bd, t, 1)); lsk = draw_figure(ctx, alive(ld, t, 2))
        scissors(ctx, bsk['hand_f'][0], bsk['hand_f'][1], ph, a); taperoll(ctx, lsk['hand_f'][0], lsk['hand_f'][1], a)
        if 0.5 < k < 1.9: bubbles.append((bsk['head'], ["Shh!"], a * sstep(0.5, 0.65, k) * (1 - sstep(1.7, 1.9, k)), False, 36))
    elif i == 1:   # ruler + towers
        bd = big(255, 1, pose=dict(STAND, lean=0.1), mouth='flat', brow='flat', alpha=a)
        bd['fa_t'] = (lambda sk: (CX - 185 - 12 * math.sin(ph * 0.4), FL - 230))
        bd['ba_t'] = (lambda sk: (CX - 190, FL - 280))
        ld = lit(700, -1, pose=dict(STAND, lean=0.08), mouth='smile', brow='up', alpha=a)
        ld['fa_t'] = (lambda sk: (CX + 182, FL - 200)); ld['ba_t'] = (lambda sk: (CX + 180, FL - 150))
        bsk = draw_figure(ctx, alive(bd, t, 1)); lsk = draw_figure(ctx, alive(ld, t, 2))
        h = bsk['hand_b']; rect(ctx, h[0] - 4, h[1] - 10, 8, 120, hexc('#f0d060'), a)
        for j in range(6): rect(ctx, h[0] - 4, h[1] - 6 + j * 20, 5, 2, hexc('#3a2a1a'), a)
        crayon(ctx, bsk['hand_f'][0], bsk['hand_f'][1], hexc('#555555'), 0.9, a)
    elif i == 2:   # colouring bricks, little one yawns
        bd = big(262, 1, pose=dict(KNEEL), mouth='smile', brow='flat', alpha=a)
        bd['fa_t'] = (lambda sk: (CX - 150 + 14 * math.sin(ph), FL - 150 + 30 * math.sin(ph * 0.3)))
        ld = lit(688, -1, pose=dict(KNEEL), mouth='o' if k > 1.2 else 'smile', brow='sad' if k > 1.2 else 'up', alpha=a)
        if k > 1.2: ld['eyes_closed'] = True
        ld['fa_t'] = (lambda sk: (CX + 150 - 14 * math.sin(ph * 1.1), FL - 100 + 20 * math.sin(ph * 0.4))) if k < 1.2 else (lambda sk: (sk['head'][0] - 0.3 * sk['u'], sk['head'][1] + 0.35 * sk['u']))
        bsk = draw_figure(ctx, alive(bd, t, 1)); lsk = draw_figure(ctx, alive(ld, t, 2))
        crayon(ctx, bsk['hand_f'][0], bsk['hand_f'][1], PINK, 0.7, a)
        if k < 1.2: crayon(ctx, lsk['hand_f'][0], lsk['hand_f'][1], PURP, -0.7, a)
    else:   # 3 AM: little one asleep in a box, big one sets the flags
        ld = lit(720, -1, pose=dict(SIT, head=0.45), hip=(720, FL - 40), mouth='flat', brow='flat', eyes_closed=True, alpha=a)
        lsk = draw_figure(ctx, alive(ld, t, 2))
        box(ctx, 720, FL + 4, 120, 80, a=a, flap=1.0)
        for j in range(3):
            ph2 = (k * 0.6 + j / 3) % 1
            text_center(ctx, "z", lsk['head'][0] + 30 + ph2 * 30, lsk['head'][1] - 30 - ph2 * 60, 26 + 10 * ph2, (1, 1, 1, 1), a * math.sin(math.pi * ph2), shadow=False)
        bd = big(262, 1, pose=dict(STAND, lean=0.05, head=-0.25), mouth='smile', brow='up', alpha=a)
        tip = clamp((k - 0.2) / 1.2)
        bd['fa_t'] = (lambda sk: (lerp(CX - 120, CX - 190, tip), lerp(FL - 300, FL - 345, tip)))
        draw_figure(ctx, alive(bd, t, 1))

def morning_chars(ctx, t, bubbles, behind_list):
    # brothers asleep against the couch, tape stuck on them
    woke = t > WAKE
    for (x, mk, u0, seed) in ((810, big, 56, 1), (925, lit, 48, 2)):
        d = mk(x, -1, pose=dict(FLOORSIT, head=0.35 if not woke else 0.0, lean=-0.12 if not woke else 0.0), hip=(x, FL - 0.2 * u0),
               mouth='o' if not woke else 'smile', brow='flat' if not woke else 'up', eyes_closed=not woke)
        if t > HUG + 0.2:
            d['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] - 0.15 * sk['u']))
        sk = draw_figure(ctx, alive(d, t, seed))
        tape(ctx, sk['head'][0] - 6, sk['head'][1] - sk['hr'] * 0.7, 26, 9, 0.5)
        if not woke:
            for j in range(2):
                ph2 = (t * 0.5 + j / 2 + seed * 0.3) % 1
                text_center(ctx, "z", sk['head'][0] - 30 - ph2 * 20, sk['head'][1] - 40 - ph2 * 50, 24 + 10 * ph2, (0.3, 0.3, 0.45, 1), math.sin(math.pi * ph2), shadow=False)
        if seed == 1 and HUG + 0.6 < t < JUMP - 0.1:
            bubbles.append((sk['head'], ["Happy birthday,", "princess."], sstep(HUG + 0.6, HUG + 0.8, t) * (1 - sstep(JUMP - 0.3, JUMP - 0.1, t)), False, 36))
        if seed == 1 and t > HUG + 0.4: tear_drops(ctx, sk, t - HUG - 0.4, rate=1.2)
    # the sister
    if t < DOOR_M + 0.25: return
    if t < SEE:
        x = kf(t, [(DOOR_M + 0.25, 120), (SEE, 200)]); d = sis(x, 1, pose=walk_pose(t * 7, amp=0.5), mouth='flat', eyes_closed=False)
        d['fa_t'] = (lambda sk: (sk['head'][0] + 0.3 * sk['u'], sk['head'][1] + 0.1 * sk['u']))   # rubs eye
        draw_figure(ctx, alive(d, t, 3))
    elif t < RUN:
        d = sis(200, 1, pose=dict(STAND, lean=-0.06), mouth='o', brow='up')
        d['fa_t'] = (lambda sk: (sk['head'][0] + 0.25 * sk['u'], sk['head'][1] + 0.55 * sk['u']))
        d['ba_t'] = (lambda sk: (sk['head'][0] - 0.25 * sk['u'], sk['head'][1] + 0.55 * sk['u']))
        sk = draw_figure(ctx, alive(d, t, 3))
        if t > SEE + 0.2:
            for j in range(5):
                ph2 = ((t - SEE) * 0.8 + j / 5) % 1
                heart(ctx, sk['head'][0] + 30 + j * 8, sk['head'][1] - 40 - ph2 * 90, 10, PINK, math.sin(math.pi * ph2))
        if SEE + 0.4 < t < RUN - 0.1:
            bubbles.append((sk['head'], ["WHOA..."], sstep(SEE + 0.4, SEE + 0.55, t) * (1 - sstep(RUN - 0.3, RUN - 0.1, t)), False, 40))
    elif t < HUG:
        # runs inside: drawn behind the castle facade, visible through the door
        def behind(ctx2, t=t):
            x = kf(t, [(RUN, 330), (INSIDE, CX)])
            if t < INSIDE: d = sis(x, 1, pose=run_pose(t * 9), mouth='o', brow='up', ground=FL + 10)
            else:
                d = sis(CX, 1, pose=dict(KNEEL, head=0.1), mouth='o' if int(t * 4) % 2 else 'smile', brow='up', ground=FL + 10)
                d['fa_t'] = (lambda sk: (sk['sh'][0] + 0.4 * sk['u'], sk['sh'][1] - 1.1 * sk['u'] + 6 * math.sin(t * 12)))
            sk = draw_figure(ctx2, alive(d, t, 3)); behind_list.append(sk)
        if t < RUN + 0.35:   # still outside, running in
            x = kf(t, [(RUN, 200), (RUN + 0.35, 330)]); draw_figure(ctx, alive(sis(x, 1, pose=run_pose(t * 9), mouth='o', brow='up'), t, 3))
        else:
            behind_list.append(behind)
    else:
        x = kf(t, [(HUG, CX + 60), (HUG + 0.5, 735)])
        d = sis(x, 1, pose=run_pose(t * 9) if t < HUG + 0.5 else dict(STAND, lean=0.2), mouth='smile', brow='up', eyes_closed=t > HUG + 0.6)
        if t > HUG + 0.5:
            d['fa_t'] = (lambda sk: (sk['sh'][0] + 1.3 * sk['u'], sk['sh'][1] - 0.1 * sk['u']))
            d['ba_t'] = (lambda sk: (sk['sh'][0] + 1.2 * sk['u'], sk['sh'][1] + 0.2 * sk['u']))
        draw_figure(ctx, alive(d, t, 3))
        if t > HUG + 0.6:
            for j in range(6):
                ph2 = ((t - HUG) * 0.4 + j / 6) % 1
                heart(ctx, 760 + 160 * math.sin(j * 2.1), 1180 - ph2 * 220, 13, hexc('#ff6b8b'), math.sin(math.pi * ph2))

# ------------------------------------------------------------------ 2046
def future(ctx, t):
    k = t - JUMP
    ctx.save(); ctx.translate(540, 1400); ctx.scale(1.3, 1.3); ctx.translate(-540, -1490)
    vgrad(ctx, -200, 1500, hexc('#f3e7d6'), hexc('#efdcc4'))
    vgrad(ctx, 1500, 2000, hexc('#9a6a44'), hexc('#7a4e30'))
    rect(ctx, 0, 1480, FW, 22, hexc('#e0cdb0'))
    # tall window
    vgrad(ctx, 760, 1260, hexc('#bfe3ff'), hexc('#fff3d6'), 790, 1010)
    ctx.new_path(); ctx.rectangle(790, 760, 220, 500); ctx.set_line_width(12); setc(ctx, hexc('#ffffff')); ctx.stroke()
    rect(ctx, 895, 760, 10, 500, hexc('#ffffff'))
    # the framed cardboard door
    fx, fy = 470, 1180
    rect(ctx, fx - 120, fy - 170, 240, 300, hexc('#6a4a2a'))
    rect(ctx, fx - 104, fy - 154, 208, 268, hexc('#f6f0e2'))
    ctx.save(); ctx.new_path(); r = 70
    ctx.move_to(fx - r, fy + 100); ctx.line_to(fx - r, fy - 70); ctx.arc(fx, fy - 70, r, math.pi, 2 * math.pi); ctx.line_to(fx + r, fy + 100); ctx.close_path()
    setc(ctx, CARD); ctx.fill_preserve(); ctx.clip()
    for row in range(8):
        for j in range(-2, 3):
            x = fx + j * 46 + (23 if row % 2 else 0); y = fy + 90 - row * 26
            ctx.new_path(); ctx.rectangle(x - 18, y - 10, 36, 18); ctx.set_line_width(3); setc(ctx, PINK if (row + j) % 3 else PURP, 0.75); ctx.stroke()
    ctx.restore()
    label(ctx, "MAY'S CASTLE", fx, fy - 112, 24, '#ffffff', 1.0, bg='#9b6cd8')
    text_center(ctx, "6 nights · 2 brothers", fx - 30, fy + 150, 20, hexc('#6a4a2a'), 1.0, shadow=False, weight=cairo.FONT_WEIGHT_NORMAL)
    warmglow(ctx, fx, fy, 380, 0.12)
    # grown-up May, her little girl dragging a box toward the frame
    md = fig(628, 1490, 58, -1, SISC, ('pony', SIS_H), skirt=True, skirt_len=0.2, headr=1.0, mouth='smile', brow='up', pose=dict(STAND, head=-0.12))
    md['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] - 0.55 * sk['u'] + 3 * math.sin(t * 2)))
    msk = draw_figure(ctx, alive(md, t, 4))
    gx = kf(k, [(0, 240), (2.0, 300)])
    gd = fig(gx, 1490, 40, 1, hexc('#ffc93c'), ('pony', SIS_H), skirt=True, skirt_len=0.15, headr=1.15, mouth='o', brow='up',
             pose=walk_pose(t * 7, amp=0.45, lean=-0.05) if k < 2.0 else dict(STAND, lean=-0.1))
    gd['ba_t'] = (lambda sk: (sk['hip'][0] - 0.9 * sk['u'], sk['hip'][1] + 0.1 * sk['u']))
    gsk = draw_figure(ctx, alive(gd, t, 5))
    box(ctx, gsk['hip'][0] - 95, 1494, 100, 70, flap=0.8)
    crayon(ctx, gsk['hand_f'][0], gsk['hand_f'][1], PINK, 0.4)
    ctx.restore()

# ------------------------------------------------------------------ frame
def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    bubbles = []
    if t < JUMP:
        z, cx, cy = cam(t)
        M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + 1060)
        morning = t >= MORN
        ctx.save(); ctx.translate(FW / 2, 1060); ctx.scale(z, z); ctx.translate(-cx, -cy)
        room(ctx, t, morning)
        B = build(t)
        box_pile(ctx, t, B)
        behind_list = []
        if not morning:
            castle(ctx, t, B)
            if t < NIGHTS[0][0] - 0.1: hook_chars(ctx, t, bubbles)
            night_chars(ctx, t, bubbles)
        else:
            morning_chars(ctx, t, bubbles, behind_list)
            fn = [b for b in behind_list if callable(b)]
            castle(ctx, t, 4.0, behind=(fn[0] if fn else None), glowk=sstep(SEE, SEE + 0.5, t))
            sk_in = [b for b in behind_list if isinstance(b, dict)]
            if sk_in and t > INSIDE + 0.2 and t < HUG - 0.1:
                bubbles.append((sk_in[0]['head'], ["A REAL CASTLE!!"], sstep(INSIDE + 0.2, INSIDE + 0.35, t) * (1 - sstep(HUG - 0.3, HUG - 0.1, t)), False, 40))
        ctx.restore()
        # lighting
        if not morning:
            nt = t >= NIGHTS[0][0] - 0.6
            dark = 0.35 + 0.35 * sstep(EXIT, NIGHTS[0][0], t)
            lights = [(1000, 1050, 560 if not nt else 380, 1.0), (CX, FL - 120, 360 if nt else 0, 0.8 if nt else 0), (900, 920, 200, 0.6)]
            darkmask(ctx, M, z, dark, lights, t)
            warmglow(ctx, *M(1000, 1050), 380 * z, 0.14)
        else:
            warmglow(ctx, *M(900, 900), 520 * z, 0.10, col=(1.0, 0.85, 0.55))
        for (tip, lines, a, th, fs) in bubbles:
            if a > 0:
                X, Y = M(*tip); bubble(ctx, X, Y - 42 * z, lines, a, fs=fs, thought=th)
    else:
        future(ctx, t)
        warmglow(ctx, 540, 1000, 700, 0.06)
        if t < JUMP + 0.4:
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - (t - JUMP) / 0.4)); ctx.fill()
    gr = cairo.LinearGradient(0, 0, 0, 660); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.8, 0.02, 0.02, 0.05, 0.72); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, 660); ctx.set_source(gr); ctx.fill()
    # ---- captions (top band only)
    captions(ctx, t, "SHE DREW THE SAME CASTLE...", "...THE TOY ONE COST $129.", 0.2, 1.6, 4.3)
    atext(ctx, "SO THEY STARTED SAVING BOXES.", FW / 2, 380, 64, hexc('#ffd27a'), sstep(4.6, 5.0, t) * (1 - sstep(6.0, 6.3, t)))
    a1 = sstep(6.4, 6.8, t) * (1 - sstep(15.7, 16.0, t))
    atext(ctx, "EVERY NIGHT, AFTER SHE FELL ASLEEP.", FW / 2, 330, 60, hexc('#ffffff'), a1)
    for (t0, lab) in NIGHTS:
        a = sstep(t0 + 0.05, t0 + 0.3, t) * (1 - sstep(t0 + NSEG - 0.25, t0 + NSEG, t))
        label(ctx, lab, FW / 2, 440, 46, '#ffe9b0', a, bg='#6a1f2a')
    captions(ctx, t, "HER BIRTHDAY MORNING...", "", MORN + 0.2, 99, 19.4)
    captions(ctx, t, "IT COST THEM NOTHING.", "JUST SIX NIGHTS OF SLEEP.", 19.6, 20.6, JUMP - 0.4)
    a6 = sstep(JUMP + 0.2, JUMP + 0.5, t) * (1 - sstep(THESIS - 0.4, THESIS, t))
    label(ctx, "2046", FW / 2, 300, 56, '#ffe9b0', a6, bg='#6a1f2a')
    atext(ctx, "SHE STILL KEEPS THE DOOR.", FW / 2, 420, 64, hexc('#ffd27a'), sstep(JUMP + 0.6, JUMP + 1.0, t) * (1 - sstep(THESIS - 0.4, THESIS, t)))
    if t > THESIS:
        thesis(ctx, t, THESIS, "THE BEST GIFTS AREN'T BOUGHT.", "THEY'RE MADE", "OF TIME.", "Tag the sibling who built you something.")
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
