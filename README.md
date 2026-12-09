# hxry-report-skills

两个从 Git 提交整理中文日报和周报的 Agent Skill。提供汇报周期，Agent 会根据你自己的提交梳理工作；日报输出简短表格，周报输出可直接用来制作幻灯片的逐页文稿。

| Skill | 输入 | 输出 |
| --- | --- | --- |
| [日报 `daily-report`](daily-report/SKILL.md) | 上次和本次汇报日期，可附已有日报的 Markdown 路径 | 每个工作日一行的 `日期｜工作内容` 表格。指定文件时，补空行或追加，保留已填写内容。你确认表格后，可填写到团队共享文档（只填你本人本期的格子，不动别人的内容）。 |
| [周报 `weekly-report`](weekly-report/SKILL.md) | 本次汇报日期、上次汇报范围、输出目录 | 按页编排的 `PPT内容.md`，以及根据可用数据和界面生成的配图。 |

## 环境要求

- 一个 Git 仓库，且你的提交使用自己的 `user.name` / `user.email`（Skill 用它筛出你自己的工作）。
- 周报配图：Python 3 和 Matplotlib。模板默认用微软雅黑，macOS / Linux 上请把脚本里的字体换成本机已有的中文字体（如 macOS 可用 `PingFang SC`，Linux 可用 `Noto Sans CJK SC`）。
- 周报界面截图（可选）：目标项目能在本机运行，Agent 有可用的浏览器或截图工具（如 Playwright）。

## 安装与配置

把 `daily-report` 和 `weekly-report` 整个目录放到对应 Agent 的官方技能目录即可，保留目录结构（尤其是周报目录里的 `make_charts.py`）。汇报属于通用工作流，优先推荐装到**全局目录**（所有项目生效）；如只需在单个仓库生效，放到**项目内目录**即可。

| Agent | 全局目录（所有项目可用） | 项目内目录 | 调用方式 |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/daily-report`、`/weekly-report` 或直接对话触发 |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/` | `.agents/skills/` | `$daily-report`、`$weekly-report` 或直接对话触发 |
| ZCode | `~/.zcode/skills/`（也兼容 `~/.agents/skills/`） | `.zcode/skills/`（也兼容 `.agents/skills/`） | `/daily-report`、`/weekly-report` 或直接对话触发 |
| [DeepSeek Harness (`dsh`)](https://github.com/deepseek-ai/deepseek-harness) | `~/.dsh/skills/`（也兼容 `~/.agents/skills/`） | `.dsh/skills/`（也兼容 `.agents/skills/`） | `/daily-report`、`/weekly-report` 或直接对话触发 |
| [Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills/` | `.agents/skills/` | `/daily-report`、`/weekly-report` 或直接对话触发 |

> 说明：同时使用多个工具时，**项目内**放到 `.agents/skills/` 可被 Codex、ZCode、DeepSeek Harness、Antigravity 共用；**全局**放到 `~/.agents/skills/` 可被 Codex、ZCode、DeepSeek Harness 共用。Claude Code 需放在 `~/.claude/skills/` 或 `.claude/skills/`；Antigravity 全局目录为 `~/.gemini/config/skills/`（旧版 IDE 兼容 `~/.gemini/antigravity/skills/`）。其他支持 [Agent Skills](https://agentskills.io/specification) 的工具可按各自目录约定放置。

### 复制安装与更新

将下面命令里的目标目录替换为上表中你使用的 Agent 目录（示例以全局安装到 Claude Code 为例），同时适用于首次安装和后续更新：

macOS / Linux：

```sh
TARGET="$HOME/.claude/skills"
rm -rf /tmp/hxry-report-skills
git clone --depth 1 https://github.com/shtttt6/hxry-report-skills.git /tmp/hxry-report-skills
mkdir -p "$TARGET"
rm -rf "$TARGET/daily-report" "$TARGET/weekly-report"
cp -r /tmp/hxry-report-skills/daily-report /tmp/hxry-report-skills/weekly-report "$TARGET/"
```

Windows PowerShell：

```powershell
$target = "$HOME\.claude\skills"
$tmp = "$env:TEMP\hxry-report-skills"
if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
git clone --depth 1 https://github.com/shtttt6/hxry-report-skills.git $tmp
New-Item -ItemType Directory -Force $target | Out-Null
Remove-Item -Recurse -Force "$target\daily-report", "$target\weekly-report" -ErrorAction SilentlyContinue
Copy-Item -Recurse -Force "$tmp\daily-report", "$tmp\weekly-report" $target
```

安装后路径应为 `<技能目录>/daily-report/SKILL.md` 和 `<技能目录>/weekly-report/SKILL.md`。在目标项目中打开 Agent，即可按上表调用。

### 各工具生效与核对

- **Claude Code / Codex**：放入目录后开启新会话即可识别。
- **ZCode**：在客户端「设置 → 技能（Skills）」中可查看、启停或从其他工具导入；CLI 可用 `zcode skills list --cwd <项目路径> --json` 核对，新增后在设置页刷新或重启会话。
- **DeepSeek Harness (`dsh`)**：默认监听技能目录，放入即生效；也可通过 `customSkillDirs` 配置额外技能目录。
- **Antigravity**：App / IDE 可在 Customizations 面板查看；CLI 新增后运行 `/skills reload` 或开启新会话生效。

### 共享文档配置提示（日报可选）

`daily-report` 默认只生成 Markdown 表格（或写入本地 `.md`）。如果需要让 Agent 在你确认后自动填写到团队共享文档（如飞书、腾讯文档、在线表格），需提前为当前 Agent 配置好对应的文档访问工具（MCP 或浏览器），并在对话中告知共享文档地址和填写位置。

## 使用示例

**写日报**

> 用 `daily-report` 整理日报。上次汇报是 2026-04-10，这次是 2026-04-17。把结果补到 `docs/日报.md`，保留已填写的行。

日报在汇报周期内按先后顺序分配工作项，适合整理成逐日简报。需要记录实际发生日期时，在请求里明确要求按日期归属。

**写周报**

> 用 `weekly-report` 根据当前分支整理 2026-04-17 的周报。上期已讲到 2026-04-10，本期输出到 `docs/reports/`。把关键改进和有依据的结果写进 `PPT内容.md`。

首次使用时，提供上一次已经讲过的范围、这一次的截止日期，以及需要写入的文件或目录。两份 Skill 对 Git 和 GitHub 只读，生成的文稿保存在你指定的位置；日报只有在你确认后才会写进共享文档。

## 配图

周报附带 [Matplotlib 绘图模板](weekly-report/make_charts.py)。安装 Python 和 Matplotlib 后，可在本目录运行下面的命令，将示例图输出到 `chart-preview/`。

```sh
python -m pip install matplotlib
python weekly-report/make_charts.py chart-preview
```

脚本带有示例值，制作正式汇报时请替换成能核实的数据。界面截图需要目标项目能运行，以及 Agent 有可用的截图工具。

## 许可证

[MIT](LICENSE)
