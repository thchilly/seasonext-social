# spi.py
import numpy as np, pandas as pd, xarray as xr
from scipy import stats

def crete_monthly_mm(d="x"):
    tp = xr.open_dataset(f"{d}/data_stream-moda_stepType-avgad.nc")["tp"]
    lsm = xr.open_dataset(f"{d}/data_stream-moda_stepType-avgua.nc")["lsm"].isel(valid_time=0)
    w = (np.cos(np.deg2rad(tp.latitude)) * xr.ones_like(lsm)).where(lsm > 0.5)
    s = (tp * w).sum(("latitude", "longitude")) / w.sum()
    t = pd.to_datetime(s.valid_time.values).to_period("M")
    days = t.days_in_month.values
    return pd.Series(s.values * 1000 * days, index=t)

def spi(p, k, cal=(1991, 2020)):
    acc = p.rolling(k).sum()
    out = pd.Series(np.nan, index=p.index)
    for m in range(1, 13):
        sel = acc[(acc.index.month == m)].dropna()
        c = sel[(sel.index.year >= cal[0]) & (sel.index.year <= cal[1])]
        q = (c == 0).mean()
        a, loc, sc = stats.gamma.fit(c[c > 0], floc=0)
        cdf = q + (1 - q) * stats.gamma.cdf(sel, a, loc=0, scale=sc)
        out[sel.index] = stats.norm.ppf(cdf)
    return out
