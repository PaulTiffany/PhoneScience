# First experiment: Galileo's rolling ball

**Does a ball roll at a steady speed, or does it pick up speed as it travels downhill?**

Around 1604 Galileo investigated motion with a ball on a gentle slope. His later account in *Two New Sciences* (1638) describes timing repeated descents with a water clock. A gentle slope makes the motion slow enough to measure.

## 1. Read Galileo's numbers

The accompanying [CSV file](galileo.csv) transcribes the eight cumulative distances associated with Galileo's notes, manuscript Gal. 72, folio 107 verso (Biblioteca Nazionale Centrale, Florence), as interpreted by historian Stillman Drake and reproduced in George Johnson's *The Ten Most Beautiful Experiments* (2008). The final entry 2104 is the corrected value; 2123 is also reported as the earlier inscription. We use 2104 and document the choice rather than concealing it. We have not independently transcribed the manuscript image or recovered all apparatus details.

| Equal time intervals elapsed | Total distance (historical points, or punti) |
| ---: | ---: |
| 1 | 33 |
| 2 | 130 |
| 3 | 298 |
| 4 | 526 |
| 5 | 824 |
| 6 | 1192 |
| 7 | 1620 |
| 8 | 2104 |

If the ball travels at a steady speed, doubling the time doubles the distance. If its acceleration is constant and it starts from rest, doubling the time makes the distance four times as large. Which looks closer to these numbers? You do not need to know algebra to ask this question.

## 2. Let the computer compare the explanations

The [analysis](experiment.py) fits each proposed relationship to the same observations, then reports how far its predictions are from the measured distances. The two relationships are distance = constant × time and distance = constant × time²; both start at zero and each has one fitted constant. Smaller root-mean-square error indicates a closer fit to these particular data, not proof that a model is universally true.

Open the [manual workflow](../../.github/workflows/first-experiment.yml) through your own fork's Actions tab, following the [walkthrough](../../guides/WALKTHROUGH.md). Leave the distances field blank to use historical data. No downloads from external archives, paid data, extra packages or programming are necessary. The result includes the observations, fitted predictions, errors and integrity hashes. A result favoring either relationship is a valid computational outcome.

This is a reanalysis of a historical transcription, not a new physical replication. No conversion of the original time or distance units to SI is assumed.

## 3. Optional: perform the experiment yourself

You need a light rolling ball, a straight rigid board or track, a few books to make a shallow stable slope, a ruler or measuring tape, and a phone camera. Work on the floor or a low stable surface; keep people, pets and breakable objects clear, and use a soft stop at the end. Do not use stairs, balconies, glass balls or heavy objects.

1. Fix the ramp at a shallow angle. Mark the release position and distance marks along the track. Put the ruler beside the path, parallel to it, and place the camera stationary so the markings and ball are clearly visible. 
2. Start recording, then release the ball from rest without pushing. Repeat several times without changing the slope.
3. Review one video using a player with reliable timestamps or frame stepping. Starting at release, record the distance from the starting mark at equally spaced times (for example 0.25, 0.50, 0.75, 1.00 seconds), before the ball reaches the stop. Measure the same point on the ball each time. If your player cannot resolve these intervals, use a slower slope or a suitable video tool; do not invent values. Use at least four measurements, all in centimetres.
4. Before inspecting model results, choose and record which trial to analyze and why. Keep the other trials, including unsuccessful ones. In your fork's workflow, enter your measured distances separated by commas, and the actual time interval in seconds. Do not use the historical numbers as your measurements.
5. Compare the two fits. If neither is convincing, inspect timing, camera perspective, ramp friction and release technique. Keep the result rather than editing measurements to fit expectations. Repeat the same procedure for other trials. Record the setup and uncertainty separately; the workflow only receives the distances and interval.

This household demonstration is a modern physical replication attempt, not a claim to recreate Galileo's exact apparatus. The program analyzes participant-supplied measurements but cannot authenticate their collection. Keep identifiable video and personal information off public GitHub.

## Sources and historical boundaries

- [Galileo's notes on motion — digital manuscript project](https://www.mpiwg-berlin.mpg.de/texts/Galileo.Nuncius.html), Max Planck Institute for the History of Science and partner institutions. Manuscript Gal. 72, f.107v is the historical reference.
- [George Johnson, The Ten Most Beautiful Experiments](https://penguinrandomhousesecondaryeducation.com/book/?isbn=9780307268662), published excerpt, Galileo chapter: source for the numerical transcription and correction used in this exercise.
- [Rice University, Galileo's Inclined Plane Experiment](https://galileo.library.rice.edu/lib/student_work/experiment95/inclined_plane.html), 1995: a physical replication of the rolling ball and water-clock procedure based on Galileo's 1638 account.
- [Museo Galileo, inclined plane](https://catalogue.museogalileo.it/object/InclinedPlane.html): a later demonstration instrument, not Galileo's verified original apparatus.

Historical numbers are attributed to their sources; the repository does not redistribute manuscript images or modern copyrighted text. The code and workflow are new teaching materials. Hosted execution and a beginner's physical replication have not yet been independently verified by the project.
