# Analysis: llama × gsm8k (pool, n = 1119)

Score params: `results/frozen/score_params_llama.json` (fitted on 1000 MATH dev rows of llama, partial = False). Resplits: 100.

## E1 transitions

| | RR | RW | WR | WW | harm ρ | revised acc |
|---|---|---|---|---|---|---|
| raw | 450 | 498 | 32 | 139 | 52.5% | 43.1% |
| fallback | 727 | 221 | 32 | 139 | 23.3% | 67.8% |

Initial accuracy 84.7%; answer changed 28.2% (raw 55.9%); revision truncated 29.1% (loops 28.4%); format-failure regressions 277/498.

E1, E2, E2b-d and the diagnostics use all 1119 problems. The policy, baseline and E3 tables use the same fixed test half (n = 559).

## Policies, ungated and oracle (fixed test half)

| policy | ungated acc | ungated harm | gains | regressions | oracle acc |
|---|---|---|---|---|---|
| revision | 69.8% | 23.7% | 16.0 | 116.0 | 90.5% |
| resample_0 | 85.0% | 6.9% | 19.0 | 34.0 | 91.1% |
| resample_1 | 84.8% | 7.6% | 21.0 | 37.0 | 91.4% |
| resample_2 | 85.3% | 6.9% | 21.0 | 34.0 | 91.4% |
| resample_3 | 85.5% | 7.3% | 24.0 | 36.0 | 91.9% |
| resample_4 | 86.2% | 6.7% | 25.0 | 33.0 | 92.1% |
| sc6 | 91.2% | 0.6% | 23.0 | 3.0 | 91.8% |
| vote7 | 90.9% | 0.8% | 22.0 | 4.0 | 91.6% |
| resample_mean | 85.4% | 7.1% | 22.0 | 34.8 | 91.6% |

## Baselines (fixed test half)

| method | accuracy | harm | gain ret. | accept (all) |
|---|---|---|---|---|
| keep_initial | 87.7% | 0.0% | 0.0% | 0.0% |
| always_revise | 69.8% | 23.7% | 100.0% | 100.0% |
| vote_heuristic | 88.6% | 0.2% | 37.5% | 1.8% |
| self_consistency_6 | 91.2% | 0.6% | 100.0% | 100.0% |
| majority_7 | 90.9% | 0.8% | 100.0% | 100.0% |
| oracle_revision | 90.5% | 0.0% | 100.0% | 2.9% |

## Extra: full set (n = 1119), NOT comparable with the gated tables

| policy | ungated acc | ungated harm | oracle acc |
|---|---|---|---|
| revision | 67.8% | 23.3% | 87.6% |
| resample_0 | 84.0% | 7.1% | 90.0% |
| resample_1 | 83.5% | 7.7% | 90.0% |
| resample_2 | 82.7% | 8.1% | 89.5% |
| resample_3 | 84.1% | 7.5% | 90.4% |
| resample_4 | 84.5% | 7.1% | 90.5% |
| sc6 | 89.8% | 0.6% | 90.3% |
| vote7 | 89.5% | 0.9% | 90.3% |
| resample_mean | 83.8% | 7.5% | 90.1% |

## E2 AUROCs (revision policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.60 | 0.57 | 0.68 |
| S-sc0 | pre-revision | 0.89 | 0.48 | 0.91 |
| S-alt | pre-revision | 0.87 | 0.59 | 0.88 |
| S-vote | post-revision | 0.57 | 0.62 | 0.91 |
| S-conf | post-revision | 0.69 | 0.60 | 0.79 |
| S-agree1 | post-revision | 0.24 | 0.73 | 0.88 |
| S-nll1 | post-revision | 0.58 | 0.52 | 0.67 |
| S-vote+nll | post-revision | 0.61 | 0.65 | 0.92 |
| S-agree1+nll | post-revision | 0.25 | 0.74 | 0.91 |
| S-learned | post-revision | 0.27 | 0.78 | 0.87 |

## E2 AUROCs (resample_mean policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.60 | 0.54 | 0.56 |
| S-sc0 | pre-revision | 0.89 | 0.70 | 0.90 |
| S-alt | pre-revision | 0.87 | 0.87 | 0.89 |
| S-vote-k | policy-specific | 0.63 | 0.83 | 0.93 |
| S-agree-k | policy-specific | 0.19 | 0.67 | 0.89 |
| S-vote-k+nll | policy-specific | 0.67 | 0.84 | 0.93 |
| S-agree-k+nll | policy-specific | 0.20 | 0.68 | 0.90 |

## E2 AUROCs (sc6 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.60 | 0.53 | 0.55 |
| S-sc0 | pre-revision | 0.89 | 0.80 | 0.55 |
| S-alt | pre-revision | 0.87 | 0.96 | 0.66 |
| S-margin | policy-specific | 0.75 | 0.94 | 0.70 |
| S-margin+nll | policy-specific | 0.82 | 0.94 | 0.75 |

## E2 AUROCs (vote7 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.60 | 0.53 | 0.59 |
| S-sc0 | pre-revision | 0.89 | 0.78 | 0.68 |
| S-alt | pre-revision | 0.87 | 0.96 | 0.72 |
| S-margin | policy-specific | 0.74 | 0.94 | 0.75 |
| S-margin+nll | policy-specific | 0.81 | 0.94 | 0.79 |

