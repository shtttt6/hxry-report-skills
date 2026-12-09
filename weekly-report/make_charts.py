# 汇报数据图模板。复制到 汇报 YYYYMMDD/图/，把示例数据换成本期数据，改完重新运行即可覆盖同名图片。
# 下面每一段都是一种图的写法，数据全是示例；用不到的段落删掉，新加的图接着往后编号。
# 风格：微软雅黑；红色 #C8102E 只用于强调（我方结果/关键项），其余用灰；每根柱标数值；
#       有好坏方向的量在坐标轴标签里标「越高越好 / 越低越好」；图标题只描述画的是什么（结论写在正文）；干净整洁。
import sys, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# 图输出到本脚本所在文件夹；运行：python make_charts.py
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.family": "Microsoft YaHei",   # 系统没有微软雅黑时换成可用的中文字体
    "font.size": 15, "axes.unicode_minus": False,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 18, "axes.titleweight": "bold",
    "mathtext.fontset": "cm",
})
RED, GRAY, LIGHT, DARK, NOTE = "#C8102E", "#9AA0A6", "#D9DCE0", "#333333", "#666666"
PINK = "#FBE7EA"
W, H, DPI = 10, 5.6, 200


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=DPI)
    plt.close(fig)


def label_bars(ax, bars, fmt, dy=0.8, color=DARK, bold=False):
    for b in bars:
        v = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, v + dy, fmt.format(v), ha="center", va="bottom",
                color=color, fontsize=14, fontweight="bold" if bold else "normal")


# 1. 柱状图 + 预算线：几种方案的一个指标，我方红、其余灰；附加信息写进刻度标签
fig, ax = plt.subplots(figsize=(W, H))
names, vals = ["方案 A（采用）\n误差 0.43", "方案 B\n误差 0.44", "方案 C\n误差 0.44"], [0.5, 2.0, 16]
bars = ax.bar(names, vals, color=[RED, GRAY, GRAY], width=0.55)
ax.axhline(4, color=DARK, ls="--", lw=1.5)
ax.text(-0.3, 4.4, "预算 4 KB", ha="left", color=DARK, fontsize=13)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:g} KB", ha="center", fontsize=14,
            fontweight="bold" if b is bars[0] else "normal")
ax.set_ylabel("运行时内存（KB，越小越好）"); ax.set_ylim(0, 20)
ax.set_title("三种方案的运行时内存")
save(fig, "图1_示例_柱状图.png")

# 2. 分组柱状图：新旧对比 × 多个条件
conds = ["条件 1", "条件 2", "条件 3", "条件 4"]
old, new = [26, 27, 30, 27], [32, 33, 33, 30]
fig, ax = plt.subplots(figsize=(W, H))
x = range(len(conds)); w = 0.36
b1 = ax.bar([i - w / 2 for i in x], old, w, color=GRAY, label="原版本")
b2 = ax.bar([i + w / 2 for i in x], new, w, color=RED, label="新版本")
label_bars(ax, b1, "{:g}%"); label_bars(ax, b2, "{:g}%", bold=True)
ax.set_xticks(list(x)); ax.set_xticklabels(conds)
ax.set_ylabel("识别准确率（%，越高越好）"); ax.set_ylim(0, 45); ax.legend(frameon=False, loc="upper right")
ax.set_title("新旧版本各条件识别准确率")
save(fig, "图2_示例_分组柱状图.png")

# 3. 横向条形图 + 基准线：从 0 画起，不截断坐标轴
fig, ax = plt.subplots(figsize=(W, H))
names, vals = ["方法 1", "方法 2", "我方方法"], [0.42, 0.70, 0.78]
bars = ax.barh(names, vals, color=[GRAY, GRAY, RED], height=0.5)
ax.axvline(0.5, color=DARK, ls="--", lw=1.5)
ax.text(0.51, 2.55, "随机 0.5", fontsize=12, color=DARK)
for b, v in zip(bars, vals):
    ax.text(v + 0.015, b.get_y() + b.get_height() / 2, f"{v:.2f}", va="center", fontsize=15, fontweight="bold",
            color=RED if v == max(vals) else DARK)
ax.set_xlim(0, 1.0); ax.set_ylim(-0.7, 2.8); ax.set_xlabel("AUROC（越高越好，1.0 为完全正确）")
ax.set_title("三种方法的识别能力")
save(fig, "图3_示例_横向条形图.png")

