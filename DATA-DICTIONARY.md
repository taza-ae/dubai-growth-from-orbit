# Table guide

Each of the 5 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `added_built_ha` | Built gain band in hectares or All |
| `cells` | Eligible cell count |
| `greener` | Vegetation gain ≥1 ha |
| `brighter` | Positive night radiance change |
| `both` | Both conditions |
| `both_pct` | Both as % of eligible cells |
| `both_half_ha` | Both with green gain ≥0.5 ha |
| `both_two_ha` | Both with green gain ≥2 ha |
| `median_green_change_ha` | Median change in vegetation area, hectares |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [sample-tests](analysis/sample-tests.csv) · 9 rows

`sample`, `cells`, `green_min_ha`, `light_above`, `green`, `brighter`, `both`, `only_green`, `only_brighter`, `neither`, `both_pct`, `median_green_ha`, `median_radiance_change`

### [stability](analysis/stability.csv) · 4 rows

`two_dates`, `cells`, `both`, `only_brighter`, `only_green`, `neither`

### [thresholds](analysis/thresholds.csv) · 16 rows

`sample`, `cells`, `green_min_ha`, `light_above`, `green`, `brighter`, `both`, `only_green`, `only_brighter`, `neither`, `both_pct`, `median_green_ha`, `median_radiance_change`
