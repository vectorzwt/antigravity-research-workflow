# Antigravity Research Workflow

一套面向**长期科研项目全周期（Idea 讨论 → 本地/远端 GPU 实验 → 论文写作与返修）**的 [Google Antigravity](https://antigravity.google/) 插件与文档维护工作流。

同时兼容遵循开源 [Agent Skills](https://agentskills.io/) 规范与 `AGENTS.md` 的其他 AI 编程助手（如 Codex、Claude Code、Cursor 等）。

---

## 为什么需要这套工作流？

在真实的多月甚至跨年科研项目中，单纯靠对话协作极易遇到四个痛点：
1. **跨会话失忆与版本漂移**：根目录堆满 `v5/v6/v7` 方案与交接文档，新开对话 Agent 频频读错旧版本。
2. **上下文膨胀成流水账**：所有过程记录塞进单个 Markdown，既吃掉规则/上下文预算，又稀释关键决策。
3. **本地管理与远端 GPU 算力断层**：训练跑在远端服务器，写论文和整理图表在本地，结果溯源极易断裂。
4. **子文档更新了，主控 `PROJECT.md` 忘记同步**：规则只是软提醒，跨对话推进几轮后总控文档悄然过时。

本仓库通过 **“4 层解耦架构 + 4 个科研生命周期技能 + 2 个轻量级生命周期钩子”** 系统解决上述问题。

---

## 核心架构一览

```mermaid
flowchart LR
    G["全局插件层<br/>rules/AGENTS.md<br/>(科研诚信 + 文档总则)"] --> P["项目总控仪表盘<br/>PROJECT.md (≤100行)<br/>当前快照 / 里程碑 / 冻结指纹 / 远端映射"]
    P -. "@path 按需指针" .-> D["docs/ 四份核心台账<br/>ideas / decisions / experiments / paper_map"]
    R[".agents/rules/<br/>glob & manual 按需触发<br/>实验诚信 / 论文写作 / 投稿终审"] --> D
    S["4 个跨项目 Skills<br/>/init-project · /sync-project<br/>/log-remote-exp · /paper-trace"] --> P
    S --> D
    H["2 个生命周期钩子 (hooks.json)<br/>SessionStart 防漂移提醒 (~45ms)<br/>PreInvocation 压缩后高保真回读"] -. "保鲜 & 提醒" .-> P
```

---

## 仓库包含内容

| 模块 | 路径 | 作用说明 |
|---|---|---|
| **插件清单** | `plugin.json` | Antigravity 官方插件元数据，支持一键安装、启用与关闭 |
| **全局规则** | `rules/AGENTS.md` | 启用插件即生效的底层红线：**事实核查与科研诚信** + **长期科研项目文档维护规范（含主从硬联动）** |
| **开局建档技能** | `skills/init-project/SKILL.md` | `/init-project`：检查目录现状并按规范一键搭建 `AGENTS.md`、`PROJECT.md`、`docs/` 与 `.agents/rules/` |
| **阶段同步技能** | `skills/sync-project/SKILL.md` | `/sync-project`：阶段收口时提炼决策/否决方向/本地里程碑，先写 `docs/` 最后刷新 `PROJECT.md`，过滤流水账 |
| **远端实验登记** | `skills/log-remote-exp/SKILL.md` | `/log-remote-exp`：只读 SSH 查验远端 GPU 实测日志与配置，校验口径后回写本地 `experiments.md`、`paper_map.md` 与 `PROJECT.md` |
| **论文溯源审计** | `skills/paper-trace/SKILL.md` | `/paper-trace`：写论文/投稿/返修前，将正文数字、表、图反向核验至原始产物，输出 `VERIFIED / MISMATCH / UNTRACED` 报告 |
| **钩子配置** | `hooks.json` | 位于插件根目录（Antigravity 官方约定位置），使用跨平台相对路径注册下方两个钩子，零绝对路径依赖 |
| **压缩后回读钩子** | `hooks/rehydrate_after_compact.py` | `PreInvocation` 钩子：监测到上下文压缩（`CHECKPOINT`）后，自动从本地 `transcript` 与磁盘回读用户诉求时间线、压缩前原话、活跃技能/规则与近期修改文件（支持 `/fork` 血缘拼接与 44KB 安全分片），对抗有损摘要失忆 |
| **防漂移提醒钩子** | `hooks/check_project_doc_staleness.py` | `SessionStart` 纯标准库只读钩子（约 45ms）：仅监测 4 份核心台账（300s 同轮防抖、支持向上 4 层溯源与多文件夹 `AGENTS.md` 锚点追踪、Fail-Open 零副作用） |
| **通用项目模板** | `templates/` | 开箱即用的空白脚手架（含主/次目录 `AGENTS.md`、`PROJECT.md`、`docs/*.md`、`.agents/rules/*.md` 与跨目录继承 `rules.json`） |

---

## 快速开始

### 方式一：直接让 AI 帮你装好（最省事，推荐）

下载/克隆本仓库（或直接把 GitHub 链接发给 AI），然后把下面这段话直接复制发给 **Antigravity / Codex / Claude Code** 即可：

```text
请帮我把当前目录（或这个 GitHub 仓库：https://github.com/vectorzwt/antigravity-research-workflow）里的科研工作流插件安装到我的本机环境中，要求：
1. 先检查我当前使用的是 Antigravity 还是其他 AI 编程助手（如 Codex / Claude Code），以及本机 Python 3（python / python3 / py -3 或 Conda Python）是否可用。
2. 如果是 Antigravity：优先采用标准插件方式安装（例如 `agy plugin install <本仓库路径或URL>`，或将整个插件目录完整复制到 `~/.gemini/config/plugins/antigravity-research-workflow/`，切勿手动改写 `~/.gemini/config/config.json`）；同时检查 `~/.gemini/config/hooks.json` 是否已存在同名的 `post-compact-rehydrate` 或 `project-doc-staleness-check`，避免重复触发。若改用手动散装配置，仅增量合并规则、技能与钩子，严禁覆盖我原有的全局规则、SSH 记忆或其他钩子。
3. 如果是其他工具（Codex / Claude Code 等）：将 `rules/AGENTS.md` 增量追加到对应全局规则文件，并将 `skills/` 拷贝到对应全局技能目录（`skills/init-project` 已自带 `resources/templates/`，无需额外拷贝）。
4. 安装完成后，请在已安装插件目录下用系统原生 Shell（Windows 用 `cmd /c`，macOS/Linux 用 `sh -c`）直接实测 `hooks.json` 中登记的原始 `command`（畸形 JSON 输入须返回 `{}` 且退出码为 0）；若因本机 Python 未加入 PATH（如仅安装 Conda）导致默认命令失败，请仅在**我本机已安装的副本**中将 `hooks.json` 命令替换为实测可用的 Python 3 路径并复测通过。
5. 完成后给我返回 Antigravity 插件管理链接 `[antigravity-research-workflow](customization://antigravity-research-workflow)`，并简短说明如何用 `/init-project` 初始化我的第一个科研项目。
```

### 方式二：Antigravity CLI 一行命令安装

先确认本机 `PATH` 中有 **Python 3.8+**（供两个轻量钩子运行；若环境无 Python，钩子会自动 Fail-Open，不影响正常对话）。

```bash
# 从 GitHub 直接安装
agy plugin install https://github.com/vectorzwt/antigravity-research-workflow

# 或克隆到本地后安装
git clone https://github.com/vectorzwt/antigravity-research-workflow.git
agy plugin install ./antigravity-research-workflow
```

> **提示**：你也可以在 Antigravity App 左侧 **Customizations / Plugins** 中管理该插件的开关。如需在全局加入个人服务器 SSH 快捷记忆，请写在自己的 `~/.gemini/GEMINI.md` 中，不要提交到公共仓库。

### 方式三：手动复用（适用于 Codex / Claude Code / Cursor 等）

1. 将 `rules/AGENTS.md` 的内容追加到你的全局规则文件（如 `~/.gemini/GEMINI.md` 或 `~/.codex/AGENTS.md`）。
2. 将 `skills/` 下的 4 个技能目录拷贝到你的全局技能目录（Antigravity App & CLI 通用路径为 `~/.gemini/config/skills/`）。
3. 如需手动启用两个钩子，可将仓库根目录的 `hooks.json` 合并到 `~/.gemini/config/hooks.json`，并将 `hooks/` 下的两个 `.py` 脚本拷贝到 `~/.gemini/config/hooks/`（Antigravity 执行钩子时的工作目录固定为 `hooks.json` 所在目录，因此 `./hooks/...` 相对路径无需修改即可直接使用）。
4. 参考 `templates/` 初始化你的具体科研项目目录。

---

## 日常科研全周期用法

1. **新课题立项**：在 Antigravity 新建 Project 并打开首次对话，运行 `/init-project`，Agent 会检查现有目录并在征得同意后生成精简文档骨架。
2. **Idea 讨论阶段**：配合 `/grill-me` 压力测试假设、`/btw` 做旁路速查、**Fork in Current Folder** 分叉推演；方向收敛后运行 `/sync-project` 将确立假设与**已否决方向及原因**写入 `docs/ideas.md` 与 `PROJECT.md`。
3. **实验执行阶段**：
   - 编辑 `.py` / `configs/**` 时，`.agents/rules/experiment-integrity.md` 自动通过 `glob` 激活，守住防泄漏与口径一致红线；
   - 远端 GPU 跑完正式里程碑实验后，在本地对话运行 `/log-remote-exp`，由 Agent 只读 SSH 核查实测日志并回写本地 `docs/experiments.md`、`docs/paper_map.md` 与 `PROJECT.md`；
   - 阶段结束或准备切新对话前，运行 `/sync-project` 收口；若上一轮忘了刷新 `PROJECT.md`，下次新开会话 `SessionStart` 钩子会自动给出轻量提醒。
4. **论文写作与返修阶段**：
   - 编辑 `*.tex` / `paper/**` 时，`.agents/rules/paper-writing.md` 自动激活；
   - 写完结果章节或回复审稿人前，运行 `/paper-trace` 逐项核验正文数字、样本量与图表；
   - 投稿前在聊天框输入 `@rules:submission-audit` 手动挂载终审清查清单。

---

## 针对 Antigravity 官方机制的关键设计取舍

- **用 `.agents/rules/*.md` 触发器替代子目录 `AGENTS.md`**：Antigravity 只从工作区目录向上扫描至仓库根，不会自动加载子目录下的 `AGENTS.md`。本方案改用 `glob` / `manual` 模块化规则，并用 `.agents/rules.json` 支持多文件夹项目共享规则。
- **规则内用 `@path` 指针而非 `@[label](path)` 内联**：Antigravity 单条规则上限 24 KB、全局+常驻规则总预算 20,000 tokens；`@[label](path)` 会全文内联挤占预算，而 `@PROJECT.md` 仅生成规范路径指针，强制按需读取。
- **多文件夹项目坚持“单 `PROJECT.md` 锚点”**：例如“训练数据目录 + 独立评测目录”同属一个 Project 时，只在主目录保留唯一 `PROJECT.md`，次目录仅放精简专属 `AGENTS.md` 指向主控路径，避免双文档脑裂。
- **`SessionStart` 钩子只盯 4 份核心台账**：刻意忽略设计草稿、操作手册和 `docs/archive/`，配合 300 秒同轮防抖，避免把日常草稿编辑误报成主控过期。

---

## 致谢与灵感来源

本工作流关于 `AGENTS.md` 与 `PROJECT.md` 职责分离、按需读取、拒绝流水账以及将高频科研流程抽离为 Skill 的核心思想，深受知乎作者 **愛物理的无双麓叶** 以下两篇实践文章的启发，并在此基础上结合 [Google Antigravity 官方文档](https://antigravity.google/docs/) 的 Rules 触发器、Plugin 分发、Skills 与 Lifecycle Hooks 机制做了面向“Idea → 实验 → 论文”全周期的适配与扩展：

- [《AI 辅助科研：我怎样搭配 AGENTS.md 和 PROJECT.md 维护长期项目》](https://zhuanlan.zhihu.com/p/2084686740544144178)
- [《我用 ChatGPT 和 Gemini 辅助科研的核心技巧 (2026年12月)》](https://zhuanlan.zhihu.com/p/2112536219246649673)

---

## License

[MIT](./LICENSE)
