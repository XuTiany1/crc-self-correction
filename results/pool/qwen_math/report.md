# Analysis: qwen × math (pool, n = 4000)

Score params: `results/frozen/score_params_qwen.json` (fitted on 1000 MATH dev rows of qwen, partial = False). Resplits: 100.

## E1 transitions

| | RR | RW | WR | WW | harm ρ | revised acc |
|---|---|---|---|---|---|---|
| raw | 2957 | 64 | 48 | 931 | 2.1% | 75.1% |
| fallback | 2957 | 64 | 48 | 931 | 2.1% | 75.1% |

Initial accuracy 75.5%; answer changed 5.7% (raw 5.8%); revision truncated 0.8% (loops 0.4%); format-failure regressions 0/64.

E1, E2, E2b-d and the diagnostics use all 4000 problems. The policy, baseline and E3 tables use the same fixed test half (n = 2000).

## Policies, ungated and oracle (fixed test half)

| policy | ungated acc | ungated harm | gains | regressions | oracle acc |
|---|---|---|---|---|---|
| revision | 75.6% | 1.9% | 30.0 | 29.0 | 77.0% |
| resample_0 | 73.9% | 9.1% | 103.0 | 137.0 | 80.7% |
| resample_1 | 74.5% | 9.0% | 115.0 | 136.0 | 81.3% |
| resample_2 | 74.8% | 8.6% | 115.0 | 130.0 | 81.3% |
| resample_3 | 75.1% | 8.4% | 119.0 | 127.0 | 81.5% |
| resample_4 | 74.1% | 9.1% | 108.0 | 138.0 | 81.0% |
| sc6 | 79.8% | 1.5% | 109.0 | 23.0 | 81.0% |
| vote7 | 79.0% | 0.9% | 82.0 | 13.0 | 79.7% |
| resample_mean | 74.5% | 8.8% | 112.0 | 133.6 | 81.2% |

## Baselines (fixed test half)

| method | accuracy | harm | gain ret. | accept (all) |
|---|---|---|---|---|
| keep_initial | 75.5% | 0.0% | 0.0% | 0.0% |
| always_revise | 75.6% | 1.9% | 100.0% | 100.0% |
| vote_heuristic | 76.4% | 0.2% | 66.7% | 1.7% |
| self_consistency_6 | 79.8% | 1.5% | 100.0% | 100.0% |
| majority_7 | 79.0% | 0.9% | 100.0% | 100.0% |
| oracle_revision | 77.0% | 0.0% | 100.0% | 1.5% |

## Extra: full set (n = 4000), NOT comparable with the gated tables

| policy | ungated acc | ungated harm | oracle acc |
|---|---|---|---|
| revision | 75.1% | 2.1% | 76.7% |
| resample_0 | 74.6% | 8.9% | 81.3% |
| resample_1 | 74.9% | 9.0% | 81.7% |
| resample_2 | 74.7% | 8.7% | 81.2% |
| resample_3 | 74.4% | 8.9% | 81.1% |
| resample_4 | 74.7% | 9.0% | 81.5% |
| sc6 | 80.1% | 1.5% | 81.2% |
| vote7 | 79.2% | 0.8% | 79.8% |
| resample_mean | 74.6% | 8.9% | 81.4% |

## E2 AUROCs (revision policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.67 | 0.44 | 0.41 |
| S-sc0 | pre-revision | 0.94 | 0.55 | 0.90 |
| S-alt | pre-revision | 0.91 | 0.73 | 0.88 |
| S-vote | post-revision | 0.51 | 0.78 | 0.90 |
| S-conf | post-revision | 0.76 | 0.41 | 0.59 |
| S-agree1 | post-revision | 0.07 | 0.76 | 0.85 |
| S-nll1 | post-revision | 0.65 | 0.41 | 0.68 |
| S-vote+nll | post-revision | 0.66 | 0.77 | 0.90 |
| S-agree1+nll | post-revision | 0.08 | 0.75 | 0.83 |
| S-learned | post-revision | 0.09 | 0.72 | 0.74 |

## E2 AUROCs (resample_mean policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.67 | 0.47 | 0.56 |
| S-sc0 | pre-revision | 0.94 | 0.58 | 0.81 |
| S-alt | pre-revision | 0.91 | 0.81 | 0.84 |
| S-vote-k | policy-specific | 0.57 | 0.75 | 0.87 |
| S-agree-k | policy-specific | 0.12 | 0.74 | 0.83 |
| S-vote-k+nll | policy-specific | 0.66 | 0.76 | 0.88 |
| S-agree-k+nll | policy-specific | 0.14 | 0.74 | 0.85 |

## E2 AUROCs (sc6 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.67 | 0.44 | 0.44 |
| S-sc0 | pre-revision | 0.94 | 0.71 | 0.60 |
| S-alt | pre-revision | 0.91 | 0.90 | 0.60 |
| S-margin | policy-specific | 0.71 | 0.92 | 0.68 |
| S-margin+nll | policy-specific | 0.82 | 0.91 | 0.67 |