## E3 gated methods at α = 0.01 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 87.7% | 0.6% | 18.8% | 2.9% | 5.2% | 1.03 | False |
| revision | S-nll | crc_acc | 87.7% | 0.2% | 6.2% | 0.7% | 1.3% | 1.01 | False |
| revision | S-sc0 | crc | 89.1% | 0.2% | 56.2% | 8.6% | 16.8% | 6.09 | False |
| revision | S-sc0 | crc_acc | 88.4% | 0.0% | 25.0% | 5.7% | 9.7% | 6.06 | False |
| revision | S-alt | crc | 88.2% | 0.4% | 31.2% | 5.4% | 9.0% | 6.05 | False |
| revision | S-alt | crc_acc | 88.0% | 0.2% | 18.8% | 2.3% | 3.9% | 6.02 | False |
| revision | S-vote | crc | 89.1% | 0.2% | 56.2% | 76.2% | 14.2% | 7.00 | False |
| revision | S-vote | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-conf | crc | 87.5% | 0.4% | 6.2% | 1.1% | 2.6% | 2.00 | False |
| revision | S-conf | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-agree1 | crc | 88.7% | 0.2% | 43.8% | 69.8% | 5.2% | 7.00 | False |
| revision | S-agree1 | crc_acc | 88.7% | 0.2% | 43.8% | 69.8% | 5.2% | 7.00 | False |
| revision | S-nll1 | crc | 87.3% | 0.6% | 6.2% | 6.4% | 3.9% | 2.00 | False |
| revision | S-nll1 | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-vote+nll | crc | 89.4% | 0.2% | 68.8% | 76.6% | 15.5% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 89.1% | 0.4% | 62.5% | 70.5% | 7.7% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 88.7% | 0.2% | 43.8% | 69.4% | 5.2% | 7.00 | False |
| revision | S-learned | crc | 88.7% | 0.4% | 50.0% | 63.5% | 7.7% | 7.00 | False |
| revision | S-learned | crc_acc | 88.7% | 0.2% | 43.8% | 56.0% | 5.2% | 7.00 | False |
| resample_mean | S-nll | crc | 87.8% | 0.2% | 6.8% | 2.3% | 6.0% | 1.02 | 0 |
| resample_mean | S-nll | crc_acc | 87.8% | 0.1% | 6.0% | 1.6% | 5.0% | 1.02 | 0 |
| resample_mean | S-sc0 | crc | 89.8% | 0.4% | 62.9% | 5.7% | 37.9% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 89.8% | 0.4% | 62.9% | 5.7% | 37.9% | 6.00 | 0 |
| resample_mean | S-alt | crc | 89.5% | 0.3% | 54.8% | 2.9% | 18.4% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 89.5% | 0.3% | 54.8% | 2.9% | 18.4% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 90.3% | 0.4% | 75.8% | 4.3% | 28.7% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 90.2% | 0.4% | 73.9% | 4.1% | 27.8% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 89.7% | 0.3% | 59.6% | 84.1% | 18.7% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 89.7% | 0.3% | 59.6% | 84.1% | 18.7% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 90.1% | 0.9% | 82.0% | 38.2% | 39.0% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 90.1% | 0.7% | 75.5% | 15.9% | 33.2% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 89.6% | 1.2% | 76.9% | 87.6% | 29.8% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 89.7% | 0.7% | 67.9% | 85.8% | 24.2% | 6.00 | 0 |
| sc6 | S-nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 91.2% | 0.6% | 100.0% | 8.6% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 91.2% | 0.6% | 100.0% | 10.7% | 97.1% | 6.00 | True |
| sc6 | S-margin | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| vote7 | S-nll | crc | 90.0% | 0.8% | 77.3% | 66.2% | 68.6% | 7.00 | False |
| vote7 | S-nll | crc_acc | 90.0% | 0.8% | 77.3% | 61.2% | 68.6% | 7.00 | False |
| vote7 | S-sc0 | crc | 90.2% | 0.4% | 72.7% | 5.7% | 77.1% | 7.00 | False |
| vote7 | S-sc0 | crc_acc | 90.2% | 0.4% | 72.7% | 5.7% | 77.1% | 7.00 | False |
| vote7 | S-alt | crc | 89.6% | 0.2% | 54.5% | 2.3% | 37.1% | 7.00 | False |
| vote7 | S-alt | crc_acc | 89.6% | 0.2% | 54.5% | 2.3% | 37.1% | 7.00 | False |
| vote7 | S-margin | crc | 90.2% | 0.6% | 77.3% | 4.7% | 74.3% | 7.00 | False |
| vote7 | S-margin | crc_acc | 90.2% | 0.6% | 77.3% | 4.7% | 74.3% | 7.00 | False |
| vote7 | S-margin+nll | crc | 90.9% | 0.8% | 100.0% | 5.9% | 94.3% | 7.00 | False |
| vote7 | S-margin+nll | crc_acc | 90.9% | 0.8% | 100.0% | 5.9% | 94.3% | 7.00 | False |

