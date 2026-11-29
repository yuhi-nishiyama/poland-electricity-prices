# Electricity prices in Poland

When are day-ahead wholesale prices highest, and what happened in February 2025? This project covers the Polish bidding zone (PL), including Warsaw and Kraków. All hours refer to Polish local delivery time.

## Start with two full years

Across 8,784 delivery hours in 2024 and 8,760 in 2025, the mean price rose from €96.26 to €104.29/MWh (+8.3%). Weekday prices peaked at 19:00 in both annual profiles. The weekend peak moved from 19:00 to 20:00. Looking only at November would have reversed the direction of that weekend shift (17:00 to 16:00).

![Monthly average prices in Poland, 2024 and 2025](annual-monthly-prices.png)

## Why examine February?

February had the largest year-on-year monthly difference. Its mean price rose from €75.95 to €133.82/MWh (+76.2%). Of 28 days in February 2025, 27 averaged over €100/MWh, compared with one of 29 a year earlier. [Fortum’s market review](https://www.fortum.pl/gaz-i-prad/blog/lutowy-raport-z-rynku-energii-elektrycznej-najwazniejsze-czynniki-wyplywajace-na-wysokosc-cen) pointed to weak renewables, high gas prices and strong demand. We tested one implication: when power demand was similar, were lower-wind days more expensive?

| February | Mean onshore wind output | Mean electricity load | Matched day pairs | Lower-wind day more expensive | Mean paired price difference |
|---|---:|---:|---:|---:|---:|
| 2024 | 3.80 GW | 20.28 GW | 10 | 9 of 10 | +€15.26/MWh |
| 2025 | 1.96 GW | 20.30 GW | 7 | 7 of 7 | +€19.63/MWh |

![February wind output and price by day, coloured by demand; lines connect matched days](february-wind.png)

Each dot represents a day. Within each February, we paired days from the lower and upper halves of wind output when their mean loads differed by at most 0.50 GW. Each day was used at most once. Lower-wind days cost more in 16 of the 17 pairs. Mean price gaps stayed positive in both years at tolerances of 0.25 and 1.00 GW.

Monthly mean load was nearly identical across the two Februaries, while mean onshore wind output fell by about 48%. The matched comparisons support an association between lower wind and higher prices. The number of matched days is small. Realized wind and load can differ from day-ahead forecasts, and fuel prices, trade and plant availability also affect prices. The paired gaps do not measure wind’s share of the year-on-year increase.

## Reproduce the analysis

Run each notebook from top to bottom with Python, pandas and Matplotlib. Data come from the [Energy-Charts API](https://api.energy-charts.info/). Day-ahead prices are credited to Bundesnetzagentur / SMARD.de. Wind and load are credited to Energy-Charts. Subhourly records are aggregated before comparing days or years.

- [Annual overview and market context](00_annual_overview.ipynb)
- [February wind and demand comparison](03_february_wind.ipynb)
- [November 2024 hourly profile](01_hourly_prices.ipynb)
- [November year-on-year comparison](02_november_comparison.ipynb)