## E2 AUROCs (vote7 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.67 | 0.43 | 0.38 |
| S-sc0 | pre-revision | 0.94 | 0.71 | 0.75 |
| S-alt | pre-revision | 0.91 | 0.93 | 0.48 |
| S-margin | policy-specific | 0.63 | 0.95 | 0.63 |
| S-margin+nll | policy-specific | 0.77 | 0.95 | 0.60 |

## E3 gated methods at α = 0.01 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 75.8% | 0.5% | 43.3% | 19.8% | 42.0% | 1.20 | False |
| revision | S-nll | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 1.00 | False |
| revision | S-sc0 | crc | 76.5% | 0.5% | 90.0% | 30.3% | 77.3% | 6.30 | False |
| revision | S-sc0 | crc_acc | 76.4% | 0.0% | 56.7% | 13.7% | 47.1% | 6.14 | False |
| revision | S-alt | crc | 76.5% | 0.3% | 80.0% | 18.6% | 54.6% | 6.19 | False |
| revision | S-alt | crc_acc | 76.3% | 0.2% | 60.0% | 7.9% | 27.7% | 6.08 | False |
| revision | S-vote | crc | 76.6% | 0.4% | 90.0% | 98.6% | 75.6% | 7.00 | False |
| revision | S-vote | crc_acc | 76.6% | 0.2% | 80.0% | 97.6% | 59.7% | 7.00 | False |
| revision | S-conf | crc | 76.2% | 0.3% | 56.7% | 25.9% | 49.6% | 2.00 | False |
| revision | S-conf | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-agree1 | crc | 76.4% | 0.6% | 90.0% | 85.8% | 44.5% | 7.00 | False |
| revision | S-agree1 | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 19.3% | 7.00 | False |
| revision | S-nll1 | crc | 75.8% | 0.9% | 66.7% | 66.0% | 64.7% | 2.00 | False |
| revision | S-nll1 | crc_acc | 75.6% | 0.5% | 30.0% | 42.5% | 37.8% | 2.00 | False |
| revision | S-vote+nll | crc | 76.6% | 0.5% | 93.3% | 98.7% | 78.2% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 76.6% | 0.2% | 80.0% | 92.9% | 56.3% | 7.00 | False |
| revision | S-agree1+nll | crc | 76.3% | 0.8% | 90.0% | 87.9% | 52.9% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 76.1% | 0.2% | 50.0% | 73.7% | 19.3% | 7.00 | False |
| revision | S-learned | crc | 76.1% | 0.7% | 73.3% | 81.8% | 42.0% | 7.00 | False |
| revision | S-learned | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 21.0% | 7.00 | False |
| resample_mean | S-nll | crc | 75.7% | 0.7% | 12.8% | 6.1% | 13.0% | 1.06 | 0 |
| resample_mean | S-nll | crc_acc | 75.6% | 0.6% | 8.8% | 4.4% | 9.4% | 1.04 | 0 |
| resample_mean | S-sc0 | crc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | 0 |
| resample_mean | S-alt | crc | 77.1% | 0.6% | 36.8% | 3.5% | 13.1% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 77.1% | 0.6% | 36.8% | 3.5% | 13.1% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 78.0% | 0.7% | 53.6% | 5.2% | 20.6% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 78.0% | 0.7% | 53.6% | 5.2% | 20.6% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 77.1% | 0.6% | 36.4% | 70.8% | 12.3% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 77.1% | 0.6% | 36.4% | 70.8% | 12.3% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 78.4% | 1.0% | 63.9% | 7.8% | 28.6% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 78.3% | 1.0% | 63.2% | 7.6% | 27.9% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 77.9% | 0.9% | 54.4% | 75.1% | 20.0% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 77.8% | 0.9% | 53.1% | 74.9% | 19.7% | 6.00 | 0 |
| sc6 | S-nll | crc | 77.9% | 0.7% | 52.3% | 35.9% | 56.3% | 6.00 | False |
| sc6 | S-nll | crc_acc | 77.8% | 0.7% | 51.4% | 34.4% | 55.5% | 6.00 | False |
| sc6 | S-sc0 | crc | 78.9% | 0.9% | 74.3% | 13.7% | 82.8% | 6.00 | False |
| sc6 | S-sc0 | crc_acc | 78.9% | 0.9% | 74.3% | 13.7% | 82.8% | 6.00 | False |
| sc6 | S-alt | crc | 79.0% | 0.9% | 77.1% | 7.9% | 57.6% | 6.00 | False |
| sc6 | S-alt | crc_acc | 79.0% | 0.9% | 77.1% | 7.9% | 57.6% | 6.00 | False |
| sc6 | S-margin | crc | 78.6% | 0.9% | 67.9% | 6.7% | 55.9% | 6.00 | False |
| sc6 | S-margin | crc_acc | 78.6% | 0.9% | 67.9% | 6.7% | 55.9% | 6.00 | False |
| sc6 | S-margin+nll | crc | 79.2% | 1.1% | 81.7% | 9.6% | 80.7% | 6.00 | False |
| sc6 | S-margin+nll | crc_acc | 79.2% | 1.1% | 81.7% | 9.6% | 80.7% | 6.00 | False |
| vote7 | S-nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 79.0% | 0.8% | 100.0% | 19.8% | 98.7% | 7.00 | True |
| vote7 | S-alt | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 79.0% | 0.9% | 100.0% | 40.1% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 79.0% | 0.9% | 100.0% | 7.4% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 79.0% | 0.9% | 98.8% | 7.3% | 98.7% | 7.00 | True |