## E3 gated methods at α = 0.02 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 86.8% | 1.8% | 25.0% | 5.9% | 10.3% | 1.06 | False |
| revision | S-nll | crc_acc | 87.7% | 0.2% | 6.2% | 0.7% | 1.3% | 1.01 | False |
| revision | S-sc0 | crc | 89.1% | 0.2% | 56.2% | 8.6% | 16.8% | 6.09 | False |
| revision | S-sc0 | crc_acc | 88.4% | 0.0% | 25.0% | 5.7% | 9.7% | 6.06 | False |
| revision | S-alt | crc | 88.6% | 0.8% | 56.2% | 10.7% | 15.5% | 6.11 | False |
| revision | S-alt | crc_acc | 88.0% | 0.2% | 18.8% | 2.3% | 3.9% | 6.02 | False |
| revision | S-vote | crc | 89.4% | 0.4% | 75.0% | 77.6% | 19.4% | 7.00 | False |
| revision | S-vote | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-conf | crc | 87.3% | 1.6% | 37.5% | 5.7% | 12.9% | 2.00 | False |
| revision | S-conf | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-agree1 | crc | 88.7% | 0.2% | 43.8% | 69.8% | 5.2% | 7.00 | False |
| revision | S-agree1 | crc_acc | 88.7% | 0.2% | 43.8% | 69.8% | 5.2% | 7.00 | False |
| revision | S-nll1 | crc | 86.6% | 1.4% | 6.2% | 9.5% | 7.7% | 2.00 | False |
| revision | S-nll1 | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-vote+nll | crc | 89.6% | 0.4% | 81.2% | 77.8% | 20.0% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 88.9% | 1.2% | 81.2% | 72.8% | 13.5% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 88.7% | 0.2% | 43.8% | 69.4% | 5.2% | 7.00 | False |
| revision | S-learned | crc | 89.3% | 0.4% | 68.8% | 66.4% | 10.3% | 7.00 | False |
| revision | S-learned | crc_acc | 88.7% | 0.2% | 43.8% | 56.0% | 5.2% | 7.00 | False |
| resample_mean | S-nll | crc | 88.1% | 1.0% | 32.9% | 10.6% | 22.5% | 1.11 | 0 |
| resample_mean | S-nll | crc_acc | 87.9% | 0.7% | 21.2% | 6.7% | 15.0% | 1.07 | 0 |
| resample_mean | S-sc0 | crc | 90.0% | 1.1% | 83.5% | 8.6% | 53.7% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 90.0% | 1.1% | 83.5% | 8.6% | 53.7% | 6.00 | 0 |
| resample_mean | S-alt | crc | 89.7% | 1.1% | 76.2% | 5.4% | 32.4% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 89.7% | 1.1% | 76.2% | 5.4% | 32.4% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 89.9% | 1.3% | 87.4% | 93.1% | 52.0% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 90.1% | 0.9% | 80.9% | 57.3% | 40.6% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 89.6% | 1.3% | 79.6% | 88.6% | 33.1% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 89.8% | 1.1% | 78.6% | 87.9% | 29.8% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 89.7% | 1.6% | 87.4% | 93.6% | 55.5% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 90.1% | 0.7% | 75.5% | 15.9% | 33.2% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 89.4% | 2.0% | 88.7% | 90.6% | 42.1% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 89.7% | 1.2% | 79.6% | 87.6% | 29.9% | 6.00 | 0 |
| sc6 | S-nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 91.2% | 0.6% | 100.0% | 8.6% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 91.2% | 0.6% | 100.0% | 10.7% | 97.1% | 6.00 | True |
| sc6 | S-margin | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| vote7 | S-nll | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 91.1% | 0.6% | 100.0% | 8.6% | 97.1% | 7.00 | True |
| vote7 | S-alt | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 90.9% | 0.8% | 100.0% | 10.7% | 94.3% | 7.00 | True |
| vote7 | S-margin | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 90.9% | 0.8% | 100.0% | 6.3% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 90.9% | 0.8% | 100.0% | 5.9% | 94.3% | 7.00 | True |

