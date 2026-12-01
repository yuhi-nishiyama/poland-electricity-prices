# Electricity prices in Poland

When are day-ahead wholesale prices highest, and what happened in February 2025? This project covers the Polish bidding zone (PL), including Warsaw and Kraków. All hours refer to Polish local delivery time.

## Project structure

| Notebook | Research focus | Status |
|---|---|---|
| [00 — Annual overview](00_annual_overview.ipynb) | Annual and monthly prices; research questions | Completed descriptive overview |
| [01 — Monthly price analysis](01_monthly_price_analysis.ipynb) | Research question 1: February wind/demand and price gaps; other monthly differences | Monthly comparisons and exploratory OLS complete; higher-frequency model planned |
| [02 — Weekday and weekend analysis](02_weekday_weekend_analysis.ipynb) | Research question 2: weekend overnight prices, weekday-specific demand and supply-side explanations | Annual profile approximation and seasonal analysis complete; overnight demand timing and supply tests pending |
| [03 — Business implications](03_business_insights.ipynb) | Flexible consumption and procurement savings | November profile-based scenario calculated; full-year backtest pending |
| 04 — Future work | Day-ahead price forecasting | Research roadmap only |

## Key findings

- February 2025 wholesale prices were 76.2% higher year on year, while average onshore wind output fell from 3.80 to 1.96 GW (approximately 48%). Average electricity load was almost unchanged (20.28 versus 20.30 GW).
- Among 17 pairs of days with similar electricity demand, the lower-wind day was more expensive in 16 pairs (94.1%). The average paired premium was €15.26/MWh in February 2024 and €19.63/MWh in February 2025.
- These are observed associations, not estimates of the causal effect of wind generation.

## Start with two full years

Across 8,784 delivery hours in 2024 and 8,760 in 2025, the mean price rose from €96.26 to €104.29/MWh (+8.3%). Weekday prices peaked at 19:00 in both annual profiles. The weekend peak moved from 19:00 to 20:00. Looking only at November would have reversed the direction of that weekend shift (17:00 to 16:00).

![Monthly average prices in Poland, 2024 and 2025](images/annual-monthly-prices.png)

## Weekday/weekend and seasonal follow-up

[02 — Weekday and weekend analysis](02_weekday_weekend_analysis.ipynb) now prioritizes both full calendar years. Saved annual group peaks and monthly peak-hour summaries show that 45 of 48 monthly year/day-type groups peak at or after 16:00. Approximate readings from the saved annual graph suggest a substantial weekday morning premium in both years. Within weekends, overnight (00–05) prices exceed midday (10–15) prices in both years: approximately €79 versus €50/MWh in 2024 and €96 versus €52/MWh in 2025. The weekday–weekend price gap narrows overnight; a small weekend premium appears around midnight in 2025, within graph-reading uncertainty. These are two distinct comparisons, and the causes remain unknown.

**Research hypothesis:** Do Friday and Saturday nights show a slower decline in national electricity demand than Sunday–Thursday nights? Notebook 02 now includes weekday-by-hour heatmaps, evening-anchored 21:00–05:00 load trajectories (absolute load and change from 21:00), holiday exclusions, month-standardized comparisons, and week-clustered regressions. It also compares weekend overnight versus midday demand, generation and residual load. Household late-night activity is only a hypothesis; national demand data cannot identify sleep patterns or nightlife without household consumption and time-use evidence.

The new tests have not yet been executed on real data. GitHub Actions has accessed the price API and executed notebook 00, but an HTTP 429 interrupted the first run; a rate-limited rerun was initiated. November remains supplementary.

## Why examine February?

