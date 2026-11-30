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
GOLD = '#b8860b'

fig = plt.figure(figsize=(6.1, 2.9), dpi=300)
ax = fig.add_axes([0.30, 0.19, 0.42, 0.58])
ax.set_yticks([])
ax.set_xlim(-0.12, 0.72)
ax.set_ylim(-0.20, 4.55)
ax.xaxis.set_major_locator(MultipleLocator(0.1))
t = blended_transform_factory(ax.transAxes, ax.transData)

ax.axvline(0, color=GREY, ls=(0, (4, 3)), lw=1.0)
ax.axvline(0.30, color=GOLD, ls=(0, (6, 2, 1, 2)), lw=1.3)
fig.text(0.505, 0.815, 'committed threshold  d > 0.30', ha='center', va='center', fontsize=7.0, color=GOLD)

rows = [('Q1  original meta-analysis', 3.30, 0.62, 0.57, 0.67, GREENFILL, GREEN, 'survives'),
        ('Q2  Carter 2015 bias correction', 2.30, 0.03, -0.05, 0.10, REDFILL, RED, 'overturned'),
        ('Q3  Hagger 2016 preregistered', 1.30, 0.04, -0.07, 0.15, REDFILL, RED, 'overturned'),
        ('Q4  Vohs 2021 multi-site', 0.30, 0.06, 0.02, 0.10, REDFILL, RED, 'overturned')]

for lab, y, pt, lo, hi, fill, edge, verdict in rows:
    ax.text(-0.03, y + 0.16, lab, transform=t, ha='right', va='center', fontsize=7.6)
    ax.add_patch(Rectangle((lo, y + 0.02), hi - lo, 0.28, color=fill))
    for x in (lo, hi):
        ax.plot([x, x], [y, y + 0.32], color=edge, lw=1.4)
    ax.plot([pt], [y + 0.16], marker='D', color='#1a1a1a', ms=5)
    if verdict == 'survives':
        ax.text(lo - 0.015, y + 0.44, '[%.2f, %.2f],  d = %.2f' % (lo, hi, pt), ha='right', fontsize=6.6, color='#3f3f3f')
    else:
        ax.text((lo + hi) / 2, y + 0.44, '[%.2f, %.2f]' % (lo, hi), ha='center', fontsize=6.6, color='#3f3f3f')
    ax.text(1.03, y + 0.16, verdict, transform=t, ha='left', va='center', fontsize=8, color=edge)

ax.tick_params(axis='x', labelsize=7)
ax.set_xlabel('standardised mean difference d  (effect size)', fontsize=7.2, labelpad=2)

fig.text(0.02, 0.965, 'Ego depletion: the textbook prediction under independent hard anchors',
         fontsize=8.4, color='#222222')
fig.text(0.02, 0.918, 'PSR_dir = PSR_mag = 1/4: only the self-validating control survives; the three independent anchors overturn the magnitude',
         fontsize=6.6, color='#444444')
fig.savefig('figs/fig5_en_redrawn.png', dpi=300, facecolor='white')
print('ok')
