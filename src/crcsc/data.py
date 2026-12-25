"""Download MATH and GSM8K, normalize them, and write data/*.jsonl and splits.json.

    python -m crcsc.data
"""
from __future__ import annotations
import hashlib
import json
import numpy as np
from datasets import load_dataset

from crcsc import paths
from crcsc.checker import last_boxed, gsm8k_reference


def load_math() -> list[dict]:
    cfg = paths.CFG["datasets"]["math"]
    rows = []
    for subj in cfg["subjects"]:
        ds = load_dataset(cfg["hf_id"], subj, split=cfg["split"])
        for i, r in enumerate(ds):
            ref = last_boxed(r["solution"])
            lvl = r["level"].replace("Level ", "")
            rows.append({
                "problem_id": f"math/{subj}/{i}",
                "dataset": "math",
                "problem": r["problem"],
                "reference": ref,
                "solution": r["solution"],
                "subject": subj,
                "level": int(lvl) if lvl.isdigit() else None,
            })
    return rows


def load_gsm8k() -> list[dict]:
    cfg = paths.CFG["datasets"]["gsm8k"]
    ds = load_dataset(cfg["hf_id"], cfg["config"], split=cfg["split"])
    return [{
        "problem_id": f"gsm8k/{i}",
        "dataset": "gsm8k",
        "problem": r["question"],
        "reference": gsm8k_reference(r["answer"]),
        "solution": r["answer"],
    } for i, r in enumerate(ds)]


def make_splits(ids: list[str], n_dev: int, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(ids))
    dev = sorted(ids[k] for k in perm[:n_dev])
    pool = sorted(ids[k] for k in perm[n_dev:])
    return {"dev": dev, "pool": pool}


def file_hash(path) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def load_rows(dataset: str) -> list[dict]:
    with open(paths.DATA / f"{dataset}.jsonl") as f:
        return [json.loads(l) for l in f]


def load_splits() -> dict:
    with open(paths.SPLITS) as f:
        return json.load(f)


def main():
    paths.ensure_dirs()
    seed = paths.CFG["seed"]
    splits = {"seed": seed}
    for name, loader in (("math", load_math), ("gsm8k", load_gsm8k)):
        rows = loader()
        with open(paths.DATA / f"{name}.jsonl", "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
        splits[name] = make_splits([r["problem_id"] for r in rows],
                                   paths.CFG["datasets"][name]["n_dev"], seed)
        print(f"{name}: {len(rows)} rows, dev={len(splits[name]['dev'])}, "
              f"pool={len(splits[name]['pool'])}")
    with open(paths.SPLITS, "w") as f:
        json.dump(splits, f, indent=1, sort_keys=True)
    print("splits.json hash:", file_hash(paths.SPLITS))


if __name__ == "__main__":
    main()