## E3 gated methods at α = 0.05 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 85.9% | 3.7% | 50.0% | 14.7% | 21.9% | 1.15 | False |
| revision | S-nll | crc_acc | 87.7% | 0.2% | 6.2% | 0.7% | 1.3% | 1.01 | False |
| revision | S-sc0 | crc | 88.6% | 1.8% | 87.5% | 16.8% | 25.8% | 6.17 | False |
| revision | S-sc0 | crc_acc | 88.4% | 0.0% | 25.0% | 5.7% | 9.7% | 6.06 | False |
| revision | S-alt | crc | 88.6% | 0.8% | 56.2% | 10.7% | 15.5% | 6.11 | False |
| revision | S-alt | crc_acc | 88.0% | 0.2% | 18.8% | 2.3% | 3.9% | 6.02 | False |
| revision | S-vote | crc | 89.6% | 0.4% | 81.2% | 78.0% | 20.6% | 7.00 | False |
| revision | S-vote | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-conf | crc | 85.5% | 4.9% | 75.0% | 43.3% | 29.0% | 2.00 | False |
| revision | S-conf | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-agree1 | crc | 88.7% | 1.4% | 81.2% | 73.5% | 15.5% | 7.00 | False |
| revision | S-agree1 | crc_acc | 88.7% | 0.2% | 43.8% | 69.8% | 5.2% | 7.00 | False |
| revision | S-nll1 | crc | 83.0% | 6.3% | 31.2% | 34.7% | 27.7% | 2.00 | False |
| revision | S-nll1 | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-vote+nll | crc | 88.6% | 1.8% | 87.5% | 79.4% | 25.8% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 87.8% | 2.4% | 81.2% | 75.1% | 20.0% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 88.7% | 0.2% | 43.8% | 69.4% | 5.2% | 7.00 | False |
| revision | S-learned | crc | 85.9% | 4.7% | 81.2% | 75.5% | 30.3% | 7.00 | False |
| revision | S-learned | crc_acc | 88.7% | 0.2% | 43.8% | 56.0% | 5.2% | 7.00 | False |
| resample_mean | S-nll | crc | 86.6% | 4.2% | 65.9% | 43.5% | 59.8% | 1.44 | 0 |
| resample_mean | S-nll | crc_acc | 88.0% | 0.7% | 23.7% | 7.9% | 16.0% | 1.08 | 0 |
| resample_mean | S-sc0 | crc | 88.3% | 3.3% | 92.2% | 13.9% | 73.2% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 90.0% | 1.1% | 83.5% | 8.6% | 53.7% | 6.00 | 0 |
| resample_mean | S-alt | crc | 88.8% | 2.7% | 89.3% | 10.7% | 56.9% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 89.6% | 1.3% | 80.2% | 6.4% | 36.9% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 88.3% | 3.5% | 94.8% | 96.2% | 74.1% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 90.1% | 0.9% | 80.9% | 57.3% | 40.6% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 89.2% | 2.1% | 86.8% | 90.9% | 43.8% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 89.7% | 1.3% | 81.9% | 88.7% | 33.9% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 87.9% | 4.0% | 95.8% | 96.9% | 78.8% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 90.1% | 0.7% | 75.5% | 15.9% | 33.2% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 88.1% | 3.7% | 93.0% | 94.5% | 65.4% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 89.7% | 1.2% | 79.6% | 87.6% | 29.9% | 6.00 | 0 |
| sc6 | S-nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 91.2% | 0.6% | 100.0% | 8.6% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 91.2% | 0.6% | 100.0% | 10.7% | 97.1% | 6.00 | True |
| sc6 | S-margin | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| vote7 | S-nll | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 91.1% | 0.6% | 100.0% | 8.6% | 97.1% | 7.00 | True |
| vote7 | S-alt | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 90.9% | 0.8% | 100.0% | 10.7% | 94.3% | 7.00 | True |
| vote7 | S-margin | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 90.9% | 0.8% | 100.0% | 6.3% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 90.9% | 0.8% | 100.0% | 5.9% | 94.3% | 7.00 | True |

## E3 gated methods at α = 0.1 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 82.8% | 8.0% | 75.0% | 36.5% | 40.6% | 1.36 | False |
| revision | S-nll | crc_acc | 87.7% | 0.2% | 6.2% | 0.7% | 1.3% | 1.01 | False |
| revision | S-sc0 | crc | 83.4% | 8.0% | 93.8% | 31.3% | 48.4% | 6.31 | False |
| revision | S-sc0 | crc_acc | 88.4% | 0.0% | 25.0% | 5.7% | 9.7% | 6.06 | False |
| revision | S-alt | crc | 83.4% | 8.0% | 93.8% | 30.8% | 48.4% | 6.31 | False |
| revision | S-alt | crc_acc | 88.0% | 0.2% | 18.8% | 2.3% | 3.9% | 6.02 | False |
| revision | S-vote | crc | 83.4% | 8.0% | 93.8% | 85.7% | 48.4% | 7.00 | False |
| revision | S-vote | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-conf | crc | 81.4% | 10.0% | 87.5% | 54.9% | 51.0% | 2.00 | False |
| revision | S-conf | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-agree1 | crc | 88.7% | 1.4% | 81.2% | 73.5% | 15.5% | 7.00 | False |
| revision | S-agree1 | crc_acc | 88.7% | 0.2% | 43.8% | 69.8% | 5.2% | 7.00 | False |
| revision | S-nll1 | crc | 80.0% | 10.8% | 62.5% | 57.8% | 52.3% | 2.00 | False |
| revision | S-nll1 | crc_acc | 87.7% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-vote+nll | crc | 82.6% | 8.8% | 93.8% | 86.4% | 51.0% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 88.6% | 0.0% | 31.2% | 0.9% | 3.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 84.1% | 6.9% | 87.5% | 81.0% | 38.7% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 88.7% | 0.2% | 43.8% | 69.4% | 5.2% | 7.00 | False |
| revision | S-learned | crc | 83.4% | 7.8% | 87.5% | 80.1% | 43.9% | 7.00 | False |
| revision | S-learned | crc_acc | 88.7% | 0.2% | 43.8% | 56.0% | 5.2% | 7.00 | False |
| resample_mean | S-nll | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 2.00 | 5 |
| resample_mean | S-nll | crc_acc | 88.0% | 0.7% | 23.7% | 7.9% | 16.0% | 1.08 | 5 |
| resample_mean | S-sc0 | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-sc0 | crc_acc | 90.0% | 1.1% | 83.5% | 8.6% | 53.7% | 6.00 | 5 |
| resample_mean | S-alt | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-alt | crc_acc | 89.6% | 1.3% | 80.2% | 6.4% | 36.9% | 6.00 | 5 |
| resample_mean | S-vote-k | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k | crc_acc | 90.1% | 0.9% | 80.9% | 57.3% | 40.6% | 6.00 | 5 |
| resample_mean | S-agree-k | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k | crc_acc | 89.7% | 1.3% | 81.9% | 88.7% | 33.9% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc_acc | 90.1% | 0.7% | 75.5% | 15.9% | 33.2% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc | 85.4% | 7.1% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc_acc | 89.7% | 1.2% | 79.6% | 87.6% | 29.9% | 6.00 | 5 |
| sc6 | S-nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 91.2% | 0.6% | 100.0% | 8.6% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 91.2% | 0.6% | 100.0% | 10.7% | 97.1% | 6.00 | True |
| sc6 | S-margin | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 91.2% | 0.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 91.2% | 0.6% | 100.0% | 6.1% | 100.0% | 6.00 | True |
| vote7 | S-nll | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 91.1% | 0.6% | 100.0% | 8.6% | 97.1% | 7.00 | True |
| vote7 | S-alt | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 90.9% | 0.8% | 100.0% | 10.7% | 94.3% | 7.00 | True |
| vote7 | S-margin | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 90.9% | 0.8% | 100.0% | 6.3% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 90.9% | 0.8% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 90.9% | 0.8% | 100.0% | 5.9% | 94.3% | 7.00 | True |

