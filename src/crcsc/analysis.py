"""Full analysis for one (model, dataset) from the labelled outcome rows (numpy only).

Each (policy, score) gate is calibrated and reported on its own; nothing selects a policy or a
score on calibration data.
"""
from __future__ import annotations
import math
from collections import Counter

import numpy as np

from crcsc.crc import accept
from crcsc.evaluate import (metrics, three_aurocs, calibrate, split_indices, random_gate)
from crcsc.policies import POLICIES, policy_table, candidate_tokens
from crcsc.scores import policy_scores, PRIMARY

ALPHAS = (0.01, 0.02, 0.05, 0.10)
E4B_ALPHAS = (0.01, 0.02, 0.05)
RESAMPLE = tuple(f"resample_{k}" for k in range(5))


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def _mean_dicts(ds: list[dict]) -> dict:
    keys = [k for k, v in ds[0].items() if isinstance(v, (int, float, np.floating)) and not isinstance(v, bool)]
    return {k: float(np.nanmean([d[k] for d in ds])) for k in keys}


def _summ(vals) -> dict:
    v = np.asarray([x for x in vals if x == x], float)
    if len(v) == 0:
        return {"mean": float("nan"), "p5": float("nan"), "p95": float("nan")}
    return {"mean": float(v.mean()), "p5": float(np.percentile(v, 5)), "p95": float(np.percentile(v, 95))}


def deployment_generations(policy: str, score: str, acceptance: float) -> float:
    """Generations per problem at deployment."""
    if policy == "revision":
        if score == "S-nll":
            return 1 + acceptance                 # revision generated only if the gate says yes
        if score in ("S-sc0", "S-alt"):
            return 6 + acceptance
        if score in ("S-conf", "S-nll1"):
            return 2
        return 7                                  # needs both the revision and the samples
    if policy in RESAMPLE:
        if score == "S-nll":
            return 1 + acceptance
        return 6                                  # sample-based scores need all 5 samples
    return {"sc6": 6, "vote7": 7}[policy]


def transitions(rows: list[dict]) -> dict:
    def T(r1key):
        c = Counter(("R" if r["r0"] else "W") + ("R" if r[r1key] else "W") for r in rows)
        return {k: c.get(k, 0) for k in ("RR", "RW", "WR", "WW")}
    n = len(rows)
    raw, eff = T("r1_raw"), T("r1")
    n_r0 = raw["RR"] + raw["RW"]
    return {
        "n": n, "raw": raw, "fallback": eff,
        "acc_initial": n_r0 / n,
        "acc_revised_raw": (raw["RR"] + raw["WR"]) / n, "acc_revised_fallback": (eff["RR"] + eff["WR"]) / n,
        "harm_raw": raw["RW"] / max(1, n_r0), "harm_fallback": eff["RW"] / max(1, n_r0),
        "answer_changed_raw": sum(r["answer_changed_raw"] for r in rows) / n,
        "answer_changed_fallback": sum(r["answer_changed"] for r in rows) / n,
        "fallback_rate": sum(r["revision_fallback"] for r in rows) / n,
        "initial_truncated": sum(r["initial_finish"] == "length" for r in rows) / n,
        "revision_truncated": sum(r["revised_finish"] == "length" for r in rows) / n,
        "revision_truncated_loop": sum(r["revised_finish"] == "length" and r["revised_loop"] for r in rows) / n,
        "regressions_format_failure": sum(r["regression_raw"] and r["revised_answer_raw"] is None for r in rows),
        "regressions_raw": raw["RW"],
    }


