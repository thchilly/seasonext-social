"""Figure for "A record November for the planet, a warm but not exceptional one for Crete" (field news, planned 22 Dec 2026).

ERA5 monthly mean 2 m temperature for November over the Crete land points
(land-sea mask > 0.5, cosine-latitude weights), 1993-2026, as in the monthly
forecast vs reality checks. 2026 highlighted; 1993-2016 average as a line.

Data: run fetch.py first (CDS, reanalysis-era5-single-levels-monthly-means).
Run from the repository root: python3 <this folder>/figure.py
"""

import sys
from pathlib import Path

import numpy as np
import xarray as xr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import brand  # noqa: E402


def crete_series(path):
    ds = xr.open_dataset(path)
    t = ds["t2m"] - 273.15
    land = ds["lsm"].isel(valid_time=0) > 0.5
    w = np.cos(np.deg2rad(ds.latitude)) * xr.ones_like(t.isel(valid_time=0))
    w = w.where(land)
    s = (t * w).sum(("latitude", "longitude")) / w.sum()
    return s.valid_time.dt.year.values, s.values


def main():
    years, temps = crete_series(HERE / "era5_crete_nov.nc")
    ref = temps[years <= 2016].mean()
    rank = int((temps > temps[years == 2026][0]).sum()) + 1
    print("2026", temps[-1], "ref", ref, "rank", rank, "of", len(years))

    brand.setup()
    fig = brand.canvas()
    top = brand.header(
        fig,
        "Field news",
        "A record November for the planet, a warm but not exceptional one for Crete",
        "Average November temperature over Crete, 1993-2026 (ERA5). "
        "Globally, November 2026 was the warmest on record.",
        wrap=42, size=17, sub_wrap=66,
    )

    ax = fig.add_axes([0.10, 0.14, 0.84, top - 0.31])
    colors = [brand.WARM if y == 2026 else brand.BLUE_LIGHT for y in years]
    ax.bar(years, temps - 12, bottom=12, width=0.72, color=colors, lw=0)
    ax.axhline(ref, color=brand.NAVY, lw=0.8, ls=(0, (3, 2)))
    fig.text(0.10, top - 0.125, f"Dashed line: 1993-2016 average, {ref:.1f} °C", fontsize=7.4,
             color=brand.INK_2, va="top", ha="left")
    for y in (2026, 2023, 2019, 2010, 2011, 1995):
        v = temps[years == y][0]
        ax.text(y, v + 0.07, f"{v:.1f}", ha="center", va="bottom", fontsize=6.6,
                color=brand.WARM if y == 2026 else brand.INK_2,
                fontweight="semibold" if y == 2026 else "normal")
    fig.text(0.10, top - 0.01,
             f"2026: {temps[-1]:.1f} °C, {temps[-1] - ref:.1f} °C above the 1993-2016 average.\n"
             "About the tenth warmest November since 1993.\nThe warmest were 2023, 2019 and 2010.",
             fontsize=8.4, color=brand.NAVY, fontweight="semibold", va="top", ha="left",
             linespacing=1.25)
    ax.set_xlim(1992, 2027)
    ax.set_ylim(12, 18.2)
    ax.set_yticks([12, 13, 14, 15, 16, 17, 18])
    ax.set_yticklabels([f"{v} °C" for v in range(12, 19)], fontsize=7)
    ax.set_xticks([1995, 2000, 2005, 2010, 2015, 2020, 2025])
    ax.tick_params(labelsize=7, length=0)
    for s in ("right", "top", "left"):
        ax.spines[s].set_visible(False)

    brand.footer(
        fig,
        "ERA5 monthly means, Crete land points, area average. Global record: Copernicus Climate Change Service, 9 December 2026.\n"
        "Contains modified Copernicus Climate Change Service information 2026.",
    )
    print(brand.save(fig, HERE / "image.png"))


if __name__ == "__main__":
    main()
