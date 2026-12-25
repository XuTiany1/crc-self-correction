"""Replacement policies: candidate choice, voting and labels."""
from crcsc.policies import choose, vote, candidate_correct, policy_table, clusters, POLICIES
from crcsc.scores import ScoreInput


def make_row(y0, y1_raw, samples, groups, r0=1, r1_raw=0, sample_correct=None):
    """groups: equivalence label per answer: dict answer -> group id (None answers excluded)."""
    g = lambda a: None if a is None else groups[a]
    same = lambda a, b: a is not None and b is not None and g(a) == g(b)
    fallback = y1_raw is None
    y1 = y0 if fallback else y1_raw
    n = len(samples)
    return {
        "initial_answer": y0, "revised_answer_raw": y1_raw, "revised_answer": y1,
        "revision_fallback": int(fallback), "sample_answers": samples,
        "answer_changed": int(not same(y0, y1) and not (y0 is None and y1 is None)),
        "answer_changed_raw": int(not same(y0, y1_raw) and not (y0 is None and y1_raw is None)),
        "sample_agree_y0": [int(same(s, y0)) for s in samples],
        "sample_agree_y1": [int(same(s, y1)) for s in samples],
        "sample_pair_same": [int(same(samples[i], samples[j])) for i in range(n) for j in range(i + 1, n)],
        "r0": r0, "r1": r0 if fallback else r1_raw, "r1_raw": r1_raw,
        "sample_correct": sample_correct or [0] * n,
        "reference": "SECRET",
    }


G = {"a": 0, "a'": 0, "b": 1, "c": 2, "d": 3}


def test_revision_and_fallback():
    r = make_row("a", "b", ["a"] * 5, G, r0=1, r1_raw=0)
    assert choose(ScoreInput(r), "revision") == {"item": "y1", "changed": True}
    r = make_row("a", None, ["a"] * 5, G)
    assert choose(ScoreInput(r), "revision") == {"item": "y0", "changed": False}


def test_resample_fallback_and_same():
    r = make_row("a", "b", [None, "a'", "b", "c", "d"], G)
    x = ScoreInput(r)
    assert choose(x, "resample_0") == {"item": "y0", "changed": False}       # no answer -> y0
    assert choose(x, "resample_1")["changed"] is False                        # a' == a
    assert choose(x, "resample_2") == {"item": ("s", 2), "changed": True}


def test_vote_majority_and_ties():
    # sc6: y0=a, samples b b b a c -> b wins (3 vs 2)
    r = make_row("a", "c", ["b", "b", "b", "a", "c"], G)
    assert vote(ScoreInput(r), use_revision=False)["item"] == ("s", 0)
    # tie 3-3 between y0's cluster and b -> y0
    r = make_row("a", "c", ["b", "b", "b", "a", "a"], G)
    assert vote(ScoreInput(r), use_revision=False)["item"] == "y0"
    # vote7: the raw revision c breaks a tie between b(2) and c(1+1) ... c: y1 + 1 sample = 2, b = 2, y0 a = 1
    r = make_row("a", "c", ["b", "b", "c", "d", None], G)
    v = vote(ScoreInput(r), use_revision=True)
    # clusters in order: [y0], [y1, s2], [s0, s1], [s3] -> tie 2-2 between y1's and b's -> first formed (y1)
    assert v["item"] == "y1"
    cl = clusters(ScoreInput(r), ["y0", "y1"] + [("s", i) for i in range(5)])
    assert [len(c) for c in cl] == [1, 2, 2, 1]


def test_vote7_never_uses_fallback():
    # raw revision missing: y1 dropped; y0 must not be counted twice
    r = make_row("a", None, ["b", "b", "a", "c", "d"], G)
    v = vote(ScoreInput(r), use_revision=True)
    assert v["n_items"] == 6
    assert v["item"] == "y0"                         # a: y0 + s2 = 2, b = 2 -> tie -> y0


def test_missing_answers_excluded_and_all_missing():
    r = make_row(None, None, [None] * 5, G, r0=0)
    v = vote(ScoreInput(r), use_revision=True)
    assert v["item"] == "y0" and v["n_items"] == 0
    assert choose(ScoreInput(r), "sc6")["changed"] is False


def test_candidate_correct_inherits_r0_when_unchanged():
    r = make_row("a", "a'", ["a"] * 5, G, r0=1, r1_raw=1, sample_correct=[1] * 5)
    for p in POLICIES:
        ch = choose(ScoreInput(r), p)
        assert not ch["changed"]
        assert candidate_correct(r, ch["item"], ch["changed"]) == 1


def test_choose_never_reads_reference():
    r = make_row("a", "b", ["b"] * 5, G, r0=1, r1_raw=0, sample_correct=[0] * 5)
    for p in POLICIES:
        choose(ScoreInput(r), p)                     # ScoreInput raises on reference-derived keys


def test_policy_table_shapes():
    rows = [make_row("a", "b", ["b", "b", "a", "c", "d"], G, r0=1, r1_raw=0, sample_correct=[0, 0, 1, 0, 0]),
            make_row("c", "a", ["a", "a", "a", "c", "b"], G, r0=0, r1_raw=1, sample_correct=[1, 1, 1, 0, 0])]
    t = policy_table(rows, "sc6")
    assert t["rc"].tolist() == [1, 1] and t["changed"].tolist() == [False, True]
    t = policy_table(rows, "revision")
    assert t["rc"].tolist() == [0, 1]
