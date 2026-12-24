# AI 协作工作流接入规则（可复制到 Agent / Codex 指令中）

如果你在后续研究中频繁使用 AI Agent（Codex、Antigravity 等）协助推导、写复现代码与整理仓库，可将下方规则加入你的个人项目指令或 Skill 中，确保新成果自动符合归档规范且不破坏已冻结证据：

```markdown
## SHIN09-git 科研成果归档规则
1. **绝不修改已冻结目录**：不要移动、重命名或改写已有 `SHA256SUMS` / `MANIFEST` 覆盖的冻结研究文件；也不要向已封版的 L1 专题仓库继续堆叠跨学科 `research/*` 分支。
2. **落位分级**：
   - 完整论文级、拟独立宣传的成果 → 放入独立仓库（L1）并准备 `v1.0.0` Release；
   - 同类高频小专题/反例/审计 → 放入对应大类合集仓（L2-hub）`main` 分支下的独立子目录（如 `studies/<slug>/`），定稿后合并至 `main` 而非长期滞留未合并分支；
   - 探索中草稿 → 留在 `wip/*` 分支，标注未定稿。
3. **自动生成 `STUDY.yml`**：每次成果收尾前，按 `SHIN09-git/SHIN09-git/templates/STUDY.yml` 模板生成 15 行 `STUDY.yml`，并用 `validate_study.py` 自检字段合法性。`domain` 与 `subfield` 不限定学科，新方向可直接启用新的英文小写标签；可按实际贡献在 `authors` 中记录人类与 AI 共同署名。
4. **首屏可读性**：每个公开成果的 `README.md` 前 15 行必须包含：一句话加粗主结论、核心表或图、最短复现命令、以及适用边界与署名/协作分工说明。
5. **收尾提醒**：成果推送到 `main` 后，提醒触发 `SHIN09-git/SHIN09-git` 的 `Update Research Catalog` 工作流刷新主页总目录。
```
