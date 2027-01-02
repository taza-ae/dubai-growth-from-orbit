<p align="center"><a href="https://taza.ae/research/studies/dubai-growth-from-orbit/?utm_source=github&utm_medium=referral&utm_campaign=dubai-growth-from-orbit&utm_content=cover"><img src="cover.jpg" alt="Of 303 growing grid squares, 113 became brighter and added at least a hectare of vegetation. Smoothing the two endpoints reduced that count to 92." width="100%"></a></p>

# When Dubai built up, where did green cover and light grow together?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669088.svg)](https://doi.org/10.5281/zenodo.25669088) &nbsp; **2015 and 2020** · [Read the study on Taza](https://taza.ae/research/studies/dubai-growth-from-orbit/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-growth-from-orbit/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-growth-from-orbit) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**In the parts of Dubai where the built footprint grew by at least a hectare, brighter nights were common. Extra greenery was less certain.** Of the 303 one-kilometre squares in Taza’s main sample, 246 brightened between 2015 and 2020. Of those, 113 also gained at least one hectare of mapped vegetation.

The result depends on which years you look at. Replace each year’s light and vegetation readings with the middle value across three years and the count falls from **113 to 92**. Just **84 squares** qualify both ways. A satellite comparison can look quite different with the same map and the same definition of growth.

[Four outcomes under different rules](analysis/sample-tests.csv) · [Which squares changed groups](analysis/stability.csv) · [16 pairs of thresholds](analysis/thresholds.csv) · [Calculations](analysis/README.md)

## What the three measurements have in common

They share a square on a map. The built surface estimate measures ground under roofs. Landsat picks up vegetation during the dry season. VIIRS measures the light reaching a satellite at night. A roof at one end of a square, a planted verge at the other and light spilling over from a nearby road can all register in the same row.

A hectare is the area of a 100 m by 100 m square, one hundredth of a square kilometre. We set the same one-hectare minimum for growth in both built surface and mapped vegetation. For light the first test is simply whether annual radiance went up.

![Of 303 squares with at least one extra hectare of built surface, 113 met both tests, 133 brightened only, 29 cleared only the vegetation threshold and 28 cleared neither.](analysis/four-outcomes.svg)

| Change from 2015 to 2020 | Brighter | Same light or dimmer | All |
|---|---:|---:|---:|
| Gained at least 1 ha of mapped vegetation | **113** | 29 | 142 |
| Gained less than 1 ha or lost vegetation | 133 | 28 | 161 |
| **All squares** | **246** | **57** | **303** |

A brighter night image on its own tells us little about greenery here. **46%** of squares that brightened crossed the vegetation threshold, compared with **51%** of the other 57 squares. Even among the 133 that passed only the light test, a small increase in vegetation was possible. Half a hectare would count as a gain on the ground and still miss the one-hectare cutoff.

## Where the built footprint grew fastest

The share passing both tests rose across the four bands of added built surface. The most striking result comes from the smallest group. All seven squares that gained at least ten hectares of roof area also gained a hectare of vegetation. Six brightened.

| Added built surface | Squares | Gained ≥1 ha of vegetation | Brighter | Both | Share passing both | Median change in green area |
|---|---:|---:|---:|---:|---:|---:|
| 1 to under 2 ha | 149 | 64 | 113 | 46 | 30.87% | +0.63 ha |
| 2 to under 5 ha | 109 | 53 | 92 | 44 | 40.37% | +0.99 ha |
| 5 to under 10 ha | 38 | 18 | 35 | 17 | 44.74% | +0.945 ha |
| 10 ha or more | 7 | 7 | 6 | 6 | 85.71% | +14.67 ha |
| **All** | **303** | **142** | **246** | **113** | **37.29%** | **+0.90 ha** |

Drop the seven largest gains and the overall share moves just over one percentage point, to **36.15%**. At the other end of the scale, 1,746 squares on the same land and area criteria gained less than a hectare of built surface or stayed level. Of those, **225 (12.89%)** passed both tests. That comparison includes very different starting landscapes. It cannot tell us how vegetation or light would have changed in the absence of construction.

