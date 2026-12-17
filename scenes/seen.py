from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'sn', 15.0)
U = 58
TOPF = 860          # daughter's floor (top apartment)
BOTF = 1445         # mom's floor (bottom house)
MOMC = hexc('#c8607a'); DAUC = hexc('#e9a23b')
MSGS = [(0.3, "Did you eat today?"), (2.3, "Drive safe. Love you."), (4.2, "Happy birthday sweetie!!"), (6.0, "I made your favorite soup."),
        (7.8, "Coming home for Christmas?"), (9.6, "Call me when you can."), (12.3, "I miss you.")]
FLY = 0.9
DESK_PHONE = (700, TOPF - 96)
HEAP = [(828, 0.1), (900, -0.12), (976, 0.08), (860, -0.05), (940, 0.14), (900, -0.02), (872, 0.06)]

def heap_pos(i):
    x, r = HEAP[i]
    row = [0, 0, 0, 1, 1, 2, 3][i]
    return (x, TOPF - 22 - row * 34, r)

def msg_state(i, t):
    t0, s = MSGS[i]
    ph = (MOM_PHONE_GUESS[0], MOM_PHONE_GUESS[1])
    if t < t0: return None
    k = (t - t0) / FLY
    if k < 1:
        e = eio(k); x = lerp(ph[0], DESK_PHONE[0], e); y = lerp(ph[1] - 40, DESK_PHONE[1] - 90, e) - math.sin(e * math.pi) * 60
        return ('fly', x, y, 1.0, 0.0)
    if t < t0 + FLY + 0.55:
        return ('seen', DESK_PHONE[0], DESK_PHONE[1] - 90, 1.0, sstep(t0 + FLY + 0.05, t0 + FLY + 0.2, t))
    k = clamp((t - t0 - FLY - 0.55) / 0.45)
    hx, hy, r = heap_pos(i)
    return ('heap' if k >= 1 else 'fall', lerp(DESK_PHONE[0], hx, eio(k)), lerp(DESK_PHONE[1] - 90, hy, eio(k) ** 1.6), lerp(1.0, 0.42, k), 1.0, r * k)

MOM_PHONE_GUESS = (430, BOTF - 150)

