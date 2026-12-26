"""Run with Python 3.9+ to draw chart.svg, or with --check to verify it."""
import argparse
import csv
from html import escape
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
parser.add_argument("--input", type=Path, default=here.parent / "stability.csv")
args = parser.parse_args()
with args.input.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="#fcfaf5"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, credit):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    result = ("\n".join(svg) + "\n").encode()
    chart = here / "chart.svg"
    if args.check:
        if result != chart.read_bytes():
            raise ValueError("Chart differs")
    else:
        chart.write_bytes(result)


initial = next(r for r in rows if r["two_dates"] == "both")
total = sum(int(r["cells"]) for r in rows)
kept = int(initial["both"])
lost = int(initial["cells"]) - kept
entered = sum(int(r["both"]) for r in rows if r != initial)
outside = total - kept - lost - entered
assert (total, kept, lost, entered, outside) == (303, 84, 29, 8, 182)
begin(773, "DUBAI     /     303 SQUARES WITH AT LEAST 1 HA MORE BUILT SURFACE", "How many squares pass both tests twice?",
      "The same squares compared using two single years and two sets of three-year medians.")
text(44, 195, "2015 and 2020", 23, ink, weight=700)
text(996, 195, "2014–16 and 2019–21", 23, ink, "end", 700)
text(44, 235, f"{kept+lost} passed both", 22, teal, weight=700)
text(996, 235, f"{kept+entered} passed both", 22, teal, "end", 700)
text(44, 269, "tests originally", 21)
text(996, 269, "with medians", 21, ink, "end")


def band(start, end, count, color):
    w = count*1.12
    svg.append(f'<path d="M245 {start:.2f} C520 {start:.2f} 520 {end:.2f} 795 {end:.2f} v{w:.2f} C520 {end+w:.2f} 520 {start+w:.2f} 245 {start+w:.2f} Z" fill="{color}"/>')


y0 = 211
left = y0+(kept+lost)*1.12+66
right = y0+(kept+entered)*1.12+66
band(y0, y0, kept, teal)
band(left+entered*1.12, right+lost*1.12, outside, "#d8e3e3")
band(y0+kept*1.12, right, lost, clay)
band(left, y0+kept*1.12, entered, "#33588c")
text(520, 266, f"{kept} passed both ways", 24, "white", "middle", 700)
text(520, 524, f"{outside} passed neither comparison", 22, ink, "middle", 700)
for x, base, v, anchor in [(44, left, entered+outside, "start"), (996, right, lost+outside, "end")]:
    text(x, round(base+64), f"{v} fell short", 21, ink, anchor, 700)
    text(x, round(base+94), "on at least one test", 20, muted, anchor)
for x, color, label in [(245, clay, "29 dropped out"), (575, "#33588c", "8 joined")]:
    rect(x, 636, 19, 19, color)
    text(x+30, 653, label, 21, color, weight=700)
text(44, 694, "A square qualifies if mapped vegetation gains at least 1 ha and night radiance rises.", 19)
finish(773, "Taza  /  European Commission JRC · GHSL R2023A, USGS Landsat, EOG VIIRS V2")
