"""Rebuild Taza tables from public, revision-pinned source files. Python 3.9+."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from itertools import accumulate
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))

def read(index):
    spec = sources[index]
    if args.inputs:
        data = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("Source checksum mismatch for " + spec["path"])
    if spec["path"].endswith(".gz"):
        data = gzip.decompress(data)
    return csv.DictReader(io.StringIO(data.decode("utf-8-sig")))

def compute():
    built, green, night, cells = [{r["cell"]:r for r in read(i)} for i in range(4)]
    assert set(built) == set(green) == set(night) == set(cells)
    groups = defaultdict(list)
    for k, c in cells.items():
        if float(c["region_ha"]) < 99 or float(c["land_share"]) < 0.90:
            continue
        def diff(t):
            return round(float(t[k]["2020"])-float(t[k]["2015"]),5)
        b,g,l = map(diff,(built,green,night))
        if b < 1:
            continue
        band = "1 to <2" if b < 2 else "2 to <5" if b < 5 else "5 to <10" if b < 10 else "10+"
        for label in [band,"All"]:
            groups[label].append((b,g,l))
    for label in ("1 to <2","2 to <5","5 to <10","10+","All"):
        rows = groups[label]
        def stats(threshold):
            return sum(g >= threshold and l > 0 for b,g,l in rows)
        yield dict(added_built_ha=label, cells=len(rows), greener=sum(g >= 1 for b,g,l in rows),
                   brighter=sum(l > 0 for b,g,l in rows), both=stats(1),
                   both_pct=round(100*stats(1)/len(rows),2), both_half_ha=stats(0.5), both_two_ha=stats(2),
                   median_green_change_ha=round(median(g for b,g,l in rows),3))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,help="Optional folder of local source repositories")
    parser.add_argument("--check",action="store_true",help="Compare output without writing")
    args = parser.parse_args()
    rows = list(compute())
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    outputs = {"data.csv":buf.getvalue(), "records.json":json.dumps(rows,ensure_ascii=False,allow_nan=False,indent=2)+"\n"}
    for name, content in outputs.items():
        if args.check:
            if (ROOT/name).read_bytes() != content.encode():
                raise ValueError("Difference in " + name)
        else:
            (ROOT/name).write_bytes(content.encode())
    if args.check:
        print(len(rows), "rows verified")
