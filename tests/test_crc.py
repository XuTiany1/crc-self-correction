"""CRC thresholds, the coverage guarantee on synthetic data, metrics and AUROC."""
import numpy as np
import pytest
from sklearn.metrics import roc_auc_score

from crcsc.crc import crc_threshold, naive_threshold, acc_tuned_threshold, accept, is_nonbinding
from crcsc.evaluate import metrics, auroc, three_aurocs, calibrate, resplit_eval, random_gate


def _candidates(s):
    return np.concatenate([[-np.inf], np.unique(s), [np.inf]])


def brute_crc(s, broke, alpha):
    n = len(s)
    for lam in _candidates(s):                       # ascending: first feasible = infimum
        if ((s > lam) & broke).sum() + 1 <= alpha * (n + 1) + 1e-12:
            return lam
    return np.inf


def brute_naive(s, broke, alpha):
    n = len(s)
    if n == 0:
        return np.inf
    for lam in _candidates(s):
        if ((s > lam) & broke).sum() <= alpha * n + 1e-12:
            return lam
    return np.inf


def brute_acc(s, r0, rc, lam_crc):
    best, best_lam = -1, None
    for lam in _candidates(s):
        if lam < lam_crc:
            continue
        acc = np.where(s > lam, rc, r0).mean()
        if acc >= best - 1e-12:                      # ties -> larger lambda
            best, best_lam = max(acc, best), lam
    return best_lam


def _data(rng, n, ties):
    s = rng.normal(size=n)
    if ties:
        s = np.round(s * rng.integers(1, 4)) / 2     # heavy ties
    broke = rng.random(n) < rng.uniform(0, 0.6)
    return s, broke


@pytest.mark.parametrize("ties", [False, True])
def test_crc_matches_bruteforce(ties):
    rng = np.random.default_rng(0)
    for _ in range(1000):
        n = int(rng.integers(0, 60))
        s, broke = _data(rng, n, ties)
        alpha = float(rng.choice([0.01, 0.05, 0.1, 0.2, 0.5]))
        assert crc_threshold(s, broke, alpha) == brute_crc(s, broke, alpha)
        assert naive_threshold(s, broke, alpha) == brute_naive(s, broke, alpha)


def test_acc_tuned_matches_bruteforce_and_is_safe():
    rng = np.random.default_rng(1)
    for _ in range(500):
        n = int(rng.integers(1, 60))
        s = np.round(rng.normal(size=n) * 2) / 2
        r0 = (rng.random(n) < 0.5).astype(int)
        rc = (rng.random(n) < 0.5).astype(int)
        alpha = float(rng.choice([0.05, 0.1, 0.3]))
        c = r0 == 1
        lam = crc_threshold(s[c], rc[c] == 0, alpha)
        lam_acc = acc_tuned_threshold(s, r0, rc, lam)
        assert lam_acc >= lam
        assert lam_acc == brute_acc(s, r0, rc, lam)
        # calibration loss at the tuned threshold is no larger, problem by problem
        assert np.all((s[c] > lam_acc) <= (s[c] > lam))


def test_edge_cases():
    assert crc_threshold([], [], 0.1) == np.inf                       # k_max < 0
    assert crc_threshold([1, 2, 3], [1, 1, 1], 0.1) == np.inf         # n=3: k_max < 0
    assert crc_threshold(np.arange(100), np.zeros(100), 0.05) == -np.inf  # no regressions
    s = np.ones(50)
    assert crc_threshold(s, np.r_[np.ones(10), np.zeros(40)], 0.05) == 1.0  # all tied -> reject all
    assert not accept(s, 1.0).any()
    assert accept([1, 2], -np.inf).all() and not accept([1, 2], np.inf).any()
    assert is_nonbinding(np.zeros(100), 0.05) and not is_nonbinding(np.r_[np.ones(10), np.zeros(90)], 0.05)


@pytest.mark.parametrize("alpha,n_c,ties", [(0.01, 1000, False), (0.05, 50, False), (0.05, 1000, False),
                                            (0.1, 50, False), (0.1, 1000, False), (0.05, 200, True)])
