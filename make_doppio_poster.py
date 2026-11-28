#!/usr/bin/env python3
"""Render the Doppio promo poster (1024x1024 PNG) for the make.fun bounty
"Make a Doppio poster, post it on X, win $2".

Design: dark indigo gradient, big Doppio wordmark, tagline
"AI note taker in 60+ languages", feature bullets (no bot joins,
automatic notes, 60+ languages), CTA pill "Try free - heydoppio.com".
Everything is drawn with Pillow primitives so the file is self-contained.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "/home/hatch/workspace/makefun/batch-20261129/doppio-poster.png"

FONT_BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT_REG_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]


def font(candidates, size):
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, bottom):
    img = Image.new("RGB", size, top)
    px = img.load()
    w, h = size
    for y in range(h):
        color = lerp(top, bottom, y / max(h - 1, 1))
        for x in range(w):
            px[x, y] = color
    return img


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def center_text(draw, cx, y, text, fnt, fill):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    draw.text((cx - tw / 2 - bbox[0], y), text, font=fnt, fill=fill)
    return bbox[3] - bbox[1]


def main():
    top = (18, 16, 54)       # deep indigo
    bottom = (46, 24, 92)    # violet
    img = vertical_gradient((W, H), top, bottom)
    d = ImageDraw.Draw(img)

    white = (255, 255, 255)
    soft = (203, 199, 235)
    accent = (124, 108, 255)   # violet accent
    accent2 = (56, 199, 255)   # cyan accent
    card_bg = (30, 27, 78)

    # decorative soft circles (top-right, bottom-left)
    d.ellipse([W - 340, -160, W + 160, 340], fill=(60, 44, 130))
    d.ellipse([-220, H - 300, 220, H + 140], fill=(36, 30, 96))

    f_brand = font(FONT_BOLD_CANDIDATES, 150)
    f_tag = font(FONT_BOLD_CANDIDATES, 54)
    f_feat = font(FONT_REG_CANDIDATES, 34)
    f_feat_b = font(FONT_BOLD_CANDIDATES, 34)
    f_cta = font(FONT_BOLD_CANDIDATES, 40)
    f_small = font(FONT_REG_CANDIDATES, 30)

    cx = W // 2

    # logo mark: rounded square with a "D" + sound bars
    mark = [cx - 70, 92, cx + 70, 232]
    rounded(d, mark, 36, fill=accent)
    d.text((cx - 38, 118), "D", font=font(FONT_BOLD_CANDIDATES, 92), fill=white)
    # little equalizer bars inside the mark's right side
    for i, bh in enumerate([26, 44, 34]):
        x0 = cx + 18 + i * 16
        d.rounded_rectangle([x0, 196 - bh, x0 + 9, 196], radius=4, fill=white)

    # brand name
    center_text(d, cx, 268, "Doppio", f_brand, white)

    # tagline
    center_text(d, cx, 448, "AI note taker in 60+ languages", f_tag, accent2)

    # feature card
    card = [112, 552, W - 112, 812]
    rounded(d, card, 28, fill=card_bg, outline=(84, 72, 160), width=2)

    features = [
        ("No bot joins", "your meeting, ever"),
        ("Automatic notes", "auto-recorded"),
        ("60+ languages", "understood instantly"),
    ]
    fy = 584
    for title, sub in features:
        # check bullet
        d.ellipse([152, fy + 6, 190, fy + 44], fill=accent2)
        d.line([162, fy + 26, 170, fy + 35], fill=(18, 16, 54), width=5)
        d.line([170, fy + 35, 182, fy + 15], fill=(18, 16, 54), width=5)
        d.text((212, fy), title, font=f_feat_b, fill=white)
        tw = d.textbbox((0, 0), title, font=f_feat_b)[2]
        d.text((212 + tw + 16, fy + 4), "- " + sub, font=f_feat, fill=soft)
        fy += 78

    # CTA pill
    pill = [cx - 340, 852, cx + 340, 936]
    rounded(d, pill, 42, fill=white)
    center_text(d, cx, 872, "Try free  -  heydoppio.com", f_cta, (30, 24, 80))

    # footer
    center_text(d, cx, 960, "Meetings, remembered.", f_small, soft)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
