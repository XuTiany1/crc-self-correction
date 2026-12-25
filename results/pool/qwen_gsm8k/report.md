# Analysis: qwen × gsm8k (pool, n = 1119)

Score params: `results/frozen/score_params_qwen.json` (fitted on 1000 MATH dev rows of qwen, partial = False). Resplits: 100.

## E1 transitions

| | RR | RW | WR | WW | harm ρ | revised acc |
|---|---|---|---|---|---|---|
| raw | 1014 | 22 | 4 | 79 | 2.1% | 91.0% |
| fallback | 1014 | 22 | 4 | 79 | 2.1% | 91.0% |

Initial accuracy 92.6%; answer changed 2.8% (raw 2.8%); revision truncated 0.0% (loops 0.0%); format-failure regressions 0/22.

E1, E2, E2b-d and the diagnostics use all 1119 problems. The policy, baseline and E3 tables use the same fixed test half (n = 559).

## Policies, ungated and oracle (fixed test half)

| policy | ungated acc | ungated harm | gains | regressions | oracle acc |
|---|---|---|---|---|---|
| revision | 90.2% | 2.3% | 0.0 | 12.0 | 92.3% |
| resample_0 | 91.9% | 2.3% | 10.0 | 12.0 | 94.1% |
| resample_1 | 93.0% | 2.7% | 18.0 | 14.0 | 95.5% |
| resample_2 | 90.9% | 3.5% | 10.0 | 18.0 | 94.1% |
| resample_3 | 90.5% | 4.3% | 12.0 | 22.0 | 94.5% |
| resample_4 | 90.9% | 4.1% | 13.0 | 21.0 | 94.6% |
| sc6 | 93.2% | 1.2% | 11.0 | 6.0 | 94.3% |
| vote7 | 93.0% | 1.0% | 9.0 | 5.0 | 93.9% |
| resample_mean | 91.4% | 3.4% | 12.6 | 17.4 | 94.6% |

## Baselines (fixed test half)

| method | accuracy | harm | gain ret. | accept (all) |
|---|---|---|---|---|
| keep_initial | 92.3% | 0.0% | — | 0.0% |
| always_revise | 90.2% | 2.3% | — | 100.0% |
| vote_heuristic | 92.3% | 0.0% | — | 0.0% |
| self_consistency_6 | 93.2% | 1.2% | 100.0% | 100.0% |
| majority_7 | 93.0% | 1.0% | 100.0% | 100.0% |
| oracle_revision | 92.3% | 0.0% | — | 0.0% |

## Extra: full set (n = 1119), NOT comparable with the gated tables

| policy | ungated acc | ungated harm | oracle acc |
|---|---|---|---|
| revision | 91.0% | 2.1% | 92.9% |
| resample_0 | 91.5% | 3.2% | 94.5% |
| resample_1 | 92.0% | 3.2% | 95.0% |
| resample_2 | 91.3% | 3.5% | 94.5% |
| resample_3 | 91.0% | 3.8% | 94.5% |
| resample_4 | 91.3% | 3.5% | 94.5% |
| sc6 | 93.7% | 0.8% | 94.4% |
| vote7 | 93.6% | 0.7% | 94.2% |
| resample_mean | 91.4% | 3.4% | 94.6% |

## E2 AUROCs (revision policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.75 | 0.55 | 0.77 |
| S-sc0 | pre-revision | 0.85 | 0.80 | 0.99 |
| S-alt | pre-revision | 0.84 | 0.90 | 0.97 |
| S-vote | post-revision | 0.52 | 1.00 | 0.98 |
| S-conf | post-revision | 0.71 | 0.61 | 0.81 |
| S-agree1 | post-revision | 0.17 | 0.70 | 0.97 |
| S-nll1 | post-revision | 0.49 | 0.53 | 0.67 |
| S-vote+nll | post-revision | 0.74 | 1.00 | 0.99 |
| S-agree1+nll | post-revision | 0.22 | 0.74 | 0.97 |
| S-learned | post-revision | 0.25 | 0.71 | 0.93 |

## E2 AUROCs (resample_mean policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.75 | 0.57 | 0.56 |
| S-sc0 | pre-revision | 0.85 | 0.81 | 0.79 |
| S-alt | pre-revision | 0.84 | 0.89 | 0.79 |
| S-vote-k | policy-specific | 0.55 | 0.74 | 0.81 |
| S-agree-k | policy-specific | 0.20 | 0.51 | 0.79 |
| S-vote-k+nll | policy-specific | 0.69 | 0.74 | 0.81 |
| S-agree-k+nll | policy-specific | 0.26 | 0.53 | 0.80 |

## E2 AUROCs (sc6 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.75 | 0.64 | 0.55 |
| S-sc0 | pre-revision | 0.85 | 0.92 | 0.60 |
| S-alt | pre-revision | 0.84 | 0.96 | 0.47 |
| S-margin | policy-specific | 0.65 | 0.97 | 0.54 |
| S-margin+nll | policy-specific | 0.79 | 0.96 | 0.55 |