## E3 gated methods at α = 0.02 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 75.7% | 1.2% | 70.0% | 51.4% | 72.3% | 1.51 | False |
| revision | S-nll | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 1.00 | False |
| revision | S-sc0 | crc | 76.1% | 1.1% | 96.7% | 40.4% | 88.2% | 6.40 | False |
| revision | S-sc0 | crc_acc | 76.4% | 0.0% | 56.7% | 13.7% | 47.1% | 6.14 | False |
| revision | S-alt | crc | 76.1% | 1.1% | 96.7% | 40.1% | 88.2% | 6.40 | False |
| revision | S-alt | crc_acc | 76.3% | 0.2% | 60.0% | 7.9% | 27.7% | 6.08 | False |
| revision | S-vote | crc | 76.1% | 1.1% | 96.7% | 99.3% | 88.2% | 7.00 | False |
| revision | S-vote | crc_acc | 76.6% | 0.2% | 80.0% | 97.6% | 59.7% | 7.00 | False |
| revision | S-conf | crc | 75.7% | 1.5% | 86.7% | 88.2% | 88.2% | 2.00 | False |
| revision | S-conf | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | False |
| revision | S-agree1 | crc | 76.4% | 0.6% | 90.0% | 85.8% | 44.5% | 7.00 | False |
| revision | S-agree1 | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 19.3% | 7.00 | False |
| revision | S-nll1 | crc | 75.7% | 1.7% | 96.7% | 94.0% | 93.3% | 2.00 | False |
| revision | S-nll1 | crc_acc | 75.6% | 0.5% | 30.0% | 42.5% | 37.8% | 2.00 | False |
| revision | S-vote+nll | crc | 75.8% | 1.6% | 96.7% | 99.7% | 95.0% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 76.6% | 0.2% | 80.0% | 92.9% | 56.3% | 7.00 | False |
| revision | S-agree1+nll | crc | 76.0% | 1.4% | 100.0% | 95.8% | 84.9% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 76.1% | 0.2% | 50.0% | 73.7% | 19.3% | 7.00 | False |
| revision | S-learned | crc | 75.7% | 1.7% | 93.3% | 91.1% | 73.1% | 7.00 | False |
| revision | S-learned | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 21.0% | 7.00 | False |
| resample_mean | S-nll | crc | 76.0% | 1.6% | 29.8% | 14.6% | 27.6% | 1.15 | 0 |
| resample_mean | S-nll | crc_acc | 75.6% | 0.6% | 10.1% | 4.9% | 10.6% | 1.05 | 0 |
| resample_mean | S-sc0 | crc | 77.7% | 1.4% | 56.7% | 13.7% | 52.9% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 77.7% | 1.4% | 56.7% | 13.7% | 52.9% | 6.00 | 0 |
| resample_mean | S-alt | crc | 78.2% | 1.1% | 63.1% | 7.9% | 27.6% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 78.2% | 1.1% | 63.1% | 7.9% | 27.6% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 78.5% | 1.0% | 66.9% | 7.6% | 29.8% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 78.5% | 1.0% | 66.9% | 7.6% | 29.8% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 78.2% | 1.0% | 61.6% | 76.6% | 22.5% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 78.2% | 1.0% | 61.6% | 76.6% | 22.5% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 78.7% | 1.7% | 79.3% | 50.3% | 55.2% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 78.5% | 1.4% | 71.9% | 21.8% | 41.1% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 78.4% | 1.5% | 71.6% | 79.8% | 31.3% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 78.3% | 1.2% | 65.7% | 77.9% | 26.1% | 6.00 | 0 |
| sc6 | S-nll | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 79.8% | 1.5% | 100.0% | 19.8% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 79.8% | 1.5% | 100.0% | 40.1% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 79.8% | 1.5% | 100.0% | 11.9% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 79.8% | 1.5% | 100.0% | 11.8% | 99.6% | 6.00 | True |
| vote7 | S-nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 79.0% | 0.8% | 100.0% | 19.8% | 98.7% | 7.00 | True |
| vote7 | S-alt | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 79.0% | 0.9% | 100.0% | 40.1% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 79.0% | 0.9% | 100.0% | 7.4% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 79.0% | 0.9% | 98.8% | 7.3% | 98.7% | 7.00 | True |

