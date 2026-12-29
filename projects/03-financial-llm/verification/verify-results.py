"""Recalculate published aggregate records. Not original training or inference code."""
import csv
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from statistics import mean, stdev
from math import sqrt

ROOT = Path(__file__).resolve().parent.parent

def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def wilson(k, n, z=1.959963984540054):
    p = k / n
    d = 1 + z*z/n
    center = (p + z*z/(2*n))/d
    half = z*sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return 100*(center-half), 100*(center+half)

r = read("results.csv")
def row(source, config):
    return next(x for x in r if x["Source"] == source and x["Configuration"] == config)

def counts(source, config):
    x = row(source, config)
    return int(x["Numerator"]), int(x["Denominator"])

print("Recorded-result arithmetic check (no model execution)")
print("\nTraining")
a,b = counts("D5-D6", "Full seed42")
print(f"Trainable parameters: {a:,}/{b:,} = {100*a/b:.4f}%")
logs = read("training-log-series.csv")
assert len(logs) == 35
print(f"Saved log points: {len(logs)}; first/last loss: {logs[0]['train_loss_logged']}/{logs[-1]['train_loss_logged']}")
print("\nHistorical parser pass rates (not fact accuracy)")
configs = [("D7","B1 adapter disabled"),("D7","A1 seed42"),("D13","A1 seed123"),("D13","A1 seed456")]
ps = []
for s,c in configs:
    k,n = counts(s,c)
    lo,hi = wilson(k,n)
    ps.append(100*k/n)
    print(f"{s} {c}: {k}/{n} = {ps[-1]:.1f}%; Wilson 95% [{lo:.1f}, {hi:.1f}]%")
print(f"D7 difference: {ps[1]-ps[0]:.1f} pp")
print(f"Three historical runs: mean {mean(ps[1:]):.1f}%, sample SD {stdev(ps[1:]):.1f} pp (protocols differ)")
print("\nSaved synthetic parser fixture results (not a new parser run)")
f = read("parser-fixture-results.csv")
passed = [x for x in f if x["historical_parser_status"] == "PASS"]
empty = [x for x in passed if int(x["non_null_fields"]) == 0]
assert (len(f),len(passed),len(empty)) == (7,6,3)
print(f"Fixtures: {len(f)}; passed: {len(passed)}; passed with zero non-null fields: {len(empty)}")
print("\nD15 unit conversion (amount equivalence only)")
raw = Decimal("749797.61")
yi = raw / Decimal(10000)
rounded = yi.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
print(f"{raw} ten-thousand RMB = {yi} hundred-million RMB; rounded {rounded}; difference {abs(rounded*10000-raw):.2f} ten-thousand RMB")
print("\nD19 historical M4 records")
p = read("pipeline-run-series.csv")
def total(key): return sum(int(x[key]) for x in p)
for x in p:
    assert int(x["normal_parsed"])+int(x["other_parsed"]) == int(x["parsed"])
    assert int(x["normal_chunks"])+int(x["other_chunks"]) == int(x["chunks"])
k,n = total("parsed"),total("chunks")
assert (k,n) == counts("D19","Full report prototype")
mins = sum(Decimal(x["M4_minutes"]) for x in p)
print(f"Reports: {len(p)}; parsed: {k}/{n} = {100*k/n:.1f}%; failed: {n-k}")
for typ in ("normal","other"):
    x,y = total(typ+"_parsed"),total(typ+"_chunks")
    print(f"{typ}: {x}/{y} = {100*x/y:.1f}%")
print(f"M4 time: {mins:.1f} min; approx {float(mins)*60/n:.1f} s/chunk (not end-to-end latency)")
print("Lock2: zero extracted numbers; numerical match rate N/A, not 100%.")
print("\nChecks passed. Source authenticity and model quality require separate evidence.")
