# -*- coding: utf-8 -*-
"""重绘图 6：数据与原稿一致（Q1 比值 0.440/0.194/0.313；PSR_mag 0.75→0.50→0.50），修正原稿标注重叠。"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
prop = fm.FontProperties(fname="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.3), gridspec_kw={"width_ratios": [1.5, 1]})
fig.suptitle("Anchor-swap experiment: does independence checking have numerical consequences?",
             fontsize=12.5, y=0.99)

# 左：Q1 比值
for s in ("top", "right"):
    a1.spines[s].set_visible(False)
vals = [0.440, 0.194, 0.313]
names = ["A original\nBrown 2024\n(same-source)", "B independent\nWalasek 2024\n(independent team)",
         "C union\n(conservative\nwide)"]
verd = ["survives", "does not survive", "does not survive"]
cols = ["#2e7d32", "#b03a2e", "#b03a2e"]
x = np.arange(3)
a1.bar(x, vals, color=cols, width=0.56, zorder=2)
a1.axhline(1/3, color="#b8860b", lw=1.3, ls="--", zorder=3)

a1.axhline(1.0, color="#888", lw=1, ls=":", zorder=1)
for xi, v, vd in zip(x, vals, verd):
    a1.text(xi, v/2, f"{v:.3f}", ha="center", va="center", fontsize=10.2, color="white",
            fontweight="bold", zorder=5)
    a1.text(xi, 0.022, vd, ha="center", va="bottom", fontsize=8.2, color="white", zorder=5)
a1.set_xticks(x); a1.set_xticklabels(names, fontsize=8.0)
a1.set_xlim(-0.55, 2.55); a1.set_ylim(0, 0.68)
a1.set_ylabel("Q1 empirical median / demonstration value", fontsize=9.5)
a1.set_title("Gamble net value Q1: magnitude more than halved\nafter independent anchor", fontsize=10.2, loc="left")
a1.set_yticks([0, 0.1, 0.2, 1/3, 0.4, 0.5, 0.6])
a1.set_yticklabels(["0", "0.1", "0.2", "1/3", "0.4", "0.5", "0.6"], fontsize=9)
a1.tick_params(axis="y", labelsize=9)

# 右：PSR_mag
for s in ("top", "right"):
    a2.spines[s].set_visible(False)
a2.plot([0, 1, 2], [0.75, 0.50, 0.50], color="#222", lw=2, marker="o", ms=9, zorder=2)
a2.set_xticks([0, 1, 2])
a2.set_xticklabels(["A original", "B independent", "C union"], fontsize=9)
a2.set_yticks([0.50, 0.75]); a2.set_yticklabels(["2/4", "3/4"], fontsize=9.5)
a2.set_ylim(0.42, 0.90); a2.set_xlim(-0.35, 2.35)
a2.set_ylabel("PSR_mag (four predictions)", fontsize=9.5)
a2.set_title("Overall magnitude survival rate declines\n", fontsize=10.2, loc="left")
a2.annotate("Q2 / Q3 / Q4 verdicts digit-for-digit unchanged\n"
            "(depend only on gamma, gamma-delta, not lambda)",
            xy=(1.0, 0.855), ha="center", va="top", fontsize=8.2, color="#333",
            bbox=dict(boxstyle="round,pad=0.35", fc="#f2f2f2", ec="#bbb", lw=0.8))
fig.tight_layout(rect=[0, 0, 1, 0.94])
fig.savefig("figs/fig6_fixed.png", dpi=300, bbox_inches="tight")
print("saved figs/fig6_fixed.png")
