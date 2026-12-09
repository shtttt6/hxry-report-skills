# hxry-report-skills

两个从 Git 提交整理中文日报和周报的 Agent Skill。提供汇报周期，Agent 会根据你自己的提交梳理工作；日报输出简短表格，周报输出可直接用来制作幻灯片的逐页文稿。

| Skill | 输入 | 输出 |
| --- | --- | --- |
| [日报 `daily-report`](daily-report/SKILL.md) | 上次和本次汇报日期，可附已有日报的 Markdown 路径 | 每个工作日一行的 `日期｜工作内容` 表格。指定文件时，补空行或追加，保留已填写内容。你确认表格后，可填写到团队共享文档（只填你本人本期的格子，不动别人的内容）。 |
| [周报 `weekly-report`](weekly-report/SKILL.md) | 本次汇报日期、上次汇报范围、输出目录 | 按页编排的 `PPT内容.md`，以及根据可用数据和界面生成的配图。 |

## 环境要求

- 一个 Git 仓库，且你的提交使用自己的 `user.name` / `user.email`（Skill 用它筛出你自己的工作）。
- 周报配图：Python 3 和 Matplotlib。模板默认用微软雅黑，macOS / Linux 上请把脚本里的字体换成本机已有的中文字体。
- 周报界面截图（可选）：目标项目能在本机运行，Agent 有可用的浏览器或截图工具（如 Playwright）。

## 安装

把需要的整个 Skill 目录复制到**你要写汇报的项目**下。保留目录结构，尤其是周报目录里的绘图脚本。

| Agent | 项目内安装目录 | 调用方式 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/` | `$daily-report` 或 `$weekly-report` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `/daily-report` 或 `/weekly-report` |

例如，给 Codex 安装日报后，文件路径应为 `.agents/skills/daily-report/SKILL.md`。Claude Code 也可以装到个人目录 `~/.claude/skills/`，所有项目都能用。

在目标项目根目录下，用命令安装到 Claude Code（Codex 把 `.claude/skills` 换成 `.agents/skills`）：

```sh
git clone https://github.com/shtttt6/hxry-report-skills.git /tmp/hxry-report-skills
mkdir -p .claude/skills
cp -r /tmp/hxry-report-skills/daily-report /tmp/hxry-report-skills/weekly-report .claude/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/shtttt6/hxry-report-skills.git $env:TEMP\hxry-report-skills
New-Item -ItemType Directory -Force .claude\skills | Out-Null
Copy-Item -Recurse $env:TEMP\hxry-report-skills\daily-report, $env:TEMP\hxry-report-skills\weekly-report .claude\skills\
```

更新时重新拉取并覆盖这两个目录即可。在目标项目中打开 Agent，即可按上表调用。其他支持 [Agent Skills](https://agentskills.io/specification) 的工具可按各自的目录约定安装。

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
