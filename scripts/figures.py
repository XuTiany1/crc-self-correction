"""Paper figures and tables from the pool results.

    python scripts/figures.py   # -> results/figures/

"Resplit" = mean over 100 random 50/50 calibration/test splits of the pool; "fixed split" = the
seed-0 test half. A figure never mixes the two.
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from crcsc import paths
from crcsc.analysis import deployment_generations
from crcsc.scores import PRE, PRIMARY

OUT = paths.RESULTS / "figures"
SETTINGS = [("llama", "math"), ("llama", "gsm8k"), ("qwen", "math"), ("qwen", "gsm8k")]
TITLE = {("llama", "math"): "Llama-3.1-8B, MATH", ("llama", "gsm8k"): "Llama-3.1-8B, GSM8K",
         ("qwen", "math"): "Qwen2.5-7B, MATH", ("qwen", "gsm8k"): "Qwen2.5-7B, GSM8K"}
R = {s: json.loads((paths.RESULTS / "pool" / "_".join(s) / "analysis.json").read_text()) for s in SETTINGS}
AUX = {s: json.loads((OUT / "data" / ("_".join(s) + ".json")).read_text()) for s in SETTINGS}
ALPHAS = ("0.01", "0.02", "0.05", "0.1")

INK, MUTED, GRID = "#191919", "#666666", "#e4e4e4"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
POL = {"revision": ("Revision", BLUE, "o"), "resample_mean": ("Resampling", ORANGE, "s"),
       "sc6": ("Self-consistency", AQUA, "^"), "vote7": ("Combined vote", INK, "D")}
prim = lambda p: PRIMARY["resample_0" if p == "resample_mean" else p]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 7.5, "axes.titlesize": 8, "axes.labelsize": 7.5,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "pdf.fonttype": 42, "ps.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#b5b5b5", "axes.linewidth": 0.7,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "legend.frameon": False, "axes.titlelocation": "left", "lines.linewidth": 1.5})


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", metadata={"CreationDate": None})
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=200)
    plt.close(fig)


HALO = [pe.withStroke(linewidth=1.8, foreground="white")]


def label_points(ax, pts, fixed=()):
    """Greedy label placement: try offsets around each point, keep the first with least overlap."""
    fig = ax.figure
    fig.canvas.draw()
    rend, px = fig.canvas.get_renderer(), fig.dpi / 72
    marks = [ax.transData.transform((x, y)) for x, y, _ in pts]
    boxes, frame = [], ax.get_window_extent()
    for x, y, text in pts:                       # hand-placed labels: {name: (dx, dy, ha)}
        if text in fixed:
            dx, dy, ha = fixed[text]
            t = ax.annotate(text, (x, y), (dx, dy), textcoords="offset points", ha=ha, va="center", fontsize=6, path_effects=HALO,
                            arrowprops=dict(arrowstyle="-", color="#a0a0a0", lw=0.5, shrinkA=0, shrinkB=2) if abs(dy) > 9 else None)
            boxes.append(t.get_window_extent(rend))
    pts = [q for q in pts if q[2] not in fixed]
    mid = ax.transData.transform((0.5, 0.5))
    def offsets():
        for r in (5, 9, 14, 20, 27):
            for dx, dy, ha, va in ((1, 0, "left", "center"), (-1, 0, "right", "center"), (0, 1, "center", "bottom"),
                                   (0, -1, "center", "top"), (.75, .75, "left", "bottom"), (.75, -.75, "left", "top"),
                                   (-.75, .75, "right", "bottom"), (-.75, -.75, "right", "top")):
                yield r, dx * r, dy * r, ha, va
    for x, y, text in sorted(pts, key=lambda p: -p[1]):
        best = None
        for r, dx, dy, ha, va in offsets():
            t = ax.annotate(text, (x, y), (dx, dy), textcoords="offset points", ha=ha, va=va, fontsize=6)
            b = t.get_window_extent(rend).padded(0.6 * px)
            cost = sum(b.overlaps(o) for o in boxes) * 10 + r / 100
            cost += 6 * sum(b.x0 - 3 * px < mx < b.x1 + 3 * px and b.y0 - 3 * px < my < b.y1 + 3 * px for mx, my in marks)
            cost += 20 * (b.x0 < frame.x0 or b.x1 > frame.x1 + 12 * px or b.y0 < frame.y0 or b.y1 > frame.y1)
            cost += 1.5 * ((b.x0 < mid[0] < b.x1) + (b.y0 < mid[1] < b.y1))   # avoid the chance lines
            t.remove()
            if best is None or cost < best[0]:
                best = (cost, r, dx, dy, ha, va, b)
        _, r, dx, dy, ha, va, b = best
        ax.annotate(text, (x, y), (dx, dy), textcoords="offset points", ha=ha, va=va, fontsize=6, color=INK, path_effects=HALO,
                    arrowprops=dict(arrowstyle="-", color="#a0a0a0", lw=0.5, shrinkA=0, shrinkB=2) if r > 9 else None)
        boxes.append(b)


fig, axes = plt.subplots(2, 2, figsize=(6.8, 6.0), sharex=True, sharey=True)
fig.subplots_adjust(hspace=0.2, wspace=0.08)
for ax, s in zip(axes.flat, SETTINGS):
    au = R[s]["policies"]["revision"]["aurocs"]
    weak = au["S-nll"]["n_fixed"] < 10
    ax.set(xlim=(0, 1.04), ylim=(0.25, 1.04))
    for v, hv in ((ax.axvline, 0.5), (ax.axhline, 0.5)):
        v(hv, color=MUTED, lw=0.9, ls=(0, (6, 4)), zorder=1)
    for name, x in au.items():
        ax.plot(x["detection"], x["correctability"], "o" if name in PRE else "s", ms=6.5, mew=0.8, mec="white",
                color=BLUE if name in PRE else ORANGE, alpha=0.35 if weak else 1, zorder=3)
    label_points(ax, [(x["detection"], x["correctability"], n) for n, x in au.items()],
                 {"S-agree1": (6, -2, "left"), "S-agree1+nll": (0, -22, "center")} if s == ("llama", "math") else
                 {"S-agree1+nll": (6, 8.9, "left"), "S-agree1": (6, 0, "left"), "S-learned": (6, -4, "left")} if s == ("qwen", "math") else ())
    ax.set_title(TITLE[s] + f"  ({au['S-nll']['n_fixed']} fixes / {au['S-nll']['n_wrong']:,} errors)")
    if weak:
        ax.text(0.03, 0.27, f"Uninformative: only {au['S-nll']['n_fixed']} revision fixes", fontsize=7, weight="bold", color=INK, path_effects=HALO, zorder=6)
axes[0, 0].text(0.01, 0.507, "chance = 0.5", fontsize=6, color=MUTED)
fig.supxlabel("Detection AUROC (is the initial answer wrong?)", fontsize=8, y=0.045)
fig.supylabel("Correctability AUROC (will revision fix the error?)", fontsize=8, x=0.05)
fig.legend(handles=[Line2D([], [], ls="", marker="o", color=BLUE, ms=6, label="Pre-revision score"),
                    Line2D([], [], ls="", marker="s", color=ORANGE, ms=6, label="Post-revision score")],
           loc="upper center", ncol=2, bbox_to_anchor=(0.5, 0.965))
save(fig, "fig1_detection_vs_correctability")

STYLE = {("llama", "math"): (BLUE, "-", "o"), ("llama", "gsm8k"): (BLUE, (0, (4, 2)), "s"),
         ("qwen", "math"): (ORANGE, "-", "^"), ("qwen", "gsm8k"): (ORANGE, (0, (4, 2)), "D")}
fig, axes = plt.subplots(1, 2, figsize=(6.8, 2.9), sharey=True)
fig.subplots_adjust(wspace=0.06)
for ax, get, xl, tt in (
        (axes[0], lambda s: R[s]["E2b_agreement_bins"]["by_n_correct_samples (analysis only)"],
         "Correct answers among 5 samples\n(uses references; analysis only)", "(a) By what the model already gets right"),
        (axes[1], lambda s: AUX[s]["fix_rate_by_s_alt_x5"],
         "Largest group of samples agreeing on\na different answer (5 × S-alt)", "(b) By consistent alternative (reference-free)")):
    for i, s in enumerate(SETTINGS):
        c, ls, mk = STYLE[s]
        b = get(s)
        ks = [k for k in range(6) if b[str(k)]["n"]]
        x = np.array(ks) + (i - 1.5) * 0.09
        y = np.array([100 * b[str(k)]["rate"] for k in ks])
        ci = 100 * np.array([b[str(k)]["ci"] for k in ks]).clip(0, 1)
        ax.vlines(x, ci[:, 0], ci[:, 1], color=c, lw=0.9, alpha=0.55, zorder=2)
        ax.plot(x, y, color=c, ls=ls, lw=1.5, zorder=3)
        big = np.array([b[str(k)]["n"] >= 30 for k in ks])
        ax.plot(x[big], y[big], ls="", marker=mk, ms=5.5, color=c, mec="white", mew=0.7, zorder=4)
        ax.plot(x[~big], y[~big], ls="", marker=mk, ms=4.8, mfc="white", mec=c, mew=1.1, zorder=4)
    ax.set_title(tt)
    ax.set_xlabel(xl)
    ax.set_ylim(-1, 82)
axes[0].set_ylabel("Initially wrong answers\nfixed by revision (%)")
h = [Line2D([], [], color=STYLE[s][0], ls=STYLE[s][1], marker=STYLE[s][2], ms=5, label=TITLE[s] +
     (" (4 fixes)" if s == ("qwen", "gsm8k") else "")) for s in SETTINGS]
h.append(Line2D([], [], ls="", marker="o", mfc="white", mec=MUTED, ms=5, label="Hollow: < 30 errors"))
axes[0].legend(handles=h, loc="upper left", handlelength=2.6)
save(fig, "fig2_fix_rate")


def acc_harm(ax, s, which, named=False):
    """which = 'resplit' | 'fixed': every point in the panel uses that one evaluation population."""
    P = R[s]["policies"]
    def get(p, kind, a=None):
        if which == "resplit":
            d = P[p]["resplits_reference"][kind] if a is None else P[p]["resplits"][prim(p)][a][kind]
            return 100 * d["harm"]["mean"], 100 * d["accuracy"]["mean"]
        d = P[p][kind] if a is None else P[p]["fixed_split"][prim(p)][a][kind]
        return 100 * d["harm"], 100 * d["accuracy"]
    keep = 100 * (AUX[s]["keep_initial_resplit_accuracy"]["mean"] if which == "resplit"
                  else R[s]["baselines"]["keep_initial"]["accuracy"])
    orc = get("revision", "oracle")[1]
    ax.set_xscale("function", functions=(lambda v: np.sqrt(np.clip(v, 0, None)), lambda v: v ** 2))
    pts = [(0, keep), (0, orc)]
    for p in ("revision", "resample_mean", "vote7", "sc6"):     # self-consistency on top of combined vote
        _, c, mk = POL[p]
        crc = [get(p, "crc", a) for a in ALPHAS]
        tun = [get(p, "crc_acc", a) for a in ALPHAS]
        ung = get(p, "ungated")
        pts += crc + tun + [ung]
        path = np.array(crc + [ung])
        ax.plot(path[:, 0], path[:, 1], color=c, lw=1.1, alpha=0.6, zorder=2)
        ax.plot(*np.array(tun).T, ls="", marker=mk, ms=4.6, mfc="white", mec=c, mew=1.1, zorder=3)
        ax.plot(*np.array(crc).T, ls="", marker=mk, ms=4.6, color=c, mec="white", mew=0.5, zorder=4)
        ax.plot(*ung, marker=mk, ms=8.5, color=c, mec="white", mew=0.9, zorder=5)
    hi, lo = max(y for _, y in pts), min(y for _, y in pts)
    xm = max(max(x for x, _ in pts) * 1.12, 2.6)
    ax.set_xlim(0, xm)
    ax.set_ylim(lo - 0.06 * (hi - lo), hi + 0.08 * (hi - lo))
    ticks = [t for t in (0, 0.5, 1, 2, 5, 10, 20) if t <= xm and not (t == 0.5 and xm > 5)]
    ax.set_xticks(ticks, [f"{t:g}" for t in ticks])
    same = abs(orc - keep) < 1e-9
    for y, t in ((orc, "Oracle\nrevision\n"), (keep, "Keep\ninitial\n")):
        ax.axhline(y, color=MUTED, lw=1, ls=(0, (6, 4)), zorder=1)
        if same and y == keep and t.startswith("Keep"):
            continue
        ax.annotate((t if named else "") + f"{y:.1f}", (1, y), (3, 0), xycoords=("axes fraction", "data"),
                    textcoords="offset points", ha="left", va="center", fontsize=6.5, color=MUTED)
    ax.plot(0, orc, "*", ms=10, color=MUTED, mec="white", mew=0.6, clip_on=False, zorder=6)
    ax.plot(0, keep, "P", ms=7, color=MUTED, mec="white", mew=0.6, clip_on=False, zorder=6)


def acc_harm_legend(fig, y, ncol):
    h = [Line2D([], [], ls="", marker=m, color=c, ms=6, label=l) for l, c, m in POL.values()]
    h += [Line2D([], [], ls="", marker="o", color=MUTED, ms=9, label="Large: no gate"),
          Line2D([], [], ls="-", lw=1, marker="o", color=MUTED, ms=4.6, label="Small: CRC, α = 1, 2, 5, 10%"),
          Line2D([], [], ls="", marker="o", mfc="white", mec=MUTED, ms=4.6, label="Hollow: CRC + tuning"),
          Line2D([], [], ls="", marker="*", color=MUTED, ms=8, label="Oracle revision"),
          Line2D([], [], ls="", marker="P", color=MUTED, ms=6, label="Keep initial")]
    fig.legend(handles=h, loc="lower center", ncol=ncol, bbox_to_anchor=(0.5, y), columnspacing=1.4, handletextpad=0.5)


XL, YL = "Harm: correct answers broken (%, square-root scale)", "Accuracy (%)"
fig, ax = plt.subplots(figsize=(4.8, 3.5))
acc_harm(ax, SETTINGS[0], "resplit", named=True)
ax.set(xlabel=XL, ylabel=YL, title=TITLE[SETTINGS[0]] + ", mean over 100 resplits")
acc_harm_legend(fig, -0.2, 3)
save(fig, "fig3_accuracy_vs_harm")

for name, which, sets, shape, size, leg in (
        ("figA1_accuracy_vs_harm_other_settings_resplit", "resplit", SETTINGS[1:], (1, 3), (7.4, 2.7), -0.24),
        ("figA2_accuracy_vs_harm_fixed_split", "fixed", SETTINGS, (2, 2), (6.8, 5.6), -0.06)):
    fig, axes = plt.subplots(*shape, figsize=size)
    fig.subplots_adjust(wspace=0.45 if len(sets) == 3 else 0.32, hspace=0.3)
    for ax, s in zip(axes.flat, sets):
        acc_harm(ax, s, which)
        ax.set_title(TITLE[s])
    axes.flat[0].set_ylabel(YL)
    if which == "fixed":
        axes[1, 0].set_ylabel(YL)
    fig.supxlabel(XL, fontsize=7.5, y=-0.03 if which == "resplit" else 0.045)
    acc_harm_legend(fig, leg, 4)
    save(fig, name)

fig, axes = plt.subplots(2, 4, figsize=(7.4, 3.9), sharex=True, sharey=True)
fig.subplots_adjust(wspace=0.1, hspace=0.16)
xa = np.array([float(a) for a in ALPHAS]) * 100
for i, (m, ml) in enumerate((("crc", "CRC"), ("naive", "Naive tuning"))):
    for j, s in enumerate(SETTINGS):
        ax = axes[i, j]
        ax.plot([0, 11], [0, 11], color=MUTED, lw=1, ls=(0, (6, 4)), zorder=1)
        for k, (p, (lab, c, mk)) in enumerate(POL.items()):
            d = [R[s]["policies"][p]["resplits"][prim(p)][a][m]["harm"] for a in ALPHAS]
            x = xa + (k - 1.5) * 0.16
            ax.vlines(x, [100 * v["p5"] for v in d], [100 * v["p95"] for v in d], color=c, lw=0.9, alpha=0.5)
            ax.plot(x, [100 * v["mean"] for v in d], color=c, marker=mk, ms=4.2, mec="white", mew=0.5, lw=1.2)
        ax.set_xticks([1, 2, 5, 10])
        ax.set_yticks([0, 5, 10, 15])
        if i == 0:
            ax.set_title(TITLE[s].replace("-3.1-8B", "").replace("2.5-7B", ""))
    axes[i, 0].set_ylabel(f"{ml}\nHarm (%)")
axes[0, 0].text(6.3, 8.2, "harm = α", fontsize=6.5, color=MUTED, ha="right")
fig.supxlabel("Target harm α (%)", fontsize=7.5, y=0.02)
fig.legend(handles=[Line2D([], [], marker=m, color=c, ms=4.5, label=l) for l, c, m in POL.values()],
           loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.07))
save(fig, "figA3_validity")

fig, axes = plt.subplots(3, 4, figsize=(7.4, 5.2), sharex=True, sharey="row")
fig.subplots_adjust(wspace=0.1, hspace=0.22)
for i, a in enumerate(("0.01", "0.02", "0.05")):
    for j, s in enumerate(SETTINGS):
        ax, e = axes[i, j], R[s]["E4b_crc_vs_naive"][a]
        n = sorted(map(int, e["by_n_c"]))
        ax.axhline(100 * float(a), color=MUTED, lw=1, ls=(0, (6, 4)), zorder=1)
        for m, c, mk, f in (("crc", BLUE, "o", 0.96), ("naive", ORANGE, "s", 1.04)):
            d = [e["by_n_c"][str(k)][m]["harm"] for k in n]
            ax.vlines(np.array(n) * f, [100 * v["p5"] for v in d], [100 * v["p95"] for v in d], color=c, lw=0.9, alpha=0.5)
            ax.plot(np.array(n) * f, [100 * v["mean"] for v in d], color=c, marker=mk, ms=4.4, mec="white", mew=0.5, lw=1.3)
        ax.set_xscale("log")
        ax.set_xticks([50, 100, 200, 500, 1000], ["50", "100", "200", "500", "1,000"])
        ax.minorticks_off()
        ax.set_yticks({"0.01": (0, 2, 4), "0.02": (0, 2, 4, 6, 8, 10), "0.05": (0, 5, 10)}[a])
        if i == 0:
            ax.set_title(TITLE[s].replace("-3.1-8B", "").replace("2.5-7B", ""))
    axes[i, 0].set_ylabel(f"α = {100 * float(a):g}%\nHarm (%)")
axes[0, 1].annotate("target α", (1100, 1), (0, 2), textcoords="offset points", fontsize=6.5, color=MUTED, ha="right")
fig.supxlabel("Initially correct calibration problems", fontsize=7.5, y=0.045)
fig.legend(handles=[Line2D([], [], marker=m, color=c, ms=4.5, label=l) for l, c, m in (("CRC", BLUE, "o"), ("Naive tuning", ORANGE, "s"))],
           loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.02))
save(fig, "figA4_calibration_size")

fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.0), gridspec_kw={"width_ratios": [2.1, 1]})
fig.subplots_adjust(wspace=0.08)
yy = np.arange(4)[::-1]
for y, s in zip(yy, SETTINGS):
    o = R[s]["diagnostics"]["recovery_overlap"]
    parts = (o["revision"] - o["both_rev_sc6"], o["both_rev_sc6"], o["sc6"] - o["both_rev_sc6"])
    tot, left = sum(parts), 0
    for v, c, tc in zip(parts, (BLUE, "#b5b5b5", AQUA), ("white", INK, INK)):
        w = 100 * v / tot
        axes[0].barh(y, w, left=left, height=0.55, color=c, ec="white", lw=1.5)
        if v:
            axes[0].text(left + w / 2, y, str(v), ha="center", va="center", fontsize=6.5, color=tc)
        left += w
    f = R[s]["diagnostics"]["revision_fixes_no_correct_sample"]
    sh = 100 * f["none_correct"] / f["fixes"]
    axes[1].barh(y, sh, height=0.55, color=BLUE)
    axes[1].text(sh + 1, y, f"{f['none_correct']} of {f['fixes']}", va="center", fontsize=6.5)
axes[0].set_yticks(yy, [TITLE[s] for s in SETTINGS])
axes[1].set_yticks(yy, [])
axes[0].set(xlim=(0, 100), xlabel="Errors fixed by either method (%)", title="(a) Who fixes what")
axes[1].set(xlim=(0, 30), xlabel="Revision fixes (%)", title="(b) No sample was correct")
for ax in axes:
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in
                    ((BLUE, "Revision only"), ("#b5b5b5", "Both"), (AQUA, "Self-consistency only"))],
           loc="lower left", ncol=3, bbox_to_anchor=(0.12, -0.27), handlelength=1, handleheight=1)
save(fig, "figA5_recovery_overlap")

TWO_GEN = ("S-nll", "S-conf", "S-nll1")


def table_rows(s, which):
    """(label, accuracy, harm, gain retention, generations) with every row on the same test problems."""
    P = R[s]["policies"]
    def ref(p, kind, gens):
        if which == "resplit":
            d = {k: v["mean"] for k, v in P[p]["resplits_reference"][kind].items()}
        else:
            d = P[p][kind]
        return d["accuracy"], d["harm"], d["gain_retention"], gens
    def gated(p, score, a):
        if which == "resplit":
            d = {k: v["mean"] for k, v in P[p]["resplits"][score][a]["crc"].items()}
        else:
            d = P[p]["fixed_split"][score][a]["crc"]
        pol = "resample_0" if p == "resample_mean" else p
        return d["accuracy"], d["harm"], d["gain_retention"], deployment_generations(pol, score, d["acceptance"])
    keep = AUX[s]["keep_initial_resplit_accuracy"]["mean"] if which == "resplit" else R[s]["baselines"]["keep_initial"]["accuracy"]
    rows = [("Keep initial", (keep, 0.0, 0.0, 1)), ("Always revise", ref("revision", "ungated", 2)), None]
    for a in ("0.01", "0.02"):
        rows += [(f"Revision + CRC, {n} (α={a})", gated("revision", n, a)) for n in (*TWO_GEN, prim("revision"))]
    rows.append(None)
    rows += [(f"Resampling + CRC, {n} (α={a})", gated("resample_mean", n, a))
             for a in ("0.01", "0.02") for n in ("S-nll", prim("resample_mean"))]
    rows += [None, ("Oracle revision (not deployable)", ref("revision", "oracle", 2)), None,
             ("Self-consistency", ref("sc6", "ungated", 6))]
    rows += [(f"Self-consistency + CRC (α={a})", gated("sc6", prim("sc6"), a)) for a in ("0.01", "0.02")]
    rows.append(("Combined vote", ref("vote7", "ungated", 7)))
    rows += [(f"Combined vote + CRC (α={a})", gated("vote7", prim("vote7"), a)) for a in ("0.01", "0.02")]
    return rows


pc = lambda x: "—" if x is None or x != x else f"{100 * x:.1f}"
cells = lambda v: [pc(v[0]), pc(v[1]), pc(v[2]), f"{v[3]:.2f}".rstrip("0").rstrip(".")]
md = ["# Tables (held-out pool)", "",
      "Accuracy, harm and gain retention in %. Harm = share of initially correct answers broken. "
      "**Gain retention is relative to each policy's own ungated gains, so it isn't comparable across policies.** "
      "Gens = generations per problem at deployment. Resampling = average of 5 separately calibrated experiments.", ""]
for which, head in (("resplit", "Main table: means over 100 resplits"), ("fixed", "Appendix table: single fixed split (seed 0 test half)")):
    T = {s: table_rows(s, which) for s in SETTINGS}
    md += [f"## {head}", "", "| Method | " + " | ".join(f"{TITLE[s]}: Acc / Harm / Gain ret. / Gens" for s in SETTINGS) + " |",
           "|---|" + "---|" * 4]
    for k, r in enumerate(T[SETTINGS[0]]):
        if r:
            md.append(f"| {r[0]} | " + " | ".join(" / ".join(cells(T[s][k][1])) for s in SETTINGS) + " |")
    md.append("")
    for ds in ("math", "gsm8k"):
        ss = [("llama", ds), ("qwen", ds)]
        L = [f"% {head}; {ds.upper()}; needs booktabs.", r"\begin{tabular}{lrrrrrrrr}", r"\toprule",
             " & " + " & ".join(rf"\multicolumn{{4}}{{c}}{{{TITLE[s].split(',')[0]}}}" for s in ss) + r" \\",
             r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}", "Method" + " & Acc. & Harm & Gain ret. & Gens" * 2 + r" \\", r"\midrule"]
        for k, r in enumerate(T[ss[0]]):
            if r is None:
                L.append(r"\addlinespace")
                continue
            tx = lambda t: t.replace("—", "--").replace("α=", r"$\alpha$=")
            L.append(tx(r[0]) + " & " + " & ".join(tx(c) for s in ss for c in cells(T[s][k][1])) + r" \\")
        (OUT / f"table_{'main' if which == 'resplit' else 'fixed_split'}_{ds}.tex").write_text("\n".join(L + [r"\bottomrule", r"\end{tabular}"]) + "\n")

md += ["## Appendix: no-loop sensitivity (full pool, no gate)", "",
       "\"Without loops\" drops problems whose initial answer is a repetition loop. \"Both extracted\" keeps only problems where "
       "the initial and the revised output each contain an answer. Cells are accuracy (harm).", "",
       "| Setting | Problems | n | Keep initial | Always revise | Self-consistency | Combined vote |", "|---|---|---|---|---|---|---|"]
for s in SETTINGS:
    d = R[s]["diagnostics"]
    for lab, u in (("All", d["ungated_all"]), ("Without loops", d["ungated_without_initial_loops"])):
        md.append(f"| {TITLE[s]} | {lab} | {u['revision']['n']:,} | {pc(u['revision']['accuracy_initial'])} | " +
                  " | ".join(f"{pc(u[p]['accuracy'])} ({pc(u[p]['harm'])})" for p in ("revision", "sc6", "vote7")) + " |")
    t = d["sensitivity_both_extracted"]["transitions"]
    md.append(f"| {TITLE[s]} | Both extracted | {t['n']:,} | {pc(t['acc_initial'])} | {pc(t['acc_revised_raw'])} ({pc(t['harm_raw'])}) | — | — |")
md += ["", "## Appendix: recovery overlap (full pool, no gate)", "",
       "| Setting | Fixed by revision | Fixed by self-consistency | Both | Fixed by ≥ 1 of 5 samples | Revision fixes with no correct sample |",
       "|---|---|---|---|---|---|"]
for s in SETTINGS:
    o, f = R[s]["diagnostics"]["recovery_overlap"], R[s]["diagnostics"]["revision_fixes_no_correct_sample"]
    md.append(f"| {TITLE[s]} | {o['revision']} | {o['sc6']} | {o['both_rev_sc6']} | {o['resample_any']} | {f['none_correct']} of {f['fixes']} |")
(OUT / "tables.md").write_text("\n".join(md) + "\n")
print("wrote", len(list(OUT.glob("*.pdf"))), "figures;", "valid resplits:",
      {"_".join(s): R[s]["E4b_crc_vs_naive"]["0.05"]["n_valid_resplits"] for s in SETTINGS})
