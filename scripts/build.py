"""Build data/ from the archived USGS Data Series 140 workbooks (archive/xlsx/).

Run from the repo root: python3 scripts/build.py   (needs openpyxl)
"""
import csv
import re
from pathlib import Path

import openpyxl

root = Path(__file__).resolve().parent.parent
urls = {u.rsplit("/", 1)[1]: u for u in (root / "archive/xlsx-urls.txt").read_text().split()}
NAMES = {'cesiu': 'Cesium', 'abrasives-manufactured': 'Abrasives (manufactured)', 'bauxite-alumina': 'Bauxite and alumina', 'bromine': 'Bromine', 'construction_sand_and%20gravel_': 'Sand and gravel (construction)', 'crushed_stone': 'Stone (crushed)', 'diamond': 'Diamond (industrial)', 'dimension-stone': 'Stone (dimension)', 'garnet': 'Garnet (industrial)', 'germanum': 'Germanium', 'iron-oxide-pigments': 'Iron oxide pigments', 'iron-steel': 'Iron and steel', 'iron-steel-scrap': 'Iron and steel scrap', 'iron-steel-slag': 'Iron and steel slag', 'iron_ore': 'Iron ore', 'kyanite': 'Kyanite and related minerals', 'magnesium-compounds': 'Magnesium compounds', 'magnesium-metal': 'Magnesium metal', 'mica': 'Mica (scrap, flake and sheet)', 'niobium': 'Niobium (columbium)', 'phosphate': 'Phosphate rock', 'platinum': 'Platinum-group metals', 'pumice': 'Pumice and pumicite', 'rare-earths': 'Rare earths', 'sand-industrial': 'Sand and gravel (industrial)', 'soda-ash': 'Soda ash', 'talc': 'Talc and pyrophyllite', 'titanium-metal': 'Titanium metal', 'titanium-minerals': 'Titanium minerals', 'titanium-pigments': 'Titanium dioxide pigment', 'clays': 'Clays', 'nitrogen': 'Nitrogen'}
MISSING = {"NA", "", "XX", "--", "—", "–", "-"}


def clean(s):
    s = re.sub(r"\s+", " ", str(s)).strip()
    return s


def measure_name(h):
    h = clean(h)
    h = re.sub(r"(?<=[a-z\)])\d+$", "", h).strip()  # trailing footnote digit: "World production2"
    if re.fullmatch(r"Unit value\s*\(?\s*98\s*\$/t\)?", h):
        return "Unit value (98$/t)"
    if re.fullmatch(r"Unit value\s*\(?\s*\$/t\)?", h):
        return "Unit value ($/t)"
    return h


def unit_for(measure, base):
    paren = re.search(r"\((gross weight|[a-z ]*content|[a-z ]*equivalent)\)", measure)
    if paren:
        return "metric tons (t) " + paren.group(1)
    if "98$/t" in measure:
        return "1998 US dollars per metric ton"
    if "$/t" in measure:
        return "US dollars per metric ton"
    if "($)" in measure:
        return "US dollars"
    if "(%)" in measure:
        return "percent"
    if measure == "Employment":
        return "people"
    return base


def stem_name(fname):
    stem = re.sub(r"^ds140-(2017-)?", "", fname)
    stem = re.sub(r"(-?20\d\d)?(_0)?(-update)?\.xlsx$", "", stem)
    return NAMES.get(stem, stem.replace("-", " ").replace("_", " ").capitalize())


def number(v):
    if isinstance(v, (int, float)):
        return v
    s = clean(v).replace(",", "").replace("\u2212", "-").replace("\u2013", "-")
    s = re.sub(r"[\u00a0\u200b\s]", "", s)
    try:
        return float(s)
    except ValueError:
        return None


def fmt(v):
    if isinstance(v, float):
        v = round(v, 6)
        if v == int(v) and abs(v) < 1e15:
            return str(int(v))
        return repr(v)
    return str(v)


