# Reference implementations and source audit

Retrieved through authenticated GitHub file access on 2026-12-10. The blob hashes below identify inspected file contents; some older links point at the live branch and may change. The follow-up audit independently recalculated one small dataset and inspected archived execution records and code. No historical runner was dispatched or large astronomical analysis replayed. Historical records remain unchanged.

## Notebook Compiler — the original hosted CLI

- [Hosted CLI Pipeline](https://github.com/PaulTiffany/notebook_compiler/blob/main/docs/HOSTED_CLI_PIPELINE.md), blob `da08d77b210f32e22d5c39cba65644a7981724d8`.
- [Packet workflow](https://github.com/PaulTiffany/notebook_compiler/blob/main/.github/workflows/packets.yml), blob `988ca026f852bfe5f5760dce9223ad5746a4b7ea`.
- [Onboarding](https://github.com/PaulTiffany/notebook_compiler/blob/main/ONBOARDING.md), blob `25dd34c4a300e50b1112a7b1e065cad7fcaff72a`.

The workflow wraps `python scripts/compile_packets.py` and uploads `dist/bundle/`. Manual dispatch and packet-change triggers provide the mobile control surface. The onboarding guide explicitly accepts contributions at different readiness levels. Reuse this low-barrier pattern, not a mandatory form for every idea. The documentation describes deterministic certificates and the claim firewall; this audit did not independently inspect or rerun certificate generation.

## ja-orbit-03 — actual upstream submodule and certificate boundary

At [parent revision a4e4877](https://github.com/PaulTiffany/ja-orbit-03/tree/a4e4877d5f6447f5a32334a0f024ac8c8722f511), the Git tree contains a gitlink at `data-vendored/co2-fossil-global` to [datasets/co2-fossil-global at 7ef2362](https://github.com/datasets/co2-fossil-global/tree/7ef23628070fd2840daca2cc441f1242adbc6f2d). The [data provenance](https://github.com/PaulTiffany/ja-orbit-03/blob/a4e4877d5f6447f5a32334a0f024ac8c8722f511/DATA_PROVENANCE.md) identifies the original Global Carbon Project release, [DOI 10.5281/zenodo.17417124](https://doi.org/10.5281/zenodo.17417124), and distinguishes wrapper PDDL from upstream CC BY 4.0 terms as declared by the distributor. The parent stores a URL and gitlink rather than another copy of the upstream dataset.

Independent arithmetic from the pinned [CSV](https://github.com/datasets/co2-fossil-global/blob/7ef23628070fd2840daca2cc441f1242adbc6f2d/data/global.csv) matched the [compiled notebook](https://github.com/PaulTiffany/ja-orbit-03/blob/a4e4877d5f6447f5a32334a0f024ac8c8722f511/compiled/co2-fossil-trend.ipynb): 275 rows, 1750–2024, 3 and 10,527 MtC, ratio 3509. This checks arithmetic, not the accuracy of the underlying emissions estimates. The notebook's generic validation cell only reports successful execution. Its [certificate](https://github.com/PaulTiffany/ja-orbit-03/blob/a4e4877d5f6447f5a32334a0f024ac8c8722f511/compiled/co2-fossil-trend.ipynb.certificate.json) and manifest identify the source program hash, not a separate consumed-data digest. The pinned dataset is retrievable, but that certificate alone does not prove runtime data identity. The current method requires explicit input verification and a check-specific claim boundary.

The three sourcing patterns were documented in [Notebook Compiler's Data Upgrade Paths](https://github.com/PaulTiffany/notebook_compiler/blob/85b17e132eba72ce625badfb961958d9531acd6d/docs/DATA_UPGRADE_PATHS.md): original small fixtures, URL + digest, and pinned submodules. The URL + digest pattern was documented there as a proposed upgrade; do not mistake documentation for an executed implementation.

## Planck Operator Prism — externally hosted bulk data

- [README](https://github.com/PaulTiffany/planck-operator-prism-contract/blob/main/README.md), blob `c2e88bd605d11024e88f0b8d3e7030bb1db5d4db`.
- [Workflow](https://github.com/PaulTiffany/planck-operator-prism-contract/blob/main/.github/workflows/planck_operator_prism.yml), blob `520bda58a45afe45853ed3ce9569638655606edc`.

The workflow downloads four Planck maps and a mask, optionally uses a cache, invokes the scientific contract and publishes small reports. The README reports about 7.45 GB of raw files. The workflow has a 360-minute timeout; this is not a universal recommended budget. The cache is explicitly not a publication archive. The inspected workflow does not itself establish whether the underlying download script verifies expected input digests. The earlier pointer `docs/ci_llm_compute_leverage.md` returned 404 and is not relied on.

## ApparentOrigin — observation and counter-result

- [README](https://github.com/PaulTiffany/ApparentOrigin/blob/main/README.md), blob `df55df5ab3e045aaafa7fec1e62d307380df318f`.
- [Contribution rules](https://github.com/PaulTiffany/ApparentOrigin/blob/main/CONTRIBUTING.md), blob `5e72c66aba17b70e81241f6686ca16f690f24b09`.
- [MoM manifest](https://github.com/PaulTiffany/ApparentOrigin/blob/main/provenance/mom_bh1.yaml), blob `03931d4c17784e4b84503777d5e4ce2acca735b8`.
- [Phase 0 workflow](https://github.com/PaulTiffany/ApparentOrigin/blob/main/.github/workflows/mom-bh1.yml), blob `736f11aea8c28e057fef15986d65fa4b88c73056`.
- [Phase 1A workflow](https://github.com/PaulTiffany/ApparentOrigin/blob/main/.github/workflows/phase1-mass.yml), blob `3bd5dbc34db62799f969a8de78de19a532f25884`.
- [Phase 1A preregistration](https://github.com/PaulTiffany/ApparentOrigin/blob/main/docs/phase1-preregistration.md), blob `66939376e2267c3fb4edd4182a751724eeae6c37`.
- [Acquisition code](https://github.com/PaulTiffany/ApparentOrigin/blob/main/src/acquire_exact.py), blob `07e6f5bb4a11643ba22ed3c716e0f3881a77d42f`.

The README records Phase 0 model distinguishability collapsing under spectral thinning (Delta BIC 32.48 at R=1000 to -13.20 at R=100). Phase 1A reports a mass-coordinate change of +0.033 dex, below the declared +0.20 dex increase criterion, and retains the counter-result. The structured fit is a reference reconstruction, not ground truth. These are repository-reported outcomes, not independently replayed results.

The workflows use read-only repository permissions, a 30-minute timeout, conditional summaries, and 30-day artifacts. The manifest declares 128 MiB/file and 256 MiB total acquisition bounds (implemented with binary MB conversion), source matching and scientific parameters. Source-level findings:

1. **Exact replay gap:** `acquire_exact.py` may use a current reduction when the historical v3 product is unavailable. It records the selected digest and labels the fallback. The workflows call this same acquisition path for Phase 1A, while the preregistration specifies the frozen v3 product. No expected digest check is evident in the inspected acquisition path; exact replay needs a strict mode. This does not establish that a historical Phase 1A run used a fallback.
2. **Environment gap:** [requirements.txt](https://github.com/PaulTiffany/ApparentOrigin/blob/main/requirements.txt) (blob `e8cbfca521f49ea74323c86a70990f98a30d55d4`) specifies lower bounds, not exact versions. Pip freeze records what happened but does not lock a future environment.
3. **Budget and diagnostic gap:** the shown acquisition loop enforces a total on the Zenodo candidate stage, while subsequent DJA fetches have per-file limits. It does not demonstrate a global transfer ceiling. The final acquisition receipt is written after successful selection; failure can occur before that write. Preserve partial receipts and enforce end-to-end bounds in future implementations.
4. **Durability gap:** the README retains important result tables; raw CI receipts expire after the configured 30 days unless independently preserved. Do not assume the full original evidence bundle remains available.
5. **Submodule distinction:** `.gitmodules` returned 404 on both ApparentOrigin and Planck Operator Prism at their default branches. This supports the archive-fetch pattern for these inspected implementations; it does not rule out submodules in other projects or historical branches.

## Follow-up: scientific controls and chronology

ApparentOrigin's retained [Pantheon+ report](https://github.com/PaulTiffany/ApparentOrigin/blob/67892f9f92f44b29d8a3ab2d9fd4a933fb4a2e47/reports/pantheon_plus/pantheon_k_report.md) documents covariance and threshold sensitivity, object-level holdout and 16 split robustness checks, with a caveat about prior exploration. Its [DESI report](https://github.com/PaulTiffany/ApparentOrigin/blob/67892f9f92f44b29d8a3ab2d9fd4a933fb4a2e47/reports/desi_dr2_bao/desi_dr2_bao_report.md) documents a stronger baseline, data subsets and an unsuccessful external portability test. Its [Planck null report](https://github.com/PaulTiffany/ApparentOrigin/blob/67892f9f92f44b29d8a3ab2d9fd4a933fb4a2e47/reports/planck_operator_residue/directional_axis_galcut_sweep_high_ell_null/directional_axis_galcut_sweep_high_ell_null_report.md) documents 1,000 simulated skies and a search-aware null statistic. These are reported controls, not independently rerun analyses. The April Planck prediction and result documents entered Git in the same [August recovery commit](https://github.com/PaulTiffany/ApparentOrigin/commit/2955ea1000a6c2f78184b31fcb21e491315cf151); Git does not establish their original ordering.

For Phase 1A, the recorded chronology on 2026-08-28 (UTC) is stronger: [prediction commit](https://github.com/PaulTiffany/ApparentOrigin/commit/71fa14afc8caa299beb92a6b263879f7a67f2593) at 04:47:47; [hosted run](https://github.com/PaulTiffany/ApparentOrigin/actions/runs/33142897130) started 04:48:52 and completed successfully by 04:49:29; [contrary result commit](https://github.com/PaulTiffany/ApparentOrigin/commit/c0368ae3a69dd84e75532910f17faf6bf620f2ad) at 04:50:27. Reported increase +0.033 dex versus required +0.20 dex. This establishes the recorded hosted chronology, not absence of prior local analysis or independently verified human approval. The original run's artifacts were no longer listed at audit time, and the historical acquisition path allowed a labeled fallback reduction. The Planck downloader in [ApparentOrigin](https://github.com/PaulTiffany/ApparentOrigin/blob/67892f9f92f44b29d8a3ab2d9fd4a933fb4a2e47/cloud_run/github_actions/download_planck_pr3.sh) accepted cached files above a minimum size without checking expected hashes; this is a concrete cache-integrity limitation.

## Disposition

These are documented reference implementations and improvement opportunities, not blanket certifications. Preserve the working architecture; tighten the claim firewall, exact replay, resource boundaries and persistent evidence as needed. No private collaboration content is needed to reproduce this methodology.
