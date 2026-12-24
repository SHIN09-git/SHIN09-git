# 材料学与凝聚态 5 仓源分支地图（自动索引）

本页由 [`scripts/build_catalog.py`](../scripts/build_catalog.py) 自动生成，索引已跟踪的 **5 个材料/凝聚态仓库**中尚未合入 `main` 的 **100 条 `research/*` 源分支**。全账号全部公开项目的 **107 条**研究分支见 [`docs/ALL_RESEARCH_BRANCHES.md`](ALL_RESEARCH_BRANCHES.md)。

> **说明**：`microstructure-transport-limits`（93 条）与 `pem-load-transfer-audit`（1 条）的 94 条分支内容已无损汇总至 L2 合集仓 [materials-identifiability-studies](https://github.com/SHIN09-git/materials-identifiability-studies)。本页保留全部原始分支直达入口与跨仓对照。

## 一、5 仓总览

| 仓库 | `research/*` 分支数 | 主线主题 |
| :--- | :---: | :--- |
| [`microstructure-transport-limits`](https://github.com/SHIN09-git/microstructure-transport-limits/branches/all) | **93** | 多物理场微结构表征与反演可辨识性集群（已无损汇总至 L2 合集仓） |
| [`lj-two-site-phase-diagram`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/branches/all) | **2** | 二维三角晶格声子稳定性（Lean 证书）与六势阱壁度量 |
| [`square-lattice-seven-site-bound`](https://github.com/SHIN09-git/square-lattice-seven-site-bound/branches/all) | **2** | 导电率前沿上游源分支（已汇总至 microstructure-transport-limits）与次半窗口 |
| [`pem-load-transfer-audit`](https://github.com/SHIN09-git/pem-load-transfer-audit/branches/all) | **1** | 电化学阻抗谱弛豫时间分布（DRT）双频带可辨识性认证（已无损汇总至 L2 合集仓） |
| [`hubbard-pair-correlated-disorder`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder/branches/all) | **2** | 高阶微扰与周期超晶格有限原子读出 Lean 形式化 |

## 二、`microstructure-transport-limits` 多物理场专题分支（共 93 条）

### 多孔介质、Stokes 渗透率、TPMS 与 Knudsen 气体输运（36）

| 分支 | 提交日期 | 核心成果摘要 |
| :--- | :--- | :--- |
| [`wall-slip-layer-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/wall-slip-layer-inverse-20261220) | 2026-12-20 | Extract the shear-wave coefficient from three stationary-wall gap reads |
| [`surface-membrane-connectivity-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/surface-membrane-connectivity-20261220) | 2026-12-20 | Identify the trace-curvature penalty cutoff of the sharp membrane fold |
| [`stokes-reach-winding-spectral-sharpness-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-reach-winding-spectral-sharpness-20261220) | 2026-12-20 | Add author-checked Stokes reach and winding spectral bounds |
| [`stokes-porosity-winding-spectrum-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-porosity-winding-spectrum-20261220) | 2026-12-20 | Quantify sharp porosity and reach dependence of the Stokes spectrum |
| [`stokes-pisot-middle-eigenvalue-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-pisot-middle-eigenvalue-20261220) | 2026-12-20 | Certify the sharp middle Stokes eigenvalue reach exponent |
| [`stokes-matched-area-reach-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-matched-area-reach-20261220) | 2026-12-20 | Add author-checked area and volume matched Stokes reach examples |
| [`stokes-axis-quantitative-rigidity-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-axis-quantitative-rigidity-20261220) | 2026-12-20 | Quantify geometric rigidity at the exact axial Stokes shape optimum |
| [`short-bridge-bounded-area-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/short-bridge-bounded-area-20261220) | 2026-12-20 | Identify the exact mixed Darcy–Forchheimer logarithmic cutoff |
| [`periodic-stokes-thin-pore-certificates-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/periodic-stokes-thin-pore-certificates-20261220) | 2026-12-20 | Certify resistance and exact shape-observation ambiguity in slender S… |
| [`nmr-pore-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/nmr-pore-inverse-20261220) | 2026-12-20 | Prove finite stable acquisition for a known sparse pore catalog |
| [`descriptor-matched-brinkman-control-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/descriptor-matched-brinkman-control-20261220) | 2026-12-20 | Realize exact Stokes tensors with matched descriptors via critical Br… |
| [`connected-perforated-stokes-obstruction-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/connected-perforated-stokes-obstruction-20261220) | 2026-12-20 | Match connected pore descriptors exactly while suppressing no-slip St… |
| [`tpms-phase-inversion-stokes-void-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/tpms-phase-inversion-stokes-void-20261219) | 2026-12-19 | Tighten full-cell TPMS void bounds using exact phase interchange |
| [`thin-tube-isotropic-stokes-graphs-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/thin-tube-isotropic-stokes-graphs-20261219) | 2026-12-19 | Bound isotropic permeability of fixed networks and solve minimal tube… |
| [`stokes-two-band-3d-graph-channels-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-two-band-3d-graph-channels-20261219) | 2026-12-19 | Extend Fourier-predicted permeability to 3D vector Stokes graph channels |
| [`stokes-thin-axial-tradeoff-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-thin-axial-tradeoff-20261219) | 2026-12-19 | Prove a thin-pore axial versus transverse Stokes tradeoff |
| [`stokes-smooth-fourier-indistinguishability-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-smooth-fourier-indistinguishability-20261219) | 2026-12-19 | Separate smooth slit permeability despite exactly matching low phase … |
| [`stokes-sharp-slit-fourier-observations-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-sharp-slit-fourier-observations-20261219) | 2026-12-19 | Match sharp axial permeability observation rates for bounded-curvatur… |
| [`stokes-known-reach-fourier-bracket-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-known-reach-fourier-bracket-20261219) | 2026-12-19 | Bracket periodic transport from noisy Fourier data under certified reach |
| [`stokes-fourier-gram-upper-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stokes-fourier-gram-upper-20261219) | 2026-12-19 | Certify Stokes permeability upper matrices by finite phase Fourier Gr… |
| [`schwarz-exact-formation-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/schwarz-exact-formation-20261219) | 2026-12-19 | Certify formation-factor gaps for exact Schwarz P and D surfaces |
| [`scaffold-wetted-area-audit-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/scaffold-wetted-area-audit-20261219) | 2026-12-19 | Separate nominal strut descriptors from wetted scaffold area |
| [`scaffold-sharp-reach-area-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/scaffold-sharp-reach-area-20261219) | 2026-12-19 | Decouple scaffold surface area at a sharp positive reach budget |
| [`scaffold-pore-diameter-decoupling-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/scaffold-pore-diameter-decoupling-20261219) | 2026-12-19 | Decouple largest pore diameter at equal volume and wall area |
| [`scaffold-cubic-budget-audit-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/scaffold-cubic-budget-audit-20261219) | 2026-12-19 | Add cubic scaffold constitutive budgets and exact public-data replay |
| [`knudsen-visible-patch-bracket-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/knudsen-visible-patch-bracket-20261219) | 2026-12-19 | Bracket Knudsen capacity from visible patches and one scalar flight s… |
| [`knudsen-positive-wall-stability-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/knudsen-positive-wall-stability-20261219) | 2026-12-19 | Bound Knudsen capacity under registered positive-reach wall changes |
| [`knudsen-matched-flight-law-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/knudsen-matched-flight-law-20261219) | 2026-12-19 | Prove a matched single-flight-law Knudsen counterexample |
| [`knudsen-matched-chord-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/knudsen-matched-chord-20261219) | 2026-12-19 | Construct a matched-chord Knudsen transmission counterexample |
| [`knudsen-finite-flight-histories-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/knudsen-finite-flight-histories-20261219) | 2026-12-19 | Extend Knudsen non-identifiability to arbitrary finite flight histories |
| [`knudsen-covariance-gap-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/knudsen-covariance-gap-20261219) | 2026-12-19 | Certify Knudsen collision covariance from lags and a mixing gap |
| [`gyroid-phase-inversion-stokes-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/gyroid-phase-inversion-stokes-20261219) | 2026-12-19 | Certify an exact-geometry Gyroid Stokes upper bound |
| [`elastic-soft-phase-stokes-tradeoff-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/elastic-soft-phase-stokes-tradeoff-20261219) | 2026-12-19 | Extend the stiffness–Stokes tradeoff to finite elastic phase contrast |
| [`elastic-hs-stokes-cross-property-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/elastic-hs-stokes-cross-property-20261219) | 2026-12-19 | Prove a direct hydrostatic stiffness–Stokes permeability tradeoff |
| [`dilute-stokes-shape-stability-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/dilute-stokes-shape-stability-20261219) | 2026-12-19 | Document dilute periodic Stokes shape stability |
| [`axial-stokes-shape-optimum-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/axial-stokes-shape-optimum-20261219) | 2026-12-19 | Derive the exact low-porosity axial Stokes shape optimum |

### 扩散、晶界、Arrhenius、微结构 CT 与深度反演（23）

| 分支 | 提交日期 | 核心成果摘要 |
| :--- | :--- | :--- |
| [`ct-transport-audit-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/ct-transport-audit-20261220) | 2026-12-21 | Recover unknown flat interface position from three Gaussian interval … |
| [`winterbottom-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/winterbottom-inverse-20261220) | 2026-12-20 | Characterize the exact cubic facet-identifiability threshold and its … |
| [`texture-diffraction-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/texture-diffraction-inverse-20261220) | 2026-12-20 | Audit conflicting literal and filename labels in pinned public steel … |
| [`surface-admittance-depth-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/surface-admittance-depth-20261219) | 2026-12-20 | Quantify all-mode electrical depth instability with screened compleme… |
| [`spinodal-inverse-probes-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/spinodal-inverse-probes-20261220) | 2026-12-20 | Test spinodal fluctuation-dissipation without assuming stationarity |
| [`robin-relaxation-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/robin-relaxation-inverse-20261220) | 2026-12-20 | Make doubled plates clock-identifying even with asymmetric faces |
| [`parallel-diffusion-geometry-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/parallel-diffusion-geometry-20261220) | 2026-12-20 | Quantify near-alias instability below the diffusion doubling threshold |
| [`mixed-boundary-diffusion-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/mixed-boundary-diffusion-20261220) | 2026-12-20 | Quantify selectivity versus noise in calibrated paired diffusion spectra |
| [`layered-contact-depth-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/layered-contact-depth-20261220) | 2026-12-20 | Separate a grounded film and unknown contact using three spatial modes |
| [`hall-weak-contrast-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/hall-weak-contrast-20261220) | 2026-12-20 | Quantify Hall reversal with an independent sparse active-phase budget |
| [`grain-boundary-junction-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/grain-boundary-junction-20261220) | 2026-12-20 | Certify finite continuum examples of the grain junction crossover |
| [`grain-boundary-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/grain-boundary-inverse-20261220) | 2026-12-20 | Design size and temperature sweeps for serial disconnection waits |
| [`grain-boundary-dc-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/grain-boundary-dc-20261220) | 2026-12-20 | Certify graded-mesh continuum bounds across the checkerboard transition |
| [`graded-removal-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/graded-removal-inverse-20261220) | 2026-12-20 | Characterize the exact opposed-scan depth-coordinate gauge |
| [`diffusion-sphere-planar-alias-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/diffusion-sphere-planar-alias-20261220) | 2026-12-20 | Construct exact sphere-to-planar diffusion spectra aliases and two se… |
| [`diffusion-kinetic-phase-sweep-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/diffusion-kinetic-phase-sweep-20261220) | 2026-12-20 | Identify mixed diffusion geometries by a calibrated local kinetic pha… |
| [`darken-marker-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/darken-marker-inverse-20261220) | 2026-12-20 | Extend ternary tracer ambiguity to identical volume-frame PDEs |
| [`arrhenius-transport-geometry-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/arrhenius-transport-geometry-20261220) | 2026-12-20 | Prove sharp high-contrast isotropic activation ambiguity |
| [`arrhenius-crossover-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/arrhenius-crossover-20261220) | 2026-12-20 | Match the logarithmic contrast budget for robust cubic-isotropic acti… |
| [`stratified-three-band-registration-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stratified-three-band-registration-20261219) | 2026-12-19 | Register stratified electrical string profiles across three temporal … |
| [`stratified-depth-log-instability-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/stratified-depth-log-instability-20261219) | 2026-12-19 | Bound stable stratified depth recovery under complete modal and tempo… |
| [`contact-free-onset-depth-20261219`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/contact-free-onset-depth-20261219) | 2026-12-19 | Estimate a depth onset from four modes while canceling unknown series… |
| [`voxel-contact-scales-20261218`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/voxel-contact-scales-20261218) | 2026-12-18 | Add log-free conductivity queries with bounded position error |

### 力学超材料（拉胀/五模）、断裂、压痕与粘弹性（14）

| 分支 | 提交日期 | 核心成果摘要 |
| :--- | :--- | :--- |
| [`viscoelastic-memory-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/viscoelastic-memory-identifiability-20261220) | 2026-12-20 | Quantify loss of even time-moment information without plateau calibra… |
| [`pinned-crack-readout-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/pinned-crack-readout-20261220) | 2026-12-20 | Calibrate damage length from one interior profile and two endpoint fl… |
| [`pentamode-bundles-positive-transport-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/pentamode-bundles-positive-transport-20261220) | 2026-12-20 | Construct an exactly isotropic conducting near-pentamode from resolve… |
| [`interface-stable-cost-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/interface-stable-cost-20261220) | 2026-12-20 | Remove the rational exponent restriction on mixed-load distribution s… |
| [`indentation-passive-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/indentation-passive-identifiability-20261220) | 2026-12-20 | Break the joint Biot gauge with confined normal compliance |
| [`graded-indentation-readout-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/graded-indentation-readout-20261220) | 2026-12-20 | Locate onset depth from the high-wavenumber compliance defect |
| [`fracture-strain-contour-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/fracture-strain-contour-20261220) | 2026-12-20 | Prove the axial view count for frozen crack release |
| [`flexoelectric-readout-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/flexoelectric-readout-20261220) | 2026-12-20 | Establish sharp force-free flexoelectric boundary identifiability and… |
| [`fiber-avalanche-edges-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/fiber-avalanche-edges-20261220) | 2026-12-20 | Compute sharp entropy rates and conditional trigger selection on the … |
| [`eigenstrain-axial-design-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/eigenstrain-axial-design-20261220) | 2026-12-20 | Separate incompressibility from a true single-slip diffraction prior |
| [`conductivity-matched-elastic-shear-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/conductivity-matched-elastic-shear-20261220) | 2026-12-20 | Match conductivity, wall area and elastic bulk while separating 3D shear |
| [`cohesive-offplane-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/cohesive-offplane-inverse-20261220) | 2026-12-20 | Bound pre-failure integrability of the published FRP envelope |
| [`both-conductivities-bulk-shear-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/both-conductivities-bulk-shear-20261220) | 2026-12-20 | Match both complementary conductivities and bulk while retaining shar… |
| [`auxetic-readout-certificates-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/auxetic-readout-certificates-20261220) | 2026-12-20 | Quantify the sharp five-mixed-load tradeoff for spatial auxetic readout |

### 电池、电化学阻抗（MIEC/PITT/DVA/DRT）与隔膜/电解液（10）

| 分支 | 提交日期 | 核心成果摘要 |
| :--- | :--- | :--- |
| [`pitt-particle-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/pitt-particle-inverse-20261220) | 2026-12-20 | Identify correlated particle kinetics under calibrated common multipl… |
| [`miec-impedance-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/miec-impedance-inverse-20261220) | 2026-12-20 | Prove two-tone identification and cubic low-frequency noise limits |
| [`miec-contact-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/miec-contact-identifiability-20261220) | 2026-12-20 | Show selective high-frequency coefficient measures local surface tran… |
| [`microkinetic-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/microkinetic-identifiability-20261220) | 2026-12-20 | Identify irreversible cycle kinetics with an unknown bias-dependent a… |
| [`electrolyte-transport-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/electrolyte-transport-inverse-20261220) | 2026-12-20 | Recover nonlinear electrolyte voltage from two endpoint pairings |
| [`electrode-rail-depth-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/electrode-rail-depth-identifiability-20261220) | 2026-12-20 | Bound finite counterflow calibration of an unknown layered shunt |
| [`dva-absolute-inventory-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/dva-absolute-inventory-20261220) | 2026-12-20 | Show bounded-baseline alternatives survive a multiband voltage refit |
| [`cycling-pressure-waveform-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/cycling-pressure-waveform-20261220) | 2026-12-20 | Prove adaptive harmonic count limits and the cost of thinning a calib… |
| [`chemoelastic-particle-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/chemoelastic-particle-inverse-20261220) | 2026-12-20 | Propose a reciprocal closure test for fixture-induced impedance shifts |
| [`affine-separator-transport-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/affine-separator-transport-20261220) | 2026-12-20 | Test affine-compatible multi-reading separator curves by exact moments |

### 热输运、声子平均自由程、热电与谱反演（10）

| 分支 | 提交日期 | 核心成果摘要 |
| :--- | :--- | :--- |
| [`thermoelectric-sign-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/thermoelectric-sign-20261220) | 2026-12-20 | Determine the minimum sequential laminate depth for Seebeck reversal |
| [`thermal-phase-sheet-contact-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/thermal-phase-sheet-contact-20261220) | 2026-12-20 | Recover an unknown thermal sheet and stratified substrate from two ph… |
| [`thermal-phase-modal-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/thermal-phase-modal-identifiability-20261220) | 2026-12-20 | Prove modal phase-only thermal identifiability and exact finite-sampl… |
| [`thermal-phase-gaussian-two-widths-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/thermal-phase-gaussian-two-widths-20261220) | 2026-12-20 | Prove smooth stratified thermal recovery from two calibrated Gaussian… |
| [`thermal-desorption-identifiability-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/thermal-desorption-identifiability-20261220) | 2026-12-20 | Close joint narrow-temperature and bounded-duration desorption minima… |
| [`phonon-mfp-inverse-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/phonon-mfp-inverse-20261220) | 2026-12-20 | Prove single-trace identifiability under open spectral curve priors |
| [`patterned-thermal-face-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/patterned-thermal-face-20261220) | 2026-12-20 | Classify and fix the finite anisotropic thermal-stack depth gauge |
| [`matsubara-resolution-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/matsubara-resolution-20261220) | 2026-12-20 | Certify which ACTest moment constraint changes a finite gap decision |
| [`electrothermal-harmonic-geometry-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/electrothermal-harmonic-geometry-20261220) | 2026-12-20 | Establish sharp integral contrast threshold for thermal hotspot infer… |
| [`collocated-thermal-wave-20261220`](https://github.com/SHIN09-git/microstructure-transport-limits/tree/research/collocated-thermal-wave-20261220) | 2026-12-20 | Add contact-robust phase-only volumetric Cattaneo test |

## 三、其余 4 仓的延伸分支

| 仓库 | 分支 | 提交日期 | 核心成果摘要 |
| :--- | :--- | :--- | :--- |
| [`lj-two-site-phase-diagram`](https://github.com/SHIN09-git/lj-two-site-phase-diagram) | [`six-well-wall-metric-stage-20261218`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/tree/research/six-well-wall-metric-stage-20261218) | 2026-12-18 | Record author-checked stage draft on six-well wall metric |
| [`lj-two-site-phase-diagram`](https://github.com/SHIN09-git/lj-two-site-phase-diagram) | [`phonon-stability-20261218`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/tree/research/phonon-stability-20261218) | 2026-12-18 | Verify the exact three-colour Fourier algebra in Lean |
| [`square-lattice-seven-site-bound`](https://github.com/SHIN09-git/square-lattice-seven-site-bound) | [`subhalf-windows-20261216`](https://github.com/SHIN09-git/square-lattice-seven-site-bound/tree/research/subhalf-windows-20261216) | 2026-12-16 | Archive verified multiphase-channel bounds and quench inversion suppl… |
| [`square-lattice-seven-site-bound`](https://github.com/SHIN09-git/square-lattice-seven-site-bound) | [`conductivity-frontiers-20261216`](https://github.com/SHIN09-git/square-lattice-seven-site-bound/tree/research/conductivity-frontiers-20261216) | 2026-12-16 | Add registered sparse-probe certificates for perturbed five-port media |
| [`pem-load-transfer-audit`](https://github.com/SHIN09-git/pem-load-transfer-audit) | [`drt-band-identifiability-20261219`](https://github.com/SHIN09-git/pem-load-transfer-audit/tree/research/drt-band-identifiability-20261219) | 2026-12-19 | Certify asymmetric two-frequency DRT band bounds |
| [`hubbard-pair-correlated-disorder`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder) | [`periodic-superlattice-20261218`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder/tree/research/periodic-superlattice-20261218) | 2026-12-18 | Add Lean verification for finite atomic readout foundations |
| [`hubbard-pair-correlated-disorder`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder) | [`higher-orders-20261216`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder/tree/research/higher-orders-20261216) | 2026-12-15 | Research: integrated weights, quadratic zeros, and double-touch tapers |
