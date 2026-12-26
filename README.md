The 2026 El Niño reached 2.7°C on NOAA's traditional index in September–November, the highest since 1950, but 2.2°C on the relative index NOAA has used officially since February 2026, below 1982–83, 1997–98 and 2015–16. El Niño and La Niña measured by NOAA's two Oceanic Niño Indices for every three-month season since 1950: the traditional index (ONI), the temperature of the central Pacific (the Niño 3.4 region) above or below normal, and the relative index (RONI), which NOAA has used for official monitoring since February 2026. With NOAA's own El Niño and La Niña classification, a list of every episode, and weekly temperatures in four Pacific regions since September 1981.

## What stands out

Whether the 2026 El Niño is the strongest on record depends on the yardstick. On the traditional index it reached 2.7°C above normal in September–November 2026, the highest since 1950, beating 2015–16 (2.6°C) and 1997–98 (2.4°C), and it was still rising. On the relative index, which subtracts the warming of the whole tropics, it reached 2.2°C, below 1982–83 (2.4°C), 1997–98 and 2015–16 (both 2.3°C). Part of this year's record heat in the central Pacific is background warming across the tropical oceans.

## Stories from this data

- [Why did a record El Niño rank only fourth?](https://datahub.io/blog/el-nino-record): The central Pacific just had its hottest three months since 1950, yet on NOAA’s new index the 2026 El Niño ranks only fourth.

## Data

- `seasons`: one row per overlapping three-month season (DJF, JFM, …) since 1950: Niño 3.4 temperature, ONI and RONI, and NOAA's phase for each (El Niño, La Niña or neutral).
- `episodes`: every El Niño and La Niña episode on each index, with its first and last season, length and peak.
- `nino-weekly`: weekly sea surface temperature and its difference from normal in the Niño 1+2, 3, 3.4 and 4 regions since September 1981.

## Coverage and method

Both indices are three-month averages of ERSSTv6 temperatures. ONI measures Niño 3.4 against centred 30-year base periods updated every five years. RONI measures against a fixed 1991–2020 base, subtracts the average anomaly across the tropics (20°N–20°S) and rescales the result to ONI's variance, so a warming world does not read as a permanent El Niño. NOAA marks an El Niño (La Niña) when the index is at or above +0.5°C (at or below −0.5°C) for at least five consecutive overlapping seasons; the phases here are copied from the colours in NOAA's published tables, which NOAA applies to its rounded values, so a reading of 0.46 can count as El Niño. The latest seasons can be revised slightly. Weekly figures come from a different product (OISST) against the 1991–2020 average.

Run `python3 scripts/build.py` to rebuild the CSVs from the NOAA files in `archive/`. This is a frozen snapshot retrieved on 13 December 2026.

## Source and licence

NOAA Climate Prediction Center: [ONI](https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt) and [its table](https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/), [RONI](https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt) and [its table](https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/), [weekly Niño region temperatures](https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for); [NWS statement on RONI](https://www.weather.gov/media/notification/pdf_2026/pns26-05_Relative_ONI.pdf). Works of the US federal government, in the public domain. Compiled by DataHub.
