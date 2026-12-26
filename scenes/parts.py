from kit import *

# BUILT FROM PARTS – a little girl watches the street kids ride past her window; she never asks for a
# bike. Her big brother has no money, so for eleven months he trades work for parts: snow shoveled for a
# wheel, a car washed for another, a dog walked for the chain, leaves raked for the seat and bars. Each part
# fills a chalk outline on the shed wall around an old rusty frame. November nights he paints it her colour.
# Her birthday: a mismatched, hand-painted bike with a bow. This time she isn't at the window.
TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'pc', 15.0)

SISC = hexc('#e85d8a'); SIS_H = hexc('#5a3418')
BROC = hexc('#2e7d5b'); BRO_H = hexc('#3a2418')
HOOK_END = 4.6
MONT = [(4.6, 'FEB', 'SHOVELED SNOW', '= ONE WHEEL', 'fw'),
        (7.2, 'MAY', 'WASHED A CAR', '= ANOTHER WHEEL', 'bw'),
        (9.8, 'JUL', 'WALKED A DOG', '= CHAIN + PEDALS', 'chain'),
        (12.4, 'OCT', 'RAKED LEAVES', '= SEAT + HANDLEBARS', 'seat')]
SEG = 2.6; CHORE = 1.7            # chore part of each segment, then the shed
PAINT = 15.0
BDAY = 17.4; DOOR = 17.7; SEE = 18.4; HUG = 20.9
RIDE = 21.8; STOP = 24.2
THESIS = 25.1
PART_ORDER = ['fw', 'bw', 'chain', 'seat']
RIMC = {'fw': '#d1342f', 'bw': '#3d7cc4'}
YEL = hexc('#ffc93c'); RUST = hexc('#8a6a5a')