def bubble_msg(ctx, x, y, s, sc, seen_a, rot=0.0, glowk=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(34)
    ex = ctx.text_extents(s); w = ex[4] + 44; h = 64
    if glowk > 0: glow(ctx, 0, 0, w * 0.8, hexc('#ffd27a'), 0.6 * glowk)
    rrect(ctx, -w / 2, -h / 2, w, h, 26, hexc('#ff7aa2'), a)
    ctx.new_path(); ctx.move_to(w / 2 - 30, h / 2 - 4); ctx.line_to(w / 2 + 6, h / 2 + 10); ctx.line_to(w / 2 - 12, h / 2 - 14); ctx.close_path(); setc(ctx, hexc('#ff7aa2'), a); ctx.fill()
    ctx.move_to(-ex[4] / 2, 12); ctx.text_path(s); setc(ctx, hexc('#ffffff'), a); ctx.fill()
    if seen_a > 0:
        ctx.set_font_size(26); ctx.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        e2 = ctx.text_extents("Seen"); ctx.move_to(w / 2 - e2[4], h / 2 + 34); ctx.text_path("Seen"); setc(ctx, hexc('#c9cfe6'), seen_a * a); ctx.fill()
    ctx.restore()

def top_room(ctx, t, dim):
    vgrad(ctx, -300, TOPF, hexc('#1b2346'), hexc('#26305c'), -300, 1400)
    # city window
    rect(ctx, 130, 500, 300, 270, hexc('#0a0f2a'))
    rnd = random.Random(4)
    for i in range(14):
        bx = 130 + i * 22; bh = rnd.uniform(60, 220)
        rect(ctx, bx, 770 - bh, 20, bh, hexc('#1a2350'))
        for j in range(int(bh // 22)):
            if rnd.random() < 0.45: rect(ctx, bx + 5, 770 - bh + 8 + j * 22, 6, 8, hexc('#ffd98a'), 0.8)
    rect(ctx, 120, 490, 320, 12, hexc('#3a3a52')); rect(ctx, 120, 768, 320, 14, hexc('#3a3a52')); rect(ctx, 276, 500, 8, 270, hexc('#3a3a52'))
    # wall calendar (days) — used for the silence
    rect(ctx, 840, 560, 120, 130, hexc('#f1ede4')); rect(ctx, 840, 560, 120, 34, hexc('#d1342f'))
    day = 'MON' if t < 14.6 else ('TUE' if t < 15.6 else ('WED' if t < 16.6 else 'THU'))
    atext(ctx, day, 900, 660, 44, hexc('#222634'))
    # desk + laptop + lamp
    rect(ctx, 520, TOPF - 70, 280, 14, hexc('#6b4a30')); rect(ctx, 530, TOPF - 56, 10, 56, hexc('#4a3226')); rect(ctx, 780, TOPF - 56, 10, 56, hexc('#4a3226'))
    rect(ctx, 600, TOPF - 128, 84, 56, hexc('#9aa3b5')); rect(ctx, 606, TOPF - 122, 72, 44, hexc('#bfe3ff') if t < 21 else hexc('#2a2f40'))
    rect(ctx, 590, TOPF - 74, 104, 6, hexc('#c5ccd8'))
    for k in range(min(5, int(t / 3))): rrect(ctx, 760 - k * 12, TOPF - 92, 12, 20, 3, hexc('#e8e2d6'))  # coffee cups pile up
    # chair
    rect(ctx, 450, TOPF - 64, 74, 10, hexc('#2d3550')); rect(ctx, 446, TOPF - 160, 10, 160, hexc('#2d3550'))
    rect(ctx, -300, TOPF, 1700, 6, hexc('#40486e'))
    vgrad(ctx, TOPF + 6, TOPF + 40, hexc('#2a2f4f'), hexc('#20253f'), -300, 1400)
    if dim > 0: rect(ctx, -300, 200, 1700, TOPF - 160, hexc('#05060f'), dim)

def gap_band(ctx, t):
    vgrad(ctx, TOPF + 40, BOTF - 440, hexc('#121628'), hexc('#0d1020'), -300, 1400)
    y = (TOPF + BOTF - 440) / 2 + 20
    for i in range(12): rect(ctx, i * 110 - (t * 60) % 110 - 50, y + 4, 60, 5, hexc('#e8d27a'), 0.35)
    rect(ctx, -300, y - 18, 1700, 2, hexc('#2c3150')); rect(ctx, -300, y + 26, 1700, 2, hexc('#2c3150'))
    label(ctx, "312 MILES AWAY", 540, y - 30, 30, '#c9cfe6', 0.85, bg='#0d1020')

def bot_room(ctx, t, dim, door_open):
    vgrad(ctx, BOTF - 440, BOTF, hexc('#2c2445'), hexc('#3a2e52'), -300, 1400)
    # window + moon
    rect(ctx, 700, BOTF - 420, 220, 200, hexc('#0b1030')); circle(ctx, 860, BOTF - 370, 26, hexc('#eef1ff'), 0.9)
    rect(ctx, 806, BOTF - 420, 8, 200, hexc('#4a3a52')); rect(ctx, 690, BOTF - 428, 240, 10, hexc('#4a3a52')); rect(ctx, 690, BOTF - 222, 240, 12, hexc('#4a3a52'))
    # year calendar
    yr = 2020 + min(6, sum(1 for (t0, s) in MSGS if t >= t0) - 1) if t >= 0.3 else 2020
    rect(ctx, 560, BOTF - 400, 96, 104, hexc('#f1ede4')); rect(ctx, 560, BOTF - 400, 96, 26, hexc('#d1342f'))
    atext(ctx, str(yr), 608, BOTF - 324, 34, hexc('#222634'))
    # stove + pot
    rect(ctx, 950, BOTF - 120, 120, 120, hexc('#d9d6ce')); rect(ctx, 950, BOTF - 126, 120, 8, hexc('#bdb8ad'))
    rrect(ctx, 972, BOTF - 176, 76, 50, 8, hexc('#7b8597')); rect(ctx, 962, BOTF - 180, 96, 8, hexc('#5c6578'))
    if t < 13.3 or t > 22:
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1
            circle(ctx, 990 + k * 18 + 8 * math.sin(t * 2 + k), BOTF - 190 - ph * 70, 6 + ph * 8, hexc('#dfe3ea'), 0.35 * (1 - ph))
    # door (left)
    rect(ctx, 36, BOTF - 290, 150, 290, hexc('#0d0f1c'))
    if door_open > 0: rect(ctx, 46, BOTF - 280, 130, 280, hexc('#ffd59a'), door_open)
    rect(ctx, 46, BOTF - 280, 130 * (1 - 0.82 * door_open), 280, hexc('#56392a'))
    # table + chairs
    rect(ctx, 360, BOTF - 120, 260, 14, hexc('#7a5536')); rect(ctx, 372, BOTF - 106, 10, 106, hexc('#5a3e28')); rect(ctx, 598, BOTF - 106, 10, 106, hexc('#5a3e28'))
    ctx.new_path(); ctx.save(); ctx.translate(560, BOTF - 124); ctx.scale(26, 6); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#e9e4da')); ctx.fill()
    rect(ctx, 250, BOTF - 64, 80, 10, hexc('#6b4a30')); rect(ctx, 246, BOTF - 190, 10, 190, hexc('#4a3226'))
    rect(ctx, -300, BOTF, 1700, 5, hexc('#5a4a6a'))
    vgrad(ctx, BOTF + 5, 2600, hexc('#2a2036'), hexc('#0c0a14'), -300, 1400)
    if dim > 0: rect(ctx, -300, BOTF - 440, 1700, 520, hexc('#05060f'), dim)

CAM = [(0, 1.0, 540, 960), (12.0, 1.0, 540, 960), (14.0, 1.08, 600, 760), (17.0, 1.12, 640, 760), (18.6, 1.0, 540, 960), (21.6, 1.08, 420, 1180),
       (25.0, 1.04, 470, 1150), (30.0, 1.0, 520, 1120)]
def campos(t):
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t <= t1:
            k = eio((t - t0) / (t1 - t0)); return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1:]

def frame(ctx, t, cache):
    z, cx, cy = campos(t)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    ctx.save(); ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    g = sstep(1.0, 12.0, t)
    top_dim = 0.55 * sstep(21.2, 21.8, t)
    bot_dim = 0.6 * sstep(13.2, 13.8, t) * (1 - sstep(19.2, 19.6, t))
    door = sstep(21.8, 22.2, t) * (1 - sstep(23.0, 23.4, t))
    top_room(ctx, t, top_dim)
    gap_band(ctx, t)
    bot_room(ctx, t, 0, door)
    post = []
    # ---------------- DAUGHTER (top) ----------------
    glance = 0.0
    for (t0, s) in MSGS:
        glance = max(glance, sstep(t0 + FLY - 0.1, t0 + FLY + 0.05, t) * (1 - sstep(t0 + FLY + 0.5, t0 + FLY + 0.7, t)))
    worry = 0.0
    for tc in (14.4, 15.4, 16.4):
        worry = max(worry, sstep(tc, tc + 0.15, t) * (1 - sstep(tc + 0.6, tc + 0.8, t)))
    if t < 18.6:
        dd = dict(x=0, ground=0, u=U, f=1, coat=DAUC, skirt=False, buttons=(0, 0), hair=('pony', BROWN), mouth='flat', brow='flat',
                  pose=dict(lean=0.12, head=0.2, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)))
        dd['hip'] = (500, TOPF - 70)
        typing = 4 * math.sin(t * 22)
        dd['fa_t'] = (lambda sk: (606 + typing, TOPF - 84)); dd['ba_t'] = (lambda sk: (630 - typing, TOPF - 82))
        look = max(glance, worry)
        if look > 0:
            dd['pose'] = dict(dd['pose'], head=lerp(0.2, 0.55, look), lean=lerp(0.12, 0.25, look))
            dd['fa_t'] = (lambda sk, l=look: (lerp(606, DESK_PHONE[0] - 6, l), lerp(TOPF - 84, DESK_PHONE[1] - 6, l)))
        if 13.6 < t: dd['brow'] = 'sad'; dd['mouth'] = 'o' if worry > 0.5 else 'flat'
        if 16.9 < t < 18.6:
            dd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * U, sk['sh'][1] + 0.1 * U)); dd['pose'] = dict(dd['pose'], head=0.4, lean=0.2)
            post.append(('tears', 'dau', t - 16.9))
        dsk = draw_figure(ctx, alive(dd, t, 1.3))
        cache['dsk'] = dsk
        if 16.9 < t < 18.6:
            h = dsk['hand_f']; rrect(ctx, h[0] - 8, h[1] - 22, 16, 26, 4, hexc('#14161f')); post.append(('pglow', h[0], h[1] - 10, 1.0))
    elif t < 21.4:
        # stands, calls
        dd = dict(x=560, ground=TOPF, u=U, f=1, coat=DAUC, skirt=False, buttons=(0, 0), hair=('pony', BROWN), mouth='o', brow='sad', pose=dict(STAND, lean=0.05))
        dd['fa_t'] = (lambda sk: (sk['head'][0] + 18, sk['head'][1] + 4) if 'head' in sk else (sk['sh'][0] + 20, sk['sh'][1] - 40))
        if t > 20.2: dd['mouth'] = mouthing(t) if t < 21.2 else 'smile'
        if t > 20.9: dd['pose'] = walk_pose(t * 5, amp=0.5); dd['x'] = kf(t, [(20.9, 560), (21.4, 760)])
        dsk = draw_figure(ctx, alive(dd, t, 1.3))
        h = dsk['hand_f']; rrect(ctx, h[0] - 7, h[1] - 18, 14, 24, 4, hexc('#14161f'))
        if 18.9 < t < 20.1:
            for k in range(3):
                ph = ((t - 18.9) * 1.5 + k / 3) % 1
                ctx.new_path(); ctx.arc(h[0], h[1], 20 + ph * 90, 0.3, 2.8); ctx.set_line_width(4); setc(ctx, hexc('#9fd3ff'), 0.7 * (1 - ph)); ctx.stroke()
        if 20.2 < t < 21.5: post.append(('bubble', dsk['head'], ["Mom? I'm coming home."], sstep(20.2, 20.35, t) * (1 - sstep(21.35, 21.5, t))))
        post.append(('tears', 'dau', t - 16.9))
    # ---------------- MOM (bottom) ----------------
    mom_present = t < 13.3 or t > 19.3
    if mom_present:
        sick = t > 19.3
        md = dict(x=0, ground=0, u=U, f=1, coat=MOMC, skirt=True, skirt_len=0.2, buttons=(0, 0), hair=('bun', mixc(BROWN, GREY, g)), glasses=g > 0.5,
                  mouth='smile', brow='flat', pose=dict(lean=0.1 + 0.15 * g, head=0.25, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.5, 0.6), fa=(0.7, 0.9)))
        md['hip'] = (300, BOTF - 70)
        if sick and t < 20.0:
            md = dict(x=kf(t, [(19.3, 900), (19.9, 360)]), ground=BOTF, u=U, f=-1, coat=hexc('#8a7fa8'), skirt=True, skirt_len=0.1, buttons=(0, 0),
                      hair=('bun', GREY), glasses=True, mouth='flat', brow='sad', pose=walk_pose(t * 3.5, amp=0.3))
            md['pose']['lean'] = 0.25
        else:
            sent = None
            for (t0, s) in MSGS:
                if t0 - 0.9 < t < t0 + FLY + 1.2: sent = t0
            phone_hand = (sent is not None) or (11.0 < t < 13.3)
            if phone_hand:
                md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * U, sk['sh'][1] + 0.35 * U)); md['ba_t'] = (lambda sk: (sk['sh'][0] + 0.6 * U, sk['sh'][1] + 0.45 * U))
            if sent is not None and t > sent + FLY + 0.2: md['mouth'] = 'flat'; md['brow'] = 'sad'
            if t > 9.0: md['brow'] = 'sad'
            if sick:
                md['coat'] = hexc('#8a7fa8'); md['hair'] = ('bun', GREY)
                md['fa_t'] = (lambda sk: (sk['head'][0] + 16, sk['head'][1] + 6) if 'head' in sk else (sk['sh'][0] + 20, sk['sh'][1] - 40)) if t < 21.6 else md.get('fa_t')
                if md['fa_t'] is None: del md['fa_t']
                md['mouth'] = 'o' if t < 20.4 else 'smile'; md['brow'] = 'up' if t > 20.4 else 'sad'
                if t > 22.9:
                    md['ba_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.0 * U)); md['fa_t'] = (lambda sk: (sk['sh'][0] + 0.85 * U, sk['sh'][1] - 0.1 * U))
        msk = draw_figure(ctx, alive(md, t, 0.5))
        cache['msk'] = msk
        if 'hip' in md and md.get('fa_t') and (t < 13.3):
            h = msk['hand_f']; rrect(ctx, h[0] - 8, h[1] - 22, 16, 26, 4, hexc('#14161f')); post.append(('pglow', h[0], h[1] - 10, 0.8))
            cache['mphone'] = (h[0], h[1] - 10)
        if sick and t > 20.0:
            # blanket
            ctx.new_path(); ctx.move_to(msk['sh'][0] - 30, msk['sh'][1] - 6); ctx.curve_to(msk['sh'][0] + 40, msk['sh'][1] - 10, msk['sh'][0] + 60, BOTF - 60, msk['sh'][0] + 40, BOTF - 30)
            ctx.line_to(msk['sh'][0] - 50, BOTF - 30); ctx.close_path(); setc(ctx, hexc('#9a8fbf'), 0.95); ctx.fill()
            if t > 22.9: post.append(('tears', 'mom', t - 22.9))
        if 11.0 < t < 12.3:
            h = msk['hand_f']
            post.append(('typing', h[0] + 40, h[1] - 70))
    else:
        # dark empty kitchen, phone face down on table
        rect(ctx, 520, BOTF - 126, 22, 6, hexc('#14161f'))
    if 19.0 < t < 20.1:
        # mom's phone ringing on the table
        post.append(('ring', 531, BOTF - 132, t))
    # daughter arrives at mom's (bottom)
    if t > 21.9:
        rx = kf(t, [(21.9, 110), (22.7, 420)])
        dd2 = dict(x=rx, ground=BOTF, u=U, f=-1 if t > 22.7 else 1, coat=DAUC, skirt=False, buttons=(0, 0), hair=('pony', BROWN), mouth='smile', brow='up',
                   pose=walk_pose(t * 5, amp=0.5) if t < 22.7 else dict(STAND, lean=0.2), alpha=clamp((rx - 110) / 60))
        if t < 22.7: dd2['f'] = 1
        if t > 22.7:
            dd2['f'] = -1
            dd2['fa_t'] = (lambda sk: (sk['sh'][0] - 0.95 * U, sk['sh'][1] + 0.05 * U)); dd2['ba_t'] = (lambda sk: (sk['sh'][0] - 0.85 * U, sk['sh'][1] - 0.1 * U))
        dsk2 = draw_figure(ctx, alive(dd2, t, 2.2))
        if t < 22.8:
            h = dsk2['hand_f']; rrect(ctx, h[0] - 16, h[1] - 6, 32, 26, 5, hexc('#c75b3a')); rect(ctx, h[0] - 18, h[1] - 10, 36, 6, hexc('#8a3b25'))
        else:
            rrect(ctx, 470, BOTF - 150, 36, 28, 5, hexc('#c75b3a')); rect(ctx, 468, BOTF - 154, 40, 6, hexc('#8a3b25'))
            for k in range(3):
                ph = (t * 0.8 + k / 3) % 1
                circle(ctx, 482 + k * 8, BOTF - 170 - ph * 50, 4 + ph * 6, hexc('#dfe3ea'), 0.4 * (1 - ph))
        if t > 23.0: post.append(('hearts', (430, BOTF - 300), t - 23.0))
    # ---------------- message bubbles ----------------
    mp = cache.get('mphone', MOM_PHONE_GUESS)
    for i, (t0, s) in enumerate(MSGS):
        st = msg_state(i, t)
        if st is None: continue
        if st[0] == 'fly':
            x = lerp(mp[0], DESK_PHONE[0], eio((t - t0) / FLY)); post.append(('msg', s, x, st[2], 1.0, 0.0, 0.0, 1.0))
        elif st[0] == 'seen':
            post.append(('msg', s, st[1], st[2], 1.0, st[4], 0.0, 1.0))
        else:
            gk = 0.0
            if 16.9 < t < 18.6: gk = sstep(17.0 + i * 0.2, 17.2 + i * 0.2, t)
            fa = 1.0
            if t > 21.0:
                fa = 1 - sstep(21.0 + i * 0.12, 21.5 + i * 0.12, t)
                if fa < 1: post.append(('heartpop', st[1], st[2], 1 - fa))
            if fa > 0: post.append(('msg', s, st[1], st[2], st[3], 1.0, st[5], fa, gk))
    ctx.restore()

    # ---------------- overlays (screen) ----------------
    for p in post:
        if p[0] == 'msg':
            _, s, x, y, sc, seen, rot, a = p[:8]; gk = p[8] if len(p) > 8 else 0.0
            X, Y = M(x, y); bubble_msg(ctx, X, Y, s, sc * z, seen, rot, gk, a)
        elif p[0] == 'pglow':
            X, Y = M(p[1], p[2]); glow(ctx, X, Y, 50 * z, hexc('#9fd3ff'), 0.6 * p[3]); rrect(ctx, X - 5 * z, Y - 9 * z, 10 * z, 16 * z, 2, hexc('#cfe9ff'), 0.9)
        elif p[0] == 'tears':
            sk = cache.get('dsk') if p[1] == 'dau' else cache.get('msk')
            if sk:
                ctx.save(); ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy); tear_drops(ctx, sk, p[2], rate=1.0); ctx.restore()
        elif p[0] == 'bubble':
            X, Y = M(*p[1]); bubble(ctx, X, Y - 30 * z, p[2], p[3], fs=40)
        elif p[0] == 'typing':
            X, Y = M(p[1], p[2]); rrect(ctx, X - 50, Y - 26, 100, 52, 24, hexc('#ff7aa2'), 0.95)
            for k in range(3): circle(ctx, X - 22 + k * 22, Y + 2 * math.sin(t * 10 + k), 7, hexc('#ffffff'), 0.5 + 0.5 * math.sin(t * 8 - k))
        elif p[0] == 'ring':
            X, Y = M(p[1], p[2]); glow(ctx, X, Y, 60, hexc('#9fd3ff'), 0.8)
            for k in range(2):
                ph = ((p[3] - 19.0) * 1.6 + k / 2) % 1
                ctx.new_path(); ctx.arc(X, Y, 14 + ph * 60, 0, 6.3); ctx.set_line_width(3); setc(ctx, hexc('#9fd3ff'), 0.8 * (1 - ph)); ctx.stroke()
        elif p[0] == 'hearts':
            for k in range(4):
                ph = (p[2] * 0.5 + k / 4) % 1
                X, Y = M(p[1][0] + k * 30, p[1][1] - ph * 160); heart(ctx, X, Y, 14 * z, hexc('#ff6b8b'), (1 - ph) * 0.9)
        elif p[0] == 'heartpop':
            X, Y = M(p[1], p[2] - p[3] * 90); heart(ctx, X, Y, 16 * z, hexc('#ff6b8b'), 1 - p[3])
    if bot_dim > 0:
        X0, Y0 = M(-300, BOTF - 440); X1, Y1 = M(1400, BOTF)
        ctx.new_path(); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); setc(ctx, hexc('#05060f'), bot_dim); ctx.fill()
    # captions
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.6, 25.2, t))
    atext(ctx, "SHE TEXTS YOU EVERY DAY...", FW / 2, 330, 64, hexc('#ffffff'), a1)
    a2 = sstep(1.5, 1.9, t) * (1 - sstep(13.3, 13.7, t))
    atext(ctx, "...YOU LEAVE HER ON SEEN.", FW / 2, 420, 64, hexc('#ffd27a'), a2)
    a3 = sstep(13.9, 14.3, t) * (1 - sstep(19.7, 20.1, t))
    atext(ctx, "UNTIL ONE DAY, SHE STOPPED.", FW / 2, 420, 64, hexc('#ff8a7a'), a3)
    if t > 25.0:
        thesis(ctx, t, 25.3, "SHE ALWAYS TEXTS FIRST.", "TODAY,", "TEXT HER BACK.", "Before you scroll on, text your mom.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
