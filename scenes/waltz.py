from kit import *

TOTAL = 30.0
DUR, ORDER, OFF = make_chunks(TOTAL, 'wz', 15.0)
U = 62
FLOOR = 1350
HIMC = hexc('#4f8a6a'); HERC = hexc('#9a7fc8')
FRAMES = [(430, 760), (540, 720), (650, 760), (760, 720)]
FADE_T = [5.0, 8.0, 10.9, 13.8]
DAYS = [(0.0, 'MONDAY'), (3.4, 'TUESDAY'), (6.6, 'WEDNESDAY'), (9.6, 'THAT NIGHT'), (11.8, 'THURSDAY')]

def frame_fade(i, t):
    f = sstep(FADE_T[i], FADE_T[i] + 0.6, t)
    back = sstep(17.6 + i * 0.35, 18.2 + i * 0.35, t)
    return f * (1 - back), back

def room(ctx, t, night):
    top = mixc(hexc('#2b3462'), hexc('#121838'), night); bot = mixc(hexc('#3a4475'), hexc('#1a2048'), night)
    vgrad(ctx, -600, FLOOR, top, bot, -700, 1800)
    rect(ctx, -700, FLOOR - 70, 2500, 70, hexc('#262d5a')); rect(ctx, -700, FLOOR - 72, 2500, 4, hexc('#454c7c'))
    # window with morning sun / night
    rect(ctx, 880, 600, 200, 250, mixc(hexc('#ffd8a0'), hexc('#0b1030'), night))
    if night > 0.5: circle(ctx, 1010, 660, 22, hexc('#eef1ff'), 0.85)
    else: circle(ctx, 1000, 700, 40, hexc('#fff1c8'), 0.9)
    rect(ctx, 976, 600, 8, 250, hexc('#3a2a40')); rect(ctx, 870, 590, 220, 12, hexc('#3a2a40')); rect(ctx, 870, 846, 220, 14, hexc('#3a2a40'))
    if night < 0.5:
        ctx.new_path(); ctx.move_to(880, 620); ctx.line_to(1080, 620); ctx.line_to(700, FLOOR); ctx.line_to(260, FLOOR); ctx.close_path()
        gr = cairo.LinearGradient(1000, 650, 500, FLOOR); gr.add_color_stop_rgba(0, 1, 0.9, 0.65, 0.22 * (1 - night)); gr.add_color_stop_rgba(1, 1, 0.9, 0.65, 0)
        ctx.set_source(gr); ctx.fill()
    vgrad(ctx, FLOOR, 2700, hexc('#2a2036'), hexc('#0c0a14'), -700, 1800); rect(ctx, -700, FLOOR, 2500, 4, hexc('#4a3a5a'))

def wall_frames(ctx, t):
    for i, (x, y) in enumerate(FRAMES):
        fd, back = frame_fade(i, t)
        rect(ctx, x - 44, y - 36, 88, 72, hexc('#8a6a40')); rect(ctx, x - 36, y - 28, 72, 56, hexc('#e9e2d2'))
        a = 1 - fd
        if a > 0.02:
            vgrad(ctx, y - 28, y + 28, hexc('#f2b880'), hexc('#ffe3b0'), x - 36, x + 36)
            circle(ctx, x - 12, y + 2, 9, hexc('#4f8a6a'), a); circle(ctx, x + 12, y + 2, 9, hexc('#9a7fc8'), a)
            heart(ctx, x, y - 14, 7, hexc('#ff6b8b'), a)
            if fd > 0: rect(ctx, x - 36, y - 28, 72, 56, hexc('#e9e2d2'), fd)
        if back > 0 and back < 1:
            glow(ctx, x, y, 80, hexc('#ffd27a'), 0.7 * math.sin(back * math.pi))
        if 0 < fd < 1 and back == 0:
            for k in range(6):
                ph = (fd + k / 6) % 1
                circle(ctx, x - 30 + k * 12, y + 30 + ph * 50, 2.5, hexc('#e9e2d2'), 0.8 * (1 - ph))

def bed(ctx):
    rect(ctx, 80, FLOOR - 120, 300, 70, hexc('#5b4a7a')); rect(ctx, 70, FLOOR - 230, 22, 230, hexc('#6b4a30')); rect(ctx, 370, FLOOR - 150, 18, 150, hexc('#6b4a30'))
    rrect(ctx, 96, FLOOR - 150, 70, 34, 12, hexc('#e9e4da'))

