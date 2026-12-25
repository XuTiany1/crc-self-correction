"""Metrics, AUROC and calibration/test resplits for a gated replacement policy. Pure numpy.

Notation per problem: r0 = initial answer correct, rc = candidate correct, s = score,
A = 1 if the candidate is accepted. gain b = (1-r0) rc, regression g = r0 (1-rc).
"""
from __future__ import annotations
import numpy as np

from crcsc.crc import crc_threshold, naive_threshold, acc_tuned_threshold, accept, is_nonbinding


def metrics(A, r0, rc, cost: float | None = None, changed=None) -> dict:
    """changed: candidate differs from y0; adds the acceptance rate among those problems."""
    A, r0, rc = (np.asarray(x, float) for x in (A, r0, rc))
    n = len(A)
    b = (1 - r0) * rc
    g = r0 * (1 - rc)
    acc = float(np.mean(A * rc + (1 - A) * r0))
    out = {
        "n": n,
        "accuracy": acc,
        "accuracy_initial": float(r0.mean()),
        "harm": float((A * g).sum() / r0.sum()) if r0.sum() else float("nan"),
        "gain_retention": float((A * b).sum() / b.sum()) if b.sum() else float("nan"),
        "acceptance": float(A.mean()),
        "net_gain": float(np.mean(A * (b - g))),
        "n_gain_kept": int((A * b).sum()), "n_gain": int(b.sum()),
        "n_reg_kept": int((A * g).sum()), "n_reg": int(g.sum()), "n_r0": int(r0.sum()),
    }
    # acc(gated) = acc(initial) + mean(A b) - mean(A g)
    assert abs(acc - (r0.mean() + np.mean(A * b) - np.mean(A * g))) < 1e-9
    if changed is not None:
        ch = np.asarray(changed, bool)
        out["acceptance_changed"] = float(A[ch].mean()) if ch.any() else float("nan")
        out["n_changed"] = int(ch.sum())
    if cost is not None:
        out["cost"] = cost
    return out


def auroc(y, s) -> float:
    """Mann–Whitney AUROC with ties counted 1/2; nan if one class is empty."""
    y = np.asarray(y, bool)
    s = np.asarray(s, float)
    n1, n0 = y.sum(), (~y).sum()
    if n1 == 0 or n0 == 0:
        return float("nan")
    order = np.argsort(s, kind="mergesort")
    ranks = np.empty(len(s))
    s_sorted = s[order]
    # average ranks for ties
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s_sorted[j + 1] == s_sorted[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return float((ranks[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def three_aurocs(s, r0, rc) -> dict:
    """detection: all problems, positive = initial wrong; correctability: initially wrong,
    positive = candidate correct; gate: correctness changed, positive = gain."""
    s, r0, rc = np.asarray(s, float), np.asarray(r0, int), np.asarray(rc, int)
    wrong = r0 == 0
    flip = r0 != rc
    return {
        "detection": auroc(r0 == 0, s),
        "correctability": auroc(rc[wrong] == 1, s[wrong]),
        "gate": auroc(rc[flip] == 1, s[flip]),
        "n_wrong": int(wrong.sum()), "n_fixed": int((wrong & (rc == 1)).sum()), "n_flip": int(flip.sum()),
    }


def calibrate(s, r0, rc, alpha: float) -> dict:
    """Thresholds from a calibration set (all problems; CRC uses the initially-correct ones)."""
    s, r0, rc = np.asarray(s, float), np.asarray(r0, int), np.asarray(rc, int)
    c = r0 == 1
    broke = rc[c] == 0
    lam = crc_threshold(s[c], broke, alpha)
    return {
        "crc": lam,
        "crc_acc": acc_tuned_threshold(s, r0, rc, lam),
        "naive": naive_threshold(s[c], broke, alpha),
        "nonbinding": bool(is_nonbinding(broke, alpha)),
        "n_c": int(c.sum()),
    }


def split_indices(n: int, seed: int, frac_cal: float = 0.5) -> tuple[np.ndarray, np.ndarray]:
    perm = np.random.default_rng(seed).permutation(n)
    k = int(round(frac_cal * n))
    return np.sort(perm[:k]), np.sort(perm[k:])


def resplit_eval(s, r0, rc, alpha: float, n_resplits: int = 100, seed0: int = 0,
                 methods=("crc", "crc_acc", "naive")) -> dict[str, list[dict]]:
    """Calibrate on a random half, evaluate on the other half, n_resplits times."""
    s, r0, rc = np.asarray(s, float), np.asarray(r0, int), np.asarray(rc, int)
    out = {m: [] for m in methods}
    for k in range(n_resplits):
        cal, test = split_indices(len(s), seed0 + k)
        th = calibrate(s[cal], r0[cal], rc[cal], alpha)
        for m in methods:
            res = metrics(accept(s[test], th[m]), r0[test], rc[test])
            res.update(threshold=th[m], nonbinding=th["nonbinding"], n_c=th["n_c"])
            out[m].append(res)
    return out


def random_gate(r0, rc, p: float, n_seeds: int = 200, seed0: int = 0) -> dict:
    """Accept each problem independently with probability p; metrics averaged over seeds."""
    r0, rc = np.asarray(r0, int), np.asarray(rc, int)
    rows = [metrics(np.random.default_rng(seed0 + k).random(len(r0)) < p, r0, rc) for k in range(n_seeds)]
    keys = ("accuracy", "harm", "gain_retention", "acceptance", "net_gain")
    return {k: float(np.nanmean([r[k] for r in rows])) for k in keys}
