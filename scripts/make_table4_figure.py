"""Render Table 4 (merging operators vs. plain linear merging, lambda=1) as a PNG/PDF.
Values are copied from the manuscript table; run: python make_table4_figure.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
cols = ["Operator", "XLM-R core", "XLM-R all ten", "IndoBERT core", "IndoBERT all ten"]
rows = [
 ["linear, λ = 1 (macro-F1)", "0.705", "0.687", "0.650", "0.654"],
 ["rescaled (Eq. 2)", "+0.7 (6)", "+1.4 (8)*", "+2.4 (10)*", "+4.1 (9)*"],
 ["scaled, λ = 1.5", "+0.3 (5)", "+0.8 (8)", "+3.4 (10)*", "+4.1 (10)*"],
 ["scaled, λ = 2", "−1.8 (2)", "+1.2 (6)", "+3.1 (9)*", "+4.0 (9)*"],
 ["λ-dev (few-label)", "+0.5 (6)", "+1.9 (9)*", "+3.4 (10)*", "+4.3 (10)*"],
 ["TIES", "+0.7 (7)", "+2.0 (9)*", "+3.1 (9)*", "+4.1 (9)*"],
 ["DARE-TIES, p = 0.5", "−2.1 (2)*", "−0.1 (3)", "+2.7 (9)*", "+2.3 (7)"],
]
note = ("Table 4. Merging operators compared with plain linear merging (λ = 1). First row: macro-F1; other rows: Δ in macro-F1 points\n"
        "(targets won out of ten). Means over ten targets and three seeds. * exact Wilcoxon p < 0.05, uncorrected (exploratory).")
fig, ax = plt.subplots(figsize=(9, 3.6))
ax.axis("off")
t = ax.table(cellText=rows, colLabels=cols, loc="upper center", cellLoc="center", colWidths=[.28,.18,.18,.18,.18])
t.auto_set_font_size(False); t.set_fontsize(10); t.scale(1, 1.6)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#999999"); cell.set_linewidth(.6)
    if r == 0: cell.set_facecolor("#e6e6e6"); cell.set_text_props(weight="bold")
    if c == 0 and r > 0: cell.set_text_props(ha="left"); cell._loc = "left"
    if r == 1: cell.set_facecolor("#f6f6f6")
fig.text(.02, .04, note, fontsize=8, va="bottom")
fig.savefig("Table4.png", dpi=300, bbox_inches="tight"); fig.savefig("Table4.pdf", bbox_inches="tight")