## E2 AUROCs (vote7 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.75 | 0.64 | 0.50 |
| S-sc0 | pre-revision | 0.85 | 0.91 | 0.67 |
| S-alt | pre-revision | 0.84 | 0.97 | 0.44 |
| S-margin | policy-specific | 0.63 | 0.99 | 0.56 |
| S-margin+nll | policy-specific | 0.79 | 0.99 | 0.56 |

## E3 gated methods at α = 0.01 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 91.4% | 1.0% | — | 39.9% | 53.3% | 1.40 | False |
| revision | S-nll | crc_acc | 91.8% | 0.6% | — | 14.1% | 33.3% | 1.14 | False |
| revision | S-sc0 | crc | 91.8% | 0.6% | — | 14.7% | 40.0% | 6.15 | False |
| revision | S-sc0 | crc_acc | 92.3% | 0.0% | — | 3.6% | 6.7% | 6.04 | False |
| revision | S-alt | crc | 91.8% | 0.6% | — | 14.7% | 40.0% | 6.15 | False |
| revision | S-alt | crc_acc | 92.3% | 0.0% | — | 2.1% | 6.7% | 6.02 | False |
| revision | S-vote | crc | 91.8% | 0.6% | — | 98.4% | 40.0% | 7.00 | False |
| revision | S-vote | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | False |
| revision | S-conf | crc | 91.6% | 0.8% | — | 52.6% | 46.7% | 2.00 | False |
| revision | S-conf | crc_acc | 91.9% | 0.4% | — | 12.9% | 13.3% | 2.00 | False |
| revision | S-agree1 | crc | 92.1% | 0.2% | — | 95.3% | 6.7% | 7.00 | False |
| revision | S-agree1 | crc_acc | 92.3% | 0.0% | — | 89.6% | 0.0% | 7.00 | False |
| revision | S-nll1 | crc | 91.6% | 0.8% | — | 60.1% | 33.3% | 2.00 | False |
| revision | S-nll1 | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 2.00 | False |
| revision | S-vote+nll | crc | 91.1% | 1.4% | — | 99.1% | 66.7% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | False |
| revision | S-agree1+nll | crc | 91.2% | 1.2% | — | 98.9% | 60.0% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 92.3% | 0.0% | — | 85.3% | 0.0% | 7.00 | False |
| revision | S-learned | crc | 91.2% | 1.2% | — | 97.7% | 53.3% | 7.00 | False |
| revision | S-learned | crc_acc | 92.3% | 0.0% | — | 28.3% | 0.0% | 7.00 | False |
| resample_mean | S-nll | crc | 92.2% | 1.0% | 38.2% | 8.6% | 35.8% | 1.09 | 0 |
| resample_mean | S-nll | crc_acc | 92.7% | 0.0% | 14.1% | 0.6% | 7.1% | 1.01 | 0 |
| resample_mean | S-sc0 | crc | 92.8% | 1.0% | 60.0% | 3.1% | 43.9% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 92.6% | 0.8% | 43.8% | 2.3% | 34.8% | 6.00 | 0 |
| resample_mean | S-alt | crc | 92.8% | 0.9% | 60.6% | 2.6% | 34.9% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 92.7% | 0.8% | 47.7% | 2.1% | 29.2% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 93.0% | 1.0% | 70.6% | 59.1% | 44.7% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 92.8% | 0.9% | 62.0% | 21.1% | 35.6% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 92.9% | 0.9% | 60.6% | 93.8% | 32.1% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 92.6% | 0.7% | 44.3% | 91.7% | 25.2% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 93.0% | 1.1% | 73.8% | 86.0% | 50.6% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 92.9% | 0.9% | 65.5% | 15.0% | 37.3% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 93.2% | 1.0% | 77.6% | 95.2% | 41.0% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 92.7% | 0.8% | 52.1% | 91.6% | 28.1% | 6.00 | 0 |
| sc6 | S-nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 93.2% | 1.2% | 100.0% | 65.7% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 92.8% | 0.8% | 63.6% | 2.3% | 66.7% | 6.00 | True |
| sc6 | S-alt | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 93.2% | 1.2% | 100.0% | 5.9% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 93.0% | 1.0% | 81.8% | 2.5% | 77.8% | 6.00 | True |
| sc6 | S-margin+nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 93.2% | 1.0% | 90.9% | 2.9% | 88.9% | 6.00 | True |
| vote7 | S-nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 93.0% | 1.0% | 100.0% | 65.7% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 93.0% | 1.0% | 100.0% | 3.6% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 93.0% | 1.0% | 100.0% | 5.9% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 92.5% | 0.6% | 44.4% | 1.3% | 50.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 92.7% | 0.6% | 55.6% | 1.4% | 57.1% | 7.00 | True |