# 4. 折线图：多方法 × 多条件；线型 + 点形都不同；我方红粗线垫底（zorder 低），灰线画在上面
conds = ["春", "夏", "秋", "冬"]
lines = [
    ("我方方法", [0.92, 0.90, 0.93, 0.91], dict(color=RED, lw=3.2, marker="o", ms=8, zorder=2)),
    ("对照 1", [0.85, 0.70, 0.84, 0.88], dict(color=GRAY, lw=1.8, ls="--", marker="s", ms=7, zorder=3)),
    ("对照 2", [0.80, 0.62, 0.78, 0.83], dict(color=DARK, lw=1.6, ls=":", marker="^", ms=7, zorder=3)),
]
fig, ax = plt.subplots(figsize=(W, H))
for name, ys, kw in lines:
    ax.plot(conds, ys, label=name, **kw)
ax.grid(axis="y", color=LIGHT, lw=0.8); ax.set_axisbelow(True)
ax.set_ylim(0, 1.0); ax.set_ylabel("F1（越高越好，1.0 为完全正确）")
ax.legend(frameon=False, loc="lower right")
ax.set_title("各季节识别准确度（仿真）")
save(fig, "图4_示例_折线图.png")

# 5. 环形图：来源占比（没有好坏方向，不标方向）
fig, ax = plt.subplots(figsize=(W, H))
parts, labels = [66, 29, 5], ["来源 A 66%", "来源 B 29%", "A + B 5%"]
ax.pie(parts, labels=labels, colors=[RED, "#E8707F", LIGHT], startangle=90, counterclock=False,
       wedgeprops=dict(width=0.42, edgecolor="white"), textprops=dict(fontsize=14))
ax.text(0, 0, "每月\n15.7 次", ha="center", va="center", fontsize=18, fontweight="bold")
ax.set_title("触发来源占比")
save(fig, "图5_示例_环形图.png")


# 6. 架构图：只走水平、竖直连线；重点模块浅红红边，其余浅灰
def box(ax, x, y, w, h, text, fc="#F1F2F4", ec="#B9BEC4", lw=1.2, fs=14, bold=False, ls="-", color=DARK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                                fc=fc, ec=ec, lw=lw, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
                fontweight="bold" if bold else "normal", color=color)


def arrow(ax, x1, y1, x2, y2, both=False, color=DARK):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="<|-|>" if both else "-|>", color=color, lw=1.6,
                                shrinkA=0, shrinkB=0, mutation_scale=14))


fig, ax = plt.subplots(figsize=(W, H))
ax.set_xlim(0, 100); ax.set_ylim(0, 56); ax.axis("off")
box(ax, 29, 45, 48, 8, "主进程：窗口 · 安全 · 崩溃自动重启", fs=13)
ax.plot([53, 53], [45, 41], color=DARK, lw=1.4, ls="--")
ax.text(54, 43, "监护", fontsize=12, color=NOTE, va="center")
box(ax, 34, 4, 38, 37, "", fc=PINK, ec=RED, lw=1.8)            # 重点模块
ax.text(53, 37.5, "核心服务", ha="center", va="center", fontsize=15, fontweight="bold", color=RED)
for (x, y, t) in [(36.5, 25, "数据接入"), (54.5, 25, "业务规则"), (36.5, 15, "智能助手"), (54.5, 15, "模拟器")]:
    box(ax, x, y, 15, 7.5, t, fc="white", ec="#E8A0AA", fs=13)
box(ax, 36.5, 6.5, 33, 6, "本地数据库", fc="white", ec="#E8A0AA", fs=13)
box(ax, 2, 19, 11, 8, "设备", fs=14)
box(ax, 17, 19, 12, 8, "网关", fs=14)
arrow(ax, 13, 23, 17, 23)
arrow(ax, 29, 23, 34, 23)
ax.text(31.5, 24.2, "串口", ha="center", va="bottom", fontsize=12, color=NOTE)
box(ax, 80, 17, 18, 12, "界面\n页面 · 图表", fs=13)
arrow(ax, 72, 23, 80, 23, both=True)
ax.text(76, 24.2, "接口", ha="center", va="bottom", fontsize=12, color=NOTE)
ax.set_title("系统架构（示意）")
save(fig, "图6_示例_架构图.png")

print("done")
