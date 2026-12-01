#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — @syukuran entry for make.fun
u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.

A sage-green tiny robot in a rust knitted beanie sits cross-legged on a
woven rug in a sunny window nook, cradling a big terracotta mug of coffee
with both hands, winking with a blissful open smile. Latte rosetta on the
coffee, gentle steam, morning light through an arched window.

Deterministic: Pillow only, no network, no clock, no randomness.
Drawn at 2x supersample, downscaled to 1024x1024.

  python3 draw.py            # writes entry.png beside this file
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

SS = 2                      # supersample factor
W = H = 1024                # final size
CW, CH = W * SS, H * SS     # working canvas

OUTLINE = (62, 74, 58, 255)        # deep warm charcoal-green outline
SAGE = (127, 169, 140, 255)        # robot body
SAGE_DARK = (101, 140, 113, 255)   # robot shading / feet
SAGE_LIGHT = (151, 189, 161, 255)  # robot highlight
FACE = (255, 246, 227, 255)        # cream face plate
RUST = (198, 93, 59, 255)          # beanie + mug
RUST_DARK = (166, 72, 44, 255)
CREAM = (255, 243, 220, 255)
BRASS = (212, 164, 94, 255)
COFFEE = (74, 47, 32, 255)
LATTE = (238, 214, 176, 255)
CHEEK = (244, 150, 128, 255)


def S(v):
    return int(round(v * SS))


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def vgrad(img, top, bottom):
    """Vertical gradient over the whole canvas (1024-space coords)."""
    d = ImageDraw.Draw(img)
    for y in range(H):
        c = lerp(top, bottom, y / (H - 1))
        d.line([(0, S(y)), (CW, S(y))], fill=c + (255,), width=SS + 1)


def rr(d, box, r, **kw):
    d.rounded_rectangle([S(box[0]), S(box[1]), S(box[2]), S(box[3])],
                        radius=S(r), **kw)


def ell(d, box, **kw):
    d.ellipse([S(box[0]), S(box[1]), S(box[2]), S(box[3])], **kw)


def line(d, pts, **kw):
    kw2 = dict(kw)
    if "width" in kw2:
        kw2["width"] = S(kw2["width"])
    d.line([(S(x), S(y)) for x, y in pts], **kw2)


def arc(d, box, a0, a1, **kw):
    kw2 = dict(kw)
    if "width" in kw2:
        kw2["width"] = S(kw2["width"])
    d.arc([S(box[0]), S(box[1]), S(box[2]), S(box[3])], a0, a1, **kw2)


def poly(d, pts, **kw):
    d.polygon([(S(x), S(y)) for x, y in pts], **kw)


def star4(d, cx, cy, r, color):
    """Small four-point sparkle."""
    poly(d, [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28),
             (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
             (cx, cy + r), (cx - r * 0.28, cy + r * 0.28),
             (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)], fill=color)


def coffee_bean(d, cx, cy, rx, ry, angle):
    """One coffee bean, rotated by angle degrees."""
    layer = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)],
               fill=(96, 62, 40, 255), outline=OUTLINE, width=S(4))
    # centre crease
    pts = []
    for i in range(21):
        t = i / 20.0
        x = cx - rx * 0.55 + rx * 1.1 * t
        y = cy + math.sin(t * math.pi) * ry * 0.28
        pts.append((x, y))
    ld.line([(S(x), S(y)) for x, y in pts], fill=(214, 178, 138, 255),
            width=S(5), joint="curve")
    layer = layer.rotate(-angle, center=(S(cx), S(cy)), resample=Image.BICUBIC)
    return layer


def steam_curve(d, x0, y0, y1, amp, color, width):
    """One soft S-shaped steam wisp from (x0, y0) up to y1."""
    pts = []
    steps = 40
    for i in range(steps + 1):
        t = i / steps
        y = y0 + (y1 - y0) * t
        x = x0 + amp * math.sin(t * math.pi * 2.0)
        pts.append((x, y))
    line(d, pts, fill=color, width=width, joint="curve")