## E4 validity: primary score per policy, over 100 resplits

resample_mean averages the 5 separate resample experiments.

| policy | score | method | α | mean harm | 5% | 95% | mean gain ret. | mean accuracy |
|---|---|---|---|---|---|---|---|---|
| revision | S-vote+nll | crc | 0.01 | 0.8% | 0.2% | 1.7% | 76.6% | 86.2% |
| revision | S-vote+nll | crc | 0.02 | 1.9% | 0.6% | 3.4% | 84.5% | 85.5% |
| revision | S-vote+nll | crc | 0.05 | 4.9% | 2.7% | 7.4% | 89.1% | 83.1% |
| revision | S-vote+nll | crc | 0.1 | 10.0% | 7.3% | 12.9% | 91.3% | 78.8% |
| revision | S-vote+nll | crc_acc | 0.01 | 0.5% | 0.0% | 1.5% | 60.1% | 86.0% |
| revision | S-vote+nll | crc_acc | 0.02 | 0.6% | 0.0% | 1.5% | 61.6% | 85.9% |
| revision | S-vote+nll | crc_acc | 0.05 | 0.6% | 0.0% | 1.5% | 61.6% | 85.9% |
| revision | S-vote+nll | crc_acc | 0.1 | 0.6% | 0.0% | 1.5% | 61.6% | 85.9% |
| revision | S-vote+nll | naive | 0.01 | 1.1% | 0.2% | 2.3% | 80.5% | 86.1% |
| revision | S-vote+nll | naive | 0.02 | 2.1% | 0.9% | 3.4% | 84.6% | 85.3% |
| revision | S-vote+nll | naive | 0.05 | 5.1% | 2.8% | 7.6% | 89.5% | 82.9% |
| revision | S-vote+nll | naive | 0.1 | 10.1% | 7.3% | 13.1% | 91.3% | 78.7% |
| revision | — | ungated | — | 23.4% | 21.4% | 25.3% | 100.0% | 67.7% |
| revision | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 87.5% |
| resample_mean | S-vote-k+nll | crc | 0.01 | 0.8% | 0.0% | 2.0% | 82.4% | 88.4% |
| resample_mean | S-vote-k+nll | crc | 0.02 | 1.8% | 0.6% | 3.5% | 91.0% | 88.0% |
| resample_mean | S-vote-k+nll | crc | 0.05 | 4.8% | 2.6% | 7.1% | 98.2% | 85.9% |
| resample_mean | S-vote-k+nll | crc | 0.1 | 7.4% | 5.9% | 8.8% | 100.0% | 83.8% |
| resample_mean | S-vote-k+nll | crc_acc | 0.01 | 0.5% | 0.0% | 1.2% | 77.4% | 88.4% |
| resample_mean | S-vote-k+nll | crc_acc | 0.02 | 0.6% | 0.1% | 1.6% | 79.4% | 88.4% |
| resample_mean | S-vote-k+nll | crc_acc | 0.05 | 0.6% | 0.1% | 1.6% | 79.5% | 88.4% |
| resample_mean | S-vote-k+nll | crc_acc | 0.1 | 0.6% | 0.1% | 1.6% | 79.5% | 88.4% |
| resample_mean | S-vote-k+nll | naive | 0.01 | 1.0% | 0.0% | 2.2% | 85.2% | 88.4% |
| resample_mean | S-vote-k+nll | naive | 0.02 | 2.0% | 0.7% | 3.8% | 92.1% | 87.9% |
| resample_mean | S-vote-k+nll | naive | 0.05 | 5.0% | 2.8% | 7.3% | 98.4% | 85.8% |
| resample_mean | S-vote-k+nll | naive | 0.1 | 7.4% | 5.9% | 8.8% | 100.0% | 83.8% |
| resample_mean | — | ungated | — | 7.4% | 5.9% | 8.8% | 100.0% | 83.8% |
| resample_mean | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 90.0% |
| sc6 | S-margin+nll | crc | 0.01 | 0.6% | 0.0% | 1.0% | 93.8% | 89.4% |
| sc6 | S-margin+nll | crc | 0.02 | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | S-margin+nll | crc | 0.05 | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | S-margin+nll | crc | 0.1 | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | S-margin+nll | crc_acc | 0.01 | 0.6% | 0.0% | 1.0% | 90.2% | 89.2% |
| sc6 | S-margin+nll | crc_acc | 0.02 | 0.6% | 0.2% | 1.0% | 97.0% | 89.6% |
| sc6 | S-margin+nll | crc_acc | 0.05 | 0.6% | 0.2% | 1.0% | 97.0% | 89.6% |
| sc6 | S-margin+nll | crc_acc | 0.1 | 0.6% | 0.2% | 1.0% | 97.0% | 89.6% |
| sc6 | S-margin+nll | naive | 0.01 | 0.6% | 0.0% | 1.0% | 98.0% | 89.7% |
| sc6 | S-margin+nll | naive | 0.02 | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | S-margin+nll | naive | 0.05 | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | S-margin+nll | naive | 0.1 | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | — | ungated | — | 0.6% | 0.2% | 1.0% | 100.0% | 89.8% |
| sc6 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 90.3% |
| vote7 | S-margin+nll | crc | 0.01 | 0.7% | 0.0% | 1.5% | 91.3% | 89.1% |
| vote7 | S-margin+nll | crc | 0.02 | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | S-margin+nll | crc | 0.05 | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | S-margin+nll | crc | 0.1 | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | S-margin+nll | crc_acc | 0.01 | 0.7% | 0.0% | 1.3% | 88.9% | 89.0% |
| vote7 | S-margin+nll | crc_acc | 0.02 | 0.8% | 0.4% | 1.3% | 98.1% | 89.4% |
| vote7 | S-margin+nll | crc_acc | 0.05 | 0.8% | 0.4% | 1.3% | 98.1% | 89.4% |
| vote7 | S-margin+nll | crc_acc | 0.1 | 0.8% | 0.4% | 1.3% | 98.1% | 89.4% |
| vote7 | S-margin+nll | naive | 0.01 | 0.8% | 0.0% | 1.5% | 96.6% | 89.3% |
| vote7 | S-margin+nll | naive | 0.02 | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | S-margin+nll | naive | 0.05 | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | S-margin+nll | naive | 0.1 | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | — | ungated | — | 0.9% | 0.4% | 1.5% | 100.0% | 89.3% |
| vote7 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 90.1% |