## E3 gated methods at α = 0.02 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 91.2% | 1.2% | — | 74.8% | 60.0% | 1.75 | False |
| revision | S-nll | crc_acc | 91.8% | 0.6% | — | 14.1% | 33.3% | 1.14 | False |
| revision | S-sc0 | crc | 91.8% | 0.6% | — | 14.7% | 40.0% | 6.15 | False |
| revision | S-sc0 | crc_acc | 92.3% | 0.0% | — | 3.6% | 6.7% | 6.04 | False |
| revision | S-alt | crc | 91.8% | 0.6% | — | 14.7% | 40.0% | 6.15 | False |
| revision | S-alt | crc_acc | 92.3% | 0.0% | — | 2.1% | 6.7% | 6.02 | False |
| revision | S-vote | crc | 91.8% | 0.6% | — | 98.4% | 40.0% | 7.00 | False |
| revision | S-vote | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | False |
| revision | S-conf | crc | 90.3% | 2.1% | — | 99.6% | 93.3% | 2.00 | False |
| revision | S-conf | crc_acc | 91.9% | 0.4% | — | 12.9% | 13.3% | 2.00 | False |
| revision | S-agree1 | crc | 92.1% | 0.2% | — | 95.3% | 6.7% | 7.00 | False |
| revision | S-agree1 | crc_acc | 92.3% | 0.0% | — | 89.6% | 0.0% | 7.00 | False |
| revision | S-nll1 | crc | 90.3% | 2.1% | — | 99.6% | 93.3% | 2.00 | False |
| revision | S-nll1 | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 2.00 | False |
| revision | S-vote+nll | crc | 90.9% | 1.6% | — | 99.3% | 73.3% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | False |
| revision | S-agree1+nll | crc | 91.1% | 1.4% | — | 99.1% | 66.7% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 92.3% | 0.0% | — | 85.3% | 0.0% | 7.00 | False |
| revision | S-learned | crc | 90.7% | 1.7% | — | 98.7% | 80.0% | 7.00 | False |
| revision | S-learned | crc_acc | 92.3% | 0.0% | — | 28.3% | 0.0% | 7.00 | False |
| resample_mean | S-nll | crc | 91.8% | 2.2% | 69.2% | 27.3% | 68.0% | 1.27 | 0 |
| resample_mean | S-nll | crc_acc | 92.7% | 0.0% | 14.1% | 0.6% | 7.1% | 1.01 | 0 |
| resample_mean | S-sc0 | crc | 92.8% | 1.4% | 77.7% | 4.7% | 59.2% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 92.6% | 0.8% | 43.8% | 2.3% | 34.8% | 6.00 | 0 |
| resample_mean | S-alt | crc | 93.0% | 1.2% | 78.2% | 4.1% | 49.4% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 92.7% | 0.8% | 47.7% | 2.1% | 29.2% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 92.9% | 1.3% | 79.4% | 97.1% | 58.4% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 92.8% | 0.9% | 62.0% | 21.1% | 35.6% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 93.1% | 1.2% | 84.2% | 96.1% | 48.1% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 92.6% | 0.7% | 44.3% | 91.7% | 25.2% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 92.8% | 1.6% | 84.0% | 97.6% | 64.7% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 92.9% | 0.9% | 65.5% | 15.0% | 37.3% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 92.8% | 1.6% | 89.3% | 96.9% | 56.8% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 92.7% | 0.8% | 52.1% | 91.6% | 28.1% | 6.00 | 0 |
| sc6 | S-nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 93.2% | 1.2% | 100.0% | 65.7% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 92.8% | 0.8% | 63.6% | 2.3% | 66.7% | 6.00 | True |
| sc6 | S-alt | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 93.2% | 1.2% | 100.0% | 5.9% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 93.0% | 1.0% | 81.8% | 2.5% | 77.8% | 6.00 | True |
| sc6 | S-margin+nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 93.2% | 1.0% | 90.9% | 2.9% | 88.9% | 6.00 | True |
| vote7 | S-nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 93.0% | 1.0% | 100.0% | 65.7% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 93.0% | 1.0% | 100.0% | 3.6% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 93.0% | 1.0% | 100.0% | 5.9% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 92.5% | 0.6% | 44.4% | 1.3% | 50.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 92.7% | 0.6% | 55.6% | 1.4% | 57.1% | 7.00 | True |