long_rows, series_rows = [], []
for path in sorted((root / "archive/xlsx").glob("*.xlsx")):
    wb = openpyxl.load_workbook(path, data_only=True)
    multi = len(wb.worksheets) > 1
    for ws in wb.worksheets:
        top = list(ws.iter_rows(min_row=1, max_row=15, values_only=True))
        hi = next((i for i, r in enumerate(top) if r and isinstance(r[0], str) and clean(r[0]).lower() == "year"), None)
        if hi is None:
            continue  # empty sheet
        commodity = stem_name(path.name)
        base = next((clean(r[0]) for r in top[:hi] if r and isinstance(r[0], str) and re.search(r"all (values|quantities)", r[0], re.I)), "")
        base_unit = re.sub(r"^\[?(All )?(values|quantities) (are )?in ", "", base, flags=re.I).rstrip("]").strip()
        base_unit = re.sub(r"\s*unless otherwise noted", "", base_unit)
        base_unit = re.sub(r"(?<=[a-z])\d$", "", base_unit)
        modified = next((clean(r[0]).split(":", 1)[1].strip() for r in top[:hi] if r and isinstance(r[0], str) and r[0].lower().startswith("last modification")), "")
        series = clean(ws.title) if multi else commodity
        if commodity == "Nickel" and series == "Nickel":
            series = "Nickel (summary)"
        head = list(top[hi])
        sub = top[hi + 1] if len(top) > hi + 1 else ()
        if sub and sub[0] is None and any(isinstance(c, str) for c in sub):
            # Two-row header (titanium minerals): group heading above, part below.
            group = None
            for j, c in enumerate(head):
                group = c if c is not None else group
                s = sub[j] if j < len(sub) else None
                if s is not None and j > 0:
                    head[j] = f"{clean(group)} - {clean(s)}"
        headers = [measure_name(c) if c is not None else None for c in head]
        data, counts = [], {}
        for r in ws.iter_rows(min_row=hi + 2, values_only=True):
            y = r[0]
            if isinstance(y, float) and y == int(y):
                y = int(y)
            if y is None and not data:
                continue  # sub-header or blank rows between header and data
            if not isinstance(y, int):
                if isinstance(y, str) and re.fullmatch(r"\d{4}", y.strip()):
                    y = int(y)
                else:
                    break  # footnotes start
            data.append((y, r))
            counts[y] = counts.get(y, 0) + 1
        years = []
        for y, r in data:
            if counts[y] > 1:
                print("year repeated with different values, left out:", series, y)
                continue
            years.append(y)
            for h, v in zip(headers[1:], r[1:]):
                if not h or v is None:
                    continue
                n = number(v)
                if n is None:
                    if clean(v) in MISSING:
                        continue
                    long_rows.append([commodity, series, y, h, "", unit_for(h, base_unit), clean(v)])
                else:
                    long_rows.append([commodity, series, y, h, fmt(n), unit_for(h, base_unit), ""])
        if not years:
            print("no years:", path.name, ws.title, top[hi + 1][:3] if len(top) > hi + 1 else None)
            continue
        series_rows.append([commodity, series, min(years), max(years), base_unit, modified, urls[path.name]])

with open(root / "data/mineral-statistics.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["commodity", "series", "year", "measure", "value", "unit", "flag"])
    w.writerows(long_rows)

prices = {}
for c, s, y, m, v, u, fl in long_rows:
    # USGS prints 0 for the price of gemstones in 1922-1928, years with no quantity or value: not a price, so left out here
    if m in ("Unit value ($/t)", "Unit value (98$/t)") and v not in ("", "0"):
        prices.setdefault((c, s, y), ["", ""])[0 if m == "Unit value ($/t)" else 1] = v
with open(root / "data/mineral-prices.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["commodity", "series", "year", "price_usd_per_t", "price_1998_usd_per_t"])
    for (c, s, y), (a, b) in prices.items():
        w.writerow([c, s, y, a, b])

with open(root / "data/series.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["commodity", "series", "first_year", "last_year", "quantity_unit", "last_modified", "source_file"])
    w.writerows(series_rows)
print(len(long_rows), "values;", len(prices), "price rows;", len(series_rows), "series")
