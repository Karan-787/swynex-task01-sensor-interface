"""Virtual sensor interface (see interface-spec.md). Usage: python sensor.py INPUT.csv OUTPUT.csv"""
import csv, math, re, sys
from datetime import datetime

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage": ("V", 0, 100), "current": ("A", 0, 100), "temperature": ("degC", -40, 125)}
STATUSES = {"open", "pending", "closed"}

def validate(row, seen):
    errors = [f"{f}: missing" for f in FIELDS if not (row.get(f) or "").strip()]
    if errors:
        return errors
    if not re.fullmatch(r"SAMPLE-\d{4}", row["sample_id"]):
        errors.append("sample_id: bad format")
    elif row["sample_id"] in seen:
        errors.append("sample_id: duplicate")
    try:
        datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        errors.append("timestamp: not YYYY-MM-DDTHH:MM:SSZ")
    if row["status"] not in STATUSES:
        errors.append("status: unknown")
    if row["sensor"] not in SENSORS:
        return errors + ["sensor: unknown"]
    unit, low, high = SENSORS[row["sensor"]]
    for f in ("value", "threshold"):
        try:
            x = float(row[f])
        except ValueError:
            errors.append(f"{f}: not a number")
            continue
        if not math.isfinite(x) or not low <= x <= high:
            errors.append(f"{f}: outside {low} to {high} {unit}")
    return errors

def read_samples(path):
    """Yield each input row plus unit, over_threshold, valid and errors. Inputs are never altered."""
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"header must be {','.join(FIELDS)}")
        seen = set()
        for row in reader:
            errors = validate(row, seen)
            seen.add(row["sample_id"])
            ok = not errors
            yield {**{f: row[f] for f in FIELDS},
                   "unit": SENSORS.get(row["sensor"], ("",))[0],
                   "over_threshold": str(float(row["value"]) > float(row["threshold"])).lower() if ok else "",
                   "valid": str(ok).lower(), "errors": "; ".join(errors)}

def main(src, dst):
    rows = list(read_samples(src))
    if not rows:
        raise ValueError("no data rows")
    with open(dst, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    good = sum(r["valid"] == "true" for r in rows)
    print(f"rows={len(rows)} valid={good} invalid={len(rows)-good} over_threshold={sum(r['over_threshold']=='true' for r in rows)}")
    for r in rows:
        if r["errors"]:
            print(f"{r['sample_id']}: {r['errors']}")

if __name__ == "__main__":
    try:
        main(*sys.argv[1:3])
    except (ValueError, OSError) as e:
        sys.exit(f"ERROR: {e}")