def gate_policy(rows, policy, params, alphas=ALPHAS, n_resplits=100, fixed_seed=0) -> dict:
    t = policy_table(rows, policy)
    S = policy_scores(rows, policy, params)
    r0, rc, ch = t["r0"], t["rc"], t["changed"]
    cal, test = split_indices(len(r0), fixed_seed)

    def reference_gates(idx):
        """Ungated and oracle on a given index set."""
        return {"ungated": metrics(np.ones(len(idx)), r0[idx], rc[idx], changed=ch[idx]),
                "oracle": metrics((1 - r0[idx]) * rc[idx], r0[idx], rc[idx], changed=ch[idx])}
    full, fixed = reference_gates(np.arange(len(r0))), reference_gates(test)
    ref_reps = [reference_gates(split_indices(len(r0), fixed_seed + k)[1]) for k in range(n_resplits)]
    keys = ("harm", "gain_retention", "accuracy", "acceptance", "acceptance_changed")
    out = {
        "policy": policy,
        # same test problems as the gated methods; *_full_set are extras, not comparable with them
        "ungated": fixed["ungated"], "oracle": fixed["oracle"],
        "ungated_full_set": full["ungated"], "oracle_full_set": full["oracle"],
        "resplits_reference": {g: {key: _summ([d[g][key] for d in ref_reps]) for key in keys}
                               for g in ("ungated", "oracle")},
        "aurocs": {name: three_aurocs(s, r0, rc) for name, s in S.items()},
        "fixed_split": {}, "resplits": {},
    }
    for name, s in S.items():
        out["fixed_split"][name], out["resplits"][name] = {}, {}
        for a in alphas:
            th = calibrate(s[cal], r0[cal], rc[cal], a)
            cell = {"nonbinding": th["nonbinding"], "n_c": th["n_c"]}
            for m in ("crc", "crc_acc", "naive"):
                res = metrics(accept(s[test], th[m]), r0[test], rc[test], changed=ch[test])
                res["threshold"] = th[m]
                res["generations"] = deployment_generations(policy, name, res["acceptance"])
                cell[m] = res
            cell["random_matched"] = random_gate(r0[test], rc[test], cell["crc"]["acceptance"])
            out["fixed_split"][name][str(a)] = cell
            # E4 validity over resplits
            reps = {m: [] for m in ("crc", "crc_acc", "naive")}
            for k in range(n_resplits):
                c2, t2 = split_indices(len(r0), fixed_seed + k)
                th2 = calibrate(s[c2], r0[c2], rc[c2], a)
                for m in reps:
                    reps[m].append(metrics(accept(s[t2], th2[m]), r0[t2], rc[t2], changed=ch[t2]))
            out["resplits"][name][str(a)] = {
                m: {key: _summ([d[key] for d in v]) for key in keys}
                for m, v in reps.items()}
    return out


def average_resample(res_by_k: list[dict]) -> dict:
    """Average the 5 separate resample experiments (each calibrated on its own)."""
    out = {"policy": "resample (mean of 5 separate experiments)",
           **{g: _mean_dicts([r[g] for r in res_by_k])
              for g in ("ungated", "oracle", "ungated_full_set", "oracle_full_set")},
           "aurocs": {}, "fixed_split": {}, "resplits": {}}
    out["resplits_reference"] = {g: {key: _mean_dicts([r["resplits_reference"][g][key] for r in res_by_k])
                                     for key in v} for g, v in res_by_k[0]["resplits_reference"].items()}
    for name in res_by_k[0]["aurocs"]:
        out["aurocs"][name] = _mean_dicts([r["aurocs"][name] for r in res_by_k])
        # mean, p5 and p95 are each averaged over the 5 experiments
        out["resplits"][name] = {
            a: {m: {key: _mean_dicts([r["resplits"][name][a][m][key] for r in res_by_k]) for key in v}
                for m, v in by_m.items()}
            for a, by_m in res_by_k[0]["resplits"][name].items()}
        out["fixed_split"][name] = {}
        for a in res_by_k[0]["fixed_split"][name]:
            cells = [r["fixed_split"][name][a] for r in res_by_k]
            out["fixed_split"][name][a] = {m: _mean_dicts([c[m] for c in cells])
                                           for m in ("crc", "crc_acc", "naive", "random_matched")}
            out["fixed_split"][name][a]["nonbinding_count"] = sum(c["nonbinding"] for c in cells)
    return out


def crc_vs_naive(rows, params, policy="revision", score=None, alpha=0.05,
                 sizes=(50, 100, 200, 500, 1000), n_resplits=100) -> dict:
    from crcsc.crc import crc_threshold, naive_threshold
    score = score or PRIMARY[policy]
    t = policy_table(rows, policy)
    s = policy_scores(rows, policy, params)[score]
    r0, rc = t["r0"], t["rc"]
    out = {"policy": policy, "score": score, "alpha": alpha, "n_resplits": n_resplits,
           "by_n_c": {}, "n_valid_resplits": {}}
    for n_c in sizes:
        res = {"crc": [], "naive": []}
        for k in range(n_resplits):
            cal, test = split_indices(len(r0), k)
            cidx = cal[r0[cal] == 1]
            if len(cidx) < n_c:
                continue                       # this split is too small; later ones may not be
            sub = np.random.default_rng(10_000 + k).choice(cidx, n_c, replace=False)
            broke = rc[sub] == 0
            for m, f in (("crc", crc_threshold), ("naive", naive_threshold)):
                res[m].append(metrics(accept(s[test], f(s[sub], broke, alpha)), r0[test], rc[test]))
        out["n_valid_resplits"][str(n_c)] = len(res["crc"])
        if res["crc"]:
            out["by_n_c"][str(n_c)] = {m: {key: _summ([d[key] for d in v]) for key in ("harm", "gain_retention")}
                                       for m, v in res.items()}
    return out