def test_crc_guarantee_iid(alpha, n_c, ties):
    """Fresh i.i.d. initially-correct calibration and test problems: E[test harm] <= alpha,
    and (continuous scores) not overly conservative: >= alpha - 1/(n_c+1)."""
    rng = np.random.default_rng(int(alpha * 1000) + n_c)
    trials, m = 10_000, 200
    harms = np.empty(trials)
    for t in range(trials):
        s = rng.normal(size=n_c + m)
        if ties:
            s = np.round(s * 2) / 2
        broke = rng.random(n_c + m) < 1 / (1 + np.exp(-(s - 1)))     # higher score -> more risky
        lam = crc_threshold(s[:n_c], broke[:n_c], alpha)
        harms[t] = ((s[n_c:] > lam) & broke[n_c:]).mean()
    mean, se = harms.mean(), harms.std() / np.sqrt(trials)
    assert mean <= alpha + 3 * se, (mean, se)
    if not ties:
        assert mean >= alpha - 1 / (n_c + 1) - 3 * se, (mean, se)


def test_naive_violates_at_small_n():
    """Sanity for E4b: without +1, mean harm exceeds alpha at small n_c."""
    rng = np.random.default_rng(7)
    alpha, n_c, trials, m = 0.1, 30, 20_000, 100
    h = np.empty(trials)
    for t in range(trials):
        s = rng.normal(size=n_c + m)
        broke = rng.random(n_c + m) < 0.3
        lam = naive_threshold(s[:n_c], broke[:n_c], alpha)
        h[t] = ((s[n_c:] > lam) & broke[n_c:]).mean()
    assert h.mean() > alpha


def test_resplit_fixed_pool():
    """Random 50/50 resplits of a fixed pool: mean harm on test ≈ <= alpha (small drift allowed)."""
    rng = np.random.default_rng(3)
    N = 4000
    r0 = (rng.random(N) < 0.5).astype(int)
    s = rng.normal(size=N)
    rc = np.where(r0 == 1, (rng.random(N) > 1 / (1 + np.exp(-(s - 0.5)))), rng.random(N) < 0.2).astype(int)
    for alpha in (0.02, 0.05, 0.1):
        res = resplit_eval(s, r0, rc, alpha, n_resplits=200)
        assert np.mean([r["harm"] for r in res["crc"]]) <= alpha + 0.005
        assert all(r["threshold"] <= q["threshold"] for r, q in zip(res["crc"], res["crc_acc"]))


def test_metrics_identity_and_values():
    rng = np.random.default_rng(4)
    for _ in range(200):
        n = 50
        r0, rc, A = (rng.random((3, n)) < 0.5).astype(int)
        m = metrics(A, r0, rc)                       # asserts the accuracy identity internally
        assert np.isclose(m["accuracy"], np.where(A == 1, rc, r0).mean())
    m = metrics([1, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1])
    assert m["harm"] == 0.5 and m["gain_retention"] == 0.5 and m["acceptance"] == 0.5


def test_auroc_matches_sklearn_with_ties():
    rng = np.random.default_rng(5)
    for _ in range(300):
        n = int(rng.integers(2, 80))
        y = rng.random(n) < 0.4
        s = np.round(rng.normal(size=n) * rng.integers(1, 4)) / 2
        if y.all() or (~y).all():
            assert np.isnan(auroc(y, s))
            continue
        assert np.isclose(auroc(y, s), roc_auc_score(y, s))


def test_three_aurocs_and_random_gate():
    r0 = np.array([1, 1, 0, 0, 0, 1])
    rc = np.array([1, 0, 1, 0, 1, 0])
    s = np.array([0.1, 0.2, 0.9, 0.3, 0.8, 0.0])
    a = three_aurocs(s, r0, rc)
    assert a["gate"] == 1.0 and a["n_flip"] == 4 and a["n_fixed"] == 2
    rg = random_gate(np.r_[np.ones(500), np.zeros(500)], np.r_[np.zeros(500), np.ones(500)], 0.3)
    assert abs(rg["harm"] - 0.3) < 0.02 and abs(rg["gain_retention"] - 0.3) < 0.02


def test_calibrate_flags():
    s = np.arange(10, dtype=float)
    th = calibrate(s, np.ones(10, int), np.ones(10, int), 0.1)
    assert th["crc"] == -np.inf and th["nonbinding"] and th["n_c"] == 10
