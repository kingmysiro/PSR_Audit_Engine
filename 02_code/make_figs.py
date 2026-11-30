# -*- coding: utf-8 -*-
"""生成 PSR 稿件的六张图（中文标注，Noto Sans CJK）。数值全部取自正文表 2/3/5 与各演示段落。"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib import font_manager as fm
import os

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
if not os.path.exists(FONT):
    cand = [f for f in fm.findSystemFonts() if "NotoSansCJK" in f or "NotoSerifCJK" in f]
    FONT = cand[0] if cand else None
prop = fm.FontProperties(fname=FONT) if FONT else fm.FontProperties()
matplotlib.rcParams["axes.unicode_minus"] = False
OUT = "figs"
DPI = 300

def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)

# ---------------- 图 1：流程 ----------------
def fig1():
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    ax.set_xlim(0, 100); ax.set_ylim(-8, 100); ax.axis("off")
    boxes = [
        (50, 90, "理论的量级承诺\n（教科书／原始文献，事前固定）"),
        (50, 72, "写成计算模型，推出可计算的预测"),
        (28, 53, "演示域：作者选定的参数\n→ 演示值 D"),
        (72, 53, "经验锚：独立于模型的\n已发表效应量 → 区间 A"),
        (50, 34, "经验域：在 A 内重算同一条预测\n→ 经验区间 E、中值 M"),
        (50, 16, "两条判据\n方向：E 与零可判？  量级：M/D 落在判决带内？"),
    ]
    for x, y, t in boxes:
        ax.add_patch(FancyBboxPatch((x-19, y-6.5), 38, 13, boxstyle="round,pad=0.6",
                                    fc="#f2f2f2", ec="#333", lw=1.0))
        ax.text(x, y, t, ha="center", va="center", fontproperties=prop, fontsize=9.2)
    ax.add_patch(FancyArrowPatch((50, 83), (50, 79), arrowstyle="-|>", mutation_scale=14, color="#333"))
    ax.add_patch(FancyArrowPatch((50, 65.5), (30, 60), arrowstyle="-|>", mutation_scale=14, color="#333"))
    ax.add_patch(FancyArrowPatch((50, 65.5), (70, 60), arrowstyle="-|>", mutation_scale=14, color="#333"))
    ax.add_patch(FancyArrowPatch((28, 46.5), (46, 41), arrowstyle="-|>", mutation_scale=14, color="#333"))
    ax.add_patch(FancyArrowPatch((72, 46.5), (54, 41), arrowstyle="-|>", mutation_scale=14, color="#333"))
    ax.add_patch(FancyArrowPatch((50, 27.5), (50, 23), arrowstyle="-|>", mutation_scale=14, color="#333"))
    ax.text(50, -3.5, "输出：PSR_dir＝方向存活条数／总条数　　PSR_mag＝量级存活条数／总条数\n"
                     "旁注：三条纪律（锚独立、参数先定、阈值先定）破坏任一条，数字即失去意义",
            ha="center", va="center", fontproperties=prop, fontsize=8.4, color="#444")
    fig.tight_layout(); fig.savefig(f"{OUT}/fig1.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)

# ---------------- 图 2：执行意图 ----------------
def fig2():
    rows = [
        ("Q1  效应量 d", 0.450, 0.273, 0.448, "方向存活　量级存活（0.80）"),
        ("Q2  双成分 min(b_a, b_u)", 1.100, 0.111, 1.091, "方向存活　量级存活（0.55）"),
        ("Q3  意图协同 b_ai", 0.550, -0.494, 0.976, "跨零 → 方向与量级均不可判"),
    ]
    fig, axes = plt.subplots(3, 1, figsize=(7.0, 4.5))
    for ax, (name, demo, lo, hi, lab) in zip(axes, rows):
        style(ax)
        ax.axvline(0, color="#999", lw=1, ls="--")
        ax.plot([lo, hi], [0, 0], color="#1a1a1a", lw=5, solid_capstyle="butt")
        ax.plot(demo, 0, marker="D", ms=9, color="#c0392b", zorder=5)
        ax.set_yticks([]); ax.set_ylim(-0.45, 0.45)
        ax.set_title(f"{name}：演示 {demo:.3f}，经验区间 [{lo:.3f}, {hi:.3f}]，{lab}",
                     fontproperties=prop, fontsize=9.5, loc="left")
        ax.annotate("演示值", (demo, 0), xytext=(0, 14), textcoords="offset points",
                    ha="center", fontproperties=prop, fontsize=8, color="#c0392b")
        ax.annotate("经验 95% 区间", ((lo+hi)/2, 0), xytext=(0, -22), textcoords="offset points",
                    ha="center", fontproperties=prop, fontsize=8, color="#1a1a1a")
    fig.tight_layout(); fig.savefig(f"{OUT}/fig2.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)

# ---------------- 图 3：CPT 比值面板 ----------------
def fig3():
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    style(ax)
    ax.set_xscale("log")
    items = [
        ("Q1 公平赌局净价值", -19.06/-32.46, -14.3/-32.46, -9.48/-32.46, "存活"),
        ("Q2 小概率高估", 0.059/0.082, 0.064/0.082, 0.069/0.082, "存活"),
        ("Q3 大概率低估", 0.145/0.207, 0.157/0.207, 0.169/0.207, "存活"),
        ("Q4 权重不对称", -0.058/-0.080, np.nan, 0.008/-0.080, "不可判"),
    ]
    ax.axvspan(1/3, 3, color="#dff0d8", alpha=0.7, lw=0)
    ax.axvline(1.0, color="#999", lw=1, ls="--")
    for i, (name, lo, mid, hi, verd) in enumerate(items):
        y = 3 - i
        if verd == "不可判":
            ax.plot([lo, hi], [y, y], color="#c0392b", lw=5, solid_capstyle="butt")
            ax.text(0.135, y + 0.14, "区间跨 1、上限转正 → 不可判", fontproperties=prop, fontsize=8.0,
                    color="#c0392b", va="bottom")
        else:
            ax.plot([lo, hi], [y, y], color="#1a1a1a", lw=5, solid_capstyle="butt")
            ax.plot(mid, y, marker="o", ms=7, color="#c0392b", zorder=5)
            ax.text(mid, y + 0.09, f"{mid:.2f}", ha="center", va="bottom", fontproperties=prop, fontsize=8.4, color="#c0392b")
        ax.text(0.135, y + 0.34, name, va="bottom", fontproperties=prop, fontsize=9)
    ax.set_yticks([]); ax.set_ylim(-0.5, 3.75); ax.set_xlim(0.12, 6)
    ticks = [0.2, 1/3, 0.5, 1.0, 2.0, 3.0]
    ax.set_xticks(ticks)
    ax.set_xticklabels(["0.2", "1/3", "0.5", "1", "2", "3"], fontproperties=prop, fontsize=9)
    ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlabel("经验中值／演示值（对数轴）；绿色带＝量级存活带 [1/3, 3]", fontproperties=prop, fontsize=9)
    fig.tight_layout(); fig.savefig(f"{OUT}/fig3.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)

# ---------------- 图 4：权重函数 ----------------
def w_of(p, g):
    return p**g / (p**g + (1-p)**g) ** (1/g)

def gamma_for(x, target):
    grid = np.linspace(0.05, 3.0, 20000)
    vals = np.array([1 - w_of(x, g) for g in grid])
    return grid[np.argmin(np.abs(vals - target))]

def fig4():
    p = np.linspace(0.001, 0.999, 500)
    g_demo = gamma_for(0.95, 0.207)
    g_hi = gamma_for(0.95, 0.169)   # 低估量更大 → w 更大 → γ 更小
    g_lo = gamma_for(0.95, 0.145)
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    style(ax)
    ax.plot([0, 1], [0, 1], color="#999", ls="--", lw=1, label="理性（w(p)=p）")
    ax.plot(p, w_of(p, g_demo), color="#c0392b", lw=2.4,
            label=f"演示锚 γ＝{g_demo:.2f}（1−w(0.95)＝0.207）")
    ax.plot(p, w_of(p, g_lo), color="#2980b9", lw=1.4, ls="-",
            label=f"经验锚一端 γ＝{g_lo:.2f}（1−w(0.95)＝0.145）")
    ax.plot(p, w_of(p, g_hi), color="#27ae60", lw=1.4, ls="-",
            label=f"经验锚另一端 γ＝{g_hi:.2f}（1−w(0.95)＝0.169）")
    ax.fill_between(p, w_of(p, g_lo), w_of(p, g_hi), color="#95a5a6", alpha=0.18, lw=0)
    ax.axvline(0.95, color="#bbb", lw=0.8)
    ax.text(0.95, 0.03, " p＝0.95", fontproperties=prop, fontsize=8, rotation=90, color="#666")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.set_xlabel("客观概率 p", fontproperties=prop, fontsize=10)
    ax.set_ylabel("决策权重 w(p)", fontproperties=prop, fontsize=10)
    ax.legend(prop=prop, fontsize=8, loc="upper left", frameon=False)
    fig.tight_layout(); fig.savefig(f"{OUT}/fig4.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    return g_demo, g_lo, g_hi

# ---------------- 图 5：自我损耗 ----------------
def fig5():
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    style(ax)
    ax.axvline(0.30, color="#c0392b", lw=1.6)
    ax.text(0.305, 3.55, "承诺门槛 d＞0.30", fontproperties=prop, fontsize=9, color="#c0392b", va="top")
    ax.axvline(0, color="#999", lw=1, ls="--")
    rows = [
        ("Q1 原始元分析（自证对照）", 0.62, 0.57, 0.67, "存活", "#1a1a1a"),
        ("Q2 偏倚校正元分析", 0.62, -0.07, 0.10, "推翻（上限 0.10）", "#c0392b"),
        ("Q3 预注册多实验室复制", 0.62, -0.07, 0.15, "推翻（上限 0.15）", "#c0392b"),
        ("Q4 多中心预注册复制", 0.62, -0.05, 0.10, "推翻（上限 0.10）", "#c0392b"),
    ]
    for i, (name, demo, lo, hi, verd, c) in enumerate(rows):
        y = 3 - i
        ax.plot([lo, hi], [y, y], color=c, lw=5, solid_capstyle="butt")
        ax.plot(demo, y, marker="D", ms=8, color="#7f8c8d", zorder=5)
        ax.text(0.72, y, verd, va="center", fontproperties=prop, fontsize=8.6, color=c)
        ax.text(-0.13, y, name, va="center", ha="right", fontproperties=prop, fontsize=9)
    ax.set_yticks([]); ax.set_ylim(-0.55, 3.6); ax.set_xlim(-0.42, 0.95)
    ax.set_xlabel("标准化效应量 d（灰菱形＝教科书承诺 d＝0.62；粗线＝各硬锚 95% 区间）",
                  fontproperties=prop, fontsize=9)
    fig.tight_layout(); fig.savefig(f"{OUT}/fig5.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)

# ---------------- 图 6：锚替换 ----------------
def fig6():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [1.35, 1]})
    style(a1)
    a1.axhspan(1/3, 3, color="#dff0d8", alpha=0.7, lw=0)
    a1.axhline(1.0, color="#999", ls="--", lw=1)
    labels = ["原锚\nBrown (2024)", "独立锚\nWalasek (2024)", "两锚并集\n保守对照"]
    vals = [0.440, 0.194, 0.313]
    cols = ["#7f8c8d", "#c0392b", "#2980b9"]
    a1.bar(labels, vals, color=cols, width=0.55)
    for x, v in zip(range(3), vals):
        a1.text(x, v + 0.03, f"{v:.3f}", ha="center", fontproperties=prop, fontsize=9)
    a1.set_ylim(0, 1.25); a1.axhline(1/3, color="#27ae60", lw=1, ls=":")
    a1.text(2.32, 1/3 + 0.02, "1/3", color="#27ae60", fontproperties=prop, fontsize=8)
    a1.set_ylabel("Q1 比值（经验中值／演示值）", fontproperties=prop, fontsize=9.5)
    a1.tick_params(axis="x", labelsize=8.5)
    for lab in a1.get_xticklabels():
        lab.set_fontproperties(prop)
    a1.set_title("Q1 量级比值：换锚后跌破 1/3", fontproperties=prop, fontsize=10, loc="left")

    style(a2)
    a2.plot([0, 1], [3/4, 3/4], marker="o", ms=9, color="#7f8c8d", lw=2)
    a2.plot([1, 2], [3/4, 2/4], marker="o", ms=9, color="#c0392b", lw=2, ls="--")
    a2.text(0, 0.86, "原锚 3/4", ha="center", fontproperties=prop, fontsize=9.5)
    a2.text(2, 0.36, "独立锚 2/4", ha="center", fontproperties=prop, fontsize=9.5, color="#c0392b")
    a2.set_ylim(0.2, 1.0); a2.set_xlim(-0.4, 2.4)
    a2.set_xticks([0, 1, 2]); a2.set_xticklabels(["原锚", "替换", "结果"])
    for lab in a2.get_xticklabels():
        lab.set_fontproperties(prop)
    a2.set_yticks([2/4, 3/4]); a2.set_yticklabels(["2/4", "3/4"])
    a2.set_title("整程序 PSR_mag：3/4 → 2/4", fontproperties=prop, fontsize=10, loc="left")
    fig.tight_layout(); fig.savefig(f"{OUT}/fig6.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig5(); fig6()
    g = fig4()
    print("gamma demo/lo/hi =", [round(x, 3) for x in g])
    print("saved 6 figures to", OUT)
