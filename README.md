# Electricity prices in Poland (2024–2025)

**[Business brief (PDF, one page)](reports/poland-electricity-business-brief.pdf)**

**When is electricity expensive, why does it change, and how can businesses save?**

## Read the results

| Report | Main finding | Technical appendix |
|---|---|---|
| [00 — Annual overview](00_annual_overview.ipynb) | Mean wholesale prices rose 8.3% in 2025. | [Code](00_annual_overview_methods.ipynb) |
| [01 — Price drivers](01_monthly_price_analysis.ipynb) | Low wind output was associated with higher prices. | [Code](01_monthly_price_methods.ipynb) |
| [02 — Weekend prices](02_weekday_weekend_analysis.ipynb) | Weekend nights cost more than midday; solar output is almost absent. | [Code](02_weekday_weekend_methods.ipynb) |
| [03 — Business savings](03_business_insights.ipynb) | Flexible scheduling reduced modeled 2025 wholesale energy costs by up to 55.1%. | [Code](03_business_methods.ipynb) |

![Polish electricity price trends](images/annual-monthly-prices.png)

**Business takeaway:** Check published day-ahead prices before scheduling flexible electricity use. The modeled savings apply to the wholesale energy component, not the entire bill.

## Data and reproducibility

- [Energy-Charts](https://api.energy-charts.info/): Polish bidding-zone prices (Bundesnetzagentur / SMARD.de), actual generation and load. Local delivery time, EUR/MWh.
- [Historical monthly dataset](data/monthly_energy_snapshot_2024_2025.csv): fixed snapshot, with ENTSO-E, Ember and IMF/FRED inputs as documented in the 01 appendix.
- [API data collection](scripts/fetch_monthly_energy.py): separate Energy-Charts and IMF/FRED monthly dataset; the historical snapshot remains unchanged.
- [Verified analysis run](https://github.com/yuhi-nishiyama/poland-electricity-prices/actions/runs/46646553679): 17,544 hourly prices, demand/generation tests, cost simulation and monthly API collection.
- [Latest GitHub Actions](https://github.com/yuhi-nishiyama/poland-electricity-prices/actions): reruns execute the technical appendices.

The short reports are dated historical results. Detailed code, source definitions, sensitivity checks and limitations are in the appendices. Observed associations do not prove causality.

## Future work — day-ahead price forecasting

Compare a seasonal baseline and LightGBM using only information available before the day-ahead auction. Validate on future periods. No forecasting model has yet been validated.
