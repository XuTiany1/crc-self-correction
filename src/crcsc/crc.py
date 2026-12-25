"""Thresholds for a gate that accepts a candidate answer iff score > threshold.

Calibration uses only problems whose initial answer is correct; broke[i] = 1 if the candidate is
wrong there. np.inf = never accept, -np.inf = always accept.
"""
from __future__ import annotations
import numpy as np


def crc_threshold(scores, broke, alpha: float) -> float:
    """Conformal risk control.
    λ̂ = inf{λ : (Σ_i 1[s_i > λ] broke_i + 1) / (n + 1) <= α}."""
    scores, broke = np.asarray(scores, float), np.asarray(broke, bool)
    n = len(scores)
    k_max = int(np.floor(alpha * (n + 1) - 1 + 1e-12))
    if k_max < 0:
        return np.inf
    bad = np.sort(scores[broke])[::-1]          # descending
    if len(bad) <= k_max:
        return -np.inf
    return float(bad[k_max])                    # the (k_max+1)-th largest


def naive_threshold(scores, broke, alpha: float) -> float:
    """Ordinary validation tuning without the +1 correction:
    λ = inf{λ : Σ_i 1[s_i > λ] broke_i / n <= α}."""
    scores, broke = np.asarray(scores, float), np.asarray(broke, bool)
    n = len(scores)
    if n == 0:
        return np.inf
    k_max = int(np.floor(alpha * n + 1e-12))
    bad = np.sort(scores[broke])[::-1]
    if len(bad) <= k_max:
        return -np.inf
    return float(bad[k_max])


def acc_tuned_threshold(scores_all, r0_all, rc_all, lam_crc: float) -> float:
    """CRC + accuracy tuning: argmax over λ >= λ̂ of calibration accuracy, using all calibration
    problems (gains and regressions both count). rc = candidate correct. Ties go to the larger λ
    (fewer acceptances). Loss is non-increasing in λ per problem, so the guarantee is kept."""
    s = np.asarray(scores_all, float)
    r0 = np.asarray(r0_all, float)
    rc = np.asarray(rc_all, float)
    if lam_crc == np.inf or len(s) == 0:
        return np.inf
    cand = np.unique(s[s >= lam_crc]) if np.isfinite(lam_crc) else np.unique(s)
    cand = np.concatenate([[lam_crc], cand, [np.inf]])
    cand = np.unique(cand)                      # sorted ascending, -inf first if present
    # accuracy(λ) = mean(r0) + mean((rc - r0) * 1[s > λ]); vectorized over candidates
    delta = rc - r0
    order = np.argsort(s)
    s_sorted, d_sorted = s[order], delta[order]
    suffix = np.concatenate([np.cumsum(d_sorted[::-1])[::-1], [0.0]])  # sum of delta for idx >= j
    j = np.searchsorted(s_sorted, cand, side="right")                    # first idx with s > λ
    gain = suffix[j]
    best = gain.max()
    lam = float(cand[np.flatnonzero(gain >= best - 1e-12)[-1]])
    if lam < lam_crc:                           # enforced: tuning may only make the gate stricter
        raise AssertionError(f"tuned threshold {lam} < CRC threshold {lam_crc}")
    return lam


def accept(scores, lam: float) -> np.ndarray:
    return np.asarray(scores, float) > lam


def is_nonbinding(broke, alpha: float) -> bool:
    """The calibrated gate accepts every candidate: (K(-inf) + 1) / (n + 1) <= alpha."""
    broke = np.asarray(broke, bool)
    return (broke.sum() + 1) / (len(broke) + 1) <= alpha
