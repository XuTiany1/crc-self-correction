"""Replacement policies. Each picks a candidate to replace y0; the gate accepts it iff
score > threshold, calibrated with CRC on that policy's own labels.

revision    revised answer y1 (y0 if none)                          2 generations
resample_k  sample k replaces y0; each k is its own experiment,      2 generations
            averaged afterwards
sc6         majority over y0 + 5 samples                            6 generations
vote7       majority over y0 + raw revision + 5 samples             7 generations

Voting: answers are clustered with same_answer, missing answers are dropped, the largest cluster
wins, and ties go to y0's cluster, then to the earliest cluster.
"""
from __future__ import annotations
import numpy as np

from crcsc.scores import ScoreInput

POLICIES = ("revision", "resample_0", "resample_1", "resample_2", "resample_3", "resample_4", "sc6", "vote7")
GENERATIONS = {"revision": 2, "sc6": 6, "vote7": 7, **{f"resample_{k}": 2 for k in range(5)}}

# item ids: "y0", "y1", ("s", k)


def _same(x: ScoreInput, a, b) -> bool:
    """Stored reference-free equivalence between two items (both have answers)."""
    if a == b:
        return True
    if a == "y0" and b == "y1" or a == "y1" and b == "y0":
        return not x["answer_changed_raw"]
    if "y0" in (a, b):
        k = (b if a == "y0" else a)[1]
        return bool(x["sample_agree_y0"][k])
    if "y1" in (a, b):                      # only used when the raw revision exists (not fallback)
        k = (b if a == "y1" else a)[1]
        return bool(x["sample_agree_y1"][k])
    i, j = sorted((a[1], b[1]))
    n = len(x["sample_answers"])
    idx = i * n - i * (i + 1) // 2 + (j - i - 1)        # position of (i, j) in the pair list
    return bool(x["sample_pair_same"][idx])


def _answer(x: ScoreInput, item):
    if item == "y0":
        return x["initial_answer"]
    if item == "y1":
        return x["revised_answer_raw"]
    return x["sample_answers"][item[1]]


def clusters(x: ScoreInput, items) -> list[list]:
    items = [it for it in items if _answer(x, it) is not None]
    out: list[list] = []
    for it in items:
        for c in out:
            if _same(x, c[0], it):
                c.append(it)
                break
        else:
            out.append([it])
    return out


def vote(x: ScoreInput, use_revision: bool) -> dict:
    """Majority vote. Returns the winning cluster's representative item and vote margins."""
    k = len(x["sample_answers"])
    items = ["y0"] + (["y1"] if use_revision and not x["revision_fallback"] else []) + [("s", i) for i in range(k)]
    cl = clusters(x, items)
    if not cl:
        return {"item": "y0", "margin": 0.0, "n_items": 0}
    sizes = [len(c) for c in cl]
    best = max(sizes)
    y0c = next((i for i, c in enumerate(cl) if "y0" in c), None)
    win = y0c if y0c is not None and sizes[y0c] == best else sizes.index(best)
    n_items = sum(sizes)
    y0_size = sizes[y0c] if y0c is not None else 0
    rep = "y0" if win == y0c else cl[win][0]
    return {"item": rep, "margin": (best - y0_size) / n_items, "n_items": n_items}


def choose(x: ScoreInput, policy: str) -> dict:
    """Reference-free candidate choice. Returns {'item', 'changed'} plus policy-specific features."""
    if policy == "revision":
        return {"item": "y0" if x["revision_fallback"] else "y1", "changed": bool(x["answer_changed"])}
    if policy.startswith("resample_"):
        k = int(policy.split("_")[1])
        if x["sample_answers"][k] is None:
            return {"item": "y0", "changed": False}
        changed = x["initial_answer"] is None or not x["sample_agree_y0"][k]
        return {"item": ("s", k), "changed": bool(changed)}
    if policy in ("sc6", "vote7"):
        v = vote(x, use_revision=(policy == "vote7"))
        # y0 is the first item, so anything equivalent to y0 joins y0's cluster: a winner other
        # than y0 is always a different answer
        return {"item": v["item"], "changed": v["item"] != "y0", "margin": v["margin"]}
    raise ValueError(policy)


def candidate_correct(row: dict, item, changed: bool) -> int:
    """Reference-based label of the chosen candidate. An unchanged candidate inherits r0
    (only changed answers can produce gains or regressions)."""
    if not changed or item == "y0":
        return int(row["r0"])
    if item == "y1":
        return int(row["r1_raw"])
    return int(row["sample_correct"][item[1]])


def policy_table(rows: list[dict], policy: str) -> dict:
    """Arrays for one policy: r0, rc (candidate correct), changed, chosen items, margins."""
    r0, rc, changed, margin, items = [], [], [], [], []
    for row in rows:
        ch = choose(ScoreInput(row), policy)
        items.append(ch["item"])
        changed.append(ch["changed"])
        margin.append(ch.get("margin", np.nan))
        r0.append(int(row["r0"]))
        rc.append(candidate_correct(row, ch["item"], ch["changed"]))
    return {"policy": policy, "r0": np.array(r0), "rc": np.array(rc), "changed": np.array(changed),
            "margin": np.array(margin, float), "items": items}


def candidate_tokens(row: dict, policy: str) -> int:
    """Extra generated tokens the policy needs beyond y0 (cost reporting)."""
    k = len(row["sample_answers"])
    if policy == "revision":
        return row["revised_n_tokens"]
    if policy.startswith("resample_"):
        return row["sample_n_tokens"][int(policy.split("_")[1])]
    if policy == "sc6":
        return sum(row["sample_n_tokens"][:k])
    if policy == "vote7":
        return row["revised_n_tokens"] + sum(row["sample_n_tokens"][:k])
    raise ValueError(policy)
