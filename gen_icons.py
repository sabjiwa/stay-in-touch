"""Generates the PWA icons for Stay-In-Touch Tracker: a cream notebook-page
mark (folded corner + two rule lines) on a sage background, matching the
app's own palette. Run once; output files are committed, this script isn't
needed at runtime."""
from PIL import Image, ImageDraw

SAGE = (143, 163, 150, 255)      # --accent
CREAM = (250, 248, 239, 255)     # --card
LINE = (227, 216, 191, 255)      # --line

def make_icon(size, corner_radius_ratio=0.22):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(size * corner_radius_ratio)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=SAGE)

    # "notebook page" glyph: a cream rounded rect with a folded top-right
    # corner, plus two short rule lines — echoes the page's own left-margin
    # rule and the "notebook, not a CRM" visual brief.
    pad = size * 0.26
    page_l, page_t = pad, pad * 0.9
    page_r, page_b = size - pad * 1.15, size - pad * 0.9
    fold = (page_r - page_l) * 0.32

    page = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    pd = ImageDraw.Draw(page)
    pr = int(size * 0.05)
    pd.rounded_rectangle([page_l, page_t, page_r, page_b], radius=pr, fill=CREAM)
    # folded corner (small triangle in the line color) at top-right
    pd.polygon(
        [(page_r - fold, page_t), (page_r, page_t), (page_r, page_t + fold)],
        fill=LINE,
    )
    pd.polygon(
        [(page_r - fold, page_t), (page_r, page_t + fold), (page_r - fold, page_t + fold)],
        fill=(235, 227, 203, 255),
    )
    img.alpha_composite(page)

    # two rule lines
    d2 = ImageDraw.Draw(img)
    line_w = max(2, int(size * 0.018))
    lx1, lx2 = page_l + size * 0.09, page_r - size * 0.16
    for frac in (0.56, 0.72):
        y = page_t + (page_b - page_t) * frac
        d2.line([(lx1, y), (lx2, y)], fill=SAGE, width=line_w)

    return img

def make_apple_touch(size=180):
    # No alpha — iOS ignores transparency and fills it with black.
    icon = make_icon(size)
    bg = Image.new("RGB", (size, size), SAGE[:3])
    bg.paste(icon, (0, 0), icon)
    return bg

make_icon(512).save("icon-512.png")
make_icon(192).save("icon-192.png")
make_apple_touch(180).save("apple-touch-icon.png")
print("done")
