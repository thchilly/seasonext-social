# Forecast vs reality: November 2026

- Category: Forecast vs reality
- Planned: Tue 2026-12-15, 10:00 Athens time, on LinkedIn, X and Bluesky
- Language: EN; LinkedIn also in Greek; the lab's LinkedIn page is tagged
- Image: image.png (made by scripts/forecast_vs_reality.py)
- Approved by: PI and researcher on rotation

## LinkedIn

Forecast vs reality, November 2026: did the seasonal forecasts get it right?

Every month we look back at what the seasonal forecasts said for Crete about a month ahead, and compare it with what actually happened. Hits and misses alike.

Rainfall. At the beginning of October, the forecasts had no clear signal for November: 34% drier, 33% near normal and 32% wetter than normal, almost exactly the 33% each that means no information. The 10 systems disagreed: three leaned dry, one near normal, one wet and five had no lean, so the average cancelled out. November brought 48 mm over Crete in ERA5, about three quarters of the November average of 1993-2016 (63 mm), right on the line between dry and near normal. With no signal, there is nothing to score.

Temperature. The forecasts leaned warm (54% chance). It was warm: 16.2 °C, about 0.8 °C above the 1993-2016 average. A hit.

A forecast close to 33% for each third says that, this time, the systems see no shift in the odds. That is worth knowing, and it is not counted as a miss. After three monthly checks, the score is three hits and two misses, with one month without a signal: far too short a record to judge the forecasts. Only a long record shows how far these odds can be trusted. Turning seasonal forecasts into information that water managers in Crete can act on is what SEASONEXT is about.

How to read the figure: "normal" is the middle third of the Novembers of 1993-2016 (grey dots). The forecast is the average of 10 Copernicus (C3S) seasonal forecast systems; the observations come from ERA5, a reanalysis that combines weather observations with a weather model.

Data: C3S seasonal forecasts and ERA5. Contains modified Copernicus Climate Change Service information 2026.

SEASONEXT is led by Hydromech, the Hydrology and Hydraulic Engineering Laboratory, TUC.

Έπεσαν μέσα τα εποχικά προγνωστικά για τον Νοέμβριο; Βροχή: στις αρχές Οκτωβρίου τα προγνωστικά δεν έδιναν σαφές σήμα (34% πιο ξηρός, 33% κανονικός, 32% πιο υγρός από το κανονικό), σχεδόν όπως χωρίς καμία πληροφορία. Ο Νοέμβριος έφερε 48 mm στην Κρήτη κατά το ERA5, περίπου τα τρία τέταρτα του μέσου όρου των Νοεμβρίων 1993-2016 (63 mm), ακριβώς στο όριο ανάμεσα σε ξηρό και κανονικό. Χωρίς σήμα, δεν υπάρχει βαθμολογία. Θερμοκρασία: τα προγνωστικά έδιναν 54% πιθανότητα για μήνα θερμότερο από το κανονικό, και ήταν: 16,2 °C, περίπου 0,8 °C πάνω από τον μέσο όρο του 1993-2016. Επιτυχία. Μετά από τρεις μηνιαίους ελέγχους: τρεις επιτυχίες, δύο αστοχίες και ένας μήνας χωρίς σήμα.

#SeasonalForecasting #Copernicus #Crete #WaterManagement

## X and Bluesky

How did the seasonal forecasts do for Crete in November? Rain: no clear signal (34/33/32%), and it came in on the line between dry and normal. Temperature: they leaned warm (54%), and it was warm, about 0.8 °C above normal. After three months: 3 hits, 2 misses.

## Alt text

Graphic titled "Did the forecasts get November right?", two panels for November 2026 in Crete. Rainfall: forecast chances of 34% drier, 33% near normal and 32% wetter than normal, no clear signal; the observed 48 mm sits on the line between the dry and normal thirds, just above their boundary at 46 mm. Temperature: forecast chances of 15% cooler, 31% near normal and 54% warmer than normal; the observed 16.2 degrees C is in the warm third, above its lower edge of 15.9 degrees C.

## Sources and checks

- Forecast: C3S seasonal-monthly-single-levels, start October 2026, lead month 2 (November). 10 systems: ECMWF 51, UKMO 610, Meteo-France 9, DWD 22, CMCC 4, NCEP 2, JMA 4, ECCC 4 and 5, BoM 2. Tercile probabilities per system against its own 1993-2016 hindcast, averaged with equal weights. Multi-system: rainfall 34 / 33 / 32% (34.3 + 33.2 + 32.5; rounded as in the figure, so they add to 99), temperature 15 / 31 / 54%.
- Rainfall, systems: leaned dry DWD 44%, ECCC 4 45%, ECCC 5 55%; leaned near normal ECMWF 47%; leaned wet UKMO 40%; no lean (largest chance below 40%) BoM 39%, CMCC 34%, JMA 35%, Meteo-France 39%, NCEP 38%. Hence "three dry, one near normal, one wet, five no lean". Multi-system largest chance 34% < 40%: no signal, not scored.
- Temperature, systems: leaned warm BoM 68%, CMCC 48%, ECCC 4 75%, ECCC 5 45%, ECMWF 67%, NCEP 53%, UKMO 68%; leaned near normal JMA 45%, Meteo-France 47%; DWD no lean (36% near normal and warm).
- Observed: ERA5 monthly means, Crete land points, terciles from 1993-2016.
- Rainfall: observed 47.9 mm; thirds split at 46.4 and 75.7 mm; 1993-2016 mean 62.7 mm (47.9 / 62.7 = 0.76, "about three quarters"). 1.5 mm above the dry/normal boundary, within a tenth of the middle third's width (2.9 mm): "on the line". Not scored (no signal).
- Temperature: observed 16.16 °C; thirds split at 15.01 and 15.89 °C; 1993-2016 mean 15.38 °C (difference 0.78 °C, "about 0.8 °C"). 0.27 °C above the boundary, clear of the line: a hit.
- Scorecard so far (as in the September and October posts): September rain hit, temperature miss; October rain hit, temperature miss; November rain no signal, temperature hit. 3 hits, 2 misses, 1 no signal.
- Figure: scripts/forecast_vs_reality.py 2026-11, 1350 x 1350 px, checked by eye. The no-signal caption was shortened in the script so it fits the width.