def agreement_bins(rows) -> dict:
    """Among initially-wrong problems: revision fix rate by # samples agreeing with y0 (0..5),
    pooled and by MATH level; plus the analysis-only table by # correct samples."""
    wrong = [r for r in rows if not r["r0"]]
    def bins(key_fn, subset):
        out = {}
        for b in range(6):
            g = [r for r in subset if key_fn(r) == b]
            k = sum(r["r1"] for r in g)
            out[str(b)] = {"n": len(g), "fixed": k, "rate": k / len(g) if g else float("nan"), "ci": wilson(k, len(g))}
        return out
    res = {"by_agree_y0": bins(lambda r: r["n_agree_y0"], wrong),
           "by_n_correct_samples (analysis only)": bins(lambda r: sum(r["sample_correct"]), wrong)}
    levels = sorted({r.get("level") for r in rows if r.get("level") is not None})
    if levels:
        res["by_agree_y0_per_level"] = {str(L): bins(lambda r: r["n_agree_y0"], [r for r in wrong if r.get("level") == L])
                                        for L in levels}
    return res


def by_group(rows, key: str) -> dict:
    out = {}
    for gval in sorted({r.get(key) for r in rows if r.get(key) is not None}, key=str):
        g = [r for r in rows if r.get(key) == gval]
        wrong = [r for r in g if not r["r0"]]
        right = [r for r in g if r["r0"]]
        out[str(gval)] = {
            "n": len(g), "acc_initial": len(right) / len(g),
            "fix_rate": sum(r["r1"] for r in wrong) / len(wrong) if wrong else float("nan"),
            "break_rate": sum(1 - r["r1"] for r in right) / len(right) if right else float("nan"),
            "high_agreement_error_share": sum(r["n_agree_y0"] >= 4 for r in wrong) / len(wrong) if wrong else float("nan"),
        }
    return out


def ranking_vs_tail(gate_res: dict, alphas=(0.01, 0.02, 0.05)) -> dict:
    """E2c: order of scores by gate AUROC vs by gain retention at small alpha (fixed split, plain CRC)."""
    names = list(gate_res["aurocs"])
    auc = {n: gate_res["aurocs"][n]["gate"] for n in names}
    out = {"gate_auroc": auc, "flips": {}}
    for a in alphas:
        gr = {n: gate_res["fixed_split"][n][str(a)]["crc"]["gain_retention"] for n in names}
        flips = [(x, y) for i, x in enumerate(names) for y in names[i + 1:]
                 if (auc[x] - auc[y]) * (gr[x] - gr[y]) < 0]
        out["flips"][str(a)] = {"gain_retention": gr, "flipped_pairs": flips}
    return out


