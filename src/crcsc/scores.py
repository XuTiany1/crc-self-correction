"""Gating scores, all oriented so that higher means accept the candidate.

Scores only see a ScoreInput view of each row, which raises on reference-derived keys.
Tie-break variants add 0.19 * ECDF_dev(S-nll), smaller than the 0.2 step of 5-sample votes, so it
only orders ties (vote margins use 0.02 < 1/42).
"""
from __future__ import annotations
import json
import math
from collections.abc import Mapping
from pathlib import Path

import numpy as np

FORBIDDEN = frozenset({"reference", "r0", "r1", "r1_raw", "gain", "regression", "gain_raw",
                       "regression_raw", "sample_correct"})


class ScoreInput(Mapping):
    """Read-only view of an outcome row without reference-derived fields."""
    def __init__(self, row: dict):
        self._d = {k: v for k, v in row.items() if k not in FORBIDDEN}

    def __getitem__(self, k):
        if k in FORBIDDEN:
            raise KeyError(f"score functions may not read '{k}'")
        return self._d[k]

    def __iter__(self):
        return iter(self._d)

    def __len__(self):
        return len(self._d)


def _k(x: ScoreInput) -> int:
    return len(x["sample_answers"])


def largest_alt_cluster(x: ScoreInput) -> int:
    """Size of the largest group of mutually-equivalent sample answers that differ from y0.
    Samples with no answer are ignored. Uses precomputed checker equivalences (no reference)."""
    k = _k(x)
    pair = {}
    idx = 0
    for i in range(k):
        for j in range(i + 1, k):
            pair[(i, j)] = pair[(j, i)] = x["sample_pair_same"][idx]
            idx += 1
    cand = [i for i in range(k) if x["sample_answers"][i] is not None and not x["sample_agree_y0"][i]]
    best = 0
    for i in cand:
        best = max(best, 1 + sum(pair[(i, j)] for j in cand if j != i))
    return best


def s_nll(x):    return x["initial_mean_nll"]                          # unsure about y0 -> revise
def s_sc0(x):    return 1 - x["n_agree_y0"] / _k(x)                    # samples disagree with y0
def s_alt(x):    return largest_alt_cluster(x) / _k(x)                 # consistent alternative to y0
def s_vote(x):   return (x["n_agree_y1"] - x["n_agree_y0"]) / _k(x)
def s_conf(x):   return x["initial_mean_nll"] - x["revised_mean_nll"]
def s_agree1(x): return x["n_agree_y1"] / _k(x)
def s_nll1(x):   return -x["revised_mean_nll"]

PRE = {"S-nll": s_nll, "S-sc0": s_sc0, "S-alt": s_alt}
POST = {"S-vote": s_vote, "S-conf": s_conf, "S-agree1": s_agree1, "S-nll1": s_nll1}
ALL = {**PRE, **POST}
TIE = 0.19          # < 1/5: orders ties of 5-sample counts without changing their order
TIE_MARGIN = 0.02   # < 1/42: smallest gap between distinct vote margins a/n - b/m (n, m <= 7)


def compute(rows: list[dict], fns: dict = ALL) -> dict[str, list[float]]:
    views = [ScoreInput(r) for r in rows]
    return {name: [f(v) for v in views] for name, f in fns.items()}


LEARNED_FEATURES = ("nll0", "nll1", "sc0", "alt", "agree0", "agree1", "vote", "conf", "len_ratio",
                    "initial_truncated", "revised_truncated")


def learned_features(x: ScoreInput) -> list[float]:
    k = _k(x)
    return [x["initial_mean_nll"], x["revised_mean_nll"], s_sc0(x), s_alt(x),
            x["n_agree_y0"] / k, x["n_agree_y1"] / k, s_vote(x), s_conf(x),
            math.log((x["revised_n_tokens"] + 1) / (x["initial_n_tokens"] + 1)),
            float(x["initial_finish"] == "length"), float(x["revised_finish"] == "length")]


def params_path(model: str) -> Path:
    from crcsc import paths
    return paths.RESULTS / "frozen" / f"score_params_{model}.json"


def load_params(model: str, path: Path | None = None) -> dict:
    with open(path or params_path(model)) as f:
        return json.load(f)


def ecdf(values, sorted_ref) -> np.ndarray:
    ref = np.asarray(sorted_ref, float)
    return np.searchsorted(ref, np.asarray(values, float), side="right") / len(ref)


def s_learned(feats: np.ndarray, p: dict) -> np.ndarray:
    z = (feats - np.array(p["mean"])) / np.array(p["std"])
    return 1 / (1 + np.exp(-(z @ np.array(p["coef"]) + p["intercept"])))


def _resample_counts(x: ScoreInput, k: int) -> tuple[int, int]:
    """(# other samples agreeing with sample k, # other samples agreeing with y0), j != k."""
    from crcsc.policies import _same
    n = _k(x)
    if x["sample_answers"][k] is None:
        return 0, 0
    agree_c = sum(_same(x, ("s", k), ("s", j)) for j in range(n)
                  if j != k and x["sample_answers"][j] is not None)
    agree_0 = sum(x["sample_agree_y0"][j] for j in range(n) if j != k)
    return agree_c, agree_0


def policy_scores(rows: list[dict], policy: str, params: dict) -> dict[str, np.ndarray]:
    """All reference-free scores defined for a policy. params: frozen dev parameters."""
    from crcsc.policies import choose
    views = [ScoreInput(r) for r in rows]
    nll_tb = TIE * ecdf([s_nll(v) for v in views], params["nll_ecdf"])
    out = {name: np.array([f(v) for v in views], float) for name, f in PRE.items()}
    if policy == "revision":
        for name, f in POST.items():
            out[name] = np.array([f(v) for v in views], float)
        out["S-vote+nll"] = out["S-vote"] + nll_tb
        out["S-agree1+nll"] = out["S-agree1"] + nll_tb
        if "learned" in params:
            feats = np.array([learned_features(v) for v in views], float)
            out["S-learned"] = s_learned(feats, params["learned"])
    elif policy.startswith("resample_"):
        k = int(policy.split("_")[1])
        n_other = max(1, len(rows[0]["sample_answers"]) - 1) if rows else 1
        cnt = np.array([_resample_counts(v, k) for v in views], float).reshape(-1, 2)
        out["S-vote-k"] = (cnt[:, 0] - cnt[:, 1]) / n_other
        out["S-agree-k"] = cnt[:, 0] / n_other
        out["S-vote-k+nll"] = out["S-vote-k"] + nll_tb
        out["S-agree-k+nll"] = out["S-agree-k"] + nll_tb
    elif policy in ("sc6", "vote7"):
        out["S-margin"] = np.array([choose(v, policy)["margin"] for v in views], float)
        # margins are a/n with n <= 7 items, so distinct margins can differ by only 1/42 ≈ 0.024:
        # use a smaller tie-break scale than TIE
        out["S-margin+nll"] = out["S-margin"] + TIE_MARGIN * ecdf([s_nll(v) for v in views], params["nll_ecdf"])
    else:
        raise ValueError(policy)
    return out


PRIMARY = {"revision": "S-vote+nll", "sc6": "S-margin+nll", "vote7": "S-margin+nll",
           **{f"resample_{k}": "S-vote-k+nll" for k in range(5)}}
