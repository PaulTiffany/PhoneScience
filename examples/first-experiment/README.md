# First experiment: when rounding hides information

This is a deliberately small teaching exercise, not a new scientific discovery. Four made-up temperature readings are 19, 21, 29 and 31 degrees Celsius.

**Question:** What changes if we round each reading to the nearest ten degrees?

We compare two things: the number of different readings and their average. The input is fixed and the transformation is exact. We expect rounding to reduce four distinct readings to two, while the average remains 25 degrees. This expectation is an arithmetic check, not a researcher-approved empirical hypothesis.

| | Original | Rounded |
|---|---|---|
| Readings | 19, 21, 29, 31 | 20, 20, 30, 30 |
| Distinct values | 4 | 2 |
| Average | 25 | 25 |

The point is that a transformation can preserve one useful property while losing another. If the question is the average, the loss is harmless in this example. If the question is distinguishing 19 from 21, it matters.

The [script](experiment.py) uses Python's standard library only. It runs locally or on GitHub Actions, generates a Markdown summary, JSON results and SHA-256 digests, and checks the expected arithmetic. The workflow is manual only. See the [beginner walkthrough](../../guides/WALKTHROUGH.md) to run your own copy. The table above is the expected result, not evidence of a completed hosted run.