def blanket(ctx):
    ctx.new_path(); ctx.move_to(170, FLOOR - 118); ctx.curve_to(240, FLOOR - 142, 330, FLOOR - 140, 372, FLOOR - 124); ctx.line_to(372, FLOOR - 60); ctx.line_to(170, FLOOR - 60); ctx.close_path()
    setc(ctx, hexc('#c8a2c8')); ctx.fill()

def player(ctx, t, playing):
    rect(ctx, 820, FLOOR - 130, 150, 14, hexc('#7a5536')); rect(ctx, 834, FLOOR - 116, 10, 116, hexc('#5a3e28')); rect(ctx, 946, FLOOR - 116, 10, 116, hexc('#5a3e28'))
    rect(ctx, 830, FLOOR - 170, 130, 40, hexc('#6b4a30'))
    ctx.new_path(); ctx.save(); ctx.translate(880, FLOOR - 172); ctx.scale(42, 9); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); setc(ctx, hexc('#14161f')); ctx.fill()
    ang = t * 6 if playing else 0
    line(ctx, [(880 + math.cos(ang) * 30, FLOOR - 172 + math.sin(ang) * 6), (880 - math.cos(ang) * 30, FLOOR - 172 - math.sin(ang) * 6)], 2, hexc('#3a3f52'))
    circle(ctx, 880, FLOOR - 173, 8, hexc('#d1342f'))
    # horn
    ctx.new_path(); ctx.move_to(930, FLOOR - 176); ctx.curve_to(950, FLOOR - 230, 960, FLOOR - 260, 1000, FLOOR - 290); ctx.line_to(1040, FLOOR - 250)
    ctx.curve_to(990, FLOOR - 240, 960, FLOOR - 210, 944, FLOOR - 170); ctx.close_path(); setc(ctx, hexc('#c9a35a')); ctx.fill()

def her(t, x, **kw):
    d = dict(x=x, ground=FLOOR, u=U, f=-1, pose=dict(STAND, lean=0.1), coat=HERC, skirt=True, skirt_len=0.25, buttons=(0, 0), hair=('bun', GREY), glasses=True,
             mouth='smile', brow='flat')
    d.update(kw); return alive(d, t, 0.4)

def him(t, x, **kw):
    d = dict(x=x, ground=FLOOR, u=U, f=1, pose=dict(STAND, lean=0.14), coat=HIMC, skirt=False, buttons=(0, 0), hair=('short', GREY), mouth='flat', brow='flat')
    d.update(kw); return alive(d, t, 1.3)

CAM = [(0, 1.45, 330, 1440), (1.6, 1.2, 470, 1400), (11.8, 1.2, 470, 1400), (13.2, 1.4, 380, 1420), (15.0, 1.2, 560, 1400), (17.0, 1.25, 600, 1400),
       (21.0, 1.45, 600, 1430), (24.0, 1.2, 560, 1400), (30, 1.06, 540, 1380)]

