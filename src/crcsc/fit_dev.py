"""Fit the score parameters on MATH dev (S-nll ECDF and S-learned) and write
results/frozen/score_params_{model}.json.

    python -m crcsc.fit_dev --model llama [--allow-partial]
"""
from __future__ import annotations
import argparse
import datetime
import hashlib
import json

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

from crcsc import paths
from crcsc.data import load_splits
from crcsc.label import build_outcomes
from crcsc.scores import LEARNED_FEATURES, ScoreInput, learned_features, params_path


def fit(dev_rows: list[dict]) -> dict:
    nll = np.sort([r["initial_mean_nll"] for r in dev_rows])
    train = [r for r in dev_rows if r["answer_changed"]]
    X = np.array([learned_features(ScoreInput(r)) for r in train], float)
    y = np.array([r["r1"] for r in train], int)        # target uses references (dev only)
    mean, std = X.mean(0), X.std(0)
    std[std == 0] = 1.0
    Z = (X - mean) / std
    clf = LogisticRegression(C=1.0, max_iter=2000).fit(Z, y)
    # sanity: 5-fold CV AUROC on dev (reported only)
    from sklearn.metrics import roc_auc_score
    cv = []
    if min(np.bincount(y, minlength=2)) >= 5:
        for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(Z, y):
            m = LogisticRegression(C=1.0, max_iter=2000).fit(Z[tr], y[tr])
            cv.append(roc_auc_score(y[te], m.predict_proba(Z[te])[:, 1]))
    return {
        "nll_ecdf": nll.tolist(),
        "learned": {"features": list(LEARNED_FEATURES), "mean": mean.tolist(), "std": std.tolist(),
                    "coef": clf.coef_[0].tolist(), "intercept": float(clf.intercept_[0]),
                    "n_train": int(len(y)), "n_pos": int(y.sum()),
                    "cv_auroc_mean": float(np.mean(cv)) if cv else None},
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--allow-partial", action="store_true", help="fit on whatever dev rows exist (testing)")
    ap.add_argument("--out", default=None)
    ap.add_argument("--processes", type=int, default=4)
    a = ap.parse_args(argv)
    dev_ids = set(load_splits()["math"]["dev"])
    rows = build_outcomes(a.model, "math", paths.GEN, split="dev", processes=a.processes)
    if len(rows) < len(dev_ids) and not a.allow_partial:
        raise SystemExit(f"only {len(rows)}/{len(dev_ids)} MATH dev problems generated; "
                         "run the full generation first, or pass --allow-partial for a test fit")
    assert all(r["split"] == "dev" for r in rows)
    p = fit(rows)
    p["meta"] = {"model": a.model, "dataset": "math", "split": "dev", "n_dev_rows": len(rows),
                 "dev_ids_sha": hashlib.sha256("\n".join(sorted(r["problem_id"] for r in rows)).encode()).hexdigest()[:16],
                 "partial": len(rows) < len(dev_ids), "fitted": datetime.date.today().isoformat()}
    out = params_path(a.model) if a.out is None else paths.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(p, indent=1))
    L = p["learned"]
    print(f"{a.model}: dev rows {len(rows)} | S-learned trained on {L['n_train']} changed rows "
          f"({L['n_pos']} correct) | dev 5-fold CV AUROC {L['cv_auroc_mean']} -> {out}")


if __name__ == "__main__":
    main()
