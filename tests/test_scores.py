"""Scores never read reference-derived fields; S-alt cluster logic."""
import pytest
from crcsc.scores import ScoreInput, ALL, FORBIDDEN, largest_alt_cluster, compute


def row(samples, agree0, pairs, **kw):
    base = dict(sample_answers=samples, sample_agree_y0=agree0, sample_agree_y1=[0] * 5,
                sample_pair_same=pairs, n_agree_y0=sum(agree0), n_agree_y1=0,
                initial_mean_nll=0.3, revised_mean_nll=0.2,
                reference="SECRET", r0=1, r1=0, gain=0, regression=1, sample_correct=[1] * 5)
    base.update(kw)
    return base


def pairs_from_groups(groups):
    """groups: list of group labels per sample (None = no answer)."""
    return [int(groups[i] is not None and groups[i] == groups[j]) for i in range(5) for j in range(i + 1, 5)]


def test_forbidden_keys_raise():
    v = ScoreInput(row(["1"] * 5, [1] * 5, pairs_from_groups(["a"] * 5)))
    for k in FORBIDDEN:
        with pytest.raises(KeyError):
            v[k]
    assert all(k not in v for k in FORBIDDEN)


def test_all_scores_run_without_reference():
    r = row(["1", "2", "2", None, "3"], [1, 0, 0, 0, 0], pairs_from_groups(["a", "b", "b", None, "c"]))
    out = compute([r])
    assert set(out) == set(ALL)


@pytest.mark.parametrize("groups,agree0,expected", [
    (["a", "b", "b", "b", "c"], [1, 0, 0, 0, 0], 3),   # three agree on an alternative
    (["a", "a", "a", "a", "a"], [1, 1, 1, 1, 1], 0),   # all agree with y0
    (["b", "c", "d", "e", "f"], [0, 0, 0, 0, 0], 1),   # scattered
    ([None, None, "b", "b", None], [0, 0, 0, 0, 0], 2),  # no-answer samples ignored
])
def test_largest_alt_cluster(groups, agree0, expected):
    samples = [g for g in groups]
    assert largest_alt_cluster(ScoreInput(row(samples, agree0, pairs_from_groups(groups)))) == expected


import numpy as np
from crcsc.scores import TIE, TIE_MARGIN, ecdf


def test_tiebreak_scales_never_reorder():
    votes = np.arange(-5, 6) / 5
    assert np.all(np.diff(votes) > TIE)
    assert np.all(np.diff(np.arange(-4, 5) / 4) > TIE)
    margins = sorted({a / n for n in range(1, 8) for a in range(0, n + 1)})
    assert np.min(np.diff(margins)) > TIE_MARGIN


def test_ecdf():
    ref = np.array([0.1, 0.2, 0.3, 0.4])
    assert ecdf([0.05, 0.2, 0.35, 1.0], ref).tolist() == [0.0, 0.5, 0.75, 1.0]
