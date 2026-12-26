[![What changed where the built footprint grew in Dubai?](cover.jpg)](https://taza.ae/)

# Did growing parts of Dubai get greener and brighter?

**Of 303 predominantly land grid cells that gained at least a hectare of built surface, 113 also gained at least a hectare of vegetation and became brighter at night from 2015 to 2020.**

In the same sample, 246 cells became brighter and 142 crossed the vegetation threshold. Lowering the green gain threshold to half a hectare puts 141 cells in both groups. Raising it to two hectares gives 82.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-growth-from-orbit/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-growth-from-orbit/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![What else grew alongside buildings?. Dubai · 303 land-dominant cells gaining 1+ ha of built surface, 2015–20. Counts overlap. Greener means at least one extra hectare of vegetation.](chart.png)

> The three signals can occur in different corners of a square. GHSL estimates interpolate between observations, light spills across boundaries and vegetation varies with the season. A positive change may be small. The top growth band has only seven cells. No causal link is implied.

## بالعربية

<p dir="rtl" lang="ar">من بين ٣٠٣ مربعات زادت فيها المساحة المبنية هكتاراً على الأقل، زادت المساحة الخضراء هكتاراً على الأقل واشتد الضوء ليلاً في ١١٣ مربعاً بين ٢٠١٥ و٢٠٢٠.</p>

## Method

**2015 and 2020 · 5 rows**

Match the same 1 km grid identifiers across the four tables. Keep cells with at least 99 hectares inside the study area and land share ≥0.90. Use 2020 minus 2015 for built surface (GHSL), dry-season vegetation area (Landsat NDVI >0.20) and annual VIIRS radiance. Restrict to at least one additional hectare of built surface. Brighter means any positive radiance change. Aggregate by added built area and vary the vegetation threshold. The All row includes the other four bands.

[GHSL GHS-BUILT-S R2023A](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php), © European Union 1995–2026, European Commission JRC, CC BY 4.0. Landsat courtesy of the U.S. Geological Survey. [VIIRS Nighttime Lights V2](https://eogdata.mines.edu/products/vnl/) by Earth Observation Group via OpenLandMap and WorldPop, CC BY 4.0. Taza [surface](https://github.com/taza-ae/dubai-from-space) and [night light](https://github.com/taza-ae/dubai-night-lights) series.

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-growth-from-orbit/embed.html) · [Standalone HTML](embed.html)

Taza’s derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza and the upstream data sources and indicate changes. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [Did growing parts of Dubai get greener and brighter?](https://github.com/taza-ae/dubai-growth-from-orbit) · European Commission JRC · USGS Landsat · EOG VIIRS

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-growth-from-orbit/embed.html" title="Did growing parts of Dubai get greener and brighter?" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-growth-from-orbit/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-growth-from-orbit/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
