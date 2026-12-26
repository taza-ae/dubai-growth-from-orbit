# Comparing built surface, vegetation and light

From the repository root use `python3 analysis/reproduce.py --check` with Python 3.9 or later. Omit `--check` to rebuild all three tables and both SVGs. To work offline add `--inputs /path/to/parent` with local copies of `dubai-from-space` and `dubai-night-lights` below that directory. The script verifies the four SHA-256 digests in [sources.json](../sources.json). It checks for duplicate or unmatched grid keys and reconciles all five rows of [data.csv](../data.csv).

## Units and choices

Each input uses the same 1 km grid in UTM zone 40N. The four files provide built hectares, hectares of vegetation, annual night radiance and the cell metadata. Changes subtract 2015 from 2020. Decimal subtraction preserves the published precision. GHSL models both built epochs. Vegetation counts 30 m non-water pixels with dry-season median NDVI above 0.20. The annual VIIRS V2.1 composite gives mean radiance in nW/cm²/sr. A square qualifies if the vegetation change **reaches** the specified hectare gain and the radiance change **exceeds** its threshold.

## Tables and figures

- [sample-tests.csv](sample-tests.csv) gives nine selections. Main requires ≥99 ha in the region, land share ≥0.90 and ≥1 additional built hectare. Each alternative changes the condition named in `sample`. The `area_98_to_under_99` row isolates newly included squares. The `built_0_to_under_1` group is outside the main sample. The `three_year_medians` row keeps the main sample and changes only vegetation and radiance to the difference between median 2019–21 and median 2014–16 values per cell. The last two columns report medians across the selected squares.
- [thresholds.csv](thresholds.csv) varies the green gain and light increase required across the same 303 squares. Raising either cutoff can only shrink the group passing both. [The matrix](thresholds.svg) shows its size. These are illustrative cutoffs, independent of the underlying NDVI classification.
- [stability.csv](stability.csv) compares the two-date group in each row to the three-year-median group in each outcome column. The last four columns sum to the row total. The diagonal counts squares that stay in the same category. [The tile chart](four-outcomes.svg) depicts the original row totals.

In the first two tables, `green` and `brighter` include `both`. Sum only `both`, `only_green`, `only_brighter` and `neither` to recover the denominator. The unit is one square regardless of how much it gained. Comparing shares across overlapping selections is descriptive. Adjacent squares can share satellite pixels and sources of light.

Taza calculations using [GHSL GHS-BUILT-S R2023A](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php), © European Union 1995–2026, European Commission JRC, CC BY 4.0, Landsat courtesy of the U.S. Geological Survey and EOG [VIIRS V2](https://eogdata.mines.edu/products/vnl/) via OpenLandMap, with the WorldPop land mask. Upstream study extent from geoBoundaries, © OpenStreetMap contributors. See [credits](../NOTICE.md).
