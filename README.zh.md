# JIN HANZHE · SHIN09-git

[English](https://github.com/SHIN09-git) · [材料专题库（中文）](https://github.com/SHIN09-git/materials-identifiability-studies/blob/main/README.zh.md) · [全账号研究分支](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md) · [`catalog.json`](https://github.com/SHIN09-git/SHIN09-git/blob/main/catalog.json)

独立研究者（Independent Researcher, Chongqing, China）。本页索引已公开的研究手稿、可复现审计、形式化证明与软件项目，目前涵盖材料科学、数学、物理及 AI 工具等方向。

<!-- AUTO-STATS:START -->
> 当前自动收录：材料学 **7** 仓 · 数学与物理 **9** 仓 · 软件与 AI 工具 **7** 仓 · L2 专题 **755** 项 · [全账号研究分支 **108** 条](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md)
<!-- AUTO-STATS:END -->

<!-- AUTO-HUBS:START -->
> **专题库直达**：[**materials-identifiability-studies**](https://github.com/SHIN09-git/materials-identifiability-studies/blob/main/README.zh.md)（当前 **755** 项专题，含 5 分区中英双语导读） — 持续收录材料微结构表征与多物理场反演专题研究（多孔 Stokes/Knudsen、扩散/晶界/CT、力学超材料/断裂、电化学/电池、热/声子/热电），原样保留全部内部互链与溯源信息。
<!-- AUTO-HUBS:END -->

> **说明**：除特别注明外，科研仓库均为公开研究稿或审计报告（附离线复现入口与适用边界），尚未经过期刊同行评审。支持透明的人机共同署名，各项目如实记录参与模型与贡献分工。

---

## 代表成果 / Selected Highlights

<!-- AUTO-FEATURED:START -->
| 方向 | 代表成果（一句话结论） | 论文 / 核验入口 | 状态与日期 |
| :--- | :--- | :--- | :--- |
| 微结构—输运极限 | [**microstructure-transport-limits**](https://github.com/SHIN09-git/microstructure-transport-limits)<br>在两相电导率相差 100 万倍的周期模型中，两个 256³ 样本仅有 24 个体素不同，有效电导率之比却超过 54.83。 | [中文导读](https://github.com/SHIN09-git/microstructure-transport-limits/blob/main/transport/zh.md) · [复算说明](https://github.com/SHIN09-git/microstructure-transport-limits/blob/main/transport/REPRODUCE.md) | [`v1.0.0`](https://github.com/SHIN09-git/microstructure-transport-limits/releases/tag/v1.0.0)<br>2026-12-16 |
| 晶体相图与滑移力学 | [**lj-two-site-phase-diagram**](https://github.com/SHIN09-git/lj-two-site-phase-diagram)<br>对任意给定的二维晶胞形状，同时优化胞内两个原子的相对位置和晶胞整体尺度，给出零温基态的全局相图。 | [英文预印本](https://github.com/SHIN09-git/lj-two-site-phase-diagram/blob/main/output/pdf/two-site-landscape.pdf) · [复算说明](https://github.com/SHIN09-git/lj-two-site-phase-diagram/blob/main/REPRODUCE.md) | [`v1.0.0`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/releases/tag/v1.0.0)<br>2026-12-13 |
| 解析数论 | [**prime-error-moment-oscillation**](https://github.com/SHIN09-git/prime-error-moment-oscillation)<br>以黎曼 ζ 函数的非平凡零点均在临界线上为前提，对任意 p > 0 和固定 r > 1，当 X → ∞ 时，ψ(x)−x 在 [X, rX] 上的归一化 p 阶绝对矩的极限点构成一个非退化闭区间（零点性质为外部输入，Lean 核验部分论证）。 | [中文论文](https://github.com/SHIN09-git/prime-error-moment-oscillation/blob/main/paper-chinese.pdf) · [核验范围及复算说明](https://github.com/SHIN09-git/prime-error-moment-oscillation#proof-and-verification) | 已冻结（未打 Release）<br>2026-11-21 |
| 概率论 | [**contact-process-matrix-obstruction**](https://github.com/SHIN09-git/contact-process-matrix-obstruction)<br>对采用固定填充边界和两个固定矩阵的一类存活证书，原稿排除了二维情形，续稿将排除结果推广到任意有限维（仅排除此类证书，不能据此断言接触过程灭绝）。 | [二维原稿](https://github.com/SHIN09-git/contact-process-matrix-obstruction/blob/main/two_state_obstruction.pdf) · [有限维续稿（研究快照）](https://github.com/SHIN09-git/contact-process-matrix-obstruction/tree/b498df6813ced28896fa2ff883e8dbec24cf5f11/supplements/finite-state-exclusion) | 已冻结（未打 Release）<br>2026-11-21 |
| 材料信息学审计 | [**obelix-error-floor-audit**](https://github.com/SHIN09-git/obelix-error-floor-audit)<br>复现 OBELiX 重复记录中相对组内中位数的平均绝对偏差（0.4078 dex），并说明为什么仅凭这个数无法推出通用的预测误差下限。 | [英文短文](https://github.com/SHIN09-git/obelix-error-floor-audit/blob/main/output/pdf/obelix_error_floor_audit.pdf) · [复算说明](https://github.com/SHIN09-git/obelix-error-floor-audit/blob/main/REPRODUCIBILITY.md) | [`v1.0.1`](https://github.com/SHIN09-git/obelix-error-floor-audit/releases/tag/v1.0.1)<br>2026-10-22 |
<!-- AUTO-FEATURED:END -->

---

## 一、材料学研究 / Materials Science

涵盖计算材料理论极限（微结构均质化电导率、二元合金交换与分相、二维 Lennard–Jones 晶体相图与非仿射滑移）与能源材料数据基准审计（固态锂离子电解质 OBELiX、PEM 水电解 MEA、CO₂RR 电催化剂 OCx24）。

<!-- AUTO-MATERIALS-TABLE:START -->
| 仓库与成果 | 子方向 | 核心内容 | 验证与版本/状态 | 日期 |
| :--- | :--- | :--- | :--- | :--- |
| [**microstructure-transport-limits**](https://github.com/SHIN09-git/microstructure-transport-limits)<br>2D/3D 微结构—宏观电导率极限与稀疏探测证书 | 微结构—输运极限 | 256³ 周期复合材料仅改 24 体素、双相双渗流同最小割、8 点统计总变差 0.001144% 却电导率差 >54.83 倍（含容差 >38.48 倍），并给出 <1%/3% 定位稀疏探测证书。 | 精确复算 · 整数证书<br>[`v1.0.0`](https://github.com/SHIN09-git/microstructure-transport-limits/releases/tag/v1.0.0) | 2026-12-16 |
| [**lj-two-site-phase-diagram**](https://github.com/SHIN09-git/lj-two-site-phase-diagram)<br>二维 Lennard–Jones 二原子晶体相图、驻点与滑移能垒 | 晶体相图与滑移力学 | 两篇完整预印本（23 页 + 26 页）：零温全局相图、4/5 类势能面驻点、非仿射弛豫降剪切能垒 48.60%、任意 N 排滑移精确极限（0.738115…）及小角相变豪斯多夫维数（0.485904）。 | 区间证书 · Lean 4<br>[`v1.0.0`](https://github.com/SHIN09-git/lj-two-site-phase-diagram/releases/tag/v1.0.0) | 2026-12-13 |
| [**obelix-error-floor-audit**](https://github.com/SHIN09-git/obelix-error-floor-audit)<br>固态锂离子电解质数据库 OBELiX 误差下限审计（MARD-01） | 材料信息学审计 | 复现 0.4078 dex 组内 MAD，以 Lean 4 证明并结合 LATP 文献溯源说明其不能直接作为通用 ML 预测误差下限（全集/测试集组内常数最小 MAE 仅 0.083/0.030）。 | Lean 4 · 数据审计 · 精确复算<br>[`v1.0.1`](https://github.com/SHIN09-git/obelix-error-floor-audit/releases/tag/v1.0.1) | 2026-10-22 |
| [**square-lattice-seven-site-bound**](https://github.com/SHIN09-git/square-lattice-seven-site-bound)<br>二元方格交换降能概率 5/64 锐界、淬火分相与 1/3 窗口导电率反例 | 微结构—输运极限 | 证明全距离两点 + 7 点统计预测二元方格交换降能概率的锐界为 5/64，含 168 条淬火分相模拟与 2D 三分之一窗口导电率反例（也是微结构输运旗舰仓的上游源研究）。 | 精确复算 · 数值模拟<br>[`v1.3.0`](https://github.com/SHIN09-git/square-lattice-seven-site-bound/releases/tag/v1.3.0) | 2026-11-29 |
| [**pem-load-transfer-audit**](https://github.com/SHIN09-git/pem-load-transfer-audit)<br>PEM 水电解跨负载氢渗透预测与再校准审计（GRC_LoadTransfer_01） | 电化学与能源材料 | 基于 2,376 万行长期运行数据（Pt/C、PtBlack、PtNano、Reference）揭示高载仿射映射随漂移持续低估、弱于时间基线，并延伸至 EIS-DRT 双频可辨识性认证。 | 数据审计 · 精确复算<br>[`v1.0.1`](https://github.com/SHIN09-git/pem-load-transfer-audit/releases/tag/v1.0.1) | 2026-10-22 |
| [**ocx24-her-co-selectivity**](https://github.com/SHIN09-git/ocx24-her-co-selectivity)<br>CO₂RR 电催化剂 OCx24：HER 前测对 CO 选择性预测的增量审计 | 电化学与能源材料 | 在 441 电极/48 元素组合上执行防泄漏分组验证与置换对照，以可复现负结果证伪“HER 前测可稳定改善 CO 法拉第效率预测与筛选”。 | 数据审计 · 精确复算<br>[`v1.0.1`](https://github.com/SHIN09-git/ocx24-her-co-selectivity/releases/tag/v1.0.1) | 2026-10-22 |
| [**materials-identifiability-studies**](https://github.com/SHIN09-git/materials-identifiability-studies) · [中文](https://github.com/SHIN09-git/materials-identifiability-studies/blob/main/README.zh.md)<br>材料微结构表征与多物理场反演可辨识性专题库（755 项） | 微结构—输运极限 | 持续收录材料微结构表征与多物理场反演专题研究（多孔 Stokes/Knudsen、扩散/晶界/CT、力学超材料/断裂、电化学/电池、热/声子/热电），原样保留全部内部互链与溯源信息。 | 精确复算 · Lean 4<br>L2 合集 · 755 项 | 2026-12-20 |
<!-- AUTO-MATERIALS-TABLE:END -->

<!-- AUTO-MATERIALS-LINKS:START -->
- **L2 专题合集仓**：[**materials-identifiability-studies**](https://github.com/SHIN09-git/materials-identifiability-studies/blob/main/README.zh.md)（当前收录 **755** 项多物理场专题，按 5 个子方向提供目录与中英双语入门导读）。
- **材料学 5 仓源分支地图**：[`docs/MATERIALS_BRANCH_MAP.md`](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/MATERIALS_BRANCH_MAP.md)（已跟踪 5 个材料/凝聚态仓共 **100** 条 `research/*` 分支）。
- **全账号研究分支总索引**：[`docs/ALL_RESEARCH_BRANCHES.md`](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md)（覆盖全部公开非派生仓共 **108** 条 `research/*` 分支）。
<!-- AUTO-MATERIALS-LINKS:END -->

---

## 二、数学与理论物理 / Mathematics & Theoretical Physics

包括强关联无序晶格（Bose–Hubbard）、三维 Lorentz 镜无序输运、素数定理误差（Lean 4）、接触过程、固定球舱曲速壁正则化与量子引力/整数乘法独立审计。

<!-- AUTO-MATH-PHYSICS-TABLE:START -->
| 仓库与成果 | 子方向 | 核心内容 | 验证与版本/状态 | 日期 |
| :--- | :--- | :--- | :--- | :--- |
| [**hubbard-pair-correlated-disorder**](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder)<br>空间关联无序晶格中 Hubbard 束缚对的二阶解离（Zenodo 预印本） | 凝聚态多体 | 18 页 Zenodo 预印本（DOI 10.5281/zenodo.23552352）+ Lean 4 证明：推导二阶解离核闭式表达、高通无序关闭窗口与端点幂律。 | Lean 4 · 精确复算<br>[`v1.0.1`](https://github.com/SHIN09-git/hubbard-pair-correlated-disorder/releases/tag/v1.0.1) | 2026-10-22 |
| [**mirror3d-partial-ports**](https://github.com/SHIN09-git/mirror3d-partial-ports)<br>三维 Lorentz 镜模型的纯后向反射约化与部分端口穿越涨落 | 统计物理与无序输运 | 给出纯后向反射到全开参考图的精确约化、三维多端扩散计数条纹公式，并以 367 万无序样本与 Lean 证明核验。 | Lean 4 · 数值模拟<br>[`v1.0.1`](https://github.com/SHIN09-git/mirror3d-partial-ports/releases/tag/v1.0.1) | 2026-11-03 |
| [**dyadic-prime-mean-square**](https://github.com/SHIN09-git/dyadic-prime-mean-square)<br>素数定理误差的二进均方界（Lean 4 证书） | 解析数论 | 素数定理误差的二进均方界，附 Lean 4 形式化证书与可复现区间计算。 | Lean 4 · 区间证书<br>已冻结（未打 Release） | 2026-11-21 |
| [**prime-error-moment-oscillation**](https://github.com/SHIN09-git/prime-error-moment-oscillation)<br>素数定理误差的高阶矩与振荡（双语预印本 + Lean 证明） | 解析数论 | 素数定理误差高阶矩的双语预印本、Lean 证明与可复现四阶矩证书。 | Lean 4 · 区间证书<br>已冻结（未打 Release） | 2026-11-21 |
| [**prime-sign-correlations**](https://github.com/SHIN09-git/prime-sign-correlations)<br>从短区间素数计数符号关联恢复素数幂 | 解析数论 | 短区间素数计数符号关联的双语预印本、Lean 证明与严格数值核验。 | Lean 4 · 精确复算<br>已冻结（未打 Release） | 2026-11-21 |
| [**contact-process-matrix-obstruction**](https://github.com/SHIN09-git/contact-process-matrix-obstruction)<br>一维接触过程存活证书的二维矩阵乘积排除定理 | 概率论 | 关于一维接触过程有统一上界次调和存活证书的二维矩阵乘积排除定理双语数学短文。 | 精确复算<br>已冻结（未打 Release） | 2026-11-21 |
| [**warp-wall-regularization**](https://github.com/SHIN09-git/warp-wall-regularization)<br>固定球舱曲速壁的极点奇性与梯度正则化代价 | 引力与相对论 | 接续 unsolved-science PR #3406（PHYS-0005），证明弱二次惩罚与逐点梯度上限下 Alcubierre 曲速壁负能量降幅的渐近阶与保留率。 | 精确复算<br>已冻结（未打 Release） | 2026-12-06 |
| [**null-cone-quantum-gravity-verification**](https://github.com/SHIN09-git/null-cone-quantum-gravity-verification)<br>arXiv:2611.34924v1 独立复现审计（跃迁振幅与闭粘合） | 引力与相对论 | 针对 arXiv:2611.34924v1 第 4.4 节跃迁振幅与第 5.2 节闭粘合有限维论证的独立复现检验。 | 精确复算<br>[`v0.3.0-rc.2`](https://github.com/SHIN09-git/null-cone-quantum-gravity-verification/releases/tag/v0.3.0-rc.2) | 2026-11-26 |
| [**integer-mult-screening-audit**](https://github.com/SHIN09-git/integer-mult-screening-audit)<br>整数乘法定价发票的二次筛选与精确回退审计 | 算法复杂度 | 面向 OpenAI #109 整数乘法下界框架的一份源码绑定二次筛选与精确回退审计。 | 精确复算<br>[`v1.0.1`](https://github.com/SHIN09-git/integer-mult-screening-audit/releases/tag/v1.0.1) | 2026-10-22 |
<!-- AUTO-MATH-PHYSICS-TABLE:END -->

---

## 三、AI 运行时、创作工具与游戏 / Software & Interactive Tools

<!-- AUTO-SOFTWARE-TABLE:START -->
| 仓库 | 类型 | 简介 | 版本 / 状态 | 最近更新 |
| :--- | :--- | :--- | :--- | :--- |
| [**Context-Diet**](https://github.com/SHIN09-git/Context-Diet) | AI 运行时与评测 | 检验模型能否自主管理下一轮上下文的可恢复运行时，含小说工作台、软件工程与账册实验的预登记与复现数据。 | 持续更新 | 2026-12-17 |
| [**riverside-journal-community**](https://github.com/SHIN09-git/riverside-journal-community) | 游戏开发 | “你在玩这一关，AI 在做下一关”的流式像素 RPG 原型，含本机开玩、离线回放与计时实验。 | [`v0.13.0`](https://github.com/SHIN09-git/riverside-journal-community/releases/tag/v0.13.0) | 2026-12-22 |
| [**novel**](https://github.com/SHIN09-git/novel) | 写作与文档工作台 | 支持章节、角色、伏笔、审稿与修订管理的本地优先 AI 长篇创作工作台。 | [`v0.1.6-preview.25`](https://github.com/SHIN09-git/novel/releases/tag/v0.1.6-preview.25) | 2026-12-21 |
| [**doc-manager**](https://github.com/SHIN09-git/doc-manager) | 写作与文档工作台 | 本地优先的中文文档管理、AI 起草与可复用写作规范构建工具。 | [`v0.1.0-20261031`](https://github.com/SHIN09-git/doc-manager/releases/tag/v0.1.0-20261031) | 2026-12-18 |
| [**zhibiren-skill-builder**](https://github.com/SHIN09-git/zhibiren-skill-builder) | 写作与文档工作台 | 从多篇同类中文文档中提炼可复用写作规则的 Codex Skill。 | 持续更新 | 2026-12-18 |
| [**AI-Photoshoots-from-Home**](https://github.com/SHIN09-git/AI-Photoshoots-from-Home) | 创意应用 | 基于 Next.js、Prisma 与 SQLite 的本地 AI 摄影棚，支持 Mock 与 OpenAI 图像生成。 | 持续更新 | 2026-12-21 |
| [**nut**](https://github.com/SHIN09-git/nut) | 游戏开发 | 固定步长模拟、生命周期与自动化测试的 Godot 4.7.1 养蚁观察游戏灰盒。 | 持续更新 | 2026-10-05 |
<!-- AUTO-SOFTWARE-TABLE:END -->

<!-- AUTO-UNCLASSIFIED:START -->
### 新发现待归类仓库（可补充 `STUDY.yml`）

- [**context-diet-report-pages**](https://github.com/SHIN09-git/context-diet-report-pages)（2026-12-26）：Context Diet · 研报查页评测集。9 份公开披露文件、36 道中文题、82 个作答字段。Offline scoring for answers and page citations. MITNC-1.1.
- [**tongxi-zh-reasoning**](https://github.com/SHIN09-git/tongxi-zh-reasoning)（2026-12-26）：同席 · 中文推理评测集。6 个原创虚构案件、60 道四选一题、证据标注与离线评分器。Chinese reasoning with case-local evidence. MITNC-1.1.
<!-- AUTO-UNCLASSIFIED:END -->

---

## 索引维护 / Catalog Automation

英文主页 [`README.md`](https://github.com/SHIN09-git/SHIN09-git/blob/main/README.md)、本中文页与机器可读索引 [`catalog.json`](https://github.com/SHIN09-git/SHIN09-git/blob/main/catalog.json) 由 Python 标准库脚本与 GitHub Actions 自动同步。新增仓库或专题子目录附带 `STUDY.yml` 即可自动收录并按领域归档：

- [归档规范与 `STUDY.yml` 字段说明](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/STUDY_SCHEMA.md) · [`templates/STUDY.yml`](https://github.com/SHIN09-git/SHIN09-git/blob/main/templates/STUDY.yml)
- [对外发布前检查清单](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/PROMOTION_CHECKLIST.md) · [AI 协作归档规则](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/AGENT_WORKFLOW_RULE.md)
- [全账号研究分支总索引](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/ALL_RESEARCH_BRANCHES.md) · [材料学 5 仓源分支地图](https://github.com/SHIN09-git/SHIN09-git/blob/main/docs/MATERIALS_BRANCH_MAP.md)