## A different way to read the same five years

Any one dry season can be unusual. So can a year of night lighting. We kept the 303 squares and the original built surface estimates fixed. For each square we took the median of 2014, 2015 and 2016 for vegetation, then compared it with the median of 2019, 2020 and 2021. We did the same calculation separately for light.

| Measure across 303 squares | 2015 against 2020 | Three-year medians |
|---|---:|---:|
| Median change in mapped vegetation | +0.90 ha | +0.36 ha |
| Gained at least 1 ha of vegetation | 142 | 104 |
| Brighter at night | 246 | 264 |
| Passed both tests | 113 | 92 |
| Share passing both | 37.29% | 30.36% |

The total hides movement in both directions. **29 of the original 113** still brightened but fell short on vegetation. **Eight other squares** joined the group that passed both tests. Using three years changes the time comparison and can smooth away genuine short-lived changes. The [full cross-tabulation](analysis/stability.csv) shows the movements between all four groups.

## How much brighter is brighter?

With the green cutoff fixed at one hectare, **106** squares still pass if the increase in radiance must exceed one unit. Require more than five units and the count drops to **78**. Conversely, accept half a hectare of green gain and any increase in light, and **141** qualify.

![Across 16 definitions, 31 to 141 of the 303 growth squares passed both tests. The main thresholds give 113.](analysis/thresholds.svg)

These cutoffs describe changes in satellite readings. They have no direct equivalent in pavement brightness or access to a public park. Landsat counts the full area of pixels that cross a vegetation threshold. A garden and a farm can both contribute. A line of trees too narrow to dominate a pixel may contribute nothing.

## Why a one-hectare change in the map filter adds 246 squares

The study starts with 5,226 grid squares covering mainland Dubai and nearby waters, excluding Hatta. The main filter keeps 2,049 squares with at least 90% land and at least 99 hectares counted inside the study region. The built growth rule leaves 303.

One kilometre does not divide evenly into 30 m pixels. A complete square can contain 33 rows of 33 pixel centres. Those 1,089 pixels add up to **98.01 hectares**. A 99-hectare filter can therefore discard a whole square well away from the edge of the map.

Lower that cutoff to 98 hectares and **246 additional squares** meet the growth rule. Of those, 245 have exactly 98.01 hectares in the source grid. The expanded result is **203 of 549, or 36.98%**, within a third of a percentage point of the original share. For this question, the choice of years made a much larger difference than nearly doubling the sample.

