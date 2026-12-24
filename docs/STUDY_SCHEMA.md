# `STUDY.yml` 规范与成果三层归档制度

本文档定义 `SHIN09-git` 名下持续产出的科研成果如何落位、打标并被个人主页自动收录，目标是兼顾**高频持续产出**与**随时对外宣传**，避免“分支黑洞”和“手工目录过时”。

## 一、三层漏斗归档制度（L1 / L2 / L3）

| 层级 | 定位 | 存放位置 | 适用条件 | 对外宣传 |
| :--- | :--- | :--- | :--- | :--- |
| **L1 独立旗舰仓** | 完整论文/重磅审计/主打作品 | 独立公开仓库的 `main` + 正式 `v1.0.0` Release | 有独立完整故事线、图表与一键复现包，准备对外宣传、引用或申请 DOI | **推荐直接宣传** |
| **L2 专题合集仓** | 高频产出的同类中小专题研究 | 合集仓 `main` 下的独立子目录（如 `studies/<slug>/`），根仓标 `level: L2-hub` | 1–3 天完成的定理、反例、局部审计；避免悬在几十条未合并分支上 | 可分享稳定目录链接；扩写后随时“毕业”为 L1 |
| **L3 临时研发分支** | 草稿、探索性计算、未完成核验 | `wip/*` 或 `research/*` 分支 | 仍在迭代、尚未定稿或未复验的中间产物 | **不直接对外宣传** |

> **冻结保护红线**：已封版且带有 `SHA256SUMS` / `MANIFEST` 的 L1 仓库，完成后不再向其追加跨学科新分支或移动已冻结文件，保证历史复现与校验和永远有效。

## 二、`STUDY.yml` 字段定义

在每个 L1 独立仓根目录，或 L2 合集仓每个专题子目录放置 `STUDY.yml`（也兼容等价的 `STUDY.json`）。解析器使用纯 Python 标准库，遵循简单平坦键值格式（支持 `#` 注释、字符串、布尔值 `true`/`false` 和行内数组 `[a, b]`）。

| 字段 | 必填 | 类型 / 允许值 | 说明 |
| :--- | :---: | :--- | :--- |
| `id` | 是 | 字符串（`[a-z0-9-]+`） | 全账号唯一短标识 |
| `title_zh` | 是 | 字符串 | 中文核心标题 |
| `title_en` | 否 | 字符串 | 英文标题 |
| `domain` | 是 | `materials-science` / `math-physics` / `software` | 主板块分类，决定主页分区 |
| `subfield` | 是 | 见下表 | 子学科标签 |
| `level` | 是 | `L1` / `L2` / `L2-hub` | 对应三层漏斗层级 |
| `status` | 是 | `frozen` / `active` / `archived` | `frozen` 表示已封版冻结 |
| `date` | 是 | `YYYY-MM-DD` | 成果提交或首版发布日期（UTC） |
| `verification` | 否 | 字符串列表 | 可选：`lean4`、`interval-certificate`、`python-exact`、`empirical-audit`、`simulation` |
| `promoted` | 否 | 布尔值（默认 `false`） | 设为 `true` 时自动高亮进入主页精选/宣传区 |
| `entry` | 否 | 相对路径（默认 `README.md`） | 读者主阅读入口 |
| `summary_zh` | 是 | 字符串 | 一句话结论与边界说明 |
| `studies_dirs` | 仅 `L2-hub` | 字符串列表（默认 `[studies]`） | 告诉自动抓取脚本扫描哪些目录下的子研究 `STUDY.yml` |

### 推荐 `subfield` 枚举

- **材料学 (`materials-science`)**：
  - `micro-transport`（微结构—宏观输运极限与均质化）
  - `crystallography`（晶体相图、势能面、滑移力学与声子）
  - `materials-informatics`（材料数据库与 ML 基准审计）
  - `electrochemistry`（电催化、PEM 电解、电池与阻抗反演）
  - `porous-stokes-knudsen`（多孔介质、Stokes 渗透率、TPMS 与 Knudsen 扩散）
  - `mechanics-metamaterials`（力学超材料、断裂、压痕与粘弹性）
  - `thermal-defects`（热输运、声子、扩散、晶界与界面反演）
- **数学与理论物理 (`math-physics`)**：
  - `condensed-matter`、`statistical-physics`、`number-theory`、`probability`、`relativity-gravity`、`algorithms`
- **软件与 AI 工具 (`software`)**：
  - `ai-runtime`、`writing-tools`、`games`、`media-apps`

## 三、本地校验与目录重建

```bash
python3 scripts/validate_study.py templates/STUDY.yml
python3 scripts/build_catalog.py --offline
python3 scripts/build_catalog.py --live   # 需配置 GITHUB_TOKEN 或已登录 gh CLI
```
