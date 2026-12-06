"""Graphical abstract v2 (CBM: >=1328 px wide, readable at 13 cm). Author: Arshad Saeed."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8})
BLUE, GREY, RED, GREEN, AMBER, INK = '#2b6cb0', '#4a5568', '#c53030', '#2f855a', '#b7791f', '#1a202c'
FILL = {BLUE: '#ebf8ff', RED: '#fff5f5', GREEN: '#f0fff4', GREY: '#f7fafc', AMBER: '#fffaf0'}

def box(ax, x, y, w, h, lines, c=GREY, fs=7.0, step=3.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.3,rounding_size=0.8',
                                fc=FILL[c], ec=c, lw=1.0))
    y0 = y + h / 2 + (len(lines) - 1) * step / 2
    for i, l in enumerate(lines):
        ax.text(x + w / 2, y0 - i * step, l, ha='center', va='center', fontsize=fs,
                color=c if i == 0 else INK, fontweight='bold' if i == 0 else 'normal')

def arrow(ax, p, q, c=GREY, ls='-'):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=8, lw=0.9, color=c, ls=ls))

fig, ax = plt.subplots(figsize=(8.6, 4.4)); ax.set_xlim(0, 130); ax.set_ylim(0, 66); ax.axis('off')
ax.text(65, 63, 'Does an AI skin cancer referral rule keep its 5% miss target at a new clinic without local labels?',
        ha='center', fontsize=9.2, fontweight='bold', color=INK)

# top row: what happens
box(ax, 1, 36, 24, 20, ['Train once', 'HAM10000', '6 CNN / ViT models', 'promise: miss ≤ 5%'], BLUE)
box(ax, 30, 36, 24, 20, ['Deploy to 3 new sites', 'BCN20000 · MILK10k', 'PAD-UFES-20', 'labels hidden'], RED)
box(ax, 59, 47, 33, 10, ['Fixed threshold', '17.3% of malignant images missed'], RED, step=3.2)
box(ax, 59, 34, 33, 11.5, ['Label-free recalibration (WCP)', '4.6% missed · 93% referred', 'MILK10k: 7.6% missed'], GREEN, step=2.9, fs=6.8)
box(ax, 97, 36, 32, 20, ['Oracle workload floor', 'even with all labels,', '93–94% must be referred:', 'cost set by the model,', 'not by missing labels'], AMBER, fs=6.8, step=2.9)
arrow(ax, (25.6, 46), (29.4, 46), BLUE)
arrow(ax, (54.6, 48), (58.4, 51), RED); arrow(ax, (54.6, 44), (58.4, 40), GREEN)
arrow(ax, (92.6, 40), (96.4, 43), AMBER)

# bottom row: deployment check
ax.text(65, 30.5, 'A three-step deployment check for a new clinic', ha='center', fontsize=8.2,
        fontweight='bold', color=INK)
box(ax, 4, 6, 36, 20, ['1  Estimate the workload', 'run WCP on unlabelled images;', 'if its referral > capacity, the', 'policy cannot run within capacity'], AMBER, fs=6.8, step=2.9)
box(ax, 47, 6, 36, 20, ['2  Check with few labels', 'WCP + 20 local malignant labels:', 'promise broken in 7% of draws', '(37% with labels alone)'], GREEN, fs=6.8, step=2.9)
box(ax, 90, 6, 36, 20, ['3  Monitor the stream', 'nearest-neighbour CUSUM flags', 'a new site in ~30 images,', 'but not which cancers are missed'], BLUE, fs=6.8, step=2.9)
arrow(ax, (40.6, 16), (46.4, 16)); arrow(ax, (83.6, 16), (89.4, 16))
ax.text(65, 1.2, 'Six models × three seeds × three external cohorts; auto-clear if malignancy score < τ, otherwise refer',
        ha='center', fontsize=6.2, color=GREY, style='italic')
for ext, kw in [('png', dict(dpi=300)), ('pdf', {}), ('tiff', dict(dpi=300, pil_kwargs={'compression': 'tiff_lzw'}))]:
    fig.savefig(f'figs/graphical_abstract_v2.{ext}', bbox_inches='tight', **kw)
from PIL import Image
print(Image.open('figs/graphical_abstract_v2.png').size)