Both built surface dates are interpolated estimates from the European Commission’s GHSL model. The [surface method](https://github.com/taza-ae/dubai-from-space/blob/9ffb5812b3eb086680a4c7961601af6eb6b03f72/METHOD.md) and [night-light method](https://github.com/taza-ae/dubai-night-lights/blob/07d2b2999b0aa4444827d6234b26b02a77fcb8fa/METHOD.md) explain the different measurements. The figures describe changes within selected squares. They cannot establish when a particular roof went up or whether construction led to more planting.

## بالعربية

<p dir="rtl" lang="ar">بين عامي ٢٠١٥ و٢٠٢٠ زادت المساحة المبنية هكتاراً على الأقل في ٣٠٣ مربعات ضمن عينة الدراسة في دبي، مساحة كل منها كيلومتر مربع واحد. ازدادت شدة الإضاءة الليلية في ٢٤٦ مربعاً، وزادت مساحة الغطاء النباتي المرصود هكتاراً على الأقل في ١٤٢ مربعاً. واجتمع التغيّران في ١١٣ مربعاً، أي ٣٧٫٢٩٪ من العينة.</p>

<p dir="rtl" lang="ar">عند مقارنة وسيط القراءات في الأعوام ٢٠١٤–٢٠١٦ بوسيط الأعوام ٢٠١٩–٢٠٢١ انخفض العدد إلى ٩٢ مربعاً. واستوفى ٨٤ مربعاً الشرطين في المقارنتين. قد تقع الزيادة في البناء والغطاء النباتي والإضاءة في أجزاء مختلفة من المربع نفسه، ولا تثبت البيانات أن البناء أدّى إلى زيادة الغطاء النباتي.</p>

## The figures in brief

Of 303 predominantly land grid cells that gained at least a hectare of built surface, 113 also gained at least a hectare of vegetation and became brighter at night from 2015 to 2020.

In the same sample, 246 cells became brighter and 142 crossed the vegetation threshold. Lowering the green gain threshold to half a hectare puts 141 cells in both groups. Raising it to two hectares gives 82.

![What else grew alongside buildings?. Dubai · 303 land-dominant cells gaining 1+ ha of built surface, 2015–20](chart.png)


### Does the choice of years matter?

Among the 113 squares that gained at least one hectare of mapped vegetation and brightened from 2015 to 2020, 84 passed both tests again when each endpoint was replaced with a three-year median. The other 29 still brightened but fell short on vegetation. Eight squares joined the group, bringing the revised count to 92.

![Does the choice of years matter?](analysis/extra/chart.svg)

## Try it with your own selection

**[Set your own growth thresholds](https://taza-ae-dubai-data-desk.static.hf.space/dubai-growth-from-orbit/explore.html)**. Keep the same 303 land-dominant squares. Choose what counts as a meaningful change in vegetation and night light. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**Does more vegetation mean there is a new park?**

Landscaping, planted gardens or other vegetation can change the signal. The satellite measure does not classify public access, shade or quality.

**Can the two signals identify a specific development?**

Each eligible square can contain many land uses. Changes at opposite edges of the same square can pass both tests. Attribution to an individual project would require finer evidence.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [sample-tests](analysis/sample-tests.csv) · 9 rows
- [stability](analysis/stability.csv) · 4 rows
- [thresholds](analysis/thresholds.csv) · 16 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

Match the same 1 km grid identifiers across the four tables. Keep cells with at least 99 hectares inside the study area and land share ≥0.90. Use 2020 minus 2015 for built surface (GHSL), dry-season vegetation area (Landsat NDVI >0.20) and annual VIIRS radiance. Restrict to at least one additional hectare of built surface. Brighter means any positive radiance change. Aggregate by added built area and vary the vegetation threshold. The All row includes the other four bands.

[GHSL GHS-BUILT-S R2023A](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php), © European Union 1995–2026, European Commission JRC, CC BY 4.0. Landsat courtesy of the U.S. Geological Survey. [VIIRS Nighttime Lights V2](https://eogdata.mines.edu/products/vnl/) by Earth Observation Group via OpenLandMap and WorldPop, CC BY 4.0. Taza [surface](https://github.com/taza-ae/dubai-from-space) and [night light](https://github.com/taza-ae/dubai-night-lights) series.

The three signals can occur in different corners of a square. GHSL estimates interpolate between observations, light spills across boundaries and vegetation varies with the season. A positive change may be small. The top growth band has only seven cells. No causal link is implied.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**Of 303 growing grid squares, 113 became brighter and added at least a hectare of vegetation. Smoothing the two endpoints reduced that count to 92.** This finding covers 2015 and 2020. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Chart](analysis/extra/chart.svg) · [Four outcomes](analysis/four-outcomes.svg) · [Thresholds](analysis/thresholds.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-growth-from-orbit/dubai-growth-from-orbit.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **CC BY 4.0**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-growth-from-orbit/), [When Dubai built up, where did green cover and light grow together?](https://doi.org/10.5281/zenodo.25669088), 2015 and 2020. Data from European Commission JRC · USGS Landsat · EOG VIIRS.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/dubai-growth-from-orbit/embed.html" title="Did growing parts of Dubai get greener and brighter?" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-growth-from-orbit/">Taza Research (taza.ae)</a> · When Dubai built up, where did green cover and light grow together?<br>Data from European Commission JRC · USGS Landsat · EOG VIIRS.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-growth-from-orbit/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/dubai-growth-from-orbit/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[Where half of Dubai lives, down to the last 966 residents](https://github.com/taza-ae/dubai-population-concentration) · [Did Dubai’s rain fall in one spell?](https://github.com/taza-ae/dubai-rain-in-a-day)