## E3 gated methods at α = 0.05 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 1.00 | True |
| revision | S-sc0 | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-sc0 | crc_acc | 76.4% | 0.0% | 56.7% | 13.7% | 47.1% | 6.14 | True |
| revision | S-alt | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-alt | crc_acc | 76.3% | 0.2% | 60.0% | 7.9% | 27.7% | 6.08 | True |
| revision | S-vote | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote | crc_acc | 76.6% | 0.2% | 80.0% | 97.6% | 59.7% | 7.00 | True |
| revision | S-conf | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 2.00 | True |
| revision | S-conf | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | True |
| revision | S-agree1 | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1 | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 19.3% | 7.00 | True |
| revision | S-nll1 | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll1 | crc_acc | 75.6% | 0.5% | 30.0% | 42.5% | 37.8% | 2.00 | True |
| revision | S-vote+nll | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote+nll | crc_acc | 76.6% | 0.2% | 80.0% | 92.9% | 56.3% | 7.00 | True |
| revision | S-agree1+nll | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1+nll | crc_acc | 76.1% | 0.2% | 50.0% | 73.7% | 19.3% | 7.00 | True |
| revision | S-learned | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-learned | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 21.0% | 7.00 | True |
| resample_mean | S-nll | crc | 75.9% | 4.0% | 61.4% | 43.8% | 61.1% | 1.44 | 0 |
| resample_mean | S-nll | crc_acc | 75.7% | 1.7% | 26.4% | 15.4% | 26.2% | 1.15 | 0 |
| resample_mean | S-sc0 | crc | 77.5% | 4.1% | 90.4% | 22.9% | 79.6% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 77.9% | 2.6% | 77.2% | 18.6% | 68.2% | 6.00 | 0 |
| resample_mean | S-alt | crc | 77.9% | 3.5% | 90.0% | 18.6% | 61.0% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 78.2% | 1.1% | 63.1% | 7.9% | 27.6% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 78.0% | 3.6% | 92.2% | 94.2% | 77.2% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 78.5% | 1.9% | 77.4% | 57.9% | 51.7% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 78.3% | 2.6% | 84.4% | 83.8% | 42.4% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 78.2% | 1.7% | 70.5% | 79.5% | 30.6% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 77.5% | 4.5% | 95.4% | 95.7% | 83.2% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 78.5% | 1.5% | 73.1% | 32.1% | 44.0% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 77.4% | 4.5% | 93.4% | 91.1% | 68.0% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 78.3% | 1.4% | 68.0% | 78.8% | 28.6% | 6.00 | 0 |
| sc6 | S-nll | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 79.8% | 1.5% | 100.0% | 19.8% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 79.8% | 1.5% | 100.0% | 40.1% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 79.8% | 1.5% | 100.0% | 11.9% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 79.8% | 1.5% | 100.0% | 11.8% | 99.6% | 6.00 | True |
| vote7 | S-nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 79.0% | 0.8% | 100.0% | 19.8% | 98.7% | 7.00 | True |
| vote7 | S-alt | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 79.0% | 0.9% | 100.0% | 40.1% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 79.0% | 0.9% | 100.0% | 7.4% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 79.0% | 0.9% | 98.8% | 7.3% | 98.7% | 7.00 | True |

## E3 gated methods at α = 0.1 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 1.00 | True |
| revision | S-sc0 | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-sc0 | crc_acc | 76.4% | 0.0% | 56.7% | 13.7% | 47.1% | 6.14 | True |
| revision | S-alt | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-alt | crc_acc | 76.3% | 0.2% | 60.0% | 7.9% | 27.7% | 6.08 | True |
| revision | S-vote | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote | crc_acc | 76.6% | 0.2% | 80.0% | 97.6% | 59.7% | 7.00 | True |
| revision | S-conf | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 2.00 | True |
| revision | S-conf | crc_acc | 75.5% | 0.0% | 0.0% | 0.0% | 0.0% | 2.00 | True |
| revision | S-agree1 | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1 | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 19.3% | 7.00 | True |
| revision | S-nll1 | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 2.00 | True |
| revision | S-nll1 | crc_acc | 75.6% | 0.5% | 30.0% | 42.5% | 37.8% | 2.00 | True |
| revision | S-vote+nll | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-vote+nll | crc_acc | 76.6% | 0.2% | 80.0% | 92.9% | 56.3% | 7.00 | True |
| revision | S-agree1+nll | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-agree1+nll | crc_acc | 76.1% | 0.2% | 50.0% | 73.7% | 19.3% | 7.00 | True |
| revision | S-learned | crc | 75.6% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| revision | S-learned | crc_acc | 76.1% | 0.2% | 50.0% | 74.5% | 21.0% | 7.00 | True |
| resample_mean | S-nll | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 2.00 | 5 |
| resample_mean | S-nll | crc_acc | 75.7% | 1.7% | 26.4% | 15.4% | 26.2% | 1.15 | 5 |
| resample_mean | S-sc0 | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-sc0 | crc_acc | 77.9% | 2.6% | 77.2% | 18.6% | 68.2% | 6.00 | 5 |
| resample_mean | S-alt | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-alt | crc_acc | 78.2% | 1.1% | 63.1% | 7.9% | 27.6% | 6.00 | 5 |
| resample_mean | S-vote-k | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k | crc_acc | 78.5% | 1.9% | 77.4% | 57.9% | 51.7% | 6.00 | 5 |
| resample_mean | S-agree-k | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k | crc_acc | 78.2% | 1.7% | 70.5% | 79.5% | 30.6% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-vote-k+nll | crc_acc | 78.5% | 1.5% | 73.1% | 32.1% | 44.0% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc | 74.5% | 8.8% | 100.0% | 100.0% | 100.0% | 6.00 | 5 |
| resample_mean | S-agree-k+nll | crc_acc | 78.3% | 1.4% | 68.0% | 78.8% | 28.6% | 6.00 | 5 |
| sc6 | S-nll | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 79.8% | 1.5% | 100.0% | 19.8% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 79.8% | 1.5% | 100.0% | 40.1% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 79.8% | 1.5% | 100.0% | 11.9% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 79.8% | 1.5% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 79.8% | 1.5% | 100.0% | 11.8% | 99.6% | 6.00 | True |
| vote7 | S-nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 79.0% | 0.8% | 100.0% | 19.8% | 98.7% | 7.00 | True |
| vote7 | S-alt | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 79.0% | 0.9% | 100.0% | 40.1% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 79.0% | 0.9% | 100.0% | 7.4% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 79.0% | 0.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 79.0% | 0.9% | 98.8% | 7.3% | 98.7% | 7.00 | True |

