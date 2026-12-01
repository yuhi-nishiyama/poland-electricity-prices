# Wind–price gap per GW: matched-day extension

## Research question

How large was the observed price gap relative to the wind-output gap in matched days in February 2024 and 2025? Does the result change when the demand-matching tolerance changes?

## Data and method

This secondary analysis uses the saved, rounded aggregate outputs in [03_february_wind.ipynb](03_february_wind.ipynb), covering the Polish bidding zone. For each year and tolerance, divide the mean paired price gap (low-wind minus high-wind day, EUR/MWh) by the mean paired wind gap (high-wind minus low-wind day, GW). For the pooled statistic, weight both gaps by the number of pairs before dividing. This is a ratio of means, not the mean of individual pair ratios or a regression coefficient.

| Demand tolerance (GW) | 2024 pairs | Mean price gap | Mean wind gap | 2025 pairs | Mean price gap | Mean wind gap |
|---|---:|---:|---:|---:|---:|---:|
| 0.25 | 9 | 17.24 | 4.33 | 7 | 19.63 | 1.98 |
| 0.50 | 10 | 15.26 | 4.05 | 7 | 19.63 | 1.98 |
| 1.00 | 12 | 17.40 | 4.01 | 9 | 14.25 | 1.76 |

## Results

Observed price gap per GW of wind-output gap (EUR/MWh per GW):

| Demand tolerance (GW) | February 2024 | February 2025 | Pooled |
|---|---:|---:|---:|
| 0.25 | 3.98 | 9.91 | 5.54 |
| 0.50 | 3.77 | 9.91 | 5.33 |
| 1.00 | 4.34 | 8.10 | 5.27 |

At the main 0.50 GW tolerance, the normalized gap was approximately EUR 3.77/MWh per GW in 2024 and EUR 9.91/MWh per GW in 2025 (about 2.63 times larger). The 2025 ratio is higher under all three tolerances. The pooled ratio remains positive under all specifications.

## Interpretation

This suggests the observed wind–price relationship may differ across market conditions. A possible hypothesis is that the supply curve was steeper or marginal generation more expensive in February 2025. Fuel prices, imports, solar output, plant availability and other factors must be tested before making that interpretation. The smaller wind gap in the 2025 matched sample also contributes mechanically to the larger ratio.

## Limitations

These are descriptive ratios of rounded aggregate results, not marginal effects, causal estimates or predictions. The samples are small, selected by matching and overlap across tolerance specifications. No confidence intervals or significance tests are computed from the aggregate data. The source API was not accessible during this extension, so the original observations were not downloaded or rerun. A full-year multivariable analysis using underlying observations and day-ahead forecasts remains future work.

## Reproduce the secondary calculations

```python
rows = [
    # tolerance, n24, p24, w24, n25, p25, w25
    (0.25, 9, 17.24, 4.33, 7, 19.63, 1.98),
    (0.50, 10, 15.26, 4.05, 7, 19.63, 1.98),
    (1.00, 12, 17.40, 4.01, 9, 14.25, 1.76),
]
for t, n24, p24, w24, n25, p25, w25 in rows:
    pooled = (n24*p24 + n25*p25) / (n24*w24 + n25*w25)
    print(f"{t:.2f}: {p24/w24:.2f}, {p25/w25:.2f}, {pooled:.2f}")
```
