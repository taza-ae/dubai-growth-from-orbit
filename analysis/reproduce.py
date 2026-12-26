"""Rebuild supplementary tables and figures from the release's pinned inputs. Python 3.9+."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from decimal import Decimal as D
from html import escape
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--inputs", type=Path, help="Directory of local source repositories")
parser.add_argument("--base", type=Path, default=HERE.parent, help="Directory containing sources.json and data.csv")
parser.add_argument("--check", action="store_true", help="Verify the tables and artwork without writing")
args = parser.parse_args()
sources = json.loads((args.base / "sources.json").read_text(encoding="utf-8"))
with (args.base / "data.csv").open(encoding="utf-8") as file:
    reference = list(csv.DictReader(file))


def read(i):
    s = sources[i]
    if args.inputs:
        raw = (args.inputs / s["repository"].rsplit("/", 1)[-1] / s["path"]).read_bytes()
    else:
        with urlopen(s["url"], timeout=90) as response:
            raw = response.read()
    if hashlib.sha256(raw).hexdigest() != s["sha256"]:
        raise ValueError("Unexpected source checksum for " + s["path"])
    if s["path"].endswith(".gz"):
        raw = gzip.decompress(raw)
    return csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))


def output(name, content):
    if args.check:
        if (HERE / name).read_bytes() != content.encode("utf-8"):
            raise ValueError("Rebuild differs for " + name)
        print(name, "verified")
    else:
        (HERE / name).write_bytes(content.encode("utf-8"))


def table(name, rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    output(name + ".csv", buf.getvalue())


def pct(n, total):
    return round(100 * n / total, 2)


ink, slate, line = "#142e3a", "#506873", "#ccdadc"
sea, orange = "#006b68", "#ba451d"


class Chart:
    def __init__(self, h, tag, title, sub):
        self.h = h
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc">',
                      f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                      '<g font-family="Arial, Helvetica, sans-serif">']
        self.box(0, 0, 1000, h, "#fcfbf7")
        self.box(40, 27, 24, 5, orange)
        self.text(76, 35, tag, 17, sea, 700)
        self.text(40, 83, title, 35, ink, 700)
        self.text(40, 118, sub, 21, slate)

    def text(self, x, y, s, size=19, color=ink, weight=400, anchor="start"):
        self.parts.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')

    def box(self, x, y, w, h, color):
        assert w >= 0 and h >= 0 and y + h <= self.h and x + w <= 1000
        self.parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')

    def save(self, name, credit):
        self.box(40, self.h - 52, 920, 1, line)
        self.text(40, self.h - 20, credit, 16, slate)
        self.text(960, self.h - 20, "taza.ae", 18, sea, 700, "end")
        self.parts.append("</g></svg>")
        svg = "\n".join(self.parts) + "\n"
        ElementTree.fromstring(svg)
        output(name + ".svg", svg)

def indexed(i):
    result = {}
    for row in read(i):
        assert row["cell"] not in result
        result[row["cell"]] = row
    return result


built, green, light, geo = map(indexed, range(4))
assert built.keys() == green.keys() == light.keys() == geo.keys()
cells = []
for key, g in sorted(geo.items()):
    def change(data, smooth=False):
        def level(year):
            if smooth:
                return median(D(data[key][str(y)]) for y in range(year - 1, year + 2))
            return D(data[key][str(year)])
        return level(2020) - level(2015)
    cells.append(dict(cell=key, area=D(g["region_ha"]), land=D(g["land_share"]), built=change(built),
                      green=change(green), light=change(light), green3=change(green, True), light3=change(light, True)))


def select(area=99, land="0.90", lower=1, upper=None):
    return [r for r in cells if r["area"] >= area and r["land"] >= D(land)
            and r["built"] >= lower and (upper is None or r["built"] < upper)]


def tally(group, sample, gt=1, lt=0, smooth=False):
    greens = [r["green3" if smooth else "green"] for r in group]
    lights = [r["light3" if smooth else "light"] for r in group]
    a = [x >= D(gt) for x in greens]
    b = [x > D(lt) for x in lights]
    both = sum(x and y for x, y in zip(a, b))
    neither = len(group) - sum(a) - sum(b) + both
    return dict(sample=sample, cells=len(group), green_min_ha=gt, light_above=lt, green=sum(a), brighter=sum(b),
                both=both, only_green=sum(a)-both, only_brighter=sum(b)-both, neither=neither,
                both_pct=pct(both, len(group)), median_green_ha=median(greens), median_radiance_change=median(lights))


main = select()
bands = [(1, 2), (2, 5), (5, 10), (10, None), (1, None)]
assert len(reference) == 5 and len(main) == 303
for ref, (lo, hi) in zip(reference, bands):
    group = select(lower=lo, upper=hi)
    stats = tally(group, "main")
    assert (stats["cells"], stats["green"], stats["brighter"], stats["both"]) == tuple(
        int(ref[k]) for k in ("cells", "greener", "brighter", "both"))
    for limit, name in (("0.5", "both_half_ha"), (2, "both_two_ha")):
        assert tally(group, "test", limit)["both"] == int(ref[name])

groups = [("main", main), ("exclude_10plus", select(upper=10)), ("area_98", select(area=98)),
          ("area_98_to_under_99", [r for r in select(area=98) if r["area"] < 99]),
          ("land_100", select(land="1")), ("built_2plus", select(lower=2)),
          ("built_5plus", select(lower=5)), ("built_0_to_under_1", select(lower=0, upper=1))]
tests = [tally(group, name) for name, group in groups]
tests.append(tally(main, "three_year_medians", smooth=True))
table("sample-tests", tests)
matrix = [tally(main, "main", gt, lt) for gt in ("0.5", "1", "2", "5") for lt in (0, 1, 5, 10)]
table("thresholds", matrix)


def category(r, smooth=False):
    veg = r["green3" if smooth else "green"] >= 1
    night = r["light3" if smooth else "light"] > 0
    return ("neither", "only_brighter", "only_green", "both")[2 * veg + night]


categories = ["both", "only_brighter", "only_green", "neither"]
summary = []
for name in categories:
    group = [r for r in main if category(r) == name]
    dest = {k: sum(category(r, True) == k for r in group) for k in categories}
    assert sum(dest.values()) == len(group)
    summary.append(dict(two_dates=name, cells=len(group), **dest))
table("stability", summary)

added = [r for r in select(area=98) if r["area"] < 99]
assert sum(r["area"] == D("98.01") for r in added) == 245
assert summary[0]["both"] == 84 and tests[-1]["both"] == 92
assert sum(r["area"] >= 99 and r["land"] >= D("0.90") for r in cells) == 2049
for a, b in zip(matrix, matrix[1:]):
    if a["green_min_ha"] == b["green_min_ha"]:
        assert a["both"] >= b["both"]

credit = "Taza  /  European Commission JRC · GHSL R2023A, USGS Landsat, EOG VIIRS V2"
c = Chart(688, "DUBAI   /   2015 TO 2020", "What changed in 303 squares that gained roofs?",
          "Each tile stands for one 1 km² square with at least one extra hectare of built surface.")
colors = [sea, "#cc5a2b", "#617a99", "#cbd4d7"]
labels = ["Both", "Brighter only", "Greener only", "Neither"]
for i, (row, label, color) in enumerate(zip(summary, labels, colors)):
    y = 196 + i*106
    c.text(40, y+3, label, 23, ink, 700)
    c.text(40, y+39, f'{row["cells"]} squares', 21, slate)
    for n in range(row["cells"]):
        c.box(263+20*(n%35), y-21+20*(n//35), 17, 17, color)
c.text(40, 612, "Greener requires ≥1 ha more mapped vegetation. Brighter requires any increase in radiance.", 19, ink)
c.save("four-outcomes", credit)

c = Chart(690, "DUBAI   /   2015 TO 2020", "How many squares pass both tests?",
          "Counts out of the same 303 squares. The outlined cell shows the main definition.")
c.text(40, 213, "Green gain", 22, ink, 700)
c.text(588, 170, "Increase in night radiance (nW/cm²/sr)", 22, ink, 700, "middle")
for i, title in enumerate(["Above 0", "Above 1", "Above 5", "Above 10"]):
    c.text(318+i*182, 213, title, 20, slate, 700, "middle")
for i, row in enumerate(matrix):
    a, b = divmod(i, 4)
    x, y = 231+182*b, 235+88*a
    if b == 0:
        c.text(40, y+49, f'≥ {row["green_min_ha"]} ha', 24, ink, 700)
    n = row["both"]
    if i == 4:
        c.box(x-4, y-4, 183, 89, ink)
    color = sea if n >= 100 else ("#77b8ae" if n >= 75 else ("#afd8cf" if n >= 50 else "#dfefea"))
    c.box(x, y, 175, 81, color)
    c.text(x+87.5, y+52, n, 33, "white" if n >= 100 else ink, 700, "middle")
c.text(40, 615, "Each row raises the vegetation requirement. Each column raises the light requirement.", 19, slate)
c.save("thresholds", credit)
