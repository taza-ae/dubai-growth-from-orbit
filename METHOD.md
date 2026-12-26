# When Dubai built up, where did green cover and light grow together?

2015 and 2020 · Taza

## Main sample

Match the same 1 km grid identifiers across the four tables. Keep cells with at least 99 hectares inside the study area and land share ≥0.90. Use 2020 minus 2015 for built surface (GHSL), dry-season vegetation area (Landsat NDVI >0.20) and annual VIIRS radiance. Restrict to at least one additional hectare of built surface. Brighter means any positive radiance change. Aggregate by added built area and vary the vegetation threshold. The All row includes the other four bands.

[GHSL GHS-BUILT-S R2023A](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php), © European Union 1995–2026, European Commission JRC, CC BY 4.0. Landsat courtesy of the U.S. Geological Survey. [VIIRS Nighttime Lights V2](https://eogdata.mines.edu/products/vnl/) by Earth Observation Group via OpenLandMap and WorldPop, CC BY 4.0. Taza [surface](https://github.com/taza-ae/dubai-from-space) and [night light](https://github.com/taza-ae/dubai-night-lights) series.

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

The three signals can occur in different corners of a square. GHSL estimates interpolate between observations, light spills across boundaries and vegetation varies with the season. A positive change may be small. The top growth band has only seven cells. No causal link is implied.

Does more vegetation mean there is a new park?

Landscaping, planted gardens or other vegetation can change the signal. The satellite measure does not classify public access, shade or quality.

## Detailed checks

Comparing built surface, vegetation and light · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