February had the largest year-on-year monthly difference. Its mean price rose from €75.95 to €133.82/MWh (+76.2%). Of 28 days in February 2025, 27 averaged over €100/MWh, compared with one of 29 a year earlier. [Fortum’s market review](https://www.fortum.pl/gaz-i-prad/blog/lutowy-raport-z-rynku-energii-elektrycznej-najwazniejsze-czynniki-wyplywajace-na-wysokosc-cen) pointed to weak renewables, high gas prices and strong demand. We tested one implication: when power demand was similar, were lower-wind days more expensive?

| February | Mean onshore wind output | Mean electricity load | Matched day pairs | Lower-wind day more expensive | Mean paired price difference |
|---|---:|---:|---:|---:|---:|
| 2024 | 3.80 GW | 20.28 GW | 10 | 9 of 10 | +€15.26/MWh |
| 2025 | 1.96 GW | 20.30 GW | 7 | 7 of 7 | +€19.63/MWh |

![February wind output and price by day, coloured by demand; lines connect matched days](images/february-wind.png)

Each dot represents a day. Within each February, we paired days from the lower and upper halves of wind output when their mean loads differed by at most 0.50 GW. Each day was used at most once. Lower-wind days cost more in 16 of the 17 pairs. Mean price gaps stayed positive in both years at tolerances of 0.25 and 1.00 GW.

### Sensitivity to the demand-matching tolerance

| Maximum load difference | 2024: pairs with positive price gap | 2024: mean price gap | 2025: pairs with positive price gap | 2025: mean price gap |
|---|---:|---:|---:|---:|
| 0.25 GW | 9/9 | +€17.24/MWh | 7/7 | +€19.63/MWh |
| 0.50 GW | 9/10 | +€15.26/MWh | 7/7 | +€19.63/MWh |
| 1.00 GW | 11/12 | +€17.40/MWh | 8/9 | +€14.25/MWh |

The average price gap remains positive under all three matching specifications. This makes the direction of the observed relationship less sensitive to the selected tolerance, although the samples remain small and overlap across specifications.

### Interpretation and limitations

Monthly mean load was nearly identical across the two Februaries, while mean onshore wind output fell by about 48%. The matched comparisons support an association between lower wind and higher prices. The number of matched days is small. Realized wind and load can differ from day-ahead forecasts, and fuel prices, trade and plant availability also affect prices. The paired gaps do not measure wind’s share of the year-on-year increase.

## Additional analysis: wind–price gap per GW

Using the saved matched-day aggregates at the 0.50 GW load tolerance, the mean price gap divided by the mean wind-output gap was approximately €3.77/MWh per GW in 2024 and €9.91/MWh per GW in 2025. The latter was about 2.63 times larger. The 2025 ratio was higher at all three matching tolerances. The pooled ratio was €5.33/MWh per GW at the main tolerance. These are descriptive ratios, not causal effects or regression coefficients.

See [01 — Monthly price analysis](01_monthly_price_analysis.ipynb) for the sensitivity table and reproduction code.

## Monthly follow-up (completed) and next research step

The [monthly follow-up](01_monthly_price_analysis.ipynb) uses 24 months of data: summer prices fell about 13%, wind rose about 35%, and demand fell about 5%. Both December transitions had higher wind and lower European gas benchmark prices. Exploratory four-predictor monthly OLS has an in-sample R² of 0.781; wind is negatively associated with price and gas positively, with specification sensitivity. Extend this analysis to higher-frequency data over the full 2024–2025 period using multivariable regression. Estimate the conditional association between a 1 GW decrease in wind generation and wholesale prices, accounting for electricity demand, solar output, natural gas prices, cross-border electricity flows, temperature and calendar effects where reliable data are available. Use day-ahead forecasts where possible, distinguish forecast-based analysis from retrospective analysis, and report uncertainty and robustness checks. This higher-frequency extension has not yet been executed.

### Single-month exclusion robustness (completed)

The baseline monthly regression estimates a wind coefficient of −€13.90/MWh per additional GW, conditional on solar, demand and the European gas benchmark. Using the same 24-month snapshot, we refitted the model 24 times, omitting one month at a time. The coefficient ranged from −€15.09 to −€12.35/MWh per GW; all 24 HC3 95% confidence intervals lay below zero. Excluding February 2025 yielded −€15.09/MWh per GW (95% CI −20.60 to −9.59). The baseline association therefore does not depend on a single month. These overlapping fits are not independent tests; the year-on-year difference specification remains less conclusive, serial dependence is unaddressed, and the results do not establish causality. See [notebook 01, section 12](01_monthly_price_analysis.ipynb). The sensitivity analysis uses the historical snapshot; the separate GitHub Actions runner can retrieve Energy-Charts data.

## Business application: flexible electricity consumption

[03 — Business implications](03_business_insights.ipynb) evaluates a hypothetical shift of 10 MWh from weekday 17:00 to weekend 17:00 using saved observed November group-average wholesale prices. Energy consumption is unchanged.

| November | Weekday price at 17:00 | Weekend price at 17:00 | Modeled gross savings for 10 MWh |
|---|---:|---:|---:|
| 2024 | €229.46/MWh | €132.25/MWh | €972.10 (42.4% of modeled baseline) |
| 2025 | €183.11/MWh | €139.21/MWh | €439.00 (24.0% of modeled baseline) |

These are scenario estimates for the flexible wholesale energy component only, not actual business savings or a full-year backtest. Weekend capacity and workload flexibility are assumed. Spot-price pass-through, tariffs, taxes, staffing and operating constraints determine actual savings.

Notebook 03 also provides a reproducible 2025 full-year simulation comparing a fixed 17:00 schedule, a schedule learned from 2024 prices, and daily scheduling using published day-ahead prices. Equal energy use is enforced. The initial API retrieval failed at DNS resolution on 2026-12-01; a subsequent GitHub Actions run successfully executed the earlier notebook. Revised outputs are not yet verified or published here. Its code includes daily, monthly and strategy-level CSV export for Tableau.

## Future work — day-ahead price forecasting

This is a research roadmap, not a completed model. The present project focuses on descriptive analysis and business scheduling using published prices. A future forecasting study could:

1. Define the prediction cutoff before the day-ahead auction and the target (next-day delivery-hour prices).
2. Collect historical prices, calendar features and only weather, demand and generation forecasts available at the cutoff.
3. Compare seasonal-naive baselines with LightGBM or other regression models using chronological rolling validation.
4. Evaluate MAE and RMSE on a held-out period, report performance during price spikes, and test whether forecast-based scheduling improves net procurement costs.

No model has been trained or validated and no forecast accuracy is claimed. Forecasting is distinct from scheduling after prices are published.

## Reproduce the analysis

Run each notebook from top to bottom with Python, pandas and Matplotlib; the monthly regression also requires numpy and statsmodels. The monthly extension has a fixed snapshot and source references. Data come from the [Energy-Charts API](https://api.energy-charts.info/). Day-ahead prices are credited to Bundesnetzagentur / SMARD.de. Wind and load are credited to Energy-Charts. Subhourly records are aggregated before comparing days or years.

- [00 — Annual overview](00_annual_overview.ipynb)
- [01 — Monthly price analysis](01_monthly_price_analysis.ipynb)
- [02 — Weekday and weekend analysis](02_weekday_weekend_analysis.ipynb)
- [03 — Business implications](03_business_insights.ipynb)

The notebooks now emphasize concise findings, readable charts and clearly labeled units. Historical monthly results are reproducible from [data/monthly_energy_snapshot_2024_2025.csv](data/monthly_energy_snapshot_2024_2025.csv). The [API collection script](scripts/fetch_monthly_energy.py) combines Energy-Charts and IMF/FRED into a separate monthly CSV and reports differences from the historical snapshot. The new source integration is not yet verified; it does not overwrite the snapshot or silently replace its regression results.

The [rate-limited GitHub Actions run](https://github.com/yuhi-nishiyama/poland-electricity-prices/actions/runs/46636930272) completed all four notebooks using the earlier code. New overnight tests and revised presentation are being validated separately. [Latest workflow runs](https://github.com/yuhi-nishiyama/poland-electricity-prices/actions).