SITP = dict(lean=0.0, head=0.0, bl=(1.2, 0.5), fl=(1.3, 0.6), ba=(-0.12, 0.2), fa=(0.12, 0.25))
KNEEL = dict(lean=0.15, head=0.15, bl=(-0.05, 1.55), fl=(1.35, 1.45), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def fig(x, ground, u, f, coat, hair, **kw):
    d = dict(x=x, ground=ground, u=u, f=f, pose=dict(STAND), coat=coat, skirt=False, buttons=(0, 0), hair=hair, mouth='smile', brow='flat')
    d.update(kw); return d

def sis(x, ground, u, f, **kw):
    return fig(x, ground, u, f, SISC, ('pony', SIS_H), skirt=True, skirt_len=0.15, headr=1.12, **kw)

def bro(x, ground, u, f, **kw):
    return fig(x, ground, u, f, BROC, ('short', BRO_H), headr=1.05, **kw)

# ------------------------------------------------------------------ the bike
def bike_geo(x, gy, s):
    r = 0.62 * s; hy = gy - r
    return dict(r=r, RH=(x - 1.0 * s, hy), FH=(x + 1.0 * s, hy), BB=(x - 0.12 * s, hy + 0.06 * s), ST=(x - 0.38 * s, hy - 0.74 * s),
                HT=(x + 0.70 * s, hy - 0.70 * s), SEAT=(x - 0.44 * s, hy - 0.9 * s), BAR=(x + 0.64 * s, hy - 1.06 * s), s=s)

def wheel(ctx, c, r, rim, ang, a=1.0, chalk=False):
    if chalk:
        ctx.new_path(); ctx.arc(c[0], c[1], r, 0, 6.3); ctx.set_dash([10, 8]); ctx.set_line_width(4); setc(ctx, hexc('#f2f2f2'), 0.55 * a); ctx.stroke(); ctx.set_dash([])
        return
    ctx.new_path(); ctx.arc(c[0], c[1], r, 0, 6.3); ctx.set_line_width(r * 0.16); setc(ctx, hexc('#1b1d24'), a); ctx.stroke()
    ctx.new_path(); ctx.arc(c[0], c[1], r * 0.86, 0, 6.3); ctx.set_line_width(r * 0.07); setc(ctx, hexc(rim), a); ctx.stroke()
    for k in range(8):
        q = ang + k * math.pi / 8
        line(ctx, [(c[0] - math.cos(q) * r * 0.84, c[1] - math.sin(q) * r * 0.84), (c[0] + math.cos(q) * r * 0.84, c[1] + math.sin(q) * r * 0.84)], max(1.2, r * 0.025), hexc('#c9ccd3'), a)
    circle(ctx, c[0], c[1], r * 0.1, hexc('#9aa3b5'), a)

def frame_lines(ctx, g, w, col, a=1.0):
    RH, BB, ST, HT, FH = g['RH'], g['BB'], g['ST'], g['HT'], g['FH']
    line(ctx, [RH, BB, ST, RH], w, col, a); line(ctx, [ST, HT, BB], w, col, a); line(ctx, [HT, FH], w * 0.85, col, a)

def draw_bike(ctx, x, gy, s, parts, ang=0.0, paint=1.0, a=1.0, bell=False, bow=0.0, chalk=False, rust_frame=True, t=0.0):
    """parts: set of 'fw','bw','chain','seat' that are attached. chalk=True draws missing parts as a chalk outline."""
    g = bike_geo(x, gy, s); r = g['r']; w = 0.085 * s
    for k, c in (('bw', g['RH']), ('fw', g['FH'])):
        if k in parts: wheel(ctx, c, r, RIMC[k], ang if k == 'bw' else ang + 0.3, a)
        elif chalk: wheel(ctx, c, r, '#fff', 0, a, chalk=True)
    # frame: rusty, painted yellow left-to-right by `paint`
    if rust_frame:
        frame_lines(ctx, g, w, RUST, a)
        for (p, q) in ((g['ST'], g['HT']), (g['RH'], g['BB'])):
            for k in range(4):
                m = lerp2(p, q, 0.2 + 0.2 * k); circle(ctx, m[0], m[1] + 2, w * 0.28, hexc('#6a4a3a'), a * 0.8)
    if paint > 0:
        x0 = g['RH'][0] - r; x1 = g['FH'][0] + r
        ctx.save(); ctx.new_path(); ctx.rectangle(x0 - 10, gy - 3 * s, (x1 - x0 + 20) * paint, 4 * s); ctx.clip()
        frame_lines(ctx, g, w * 1.05, YEL, a)
        for k in range(3):
            m = lerp2(g['ST'], g['HT'], 0.25 + 0.25 * k); star(ctx, m[0], m[1], w * 0.55, hexc('#ffffff'), a)
        m = lerp2(g['BB'], g['HT'], 0.5); heart(ctx, m[0], m[1] + w * 0.3, w * 0.75, hexc('#e85d8a'), a)
        ctx.restore()
    # chain + cranks
    cr = 0.2 * s
    if 'chain' in parts:
        BB, RH = g['BB'], g['RH']
        ctx.new_path(); ctx.arc(BB[0], BB[1], 0.13 * s, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#5a6070'), a); ctx.stroke()
        line(ctx, [(BB[0], BB[1] - 0.13 * s), (RH[0], RH[1] - 0.07 * s)], 2.5, hexc('#5a6070'), a)
        line(ctx, [(BB[0], BB[1] + 0.13 * s), (RH[0], RH[1] + 0.07 * s)], 2.5, hexc('#5a6070'), a)
        for sgn in (1, -1):
            px = BB[0] + sgn * math.cos(ang * 1.6) * cr; py = BB[1] + sgn * math.sin(ang * 1.6) * cr
            line(ctx, [BB, (px, py)], 0.05 * s, hexc('#3a3e4a'), a); rrect(ctx, px - 0.09 * s, py - 0.03 * s, 0.18 * s, 0.06 * s, 2, hexc('#1b1d24'), a)
    elif chalk:
        ctx.new_path(); ctx.arc(g['BB'][0], g['BB'][1], cr, 0, 6.3); ctx.set_dash([8, 7]); ctx.set_line_width(3.5); setc(ctx, hexc('#f2f2f2'), 0.55 * a); ctx.stroke(); ctx.set_dash([])
    # seat + bars
    if 'seat' in parts:
        line(ctx, [g['ST'], g['SEAT']], 0.06 * s, hexc('#9aa3b5'), a)
        ctx.new_path(); ctx.save(); ctx.translate(g['SEAT'][0] - 0.04 * s, g['SEAT'][1]); ctx.scale(0.26 * s, 0.07 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6b3e26'), a); ctx.fill()
        line(ctx, [g['HT'], g['BAR']], 0.06 * s, hexc('#9aa3b5'), a)
        B = g['BAR']; line(ctx, [(B[0] - 0.22 * s, B[1] + 0.02 * s), (B[0] + 0.05 * s, B[1])], 0.07 * s, hexc('#2e9d6b'), a)
        circle(ctx, B[0] - 0.22 * s, B[1] + 0.02 * s, 0.05 * s, hexc('#1b1d24'), a)
    elif chalk:
        ctx.set_dash([8, 7]); ctx.set_line_width(3.5)
        ctx.new_path(); ctx.save(); ctx.translate(g['SEAT'][0], g['SEAT'][1]); ctx.scale(0.28 * s, 0.08 * s); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#f2f2f2'), 0.55 * a); ctx.stroke()
        B = g['BAR']; ctx.new_path(); ctx.move_to(g['HT'][0], g['HT'][1]); ctx.line_to(B[0], B[1]); ctx.line_to(B[0] - 0.24 * s, B[1] + 0.03 * s); ctx.stroke(); ctx.set_dash([])
    if bell and 'seat' in parts:
        B = g['BAR']; circle(ctx, B[0] - 0.08 * s, B[1] - 0.07 * s, 0.07 * s, hexc('#ffd27a'), a); circle(ctx, B[0] - 0.08 * s, B[1] - 0.07 * s, 0.03 * s, hexc('#fff3c4'), a)
    if bow > 0:
        B = g['BAR']; bx, by = B[0] - 0.1 * s, B[1] - 0.12 * s; q = bow
        for sgn in (-1, 1):
            ctx.new_path(); ctx.move_to(bx, by); ctx.curve_to(bx + sgn * 0.45 * s * q, by - 0.35 * s * q, bx + sgn * 0.55 * s * q, by + 0.2 * s * q, bx, by); setc(ctx, hexc('#e0263a'), a); ctx.fill()
            line(ctx, [(bx, by), (bx + sgn * 0.25 * s * q, by + 0.45 * s * q)], 0.07 * s, hexc('#e0263a'), a)
        circle(ctx, bx, by, 0.08 * s, hexc('#b01a2a'), a)
    return g

def leg_to(sk_hip, foot, u, f):
    """2-link IK for a leg: returns (th, kn) pose angles so the foot lands on `foot`"""
    l1 = u * L['th']; l2 = u * L['sh']
    dx, dy = foot[0] - sk_hip[0], foot[1] - sk_hip[1]; d = min(math.hypot(dx, dy), (l1 + l2) * 0.999)
    base = math.atan2(dy, dx); c = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1); al = math.acos(c)
    best = None
    for sgn in (1, -1):
        q = base + sgn * al; e = (sk_hip[0] + l1 * math.cos(q), sk_hip[1] + l1 * math.sin(q))
        if best is None or f * (e[0] - sk_hip[0]) > f * (best[0] - sk_hip[0]): best = e
    e = best
    th = math.atan2(f * (e[0] - sk_hip[0]), e[1] - sk_hip[1])
    sh = math.atan2(f * (foot[0] - e[0]), foot[1] - e[1])
    return (th, th - sh)

def rider(ctx, x, gy, u, ang, a=1.0, ring=False, extra=None):
    """the sister riding her bike (facing right)"""
    s = 1.35 * u
    g = bike_geo(x, gy, s)
    cr = 0.2 * s; BB = g['BB']
    feet = [(BB[0] + sgn * math.cos(ang * 1.6) * cr, BB[1] + sgn * math.sin(ang * 1.6) * cr) for sgn in (1, -1)]
    hip = (g['SEAT'][0], g['SEAT'][1] - 0.06 * s)
    bl = leg_to(hip, (feet[1][0] - 0.1 * u, feet[1][1] - 0.05 * u), u, 1); fl = leg_to(hip, (feet[0][0] - 0.1 * u, feet[0][1] - 0.05 * u), u, 1)
    B = g['BAR']
    d = sis(x, gy, u, 1, pose=dict(STAND, lean=0.22, head=-0.18, bl=bl, fl=fl), hip=hip, mouth='o' if ring else 'smile', brow='up')
    d['fa_t'] = (B[0] - 0.2 * s, B[1] + 0.02 * s - (0.25 * u if ring else 0)); d['ba_t'] = (B[0] - 0.25 * s, B[1] + 0.03 * s)
    d['alpha'] = a
    if extra: d.update(extra)
    draw_bike(ctx, x, gy, s, {'fw', 'bw', 'chain', 'seat'}, ang=ang, paint=1.0, a=a, bell=True)
    return draw_figure(ctx, d)

def street_kid(ctx, x, gy, u, ang, coat, hair, f=1, a=1.0):
    s = 1.35 * u
    g = bike_geo(0, 0, s)
    ctx.save(); ctx.translate(x, gy)
    if f < 0: ctx.scale(-1, 1)
    cr = 0.2 * s; BB = g['BB']
    feet = [(BB[0] + sgn * math.cos(ang * 1.6) * cr, BB[1] + sgn * math.sin(ang * 1.6) * cr) for sgn in (1, -1)]
    hip = (g['SEAT'][0], g['SEAT'][1] - 0.06 * s)
    d = fig(0, 0, u, 1, hexc(coat), hair, pose=dict(STAND, lean=0.22, head=-0.15, bl=leg_to(hip, feet[1], u, 1), fl=leg_to(hip, feet[0], u, 1)), hip=hip, alpha=a)
    B = g['BAR']; d['fa_t'] = (B[0] - 0.2 * s, B[1]); d['ba_t'] = (B[0] - 0.25 * s, B[1])
    wheel(ctx, g['RH'], g['r'], '#9aa3b5', ang, a); wheel(ctx, g['FH'], g['r'], '#9aa3b5', ang, a)
    frame_lines(ctx, g, 0.085 * s, hexc(['#3d7cc4', '#2ec4b6', '#9b5de5', '#f08a24'][int(abs(hash(coat))) % 4]), a)
    line(ctx, [g['ST'], g['SEAT']], 0.06 * s, hexc('#9aa3b5'), a); line(ctx, [g['HT'], B], 0.06 * s, hexc('#9aa3b5'), a)
    draw_figure(ctx, d)
    ctx.restore()

# ------------------------------------------------------------------ 1. hook: the window
RIDERS = [(0.0, '#f08a24', ('short', hexc('#3a2418'))), (1.3, '#3d7cc4', ('pony', hexc('#d9a441'))), (2.5, '#9b5de5', ('short', hexc('#6a3e1e'))), (3.4, '#2ec4b6', ('pony', hexc('#3a2418')))]

def scene_hook(ctx, t, cache):
    FL = 1440
    vgrad(ctx, 0, FL, hexc('#e9d3b0'), hexc('#d9bf98'))
    for i in range(12): rect(ctx, i * 96, 0, 3, FL, hexc('#c9ab82'), 0.35)            # wallpaper stripes
    # window
    WX0, WX1, WY0, WY1 = 130, 760, 830, 1316
    ctx.save(); ctx.new_path(); ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); ctx.clip(); vgrad(ctx, WY0, WY1, hexc('#8fcdf5'), hexc('#d8f0ff')); ctx.translate(0, 66)
    circle(ctx, 640, 830, 40, hexc('#fff3c4'), 0.9)
    for k, hx in enumerate((140, 330, 560)):
        rect(ctx, hx, 960, 170, 150, hexc(['#c96b5a', '#6b8fc9', '#c9a85a'][k])); ctx.new_path(); ctx.move_to(hx - 15, 960); ctx.line_to(hx + 85, 895); ctx.line_to(hx + 185, 960); ctx.close_path(); setc(ctx, hexc('#5a3a32')); ctx.fill()
        rect(ctx, hx + 30, 990, 40, 40, hexc('#fff3c4'), 0.8)
    rect(ctx, WX0, 1110, WX1 - WX0, 30, hexc('#7fbf6a')); rect(ctx, WX0, 1140, WX1 - WX0, 120, hexc('#6c6f7a'))
    for i in range(8): rect(ctx, WX0 + 20 + i * 90, 1195, 44, 6, hexc('#f2f2f2'), 0.8)
    for (t0, coat, hair) in RIDERS:            # kids ride past, right to left
        x = 820 - (t - t0) * 330
        if -80 < x < 900: street_kid(ctx, x, 1200, 21, t * 9 + t0, coat, hair, f=-1)
    ctx.restore()
    rect(ctx, WX0 - 22, WY0 - 22, WX1 - WX0 + 44, 22, hexc('#f4ede0')); rect(ctx, WX0 - 22, WY1, WX1 - WX0 + 44, 26, hexc('#f4ede0'))
    rect(ctx, WX0 - 22, WY0, 22, WY1 - WY0, hexc('#f4ede0')); rect(ctx, WX1, WY0, 22, WY1 - WY0, hexc('#f4ede0')); rect(ctx, (WX0 + WX1) / 2 - 8, WY0, 16, WY1 - WY0, hexc('#f4ede0'))
    rect(ctx, (WX0) , (WY0 + WY1) / 2 - 7, WX1 - WX0, 14, hexc('#f4ede0'))
    rect(ctx, WX0 - 40, WY1 + 4, WX1 - WX0 + 80, 18, hexc('#d8cbb4'))              # sill
    # door (right) + floor
    rect(ctx, 840, 900, 220, FL - 900, hexc('#7a5a3a')); rect(ctx, 856, 916, 188, FL - 916, hexc('#3a2a20'))
    rect(ctx, 0, FL, FW, FH - FL, hexc('#9a6e48'))
    for i in range(10): rect(ctx, 0, FL + 30 + i * 52, FW, 3, hexc('#7a5434'), 0.5)
    # sister at the window (on her toes, chin on the sill)
    look = 1 if (t % 1.6) < 1.0 else 0
    d = sis(470, FL, 50, 1, pose=dict(STAND, lean=-0.02, head=-0.22 + 0.05 * math.sin(t * 2)), mouth='flat', brow='sad' if t > 1.6 else 'flat')
    d['fa_t'] = (522, WY1 + 4); d['ba_t'] = (505, WY1 + 6)
    draw_figure(ctx, alive(d, t, 0.4))
    # small toy-box with a teddy, no bike
    rrect(ctx, 150, FL - 90, 150, 90, 8, hexc('#4f6f9a')); circle(ctx, 225, FL - 110, 26, hexc('#c98a4a')); circle(ctx, 205, FL - 132, 10, hexc('#c98a4a')); circle(ctx, 245, FL - 132, 10, hexc('#c98a4a'))
    # brother comes into the doorway
    if t > 1.9:
        k = t - 1.9
        bx = kf(k, [(0, 1080), (1.1, 830)])
        b = bro(bx, FL, 58, -1, pose=walk_pose(t * 6, amp=0.6) if k < 1.1 else dict(STAND, head=0.05), mouth='flat', brow='sad')
        if k > 1.8: b['brow'] = 'up'; b['mouth'] = 'smile'
        sk = draw_figure(ctx, alive(b, t, 1.2)); cache['bro'] = sk
    if t > 0.2:
        for (t0, _, _) in RIDERS:
            if 0 < t - t0 - 0.9 < 0.5: pass

def hook_text(ctx, t):
    captions(ctx, t, "SHE NEVER ASKED FOR A BIKE.", "SHE JUST WATCHED THEM RIDE.", 0.2, 1.3, HOOK_END - 0.45)

# ------------------------------------------------------------------ 2. montage: chores
def neighbour_house(ctx, wall, roof, door_x=250, FL=1400):
    rect(ctx, -40, 820, 470, FL - 820, hexc(wall)); ctx.new_path(); ctx.move_to(-70, 830); ctx.line_to(195, 700); ctx.line_to(460, 830); ctx.close_path(); setc(ctx, hexc(roof)); ctx.fill()
    rect(ctx, door_x - 55, FL - 230, 110, 230, hexc('#5a3a28')); circle(ctx, door_x + 35, FL - 115, 6, hexc('#d9a441'))
    rect(ctx, 40, 930, 110, 100, hexc('#fff3c4'), 0.85); rect(ctx, 92, 930, 6, 100, hexc(wall)); rect(ctx, 40, 977, 110, 6, hexc(wall))
    rect(ctx, door_x - 75, FL - 10, 150, 12, hexc('#8a8a8a'))

def neighbour(ctx, t, k, kind, part, FL=1400):
    """neighbour steps out at k>0.75 and hands a part over; returns hand point"""
    a = sstep(0.55, 0.65, k)
    if a <= 0: return None
    if kind == 'grandpa':
        d = fig(250, FL, 58, 1, hexc('#7a6a4a'), ('short', GREY), glasses=True, alpha=a, mouth='smile', brow='up')
    else:
        d = fig(250, FL, 56, 1, hexc('#7d5ba6'), ('bun', GREY), glasses=True, skirt=True, skirt_len=0.25, alpha=a, mouth='smile', brow='up')
    reach = sstep(0.85, 1.15, k)
    d['fa_t'] = (lambda sk: (sk['sh'][0] + lerp(0.4, 1.25, reach) * sk['u'], sk['sh'][1] + lerp(1.1, 0.2, reach) * sk['u']))
    sk = draw_figure(ctx, alive(d, t, 2.0))
    return sk['hand_f'] if k < 1.4 else None

def part_icon(ctx, key, x, y, sc, a=1.0):
    if key in ('fw', 'bw'): wheel(ctx, (x, y), 46 * sc, RIMC[key], 0.4, a)
    elif key == 'chain':
        ctx.new_path(); ctx.arc(x, y, 26 * sc, 0, 6.3); ctx.set_line_width(5 * sc); setc(ctx, hexc('#5a6070'), a); ctx.stroke()
        for sgn in (1, -1):
            line(ctx, [(x, y), (x + sgn * 30 * sc, y + sgn * 18 * sc)], 5 * sc, hexc('#3a3e4a'), a); rrect(ctx, x + sgn * 30 * sc - 12 * sc, y + sgn * 18 * sc - 4 * sc, 24 * sc, 8 * sc, 2, hexc('#1b1d24'), a)
    else:
        ctx.new_path(); ctx.save(); ctx.translate(x - 14 * sc, y - 10 * sc); ctx.scale(34 * sc, 10 * sc); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#6b3e26'), a); ctx.fill()
        line(ctx, [(x - 10 * sc, y + 22 * sc), (x + 40 * sc, y + 18 * sc)], 8 * sc, hexc('#2e9d6b'), a)

def chore(ctx, t, i, k, cache):
    FL = 1400
    month = MONT[i][1]
    if month == 'FEB':
        vgrad(ctx, 0, FL, hexc('#9fb3cc'), hexc('#dfe8f2')); neighbour_house(ctx, '#b9c4d6', '#4a5a7a')
        rect(ctx, 0, FL, FW, FH - FL, hexc('#f4f7fb'))
        rnd = random.Random(3)
        for j in range(60):
            x = (rnd.uniform(0, FW) + 30 * math.sin(t + j)) % FW; y = (rnd.uniform(0, FH) + t * 120) % 1500 + 600
            circle(ctx, x, y, rnd.uniform(3, 6), hexc('#ffffff'), 0.85)
        # snow pile grows
        ph = math.sin(k * 9)
        pile = 30 + 50 * clamp(k / 1.0)
        ctx.new_path(); ctx.arc(930, FL, pile + 40, math.pi, 2 * math.pi); setc(ctx, hexc('#ffffff')); ctx.fill()
        b = bro(680, FL, 54, 1, hat='beanie', pose=dict(STAND, lean=0.35 + 0.12 * ph, head=-0.2), mouth='flat', brow='flat')
        b['fa_t'] = (lambda sk: (sk['hip'][0] + 0.75 * sk['u'], sk['hip'][1] + (0.05 + 0.25 * ph) * sk['u']))
        b['ba_t'] = (lambda sk: (sk['sh'][0] + 0.15 * sk['u'], sk['sh'][1] + 0.6 * sk['u']))
        def shovel(ctx, sk):
            p, q = sk['hand_b'], sk['hand_f']; dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy) or 1
            tip = (q[0] + dx / n * 70, q[1] + dy / n * 70)
            line(ctx, [p, tip], 7, hexc('#8a5a32')); rrect(ctx, tip[0] - 6, tip[1] - 20, 44, 34, 4, hexc('#d1342f'))
        b['front'] = shovel
        if k > 1.15: b['pose'] = dict(STAND, head=0.0); b['mouth'] = 'smile'; b['brow'] = 'up'; b['fa_t'] = None; b['ba_t'] = None; b['front'] = None
        sk = draw_figure(ctx, alive(b, t, 1.0)); cache['bro'] = sk
        h = neighbour(ctx, t, k, 'grandpa', 'fw')
        rect(ctx, 0, FL, FW, 8, hexc('#dfe8f2'))
    elif month == 'MAY':
        vgrad(ctx, 0, FL, hexc('#7cc4f0'), hexc('#d8f0ff')); neighbour_house(ctx, '#e6cfc4', '#8e3b2a')
        rect(ctx, 0, FL, FW, FH - FL, hexc('#79b85a'))
        rect(ctx, 430, FL - 6, FW, FH, hexc('#9a9aa2'))
        # car
        cx = 760
        rrect(ctx, cx - 250, FL - 190, 500, 120, 40, hexc('#3d7cc4')); rrect(ctx, cx - 150, FL - 280, 290, 110, 40, hexc('#3d7cc4'))
        rrect(ctx, cx - 125, FL - 262, 110, 76, 14, hexc('#cfe6ff')); rrect(ctx, cx + 5, FL - 262, 110, 76, 14, hexc('#cfe6ff'))
        for wx in (cx - 150, cx + 150): circle(ctx, wx, FL - 60, 52, hexc('#1b1d24')); circle(ctx, wx, FL - 60, 22, hexc('#9aa3b5'))
        rnd = random.Random(9)
        for j in range(14):
            ph = (k * 0.8 + j / 14) % 1
            bx = cx - 200 + rnd.uniform(0, 300); by = FL - 140 - ph * 160
            ctx.new_path(); ctx.arc(bx, by, 8 + 6 * rnd.random(), 0, 6.3); ctx.set_line_width(2.5); setc(ctx, hexc('#ffffff'), 0.8 * (1 - ph)); ctx.stroke()
        rrect(ctx, 380, FL - 70, 60, 70, 8, hexc('#e9a23b'))
        b = bro(470, FL, 54, 1, pose=dict(STAND, lean=0.1), mouth='smile', brow='flat')
        sc_ = math.sin(k * 14)
        b['fa_t'] = (lambda sk: (sk['sh'][0] + 1.15 * sk['u'] + 0.25 * sk['u'] * sc_, sk['sh'][1] + 0.2 * sk['u'] + 0.2 * sk['u'] * math.cos(k * 14)))
        def sponge(ctx, sk): h = sk['hand_f']; rrect(ctx, h[0] - 16, h[1] - 12, 32, 24, 6, hexc('#ffd23a'))
        b['front'] = sponge
        if k > 1.15: b['fa_t'] = None; b['front'] = None; b['f'] = -1; b['brow'] = 'up'
        sk = draw_figure(ctx, alive(b, t, 1.0)); cache['bro'] = sk
        h = neighbour(ctx, t, k, 'grandma', 'bw')
    elif month == 'JUL':
        vgrad(ctx, 0, FL, hexc('#5ab4f0'), hexc('#cdeeff')); neighbour_house(ctx, '#f2e3a8', '#5a7a3a')
        circle(ctx, 880, 760, 60, hexc('#fff3a0'))
        rect(ctx, 0, FL, FW, FH - FL, hexc('#8ac86a'))
        for x in (720, 980):
            rect(ctx, x - 14, FL - 220, 28, 220, hexc('#7a5a3a')); circle(ctx, x, FL - 260, 95, hexc('#3f9a4a')); circle(ctx, x - 50, FL - 220, 60, hexc('#4aa855'))
        # brother walked across by an eager dog
        bx = kf(k, [(0, 1000), (1.1, 560)])
        dx = bx - 150
        walking = k < 1.1
        b = bro(bx, FL, 54, -1, pose=walk_pose(t * 8, amp=0.9, lean=0.15) if walking else dict(STAND), mouth='o' if walking else 'smile', brow='up')
        b['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * sk['u'], sk['sh'][1] + 0.35 * sk['u']))
        sk = draw_figure(ctx, alive(b, t, 1.0)); cache['bro'] = sk
        # dog
        hop = abs(math.sin(t * 10)) * 10 if walking else abs(math.sin(t * 4)) * 4
        dy = FL - 50 - hop
        rrect(ctx, dx - 50, dy - 26, 100, 46, 22, hexc('#c98a4a'))
        circle(ctx, dx - 58, dy - 34, 26, hexc('#c98a4a')); circle(ctx, dx - 72, dy - 40, 4, hexc('#1b1d24')); circle(ctx, dx - 84, dy - 26, 6, hexc('#1b1d24'))
        ctx.new_path(); ctx.save(); ctx.translate(dx - 44, dy - 48); ctx.scale(10, 18); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#8a5a32')); ctx.fill()
        for j, lx in enumerate((dx - 34, dx - 14, dx + 18, dx + 38)):
            sw = math.sin(t * 16 + j * 1.6) * 8 if walking else 0
            line(ctx, [(lx, dy + 10), (lx + sw, FL)], 9, hexc('#b07a3a'))
        line(ctx, [(dx + 48, dy - 16), (dx + 70, dy - 40 + 8 * math.sin(t * 20))], 7, hexc('#c98a4a'))
        line(ctx, [sk['hand_f'], (dx - 46, dy - 14)], 3, hexc('#d1342f'))
        h = neighbour(ctx, t, k, 'grandpa', 'chain')
    else:   # OCT
        vgrad(ctx, 0, FL, hexc('#f0b27a'), hexc('#fde4c4')); neighbour_house(ctx, '#d9e2c6', '#7a3a2a')
        rect(ctx, 0, FL, FW, FH - FL, hexc('#a8a058'))
        rect(ctx, 866, FL - 300, 30, 300, hexc('#6a4a30')); circle(ctx, 880, FL - 360, 130, hexc('#e0722a')); circle(ctx, 800, FL - 310, 80, hexc('#f0a03a')); circle(ctx, 960, FL - 300, 80, hexc('#d1542a'))
        rnd = random.Random(5)
        for j in range(22):
            ph = (k * 0.5 + j / 22) % 1
            lx = rnd.uniform(500, 1080) + 40 * math.sin(ph * 6 + j); ly = FL - 480 + ph * 480
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(ph * 6 + j); ctx.scale(12, 6); ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc(['#e0722a', '#f0a03a', '#d1342f'][j % 3])); ctx.fill()
        pile = 40 + 60 * clamp(k / 1.1)
        ctx.new_path(); ctx.save(); ctx.translate(470, FL); ctx.scale(pile * 1.4, pile); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore(); setc(ctx, hexc('#e0722a')); ctx.fill()
        ph = math.sin(k * 8)
        b = bro(650, FL, 54, -1, pose=dict(STAND, lean=0.25, head=-0.1), mouth='flat', brow='flat')
        b['fa_t'] = (lambda sk: (sk['sh'][0] - (0.9 + 0.3 * ph) * sk['u'], sk['sh'][1] + 1.0 * sk['u']))
        b['ba_t'] = (lambda sk: (sk['sh'][0] - (0.3 + 0.3 * ph) * sk['u'], sk['sh'][1] + 0.4 * sk['u']))
        def rake(ctx, sk):
            p, q = sk['hand_b'], sk['hand_f']; dx_, dy_ = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx_, dy_) or 1
            tip = (q[0] + dx_ / n * 90, min(FL - 4, q[1] + dy_ / n * 90))
            line(ctx, [p, tip], 6, hexc('#8a5a32'))
            for j in range(6): line(ctx, [(tip[0] - 24 + j * 10, tip[1]), (tip[0] - 26 + j * 10, tip[1] + 14)], 3, hexc('#5a6070'))
        b['front'] = rake
        if k > 1.15: b['pose'] = dict(STAND); b['fa_t'] = None; b['ba_t'] = None; b['front'] = None; b['mouth'] = 'smile'; b['brow'] = 'up'
        sk = draw_figure(ctx, alive(b, t, 1.0)); cache['bro'] = sk
        h = neighbour(ctx, t, k, 'grandma', 'seat')
    # the part passes from the neighbour to the boy
    key = MONT[i][4]
    if k > 0.85:
        p0 = h if h is not None else (380, 1180)
        q = sstep(1.15, 1.45, k)
        bsk = cache['bro']
        tgt = (bsk['sh'][0] + bsk['f'] * 0.75 * bsk['u'], bsk['sh'][1] + 0.9 * bsk['u'])
        x, y = lerp(p0[0] + 20, tgt[0], q), lerp(p0[1] - 10, tgt[1], q) - math.sin(math.pi * q) * 60
        part_icon(ctx, key, x, y, 0.9)
        if 1.0 < k < 1.5: glow(ctx, x, y, 90, hexc('#ffe27a'), 0.35)

