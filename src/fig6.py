"""Fig 6: (A) workload floor / capacity; (B) few-shot and hybrid. Numbers from the extensions notebook (Z1, Z2). Author: Arshad Saeed."""
import os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
FIGDIR = os.environ.get('FIGDIR', 'figures')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False})
B = [0.2, 0.4, 0.6, 0.8, 0.9]
cap = {'BCN20000': [.708, .472, .285, .142, .077], 'MILK10k': [.770, .552, .347, .160, .078], 'PAD-UFES-20': [.764, .546, .345, .169, .079]}
rstar = {'BCN20000': .937, 'MILK10k': .933, 'PAD-UFES-20': .942}
wcp = {'BCN20000': (.909, .046), 'MILK10k': (.890, .076), 'PAD-UFES-20': (.978, .015)}
C = {'BCN20000': '#2b6cb0', 'MILK10k': '#dd6b20', 'PAD-UFES-20': '#2f855a'}
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
a = ax[0]
for s in cap:
    a.plot(B, cap[s], '-o', color=C[s], ms=3.5, lw=1.2, label=s)
    a.plot([rstar[s]], [0.05], marker='|', ms=12, mew=1.6, color=C[s])
    a.plot([wcp[s][0]], [wcp[s][1]], marker='*', ms=8, color=C[s], mec='black', mew=0.4)
a.axhline(0.05, color='#c53030', ls='--', lw=1, label='Promised ≤ 5%')
a.set_xlabel('Specialist capacity (share of images referred)'); a.set_ylabel('Malignant miss rate'); a.set_xlim(0.15, 1.0); a.set_ylim(0, 0.8)
a.text(0.155, 0.76, 'A', fontweight='bold', fontsize=10)
from matplotlib.lines import Line2D
h_, l_ = a.get_legend_handles_labels(); h_ += [Line2D([], [], marker='|', ls='', ms=10, mew=1.6, color='black'), Line2D([], [], marker='*', ls='', ms=8, color='white', mec='black')]; l_ += ['Oracle workload floor', 'WCP (label-free)']
a.legend(h_, l_, fontsize=7, frameon=False, loc='upper right')
b = ax[1]; n = [20, 50, 100]
fs_m = [.054, .042, .050]; fs_b = [.391, .331, .454]; hy_m = [.014, .012, .015]; hy_b = [.070, .043, .058]
b.plot(n, fs_b, '-o', color='#4a5568', ms=3.5, lw=1.2, label='Labels only (ORACLE-n)')
b.plot(n, hy_b, '-o', color='#2b6cb0', ms=3.5, lw=1.2, label='WCP + labels (stricter of the two)')
b.axhline(0.37, color='#2b6cb0', ls=':', lw=1, label='WCP alone (no labels)')
b.axhline(0.963, color='#a0aec0', ls=':', lw=1, label='Source threshold')
b.set_xticks(n); b.set_xticklabels([str(x) for x in n]); b.set_xlim(10, 110); b.set_ylim(0, 1.0)
b.set_xlabel('Labelled malignant images from the new site'); b.set_ylabel('Share of runs breaking the 5% promise')
b.text(11, 0.96, 'B', fontweight='bold', fontsize=10)
for x, m1, m2 in zip(n, fs_m, hy_m): b.annotate(f'{m2:.1%}', (x, hy_b[n.index(x)]), textcoords='offset points', xytext=(0, 5), ha='center', fontsize=6.5, color='#2b6cb0')
b.legend(fontsize=6.5, frameon=False, loc='center right')
fig.tight_layout(); fig.savefig(f'{FIGDIR}/fig6_capacity_fewshot.png', dpi=300, bbox_inches='tight'); fig.savefig(f'{FIGDIR}/fig6_capacity_fewshot.pdf', bbox_inches='tight')
print('ok')