## E3 gated methods at α = 0.05 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll | crc_acc | 91.8% | 0.6% | — | 14.1% | 33.3% | 1.14 | True |
| revision | S-sc0 | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-sc0 | crc_acc | 92.3% | 0.0% | — | 3.6% | 6.7% | 6.04 | True |
| revision | S-alt | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-alt | crc_acc | 92.3% | 0.0% | — | 2.1% | 6.7% | 6.02 | True |
| revision | S-vote | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | True |
| revision | S-conf | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 2.00 | True |
| revision | S-conf | crc_acc | 91.9% | 0.4% | — | 12.9% | 13.3% | 2.00 | True |
| revision | S-agree1 | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1 | crc_acc | 92.3% | 0.0% | — | 89.6% | 0.0% | 7.00 | True |
| revision | S-nll1 | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll1 | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 2.00 | True |
| revision | S-vote+nll | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote+nll | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | True |
| revision | S-agree1+nll | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1+nll | crc_acc | 92.3% | 0.0% | — | 85.3% | 0.0% | 7.00 | True |
| revision | S-learned | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-learned | crc_acc | 92.3% | 0.0% | — | 28.3% | 0.0% | 7.00 | True |
| resample_mean | S-nll | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 2.00 | 5 |
| resample_mean | S-nll | crc_acc | 92.7% | 0.0% | 14.1% | 0.6% | 7.1% | 1.01 | 5 |
| resample_mean | S-sc0 | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-sc0 | crc_acc | 92.6% | 0.8% | 43.8% | 2.3% | 34.8% | 6.00 | 5 |
| resample_mean | S-alt | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-alt | crc_acc | 92.7% | 0.8% | 47.7% | 2.1% | 29.2% | 6.00 | 5 |
| resample_mean | S-vote-k | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k | crc_acc | 92.8% | 0.9% | 62.0% | 21.1% | 35.6% | 6.00 | 5 |
| resample_mean | S-agree-k | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k | crc_acc | 92.6% | 0.7% | 44.3% | 91.7% | 25.2% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc_acc | 92.9% | 0.9% | 65.5% | 15.0% | 37.3% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc_acc | 92.7% | 0.8% | 52.1% | 91.6% | 28.1% | 6.00 | 5 |
| sc6 | S-nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 93.2% | 1.2% | 100.0% | 65.7% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 92.8% | 0.8% | 63.6% | 2.3% | 66.7% | 6.00 | True |
| sc6 | S-alt | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 93.2% | 1.2% | 100.0% | 5.9% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 93.0% | 1.0% | 81.8% | 2.5% | 77.8% | 6.00 | True |
| sc6 | S-margin+nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 93.2% | 1.0% | 90.9% | 2.9% | 88.9% | 6.00 | True |
| vote7 | S-nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 93.0% | 1.0% | 100.0% | 65.7% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 93.0% | 1.0% | 100.0% | 3.6% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 93.0% | 1.0% | 100.0% | 5.9% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 92.5% | 0.6% | 44.4% | 1.3% | 50.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 92.7% | 0.6% | 55.6% | 1.4% | 57.1% | 7.00 | True |

## E3 gated methods at α = 0.1 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll | crc_acc | 91.8% | 0.6% | — | 14.1% | 33.3% | 1.14 | True |
| revision | S-sc0 | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-sc0 | crc_acc | 92.3% | 0.0% | — | 3.6% | 6.7% | 6.04 | True |
| revision | S-alt | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-alt | crc_acc | 92.3% | 0.0% | — | 2.1% | 6.7% | 6.02 | True |
| revision | S-vote | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | True |
| revision | S-conf | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 2.00 | True |
| revision | S-conf | crc_acc | 91.9% | 0.4% | — | 12.9% | 13.3% | 2.00 | True |
| revision | S-agree1 | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1 | crc_acc | 92.3% | 0.0% | — | 89.6% | 0.0% | 7.00 | True |
| revision | S-nll1 | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll1 | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 2.00 | True |
| revision | S-vote+nll | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote+nll | crc_acc | 92.3% | 0.0% | — | 0.0% | 0.0% | 7.00 | True |
| revision | S-agree1+nll | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1+nll | crc_acc | 92.3% | 0.0% | — | 85.3% | 0.0% | 7.00 | True |
| revision | S-learned | crc | 90.2% | 2.3% | — | 100.0% | 100.0% | 7.00 | True |
| revision | S-learned | crc_acc | 92.3% | 0.0% | — | 28.3% | 0.0% | 7.00 | True |
| resample_mean | S-nll | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 2.00 | 5 |
| resample_mean | S-nll | crc_acc | 92.7% | 0.0% | 14.1% | 0.6% | 7.1% | 1.01 | 5 |
| resample_mean | S-sc0 | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-sc0 | crc_acc | 92.6% | 0.8% | 43.8% | 2.3% | 34.8% | 6.00 | 5 |
| resample_mean | S-alt | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-alt | crc_acc | 92.7% | 0.8% | 47.7% | 2.1% | 29.2% | 6.00 | 5 |
| resample_mean | S-vote-k | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k | crc_acc | 92.8% | 0.9% | 62.0% | 21.1% | 35.6% | 6.00 | 5 |
| resample_mean | S-agree-k | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k | crc_acc | 92.6% | 0.7% | 44.3% | 91.7% | 25.2% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc_acc | 92.9% | 0.9% | 65.5% | 15.0% | 37.3% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc | 91.4% | 3.4% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc_acc | 92.7% | 0.8% | 52.1% | 91.6% | 28.1% | 6.00 | 5 |
| sc6 | S-nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 93.2% | 1.2% | 100.0% | 65.7% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 92.8% | 0.8% | 63.6% | 2.3% | 66.7% | 6.00 | True |
| sc6 | S-alt | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 93.2% | 1.2% | 100.0% | 5.9% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 93.0% | 1.0% | 81.8% | 2.5% | 77.8% | 6.00 | True |
| sc6 | S-margin+nll | crc | 93.2% | 1.2% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 93.2% | 1.0% | 90.9% | 2.9% | 88.9% | 6.00 | True |
| vote7 | S-nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 93.0% | 1.0% | 100.0% | 65.7% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 93.0% | 1.0% | 100.0% | 3.6% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 93.0% | 1.0% | 100.0% | 5.9% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 92.5% | 0.6% | 44.4% | 1.3% | 50.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 93.0% | 1.0% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 92.7% | 0.6% | 55.6% | 1.4% | 57.1% | 7.00 | True |