### All scores: mean harm / mean gain retention / mean accuracy over resplits

| policy | score | method | α = 0.01 | α = 0.02 | α = 0.05 | α = 0.1 |
|---|---|---|---|---|---|---|
| revision | S-nll | crc | 0.7% / 17.5% / 84.6% | 1.9% / 23.5% / 83.8% | 4.8% / 45.7% / 81.9% | 9.9% / 63.6% / 78.1% |
| revision | S-nll | crc_acc | 0.2% / 7.1% / 84.7% | 0.2% / 7.1% / 84.7% | 0.2% / 7.1% / 84.7% | 0.2% / 7.1% / 84.7% |
| revision | S-sc0 | crc | 0.5% / 60.9% / 86.0% | 1.5% / 74.6% / 85.6% | 2.8% / 88.1% / 84.9% | 8.3% / 91.0% / 80.3% |
| revision | S-sc0 | crc_acc | 0.4% / 55.5% / 85.9% | 0.4% / 56.2% / 85.9% | 0.4% / 56.2% / 85.9% | 0.4% / 56.2% / 85.9% |
| revision | S-alt | crc | 0.6% / 44.2% / 85.4% | 1.2% / 67.7% / 85.6% | 1.2% / 68.4% / 85.6% | 8.2% / 89.8% / 80.3% |
| revision | S-alt | crc_acc | 0.4% / 37.2% / 85.4% | 0.8% / 48.4% / 85.3% | 0.8% / 48.4% / 85.3% | 0.8% / 48.4% / 85.3% |
| revision | S-vote | crc | 0.6% / 68.4% / 86.1% | 1.5% / 83.4% / 85.8% | 3.9% / 87.1% / 83.9% | 8.4% / 91.0% / 80.2% |
| revision | S-vote | crc_acc | 0.4% / 56.7% / 85.9% | 0.6% / 59.3% / 85.9% | 0.6% / 59.3% / 85.9% | 0.6% / 59.3% / 85.9% |
| revision | S-conf | crc | 0.8% / 15.6% / 84.5% | 1.8% / 33.8% / 84.1% | 4.8% / 61.4% / 82.4% | 10.0% / 81.7% / 78.6% |
| revision | S-conf | crc_acc | 0.2% / 4.0% / 84.6% | 0.3% / 5.3% / 84.6% | 0.3% / 5.3% / 84.6% | 0.3% / 5.3% / 84.6% |
| revision | S-agree1 | crc | 0.4% / 58.9% / 86.1% | 0.7% / 61.4% / 85.9% | 2.5% / 81.9% / 84.9% | 2.5% / 81.9% / 84.9% |
| revision | S-agree1 | crc_acc | 0.3% / 54.1% / 85.9% | 0.4% / 54.2% / 85.9% | 0.4% / 54.2% / 85.9% | 0.4% / 54.2% / 85.9% |
| revision | S-nll1 | crc | 0.8% / 5.6% / 84.1% | 1.9% / 10.9% / 83.4% | 4.9% / 35.0% / 81.6% | 10.0% / 71.9% / 78.2% |
| revision | S-nll1 | crc_acc | 0.1% / 0.1% / 84.6% | 0.1% / 0.1% / 84.6% | 0.1% / 0.1% / 84.6% | 0.1% / 0.1% / 84.6% |
| revision | S-vote+nll | crc | 0.8% / 76.6% / 86.2% | 1.9% / 84.5% / 85.5% | 4.9% / 89.1% / 83.1% | 10.0% / 91.3% / 78.8% |
| revision | S-vote+nll | crc_acc | 0.5% / 60.1% / 86.0% | 0.6% / 61.6% / 85.9% | 0.6% / 61.6% / 85.9% | 0.6% / 61.6% / 85.9% |
| revision | S-agree1+nll | crc | 0.8% / 68.8% / 85.9% | 1.9% / 78.8% / 85.3% | 4.9% / 86.0% / 83.0% | 10.0% / 88.8% / 78.8% |
| revision | S-agree1+nll | crc_acc | 0.4% / 57.8% / 86.0% | 0.4% / 58.0% / 86.0% | 0.4% / 58.0% / 86.0% | 0.4% / 58.0% / 86.0% |
| revision | S-learned | crc | 0.9% / 66.9% / 85.8% | 1.9% / 81.5% / 85.4% | 4.9% / 84.6% / 82.9% | 10.0% / 88.1% / 78.7% |
| revision | S-learned | crc_acc | 0.6% / 53.7% / 85.7% | 0.7% / 55.3% / 85.7% | 0.7% / 55.3% / 85.7% | 0.7% / 55.3% / 85.7% |
| resample_mean | S-nll | crc | 0.8% / 22.6% / 85.2% | 1.8% / 43.8% / 85.5% | 4.7% / 67.2% / 84.3% | 7.4% / 99.8% / 83.7% |
| resample_mean | S-nll | crc_acc | 0.4% / 15.7% / 85.2% | 1.1% / 29.3% / 85.3% | 1.4% / 34.5% / 85.3% | 1.5% / 34.8% / 85.3% |
| resample_mean | S-sc0 | crc | 0.5% / 50.0% / 87.0% | 1.2% / 83.8% / 88.1% | 3.9% / 96.1% / 86.5% | 7.4% / 100.0% / 83.8% |
| resample_mean | S-sc0 | crc_acc | 0.5% / 50.0% / 87.0% | 1.1% / 80.8% / 88.1% | 1.2% / 82.6% / 88.1% | 1.2% / 82.6% / 88.1% |
| resample_mean | S-alt | crc | 0.3% / 55.5% / 87.4% | 1.2% / 78.5% / 87.9% | 2.6% / 91.2% / 87.4% | 7.4% / 99.9% / 83.8% |
| resample_mean | S-alt | crc_acc | 0.3% / 55.5% / 87.4% | 1.0% / 74.7% / 87.8% | 1.1% / 76.1% / 87.8% | 1.1% / 76.1% / 87.8% |
| resample_mean | S-vote-k | crc | 0.5% / 76.0% / 88.4% | 1.4% / 87.6% / 88.2% | 4.1% / 97.3% / 86.4% | 7.4% / 100.0% / 83.8% |
| resample_mean | S-vote-k | crc_acc | 0.4% / 75.1% / 88.3% | 0.7% / 79.3% / 88.4% | 0.7% / 79.3% / 88.4% | 0.7% / 79.3% / 88.4% |
| resample_mean | S-agree-k | crc | 0.3% / 60.9% / 87.7% | 1.3% / 80.3% / 87.9% | 2.1% / 88.9% / 87.7% | 7.4% / 99.9% / 83.8% |
| resample_mean | S-agree-k | crc_acc | 0.3% / 60.9% / 87.7% | 0.9% / 75.2% / 87.9% | 1.1% / 77.3% / 87.9% | 1.1% / 77.3% / 87.9% |
| resample_mean | S-vote-k+nll | crc | 0.8% / 82.4% / 88.4% | 1.8% / 91.0% / 88.0% | 4.8% / 98.2% / 85.9% | 7.4% / 100.0% / 83.8% |
| resample_mean | S-vote-k+nll | crc_acc | 0.5% / 77.4% / 88.4% | 0.6% / 79.4% / 88.4% | 0.6% / 79.5% / 88.4% | 0.6% / 79.5% / 88.4% |
| resample_mean | S-agree-k+nll | crc | 0.8% / 73.4% / 88.0% | 1.9% / 87.3% / 87.8% | 4.8% / 95.4% / 85.7% | 7.4% / 100.0% / 83.8% |
| resample_mean | S-agree-k+nll | crc_acc | 0.6% / 68.6% / 87.9% | 0.9% / 75.1% / 88.0% | 0.9% / 75.7% / 88.0% | 0.9% / 75.7% / 88.0% |
| sc6 | S-nll | crc | 0.6% / 88.1% / 89.1% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-nll | crc_acc | 0.6% / 85.4% / 89.0% | 0.6% / 98.6% / 89.7% | 0.6% / 98.6% / 89.7% | 0.6% / 98.6% / 89.7% |
| sc6 | S-sc0 | crc | 0.5% / 80.5% / 88.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-sc0 | crc_acc | 0.5% / 80.5% / 88.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-alt | crc | 0.5% / 82.3% / 88.9% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-alt | crc_acc | 0.5% / 81.8% / 88.9% | 0.6% / 99.5% / 89.7% | 0.6% / 99.5% / 89.7% | 0.6% / 99.5% / 89.7% |
| sc6 | S-margin | crc | 0.5% / 86.5% / 89.1% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-margin | crc_acc | 0.5% / 86.0% / 89.1% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-margin+nll | crc | 0.6% / 93.8% / 89.4% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% | 0.6% / 100.0% / 89.8% |
| sc6 | S-margin+nll | crc_acc | 0.6% / 90.2% / 89.2% | 0.6% / 97.0% / 89.6% | 0.6% / 97.0% / 89.6% | 0.6% / 97.0% / 89.6% |
| vote7 | S-nll | crc | 0.8% / 75.5% / 88.2% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% |
| vote7 | S-nll | crc_acc | 0.7% / 69.9% / 87.9% | 0.9% / 98.6% / 89.3% | 0.9% / 98.6% / 89.3% | 0.9% / 98.6% / 89.3% |
| vote7 | S-sc0 | crc | 0.7% / 76.3% / 88.3% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% |
| vote7 | S-sc0 | crc_acc | 0.6% / 76.3% / 88.4% | 0.7% / 100.0% / 89.5% | 0.7% / 100.0% / 89.5% | 0.7% / 100.0% / 89.5% |
| vote7 | S-alt | crc | 0.5% / 70.5% / 88.1% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% |
| vote7 | S-alt | crc_acc | 0.5% / 70.1% / 88.1% | 0.9% / 98.5% / 89.3% | 0.9% / 98.5% / 89.3% | 0.9% / 98.5% / 89.3% |
| vote7 | S-margin | crc | 0.7% / 81.7% / 88.6% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% |
| vote7 | S-margin | crc_acc | 0.7% / 79.9% / 88.5% | 0.9% / 99.5% / 89.3% | 0.9% / 99.5% / 89.3% | 0.9% / 99.5% / 89.3% |
| vote7 | S-margin+nll | crc | 0.7% / 91.3% / 89.1% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% | 0.9% / 100.0% / 89.3% |
| vote7 | S-margin+nll | crc_acc | 0.7% / 88.9% / 89.0% | 0.8% / 98.1% / 89.4% | 0.8% / 98.1% / 89.4% | 0.8% / 98.1% / 89.4% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.01)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 0.0% | 1.9% | 0.0% | 77.5% |
| 100 | 100/100 | 0.9% | 1.9% | 70.3% | 81.9% |
| 200 | 100/100 | 1.1% | 1.6% | 74.8% | 82.7% |
| 500 | 0/100 | — | — | — | — |
| 1000 | 0/100 | — | — | — | — |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.02)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 1.9% | 3.5% | 77.5% | 85.8% |
| 100 | 100/100 | 1.9% | 2.8% | 81.9% | 85.3% |
| 200 | 100/100 | 2.1% | 2.6% | 84.1% | 85.4% |
| 500 | 0/100 | — | — | — | — |
| 1000 | 0/100 | — | — | — | — |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.05)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 3.5% | 5.7% | 85.8% | 88.9% |
| 100 | 100/100 | 4.8% | 5.8% | 88.6% | 89.8% |
| 200 | 100/100 | 5.0% | 5.4% | 88.9% | 89.6% |
| 500 | 0/100 | — | — | — | — |
| 1000 | 0/100 | — | — | — | — |

## E2b revision fix rate among initially-wrong, by # samples agreeing with y0

| agree | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| fixed / n | 13/81 | 7/29 | 4/15 | 4/12 | 1/10 | 3/24 |
| by # correct samples (analysis only) | 6/56 | 7/34 | 6/20 | 2/27 | 4/21 | 7/13 |

## Diagnostics

```
{
 "recovery_overlap": {
  "revision": 32,
  "sc6": 63,
  "both_rev_sc6": 15,
  "resample_any": 113,
  "both_rev_resample_any": 26
 },
 "revision_fixes_no_correct_sample": {
  "fixes": 32,
  "none_correct": 6,
  "none_correct_y0_extracted": 6,
  "none_correct_y0_missing": 0
 },
 "changed_revision_equals_top_alternative": {
  "n_changed": 315,
  "share": 0.12698412698412698
 },
 "n_initial_loops": 19,
 "s_conf_sanity": {
  "corr_with_log_len_ratio": 0.30598281540909006,
  "corr_with_copies_y0": 0.12379967784740485,
  "copies_y0_rate": 0.1456657730116175,
  "note": "copies_y0 uses text tails when full texts are absent"
 }
}
```