def frame(ctx, t, cache):
    z, cx, cy = cam_conv(CAM, t, FLOOR)
    M = lambda x, y: ((x - cx) * z + FW / 2, (y - cy) * z + FH / 2)
    def world():
        ctx.translate(FW / 2, FH / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_rgb(0.03, 0.03, 0.07); ctx.paint()
    night = sstep(9.5, 9.8, t) * (1 - sstep(11.7, 12.0, t))
    playing = t > 16.0
    ctx.save(); world()
    room(ctx, t, night)
    wall_frames(ctx, t)
    bed(ctx)
    player(ctx, t, playing)
    # kitchen table (night scene + final)
    rect(ctx, 560, FLOOR - 120, 200, 12, hexc('#7a5536')); rect(ctx, 572, FLOOR - 108, 10, 108, hexc('#5a3e28')); rect(ctx, 738, FLOOR - 108, 10, 108, hexc('#5a3e28'))
    post = []; bubbles = []
    # ---------------- HIM ----------------
    in_bed = t < 3.4 or (11.8 < t < 12.3)
    if t < 3.4:
        hd = him(t, 0, ground=0, pose=dict(lean=-0.05, head=0.0, bl=(1.5, 0.1), fl=(1.55, 0.05), ba=(0.3, 0.6), fa=(0.4, 0.8)))
        hd['hip'] = (240, FLOOR - 118); hd['brow'] = 'up'; hd['mouth'] = 'o' if t < 1.2 else 'smile'
        hsk = draw_figure(ctx, hd); blanket(ctx)
        if t < 1.3: post.append(('q', hsk['head'], t))
    elif t < 9.6:
        hd = him(t, 0, ground=0, pose=dict(lean=0.1, head=0.1, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.4, 0.6), fa=(0.5, 0.8)))
        hd['hip'] = (330, FLOOR - 118)
        if t < 6.6:
            hd['brow'] = 'up'; hd['mouth'] = 'flat' if t < 4.6 else 'smile'
            if t < 4.4: post.append(('q', None, t - 3.4))
        else:
            hd['mouth'] = 'smile'; hd['brow'] = 'up'
        hsk = draw_figure(ctx, hd)
        if t < 4.4: post.append(('qh', hsk['head'], t - 3.4))
    elif t < 11.8:
        hd = him(t, 0, ground=0, eyes_closed=True, pose=dict(lean=-0.1, head=-0.1, bl=(1.5, 0.1), fl=(1.55, 0.05), ba=(0.3, 0.6), fa=(0.4, 0.8)))
        hd['hip'] = (240, FLOOR - 118); hd['mouth'] = 'flat'
        hsk = draw_figure(ctx, hd); blanket(ctx)
    elif t < 17.0:
        # scared, backs away; then frozen by the music
        hx = kf(t, [(11.8, 300), (12.4, 300), (13.2, 200)])
        hd = him(t, hx, f=1, mouth='o' if t < 15.4 else 'flat', brow='sad' if t < 15.4 else 'up')
        if 12.4 < t < 13.2: hd['pose'] = dict(walk_pose(-t * 4, amp=0.3), lean=-0.15)
        if t < 13.6: hd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.7 * U, sk['sh'][1] - 0.1 * U))
        if 16.0 < t: hd['pose'] = dict(STAND, lean=0.05, head=-0.15 + 0.05 * math.sin(t * 3))
        hsk = draw_figure(ctx, hd)
        if 12.4 < t < 13.7: bubbles.append((hsk['head'], ["Who are you?"], sstep(12.4, 12.55, t) * (1 - sstep(13.55, 13.7, t))))
    else:
        # walks to her, offers hand, waltz
        if t < 18.2:
            hx = kf(t, [(17.0, 200), (18.2, 560)]); hd = him(t, hx, f=1, mouth='smile', brow='up', pose=walk_pose(t * 4.5, amp=0.4))
        else:
            sway = math.sin((t - 18.2) * 2.6)
            hx = 590 + 40 * sway
            hd = him(t, hx, f=1, mouth='smile', brow='up', pose=dict(STAND, lean=0.06, bl=(-0.1 + 0.15 * sway, 0.1), fl=(0.15 - 0.15 * sway, 0.1)))
            hd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.75 * U, sk['sh'][1] + 0.05 * U)); hd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.8 * U, sk['sh'][1] - 0.25 * U))
            if t > 23.5: hd['ba_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] - 0.05 * U)); hd['eyes_closed'] = True
        if 17.8 < t < 18.2: hd['fa_t'] = (lambda sk: (sk['sh'][0] + 0.9 * U, sk['sh'][1] + 0.3 * U)); hd['pose'] = dict(STAND, lean=0.3)
        hsk = draw_figure(ctx, hd)
        if 19.8 < t < 21.9: bubbles.append((hsk['head'], ["You still dance", "like 1968, Rose."], sstep(19.8, 19.95, t) * (1 - sstep(21.75, 21.9, t))))
        cache['hsk'] = hsk
    # ---------------- HER ----------------
    if t < 3.4:
        rx = kf(t, [(0, 560), (0.5, 460)])
        hr = her(t, rx, f=-1, pose=walk_pose(t * 4, amp=0.35) if t < 0.5 else dict(STAND, lean=0.12))
        hr['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * U, sk['sh'][1] + 0.45 * U))
        hsk2 = draw_figure(ctx, hr)
        h = hsk2['hand_f']; rrect(ctx, h[0] - 10, h[1] - 8, 20, 24, 4, hexc('#f6efe2')); rect(ctx, h[0] - 4, h[1] - 14, 8, 6, hexc('#ffffff'), 0.5)
        if 0.6 < t < 2.6: bubbles.append((hsk2['head'], ["Good morning.", "I'm Rose. Your wife."], sstep(0.6, 0.75, t) * (1 - sstep(2.45, 2.6, t))))
    elif t < 6.6:
        hr = her(t, 430, f=-1)
        hr['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * U, sk['sh'][1] + 0.05 * U)); hr['ba_t'] = (lambda sk: (sk['sh'][0] - 0.75 * U, sk['sh'][1] + 0.1 * U))
        hsk2 = draw_figure(ctx, hr)
        post.append(('album', hsk2['hand_f'][0] - 10, hsk2['hand_f'][1] - 20, sstep(3.6, 3.9, t)))
    elif t < 9.6:
        hr = her(t, 430, f=-1, mouth='smile')
        hr['fa_t'] = (lambda sk: (sk['sh'][0] + 0.1 * U, sk['sh'][1] + 0.3 * U))
        hsk2 = draw_figure(ctx, hr)
        post.append(('tag', hsk2['sh'][0] + 4, hsk2['sh'][1] + 26))
        if t > 7.0: post.append(('notes', t))
    elif t < 11.8:
        hr = her(t, 0, ground=0, mouth='sad', brow='sad', pose=dict(lean=0.4, head=0.5, bl=(1.45, 1.45), fl=(1.55, 1.5), ba=(0.4, 0.6), fa=(0.6, 0.8)))
        hr['hip'] = (800, FLOOR - 70); hr['f'] = -1
        hr['fa_t'] = (lambda sk: (sk['sh'][0] - 0.7 * U, sk['sh'][1] + 0.5 * U))
        hsk2 = draw_figure(ctx, hr)
        rect(ctx, 790, FLOOR - 64, 70, 10, hexc('#6b4a30'))
        post.append(('tears', hsk2, t - 9.6))
        h = hsk2['hand_f']; rect(ctx, h[0] - 22, h[1] - 18, 44, 34, hexc('#f6efe2')); circle(ctx, h[0] - 7, h[1], 6, hexc('#4f8a6a')); circle(ctx, h[0] + 7, h[1], 6, hexc('#9a7fc8'))
    elif t < 17.0:
        if t < 15.0:
            hr = her(t, 440, f=-1, mouth='flat' if t < 12.4 else 'o', brow='sad')
            if 12.4 < t: post.append(('tears', None, t - 12.4))
        else:
            rx = kf(t, [(15.0, 440), (15.8, 780)])
            hr = her(t, rx, f=1, mouth='flat', brow='sad', pose=walk_pose(t * 4, amp=0.35) if t < 15.8 else dict(STAND, lean=0.2))
            if t > 15.8: hr['fa_t'] = (lambda sk: (880, FLOOR - 180)); hr['f'] = 1
            if t > 16.3: hr['f'] = -1; hr.pop('fa_t', None); hr['mouth'] = 'o'; hr['brow'] = 'up'
        hsk2 = draw_figure(ctx, hr)
        if 12.4 < t < 15.0: post.append(('tears', hsk2, t - 12.4))
    else:
        if t < 18.2:
            hr = her(t, kf(t, [(17.0, 780), (18.2, 680)]), f=-1, mouth='o', brow='up', pose=walk_pose(t * 3, amp=0.25) if t < 18.0 else dict(STAND))
            if t > 17.8: hr['fa_t'] = (lambda sk: (sk['sh'][0] - 0.85 * U, sk['sh'][1] + 0.3 * U))
        else:
            sway = math.sin((t - 18.2) * 2.6)
            hr = her(t, 680 + 40 * sway, f=-1, mouth='smile', brow='up', pose=dict(STAND, lean=0.04, bl=(-0.1 - 0.15 * sway, 0.1), fl=(0.15 + 0.15 * sway, 0.1)))
            hr['fa_t'] = (lambda sk: (sk['sh'][0] - 0.75 * U, sk['sh'][1] + 0.05 * U)); hr['ba_t'] = (lambda sk: (sk['sh'][0] - 0.8 * U, sk['sh'][1] - 0.2 * U))
            if t > 23.5: hr['ba_t'] = (lambda sk: (sk['sh'][0] - 0.9 * U, sk['sh'][1] - 0.05 * U)); hr['eyes_closed'] = True
        hsk2 = draw_figure(ctx, hr)
        if t > 20.0: post.append(('tears', hsk2, t - 20.0))
        if t > 18.2: post.append(('notesup', (635, FLOOR - 300), t))
    ctx.restore()
    # ---------------- overlays ----------------
    ctx.save(); world()
    for p in post:
        if p[0] == 'album':
            x, y, a = p[1], p[2], p[3]
            rect(ctx, x - 50, y - 36, 100, 72, hexc('#f6efe2'), a); vgrad(ctx, y - 30, y + 18, hexc('#f2b880'), hexc('#ffe3b0'), x - 44, x + 44)
            circle(ctx, x - 14, y - 2, 11, hexc('#4f8a6a'), a); circle(ctx, x + 14, y - 2, 11, hexc('#9a7fc8'), a); heart(ctx, x, y - 20, 7, hexc('#ff6b8b'), a)
            atext(ctx, "1968", x, y + 32, 20, hexc('#3a2418'), a)
        elif p[0] == 'tag':
            rrect(ctx, p[1] - 30, p[2] - 12, 60, 26, 5, hexc('#ffffff')); atext(ctx, "ROSE", p[1], p[2] + 8, 18, hexc('#d1342f'))
        elif p[0] == 'notes':
            for (nx, ny, s_) in ((840, FLOOR - 150, "COFFEE"), (900, 900, "WINDOW"), (120, FLOOR - 240, "BED")):
                rrect(ctx, nx - 34, ny - 14, 68, 28, 3, hexc('#ffe36e'), sstep(7.0, 7.3, p[1])); atext(ctx, s_, nx, ny + 7, 16, hexc('#3a2418'), sstep(7.0, 7.3, p[1]))
        elif p[0] == 'tears' and p[1] is not None:
            tear_drops(ctx, p[1], p[2], rate=1.0)
        elif p[0] == 'qh':
            hd_ = p[1]; a = 1 - sstep(0.8, 1.0, p[2]); atext(ctx, "?", hd_[0] + 30, hd_[1] - 50, 52, hexc('#ffffff'), a)
        elif p[0] == 'q' and p[1] is not None:
            hd_ = p[1]; a = 1 - sstep(1.0, 1.3, p[2]); atext(ctx, "?", hd_[0] + 30, hd_[1] - 50, 52, hexc('#ffffff'), a)
        elif p[0] == 'notesup':
            for k in range(5):
                ph = ((p[2] * 0.4) + k / 5) % 1
                xx = p[1][0] - 60 + k * 30 + 14 * math.sin(p[2] * 2 + k); yy = p[1][1] - ph * 200
                if k % 2: heart(ctx, xx, yy, 11, hexc('#ff6b8b'), (1 - ph) * 0.9)
                else:
                    circle(ctx, xx, yy, 6, hexc('#ffd27a'), (1 - ph)); line(ctx, [(xx + 5, yy), (xx + 5, yy - 22)], 2, hexc('#ffd27a'), (1 - ph))
    if playing:
        warmglow(ctx, 640, FLOOR - 200, 520, 0.16 * sstep(16.0, 18.0, t))
    ctx.restore()
    for (tip, lines, a) in bubbles:
        if a > 0: X, Y = M(*tip); bubble(ctx, X, Y - 32 * z, lines, a, fs=40)
    # day cards (quick dips)
    for (td, nm) in DAYS:
        if td > 0 and td - 0.25 < t < td + 0.25:
            a = 1 - abs(t - td) / 0.25
            ctx.new_path(); ctx.rectangle(0, 0, FW, FH); ctx.set_source_rgba(0.02, 0.02, 0.05, a); ctx.fill()
        if td <= t < td + 1.0 and nm:
            la = sstep(td, td + 0.2, t) * (1 - sstep(td + 0.8, td + 1.0, t))
            label(ctx, nm, FW / 2, 560, 40, '#ffffff', la)
    a1 = sstep(0.4, 0.8, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "EVERY MORNING HE FORGETS HER...", FW / 2, 330, 58, hexc('#ffffff'), a1)
    a2 = sstep(1.5, 1.9, t) * (1 - sstep(12.2, 12.6, t))
    atext(ctx, "...SO SHE SAYS HELLO AGAIN.", FW / 2, 420, 60, hexc('#ffd27a'), a2)
    a3 = sstep(12.8, 13.2, t) * (1 - sstep(19.4, 19.8, t))
    atext(ctx, "ONE DAY HE FORGOT HER NAME.", FW / 2, 420, 60, hexc('#ff8a7a'), a3)
    a4 = sstep(21.9, 22.3, t) * (1 - sstep(24.8, 25.3, t))
    atext(ctx, "BUT NEVER HOW TO LOVE HER.", FW / 2, 420, 60, hexc('#ffd27a'), a4)
    if t > 25.0:
        thesis(ctx, t, 25.3, "MEMORY FADES.", "LOVE", "REMEMBERS.", "Hold their hand today.")
    vignette(ctx, 0.45)
    grain(ctx, int(t * 30))
    fadeout(ctx, t, TOTAL)

SCENES = {k: (lambda k: (lambda ctx, t, cache: frame(ctx, OFF[k] + t, cache)))(k) for k in ORDER}
