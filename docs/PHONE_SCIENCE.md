# Phone Science

**Methodology v0.3 — draft for researcher approval, 2026-12-10**  
**Research lineage:** Paul Tiffany, May–August 2026 and onward.

**Implementation status:** On December 10, 2026, all six Galileo regression tests passed in an isolated Python environment using byte-for-byte copies from commit [22d4f69](https://github.com/PaulTiffany/PhoneScience/commit/22d4f690ecabad8b18247b2c2940bae9a856f83a) (Git blob hashes checked before execution). The tests cover the historical data, steady speed, acceleration, ties, eight invalid inputs and an altered historical data file. The workflow's fallback shell step was separately executed from the hash-checked YAML with simulated step outcomes: failure receipt, removal of stale results, evidence hashes and preservation of an existing receipt all passed. These are software checks, not GitHub-hosted runs. A fresh template-based project on a phone, hosted execution, independent AI tutoring and beginner trials remain open. Approval of the written method is separate from evidence of usability.

## 1. Purpose

Phone Science is a method for conducting reproducible computational research from a lightweight, browser-accessible control surface. The phone is sufficient for directing, inspecting and adjudicating an experiment; the data and computation may reside elsewhere. A phone is not required: the same protocol should work from any ordinary browser or local command line.

The method separates research judgment from computational execution. The researcher need not maintain a workstation, download a complete archive, or keep a session alive while an experiment runs. The scientific record must nevertheless be inspectable and replayable independently of the conversation that produced it.

**Keep data at its source when practical; bring the computation to the data.** Store small original or lawfully redistributable fixtures when useful. Otherwise reference pinned upstream repositories or fetch bounded, identified inputs from their archives at execution time. Preserve compact evidence, not unnecessary copies of public archives.

> The stub is the contract; the workflow is the bridge; the certificate is the authority concerning what was mechanically verified — not a substitute for scientific judgment.

## 2. Architecture

```text
Researcher / AI-assisted browser session
          |
          v
Versioned experiment contract (Git)
          |
          v
Hosted runner (GitHub Actions or equivalent)
          | <--- pinned fixtures / submodules
          | <--- bounded fetch from authoritative data archive
          v
Deterministic CLI: preflight -> analysis -> validation
          |
          v
Small, inspectable evidence bundle + run record
          |
          v
Researcher review -> claim ledger -> next experiment
```

The runner is an execution environment, not the scientific authority. The same CLI should be callable locally and by hosted automation. Do not create a second scientific implementation solely for CI. The method requires neither a custom hosted service nor an LLM in the execution loop.

## 3. Research contract

Before execution, version a compact contract that specifies:

- Research question, purpose, owner and experiment identifier.
- Result class: formal derivation, exploratory experiment, AI-generated candidate hypothesis, researcher-approved hypothesis, confirmatory experiment, or adjudicated claim.
- Inputs and their identities; sampling or selection rules; exclusions; relevant calibration and data provenance.
- Analysis entry point, configuration, seeds where applicable, and dependency/environment requirements.
- Controls, measurement definitions, expected evidence products, and computational budget.
- For confirmatory work only: researcher-approved hypothesis, motivation, measurement, falsifier, decision thresholds and design, recorded before the confirmatory run.

AI-generated predictions, thresholds and proposed analyses remain exploratory until explicitly approved by the human researcher. A frozen commit, hash or successful run is not by itself preregistration. Record prior access to relevant data and results, the approved plan version, approval time, and any registration identifier. A plan committed before a hosted run does not establish that no earlier analysis occurred. For a confirmatory claim, distinguish prior exploration from the observations or tests reserved for confirmation; use a suitable independent, time-stamped registration when required or warranted. Do not retrospectively promote exploratory outcomes to confirmatory evidence.

Justify the design for the intended claim: relevant alternatives and baselines, measurement reliability, sampling or number of trials, controls, and sources of bias or uncertainty. Choose statistical tools appropriate to the question; randomization, blinding, power calculations, covariance, sensitivity checks, held-out observations and multiple-comparison adjustments apply where relevant, not universally. Report important deviations and why they occurred. A reproducible calculation can still support an invalid inference.

## 4. Data locality and provenance

Choose the lightest reproducible means of obtaining an input:

| Input | Method |
|---|---|
| Small, redistributable fixture | Vendor in the repository, with provenance and license. |
| Independently versioned, reasonably sized dataset repository | Pin a Git submodule to a specific commit; verify the checked-out revision and consumed data files. |
| External downloadable file | Record the source/version and expected SHA-256 in a small input index; download and verify before analysis. |
| Large scientific archive | Fetch only specified files, cutouts or subsets on an ephemeral runner. |
| Mutable catalog or query service | Record exact query, release/version, retrieval time, returned identifiers and content digests. Retain the selected input when legally and practically possible. |

A Git submodule pins a Git tree, not necessarily the external data it references. Record the upstream URL, commit, relative file paths and actual input digests in the run receipt; compare against the expected identity before analysis. A source-code hash alone does not identify the data used. On a cache hit, check the same identity and integrity conditions as on a fresh download. LFS objects and upstream downloads need their own integrity and availability checks. A URL alone is not a dataset pin. Distinguish an upstream published checksum from a digest computed after acquisition; the latter identifies bytes but does not authenticate their origin.

Do not duplicate a large public archive merely to make the research repository self-contained. Do not silently replace unavailable inputs or commit large blobs unnecessarily. Respect access, licensing and redistribution restrictions. If exact historical data cannot be retrieved, record the resulting limit on replayability. Cite the original data producer and version-specific DOI, archive identifier or equivalent stable reference when available; a distributor's Git commit identifies the copy, not necessarily the original scientific release. Preserve units, calibration, relevant selection metadata and licenses. Reuse upstream FAIR metadata rather than duplicating the archive. For original data or derived artifacts supporting new claims, provide suitable metadata, access conditions and durable, citable versions; use field-appropriate formats and repositories where necessary.

## 5. Hosted execution

1. Commit the contract, code and input manifest. Review the diff in the browser.
2. Dispatch a workflow against that revision, or use a narrowly scoped automatic trigger for experiment changes.
3. Check out pinned code and required submodules; resolve the declared environment. Preflight verifies input availability, identity, schema, units and resource constraints before scientific analysis.
4. Fetch or extract only the necessary inputs. Run the same analysis CLI used for local reproduction.
5. Validate outputs mechanically, generate the receipt and publish a compact artifact bundle. Preserve useful failure diagnostics even if analysis fails.
6. Review the run and its evidence on the phone. Record the scientific disposition and any next experiment as a new versioned contract.

Pin dependencies and workflow actions where feasible. Record effective runner/environment versions, because hosted images can change. Use minimal permissions, read-only data credentials where required, and no secrets in public logs or bundles. Never execute untrusted contribution code with privileged credentials. Enforce time, storage, download and job-count bounds; stop rather than silently widen the experiment.

A failed preflight is an execution finding, not a negative scientific result. A successful preflight or green workflow is not a positive scientific result.

## 6. Evidence bundle and claim firewall

A useful evidence bundle is small enough to inspect without downloading the source archive. The following names describe a recommended portable interface, not a claim that every historical repository already uses this layout.

```text
bundle/
  summary.md               # question, result, limitations, next decision
  manifest.json            # commit, run, inputs, environment, configuration
  results.csv or .json      # measured quantities and units
  plots/                   # readable figures, where useful
  validation_summary.json  # checks, scope, pass/fail and failure details
  SHA256SUMS               # integrity of delivered files (excludes itself)
```

Include notebooks, certificates, independent check outputs or other domain-specific evidence when they add value. Record the workflow run URL or ID, commit, dataset IDs, source URLs, acquisition queries, checksums, dependency versions and command line sufficiently to attempt replay. State whether results are bitwise deterministic or reproducible only within a declared tolerance. Document missing data and failed checks. For exploratory work, preserve negative outcomes and unproductive candidates alongside positive findings.

Hosted artifacts may expire. Retain the compact evidence supporting durable claims in a versioned repository, archival release or appropriate durable research archive, subject to data rights. Record where it lives. Transient bulk downloads need not be retained if their provenance and retrievability suffice; otherwise qualify the reproducibility claim.

A receipt certifies only the checks actually performed. List their scope and distinguish successful execution, known-answer or invariant checks, input verification, and scientific controls; a generic no-exception check is not numerical or scientific validation. Bind source and consumed inputs separately to the execution record. An unsigned JSON receipt is a record of checks, not independently authenticated proof that a run occurred. A checksum verifies integrity, not scientific validity. A formal proof certifies its stated proposition under its assumptions, not its correspondence to a physical system. Scientific interpretation, measurement validity, external correspondence and claim adjudication remain separate.

## 7. Human and AI roles

AI may propose experiments, inspect public code, write scripts, find defects, explain evidence and assist with formal verification. The human researcher retains authority over hypotheses, measurement choices, falsifiers, confirmatory thresholds and adjudicated claims.

Historically the workflow sometimes used several model roles (compiler/router, skeptic, verifier and explainer). These are optional aids, not independent scientific evidence merely because different models agree. Prefer mechanical checks and independent data or implementations when a claim requires independent verification. Disclose material AI involvement: tools or model versions when known, roles in design, code, analysis and interpretation, and how their contributions were checked. Do not infer independence from different assistant names. An AI-free deterministic execution path does not imply an AI-free research design. Full chat logs are not required; do not disclose private content to document AI use.

Use computational restraint. Prefer a small, interpretable experiment to an expensive sweep whose results cannot be meaningfully inspected. Expand only when a documented question or failure justifies the expense.

## 8. Domain independence

Phone Science is a general research methodology, not a commitment to any particular scientific theory or program. A participant can reproduce a historical analysis, collect fresh observations, or investigate a new question. Clearly distinguish those activities. The [Galileo example](examples/first-experiment/README.md) offers a first exercise with historical data and an optional independent physical replication.

Before collecting, accessing or sharing data, check applicable ethics, safety, consent, privacy and data-use requirements. Research involving people, animals, hazardous materials or sensitive environments may need qualified supervision and independent review or permission. Phone Science supplies no such authorization. Follow the reporting and review standards appropriate to the discipline. Invite independent review; distinguish reproducing an analysis on the original data from replication with new data and from generalizing beyond the studied setting.

## 9. Historical lineage and reference implementations

See [Reference implementations and audit](guides/REFERENCES.md) for public repository files retrieved on December 10, 2026, and their Git blob identifiers. Notebook Compiler supplies the hosted CLI pattern; ja-orbit-03 demonstrates a pinned upstream data submodule; Planck Operator Prism demonstrates externally acquired multi-gigabyte inputs; ApparentOrigin demonstrates bounded acquisition, statistical controls and a scientific counter-result recorded after a pre-run plan. The audit checks selected artifacts, arithmetic and hosted-run chronology, not every historical execution or scientific inference.

The method is consistent with selected practices in the [National Academies' reproducibility and replicability report](https://www.nationalacademies.org/read/25303/chapter/3), [TOP guidelines](https://www.cos.io/initiatives/top-guidelines), [FAIR principles](https://doi.org/10.1038/sdata.2016.18) and [ALLEA research integrity code](https://allea.org/portfolio-item/european-code-of-conduct-2023/). These are references for applying appropriate standards, not accreditation or a claim of full compliance.

## 9A. Inquiry, replay and retries

Separate discovery from exact replay. Discovery may query a mutable archive and select products by declared rules. Exact replay must compare actual input hashes to expected hashes, not merely record new hashes. A changed reduction may justify a new experiment, not silently replace the input of an old one. A scientifically negative result should pass execution checks if the analysis is valid.

Before retrying after failure, record the failed stage, observed diagnostic, proposed repair and what it changes. An unchanged retry is justified for a diagnosed transient failure and must stay within the run budget. A scientific design change requires a new contract revision; a changed confirmatory design requires renewed human approval. Stop if further retries are unlikely to add actionable evidence.

Treat the evidence bundle as a representation of the run, not the run itself. Check that a reader can identify inputs, distinguish validity from outcome, inspect relevant controls and direct an independent replay. When that cannot be done, mark the missing evidence rather than declaring the result certified.

## 10. Minimal acceptance criteria

An experiment qualifies as Phone Science when a researcher can, from an ordinary browser:

- Identify the experiment contract and inspect what will run.
- Initiate a bounded execution against a versioned revision without a local scientific runtime.
- Identify the exact inputs used, or the documented limits on their retrieval and verification.
- Inspect a compact result or failure record and its provenance.
- Distinguish execution validity, evidence and scientific claims.
- Direct an independent replay without relying on conversational memory or a particular AI assistant.

The objective is not to automate away scientific judgment. It is to make that judgment possible without owning or operating the entire computational infrastructure.

For the PhoneScience template itself, final acceptance should exercise a new project created from the native template: replace its front page, follow the setup guide, run the historical example, retain and inspect its evidence, and complete a small original study. An independent beginner must be able to distinguish successful execution from a scientific conclusion. Record missing steps, failed attempts, and any assistance the guides did not provide. A successful pilot does not validate every future research project.
