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
| `domain` | 是 | 任意小写标签（`[a-z0-9-]+`） | 主板块分类（**不限定学科**）。内置 `materials-science`、`math-physics`、`software`；填写任意新标签（如 `biology`、`chemistry`、`economics`）时主页会自动生成对应新分区 |
| `subfield` | 是 | 字符串 | 细分方向标签，可按研究内容自由填写 |
| `level` | 是 | `L1` / `L2` / `L2-hub` | 对应三层漏斗层级 |
| `status` | 是 | `frozen` / `active` / `archived` | `frozen` 表示已封版冻结 |
| `date` | 是 | `YYYY-MM-DD` | 成果提交或首版发布日期（UTC） |
| `authors` | 否 | 字符串列表 | 可选，按实际贡献记录署名（**支持人类与 AI 共同署名**） |
| `verification` | 否 | 字符串列表 | 可选：`lean4`、`interval-certificate`、`integer-certificate`、`python-exact`、`empirical-audit`、`simulation` |
| `promoted` | 否 | 布尔值（默认 `false`） | 设为 `true` 时自动高亮进入主页精选/宣传区 |
| `entry` | 否 | 相对路径（默认 `README.md`） | 读者主阅读入口（建议优先指向英文入口） |
| `entry_en` / `entry_zh` | 否 | 相对路径 | 可选双语阅读入口（如仓库默认 `README.md` 为中文时可设 `entry_en: README.en.md`，英文主仓可设 `entry_zh: README.zh.md`） |
| `summary_en` | 否（推荐） | 字符串 | 英文一句话核心结论与适用边界（缺省时自动回退至 `summary_zh`） |
| `summary_zh` | 是 | 字符串 | 中文一句话结论与边界说明 |
| `studies_dirs` | 仅 `L2-hub` | 字符串列表（默认 `[studies]`） | 告诉自动抓取脚本扫描哪些目录下的子研究 `STUDY.yml` |

### 常见 `subfield` 参考（可自由扩展）

- **材料学 (`materials-science`)**：`micro-transport`、`crystallography`、`materials-informatics`、`electrochemistry`、`porous-stokes-knudsen`、`mechanics-metamaterials`、`thermal-defects`
- **数学与理论物理 (`math-physics`)**：`condensed-matter`、`statistical-physics`、`number-theory`、`probability`、`relativity-gravity`、`algorithms`
- **软件与 AI 工具 (`software`)**：`ai-runtime`、`writing-tools`、`games`、`media-apps`
- **其他任意新领域**：直接使用清晰的英文小写短横线标签即可（如 `domain: biology`、`subfield: systems-biology`）

## 三、本地校验与双语目录重建

`scripts/build_catalog.py` 会基于同一份元数据同步生成英文主页 [`README.md`](../README.md) 与完整中文主页 [`README.zh.md`](../README.zh.md)（若某项仅提供单语摘要或标题，另一语言自动优雅回退）。

```bash
python3 scripts/validate_study.py templates/STUDY.yml data/seed_catalog.json
python3 scripts/build_catalog.py --offline                     # 复用 data/live_repos_snapshot.json 与在线模式保持完全一致
python3 scripts/build_catalog.py --offline --output-dir preview # 写入预览目录，不改动正式首页
python3 scripts/build_catalog.py --live                        # 需配置 GITHUB_TOKEN 或已登录 gh CLI，并同步刷新快照
```

> 若本地缺少 `data/live_repos_snapshot.json`，`--offline` 会自动输出到 `preview/` 而不是覆盖正式 `README.md` 与 `README.zh.md`，避免漏掉在线发现的新仓库与 L2 专题库。
