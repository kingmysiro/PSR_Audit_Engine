import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import MultipleLocator
from matplotlib.transforms import blended_transform_factory

plt.rcParams['font.family'] = 'DejaVu Sans'

GREEN = '#3f7d4f'
RED = '#a33b32'
GREENFILL = '#8fbf9a'
REDFILL = '#d8a39d'
GREY = '#8a8a8a'

fig = plt.figure(figsize=(6.1, 3.5), dpi=300)
L, W = 0.27, 0.48          # axes left, width (figure fraction)

# ---------------- upper panel: Q1 ----------------
ax1 = fig.add_axes([L, 0.58, W, 0.24])
ax1.set_yticks([])
t1 = blended_transform_factory(ax1.transAxes, ax1.transData)
ax1.set_xlim(-36, 3)
ax1.set_ylim(-0.4, 1.6)
ax1.xaxis.set_major_locator(MultipleLocator(5))
ax1.axvline(0, color=GREY, ls=(0, (4, 3)), lw=1.0)
ax1.add_patch(Rectangle((-19.06, 0.40), 9.58, 0.26, color=GREENFILL))
for x in (-19.06, -9.48):
    ax1.plot([x, x], [0.33, 0.73], color=GREEN, lw=1.5)
ax1.plot([-32.5], [0.53], marker='D', color='#1a1a1a', ms=5.5)
ax1.text(-32.5, 0.80, '−32.5', ha='center', fontsize=6.6, color='#1a1a1a')
ax1.text(-14.3, 1.02, '[−19.06, −9.48]', ha='center', fontsize=6.6, color='#3f3f3f')
ax1.text(-0.02, 0.53, 'Q1  even-gamble net value V', transform=t1,
         ha='right', va='center', fontsize=7.4)
ax1.text(1.03, 0.53, 'survives', transform=t1, ha='left', va='center',
         fontsize=8, color=GREEN)
ax1.tick_params(axis='x', labelsize=6.6)
ax1.set_xlabel('gamble-utility units', fontsize=6.6, labelpad=1)

# ---------------- lower panel: Q2 Q3 Q4 ----------------
ax2 = fig.add_axes([L, 0.10, W, 0.36])
ax2.set_yticks([])
t2 = blended_transform_factory(ax2.transAxes, ax2.transData)
ax2.set_xlim(-0.35, 0.30)
ax2.set_ylim(0, 3.4)
ax2.xaxis.set_major_locator(MultipleLocator(0.1))
ax2.axvline(0, color=GREY, ls=(0, (4, 3)), lw=1.0)

rows = [('Q4  γ − δ', -0.08, -0.058, 0.008, REDFILL, RED,
         ['undecidable', 'interval crosses zero']),
        ('Q3  1 − w(0.95)', 0.207, 0.145, 0.169, GREENFILL, GREEN,
         ['survives', 'ratio 0.76']),
        ('Q2  w(0.05) − 0.05', 0.082, 0.059, 0.069, GREENFILL, GREEN,
         ['survives', 'ratio 0.78'])]
for i, (lab, sig, lo, hi, fill, edge, verdict) in enumerate(rows):
    y = i * 1.05 + 0.35
    ax2.text(-0.02, y + 0.13, lab, transform=t2, ha='right', va='center', fontsize=7.4)
    ax2.add_patch(Rectangle((lo, y + 0.02), max(hi - lo, 0.006), 0.22, color=fill))
    for x in (lo, hi):
        ax2.plot([x, x], [y, y + 0.26], color=edge, lw=1.3)
    ax2.plot([sig], [y + 0.13], marker='D', color='#1a1a1a', ms=5.5)
    ax2.text(sig, y + 0.31, '%.3f' % sig, ha='center', fontsize=6.2, color='#3f3f3f')
    ax2.text(1.03, y + 0.13, verdict[0], transform=t2, ha='left', va='center',
             fontsize=8, color=edge)
ax2.tick_params(axis='x', labelsize=6.6)
ax2.set_xlabel('predicted quantity (signed)', fontsize=6.6, labelpad=1)

fig.text(0.02, 0.955, 'CPT: survival of the four predictions in the demonstration and empirical regions',
         fontsize=8.4, color='#222222')
fig.text(0.02, 0.905, 'diamond: demonstration (signature) value; bar: 95% empirical interval of the anchored combinations',
         fontsize=6.4, color='#444444')
fig.savefig('figs/fig3_en_redrawn.png', dpi=300, facecolor='white')
print('ok')
