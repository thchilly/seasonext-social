"""Figure for "Did you know? Is the drought over? It depends on the timescale" (explainer, planned 7 Jan 2027).

12-month Standardized Precipitation Index (SPI) for Crete from ERA5 monthly
precipitation over the Crete land points (land-sea mask > 0.5, cosine-latitude
weights), gamma fit per calendar month, calibration 1991-2020 (WMO-No. 1090).

Data: run fetch.py first and unzip the download into x/.
Run from the repository root: python3 <this folder>/figure.py
"""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.path.insert(0, str(HERE))
import brand  # noqa: E402
from spi import crete_monthly_mm, spi  # noqa: E402


def main():
    p = crete_monthly_mm(HERE / "x")
    s12 = spi(p, 12).loc["1991-01":]
    s3, s36 = spi(p, 3), spi(p, 36)
    last = s12.index[-1]
    print(last, "SPI3", s3[last], "SPI12", s12[last], "SPI36", s36[last])

    brand.setup()
    fig = brand.canvas()
    top = brand.header(
        fig, "Did you know?",
        "Is the drought over? It depends on the timescale",
        "Standardized Precipitation Index (SPI) for Crete from ERA5. Below zero: "
        "drier than usual over the period. Above zero: wetter.",
        wrap=34, size=19, sub_wrap=76,
    )

    # Three headline numbers for November 2026.
    y = top - 0.02
    fig.text(brand.LEFT, y, "SPI for Crete at the end of November 2026, over the past:",
             fontsize=8, color=brand.INK_2, va="top")
    cols = [(f"{s3[last]:+.1f}".replace("-", "−"), "3 months", "extremely wet"),
            (f"{s12[last]:+.1f}".replace("-", "−"), "12 months", "extremely wet"),
            (f"{s36[last]:+.1f}".replace("-", "−"), "3 years", "near normal")]
    for i, (num, span, cls) in enumerate(cols):
        x = brand.LEFT + i * 0.29
        fig.text(x, y - 0.03, num, fontfamily=brand.SERIF, fontsize=22, fontweight="semibold",
                 color=brand.BLUE if i < 2 else brand.NAVY, va="top")
        fig.text(x, y - 0.105, f"{span}: {cls}", fontsize=8, color=brand.NAVY, va="top")

    fig.text(brand.LEFT, y - 0.165, "12-month SPI, January 1991 to November 2026", fontsize=8,
             color=brand.INK_2, va="top")
    ax = fig.add_axes([0.22, 0.10, 0.72, y - 0.30])
    t = s12.index.year + (s12.index.month - 0.5) / 12
    v = s12.values
    ax.bar(t, v, width=1 / 12, color=np.where(v < 0, brand.WARM, brand.BLUE), lw=0)
    for lvl in (-2, -1, 1, 2):
        ax.axhline(lvl, color=brand.RULE, lw=0.6, zorder=0)
    ax.axhline(0, color=brand.NAVY, lw=0.6)
    notes = [("2016-11", "Nov 2016\n−2.8", -0.15), ("2025-02", "Feb 2025\n−2.1", -0.15),
             ("2026-11", "Nov 2026\n+2.2", 0.15)]
    for per, txt, off in notes:
        val = s12[per]
        tx = int(per[:4]) + (int(per[5:]) - 0.5) / 12
        ax.text(tx, val + off, txt, fontsize=6.6, ha="center",
                va="bottom" if off > 0 else "top", color=brand.NAVY, fontweight="semibold",
                linespacing=1.1)
    ax.set_xlim(1990.8, 2027.6)
    ax.set_ylim(-3.9, 3.4)
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.set_yticklabels(["−2 extremely dry", "−1 moderately dry", "0", "+1 moderately wet",
                        "+2 extremely wet"], fontsize=6.6)
    ax.set_xticks([1995, 2000, 2005, 2010, 2015, 2020, 2025])
    ax.tick_params(labelsize=7, length=0)
    for s in ("right", "top", "left"):
        ax.spines[s].set_visible(False)

    brand.footer(
        fig,
        "ERA5 monthly precipitation, Crete land points, area average. SPI as in WMO-No. 1090 (gamma fit, 1991-2020 reference).\n"
        "Not an official drought status. Contains modified Copernicus Climate Change Service information 2026.",
    )
    print(brand.save(fig, HERE / "image.png"))


if __name__ == "__main__":
    main()