## E4 validity: primary score per policy, over 100 resplits

resample_mean averages the 5 separate resample experiments.

| policy | score | method | α | mean harm | 5% | 95% | mean gain ret. | mean accuracy |
|---|---|---|---|---|---|---|---|---|
| revision | S-vote+nll | crc | 0.01 | 1.0% | 0.4% | 1.7% | 95.5% | 75.9% |
| revision | S-vote+nll | crc | 0.02 | 1.9% | 1.3% | 2.5% | 99.5% | 75.2% |
| revision | S-vote+nll | crc | 0.05 | 2.1% | 1.8% | 2.5% | 100.0% | 75.1% |
| revision | S-vote+nll | crc | 0.1 | 2.1% | 1.8% | 2.5% | 100.0% | 75.1% |
| revision | S-vote+nll | crc_acc | 0.01 | 0.3% | 0.1% | 0.6% | 78.1% | 76.2% |
| revision | S-vote+nll | crc_acc | 0.02 | 0.3% | 0.1% | 0.6% | 78.1% | 76.2% |
| revision | S-vote+nll | crc_acc | 0.05 | 0.3% | 0.1% | 0.6% | 78.1% | 76.2% |
| revision | S-vote+nll | crc_acc | 0.1 | 0.3% | 0.1% | 0.6% | 78.1% | 76.2% |
| revision | S-vote+nll | naive | 0.01 | 1.1% | 0.4% | 1.9% | 96.0% | 75.9% |
| revision | S-vote+nll | naive | 0.02 | 2.0% | 1.3% | 2.5% | 99.6% | 75.2% |
| revision | S-vote+nll | naive | 0.05 | 2.1% | 1.8% | 2.5% | 100.0% | 75.1% |
| revision | S-vote+nll | naive | 0.1 | 2.1% | 1.8% | 2.5% | 100.0% | 75.1% |
| revision | — | ungated | — | 2.1% | 1.8% | 2.5% | 100.0% | 75.1% |
| revision | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 76.7% |
| resample_mean | S-vote-k+nll | crc | 0.01 | 1.0% | 0.5% | 1.6% | 65.5% | 78.6% |
| resample_mean | S-vote-k+nll | crc | 0.02 | 2.0% | 1.3% | 2.9% | 82.2% | 78.8% |
| resample_mean | S-vote-k+nll | crc | 0.05 | 5.0% | 3.8% | 6.1% | 96.4% | 77.4% |
| resample_mean | S-vote-k+nll | crc | 0.1 | 8.9% | 8.0% | 9.7% | 100.0% | 74.7% |
| resample_mean | S-vote-k+nll | crc_acc | 0.01 | 0.9% | 0.5% | 1.5% | 63.6% | 78.5% |
| resample_mean | S-vote-k+nll | crc_acc | 0.02 | 1.6% | 1.0% | 2.3% | 76.2% | 78.8% |
| resample_mean | S-vote-k+nll | crc_acc | 0.05 | 1.7% | 1.0% | 2.4% | 77.3% | 78.8% |
| resample_mean | S-vote-k+nll | crc_acc | 0.1 | 1.7% | 1.0% | 2.4% | 77.3% | 78.8% |
| resample_mean | S-vote-k+nll | naive | 0.01 | 1.1% | 0.6% | 1.7% | 67.2% | 78.6% |
| resample_mean | S-vote-k+nll | naive | 0.02 | 2.1% | 1.3% | 3.0% | 82.7% | 78.8% |
| resample_mean | S-vote-k+nll | naive | 0.05 | 5.0% | 3.9% | 6.2% | 96.5% | 77.4% |
| resample_mean | S-vote-k+nll | naive | 0.1 | 8.9% | 8.0% | 9.7% | 100.0% | 74.7% |
| resample_mean | — | ungated | — | 8.9% | 8.0% | 9.7% | 100.0% | 74.6% |
| resample_mean | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 81.4% |
| sc6 | S-margin+nll | crc | 0.01 | 1.0% | 0.5% | 1.5% | 80.7% | 79.4% |
| sc6 | S-margin+nll | crc | 0.02 | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | S-margin+nll | crc | 0.05 | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | S-margin+nll | crc | 0.1 | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | S-margin+nll | crc_acc | 0.01 | 0.9% | 0.5% | 1.5% | 79.1% | 79.4% |
| sc6 | S-margin+nll | crc_acc | 0.02 | 1.5% | 1.2% | 1.8% | 97.4% | 80.0% |
| sc6 | S-margin+nll | crc_acc | 0.05 | 1.5% | 1.2% | 1.8% | 97.4% | 80.0% |
| sc6 | S-margin+nll | crc_acc | 0.1 | 1.5% | 1.2% | 1.8% | 97.4% | 80.0% |
| sc6 | S-margin+nll | naive | 0.01 | 1.0% | 0.5% | 1.6% | 83.2% | 79.5% |
| sc6 | S-margin+nll | naive | 0.02 | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | S-margin+nll | naive | 0.05 | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | S-margin+nll | naive | 0.1 | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | — | ungated | — | 1.5% | 1.2% | 1.9% | 100.0% | 80.1% |
| sc6 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 81.3% |
| vote7 | S-margin+nll | crc | 0.01 | 0.8% | 0.4% | 1.0% | 98.7% | 79.2% |
| vote7 | S-margin+nll | crc | 0.02 | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | S-margin+nll | crc | 0.05 | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | S-margin+nll | crc | 0.1 | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | S-margin+nll | crc_acc | 0.01 | 0.7% | 0.4% | 1.0% | 97.5% | 79.2% |
| vote7 | S-margin+nll | crc_acc | 0.02 | 0.8% | 0.5% | 1.0% | 98.8% | 79.2% |
| vote7 | S-margin+nll | crc_acc | 0.05 | 0.8% | 0.5% | 1.0% | 98.8% | 79.2% |
| vote7 | S-margin+nll | crc_acc | 0.1 | 0.8% | 0.5% | 1.0% | 98.8% | 79.2% |
| vote7 | S-margin+nll | naive | 0.01 | 0.8% | 0.5% | 1.0% | 99.5% | 79.2% |
| vote7 | S-margin+nll | naive | 0.02 | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | S-margin+nll | naive | 0.05 | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | S-margin+nll | naive | 0.1 | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | — | ungated | — | 0.8% | 0.5% | 1.0% | 100.0% | 79.3% |
| vote7 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 79.8% |

