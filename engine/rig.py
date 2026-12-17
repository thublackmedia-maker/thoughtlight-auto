import math, random
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
FONT = "Poppins"

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def lerp(a, b, t): return a + (b - a) * t
def sstep(a, b, t):
    if b == a: return 1.0 if t >= b else 0.0
    x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x)
def eio(x): x = clamp(x); return 0.5 - 0.5 * math.cos(math.pi * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def lerp2(p, q, t): return (lerp(p[0], q[0], t), lerp(p[1], q[1], t))

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def mixc(c1, c2, t): return tuple(lerp(a, b, t) for a, b in zip(c1, c2))

def setc(ctx, c, a=None):
    if a is None: ctx.set_source_rgba(*c)
    else: ctx.set_source_rgba(c[0], c[1], c[2], c[3] * a)

# ---------------- poses ----------------
STAND = dict(lean=0.0, head=0.0, bl=(-0.08, 0.05), fl=(0.08, 0.05), ba=(-0.12, 0.2), fa=(0.12, 0.25))

def lerp_pose(p, q, t):
    out = {}
    for k in p:
        a, b = p[k], q[k]
        out[k] = tuple(lerp(x, y, t) for x, y in zip(a, b)) if isinstance(a, tuple) else lerp(a, b, t)
    return out

def walk_pose(ph, amp=1.0, climb=0.0, lean=0.08, arms=True):
    def leg(p):
        th = amp * 0.42 * math.sin(p) + climb * 0.35 * max(0, math.sin(p))
        kn = 0.08 + (amp * 0.75 + climb * 0.6) * max(0, math.cos(p)) ** 1.4
        return (th, kn)
    bl, fl = leg(ph), leg(ph + math.pi)
    ba = (-0.38 * amp * math.sin(ph + math.pi), 0.35)
    fa = (-0.38 * amp * math.sin(ph), 0.35)
    return dict(lean=lean + climb * 0.12, head=0.0, bl=bl, fl=fl, ba=ba, fa=fa)

def run_pose(ph):
    p = walk_pose(ph, amp=1.5, lean=0.25)
    p['ba'] = (-0.9 * math.sin(ph + math.pi), 1.3); p['fa'] = (-0.9 * math.sin(ph), 1.3)
    return p

# ---------------- skeleton ----------------
L = dict(th=0.95, sh=0.95, to=1.15, nk=0.16, hr=0.45, ua=0.78, fa=0.74)

def dirv(a, f): return (f * math.sin(a), math.cos(a))

def ik(o, t, l1, l2, f, bend=1):
    dx, dy = t[0] - o[0], t[1] - o[1]
    d = math.hypot(dx, dy); d = clamp(d, 1e-3, (l1 + l2) * 0.999)
    a = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    base = math.atan2(dy, dx)
    e1 = (o[0] + l1 * math.cos(base + a), o[1] + l1 * math.sin(base + a))
    e2 = (o[0] + l1 * math.cos(base - a), o[1] + l1 * math.sin(base - a))
    # bend=1 -> elbow lower/back (behind facing); choose elbow with smaller f*x (behind) on ties choose lower
    s1 = e1[1] - f * e1[0] * 0.5; s2 = e2[1] - f * e2[0] * 0.5
    e = e1 if (s1 > s2) == (bend == 1) else e2
    hx = (t[0] - o[0]); hy = (t[1] - o[1]); dd = math.hypot(hx, hy)
    if dd > (l1 + l2) * 0.999:
        t = (o[0] + hx / dd * d, o[1] + hy / dd * d)
    return e, t

def skeleton(fig):
    u = fig['u']; f = fig['f']; P = fig['pose']
    hrf = fig.get('headr', 1.0)
    legs = {}
    lk = fig.get('legk', 1.0); tk = fig.get('tok', 1.0)
    for k in ('bl', 'fl'):
        th, kn = P[k]
        kp = tuple(u * lk * L['th'] * c for c in dirv(th, f))
        fp = (kp[0] + u * lk * L['sh'] * dirv(th - kn, f)[0], kp[1] + u * lk * L['sh'] * dirv(th - kn, f)[1])
        legs[k] = (kp, fp)
    if fig.get('hip') is not None:
        hx, hy = fig['hip']
    else:
        slope = fig.get('slope', 0.0)
        low = max(max(p[1] - slope * p[0] for p in legs[k]) for k in legs)
        hx = fig['x']; hy = fig['ground'] - low
    hip = (hx, hy)
    sk = dict(hip=hip, u=u, f=f)
    for k in legs:
        kp, fp = legs[k]
        sk[k] = ((hx + kp[0], hy + kp[1]), (hx + fp[0], hy + fp[1]))
    lean = P['lean']
    sh = (hx + u * tk * L['to'] * f * math.sin(lean), hy - u * tk * L['to'] * math.cos(lean))
    sk['sh'] = sh
    ha = lean + P['head']
    hr = u * L['hr'] * hrf
    sk['hr'] = hr
    sk['head'] = (sh[0] + (u * L['nk'] + hr) * f * math.sin(ha), sh[1] - (u * L['nk'] + hr) * math.cos(ha))
    sk['ha'] = ha
    sk['eye'] = (sk['head'][0] + f * hr * 0.5, sk['head'][1] - hr * 0.08)
    return sk

def arm_points(sk, P, key, target, fig):
    u, f = sk['u'], sk['f']; sh = sk['sh']
    l1, l2 = u * L['ua'], u * L['fa']
    if target is not None:
        t = target(sk) if callable(target) else target
        e, h = ik(sh, t, l1, l2, f, fig.get(key + '_bend', 1))
        return e, h
    s, el = P[key]
    e = (sh[0] + l1 * dirv(s, f)[0], sh[1] + l1 * dirv(s, f)[1])
    h = (e[0] + l2 * dirv(s + el, f)[0], e[1] + l2 * dirv(s + el, f)[1])
    return e, h

def line(ctx, pts, w, col, alpha=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(w); setc(ctx, col, alpha)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def circle(ctx, x, y, r, col, alpha=1.0):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); setc(ctx, col, alpha); ctx.fill()

BODY = hexc('#15171e'); BODY_B = hexc('#30354a')
HEAD = hexc('#3d86f0'); HEAD_O = hexc('#1c4ea6')
VEST = hexc('#f08a24'); STRIP = hexc('#f6f1d0')
SOLE = hexc('#f2f2f2')

def draw_figure(ctx, fig):
    P = fig['pose']; sk = skeleton(fig)
    u, f = sk['u'], sk['f']; a = fig.get('alpha', 1.0)
    lw = 0.22 * u
    ta = fig.get('ba_t'); tf = fig.get('fa_t')
    eb, hb = arm_points(sk, P, 'ba', ta, fig)
    ef, hf = arm_points(sk, P, 'fa', tf, fig)
    sk['hand_b'] = hb; sk['hand_f'] = hf
    body = fig.get('body', BODY); bodyb = fig.get('bodyb', BODY_B)

    def leg(k, col):
        kp, fp = sk[k]
        line(ctx, [sk['hip'], kp, fp], lw, col, a)
        # foot
        line(ctx, [fp, (fp[0] + f * 0.26 * u, fp[1])], 0.2 * u, col, a)
        line(ctx, [(fp[0] - f * 0.04 * u, fp[1] + 0.1 * u), (fp[0] + f * 0.3 * u, fp[1] + 0.1 * u)], 0.06 * u, SOLE, a)

    def arm(e, h, col):
        line(ctx, [sk['sh'], e, h], lw * 0.95, col, a)
        circle(ctx, h[0], h[1], 0.13 * u, col, a)

    if fig.get('back'): fig['back'](ctx, sk)
    leg('bl', bodyb)
    if not fig.get('hide_ba'): arm(eb, hb, bodyb)
    if fig.get('behind'): fig['behind'](ctx, sk)
    # gown
    if fig.get('gown'):
        sh, hip = sk['sh'], sk['hip']
        kb, kf = sk['bl'][0], sk['fl'][0]
        bottom_y = max(kb[1], kf[1]) + 0.25 * u
        ctx.move_to(sh[0] - 0.28 * u, sh[1] - 0.05 * u); ctx.line_to(sh[0] + 0.28 * u, sh[1] - 0.05 * u)
        ctx.line_to(max(kb[0], kf[0]) + 0.35 * u, bottom_y); ctx.line_to(min(kb[0], kf[0]) - 0.35 * u, bottom_y)
        ctx.close_path(); setc(ctx, hexc('#0d0f16'), a); ctx.fill()
        # stole
        line(ctx, [(sh[0] + f * 0.12 * u, sh[1] + 0.02 * u), (lerp(sh[0], hip[0], 0.9) + f * 0.16 * u, lerp(sh[1], hip[1], 0.9))], 0.12 * u, hexc('#e3b23c'), a)
    coat = fig.get('coat')
    if coat:
        sh, hip = sk['sh'], sk['hip']
        kb, kf = sk['bl'][0], sk['fl'][0]
        if fig.get('skirt', True):
            bottom_y = max(kb[1], kf[1]) + fig.get('skirt_len', 0.15) * u
            ctx.new_path()
            ctx.move_to(hip[0] - 0.24 * u, hip[1] - 0.25 * u); ctx.line_to(hip[0] + 0.24 * u, hip[1] - 0.25 * u)
            ctx.line_to(max(kb[0], kf[0], hip[0]) + 0.32 * u, bottom_y); ctx.line_to(min(kb[0], kf[0], hip[0]) - 0.32 * u, bottom_y)
            ctx.close_path(); setc(ctx, mixc(coat, hexc('#000000'), 0.12), a); ctx.fill()
        line(ctx, [hip, sh], 0.5 * u, coat, a)
        # collar
        line(ctx, [lerp2(hip, sh, 0.92), (sh[0] + f * 0.14 * u, sh[1] + 0.12 * u)], 0.12 * u, mixc(coat, hexc('#000000'), 0.25), a)
        nb, nc = fig.get('buttons', (0, 0))
        cur = fig.get('btn_anim')
        bpts = []
        for i in range(nb):
            k = 0.18 + 0.68 * i / max(1, nb - 1)
            p = lerp2(hip, sh, k)
            bp = (p[0] + f * 0.2 * u, p[1])
            bpts.append(bp)
            if i < nc:
                circle(ctx, bp[0], bp[1], 0.075 * u, hexc('#f3e6c8'), a)
                ctx.new_path(); ctx.arc(bp[0], bp[1], 0.075 * u, 0, 6.3); ctx.set_line_width(0.025 * u); setc(ctx, hexc('#3a2a1a'), a); ctx.stroke()
            else:
                op = (bp[0] - f * 0.03 * u, bp[1] + 0.02 * u)
                ctx.new_path(); ctx.arc(op[0], op[1], 0.07 * u, 0, 6.3); ctx.set_line_width(0.03 * u); setc(ctx, hexc('#f3e6c8'), a * 0.9); ctx.stroke()
        sk['buttons'] = bpts
    else:
        line(ctx, [sk['hip'], sk['sh']], 0.3 * u, body, a)
    if fig.get('vest'):
        p1 = lerp2(sk['hip'], sk['sh'], 0.08); p2 = lerp2(sk['hip'], sk['sh'], 0.9)
        line(ctx, [p1, p2], 0.42 * u, VEST, a)
        q1 = lerp2(sk['hip'], sk['sh'], 0.45)
        nx, ny = (sk['sh'][1] - sk['hip'][1]), -(sk['sh'][0] - sk['hip'][0]); n = math.hypot(nx, ny)
        nx, ny = nx / n * 0.2 * u, ny / n * 0.2 * u
        line(ctx, [(q1[0] - nx, q1[1] - ny), (q1[0] + nx, q1[1] + ny)], 0.08 * u, STRIP, a)
    if not fig.get('hide_fl'): leg('fl', body)
    # head
    hx, hy = sk['head']; hr = sk['hr']
    if fig.get('age', 0) > 0:
        ag = fig['age']
        circle(ctx, hx - f * hr * 0.16, hy - hr * 0.04, hr * 1.06, hexc('#d4d8e0'), a * ag)
    hair = fig.get('hair')
    if hair and hair[0] == 'bun':
        circle(ctx, hx - f * hr * 0.78, hy - hr * 0.62, hr * 0.42, hair[1], a)
    if hair and hair[0] == 'pony':
        ctx.new_path(); ctx.save(); ctx.translate(hx - f * hr * 1.05, hy + hr * 0.05); ctx.rotate(f * 0.5); ctx.scale(0.55, 1.0)
        ctx.arc(0, 0, hr * 0.5, 0, 6.3); ctx.restore(); setc(ctx, hair[1], a); ctx.fill()
    circle(ctx, hx, hy, hr, fig.get('headc', HEAD), a)
    if hair:
        ctx.save(); ctx.new_path(); ctx.arc(hx, hy, hr, 0, 2 * math.pi); ctx.clip()
        if hair[0] in ('bun', 'pony'):
            circle(ctx, hx - f * hr * 0.55, hy - hr * 0.68, hr * 0.92, hair[1], a)
        else:
            circle(ctx, hx - f * hr * 0.68, hy - hr * 0.55, hr * 0.85, hair[1], a)
        ctx.restore()
    ctx.new_path(); ctx.arc(hx, hy, hr, 0, 2 * math.pi); ctx.set_line_width(0.06 * u); setc(ctx, HEAD_O, a); ctx.stroke()
    if fig.get('blush', 0) > 0:
        circle(ctx, hx + f * hr * 0.42, hy + hr * 0.22, hr * 0.17, hexc('#ff8fa3'), a * fig['blush'] * 0.8)
    ex0, ey0 = hx + f * hr * 0.5, hy - hr * 0.08
    dk = hexc('#0d1a33')
    br = fig.get('brow')
    if br:
        if br == 'sad': p1, p2 = (ex0 - f * hr * 0.17, ey0 - hr * 0.24), (ex0 + f * hr * 0.15, ey0 - hr * 0.36)
        elif br == 'up': p1, p2 = (ex0 - f * hr * 0.17, ey0 - hr * 0.36), (ex0 + f * hr * 0.15, ey0 - hr * 0.38)
        else: p1, p2 = (ex0 - f * hr * 0.17, ey0 - hr * 0.29), (ex0 + f * hr * 0.15, ey0 - hr * 0.29)
        line(ctx, [p1, p2], hr * 0.07, dk, a)
    mo = fig.get('mouth')
    if mo:
        mx, my = hx + f * hr * 0.58, hy + hr * 0.38
        w_ = hr * 0.16
        ctx.new_path()
        if mo == 'smile':
            ctx.move_to(mx - f * w_, my - hr * 0.04); ctx.curve_to(mx - f * w_ * 0.3, my + hr * 0.1, mx + f * w_ * 0.5, my + hr * 0.06, mx + f * w_, my - hr * 0.06)
        elif mo == 'sad':
            ctx.move_to(mx - f * w_, my + hr * 0.05); ctx.curve_to(mx - f * w_ * 0.3, my - hr * 0.06, mx + f * w_ * 0.5, my - hr * 0.05, mx + f * w_, my + hr * 0.04)
        elif mo == 'o':
            ctx.arc(mx, my, hr * 0.07, 0, 6.3)
        else:
            ctx.move_to(mx - f * w_, my); ctx.line_to(mx + f * w_ * 0.8, my - hr * 0.01)
        ctx.set_line_width(hr * 0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, dk, a); ctx.stroke()
    # eye
    ex, ey = hx + f * hr * 0.5, hy - hr * 0.08
    if fig.get('eyes', True):
        if fig.get('eyes_closed'):
            line(ctx, [(ex - hr * 0.12, ey), (ex + hr * 0.12, ey + hr * 0.02)], hr * 0.08, hexc('#0d1a33'), a)
        else:
            ctx.save(); ctx.translate(ex, ey); ctx.scale(1, 1.5); ctx.arc(0, 0, hr * 0.085, 0, 2 * math.pi); ctx.restore()
            setc(ctx, hexc('#0d1a33'), a); ctx.fill()
    sk['eye'] = (ex, ey)
    if fig.get('glasses'):
        ctx.new_path(); ctx.arc(ex, ey, hr * 0.2, 0, 6.3); ctx.set_line_width(hr * 0.05); setc(ctx, hexc('#2a2a2a'), a); ctx.stroke()
        line(ctx, [(ex - f * hr * 0.2, ey), (ex - f * hr * 0.6, ey - hr * 0.05)], hr * 0.045, hexc('#2a2a2a'), a)
    hat = fig.get('hat')
    if hat == 'work':
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(f * sk['ha'] * 0.6)
        ctx.arc(0, -hr * 0.05, hr * 1.04, math.pi, 2 * math.pi); ctx.close_path(); setc(ctx, hexc('#24345e'), a); ctx.fill()
        line(ctx, [(0, -hr * 0.08), (f * hr * 1.55, -hr * 0.02)], hr * 0.2, hexc('#1a2647'), a)
        ctx.restore()
    elif hat == 'beanie':
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(f * sk['ha'] * 0.5)
        ctx.new_path(); ctx.arc(-f * hr * 0.05, -hr * 0.1, hr * 1.04, math.pi, 2 * math.pi); ctx.close_path(); setc(ctx, hexc('#2f6f6a'), a); ctx.fill()
        ctx.new_path(); ctx.rectangle(-hr * 1.1, -hr * 0.22, hr * 2.15, hr * 0.3); setc(ctx, hexc('#25534f'), a); ctx.fill()
        circle(ctx, -f * hr * 0.05, -hr * 1.18, hr * 0.22, hexc('#f2f2f2'), a)
        ctx.restore()
    elif hat == 'conical':
        ctx.save(); ctx.translate(hx, hy - hr * 0.55); ctx.rotate(f * sk['ha'] * 0.5)
        ctx.new_path(); ctx.move_to(-hr * 1.9, hr * 0.25); ctx.line_to(0, -hr * 1.05); ctx.line_to(hr * 1.9, hr * 0.25); ctx.close_path()
        setc(ctx, hexc('#e8d29a'), a); ctx.fill_preserve(); ctx.set_line_width(hr * 0.06); setc(ctx, hexc('#a88b4a'), a); ctx.stroke()
        for k in (0.35, 0.65): line(ctx, [(-hr * 1.9 * k, hr * 0.25 - (1 - k) * 0), (0, -hr * 1.05)], hr * 0.03, hexc('#c4a868'), a)
        ctx.restore()
    elif hat == 'grad':
        draw_mortar(ctx, hx, hy - hr * 0.95, hr, f, a)
    if fig.get('front_extra'): fig['front_extra'](ctx, sk)
    if not fig.get('hide_fa'): arm(ef, hf, body)
    if fig.get('front'): fig['front'](ctx, sk)
    return sk

def draw_mortar(ctx, x, y, hr, f, a=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.rectangle(-hr * 0.75, -hr * 0.05, hr * 1.5, hr * 0.42); setc(ctx, hexc('#0d0f16'), a); ctx.fill()
    ctx.move_to(-hr * 1.45, -hr * 0.05); ctx.line_to(0, -hr * 0.4); ctx.line_to(hr * 1.45, -hr * 0.05); ctx.line_to(0, hr * 0.25); ctx.close_path()
    setc(ctx, hexc('#191c27'), a); ctx.fill()
    line(ctx, [(0, -hr * 0.1), (-f * hr * 1.0, 0), (-f * hr * 1.05, hr * 0.75)], hr * 0.08, hexc('#e3b23c'), a)
    circle(ctx, -f * hr * 1.05, hr * 0.8, hr * 0.12, hexc('#e3b23c'), a)
    ctx.restore()

def draw_cylinder(ctx, c, ang, u, a=1.0, label=True):
    cx, cy = c
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    w, h = 0.95 * u, 2.0 * u
    def rr(x, y, w_, h_, r):
        ctx.new_sub_path()
        ctx.arc(x + w_ - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w_ - r, y + h_ - r, r, 0, math.pi / 2)
        ctx.arc(x + r, y + h_ - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    # collar & valve
    rr(-w * 0.32, -h / 2 - 0.42 * u, w * 0.64, 0.5 * u, 0.12 * u); setc(ctx, hexc('#8d949e'), a); ctx.fill()
    rr(-w * 0.18, -h / 2 - 0.32 * u, w * 0.36, 0.2 * u, 0.06 * u); setc(ctx, hexc('#2b2f38'), a); ctx.fill()
    rr(-w / 2, -h / 2, w, h, 0.4 * u); setc(ctx, hexc('#c8392b'), a); ctx.fill()
    rr(-w / 2 + 0.12 * u, -h / 2 + 0.25 * u, 0.16 * u, h - 0.5 * u, 0.08 * u); setc(ctx, hexc('#e8685a'), a); ctx.fill()
    ctx.rectangle(-w / 2, h * 0.18, w, 0.1 * u); setc(ctx, hexc('#8f2419'), a); ctx.fill()
    rr(-w / 2 + 0.06 * u, h / 2 - 0.12 * u, w - 0.12 * u, 0.2 * u, 0.06 * u); setc(ctx, hexc('#3a3d45'), a); ctx.fill()
    rr(-w / 2, -h / 2, w, h, 0.4 * u); ctx.set_line_width(0.06 * u); setc(ctx, hexc('#6e1a12'), a); ctx.stroke()
    if label:
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(0.34 * u)
        ex = ctx.text_extents("GAS"); ctx.move_to(-ex[2] / 2 - ex[0] + 0.05 * u, -0.1 * u)
        setc(ctx, hexc('#ffffff'), a * 0.92); ctx.show_text("GAS")
    ctx.restore()

def carry_geom(sk):
    """cylinder lying across back shoulder; returns (center, angle, grip_front, grip_back)"""
    u, f = sk['u'], sk['f']; sh = sk['sh']
    ang = -f * 1.15
    c = (sh[0] - f * 0.28 * u, sh[1] - 0.12 * u)
    def rot(px, py):
        ca, sa = math.cos(ang), math.sin(ang)
        return (c[0] + px * ca - py * sa, c[1] + px * sa + py * ca)
    gf = rot(0, 0.9 * u)
    gb = rot(-f * 0.35 * u, -0.6 * u)
    return c, ang, gf, gb

# ---------------- text ----------------
def text_center(ctx, s, x, y, size, col=(1, 1, 1, 1), alpha=1.0, weight=cairo.FONT_WEIGHT_BOLD, shadow=True, font=FONT):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight); ctx.set_font_size(size)
    ex = ctx.text_extents(s)
    tx = x - ex[2] / 2 - ex[0]
    if shadow:
        ctx.move_to(tx + size * 0.04, y + size * 0.05); setc(ctx, (0, 0, 0, 0.45), alpha); ctx.show_text(s)
    ctx.move_to(tx, y); setc(ctx, col, alpha); ctx.show_text(s)
    return ex

def bubble(ctx, tipx, tipy, lines, alpha, fs=40, thought=False, maxx=W - 30, minx=30):
    if alpha <= 0: return
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(fs)
    ws = [ctx.text_extents(l)[4] for l in lines]
    pad = fs * 0.6; lh = fs * 1.25
    bw = max(ws) + pad * 2; bh = lh * len(lines) + pad * 1.2
    pop = 0.85 + 0.15 * eout(alpha * 1.4)
    bx = clamp(tipx - bw / 2, minx, maxx - bw); by = tipy - 34 - bh
    ctx.save(); ctx.translate(tipx, tipy); ctx.scale(pop, pop); ctx.translate(-tipx, -tipy)
    r = fs * 0.55
    ctx.new_sub_path()
    ctx.arc(bx + bw - r, by + r, r, -math.pi / 2, 0); ctx.arc(bx + bw - r, by + bh - r, r, 0, math.pi / 2)
    if not thought:
        tx = clamp(tipx, bx + r + 20, bx + bw - r - 20)
        ctx.line_to(tx + 16, by + bh); ctx.line_to(tipx, tipy - 4); ctx.line_to(tx - 16, by + bh)
    ctx.arc(bx + r, by + bh - r, r, math.pi / 2, math.pi); ctx.arc(bx + r, by + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    setc(ctx, (1, 1, 1, 0.97), alpha); ctx.fill_preserve()
    ctx.set_line_width(4); setc(ctx, hexc('#1b2133'), alpha); ctx.stroke()
    if thought:
        for i, (dx, dy, rr) in enumerate([(0, 14, 11), (-6, -4, 7)]):
            pass
        cx = clamp(tipx, bx + 40, bx + bw - 40)
        for k, rr in enumerate([12, 8]):
            yy = by + bh + 16 + k * 22; xx = lerp(cx, tipx, (k + 1) / 3)
            ctx.arc(xx, yy, rr, 0, 2 * math.pi); setc(ctx, (1, 1, 1, 0.97), alpha); ctx.fill_preserve()
            setc(ctx, hexc('#1b2133'), alpha); ctx.set_line_width(3); ctx.stroke()
    for i, l in enumerate(lines):
        ctx.move_to(bx + bw / 2 - ws[i] / 2, by + pad * 0.6 + lh * i + fs * 0.98)
        setc(ctx, hexc('#141826'), alpha); ctx.show_text(l)
    ctx.restore()

def heart(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0.35); ctx.curve_to(-1.1, -0.4, -0.5, -1.2, 0, -0.55); ctx.curve_to(0.5, -1.2, 1.1, -0.4, 0, 0.35)
    ctx.close_path(); setc(ctx, col, a); ctx.fill(); ctx.restore()

def tear_drops(ctx, sk, t, rate=2.2, a=1.0, seed=3):
    """falling tears from eye; t seconds since tears began"""
    ex, ey = sk['eye']; u = sk['u']; f = sk['f']
    n = int(t * rate) + 1
    for i in range(n):
        tt = t - i / rate
        if tt < 0 or tt > 1.1: continue
        x = ex + f * 0.05 * u + math.sin(i * 1.7) * 0.03 * u
        y = ey + 0.1 * u + tt * tt * 2.2 * u + tt * 0.3 * u
        al = a * (1 - sstep(0.8, 1.1, tt))
        ctx.save(); ctx.translate(x, y); ctx.scale(0.7, 1)
        ctx.move_to(0, -0.16 * u); ctx.curve_to(0.12 * u, 0, 0.1 * u, 0.12 * u, 0, 0.12 * u)
        ctx.curve_to(-0.1 * u, 0.12 * u, -0.12 * u, 0, 0, -0.16 * u)
        ctx.restore(); setc(ctx, hexc('#9fd3ff'), al); ctx.fill()

def sweat(ctx, sk, t, a=1.0):
    hx, hy = sk['head']; hr = sk['hr']; f = sk['f']
    ph = (t * 0.9) % 1.0
    x = hx - f * hr * 0.9; y = hy - hr * 0.6 + ph * hr * 0.8
    al = a * math.sin(math.pi * ph)
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -hr * 0.22); ctx.curve_to(hr * 0.15, 0, hr * 0.12, hr * 0.15, 0, hr * 0.15)
    ctx.curve_to(-hr * 0.12, hr * 0.15, -hr * 0.15, 0, 0, -hr * 0.22)
    ctx.restore(); setc(ctx, hexc('#bfe4ff'), al); ctx.fill()

def vgrad(ctx, y0, y1, c0, c1, x0=0, x1=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *c0); g.add_color_stop_rgba(1, *c1)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()

def glow(ctx, x, y, r, col, a):
    ctx.new_path(); g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()

def strata(ctx, y0, base='#3b4a86', seed=1):
    rnd = random.Random(seed)
    cols = ['#3b4a86', '#36457e', '#404f8c', '#334178', '#3a4883']
    y = y0; i = 0
    while y < H + 20:
        hgt = rnd.randint(70, 130)
        ctx.move_to(0, y)
        for x in range(0, W + 61, 60):
            ctx.line_to(x, y + 10 * math.sin(x * 0.012 + i * 1.7))
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
        setc(ctx, hexc(cols[i % len(cols)])); ctx.fill()
        y += hgt; i += 1

def mountains(ctx, base_y, col, peaks, snow=True, a=1.0):
    ctx.move_to(-20, base_y)
    for (x, y) in peaks: ctx.line_to(x, y)
    ctx.line_to(W + 20, base_y); ctx.close_path(); setc(ctx, col, a); ctx.fill()
    if snow:
        for i in range(1, len(peaks) - 1):
            x, y = peaks[i]
            if peaks[i - 1][1] > y and peaks[i + 1][1] > y:
                px, py = peaks[i - 1]; nx, ny = peaks[i + 1]
                k = 0.22
                ctx.move_to(lerp(x, px, k), lerp(y, py, k)); ctx.line_to(x, y); ctx.line_to(lerp(x, nx, k), lerp(y, ny, k))
                ctx.line_to(lerp(x, nx, k * 0.6), lerp(y, ny, k * 0.75)); ctx.line_to(x, lerp(y, ny, 0.1)); ctx.close_path()
                setc(ctx, (1, 1, 1, 0.92), a); ctx.fill()

def cloud(ctx, x, y, s, a=1.0, col=(1, 1, 1, 1)):
    for dx, dy, r in [(-0.9, 0.15, 0.5), (-0.3, -0.25, 0.65), (0.45, -0.05, 0.55), (0.95, 0.2, 0.4)]:
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); ctx.close_path()
    ctx.rectangle(x - 0.95 * s, y + 0.05 * s, 1.9 * s, 0.55 * s)
    setc(ctx, col, a); ctx.fill()
