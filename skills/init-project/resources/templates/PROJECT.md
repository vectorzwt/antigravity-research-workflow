# `<project-name>` 项目主控总纲（`PROJECT.md`）

> [!CAUTION]
> **唯一权威真相源（SSOT）**（更新：`YYYY-MM-DD`）
> - 本文件保持精简（建议 ≤ 100 行），仅承载当前快照、里程碑总表、冻结红线与子文档索引；详细论证与日志分别沉淀于 `docs/`。
> - **严禁沿用已过时历史文档**：`docs/archive/` 中的早期草稿仅作溯源参考，非当前口径。

---

## 1. 当前快照
- **当前阶段**：`Idea 调研 / 数据构建 / 实验验证 / 论文写作`
- **核心目标**：<一句话明确核心科学问题与预期产出>
- **当前主线**：<当前正在推进的唯一核心假设或关键实验>
- **当前阻塞 / 待决策**：
  1. <未决关键问题 1>
  2. <未决关键问题 2>

---

## 2. 里程碑总表（Milestone Log）

| 阶段 | 时间 | 核心产出与关键实测指标 | 状态 |
|---|---|---|---|
| **M1 · 立项与基线对齐** | `YYYY-MM-DD` | <数据集/评估协议/基线确认> | ⏳ 待启动 |
| **M2 · 核心方法与消融验证** | — | <主实验与严格统计检验结果> | ⏳ 待启动 |
| **M3 · 论文撰写与溯源终审** | — | <全表核验 `MISMATCH=0, UNTRACED=0`> | ⏳ 待启动 |

---

## 3. 文档导航（按需查阅）

| 路径 | 用途 |
|---|---|
| `docs/ideas.md` | 研究思路演化、创新点对比与已否决方向（附原因，防重复踩坑） |
| `docs/decisions.md` | 数据划分、模型超参、评估指标与口径变更记录（ADR） |
| `docs/experiments.md` | 仅记录可复现的里程碑实验账本（不记临时调试流水） |
| `docs/paper_map.md` | 论文核心 Claim / Table / Figure ↔ 实验 Run ID 与原始日志溯源表 |
| `references/` | 外部文献与推导线索库（只读线索，引用前须核对原文或实测代码） |

---

## 4. 冻结资产与校验指纹（如适用，严禁原地修改）

- `<path/to/frozen_split_or_benchmark>`：`sha256: <fingerprint>`
- **只读归档目录**：`<path/to/readonly_archive/>`

---

## 5. 远端计算环境映射（如适用；SSOT 仍在本地）

| 项 | 当前配置 |
|---|---|
| 远端服务器 / SSH 别名 | `<ssh-host-alias>`（例如 `ssh gpu-server`） |
| 远端代码 / 数据 / 日志路径 | `<remote/repo/path>` ; `<remote/data/path>` ; `<remote/runs/path>` |
| Python / Conda 环境 | `<env-name-or-python-path>` |
| 同步原则 | 重型权重与原始日志留远端；里程碑指标通过 `/log-remote-exp` 核验后回写本地 `docs/experiments.md` 并刷新本文件 |