# ------------------------------------------------------------------ 3. the shed wall
SHED_B = (560, 1240, 165)      # chalk-outline bike on the shed wall (x, ground, size)

def shed_room(ctx, t, month, night=False):
    FL = 1440
    vgrad(ctx, 0, FL, hexc('#6a4a32') if not night else hexc('#3a2a20'), hexc('#8a6444') if not night else hexc('#4a3626'))
    for i in range(12): rect(ctx, i * 92, 0, 4, FL, hexc('#4a3020'), 0.6)
    for i in range(30): circle(ctx, 40 + (i * 137) % 1000, 700 + (i * 71) % 700, 3, hexc('#3a2418'), 0.6)
    rect(ctx, 0, FL, FW, FH - FL, hexc('#4a4038')); rect(ctx, 0, FL, FW, 10, hexc('#2a2420'))
    # little window with season outside
    sky = {'FEB': '#c9d6e6', 'MAY': '#9fd3ff', 'JUL': '#7cc4f0', 'OCT': '#f0b27a', 'NOV': '#141a36'}[month]
    rect(ctx, 180, 700, 150, 130, hexc('#2a1e16')); rect(ctx, 190, 710, 130, 110, hexc(sky))
    if month == 'NOV': circle(ctx, 280, 745, 20, hexc('#fff3c4')); star(ctx, 215, 735, 6, hexc('#ffffff')); star(ctx, 240, 790, 4, hexc('#ffffff'))
    rect(ctx, 252, 710, 6, 110, hexc('#2a1e16'))
    # calendar
    ctx.save(); ctx.translate(-50, 0)
    rect(ctx, 830, 690, 170, 170, hexc('#f4ede0')); rect(ctx, 830, 690, 170, 46, hexc('#d1342f'))
    atext(ctx, month, 915, 728, 38, hexc('#ffffff'))
    for r_ in range(3):
        for c_ in range(5): rect(ctx, 845 + c_ * 31, 750 + r_ * 33, 22, 22, hexc('#c9bfae'))
    ctx.set_line_width(4)
    for r_ in range(3):
        for c_ in range(5):
            if r_ * 5 + c_ < 12: line(ctx, [(845 + c_ * 31, 750 + r_ * 33), (867 + c_ * 31, 772 + r_ * 33)], 3, hexc('#d1342f'), 0.8)
    ctx.restore()

