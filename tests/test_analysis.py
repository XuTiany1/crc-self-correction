"""Analysis and labelling on synthetic rows."""
import numpy as np
from crcsc import paths


def _toy_rows(n=60, seed=0):
    """Synthetic outcome rows with one sample set; enough fields for the revision policy."""
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        r0, r1 = int(rng.random() < 0.6), int(rng.random() < 0.6)
        rows.append({"problem_id": str(i), "r0": r0, "r1": r1, "r1_raw": r1, "answer_changed": int(r0 != r1),
                     "revision_fallback": 0, "initial_mean_nll": rng.random(), "revised_mean_nll": rng.random(),
                     "initial_answer": "a", "revised_answer_raw": "b", "sample_answers": ["a"] * 5,
                     "sample_agree_y0": [1] * 5, "sample_pair_same": [1] * 10,
                     "n_agree_y0": int(rng.integers(6)), "n_agree_y1": int(rng.integers(6))})
    return rows


def test_references_use_the_gated_test_indices():
    from crcsc.analysis import gate_policy
    from crcsc.evaluate import split_indices, metrics
    rows = _toy_rows()
    r0, r1 = (np.array([r[k] for r in rows]) for k in ("r0", "r1"))
    res = gate_policy(rows, "revision", {"nll_ecdf": [0.5]}, alphas=(0.05,), n_resplits=4)
    _, test = split_indices(len(rows), 0)
    assert res["ungated"]["accuracy"] == metrics(np.ones(len(test)), r0[test], r1[test])["accuracy"]
    assert res["ungated"]["n"] == len(test) and res["ungated_full_set"]["n"] == len(rows)
    want = np.mean([r1[split_indices(len(rows), k)[1]].mean() for k in range(4)])
    assert np.isclose(res["resplits_reference"]["ungated"]["accuracy"]["mean"], want)


def test_acceptance_among_changed():
    from crcsc.evaluate import metrics
    m = metrics([1, 1, 1, 0], [1, 1, 0, 0], [1, 1, 1, 0], changed=[0, 0, 1, 1])
    assert m["acceptance"] == 0.75 and m["acceptance_changed"] == 0.5 and m["n_changed"] == 2


def test_e4b_skips_only_the_small_splits():
    from crcsc.analysis import crc_vs_naive
    from crcsc.evaluate import split_indices
    rows = _toy_rows()
    r0 = np.array([r["r0"] for r in rows])
    sizes = [int(r0[split_indices(len(rows), k)[0]].sum()) for k in range(20)]
    n_c = next(c for c in range(min(sizes) + 1, max(sizes) + 1)
               if any(b >= c for b in sizes[next(i for i, x in enumerate(sizes) if x < c):]))
    out = crc_vs_naive(rows, {"nll_ecdf": [0.5]}, sizes=(n_c, 1000), n_resplits=20)
    assert out["n_valid_resplits"] == {str(n_c): sum(x >= n_c for x in sizes), "1000": 0}


def test_labels_are_filtered_before_checking(monkeypatch):
    """Only the requested split reaches the checker."""
    from crcsc import label
    gens = {"initial": [], "revision": [], "samples": []}
    for pid in ("d1", "p1"):
        g = {"problem_id": pid, "text": f"\\boxed{{{pid}}}", "answer": pid, "mean_nll": 0.1, "n_tokens": 1, "finish_reason": "stop"}
        gens["initial"].append(g)
        gens["revision"].append(g)
        gens["samples"].append({"problem_id": pid, "samples": [g] * 5})
    monkeypatch.setattr(label, "read_jsonl", lambda p: gens[p.stem])
    monkeypatch.setattr(label, "load_rows", lambda d: [{"problem_id": p, "reference": p} for p in ("d1", "p1")])
    monkeypatch.setattr(label, "load_splits", lambda: {"math": {"dev": ["d1"], "pool": ["p1"]}})
    seen = []
    def fake(pairs, fn, processes):
        seen.extend(pairs)
        return [a == b for a, b in pairs]
    monkeypatch.setattr(label, "check_many", fake)
    rows = label.build_outcomes("m", "math", paths.GEN, split="dev")
    assert [r["problem_id"] for r in rows] == ["d1"]
    assert {x for pair in seen for x in pair} == {"d1"}


def test_answers_are_reextracted_not_cached(monkeypatch):
    """The cached `answer` is ignored for y0, y1 and every sample; truncated + no box = no answer."""
    from crcsc import label
    def g(text, fin):
        return {"problem_id": "d", "text": text, "answer": "999", "mean_nll": 0.1, "n_tokens": 1, "finish_reason": fin}
    gens = {"initial": [g("so it is 7", "stop")], "revision": [g("loop 8 loop 8", "length")],
            "samples": [{"problem_id": "d", "samples": [g("cut 5", "length"), g(r"\boxed{7} 5", "length"), g("is 6", "stop")]}]}
    monkeypatch.setattr(label, "read_jsonl", lambda p: gens[p.stem])
    monkeypatch.setattr(label, "load_rows", lambda d: [{"problem_id": "d", "reference": "7"}])
    monkeypatch.setattr(label, "load_splits", lambda: {"gsm8k": {"dev": ["d"], "pool": []}})
    r, = label.build_outcomes("m", "gsm8k", paths.GEN, split="dev", processes=1)
    assert r["initial_answer"] == "7" and r["revised_answer_raw"] is None and r["revision_fallback"] == 1
    assert r["sample_answers"] == [None, "7", "6"] and r["sample_correct"] == [0, 1, 0]
    assert (r["r0"], r["r1"], r["r1_raw"], r["regression"], r["regression_raw"]) == (1, 1, 0, 0, 1)
