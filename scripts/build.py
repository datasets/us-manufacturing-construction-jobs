"""Build data/us-jobs-by-sector.csv from the FRED downloads in archive/."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent.parent
series = {
    "PAYEMS": "total_nonfarm",
    "MANEMP": "manufacturing",
    "USCONS": "construction",
    "CES2023610001": "residential_building",
    "CES2023800101": "residential_specialty_trades",
    "LNS12300060": "employment_rate_25_54",
}
values = {}
for sid, col in series.items():
    with open(root / "archive" / f"{sid}.csv") as f:
        for row in csv.DictReader(f):
            v = row[sid].strip()
            values.setdefault(row["observation_date"], {})[col] = "" if v in ("", ".") else v

fields = ["date", "total_nonfarm", "manufacturing", "construction", "residential_building", "residential_specialty_trades", "manufacturing_share", "employment_rate_25_54"]
with open(root / "data" / "us-jobs-by-sector.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(fields)
    for d in sorted(values):
        r = values[d]
        share = ""
        if r.get("manufacturing") and r.get("total_nonfarm"):
            share = f"{100 * float(r['manufacturing']) / float(r['total_nonfarm']):.2f}"
        w.writerow([d, r.get("total_nonfarm", ""), r.get("manufacturing", ""), r.get("construction", ""), r.get("residential_building", ""), r.get("residential_specialty_trades", ""), share, r.get("employment_rate_25_54", "")])