def draw():
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))

    # ---- background: warm cream gradient + morning sun glow ----
    vgrad(img, (255, 238, 205), (250, 214, 166))
    glow = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([S(60), S(-120), S(560), S(380)], fill=(255, 214, 140, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(S(60)))
    img.alpha_composite(glow)

    d = ImageDraw.Draw(img)

    # ---- arched window behind the robot ----
    # outer wood arch
    win_l, win_r, win_t, win_b = 128, 896, 66, 716
    arch_top = win_t + (win_r - win_l) // 2
    d.rounded_rectangle([S(win_l), S(win_t), S(win_r), S(win_b)],
                        radius=S((win_r - win_l) // 2),
                        fill=(176, 113, 60, 255), outline=OUTLINE, width=S(7))
    # inner sky
    in_l, in_r, in_t, in_b = win_l + 26, win_r - 26, win_t + 26, win_b - 26
    sky = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sky)
    sd.rounded_rectangle([S(in_l), S(in_t), S(in_r), S(in_b)],
                         radius=S((in_r - in_l) // 2), fill=(255, 226, 168, 255))
    mask = Image.new("L", (CW, CH), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([S(in_l), S(in_t), S(in_r), S(in_b)],
                         radius=S((in_r - in_l) // 2), fill=255)
    # sun + hills + cloud inside the arch, clipped by the mask
    inner = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    idd = ImageDraw.Draw(inner)
    idd.ellipse([S(600), S(150), S(760), S(310)], fill=(255, 196, 92, 255))
    idd.ellipse([S(180), S(560), S(560), S(760)], fill=(232, 178, 110, 255))
    idd.ellipse([S(480), S(600), S(860), S(780)], fill=(214, 158, 96, 255))
    idd.ellipse([S(220), S(300), S(330), S(360)], fill=(255, 244, 214, 255))
    idd.ellipse([S(280), S(320), S(400), S(380)], fill=(255, 244, 214, 255))
    # tiny birds
    for bx, by, bs in [(300, 240, 16), (360, 210, 12), (420, 250, 10)]:
        arc(idd, (bx - bs, by - bs // 2, bx, by + bs // 2), 200, 340,
            fill=(120, 84, 52, 255), width=4)
        arc(idd, (bx, by - bs // 2, bx + bs, by + bs // 2), 200, 340,
            fill=(120, 84, 52, 255), width=4)
    inner.putalpha(Image.composite(inner.split()[3], Image.new("L", (CW, CH), 0), mask))
    img.alpha_composite(sky)
    img.alpha_composite(inner)
    # window sill
    rr(d, (win_l - 14, win_b - 8, win_r + 14, win_b + 26), 12,
       fill=(176, 113, 60, 255), outline=OUTLINE, width=6)

    # ---- rug ----
    ell(d, (122, 822, 902, 962), fill=(201, 111, 74, 255), outline=OUTLINE, width=6)
    ell(d, (158, 838, 866, 946), fill=(232, 168, 124, 255))
    ell(d, (212, 854, 812, 930), fill=(243, 217, 184, 255))
    # woven dashes on the rug rings
    for cx in range(180, 850, 46):
        line(d, [(cx, 842), (cx, 850)], fill=(201, 111, 74, 255), width=4)
    # soft shadow under the robot
    sh = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    shd = ImageDraw.Draw(sh)
    shd.ellipse([S(300), S(872), S(724), S(928)], fill=(120, 70, 40, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(S(10)))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)

    # ---- robot body (sitting, bean-shaped) ----
    # legs folded: two rounded feet pointing outward at the base
    ell(d, (330, 806, 452, 872), fill=SAGE_DARK, outline=OUTLINE, width=6)
    ell(d, (572, 806, 694, 872), fill=SAGE_DARK, outline=OUTLINE, width=6)
    # body
    rr(d, (296, 470, 728, 852), 150, fill=SAGE, outline=OUTLINE, width=7)
    # belly highlight
    rr(d, (330, 500, 430, 820), 60, fill=SAGE_LIGHT)
    # brass side bolts
    ell(d, (306, 620, 344, 658), fill=BRASS, outline=OUTLINE, width=5)
    ell(d, (680, 620, 718, 658), fill=BRASS, outline=OUTLINE, width=5)

    # ---- the mug: big terracotta cup, held at the chest ----
    # handle: C-shape attached to the mug's right edge, drawn after the body
    d.arc([S(600), S(655), S(730), S(785)], 270, 90, fill=OUTLINE,
          width=S(30))
    d.arc([S(600), S(655), S(730), S(785)], 270, 90, fill=RUST_DARK,
          width=S(20))
    rr(d, (392, 636, 668, 812), 34, fill=RUST, outline=OUTLINE, width=7)
    # cream band
    rr(d, (392, 700, 668, 748), 14, fill=CREAM)
    line(d, [(392, 700), (668, 700)], fill=OUTLINE, width=4)
    line(d, [(392, 748), (668, 748)], fill=OUTLINE, width=4)
    # coffee surface
    ell(d, (404, 636, 656, 676), fill=COFFEE, outline=OUTLINE, width=5)
    # latte rosetta (leaf) on the coffee
    ros = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ros)
    # central stem
    rd.line([(S(530), S(668)), (S(530), S(644))], fill=LATTE, width=S(4))
    for i, (dx, dy, w, h) in enumerate([
            (-16, 6, 26, 10), (16, 6, 26, 10),
            (-12, -2, 22, 9), (12, -2, 22, 9),
            (-8, -9, 17, 8), (8, -9, 17, 8)]):
        rd.ellipse([S(530 + dx - w // 2), S(656 + dy - h // 2),
                    S(530 + dx + w // 2), S(656 + dy + h // 2)],
                   fill=LATTE)
    rd.ellipse([S(522), S(640), S(538), S(652)], fill=LATTE)  # tip leaf
    img.alpha_composite(ros)
    d = ImageDraw.Draw(img)
    # tiny bean charm on the mug band
    bean = coffee_bean(d, 530, 724, 16, 11, 25)
    img.alpha_composite(bean)
    d = ImageDraw.Draw(img)

    # ---- arms reaching in to cradle the mug (drawn after the mug so the
    # hands grip its front) ----
    line(d, [(332, 596), (372, 662), (414, 706)], fill=OUTLINE, width=48,
         joint="curve")
    line(d, [(332, 596), (372, 662), (414, 706)], fill=SAGE, width=36,
         joint="curve")
    line(d, [(692, 596), (652, 662), (610, 706)], fill=OUTLINE, width=48,
         joint="curve")
    line(d, [(692, 596), (652, 662), (610, 706)], fill=SAGE, width=36,
         joint="curve")
    # hands gripping the mug sides
    ell(d, (388, 682, 442, 736), fill=SAGE, outline=OUTLINE, width=5)
    ell(d, (582, 682, 636, 736), fill=SAGE, outline=OUTLINE, width=5)

    # ---- steam: two soft wisps rising from the mug ----
    st = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    std = ImageDraw.Draw(st)
    steam_curve(std, 480, 640, 545, 20, (150, 115, 85, 95), 8)
    steam_curve(std, 566, 640, 540, 20, (150, 115, 85, 95), 8)
    st = st.filter(ImageFilter.GaussianBlur(S(3)))
    img.alpha_composite(st)
    d = ImageDraw.Draw(img)

    # ---- head group (slightly tilted) on its own layer ----
    head = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    # ears / brass side bolts
    ell(hd, (300, 330, 344, 374), fill=BRASS, outline=OUTLINE, width=5)
    ell(hd, (680, 330, 724, 374), fill=BRASS, outline=OUTLINE, width=5)
    # head: rounded square
    rr(hd, (336, 196, 688, 492), 110, fill=SAGE, outline=OUTLINE, width=7)
    # cream face plate
    rr(hd, (372, 250, 652, 470), 80, fill=FACE, outline=OUTLINE, width=5)
    # beanie: dome + ribbed brim, pom-pom askew to the right
    hd.pieslice([S(330), S(130), S(694), S(330)], 180, 360, fill=RUST,
                outline=OUTLINE, width=S(6))
    rr(hd, (330, 226, 694, 272), 20, fill=RUST_DARK, outline=OUTLINE, width=5)
    for x in range(352, 690, 34):
        line(hd, [(x, 232), (x, 266)], fill=(140, 58, 34, 255), width=4)
    # pom-pom (fluffy: ring of small circles around a core)
    for dx, dy, r in [(-16, -6, 12), (16, -8, 12), (0, -16, 13), (-10, 10, 11),
                      (12, 10, 11), (0, 0, 15)]:
        ell(hd, (560 + dx - r, 130 + dy - r, 560 + dx + r, 130 + dy + r),
            fill=CREAM, outline=OUTLINE, width=4)
    # face: wink — left eye a happy closed arc, right eye open with shine
    arc(hd, (412, 330, 474, 392), 180, 360, fill=OUTLINE, width=9)
    ell(hd, (552, 330, 612, 396), fill=(58, 42, 34, 255))
    ell(hd, (570, 340, 594, 364), fill=(255, 255, 255, 255))
    ell(hd, (588, 366, 600, 378), fill=(255, 255, 255, 255))
    # rosy cheeks
    ell(hd, (398, 404, 452, 430), fill=(CHEEK[0], CHEEK[1], CHEEK[2], 170))
    ell(hd, (572, 404, 626, 430), fill=(CHEEK[0], CHEEK[1], CHEEK[2], 170))
    # tiny nose
    ell(hd, (506, 392, 518, 402), fill=OUTLINE)
    # open joyful smile with a little tongue
    hd.pieslice([S(470), S(414), S(554), S(470)], 0, 180,
                fill=(94, 52, 40, 255), outline=OUTLINE, width=S(5))
    hd.pieslice([S(496), S(440), S(528), S(466)], 0, 180,
                fill=(244, 150, 128, 255))
    # tilt the whole head -4 degrees around its centre
    head = head.rotate(4, center=(S(512), S(340)), resample=Image.BICUBIC)
    img.alpha_composite(head)
    d = ImageDraw.Draw(img)

    # ---- loose coffee beans + sprig on the rug ----
    img.alpha_composite(coffee_bean(d, 226, 900, 26, 18, -24))
    img.alpha_composite(coffee_bean(d, 806, 906, 22, 15, 30))
    d = ImageDraw.Draw(img)
    # little sprout beside the right bean
    line(d, [(838, 902), (838, 868)], fill=(90, 130, 80, 255), width=5)
    ell(d, (818, 852, 840, 872), fill=(110, 160, 100, 255), outline=OUTLINE, width=4)
    ell(d, (838, 848, 860, 868), fill=(110, 160, 100, 255), outline=OUTLINE, width=4)

    # ---- sparse gold sparkles ----
    for cx, cy, r in [(180, 300, 14), (858, 250, 12), (880, 560, 10), (150, 620, 10)]:
        star4(d, cx, cy, r, (232, 170, 80, 255))

    # ---- downscale to the final 1024x1024 ----
    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    return img


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = draw()
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