## E4 validity: primary score per policy, over 100 resplits

resample_mean averages the 5 separate resample experiments.

| policy | score | method | α | mean harm | 5% | 95% | mean gain ret. | mean accuracy |
|---|---|---|---|---|---|---|---|---|
| revision | S-vote+nll | crc | 0.01 | 1.0% | 0.2% | 2.3% | 100.0% | 92.0% |
| revision | S-vote+nll | crc | 0.02 | 1.9% | 1.0% | 2.9% | 100.0% | 91.2% |
| revision | S-vote+nll | crc | 0.05 | 2.2% | 1.4% | 2.9% | 100.0% | 91.0% |
| revision | S-vote+nll | crc | 0.1 | 2.2% | 1.4% | 2.9% | 100.0% | 91.0% |
| revision | S-vote+nll | crc_acc | 0.01 | 0.1% | 0.0% | 0.4% | 84.8% | 92.7% |
| revision | S-vote+nll | crc_acc | 0.02 | 0.1% | 0.0% | 0.4% | 84.8% | 92.7% |
| revision | S-vote+nll | crc_acc | 0.05 | 0.1% | 0.0% | 0.4% | 84.8% | 92.7% |
| revision | S-vote+nll | crc_acc | 0.1 | 0.1% | 0.0% | 0.4% | 84.8% | 92.7% |
| revision | S-vote+nll | naive | 0.01 | 1.2% | 0.4% | 2.3% | 100.0% | 91.9% |
| revision | S-vote+nll | naive | 0.02 | 2.0% | 1.0% | 2.9% | 100.0% | 91.1% |
| revision | S-vote+nll | naive | 0.05 | 2.2% | 1.4% | 2.9% | 100.0% | 91.0% |
| revision | S-vote+nll | naive | 0.1 | 2.2% | 1.4% | 2.9% | 100.0% | 91.0% |
| revision | — | ungated | — | 2.2% | 1.4% | 2.9% | 100.0% | 91.0% |
| revision | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 93.0% |
| resample_mean | S-vote-k+nll | crc | 0.01 | 1.0% | 0.2% | 2.2% | 75.1% | 93.1% |
| resample_mean | S-vote-k+nll | crc | 0.02 | 2.0% | 0.6% | 3.6% | 91.0% | 92.6% |
| resample_mean | S-vote-k+nll | crc | 0.05 | 3.5% | 2.5% | 4.3% | 100.0% | 91.4% |
| resample_mean | S-vote-k+nll | crc | 0.1 | 3.5% | 2.5% | 4.3% | 100.0% | 91.4% |
| resample_mean | S-vote-k+nll | crc_acc | 0.01 | 0.7% | 0.1% | 1.3% | 59.8% | 93.2% |
| resample_mean | S-vote-k+nll | crc_acc | 0.02 | 0.7% | 0.2% | 1.5% | 62.3% | 93.2% |
| resample_mean | S-vote-k+nll | crc_acc | 0.05 | 0.7% | 0.2% | 1.5% | 62.3% | 93.2% |
| resample_mean | S-vote-k+nll | crc_acc | 0.1 | 0.7% | 0.2% | 1.5% | 62.3% | 93.2% |
| resample_mean | S-vote-k+nll | naive | 0.01 | 1.2% | 0.2% | 2.6% | 79.3% | 93.1% |
| resample_mean | S-vote-k+nll | naive | 0.02 | 2.2% | 0.8% | 3.7% | 93.4% | 92.4% |
| resample_mean | S-vote-k+nll | naive | 0.05 | 3.5% | 2.5% | 4.3% | 100.0% | 91.4% |
| resample_mean | S-vote-k+nll | naive | 0.1 | 3.5% | 2.5% | 4.3% | 100.0% | 91.4% |
| resample_mean | — | ungated | — | 3.5% | 2.5% | 4.3% | 100.0% | 91.4% |
| resample_mean | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 94.6% |
| sc6 | S-margin+nll | crc | 0.01 | 0.8% | 0.2% | 1.2% | 95.9% | 93.6% |
| sc6 | S-margin+nll | crc | 0.02 | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | S-margin+nll | crc | 0.05 | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | S-margin+nll | crc | 0.1 | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | S-margin+nll | crc_acc | 0.01 | 0.7% | 0.2% | 1.2% | 86.9% | 93.4% |
| sc6 | S-margin+nll | crc_acc | 0.02 | 0.7% | 0.2% | 1.2% | 91.1% | 93.5% |
| sc6 | S-margin+nll | crc_acc | 0.05 | 0.7% | 0.2% | 1.2% | 91.1% | 93.5% |
| sc6 | S-margin+nll | crc_acc | 0.1 | 0.7% | 0.2% | 1.2% | 91.1% | 93.5% |
| sc6 | S-margin+nll | naive | 0.01 | 0.8% | 0.2% | 1.2% | 99.3% | 93.6% |
| sc6 | S-margin+nll | naive | 0.02 | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | S-margin+nll | naive | 0.05 | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | S-margin+nll | naive | 0.1 | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | — | ungated | — | 0.8% | 0.4% | 1.2% | 100.0% | 93.6% |
| sc6 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 94.3% |
| vote7 | S-margin+nll | crc | 0.01 | 0.7% | 0.2% | 1.2% | 96.8% | 93.5% |
| vote7 | S-margin+nll | crc | 0.02 | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | S-margin+nll | crc | 0.05 | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | S-margin+nll | crc | 0.1 | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | S-margin+nll | crc_acc | 0.01 | 0.6% | 0.0% | 1.2% | 83.1% | 93.3% |
| vote7 | S-margin+nll | crc_acc | 0.02 | 0.6% | 0.2% | 1.2% | 84.4% | 93.3% |
| vote7 | S-margin+nll | crc_acc | 0.05 | 0.6% | 0.2% | 1.2% | 84.4% | 93.3% |
| vote7 | S-margin+nll | crc_acc | 0.1 | 0.6% | 0.2% | 1.2% | 84.4% | 93.3% |
| vote7 | S-margin+nll | naive | 0.01 | 0.7% | 0.2% | 1.2% | 99.1% | 93.5% |
| vote7 | S-margin+nll | naive | 0.02 | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | S-margin+nll | naive | 0.05 | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | S-margin+nll | naive | 0.1 | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | — | ungated | — | 0.7% | 0.2% | 1.2% | 100.0% | 93.5% |
| vote7 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 94.2% |

