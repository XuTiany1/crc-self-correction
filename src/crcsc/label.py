"""Merge generations and compute labels -> outcomes/{model}/{dataset}/outcomes_{split}.jsonl.

y1 is the revised answer if one can be extracted, else y0. Answers are re-extracted from the saved
text; raw (pre-fallback) values are kept with a _raw suffix.

    python -m crcsc.label --model llama --dataset math --split dev
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

from crcsc import paths
from crcsc.checker import check_many, extract
from crcsc.data import load_rows, load_splits
from crcsc.diagnostics import is_loop, repetition_fraction
from crcsc.generate import read_jsonl


def build_outcomes(model: str, dataset: str, gen_root: Path, split: str, processes: int = 4) -> list[dict]:
    """Label one split ("dev" or "pool"). IDs are filtered before any label is computed."""
    if split not in ("dev", "pool"):
        raise ValueError(f"split must be 'dev' or 'pool', got {split!r}")
    sp = load_splits()[dataset]
    keep = set(sp[split])
    d = gen_root / model / dataset
    ini = {r["problem_id"]: r for r in read_jsonl(d / "initial.jsonl")}
    rev = {r["problem_id"]: r for r in read_jsonl(d / "revision.jsonl")}
    smp = {r["problem_id"]: r for r in read_jsonl(d / "samples.jsonl")}
    ids = sorted(set(ini) & set(rev) & set(smp) & keep)
    rows = {r["problem_id"]: r for r in load_rows(dataset) if r["problem_id"] in keep}

    out = []
    for pid in ids:
        i, r, s = ini[pid], rev[pid], smp[pid]
        y0, y1_raw = (extract(x["text"], dataset, x["finish_reason"]) for x in (i, r))
        fallback = y1_raw is None
        y1 = y0 if fallback else y1_raw
        row = rows[pid]
        out.append({
            "model": model, "dataset": dataset, "problem_id": pid,
            "split": split,
            "reference": row["reference"],
            "level": row.get("level"), "subject": row.get("subject"),
            "initial_text": i["text"], "initial_answer": y0, "initial_mean_nll": i["mean_nll"],
            "initial_n_tokens": i["n_tokens"], "initial_finish": i["finish_reason"],
            "initial_loop": is_loop(i["text"]),
            "revised_text": r["text"], "revised_answer_raw": y1_raw,
            "revised_mean_nll_raw": r["mean_nll"], "revised_n_tokens": r["n_tokens"],
            "revised_finish": r["finish_reason"], "revised_loop": is_loop(r["text"]),
            "revised_repetition": repetition_fraction(r["text"]),
            "revision_fallback": int(fallback),
            "revised_answer": y1,
            "revised_mean_nll": i["mean_nll"] if fallback else r["mean_nll"],
            "sample_answers": [extract(x["text"], dataset, x["finish_reason"]) for x in s["samples"]],
            "sample_n_tokens": [x["n_tokens"] for x in s["samples"]],
            "sample_finish": [x["finish_reason"] for x in s["samples"]],
        })

    # all checker calls in two parallel batches
    eq_pairs, same_pairs = [], []
    for o in out:
        ref = o["reference"]
        eq_pairs += [(o["initial_answer"], ref), (o["revised_answer"], ref), (o["revised_answer_raw"], ref)]
        eq_pairs += [(a, ref) for a in o["sample_answers"]]
        same_pairs.append((o["initial_answer"], o["revised_answer"]))
        same_pairs.append((o["initial_answer"], o["revised_answer_raw"]))
        same_pairs += [(a, o["initial_answer"]) for a in o["sample_answers"]]
        same_pairs += [(a, o["revised_answer"]) for a in o["sample_answers"]]
        sa = o["sample_answers"]
        same_pairs += [(sa[i], sa[j]) for i in range(len(sa)) for j in range(i + 1, len(sa))]
    eq = iter(check_many(eq_pairs, "equiv", processes))
    same = iter(check_many(same_pairs, "same", processes))
    for o in out:
        k = len(o["sample_answers"])
        r0, r1, r1_raw = int(next(eq)), int(next(eq)), int(next(eq))
        o["sample_correct"] = [int(next(eq)) for _ in range(k)]
        s_eff, s_raw = next(same), next(same)
        both_none = o["initial_answer"] is None
        o["answer_changed"] = int(not s_eff and not (both_none and o["revised_answer"] is None))
        o["answer_changed_raw"] = int(not s_raw and not (both_none and o["revised_answer_raw"] is None))
        o["sample_agree_y0"] = [int(next(same)) for _ in range(k)]
        o["sample_agree_y1"] = [int(next(same)) for _ in range(k)]
        o["sample_pair_same"] = [int(next(same)) for _ in range(k * (k - 1) // 2)]  # (0,1),(0,2),...
        o["n_agree_y0"] = sum(o["sample_agree_y0"])
        o["n_agree_y1"] = sum(o["sample_agree_y1"])
        o.update(r0=r0, r1=r1, r1_raw=r1_raw,
                 gain=int(r0 == 0 and r1 == 1), regression=int(r0 == 1 and r1 == 0),
                 gain_raw=int(r0 == 0 and r1_raw == 1), regression_raw=int(r0 == 1 and r1_raw == 0))
        assert o["r1"] - o["r0"] == o["gain"] - o["regression"]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--split", required=True, choices=["dev", "pool"])
    ap.add_argument("--gen-dir", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    gen_root = Path(a.gen_dir) if a.gen_dir else paths.GEN
    out = build_outcomes(a.model, a.dataset, gen_root, split=a.split)
    p = Path(a.out) if a.out else paths.OUTCOMES / a.model / a.dataset / f"outcomes_{a.split}.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w") as f:
        for o in out:
            f.write(json.dumps(o) + "\n")
    print(f"wrote {len(out)} rows -> {p}")


if __name__ == "__main__":
    main()
