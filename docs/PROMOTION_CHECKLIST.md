# 成果对外宣传前 5 分钟检查清单

每次决定在社区、博客或同行交流中公开推广某项成果前，按以下 5 步快速核对：

1. **确认稳定入口在 `main`**
   - 宣传链接指向独立 L1 仓主页，或 L2 合集仓 `main` 下的固定子目录；
   - 不直接对外分发临时 `research/*` 分支或长 commit hash 链接。

2. **核对 `README.md` 首屏“30 秒看懂”四要素**
   - **一句加粗主结论**：先说清楚证明或证伪了什么，不卖关子；
   - **一张图或一张核心数值表**：一眼看到量级和对比；
   - **一条零门槛复现命令**：优先纯标准库快速核查入口；
   - **一句边界与署名说明**：明确模型假设、非同行评审状态，以及人类与 AI 的署名及实际协作分工。

3. **固定版本锚点（L1 独立仓）**
   - 确认已打 `v1.0.0`（或最新语义化版本）GitHub Release；
   - 若准备长期引用，同步核对 `CITATION.cff` 或 Zenodo DOI。

4. **补齐仓库元信息**
   - 仓库 `Description` 简明准确（无空白）；
   - 设置 3–6 个精准 GitHub `Topics`（如 `materials-science`、`reproducible-research`、`lean4` 等）。

5. **联动个人主页承接流量**
   - 在目标成果的 `STUDY.yml`（或本仓 `data/seed_catalog.json`）中将 `promoted` 设为 `true`；
   - 在本仓 Actions 手动触发一次 `Update Research Catalog`，让新宣传成果自动登上主页精选区；
   - 按需将目标仓库加入 GitHub 个人主页的 6 个 Pinned 置顶位。
