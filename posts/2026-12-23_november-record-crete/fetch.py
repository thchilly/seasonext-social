import cdsapi
c = cdsapi.Client(quiet=True)
c.retrieve("reanalysis-era5-single-levels-monthly-means", {
    "product_type": ["monthly_averaged_reanalysis"],
    "variable": ["2m_temperature", "land_sea_mask"],
    "year": [str(y) for y in range(1993, 2027)],
    "month": ["11"], "time": ["00:00"],
    "area": [35.8, 23.4, 34.8, 26.4],
    "data_format": "netcdf", "download_format": "unarchived",
}).download("era5_crete_nov.nc")
