"""Run the analysis for one (model, dataset, split) and write results/<split>/<model>_<dataset>/.

    python scripts/analyze.py --model llama --dataset math --split dev [--params P] [--n-resplits 100]

Score parameters are fitted on MATH dev only (crcsc.fit_dev); --split pool requires the full-dev fit.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from crcsc import paths
from crcsc.analysis import run_all, ALPHAS
from crcsc.label import build_outcomes
from crcsc.scores import load_params, params_path, PRIMARY, PRE

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--dataset", required=True)
ap.add_argument("--split", required=True, choices=["dev", "pool"])
ap.add_argument("--params", default=None, help="score params json (default: results/frozen/score_params_<model>.json)")
ap.add_argument("--params-model", default=None, help="model whose MATH-dev params to use (default: --model)")
ap.add_argument("--n-resplits", type=int, default=100)
ap.add_argument("--tag", default=None, help="output folder under results/ (default: <split>)")
ap.add_argument("--gen-dir", default=None)
ap.add_argument("--processes", type=int, default=4, help="checker worker processes")
a = ap.parse_args()

pmodel = a.params_model or a.model
ppath = Path(a.params) if a.params else params_path(pmodel)
if a.split == "pool" and not ppath.exists():
    raise SystemExit(f"no score params at {ppath}; run crcsc.fit_dev first")
params = load_params(pmodel, ppath)
if a.split == "pool" and (params.get("meta", {}).get("partial", True) or a.params):
    raise SystemExit("the pool needs the full-dev params in results/frozen/, with no --params override")
if ppath.is_relative_to(paths.REPO):
    ppath = ppath.relative_to(paths.REPO)      # reported in the outputs

gen = Path(a.gen_dir) if a.gen_dir else paths.GEN
rows = build_outcomes(a.model, a.dataset, gen, split=a.split, processes=a.processes)
if not rows:
    raise SystemExit("no rows")
res = run_all(rows, params, n_resplits=a.n_resplits)
res["meta"] = {"model": a.model, "dataset": a.dataset, "split": a.split, "params": str(ppath),
               "params_meta": params.get("meta"), "n_resplits": a.n_resplits}

out = paths.RESULTS / (a.tag or a.split) / f"{a.model}_{a.dataset}"
out.mkdir(parents=True, exist_ok=True)


def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if (math.isnan(o) or math.isinf(o)) and not isinstance(o, bool) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


(out / "analysis.json").write_text(json.dumps(clean(res), indent=1))

f = lambda x, d=3: "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"
pc = lambda x: "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:.1f}%"
E1 = res["E1_transitions"]
L = [f"# Analysis: {a.model} × {a.dataset} ({a.split}, n = {res['n']})", "",
     f"Score params: `{ppath}` (fitted on {params.get('meta', {}).get('n_dev_rows', '?')} MATH dev rows of "
     f"{pmodel}, partial = {params.get('meta', {}).get('partial')}). Resplits: {a.n_resplits}.", "",
     "## E1 transitions", "", "| | RR | RW | WR | WW | harm ρ | revised acc |", "|---|---|---|---|---|---|---|",
     f"| raw | {E1['raw']['RR']} | {E1['raw']['RW']} | {E1['raw']['WR']} | {E1['raw']['WW']} | {pc(E1['harm_raw'])} | {pc(E1['acc_revised_raw'])} |",
     f"| fallback | {E1['fallback']['RR']} | {E1['fallback']['RW']} | {E1['fallback']['WR']} | {E1['fallback']['WW']} | {pc(E1['harm_fallback'])} | {pc(E1['acc_revised_fallback'])} |",
     "", f"Initial accuracy {pc(E1['acc_initial'])}; answer changed {pc(E1['answer_changed_fallback'])} "
     f"(raw {pc(E1['answer_changed_raw'])}); revision truncated {pc(E1['revision_truncated'])} "
     f"(loops {pc(E1['revision_truncated_loop'])}); format-failure regressions {E1['regressions_format_failure']}/{E1['regressions_raw']}.", ""]

n_test = res["policies"]["revision"]["ungated"]["n"]
in_sample = a.split == "dev" and a.dataset == "math"      # S-learned was fitted on these rows
tagname = lambda s: s + " (IN-SAMPLE)" if s == "S-learned" and in_sample else s
if in_sample:
    L += ["**S-learned numbers below are in-sample** (fitted on these same MATH dev rows), so they are optimistic. "
          f"Its 5-fold CV AUROC on dev is {f(params.get('learned', {}).get('cv_auroc_mean'), 2)}.", ""]
L += [f"E1, E2, E2b-d and the diagnostics use all {res['n']} problems. The policy, baseline and E3 tables use the "
      f"same fixed test half (n = {n_test}).", ""]
L += ["## Policies, ungated and oracle (fixed test half)", "", "| policy | ungated acc | ungated harm | gains | regressions | oracle acc |",
      "|---|---|---|---|---|---|"]
for p, r in res["policies"].items():
    u = r["ungated"]
    L.append(f"| {p} | {pc(u['accuracy'])} | {pc(u['harm'])} | {f(u['n_gain'], 1)} | {f(u['n_reg'], 1)} | {pc(r['oracle']['accuracy'])} |")

L += ["", "## Baselines (fixed test half)", "", "| method | accuracy | harm | gain ret. | accept (all) |", "|---|---|---|---|---|"]
for k, b in res["baselines"].items():
    L.append(f"| {k} | {pc(b['accuracy'])} | {pc(b['harm'])} | {pc(b['gain_retention'])} | {pc(b['acceptance'])} |")
L += ["", f"## Extra: full set (n = {res['n']}), NOT comparable with the gated tables", "",
      "| policy | ungated acc | ungated harm | oracle acc |", "|---|---|---|---|"]
for p, r in res["policies"].items():
    u = r["ungated_full_set"]
    L.append(f"| {p} | {pc(u['accuracy'])} | {pc(u['harm'])} | {pc(r['oracle_full_set']['accuracy'])} |")

rev = res["policies"]["revision"]
MAIN = ("revision", "resample_mean", "sc6", "vote7")
for p in MAIN:
    L += ["", f"## E2 AUROCs ({p} policy)", "", "| score | family | detection | correctability | gate |", "|---|---|---|---|---|"]
    for name, au in res["policies"][p]["aurocs"].items():
        fam = "pre-revision" if name in PRE else ("post-revision" if p == "revision" else "policy-specific")
        L.append(f"| {tagname(name)} | {fam} | {f(au['detection'], 2)} | {f(au['correctability'], 2)} | {f(au['gate'], 2)} |")

for alpha in map(str, ALPHAS):
    L += ["", f"## E3 gated methods at α = {alpha} (fixed split; test half)", "",
          "| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for p in ("revision", "resample_mean", "sc6", "vote7"):
        for name, cells in res["policies"][p]["fixed_split"].items():
            c = cells[alpha]
            nb = c.get("nonbinding", c.get("nonbinding_count"))
            for m in ("crc", "crc_acc"):
                L.append(f"| {p} | {tagname(name)} | {m} | {pc(c[m]['accuracy'])} | {pc(c[m]['harm'])} | {pc(c[m]['gain_retention'])} | "
                         f"{pc(c[m]['acceptance'])} | {pc(c[m]['acceptance_changed'])} | {f(c[m].get('generations'), 2)} | {nb} |")

L += ["", f"## E4 validity: primary score per policy, over {a.n_resplits} resplits", "",
      "resample_mean averages the 5 separate resample experiments.", "",
      "| policy | score | method | α | mean harm | 5% | 95% | mean gain ret. | mean accuracy |", "|---|---|---|---|---|---|---|---|---|"]
prim = lambda p: PRIMARY["resample_0" if p == "resample_mean" else p]
for p in MAIN:
    for m in ("crc", "crc_acc", "naive"):
        for alpha in map(str, ALPHAS):
            r = res["policies"][p]["resplits"][prim(p)][alpha][m]
            L.append(f"| {p} | {prim(p)} | {m} | {alpha} | {pc(r['harm']['mean'])} | {pc(r['harm']['p5'])} | {pc(r['harm']['p95'])} | "
                     f"{pc(r['gain_retention']['mean'])} | {pc(r['accuracy']['mean'])} |")
    for g in ("ungated", "oracle"):
        r = res["policies"][p]["resplits_reference"][g]
        L.append(f"| {p} | — | {g} | — | {pc(r['harm']['mean'])} | {pc(r['harm']['p5'])} | {pc(r['harm']['p95'])} | "
                 f"{pc(r['gain_retention']['mean'])} | {pc(r['accuracy']['mean'])} |")
L += ["", "### All scores: mean harm / mean gain retention / mean accuracy over resplits", "",
      "| policy | score | method | " + " | ".join(f"α = {x}" for x in ALPHAS) + " |", "|---|---|---|" + "---|" * len(ALPHAS)]
for p in MAIN:
    for name, by_a in res["policies"][p]["resplits"].items():
        for m in ("crc", "crc_acc"):
            L.append(f"| {p} | {tagname(name)} | {m} | " + " | ".join(
                " / ".join(pc(by_a[str(x)][m][key]["mean"]) for key in ("harm", "gain_retention", "accuracy")) for x in ALPHAS) + " |")

for e4b in res["E4b_crc_vs_naive"].values():
    L += ["", f"## E4b CRC vs naive ({e4b['policy']}, {e4b['score']}, α = {e4b['alpha']})", "",
          "| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |", "|---|---|---|---|---|---|"]
    for n_c, n_ok in e4b["n_valid_resplits"].items():
        if n_c not in e4b["by_n_c"]:
            L.append(f"| {n_c} | 0/{e4b['n_resplits']} | — | — | — | — |")
            continue
        r = e4b["by_n_c"][n_c]
        L.append(f"| {n_c} | {n_ok}/{e4b['n_resplits']} | {pc(r['crc']['harm']['mean'])} | {pc(r['naive']['harm']['mean'])} | "
                 f"{pc(r['crc']['gain_retention']['mean'])} | {pc(r['naive']['gain_retention']['mean'])} |")

ab = res["E2b_agreement_bins"]
L += ["", "## E2b revision fix rate among initially-wrong, by # samples agreeing with y0", "",
      "| agree | " + " | ".join(map(str, range(6))) + " |", "|---|" + "---|" * 6]
L.append("| fixed / n | " + " | ".join(f"{v['fixed']}/{v['n']}" for v in ab["by_agree_y0"].values()) + " |")
L.append("| by # correct samples (analysis only) | " + " | ".join(
    f"{v['fixed']}/{v['n']}" for v in ab["by_n_correct_samples (analysis only)"].values()) + " |")

d = res["diagnostics"]
L += ["", "## Diagnostics", "", "```", json.dumps(clean({k: d[k] for k in (
    "recovery_overlap", "revision_fixes_no_correct_sample", "changed_revision_equals_top_alternative",
    "n_initial_loops", "s_conf_sanity")}), indent=1), "```"]
(out / "report.md").write_text("\n".join(L) + "\n")
print(f"wrote {out}/analysis.json and report.md")
