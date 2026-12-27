# JIN HANZHE · SHIN09-git

[中文主页 / Chinese](https://github.com/SHIN09-git/SHIN09-git/blob/main/README.zh.md) · [L2 Materials Hub](https://github.com/SHIN09-git/materials-identifiability-studies) · [All Research Branches](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md) · [`catalog.json`](https://github.com/SHIN09-git/SHIN09-git/blob/main/catalog.json)

Independent Researcher (Chongqing, China). Public index of open research manuscripts, reproducible audits, formal proofs, and software projects currently spanning materials science, mathematics, physics, and AI tools.

<!-- AUTO-STATS:START -->
> Auto-indexed: Materials Science **7** · Mathematics & Physics **9** · Software & AI **7** · L2 hub studies **755** · [All research branches **108**](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md)
<!-- AUTO-STATS:END -->

<!-- AUTO-HUBS:START -->
> **L2 Research Hub**: [**materials-identifiability-studies**](https://github.com/SHIN09-git/materials-identifiability-studies) (**755** studies across 5 subfields with bilingual guides) — Lossless L2 research hub organizing multiphysics identifiability and microstructure-inverse studies across porous transport, diffusion/grain boundaries, mechanics/metamaterials, electrochemistry, and thermal/phonon problems.
<!-- AUTO-HUBS:END -->

> **Note**: Unless stated otherwise, research repositories are public preprints or reproducible audits (with offline reproduction entry points and explicit scope limits), not peer-reviewed journal articles. Transparent human–AI co-authorship is supported; participating models and contributions are documented per project.

---

## Selected Highlights

<!-- AUTO-FEATURED:START -->
| Field | Highlight (One-Line Takeaway) | Paper / Verification | Status & Date |
| :--- | :--- | :--- | :--- |
| Microstructure–transport | [**microstructure-transport-limits**](https://github.com/SHIN09-git/microstructure-transport-limits)<br>In a periodic two-phase model with 10⁶:1 local phase contrast, two 256³ cells differ at only 24 voxels yet have an effective conductivity ratio strictly above 54.83. | [Overview](https://github.com/SHIN09-git/microstructure-transport-limits) · [Reproduce](https://github.com/SHIN09-git/microstructure-transport-limits/blob/main/transport/REPRODUCE.md) | [`v1.0.0`](https://github.com/SHIN09-git/microstructure-transport-limits/releases/tag/v1.0.0)<br>2026-12-16 |
| Crystal phases & slip | [**lj-two-site-phase-diagram**](https://github.com/SHIN09-git/lj-two-site-phase-diagram)<br>Global zero-temperature ground-state phase diagram for any planar two-site Lennard–Jones unit cell with both relative atomic shift and overall scale relaxed. | [Preprint (PDF)](https://github.com/SHIN09-git/lj-two-site-phase-diagram/blob/main/output/pdf/two-site-landscape.pdf) · [Reproduce](https://github.com/SHIN09-git/lj-two-site-phase-diagram/blob/main/REPRODUCE.md) | [`v1.0.0`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/releases/tag/v1.0.0)<br>2026-12-13 |
| Analytic number theory | [**prime-error-moment-oscillation**](https://github.com/SHIN09-git/prime-error-moment-oscillation)<br>Assuming all nontrivial zeros of ζ lie on the critical line, for any p > 0 and fixed r > 1, the limit points of normalized p-th absolute moments of ψ(x) − x on [X, rX] as X → ∞ form a nondegenerate closed interval (zero hypothesis is an external input; Lean verifies part of the argument). | [English Paper](https://github.com/SHIN09-git/prime-error-moment-oscillation/blob/main/paper-english.pdf) · [Proof & Verification](https://github.com/SHIN09-git/prime-error-moment-oscillation#proof-and-verification) | Frozen (no release)<br>2026-11-21 |
| Probability | [**contact-process-matrix-obstruction**](https://github.com/SHIN09-git/contact-process-matrix-obstruction)<br>For survival certificates built from fixed padding boundaries and two fixed matrices, the original note rules out 2D certificates and the supplement extends the obstruction to arbitrary finite dimension (excludes this certificate class only; does not prove extinction). | [2D Note (PDF)](https://github.com/SHIN09-git/contact-process-matrix-obstruction/blob/main/two_state_obstruction.pdf) · [Finite-Dim Supplement (Snapshot)](https://github.com/SHIN09-git/contact-process-matrix-obstruction/tree/b498df6813ced28896fa2ff883e8dbec24cf5f11/supplements/finite-state-exclusion) | Frozen (no release)<br>2026-11-21 |
| Materials informatics | [**obelix-error-floor-audit**](https://github.com/SHIN09-git/obelix-error-floor-audit)<br>Reproduces the 0.4078 dex mean absolute deviation around group medians in OBELiX repeated records and explains why that statistic alone does not imply a universal prediction-error floor. | [Paper (PDF)](https://github.com/SHIN09-git/obelix-error-floor-audit/blob/main/output/pdf/obelix_error_floor_audit.pdf) · [Reproduce](https://github.com/SHIN09-git/obelix-error-floor-audit/blob/main/REPRODUCIBILITY.md) | [`v1.0.1`](https://github.com/SHIN09-git/obelix-error-floor-audit/releases/tag/v1.0.1)<br>2026-10-22 |
<!-- AUTO-FEATURED:END -->

---

## 1. Materials Science

Computational theory of microstructure–property limits, crystal energy landscapes, and reproducible audits of experimental energy-materials benchmarks (solid-state electrolytes, PEM electrolysis, and CO₂RR electrocatalysts).

<!-- AUTO-MATERIALS-TABLE:START -->
| Repository & Study | Subfield | Core Result | Verification & Status | Date |
| :--- | :--- | :--- | :--- | :--- |
| [**microstructure-transport-limits**](https://github.com/SHIN09-git/microstructure-transport-limits)<br>Continuum conductivity limits from microstructure data | Microstructure–transport | Two 256³ bipercolating periodic cells with matched volume fraction, winding cuts, and 8-point TV distance 3/262144 still differ by >54.83× in effective conductivity at 10⁶ contrast (>38.48× under perturbation), with <1%/3% registered sparse-probe certificates. | Exact replay · Integer cert.<br>[`v1.0.0`](https://github.com/SHIN09-git/microstructure-transport-limits/releases/tag/v1.0.0) | 2026-12-16 |
| [**lj-two-site-phase-diagram**](https://github.com/SHIN09-git/lj-two-site-phase-diagram) · [PDF](https://github.com/SHIN09-git/lj-two-site-phase-diagram/blob/main/output/pdf/two-site-landscape.pdf)<br>Scale-relaxed planar two-site Lennard–Jones ground states | Crystal phases & slip | Two full English preprints (23 pp + 26 pp) with interval certificates: global ground-state phase diagram, stationary-point classification, 48.60% non-affine shear-barrier drop, exact N-row slip limit (0.738115…), and small-angle switching Hausdorff dimension (0.485904). | Interval cert. · Lean 4<br>[`v1.0.0`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/releases/tag/v1.0.0) | 2026-12-13 |
| [**obelix-error-floor-audit**](https://github.com/SHIN09-git/obelix-error-floor-audit) · [EN docs](https://github.com/SHIN09-git/obelix-error-floor-audit/blob/main/README.en.md)<br>Reproducible audit of repeated-composition dispersion in OBELiX | Materials informatics | Reproduces the 0.4078 dex within-group MAD in OBELiX, proves via Lean 4 and a LATP source case why it does not identify a universal ML error floor (exact group-constant min MAE is 0.083 overall / 0.030 on test). | Lean 4 · Data audit · Exact replay<br>[`v1.0.1`](https://github.com/SHIN09-git/obelix-error-floor-audit/releases/tag/v1.0.1) | 2026-10-22 |
| [**square-lattice-seven-site-bound**](https://github.com/SHIN09-git/square-lattice-seven-site-bound)<br>Sharp 5/64 minimax bound for downhill nearest-neighbor exchange on the square lattice | Microstructure–transport | Proves a sharp 5/64 minimax absolute error bound for predicting downhill nearest-neighbor exchange from all-distance pair and 7-site local statistics, with 168 quench trajectories and 2D one-third-window conductivity counterexamples. | Exact replay · Simulation<br>[`v1.3.0`](https://github.com/SHIN09-git/square-lattice-seven-site-bound/releases/tag/v1.3.0) | 2026-11-29 |
| [**pem-load-transfer-audit**](https://github.com/SHIN09-git/pem-load-transfer-audit) · [EN docs](https://github.com/SHIN09-git/pem-load-transfer-audit/blob/main/README.en.md)<br>Reproducible audit of high-to-low-load prediction in PEM water electrolysis | Electrochemistry & energy | Audits 23.76M-row PEM electrolysis trajectories (Pt/C, PtBlack, PtNano, Reference): fixed high-load affine maps systematically underpredict late low-load H₂ crossover and underperform simple time baselines; evaluates sparse recalibration limits. | Data audit · Exact replay<br>[`v1.0.1`](https://github.com/SHIN09-git/pem-load-transfer-audit/releases/tag/v1.0.1) | 2026-10-22 |
| [**ocx24-her-co-selectivity**](https://github.com/SHIN09-git/ocx24-her-co-selectivity) · [EN docs](https://github.com/SHIN09-git/ocx24-her-co-selectivity/blob/main/README.en.md)<br>Reproducible grouped evaluation of HER premeasurement in OCx24 | Electrochemistry & energy | Leakage-controlled grouped evaluation across 441 electrode pairs (48 elemental families) in OCx24; reproducible negative result showing HER premeasurement does not reliably improve CO Faradaic efficiency prediction. | Data audit · Exact replay<br>[`v1.0.1`](https://github.com/SHIN09-git/ocx24-her-co-selectivity/releases/tag/v1.0.1) | 2026-10-22 |
| [**materials-identifiability-studies**](https://github.com/SHIN09-git/materials-identifiability-studies)<br>Materials Microstructure & Multiphysics Identifiability Studies (755 studies) | Microstructure–transport | Lossless L2 research hub organizing multiphysics identifiability and microstructure-inverse studies across porous transport, diffusion/grain boundaries, mechanics/metamaterials, electrochemistry, and thermal/phonon problems. | Exact replay · Lean 4<br>L2 Hub · 755 studies | 2026-12-20 |
<!-- AUTO-MATERIALS-TABLE:END -->

<!-- AUTO-MATERIALS-LINKS:START -->
- **L2 Research Hub**: [**materials-identifiability-studies**](https://github.com/SHIN09-git/materials-identifiability-studies) (currently **755** multiphysics studies organized across 5 subfields with bilingual starter guides).
- **5-Repo Materials Source Branch Map**: [`docs/MATERIALS_BRANCH_MAP.md`](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/MATERIALS_BRANCH_MAP.md) (5 tracked materials / condensed-matter repos, **100** `research/*` branches).
- **Full-Account Research Branches Index**: [`docs/ALL_RESEARCH_BRANCHES.md`](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md) (all public non-fork repos, **108** `research/*` branches).
<!-- AUTO-MATERIALS-LINKS:END -->

---

## 2. Mathematics & Theoretical Physics

Correlated-disorder lattice dynamics (Bose–Hubbard), 3D Lorentz mirror transport, prime-number-theorem error bounds (Lean 4), 1D contact-process obstructions, warp-wall regularization, and independent reproducibility audits.

<!-- AUTO-MATH-PHYSICS-TABLE:START -->
| Repository & Study | Subfield | Core Result | Verification & Status | Date |
| :--- | :--- | :--- | :--- | :--- |
| [**hubbard-pair-correlated-disorder**](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder)<br>Second-order dissociation of a Hubbard bound pair in a correlated lattice potential | Condensed matter | 18-page Zenodo preprint (DOI 10.5281/zenodo.23552352) with Lean 4 proofs: closed-form second-order dissociation kernel, high-pass disorder closure windows, and endpoint power laws in a 1D Bose–Hubbard chain. | Lean 4 · Exact replay<br>[`v1.0.1`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder/releases/tag/v1.0.1) | 2026-10-22 |
| [**mirror3d-partial-ports**](https://github.com/SHIN09-git/mirror3d-partial-ports)<br>Pure retroreflection and partial-port crossing fluctuations in the 3D Lorentz mirror model | Statistical physics | Exact pathwise reduction for pure retroreflection (verified in Lean 4), 3D multiterminal diffusive stripe formulas, and locally preregistered numerical checks across 3.67M disorder environments. | Lean 4 · Simulation<br>[`v1.0.1`](https://github.com/SHIN09-git/mirror3d-partial-ports/releases/tag/v1.0.1) | 2026-11-03 |
| [**dyadic-prime-mean-square**](https://github.com/SHIN09-git/dyadic-prime-mean-square) · [PDF](https://github.com/SHIN09-git/dyadic-prime-mean-square/blob/main/dyadic-mean-square-english.pdf)<br>A dyadic mean-square bound in the prime number theorem | Analytic number theory | Bilingual preprint establishing a dyadic mean-square bound for the prime-counting error, with Lean 4 certificates and reproducible interval computations. | Lean 4 · Interval cert.<br>Frozen (no release) | 2026-11-21 |
| [**prime-error-moment-oscillation**](https://github.com/SHIN09-git/prime-error-moment-oscillation) · [PDF](https://github.com/SHIN09-git/prime-error-moment-oscillation/blob/main/paper-english.pdf)<br>Higher moments of the prime number theorem error | Analytic number theory | Bilingual preprint on subsequential limits and oscillation of normalized higher moments of the prime-counting error, with Lean 4 proofs and fourth-moment certificates. | Lean 4 · Interval cert.<br>Frozen (no release) | 2026-11-21 |
| [**prime-sign-correlations**](https://github.com/SHIN09-git/prime-sign-correlations) · [PDF](https://github.com/SHIN09-git/prime-sign-correlations/blob/main/paper-english.pdf)<br>Recovering prime powers from sign correlations in short prime-counting intervals | Analytic number theory | Bilingual preprint on short-interval prime-counting sign correlations and first reversals, with Lean 4 proofs and rigorous numerical checks. | Lean 4 · Exact replay<br>Frozen (no release) | 2026-11-21 |
| [**contact-process-matrix-obstruction**](https://github.com/SHIN09-git/contact-process-matrix-obstruction) · [PDF](https://github.com/SHIN09-git/contact-process-matrix-obstruction/blob/main/two_state_obstruction.pdf)<br>Matrix-product survival certificate obstructions for the 1D contact process | Probability | Bilingual mathematical note excluding two-dimensional matrix-product survival certificates for the 1D contact process, with pinned finite-dimensional supplement snapshots. | Exact replay<br>Frozen (no release) | 2026-11-21 |
| [**warp-wall-regularization**](https://github.com/SHIN09-git/warp-wall-regularization)<br>Polar singularity and gradient regularization of a fixed-sphere Alcubierre wall | Gravity & relativity | Follow-up to unsolved-science PR #3406 (PHYS-0005): matching asymptotic orders for weak quadratic gradient penalties and exact leading coefficient for pointwise gradient caps on a fixed-sphere Alcubierre wall. | Exact replay<br>Frozen (no release) | 2026-12-06 |
| [**null-cone-quantum-gravity-verification**](https://github.com/SHIN09-git/null-cone-quantum-gravity-verification)<br>Independent reproducibility studies of arXiv:2611.34924v1 | Gravity & relativity | Independent numerical and formal reproducibility studies of arXiv:2611.34924v1 Section 4.4 transition amplitudes and Section 5.2 closed gluing / finite-dimensionality arguments. | Exact replay<br>[`v0.3.0-rc.2`](https://github.com/SHIN09-git/null-cone-quantum-gravity-verification/releases/tag/v0.3.0-rc.2) | 2026-11-26 |
| [**integer-mult-screening-audit**](https://github.com/SHIN09-git/integer-mult-screening-audit) · [EN docs](https://github.com/SHIN09-git/integer-mult-screening-audit/blob/main/README.en.md)<br>Source-bound quadratic screening and exact-fallback audit for integer multiplication | Algorithms | Source-bound quadratic screening and exact-fallback timing audit for an integer-multiplication pricing invoice under the OpenAI #109 framework. | Exact replay<br>[`v1.0.1`](https://github.com/SHIN09-git/integer-mult-screening-audit/releases/tag/v1.0.1) | 2026-10-22 |
<!-- AUTO-MATH-PHYSICS-TABLE:END -->

---

## 3. Software, AI Runtimes & Interactive Tools

<!-- AUTO-SOFTWARE-TABLE:START -->
| Repository | Category | Overview | Release / Status | Updated |
| :--- | :--- | :--- | :--- | :--- |
| [**Context-Diet**](https://github.com/SHIN09-git/Context-Diet) | AI runtime & evals | Resumable autonomous context-management runtime testing whether LLMs can budget their own next-turn context, with preregistered experiments and replay data (Chinese docs). | Active | 2026-12-17 |
| [**riverside-journal-community**](https://github.com/SHIN09-git/riverside-journal-community) | Games | Streaming AI-generated pixel RPG prototype where the next level is prepared while the player plays the current one, with offline replays and timing benchmarks (Chinese UI/docs). | [`v0.13.0`](https://github.com/SHIN09-git/riverside-journal-community/releases/tag/v0.13.0) | 2026-12-22 |
| [**novel**](https://github.com/SHIN09-git/novel) | Writing & docs | Local-first AI workbench for long-form fiction: chapters, characters, foreshadowing, review, and revision tracking (Chinese UI/docs). | [`v0.1.6-preview.25`](https://github.com/SHIN09-git/novel/releases/tag/v0.1.6-preview.25) | 2026-12-21 |
| [**doc-manager**](https://github.com/SHIN09-git/doc-manager) | Writing & docs | Local-first Chinese document management, AI drafting, and reusable style-rule workbench (Chinese UI/docs). | [`v0.1.0-20261031`](https://github.com/SHIN09-git/doc-manager/releases/tag/v0.1.0-20261031) | 2026-12-18 |
| [**zhibiren-skill-builder**](https://github.com/SHIN09-git/zhibiren-skill-builder) | Writing & docs | Codex skill that distills reusable writing rules from a corpus of similar Chinese documents (Chinese docs). | Active | 2026-12-18 |
| [**AI-Photoshoots-from-Home**](https://github.com/SHIN09-git/AI-Photoshoots-from-Home) | Creative apps | Local Next.js + Prisma + SQLite AI photoshoot studio supporting mock and OpenAI image generation (Chinese UI/docs). | Active | 2026-12-21 |
| [**nut**](https://github.com/SHIN09-git/nut) | Games | Godot 4.7.1 ant-colony observation game graybox with fixed-timestep simulation and automated tests (Chinese docs). | Active | 2026-10-05 |
<!-- AUTO-SOFTWARE-TABLE:END -->

<!-- AUTO-UNCLASSIFIED:START -->
### Newly Discovered Unclassified Repositories (Add `STUDY.yml`)

- [**context-diet-report-pages**](https://github.com/SHIN09-git/context-diet-report-pages) (2026-12-26): Context Diet · 研报查页评测集。9 份公开披露文件、36 道中文题、82 个作答字段。Offline scoring for answers and page citations. MITNC-1.1.
- [**tongxi-zh-reasoning**](https://github.com/SHIN09-git/tongxi-zh-reasoning) (2026-12-26): 同席 · 中文推理评测集。6 个原创虚构案件、60 道四选一题、证据标注与离线评分器。Chinese reasoning with case-local evidence. MITNC-1.1.
<!-- AUTO-UNCLASSIFIED:END -->

---

## Catalog Automation

This English homepage, its synchronized Chinese mirror [`README.zh.md`](https://github.com/SHIN09-git/SHIN09-git/blob/main/README.zh.md), and [`catalog.json`](https://github.com/SHIN09-git/SHIN09-git/blob/main/catalog.json) are maintained automatically by Python stdlib scripts and GitHub Actions. Any new public repository or hub subdirectory with a `STUDY.yml` file is indexed automatically:

- [Archiving schema & `STUDY.yml` spec](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/STUDY_SCHEMA.md) · [`templates/STUDY.yml`](https://github.com/SHIN09-git/SHIN09-git/blob/main/templates/STUDY.yml)
- [Pre-promotion checklist](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/PROMOTION_CHECKLIST.md) · [Agent workflow rules](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/AGENT_WORKFLOW_RULE.md)
- [All research branches index](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md) · [5-repo materials branch map](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/MATERIALS_BRANCH_MAP.md)