def diagnostics(rows, policies_res: dict) -> dict:
    n = len(rows)
    rev = policy_table(rows, "revision")
    sc6 = policy_table(rows, "sc6")
    rs = [policy_table(rows, p) for p in RESAMPLE]
    gain = lambda t: set(np.flatnonzero((1 - t["r0"]) * t["rc"]))
    g_rev, g_sc = gain(rev), gain(sc6)
    g_rs = set().union(*[gain(t) for t in rs])
    fixes = [r for r in rows if not r["r0"] and r["r1"]]
    none_correct = [r for r in fixes if sum(r["sample_correct"]) == 0]
    changed_rev = [r for r, it in zip(rows, rev["items"]) if it == "y1" and r["answer_changed"]]
    def top_alt_match(r):
        from crcsc.policies import clusters, _same
        from crcsc.scores import ScoreInput
        x = ScoreInput(r)
        cl = [c for c in clusters(x, [("s", i) for i in range(len(r["sample_answers"]))])
              if not any(x["sample_agree_y0"][it[1]] for it in c)]
        if not cl:
            return False
        top = max(cl, key=len)
        return _same(x, "y1", top[0])
    noloop = [r for r in rows if not r["initial_loop"]]
    both = [r for r in rows if r["initial_answer"] is not None and r["revised_answer_raw"] is not None]
    def ungated_by(subset):
        return {p: metrics(np.ones(len(subset)), *(lambda t: (t["r0"], t["rc"]))(policy_table(subset, p)))
                for p in ("revision", "sc6", "vote7")} if subset else {}
    # S-conf sanity: correlation with log length ratio and a "copies y0" indicator
    def copies(r, n_=8, thr=0.5):
        a, b = r["initial_text_tail" if "initial_text" not in r else "initial_text"].split(), \
               r["revised_text_tail" if "revised_text" not in r else "revised_text"].split()
        ga = {tuple(a[i:i + n_]) for i in range(len(a) - n_ + 1)}
        gb = [tuple(b[i:i + n_]) for i in range(len(b) - n_ + 1)]
        return float(bool(gb) and sum(g in ga for g in gb) / len(gb) >= thr)
    conf = np.array([r["initial_mean_nll"] - r["revised_mean_nll"] for r in rows])
    lr = np.array([math.log((r["revised_n_tokens"] + 1) / (r["initial_n_tokens"] + 1)) for r in rows])
    cp = np.array([copies(r) for r in rows])
    corr = lambda a, b: float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else float("nan")
    return {
        "oracle_ceiling_full_set": {p: res["oracle_full_set"]["accuracy"] for p, res in policies_res.items()},
        "recovery_overlap": {"revision": len(g_rev), "sc6": len(g_sc), "both_rev_sc6": len(g_rev & g_sc),
                             "resample_any": len(g_rs), "both_rev_resample_any": len(g_rev & g_rs)},
        "revision_fixes_no_correct_sample": {
            "fixes": len(fixes), "none_correct": len(none_correct),
            "none_correct_y0_extracted": sum(r["initial_answer"] is not None for r in none_correct),
            "none_correct_y0_missing": sum(r["initial_answer"] is None for r in none_correct)},
        "changed_revision_equals_top_alternative": {
            "n_changed": len(changed_rev), "share": float(np.mean([top_alt_match(r) for r in changed_rev])) if changed_rev else float("nan")},
        "ungated_all": ungated_by(rows), "ungated_without_initial_loops": ungated_by(noloop),
        "n_initial_loops": n - len(noloop),
        "sensitivity_both_extracted": {"n": len(both), "transitions": transitions(both) if both else {}},
        "s_conf_sanity": {"corr_with_log_len_ratio": corr(conf, lr), "corr_with_copies_y0": corr(conf, cp),
                          "copies_y0_rate": float(cp.mean()),
                          "note": "copies_y0 uses text tails when full texts are absent"},
    }


def run_all(rows: list[dict], params: dict, n_resplits: int = 100, alphas=ALPHAS) -> dict:
    res = {"n": len(rows), "E1_transitions": transitions(rows), "policies": {}}
    for p in POLICIES:
        res["policies"][p] = gate_policy(rows, p, params, alphas=alphas, n_resplits=n_resplits)
    res["policies"]["resample_mean"] = average_resample([res["policies"][p] for p in RESAMPLE])
    tok = lambda p: float(np.mean([candidate_tokens(r, p) for r in rows]))
    res["tokens_per_problem"] = {"initial": float(np.mean([r["initial_n_tokens"] for r in rows])),
                                 **{p: tok(p) for p in ("revision", "resample_0", "sc6", "vote7")}}
    # baselines on the same fixed test half as the gated methods
    _, test = split_indices(len(rows), 0)
    r0, r1 = (np.array([r[k] for r in rows])[test] for k in ("r0", "r1"))
    res["baselines"] = {
        "keep_initial": metrics(np.zeros(len(test)), r0, r1),
        "always_revise": res["policies"]["revision"]["ungated"],
        "vote_heuristic": metrics(policy_scores(rows, "revision", params)["S-vote"][test] > 0, r0, r1),
        "self_consistency_6": res["policies"]["sc6"]["ungated"],
        "majority_7": res["policies"]["vote7"]["ungated"],
        "oracle_revision": res["policies"]["revision"]["oracle"],
    }
    res["E4b_crc_vs_naive"] = {str(al): crc_vs_naive(rows, params, alpha=al, n_resplits=n_resplits) for al in E4B_ALPHAS}
    res["E2b_agreement_bins"] = agreement_bins(rows)
    res["E2c_ranking_vs_tail"] = ranking_vs_tail(res["policies"]["revision"])
    res["E2d_level"] = by_group(rows, "level")
    res["E2d_subject"] = by_group(rows, "subject")
    res["diagnostics"] = diagnostics(rows, {p: res["policies"][p] for p in ("revision", "sc6", "vote7", "resample_mean")})
    return res
