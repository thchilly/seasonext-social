"""Figure for the Aposelemis overflow post (7 Dec 2026), photo version.

A photograph of the spillway in operation fills the top of the square; a navy
gradient rises from the bottom so the title and four storage values read in
white. OAK announcements on 30 Sep, 8 Oct and 6 Dec; 4 Dec from a press report
(neakriti). The 6 Dec value is the lower of the reported values (25.3, not 25.5).

Run from the repository root: python3 <this folder>/figure.py
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import brand  # noqa: E402

PHOTO = HERE / "photo.webp"
FULL = 17.58 / 0.70  # about 25 million m3
# (date, million m3, value label, from an OAK announcement)
# (date, million m3, value label, caption, from an OAK announcement)
STORAGE = [
    ("30 Sep", 9.26, "9.3", "37% full", True),
    ("8 Oct", 17.58, "17.6", "70% full", True),
    ("4 Dec", 22.0, "22", "over 86% full", False),
    ("6 Dec", 25.3, "25.3", "overflowing", True),
]
# Reported as "more than" this value (exact figure not given)
AT_LEAST = {"4 Dec", "6 Dec"}
# Line version: (days after 30 Sep, million m3, label, OAK)
LINE = [
    (0, 9.26, "9.3", True),
    (8, 17.58, "17.6", True),
    (26, 20.6, "20.6", False),
    (65, 22.0, "more than 22", False),
    (67, 25.3, "more than 25.3: overflowing", True),
]
STYLE = sys.argv[1] if len(sys.argv) > 1 else "line"  # "line" (published) or "bars"
TITLE_Y = 0.635 if STYLE == "line" else 0.575
WHITE = "#ffffff"
SOFT = "#c9d1df"  # light text on navy
BLUE_LINE = "#a5b6d7"


def background():
    """Photo scaled to cover the top, with navy gradients top and bottom (RGB array)."""
    n = brand.SIZE_PX
    img = Image.open(PHOTO).convert("RGB")
    h = int(n * 0.70)
    w = round(img.width * h / img.height)
    img = img.resize((w, h), Image.LANCZOS)
    x0 = (w - n) // 2 + 60  # keep the spillway in frame
    img = img.crop((x0, 0, x0 + n, h))
    out = np.empty((n, n, 3))
    navy = np.array([int(brand.NAVY[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    out[:] = navy
    out[:h] = np.asarray(img) / 255
    y = np.arange(n)[:, None, None] / n
    # Bottom: transparent at 25 % of the height, solid navy by 58 %.
    a = np.clip((y - (0.18 if STYLE == "line" else 0.22)) / 0.33, 0, 1) ** 1.1
    # Top: a light veil behind the masthead.
    a = np.maximum(a, 0.55 * np.clip(1 - y / 0.16, 0, 1))
    return out * (1 - a) + navy * a


def light_logo():
    """The logo for a dark background: lettering white, blue parts lightened."""
    img = plt.imread(str(brand.LOGO)).copy()
    rgb = img[..., :3]
    blue = (rgb.max(axis=2) - rgb.min(axis=2)) > 0.15
    light = np.array([int(brand.BLUE_LIGHT[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    rgb[blue] = light
    rgb[~blue] = 1.0
    return img


def main():
    brand.setup()
    fig = brand.canvas()
    fig.add_axes([0, 0, 1, 1]).imshow(background(), aspect="auto", interpolation="lanczos")
    fig.axes[0].axis("off")

    L, R = brand.LEFT, brand.RIGHT
    fig.add_artist(plt.Line2D([L, R], [0.955, 0.955], color=WHITE, lw=1.4))
    fig.text(L, 0.938, "EVENT IN CONTEXT", color=WHITE, fontsize=7.5, fontweight="semibold", va="top")
    logo = light_logo()
    box = OffsetImage(logo, zoom=0.22 * brand.SIZE_PX / logo.shape[1] / (brand.DPI / 72),
                      interpolation="lanczos", resample=True)
    fig.add_artist(AnnotationBbox(box, (R, 0.943), xycoords="figure fraction",
                                  box_alignment=(1, 1), frameon=False))

    fig.text(L, TITLE_Y, "Aposelemis overflows for\nthe first time since 2022", color=WHITE, fontsize=21,
             fontweight="semibold", fontfamily=brand.SERIF, va="top", linespacing=1.0)
    fig.text(L, TITLE_Y - 0.158, "Water stored in the reservoir that supplies Heraklion, Hersonissos and\n"
             "Agios Nikolaos, autumn 2026. Million cubic metres; full is about 25.",
             color=SOFT, fontsize=8.5, va="top", linespacing=1.3)

    if STYLE == "bars":
        # Four columns: value, date, and a gauge filled to the share of capacity.
        cw = (R - L) / 4
        for i, (day, v, label, caption, oak) in enumerate(STORAGE):
            x = L + i * cw
            if day in AT_LEAST:
                fig.text(x, 0.300, "more than", color=SOFT, fontsize=8, va="baseline")
            fig.text(x, 0.245, label, color=WHITE, fontsize=22, fontweight="semibold",
                     fontfamily=brand.SERIF, va="baseline")
            fig.text(x, 0.205, f"{day}  ·  {caption}", color=SOFT, fontsize=8, va="top")
            gw, gy, gh = cw - 0.03, 0.150, 0.016
            fig.add_artist(Rectangle((x, gy), gw, gh, transform=fig.transFigure, lw=0.8,
                                     edgecolor=brand.BLUE_LIGHT, facecolor="none"))
            fig.add_artist(Rectangle((x, gy), gw * min(v / FULL, 1), gh, transform=fig.transFigure,
                                     lw=0, facecolor=brand.BLUE_MID if oak else "none",
                                     hatch=None if oak else "////", edgecolor=brand.BLUE_MID))
        note = "Values from OAK announcements; 4 Dec (hatched) from a press report."
    else:
        ax = fig.add_axes([L + 0.04, 0.135, R - L - 0.06, 0.25])
        ax.set_facecolor("none")
        ax.axhline(FULL, color=SOFT, lw=0.8, ls=(0, (4, 3)))
        ax.text(17, FULL + 0.6, "full: about 25", color=SOFT, fontsize=7.5, ha="center", va="bottom")
        xs = [d for d, *_ in LINE]
        ys = [v for _, v, *_ in LINE]
        ax.plot(xs, ys, color=BLUE_LINE, lw=1.6, zorder=2)
        offs = [(0, 8, "center", "bottom"), (8, -6, "left", "top"), (0, -10, "center", "top"),
                (-8, -6, "right", "top"), (-8, 8, "right", "bottom")]
        for (d, v, label, oak), (dx, dy, ha, va) in zip(LINE, offs):
            ax.scatter([d], [v], s=36, zorder=3, lw=1.3, edgecolor=BLUE_LINE,
                       color=BLUE_LINE if oak else brand.NAVY)
            ax.annotate(label, (d, v), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                        color=WHITE, fontsize=9.5, fontweight="semibold", fontfamily=brand.SERIF,
                        linespacing=1.05)
        ax.set_xlim(-3, 70)
        ax.set_ylim(0, 31)
        ax.set_xticks([0, 8, 26, 65, 67])
        ax.set_xticklabels(["30 Sep", "8 Oct", "26 Oct", "", "4 and 6 Dec"], color=SOFT, fontsize=7.5)
        ax.tick_params(axis="x", length=2, color=SOFT)
        ax.set_yticks([0, 10, 20])
        ax.tick_params(axis="y", labelsize=7.5, labelcolor=SOFT, length=0)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(SOFT)
        note = "Filled dots: OAK announcements; open dots: press reports (creta24, 26 Oct; neakriti, 4 Dec)."

    fig.text(L, 0.118 if STYLE == "bars" else 0.088, note, color=SOFT, fontsize=7, va="top")
    fig.add_artist(plt.Line2D([L, R], [0.06, 0.06], color="#3a4458", lw=0.8))
    fig.text(L, 0.049,
             "Data: Crete Development Organisation (OAK) via politica.gr, neakriti, LatoNews and cretaone; 4 Dec: neakriti.\n"
             "Full level derived from OAK's 70% on 8 Oct. Photo: the Aposelemis spillway overflowing, 6 Dec 2026, neakriti.gr.",
             color="#8f99ab", fontsize=5.4, va="top", linespacing=1.2)
    print(brand.save(fig, HERE / ("image.png" if STYLE == "line" else "image_bars.png")))


if __name__ == "__main__":
    main()