### All scores: mean harm / mean gain retention / mean accuracy over resplits

| policy | score | method | α = 0.01 | α = 0.02 | α = 0.05 | α = 0.1 |
|---|---|---|---|---|---|---|
| revision | S-nll | crc | 1.0% / 38.9% / 75.2% | 1.9% / 77.5% / 75.0% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-nll | crc_acc | 0.2% / 5.1% / 75.4% | 0.3% / 7.1% / 75.4% | 0.3% / 7.1% / 75.4% | 0.3% / 7.1% / 75.4% |
| revision | S-sc0 | crc | 0.8% / 92.6% / 76.1% | 1.4% / 98.4% / 75.6% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-sc0 | crc_acc | 0.3% / 69.0% / 76.1% | 0.3% / 69.0% / 76.1% | 0.3% / 69.0% / 76.1% | 0.3% / 69.0% / 76.1% |
| revision | S-alt | crc | 0.6% / 85.5% / 76.1% | 1.4% / 98.4% / 75.6% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-alt | crc_acc | 0.4% / 74.8% / 76.1% | 0.4% / 74.8% / 76.1% | 0.4% / 74.8% / 76.1% | 0.4% / 74.8% / 76.1% |
| revision | S-vote | crc | 0.8% / 94.1% / 76.0% | 1.4% / 98.4% / 75.6% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-vote | crc_acc | 0.3% / 82.6% / 76.3% | 0.3% / 82.6% / 76.3% | 0.3% / 82.6% / 76.3% | 0.3% / 82.6% / 76.3% |
| revision | S-conf | crc | 1.0% / 58.5% / 75.5% | 1.9% / 95.1% / 75.2% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-conf | crc_acc | 0.5% / 28.3% / 75.5% | 0.5% / 29.3% / 75.5% | 0.5% / 29.3% / 75.5% | 0.5% / 29.3% / 75.5% |
| revision | S-agree1 | crc | 0.6% / 87.0% / 76.1% | 1.0% / 89.6% / 75.9% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-agree1 | crc_acc | 0.4% / 72.7% / 76.1% | 0.4% / 72.7% / 76.1% | 0.4% / 72.7% / 76.1% | 0.4% / 72.7% / 76.1% |
| revision | S-nll1 | crc | 1.0% / 79.1% / 75.7% | 1.9% / 98.5% / 75.2% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-nll1 | crc_acc | 0.8% / 57.8% / 75.6% | 0.9% / 66.6% / 75.6% | 0.9% / 66.6% / 75.6% | 0.9% / 66.6% / 75.6% |
| revision | S-vote+nll | crc | 1.0% / 95.5% / 75.9% | 1.9% / 99.5% / 75.2% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-vote+nll | crc_acc | 0.3% / 78.1% / 76.2% | 0.3% / 78.1% / 76.2% | 0.3% / 78.1% / 76.2% | 0.3% / 78.1% / 76.2% |
| revision | S-agree1+nll | crc | 1.0% / 88.1% / 75.9% | 1.9% / 96.2% / 75.2% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-agree1+nll | crc_acc | 0.4% / 73.9% / 76.1% | 0.4% / 73.9% / 76.1% | 0.4% / 73.9% / 76.1% | 0.4% / 73.9% / 76.1% |
| revision | S-learned | crc | 1.0% / 77.0% / 75.7% | 1.9% / 93.0% / 75.2% | 2.1% / 100.0% / 75.1% | 2.1% / 100.0% / 75.1% |
| revision | S-learned | crc_acc | 0.4% / 56.0% / 75.9% | 0.4% / 56.0% / 75.9% | 0.4% / 56.0% / 75.9% | 0.4% / 56.0% / 75.9% |
| resample_mean | S-nll | crc | 1.0% / 16.2% / 75.7% | 2.0% / 29.5% / 75.7% | 4.9% / 63.2% / 75.5% | 8.9% / 99.8% / 74.6% |
| resample_mean | S-nll | crc_acc | 0.7% / 11.2% / 75.6% | 1.3% / 19.4% / 75.7% | 2.4% / 33.7% / 75.6% | 2.5% / 34.2% / 75.6% |
| resample_mean | S-sc0 | crc | 0.1% / 4.0% / 75.7% | 1.3% / 55.6% / 77.8% | 4.1% / 89.9% / 77.7% | 8.9% / 100.0% / 74.7% |
| resample_mean | S-sc0 | crc_acc | 0.1% / 4.0% / 75.7% | 1.3% / 55.6% / 77.8% | 2.7% / 79.6% / 78.1% | 2.7% / 79.6% / 78.1% |
| resample_mean | S-alt | crc | 0.6% / 40.7% / 77.5% | 1.2% / 66.3% / 78.5% | 3.5% / 90.9% / 78.2% | 8.8% / 99.8% / 74.7% |
| resample_mean | S-alt | crc_acc | 0.6% / 40.7% / 77.5% | 1.2% / 66.3% / 78.5% | 1.5% / 68.8% / 78.4% | 1.5% / 68.8% / 78.4% |
| resample_mean | S-vote-k | crc | 0.7% / 57.9% / 78.4% | 1.1% / 68.7% / 78.7% | 3.8% / 93.1% / 78.1% | 8.9% / 100.0% / 74.7% |
| resample_mean | S-vote-k | crc_acc | 0.7% / 57.9% / 78.4% | 1.1% / 68.7% / 78.7% | 1.8% / 76.6% / 78.6% | 1.8% / 76.6% / 78.6% |
| resample_mean | S-agree-k | crc | 0.7% / 44.9% / 77.6% | 1.1% / 65.0% / 78.5% | 2.7% / 86.4% / 78.5% | 8.8% / 99.6% / 74.7% |
| resample_mean | S-agree-k | crc_acc | 0.7% / 44.9% / 77.6% | 1.1% / 65.0% / 78.5% | 1.9% / 75.1% / 78.4% | 1.9% / 75.1% / 78.4% |
| resample_mean | S-vote-k+nll | crc | 1.0% / 65.5% / 78.6% | 2.0% / 82.2% / 78.8% | 5.0% / 96.4% / 77.4% | 8.9% / 100.0% / 74.7% |
| resample_mean | S-vote-k+nll | crc_acc | 0.9% / 63.6% / 78.5% | 1.6% / 76.2% / 78.8% | 1.7% / 77.3% / 78.8% | 1.7% / 77.3% / 78.8% |
| resample_mean | S-agree-k+nll | crc | 1.0% / 58.8% / 78.2% | 2.0% / 77.6% / 78.5% | 4.9% / 94.4% / 77.3% | 8.9% / 100.0% / 74.7% |
| resample_mean | S-agree-k+nll | crc_acc | 1.0% / 57.6% / 78.2% | 1.6% / 71.6% / 78.5% | 1.8% / 74.2% / 78.5% | 1.8% / 74.2% / 78.5% |
| sc6 | S-nll | crc | 1.0% / 55.8% / 78.0% | 1.5% / 99.9% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-nll | crc_acc | 1.0% / 54.7% / 77.9% | 1.5% / 99.7% / 80.1% | 1.5% / 99.8% / 80.1% | 1.5% / 99.8% / 80.1% |
| sc6 | S-sc0 | crc | 0.7% / 55.4% / 78.2% | 1.5% / 99.7% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-sc0 | crc_acc | 0.7% / 55.4% / 78.2% | 1.5% / 99.7% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-alt | crc | 0.8% / 64.4% / 78.6% | 1.5% / 99.8% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-alt | crc_acc | 0.8% / 64.4% / 78.6% | 1.5% / 99.2% / 80.1% | 1.5% / 99.5% / 80.1% | 1.5% / 99.5% / 80.1% |
| sc6 | S-margin | crc | 0.6% / 69.4% / 79.0% | 1.5% / 99.7% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-margin | crc_acc | 0.6% / 68.8% / 79.0% | 1.5% / 99.7% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-margin+nll | crc | 1.0% / 80.7% / 79.4% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% | 1.5% / 100.0% / 80.1% |
| sc6 | S-margin+nll | crc_acc | 0.9% / 79.1% / 79.4% | 1.5% / 97.4% / 80.0% | 1.5% / 97.4% / 80.0% | 1.5% / 97.4% / 80.0% |
| vote7 | S-nll | crc | 0.8% / 96.6% / 79.1% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% |
| vote7 | S-nll | crc_acc | 0.8% / 96.2% / 79.1% | 0.8% / 99.8% / 79.2% | 0.8% / 99.8% / 79.2% | 0.8% / 99.8% / 79.2% |
| vote7 | S-sc0 | crc | 0.8% / 99.7% / 79.2% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% |
| vote7 | S-sc0 | crc_acc | 0.7% / 98.9% / 79.3% | 0.7% / 99.0% / 79.3% | 0.7% / 99.0% / 79.3% | 0.7% / 99.0% / 79.3% |
| vote7 | S-alt | crc | 0.8% / 96.8% / 79.1% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% |
| vote7 | S-alt | crc_acc | 0.8% / 96.2% / 79.1% | 0.8% / 99.3% / 79.2% | 0.8% / 99.3% / 79.2% | 0.8% / 99.3% / 79.2% |
| vote7 | S-margin | crc | 0.7% / 95.2% / 79.1% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% |
| vote7 | S-margin | crc_acc | 0.7% / 95.2% / 79.1% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% |
| vote7 | S-margin+nll | crc | 0.8% / 98.7% / 79.2% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% | 0.8% / 100.0% / 79.3% |
| vote7 | S-margin+nll | crc_acc | 0.7% / 97.5% / 79.2% | 0.8% / 98.8% / 79.2% | 0.8% / 98.8% / 79.2% | 0.8% / 98.8% / 79.2% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.01)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 0.0% | 1.4% | 0.0% | 92.8% |
| 100 | 100/100 | 0.9% | 1.4% | 84.1% | 95.4% |
| 200 | 100/100 | 1.1% | 1.4% | 91.9% | 95.9% |
| 500 | 100/100 | 1.0% | 1.2% | 95.0% | 96.4% |
| 1000 | 100/100 | 1.0% | 1.1% | 95.8% | 96.4% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.02)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 1.4% | 1.9% | 92.8% | 99.3% |
| 100 | 100/100 | 1.4% | 1.8% | 95.4% | 98.4% |
| 200 | 100/100 | 1.7% | 1.9% | 98.4% | 99.2% |
| 500 | 100/100 | 1.9% | 2.0% | 99.1% | 99.3% |
| 1000 | 100/100 | 1.9% | 2.0% | 99.3% | 99.5% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.05)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 1.9% | 2.1% | 99.3% | 99.9% |
| 100 | 100/100 | 2.1% | 2.1% | 99.8% | 100.0% |
| 200 | 100/100 | 2.1% | 2.1% | 100.0% | 100.0% |
| 500 | 100/100 | 2.1% | 2.1% | 100.0% | 100.0% |
| 1000 | 100/100 | 2.1% | 2.1% | 100.0% | 100.0% |

## E2b revision fix rate among initially-wrong, by # samples agreeing with y0

| agree | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| fixed / n | 27/482 | 9/200 | 7/123 | 1/70 | 3/59 | 1/45 |
| by # correct samples (analysis only) | 6/486 | 7/160 | 7/127 | 10/110 | 9/56 | 9/40 |

## Diagnostics

```
{
 "recovery_overlap": {
  "revision": 48,
  "sc6": 229,
  "both_rev_sc6": 29,
  "resample_any": 493,
  "both_rev_resample_any": 42
 },
 "revision_fixes_no_correct_sample": {
  "fixes": 48,
  "none_correct": 6,
  "none_correct_y0_extracted": 5,
  "none_correct_y0_missing": 1
 },
 "changed_revision_equals_top_alternative": {
  "n_changed": 227,
  "share": 0.3039647577092511
 },
 "n_initial_loops": 31,
 "s_conf_sanity": {
  "corr_with_log_len_ratio": 0.36721966560206115,
  "corr_with_copies_y0": 0.40864044703455443,
  "copies_y0_rate": 0.6545,
  "note": "copies_y0 uses text tails when full texts are absent"
 }
}
```
