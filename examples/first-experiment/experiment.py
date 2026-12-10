"""A tiny deterministic Phone Science teaching experiment."""
import hashlib
import json
import os
from fractions import Fraction
from pathlib import Path

out = Path("run/evidence")
out.mkdir(parents=True, exist_ok=True)
original = [19, 21, 29, 31]
rounded = [((x + 5) // 10) * 10 for x in original]
mean = lambda xs: Fraction(sum(xs), len(xs))
passed = (
    len(set(original)) == 4
    and len(set(rounded)) == 2
    and mean(original) == mean(rounded) == 25
)
result = {
    "experiment": "synthetic-rounding",
    "input": original,
    "rounded": rounded,
    "units": "degrees Celsius",
    "distinct_before": len(set(original)),
    "distinct_after": len(set(rounded)),
    "mean_before": str(mean(original)),
    "mean_after": str(mean(rounded)),
    "arithmetic_check_passed": passed,
    "scope": "Synthetic teaching exercise, not empirical evidence.",
    "commit": os.environ.get("GITHUB_SHA", "local revision not recorded"),
}
(out / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
summary = f"""# First Phone Science experiment

**Question:** Does rounding change all properties of the readings equally?

| Measurement | Original | Rounded |
| --- | --- | --- |
| Readings | {original} | {rounded} |
| Distinct values | {len(set(original))} | {len(set(rounded))} |
| Mean | {mean(original)} | {mean(rounded)} |

Arithmetic check: **{"PASS" if passed else "FAIL"}**.

The inputs are synthetic. This exercise illustrates information loss under a known transformation; it establishes no empirical claim about the weather or about arbitrary datasets.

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
if not passed:
    raise SystemExit("Arithmetic validation failed")