def shed_scene(ctx, t, i, k, cache):
    month = MONT[i][1]; key = MONT[i][4]
    shed_room(ctx, t, month)
    have = set(PART_ORDER[:i])
    x, gy, s = SHED_B
    q = sstep(0.15, 0.45, k)
    # pegs
    draw_bike(ctx, x, gy, s, have | ({key} if q >= 1 else set()), ang=0.0, paint=0.0, chalk=True)
    atext(ctx, "FOR MAYA", x + 10, gy - 2.05 * s, 54, hexc('#f2f2f2'), 0.75)
    g = bike_geo(x, gy, s)
    spot = {'fw': g['FH'], 'bw': g['RH'], 'chain': g['BB'], 'seat': (g['SEAT'][0] + 0.5 * s, g['SEAT'][1])}[key]
    # boy hangs the new part
    b = bro(250, 1440, 56, 1, pose=dict(STAND, head=-0.1), mouth='smile', brow='up')
    reach = (spot[0] - 0, spot[1])
    if q < 1:
        px, py = lerp(320, spot[0], eio(q)), lerp(1080, spot[1], eio(q))
        if key in ('fw', 'bw'): wheel(ctx, (px, py), g['r'], RIMC[key], q * 4, 1.0)
        else: part_icon(ctx, key, px, py, 1.2)
    if 0.45 <= k < 1.0: burst(ctx, spot[0], spot[1], (k - 0.45) / 0.55, 2.2)
    b['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] - 0.6 * sk['u'] * (1 - sstep(0.5, 0.8, k))))
    sk = draw_figure(ctx, alive(b, t, 0.7)); cache['bro'] = sk

def montage(ctx, t, cache):
    for i, (t0, month, l1, l2, key) in enumerate(MONT):
        if t0 <= t < t0 + SEG:
            k = t - t0
            if k < CHORE: chore(ctx, t, i, k, cache)
            else: shed_scene(ctx, t, i, k - CHORE, cache)
            return i, k

def montage_text(ctx, t):
    for i, (t0, month, l1, l2, key) in enumerate(MONT):
        if t0 <= t < t0 + SEG:
            k = t - t0
            a = sstep(0.0, 0.25, k) * (1 - sstep(SEG - 0.25, SEG, k)) if i < 3 else sstep(0.0, 0.25, k) * (1 - sstep(SEG - 0.25, SEG, k))
            label(ctx, month, FW / 2, 230, 44, '#fff3d0', a, bg='#2a3a72')
            atext(ctx, l1, FW / 2, 350, 66, hexc('#ffffff'), a)
            atext(ctx, l2, FW / 2, 450, 72, hexc('#ffd27a'), sstep(0.9, 1.15, k) * a)

# ------------------------------------------------------------------ 4. November nights: painting
def scene_paint(ctx, t, cache):
    k = t - PAINT
    shed_room(ctx, t, 'NOV', night=True)
    x, gy, s = SHED_B
    draw_bike(ctx, x, gy, s, set(), paint=0.0, chalk=True, rust_frame=False, a=0.35)  # empty outline left on the wall
    lamp = (720, 700)
    line(ctx, [(lamp[0], 0), lamp], 3, hexc('#2a2420')); circle(ctx, lamp[0], lamp[1] + 10, 18, hexc('#fff3c4'))
    warmglow(ctx, lamp[0], lamp[1] + 300, 700, 0.22)
    bx, bgy, bs = 600, 1440, 110
    p = clamp((k - 0.2) / 1.9)
    draw_bike(ctx, bx, bgy, bs, {'fw', 'bw', 'chain', 'seat'}, paint=p, bell=k > 1.6)
    # paint can
    rrect(ctx, 830, 1440 - 80, 70, 80, 8, hexc('#9aa3b5')); rect(ctx, 830, 1360, 70, 16, YEL)
    g = bike_geo(bx, bgy, bs); x0 = g['RH'][0] - g['r']; x1 = g['FH'][0] + g['r']
    brush = (lerp(x0, x1, p), lerp(g['ST'][1], g['BB'][1], 0.5 + 0.4 * math.sin(k * 9)))
    b = bro(lerp(340, 430, p), 1440, 56, 1, pose=dict(KNEEL), mouth='o' if 0.9 < k < 1.3 else 'flat', brow='flat', eyes_closed=0.9 < k < 1.3)
    b['fa_t'] = (brush[0] - 10, brush[1])
    def bandaid(ctx, sk):
        h = sk['hand_f']; ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(0.5); rrect(ctx, -9, -4, 18, 8, 3, hexc('#f2c9a0')); ctx.restore()
        line(ctx, [h, (h[0] + 26, h[1] - 6)], 5, hexc('#8a5a32')); rect(ctx, h[0] + 24, h[1] - 12, 14, 12, YEL)
    b['front'] = bandaid
    draw_figure(ctx, b)

def paint_text(ctx, t):
    captions(ctx, t, "11 MONTHS. NO MONEY.", "JUST HIS TWO HANDS.", PAINT + 0.1, PAINT + 0.8, BDAY - 0.5)

# ------------------------------------------------------------------ 5. her birthday
def porch(ctx, t):
    FL = 1440
    vgrad(ctx, 0, FL, hexc('#ffd9a8'), hexc('#fff1dc'))
    rect(ctx, -20, 760, 520, FL - 760, hexc('#e6cfc4')); ctx.new_path(); ctx.move_to(-60, 770); ctx.line_to(240, 630); ctx.line_to(540, 770); ctx.close_path(); setc(ctx, hexc('#8e3b2a')); ctx.fill()
    for j in range(8):    # bunting
        bx = 20 + j * 60; ctx.new_path(); ctx.move_to(bx, 800); ctx.line_to(bx + 50, 800); ctx.line_to(bx + 25, 840); ctx.close_path(); setc(ctx, hexc(['#e85d8a', '#ffc93c', '#3d7cc4', '#2ec4b6'][j % 4])); ctx.fill()
    line(ctx, [(10, 800), (500, 800)], 3, hexc('#5a3a32'))
    rect(ctx, 0, FL, FW, FH - FL, hexc('#79b85a')); rect(ctx, 500, FL - 4, FW, 30, hexc('#c9bfae'))
    circle(ctx, 900, 860, 70, hexc('#fff3c4'), 0.9); glow(ctx, 900, 860, 220, hexc('#fff3c4'), 0.35)
    for x in (820, 1010): rect(ctx, x - 12, FL - 200, 24, 200, hexc('#7a5a3a')); circle(ctx, x, FL - 240, 80, hexc('#4aa855'))

def scene_bday(ctx, t, cache):
    FL = 1440
    k = t - BDAY
    porch(ctx, t)
    # door opens
    o = sstep(DOOR - BDAY, DOOR - BDAY + 0.3, k)
    rect(ctx, 200, FL - 260, 140, 260, hexc('#2a1e16')); rect(ctx, 200, FL - 260, 140 * (1 - 0.85 * o), 260, hexc('#5a3a28'))
    # the bike with a bow, and a balloon
    BX = 610; s = 1.35 * 42
    g = draw_bike(ctx, BX, FL, s, {'fw', 'bw', 'chain', 'seat'}, paint=1.0, bell=True, bow=1.0)
    bal = (g['SEAT'][0] - 30 + 5 * math.sin(t * 1.5), g['BAR'][1] - 270)
    line(ctx, [g['SEAT'], (bal[0], bal[1] + 46)], 2, hexc('#5a5a5a'))
    ctx.new_path(); ctx.save(); ctx.translate(*bal); ctx.scale(36, 46); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#e85d8a')); ctx.fill()
    circle(ctx, bal[0] - 12, bal[1] - 18, 8, hexc('#ffffff'), 0.5)
    atext(ctx, "7", bal[0], bal[1] + 17, 48, hexc('#ffffff'))
    # brother waits behind the bike, then gets hugged
    bx = 800 if k < HUG - BDAY else lerp(800, 760, sstep(HUG - BDAY, HUG - BDAY + 0.3, k))
    b = bro(bx, FL, 56, -1, pose=dict(STAND), mouth='smile', brow='up')
    if k < HUG - BDAY: b['fa_t'] = (lambda sk: (g['SEAT'][0] + 0.2 * s, g['SEAT'][1] - 4)) if False else (lambda sk: (sk['sh'][0] - 0.6 * sk['u'], sk['sh'][1] + 1.2 * sk['u']))
    if k > HUG - BDAY: b['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * sk['u'], sk['sh'][1] + 0.55 * sk['u'])); b['eyes_closed'] = True
    bsk = draw_figure(ctx, alive(b, t, 0.5)); cache['bro'] = bsk
    # sister comes out in pyjamas
    if k > DOOR - BDAY + 0.1:
        kk = k - (DOOR - BDAY + 0.1)
        sx = kf(kk, [(0, 280), (0.6, 420)])
        if k > HUG - BDAY: sx = kf(k, [(HUG - BDAY, 420), (HUG - BDAY + 0.45, 700)])
        hop = abs(math.sin((k - 0.9) * 7)) * 26 if 1.0 < k < 2.6 else 0
        d = sis(sx, FL - hop, 44, 1, pose=walk_pose(t * 7, amp=0.7) if kk < 0.6 or HUG - BDAY < k < HUG - BDAY + 0.45 else dict(STAND),
                mouth='o' if k < 2.6 else 'smile', brow='up')
        if 0.8 < k < 2.6 and k < HUG - BDAY:
            d['fa_t'] = (lambda sk: (sk['head'][0] + 0.45 * sk['u'], sk['head'][1] + 0.35 * sk['u'])); d['ba_t'] = (lambda sk: (sk['head'][0] - 0.1 * sk['u'], sk['head'][1] + 0.4 * sk['u']))
        if k > HUG - BDAY + 0.45:
            d['fa_t'] = (lambda sk: (bsk['sh'][0] + 0.1 * bsk['u'], bsk['sh'][1] + 0.4 * bsk['u'])); d['ba_t'] = (lambda sk: (sk['sh'][0] + 0.9 * sk['u'], sk['sh'][1] + 0.1 * sk['u']))
            d['eyes_closed'] = True; d['pose'] = dict(STAND, lean=0.12)
        ssk = draw_figure(ctx, alive(d, t, 0.2)); cache['sis'] = ssk
        if 1.0 < k < 2.6:
            for j in range(10):
                ph = ((k - 1.0) * 0.6 + j / 10) % 1
                star(ctx, ssk['head'][0] + math.cos(j * 0.63) * 120 * ph, ssk['head'][1] - 60 + math.sin(j * 0.63) * 90 * ph, 9 * (1 - ph), hexc('#ffe27a'), 1 - ph)
        if k > HUG - BDAY + 0.5:
            for j in range(5):
                ph = ((k - HUG + BDAY) * 0.45 + j / 5) % 1
                heart(ctx, 730 + 30 * math.sin(j * 2 + ph * 4), bsk['head'][1] - 60 - ph * 160, 16, hexc('#ff6b8b'), 1 - ph)

def bday_bubbles(ctx, t, cache):
    k = t - BDAY
    if 'sis' in cache and 1.0 < k < 2.5:
        sk = cache['sis']; bubble(ctx, sk['head'][0] + 20, sk['head'][1] - 50, ["FOR ME?!"], sstep(1.0, 1.15, k) * (1 - sstep(2.3, 2.5, k)), fs=46)
    if 'bro' in cache and 2.6 < k < HUG - BDAY:
        sk = cache['bro']; bubble(ctx, sk['head'][0], sk['head'][1] - 50, ["Built it myself."], sstep(2.6, 2.75, k) * (1 - sstep(HUG - BDAY - 0.2, HUG - BDAY, k)), fs=44)

def bday_text(ctx, t):
    label(ctx, "DECEMBER", FW / 2, 230, 44, '#fff3d0', sstep(BDAY, BDAY + 0.25, t) * (1 - sstep(RIDE - 0.3, RIDE, t)), bg='#8e1b2a')
    captions(ctx, t, "HER 7TH BIRTHDAY...", "11 MONTHS IN ONE BOW.", BDAY + 0.1, BDAY + 1.0, RIDE - 0.45)

# ------------------------------------------------------------------ 6. this time she rides
STREET_KIDS = [(0.0, '#f08a24', ('short', hexc('#3a2418'))), (0.7, '#3d7cc4', ('pony', hexc('#d9a441'))), (1.6, '#9b5de5', ('short', hexc('#6a3e1e')))]

def street(ctx, t):
    FL = 1440
    vgrad(ctx, 0, FL, hexc('#8fcdf5'), hexc('#e2f4ff'))
    cloud(ctx, 250, 760, 1.1, 0.9); cloud(ctx, 820, 700, 0.9, 0.8)
    # her house with THE window, now empty and warm
    rect(ctx, 80, 780, 520, 520, hexc('#c96b5a')); ctx.new_path(); ctx.move_to(40, 790); ctx.line_to(340, 640); ctx.line_to(640, 790); ctx.close_path(); setc(ctx, hexc('#5a3a32')); ctx.fill()
    rect(ctx, 150, 870, 260, 200, hexc('#f4ede0')); rect(ctx, 165, 885, 230, 170, hexc('#ffe9b0'))
    rect(ctx, 276, 885, 8, 170, hexc('#f4ede0')); rect(ctx, 165, 966, 230, 8, hexc('#f4ede0'))
    rect(ctx, 460, 1080, 100, 220, hexc('#5a3a28'))
    rect(ctx, 760, 900, 360, 400, hexc('#6b8fc9')); ctx.new_path(); ctx.move_to(730, 910); ctx.line_to(940, 790); ctx.line_to(1150, 910); ctx.close_path(); setc(ctx, hexc('#3a4a6a')); ctx.fill()
    rect(ctx, 820, 980, 120, 110, hexc('#fff3c4'), 0.85)
    rect(ctx, 0, 1300, FW, 40, hexc('#7fbf6a')); rect(ctx, 0, 1340, FW, FH - 1340, hexc('#6c6f7a'))
    for i in range(7): rect(ctx, 30 + i * 160, 1600, 90, 10, hexc('#f2f2f2'), 0.8)

def scene_ride(ctx, t, cache):
    k = t - RIDE
    street(ctx, t)
    # other kids loop past on the far side
    for (t0, coat, hair) in STREET_KIDS:
        x = ((k - t0) * 260) % 1500 - 200
        street_kid(ctx, x, 1400, 26, t * 8 + t0, coat, hair, f=1, a=0.95)
    FL = 1500
    sx = kf(k, [(0, -160), (STOP - RIDE, 470)])
    moving = k < STOP - RIDE
    ang = t * 7 if moving else (STOP - RIDE + RIDE) * 7
    # brother runs alongside, then stops, hands on knees, laughing
    bxp = kf(k, [(0, -260), (STOP - RIDE + 0.5, 690)])
    running = k < STOP - RIDE + 0.5
    b = bro(bxp, FL, 56, 1 if running else -1, pose=run_pose(t * 7) if running else dict(STAND, lean=0.25 * (1 - sstep(STOP - RIDE + 1.3, STOP - RIDE + 2.0, k))), mouth='o' if running else 'smile', brow='up')
    if not running and k < STOP - RIDE + 1.6:
        b['fa_t'] = (lambda sk: (sk['hip'][0] - 0.35 * sk['u'], sk['hip'][1] + 0.6 * sk['u'])); b['ba_t'] = (lambda sk: (sk['hip'][0] - 0.2 * sk['u'], sk['hip'][1] + 0.6 * sk['u']))
    elif not running:
        b['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * sk['u'], sk['sh'][1] - 1.2 * sk['u']))     # high five / wave
    bsk = draw_figure(ctx, alive(b, t, 0.4)); cache['bro'] = bsk
    if running: sweat(ctx, bsk, t)
    rings = [STOP - RIDE + 0.4, STOP - RIDE + 1.7, STOP - RIDE + 3.2]
    ring = any(0 < k - r < 0.35 for r in rings)
    ssk = rider(ctx, sx, FL, 44, ang, ring=ring)
    cache['sis'] = ssk
    for r in rings:
        if 0 < k - r < 0.8:
            q = (k - r) / 0.8; B = bike_geo(sx, FL, 1.35 * 44)['BAR']; bx_, by_ = B[0] + 10, B[1] - 10
            for j in range(3):
                ctx.new_path(); ctx.arc(bx_, by_, 18 + j * 16 + 30 * q, -1.1, 0.5); ctx.set_line_width(4); setc(ctx, hexc('#ffd27a'), 1 - q); ctx.stroke()
    if k > STOP - RIDE + 0.8:
        for j in range(6):
            ph = ((k - STOP + RIDE) * 0.35 + j / 6) % 1
            heart(ctx, 580 + 70 * math.sin(j * 1.9 + ph * 3), 1240 - ph * 260, 16, hexc('#ff6b8b'), (1 - ph) * 0.9)

def ride_text(ctx, t):
    captions(ctx, t, "THIS TIME...", "SHE WASN'T AT THE WINDOW.", RIDE + 0.1, RIDE + 0.7, THESIS - 0.5)
    if t > THESIS - 0.1:
        thesis(ctx, t, THESIS, "LOVE ISN'T BOUGHT.", "IT'S BUILT,", "ONE PIECE AT A TIME.", "Tag the sibling who built you something.")

# ------------------------------------------------------------------ frame
# per scene: (start, end, zoom, centre x, source ground y, screen ground y)
SHOTS = [(0, HOOK_END, 1.45, 560, 1440, 1580), (HOOK_END, PAINT, 1.45, 520, 1400, 1580), (PAINT, BDAY, 1.4, 600, 1440, 1580),
         (BDAY, RIDE, 1.5, 520, 1440, 1580), (RIDE, TOTAL, 1.35, 540, 1500, 1600)]

def frame(ctx, t, cache):
    ctx.set_source_rgb(0.02, 0.02, 0.05); ctx.paint()
    for (t0, t1, z, cx, gy, GY) in SHOTS:
        if t0 <= t < t1: break
    if t0 == HOOK_END:      # montage: shed shots use their own floor
        for (m0, *_r) in MONT:
            if m0 + CHORE <= t < m0 + SEG: z, cx, gy = 1.3, 560, 1440
        k = 0.0
    else:
        k = clamp((t - t0) / (t1 - t0))
    z = z * (1 + 0.035 * eio(k))
    ctx.save(); ctx.translate(FW / 2, GY); ctx.scale(z, z); ctx.translate(-cx, -gy)
    if t < HOOK_END: scene_hook(ctx, t, cache)
    elif t < PAINT: montage(ctx, t, cache)
    elif t < BDAY: scene_paint(ctx, t, cache)
    elif t < RIDE: scene_bday(ctx, t, cache)
    else: scene_ride(ctx, t, cache)
    ctx.restore()
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - gy) * z + GY)
    # bubbles in screen space
    if t < HOOK_END and 'bro' in cache and t > 3.1:
        sk = cache['bro']; X, Y = M(*sk['head'])
        bubble(ctx, X - 20, Y - 60, ["I'll build her one."], sstep(3.1, 3.3, t) * (1 - sstep(HOOK_END - 0.2, HOOK_END, t)), fs=42, thought=True)
    if BDAY <= t < RIDE:
        sc = {}
        for kk in ('sis', 'bro'):
            if kk in cache:
                d = dict(cache[kk]); d['head'] = M(*cache[kk]['head']); sc[kk] = d
        bday_bubbles(ctx, t, sc)
    # caption band
    BH = 640 + 120 * sstep(THESIS, THESIS + 0.6, t)
    gr = cairo.LinearGradient(0, 0, 0, BH); gr.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.9); gr.add_color_stop_rgba(0.75, 0.02, 0.02, 0.05, 0.7); gr.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0)
    ctx.new_path(); ctx.rectangle(0, 0, FW, BH); ctx.set_source(gr); ctx.fill()
    if t < HOOK_END: hook_text(ctx, t)
    elif t < PAINT: montage_text(ctx, t)
    elif t < BDAY: paint_text(ctx, t)
    elif t < RIDE: bday_text(ctx, t)
    else: ride_text(ctx, t)
    vignette(ctx, 0.4)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