### All scores: mean harm / mean gain retention / mean accuracy over resplits

| policy | score | method | α = 0.01 | α = 0.02 | α = 0.05 | α = 0.1 |
|---|---|---|---|---|---|---|
| revision | S-nll | crc | 1.0% / 86.1% / 92.0% | 1.9% / 100.0% / 91.2% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-nll | crc_acc | 0.1% / 8.1% / 92.5% | 0.1% / 8.1% / 92.5% | 0.1% / 8.1% / 92.5% | 0.1% / 8.1% / 92.5% |
| revision | S-sc0 | crc | 0.7% / 100.0% / 92.3% | 1.2% / 100.0% / 91.8% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-sc0 | crc_acc | 0.1% / 60.4% / 92.7% | 0.1% / 60.4% / 92.7% | 0.1% / 60.4% / 92.7% | 0.1% / 60.4% / 92.7% |
| revision | S-alt | crc | 0.7% / 100.0% / 92.3% | 1.2% / 100.0% / 91.8% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-alt | crc_acc | 0.1% / 54.8% / 92.6% | 0.1% / 54.8% / 92.6% | 0.1% / 54.8% / 92.6% | 0.1% / 54.8% / 92.6% |
| revision | S-vote | crc | 0.7% / 100.0% / 92.3% | 1.2% / 100.0% / 91.8% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-vote | crc_acc | 0.2% / 80.2% / 92.7% | 0.2% / 80.2% / 92.7% | 0.2% / 80.2% / 92.7% | 0.2% / 80.2% / 92.7% |
| revision | S-conf | crc | 1.0% / 97.0% / 92.0% | 1.9% / 100.0% / 91.2% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-conf | crc_acc | 0.2% / 8.2% / 92.5% | 0.2% / 8.2% / 92.5% | 0.2% / 8.2% / 92.5% | 0.2% / 8.2% / 92.5% |
| revision | S-agree1 | crc | 0.3% / 100.0% / 92.6% | 1.0% / 100.0% / 92.0% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-agree1 | crc_acc | 0.1% / 54.8% / 92.6% | 0.1% / 54.8% / 92.6% | 0.1% / 54.8% / 92.6% | 0.1% / 54.8% / 92.6% |
| revision | S-nll1 | crc | 1.1% / 68.8% / 91.9% | 1.9% / 100.0% / 91.2% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-nll1 | crc_acc | 0.1% / 0.0% / 92.5% | 0.1% / 0.0% / 92.5% | 0.1% / 0.0% / 92.5% | 0.1% / 0.0% / 92.5% |
| revision | S-vote+nll | crc | 1.0% / 100.0% / 92.0% | 1.9% / 100.0% / 91.2% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-vote+nll | crc_acc | 0.1% / 84.8% / 92.7% | 0.1% / 84.8% / 92.7% | 0.1% / 84.8% / 92.7% | 0.1% / 84.8% / 92.7% |
| revision | S-agree1+nll | crc | 1.0% / 100.0% / 92.0% | 1.9% / 100.0% / 91.2% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-agree1+nll | crc_acc | 0.1% / 47.3% / 92.6% | 0.1% / 47.3% / 92.6% | 0.1% / 47.3% / 92.6% | 0.1% / 47.3% / 92.6% |
| revision | S-learned | crc | 1.0% / 100.0% / 92.0% | 1.9% / 100.0% / 91.2% | 2.2% / 100.0% / 91.0% | 2.2% / 100.0% / 91.0% |
| revision | S-learned | crc_acc | 0.1% / 36.4% / 92.6% | 0.1% / 36.4% / 92.6% | 0.1% / 36.4% / 92.6% | 0.1% / 36.4% / 92.6% |
| resample_mean | S-nll | crc | 1.0% / 32.5% / 92.4% | 1.9% / 61.9% / 92.1% | 3.5% / 99.9% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-nll | crc_acc | 0.3% / 17.5% / 92.7% | 0.3% / 18.7% / 92.7% | 0.4% / 19.3% / 92.6% | 0.4% / 19.3% / 92.6% |
| resample_mean | S-sc0 | crc | 0.8% / 61.3% / 93.1% | 1.7% / 84.3% / 92.7% | 3.5% / 99.9% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-sc0 | crc_acc | 0.6% / 52.9% / 93.1% | 0.7% / 57.0% / 93.1% | 0.7% / 57.2% / 93.1% | 0.7% / 57.2% / 93.1% |
| resample_mean | S-alt | crc | 0.8% / 63.6% / 93.1% | 1.5% / 85.9% / 92.9% | 3.4% / 99.9% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-alt | crc_acc | 0.7% / 51.9% / 93.0% | 0.8% / 59.2% / 93.0% | 0.8% / 59.4% / 93.0% | 0.8% / 59.4% / 93.0% |
| resample_mean | S-vote-k | crc | 0.9% / 71.2% / 93.2% | 1.7% / 87.0% / 92.7% | 3.5% / 99.9% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-vote-k | crc_acc | 0.6% / 59.7% / 93.2% | 0.7% / 63.6% / 93.2% | 0.7% / 63.6% / 93.2% | 0.7% / 63.6% / 93.2% |
| resample_mean | S-agree-k | crc | 0.8% / 64.8% / 93.1% | 1.5% / 85.9% / 93.0% | 3.4% / 99.8% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-agree-k | crc_acc | 0.7% / 53.1% / 93.0% | 0.8% / 59.8% / 93.0% | 0.8% / 59.8% / 93.0% | 0.8% / 59.8% / 93.0% |
| resample_mean | S-vote-k+nll | crc | 1.0% / 75.1% / 93.1% | 2.0% / 91.0% / 92.6% | 3.5% / 100.0% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-vote-k+nll | crc_acc | 0.7% / 59.8% / 93.2% | 0.7% / 62.3% / 93.2% | 0.7% / 62.3% / 93.2% | 0.7% / 62.3% / 93.2% |
| resample_mean | S-agree-k+nll | crc | 1.0% / 73.6% / 93.1% | 2.0% / 91.8% / 92.6% | 3.5% / 100.0% / 91.4% | 3.5% / 100.0% / 91.4% |
| resample_mean | S-agree-k+nll | crc_acc | 0.7% / 53.8% / 93.0% | 0.8% / 59.1% / 93.0% | 0.8% / 59.2% / 93.0% | 0.8% / 59.2% / 93.0% |
| sc6 | S-nll | crc | 0.8% / 92.4% / 93.5% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% |
| sc6 | S-nll | crc_acc | 0.7% / 74.9% / 93.3% | 0.7% / 78.3% / 93.3% | 0.7% / 78.3% / 93.3% | 0.7% / 78.3% / 93.3% |
| sc6 | S-sc0 | crc | 0.7% / 90.0% / 93.5% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% |
| sc6 | S-sc0 | crc_acc | 0.7% / 82.8% / 93.4% | 0.7% / 86.7% / 93.4% | 0.7% / 86.7% / 93.4% | 0.7% / 86.7% / 93.4% |
| sc6 | S-alt | crc | 0.8% / 87.1% / 93.4% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% |
| sc6 | S-alt | crc_acc | 0.7% / 77.5% / 93.3% | 0.8% / 89.6% / 93.4% | 0.8% / 89.6% / 93.4% | 0.8% / 89.6% / 93.4% |
| sc6 | S-margin | crc | 0.8% / 90.9% / 93.5% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% |
| sc6 | S-margin | crc_acc | 0.7% / 81.3% / 93.3% | 0.7% / 87.5% / 93.4% | 0.7% / 87.5% / 93.4% | 0.7% / 87.5% / 93.4% |
| sc6 | S-margin+nll | crc | 0.8% / 95.9% / 93.6% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% | 0.8% / 100.0% / 93.6% |
| sc6 | S-margin+nll | crc_acc | 0.7% / 86.9% / 93.4% | 0.7% / 91.1% / 93.5% | 0.7% / 91.1% / 93.5% | 0.7% / 91.1% / 93.5% |
| vote7 | S-nll | crc | 0.7% / 94.9% / 93.4% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% |
| vote7 | S-nll | crc_acc | 0.6% / 74.4% / 93.1% | 0.7% / 79.4% / 93.2% | 0.7% / 79.4% / 93.2% | 0.7% / 79.4% / 93.2% |
| vote7 | S-sc0 | crc | 0.7% / 97.3% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% |
| vote7 | S-sc0 | crc_acc | 0.5% / 85.7% / 93.4% | 0.5% / 87.2% / 93.4% | 0.5% / 87.2% / 93.4% | 0.5% / 87.2% / 93.4% |
| vote7 | S-alt | crc | 0.7% / 89.6% / 93.4% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% |
| vote7 | S-alt | crc_acc | 0.7% / 79.9% / 93.2% | 0.7% / 89.1% / 93.3% | 0.7% / 89.1% / 93.3% | 0.7% / 89.1% / 93.3% |
| vote7 | S-margin | crc | 0.7% / 93.1% / 93.4% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% |
| vote7 | S-margin | crc_acc | 0.6% / 83.5% / 93.3% | 0.7% / 88.0% / 93.3% | 0.7% / 88.0% / 93.3% | 0.7% / 88.0% / 93.3% |
| vote7 | S-margin+nll | crc | 0.7% / 96.8% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% | 0.7% / 100.0% / 93.5% |
| vote7 | S-margin+nll | crc_acc | 0.6% / 83.1% / 93.3% | 0.6% / 84.4% / 93.3% | 0.6% / 84.4% / 93.3% | 0.6% / 84.4% / 93.3% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.01)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 0.0% | 1.3% | 0.0% | 100.0% |
| 100 | 100/100 | 0.9% | 1.6% | 99.1% | 100.0% |
| 200 | 100/100 | 1.0% | 1.4% | 100.0% | 100.0% |
| 500 | 100/100 | 1.0% | 1.2% | 100.0% | 100.0% |
| 1000 | 0/100 | — | — | — | — |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.02)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 1.3% | 1.9% | 100.0% | 100.0% |
| 100 | 100/100 | 1.6% | 2.0% | 100.0% | 100.0% |
| 200 | 100/100 | 1.8% | 2.0% | 100.0% | 100.0% |
| 500 | 100/100 | 1.9% | 2.0% | 100.0% | 100.0% |
| 1000 | 0/100 | — | — | — | — |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.05)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 1.9% | 2.1% | 100.0% | 100.0% |
| 100 | 100/100 | 2.1% | 2.2% | 100.0% | 100.0% |
| 200 | 100/100 | 2.2% | 2.2% | 100.0% | 100.0% |
| 500 | 100/100 | 2.2% | 2.2% | 100.0% | 100.0% |
| 1000 | 0/100 | — | — | — | — |

## E2b revision fix rate among initially-wrong, by # samples agreeing with y0

| agree | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| fixed / n | 2/21 | 2/9 | 0/9 | 0/14 | 0/9 | 0/21 |
| by # correct samples (analysis only) | 0/40 | 0/12 | 0/10 | 1/8 | 2/8 | 1/5 |

## Diagnostics

```
{
 "recovery_overlap": {
  "revision": 4,
  "sc6": 20,
  "both_rev_sc6": 4,
  "resample_any": 43,
  "both_rev_resample_any": 4
 },
 "revision_fixes_no_correct_sample": {
  "fixes": 4,
  "none_correct": 0,
  "none_correct_y0_extracted": 0,
  "none_correct_y0_missing": 0
 },
 "changed_revision_equals_top_alternative": {
  "n_changed": 31,
  "share": 0.22580645161290322
 },
 "n_initial_loops": 0,
 "s_conf_sanity": {
  "corr_with_log_len_ratio": 0.09301310418206041,
  "corr_with_copies_y0": 0.3602023125125316,
  "copies_y0_rate": 0.8445040214477212,
  "note": "copies_y0 uses text tails when full texts are absent"
 }
}
```
