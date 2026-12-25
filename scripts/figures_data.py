"""Two tabulations the figures need that analysis.json does not store: revision fix rate by
S-alt, and keep-initial accuracy over the resplits. Checks that it reproduces analysis.json first.

    python scripts/figures_data.py --model llama --dataset math
"""
import argparse
import json

import numpy as np

from crcsc import paths
from crcsc.analysis import agreement_bins, transitions, wilson, _summ
from crcsc.evaluate import split_indices
from crcsc.label import build_outcomes
from crcsc.scores import ScoreInput, largest_alt_cluster

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--dataset", required=True)
ap.add_argument("--processes", type=int, default=2)
a = ap.parse_args()

name = f"{a.model}_{a.dataset}"
frozen = json.loads((paths.RESULTS / "pool" / name / "analysis.json").read_text())
rows = build_outcomes(a.model, a.dataset, paths.GEN, split="pool", processes=a.processes)

E1, bins = transitions(rows), agreement_bins(rows)
assert E1["raw"] == frozen["E1_transitions"]["raw"] and E1["fallback"] == frozen["E1_transitions"]["fallback"]
for key in ("by_agree_y0", "by_n_correct_samples (analysis only)"):
    for b, v in bins[key].items():
        fz = frozen["E2b_agreement_bins"][key][b]
        assert (v["n"], v["fixed"]) == (fz["n"], fz["fixed"]), (name, key, b)
r0 = np.array([r["r0"] for r in rows])
_, test = split_indices(len(rows), 0)
assert np.isclose(r0[test].mean(), frozen["baselines"]["keep_initial"]["accuracy"])

by_alt = {}
wrong = [r for r in rows if not r["r0"]]
for b in range(6):
    g = [r for r in wrong if largest_alt_cluster(ScoreInput(r)) == b]
    k = sum(r["r1"] for r in g)
    by_alt[str(b)] = {"n": len(g), "fixed": k, "rate": k / len(g) if g else None, "ci": wilson(k, len(g)) if g else None}
assert sum(v["n"] for v in by_alt.values()) == len(wrong)
out = {"fix_rate_by_s_alt_x5": by_alt,
       "keep_initial_resplit_accuracy": _summ([r0[split_indices(len(rows), k)[1]].mean() for k in range(100)])}
p = paths.RESULTS / "figures" / "data" / f"{name}.json"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(json.dumps(out, indent=1))
print("OK", name, {b: f"{v['fixed']}/{v['n']}" for b, v in by_alt.items()}, out["keep_initial_resplit_accuracy"])
