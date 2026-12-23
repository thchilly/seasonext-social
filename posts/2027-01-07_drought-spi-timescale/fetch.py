# fetch.py: ERA5 monthly total precipitation and land-sea mask over Crete, 1981-2026
import cdsapi
c = cdsapi.Client(quiet=True)
c.retrieve("reanalysis-era5-single-levels-monthly-means", {
    "product_type": ["monthly_averaged_reanalysis"],
    "variable": ["total_precipitation", "land_sea_mask"],
    "year": [str(y) for y in range(1981, 2027)],
    "month": [f"{m:02d}" for m in range(1, 13)], "time": ["00:00"],
    "area": [35.8, 23.4, 34.8, 26.4],
    "data_format": "netcdf", "download_format": "unarchived",
}).download("era5_crete_tp.nc")
# The download is a zip with two files: unzip it into x/
