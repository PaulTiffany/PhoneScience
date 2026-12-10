"""Compare two simple motion laws using historical or participant observations."""
import csv
import hashlib
import json
import math
import os
from pathlib import Path

out = Path("run/evidence")
out.mkdir(parents=True, exist_ok=True)
source = Path(__file__).with_name("galileo.csv")
raw = os.environ.get("HOME_DISTANCES", "").strip()
if raw:
    distances = [float(v.strip()) for v in raw.split(",")]
    interval = float(os.environ.get("HOME_INTERVAL", "0.25"))
    if not 4 <= len(distances) <= 20 or not math.isfinite(interval) or not 0 < interval <= 10:
        raise ValueError("Use 4–20 distances and an interval between 0 and 10 seconds.")
    if any(not math.isfinite(v) or not 0 <= v <= 10000 for v in distances):
        raise ValueError("Distances must be finite, nonnegative centimetres (at most 10000).")
    times = [i * interval for i in range(1, len(distances) + 1)]
    origin = "Participant-supplied measurements; not independently authenticated"
    time_unit, distance_unit = "seconds", "centimetres"
    source_hash = None
else:
    with source.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    times = [int(r["tick"]) for r in rows]
    distances = [int(r["distance_punti"]) for r in rows]
    origin = "Historical transcription attributed to Galileo, Ms. Gal. 72, folio 107v"
    time_unit, distance_unit = "equal time ticks", "punti"
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()

def fit(power):
    x = [t ** power for t in times]
    k = sum(a * b for a, b in zip(x, distances)) / sum(a*a for a in x)
    predictions = [k * a for a in x]
    rmse = math.sqrt(sum((p-d)**2 for p,d in zip(predictions,distances))/len(x))
    return k, predictions, rmse

linear_k, linear, linear_err = fit(1)
square_k, square, square_err = fit(2)
winner = "time squared" if square_err < linear_err else "time" if linear_err < square_err else "tie"
result = {
    "experiment": "galileo-inclined-plane",
    "source": origin,
    "historical_input_sha256": source_hash,
    "time_unit": time_unit,
    "distance_unit": distance_unit,
    "time": times,
    "distance": distances,
    "linear": {"coefficient": linear_k, "predictions": linear, "rmse": linear_err},
    "quadratic": {"coefficient": square_k, "predictions": square, "rmse": square_err},
    "smaller_in_sample_error": winner,
    "commit": os.environ.get("GITHUB_SHA", "local revision not recorded"),
    "scope": "Descriptive comparison of two zero-intercept models; not a formal confirmation or fresh historical measurement.",
}
(out / "results.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
table = "\n".join(f"| {t:g} | {d:g} | {l:.2f} | {q:.2f} |" for t,d,l,q in zip(times,distances,linear,square))
summary = f"""# Galileo's rolling-ball experiment

**Question:** Does a ball travel equal distances in equal times, or does the distance grow faster as it rolls downhill?

Input: {origin}. Time: {time_unit}. Distance: {distance_unit}.

| Time | Recorded distance | Steady-speed model | Accelerating model |
| ---: | ---: | ---: | ---: |
{table}

How far off were the two guesses? (Error in {distance_unit}; smaller is better.)

- Steady-speed model: {linear_err:.3f}
- Time-squared model: {square_err:.3f}

**Smaller error: {winner}.** This idea fits the recorded numbers better. The computer used these same numbers to fit both ideas. It did not test them on new data. The test can finish even if the results go against your guess.

If you used Galileo's numbers, you studied old data. You did not do a new physical test. If you entered your own numbers, the computer cannot check how you measured them. We cannot use Galileo's old units here to find the strength of gravity.\n\nMethod note: error is root-mean-square error on the fitted data, not a test on new observations.

Code revision: {result["commit"]}
"""
(out / "summary.md").write_text(summary, encoding="utf-8")
paths = [out / "results.json", out / "summary.md"]
(out / "SHA256SUMS").write_text(
    "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in paths),
    encoding="utf-8",
)
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        f.write(summary)
print(summary)
