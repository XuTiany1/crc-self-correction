# Analysis: llama × math (pool, n = 4000)

Score params: `results/frozen/score_params_llama.json` (fitted on 1000 MATH dev rows of llama, partial = False). Resplits: 100.

## E1 transitions

| | RR | RW | WR | WW | harm ρ | revised acc |
|---|---|---|---|---|---|---|
| raw | 1083 | 971 | 184 | 1762 | 47.3% | 31.7% |
| fallback | 1653 | 401 | 184 | 1762 | 19.5% | 45.9% |

Initial accuracy 51.3%; answer changed 30.1% (raw 54.1%); revision truncated 38.4% (loops 34.8%); format-failure regressions 570/971.

E1, E2, E2b-d and the diagnostics use all 4000 problems. The policy, baseline and E3 tables use the same fixed test half (n = 2000).

## Policies, ungated and oracle (fixed test half)

| policy | ungated acc | ungated harm | gains | regressions | oracle acc |
|---|---|---|---|---|---|
| revision | 45.6% | 18.3% | 84.0 | 186.0 | 54.9% |
| resample_0 | 50.9% | 18.0% | 187.0 | 183.0 | 60.1% |
| resample_1 | 51.2% | 16.8% | 180.0 | 171.0 | 59.8% |
| resample_2 | 52.9% | 15.5% | 200.0 | 157.0 | 60.8% |
| resample_3 | 51.7% | 17.3% | 195.0 | 176.0 | 60.5% |
| resample_4 | 51.9% | 15.6% | 182.0 | 158.0 | 59.9% |
| sc6 | 61.6% | 1.6% | 232.0 | 16.0 | 62.4% |
| vote7 | 61.7% | 1.9% | 238.0 | 19.0 | 62.6% |
| resample_mean | 51.7% | 16.7% | 188.8 | 169.0 | 60.2% |

## Baselines (fixed test half)

| method | accuracy | harm | gain ret. | accept (all) |
|---|---|---|---|---|
| keep_initial | 50.7% | 0.0% | 0.0% | 0.0% |
| always_revise | 45.6% | 18.3% | 100.0% | 100.0% |
| vote_heuristic | 53.6% | 0.9% | 78.6% | 5.9% |
| self_consistency_6 | 61.6% | 1.6% | 100.0% | 100.0% |
| majority_7 | 61.7% | 1.9% | 100.0% | 100.0% |
| oracle_revision | 54.9% | 0.0% | 100.0% | 4.2% |

## Extra: full set (n = 4000), NOT comparable with the gated tables

| policy | ungated acc | ungated harm | oracle acc |
|---|---|---|---|
| revision | 45.9% | 19.5% | 56.0% |
| resample_0 | 50.8% | 19.0% | 60.6% |
| resample_1 | 51.8% | 17.3% | 60.8% |
| resample_2 | 52.6% | 16.2% | 60.9% |
| resample_3 | 51.3% | 18.0% | 60.6% |
| resample_4 | 51.2% | 17.7% | 60.3% |
| sc6 | 61.5% | 2.4% | 62.7% |
| vote7 | 61.9% | 2.2% | 63.0% |
| resample_mean | 51.6% | 17.6% | 60.6% |

## E2 AUROCs (revision policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.34 | 0.65 | 0.50 |
| S-sc0 | pre-revision | 0.96 | 0.46 | 0.92 |
| S-alt | pre-revision | 0.83 | 0.72 | 0.86 |
| S-vote | post-revision | 0.60 | 0.84 | 0.95 |
| S-conf | post-revision | 0.63 | 0.52 | 0.61 |
| S-agree1 | post-revision | 0.15 | 0.86 | 0.88 |
| S-nll1 | post-revision | 0.76 | 0.32 | 0.63 |
| S-vote+nll | post-revision | 0.48 | 0.86 | 0.95 |
| S-agree1+nll | post-revision | 0.11 | 0.89 | 0.88 |
| S-learned | post-revision | 0.16 | 0.93 | 0.91 |

## E2 AUROCs (resample_mean policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.34 | 0.57 | 0.40 |
| S-sc0 | pre-revision | 0.96 | 0.48 | 0.85 |
| S-alt | pre-revision | 0.83 | 0.82 | 0.84 |
| S-vote-k | policy-specific | 0.62 | 0.80 | 0.92 |
| S-agree-k | policy-specific | 0.17 | 0.84 | 0.84 |
| S-vote-k+nll | policy-specific | 0.50 | 0.81 | 0.91 |
| S-agree-k+nll | policy-specific | 0.13 | 0.85 | 0.81 |

## E2 AUROCs (sc6 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.34 | 0.51 | 0.33 |
| S-sc0 | pre-revision | 0.96 | 0.56 | 0.61 |
| S-alt | pre-revision | 0.83 | 0.88 | 0.60 |
| S-margin | policy-specific | 0.79 | 0.80 | 0.85 |
| S-margin+nll | policy-specific | 0.80 | 0.81 | 0.84 |

## E2 AUROCs (vote7 policy)

| score | family | detection | correctability | gate |
|---|---|---|---|---|
| S-nll | pre-revision | 0.34 | 0.51 | 0.32 |
| S-sc0 | pre-revision | 0.96 | 0.56 | 0.63 |
| S-alt | pre-revision | 0.83 | 0.86 | 0.58 |
| S-margin | policy-specific | 0.80 | 0.80 | 0.83 |
| S-margin+nll | policy-specific | 0.81 | 0.80 | 0.82 |

## E3 gated methods at α = 0.01 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 50.8% | 0.6% | 8.3% | 3.4% | 5.4% | 1.03 | False |
| revision | S-nll | crc_acc | 50.7% | 0.5% | 6.0% | 1.9% | 3.7% | 1.02 | False |
| revision | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | False |
| revision | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | False |
| revision | S-alt | crc | 51.8% | 0.1% | 26.2% | 3.8% | 6.8% | 6.04 | False |
| revision | S-alt | crc_acc | 51.8% | 0.1% | 26.2% | 3.8% | 6.8% | 6.04 | False |
| revision | S-vote | crc | 53.0% | 0.2% | 57.1% | 3.3% | 11.2% | 7.00 | False |
| revision | S-vote | crc_acc | 53.0% | 0.2% | 57.1% | 3.3% | 11.2% | 7.00 | False |
| revision | S-conf | crc | 50.8% | 0.4% | 7.1% | 2.5% | 5.9% | 2.00 | False |
| revision | S-conf | crc_acc | 50.7% | 0.3% | 3.6% | 1.3% | 3.4% | 2.00 | False |
| revision | S-agree1 | crc | 52.4% | 0.4% | 45.2% | 38.8% | 8.0% | 7.00 | False |
| revision | S-agree1 | crc_acc | 52.4% | 0.4% | 45.2% | 38.8% | 8.0% | 7.00 | False |
| revision | S-nll1 | crc | 50.8% | 0.6% | 8.3% | 19.0% | 12.7% | 2.00 | False |
| revision | S-nll1 | crc_acc | 50.8% | 0.0% | 2.4% | 10.4% | 4.2% | 2.00 | False |
| revision | S-vote+nll | crc | 53.3% | 0.5% | 66.7% | 4.5% | 15.4% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 53.2% | 0.4% | 63.1% | 4.2% | 14.4% | 7.00 | False |
| revision | S-agree1+nll | crc | 52.6% | 0.6% | 51.2% | 40.5% | 9.5% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 52.4% | 0.6% | 46.4% | 39.6% | 8.8% | 7.00 | False |
| revision | S-learned | crc | 52.9% | 0.8% | 60.7% | 29.7% | 12.5% | 7.00 | False |
| revision | S-learned | crc_acc | 52.9% | 0.7% | 60.7% | 29.6% | 12.4% | 7.00 | False |
| resample_mean | S-nll | crc | 50.9% | 0.8% | 5.7% | 4.1% | 4.7% | 1.04 | 0 |
| resample_mean | S-nll | crc_acc | 50.9% | 0.6% | 4.8% | 3.0% | 3.7% | 1.03 | 0 |
| resample_mean | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | 0 |
| resample_mean | S-alt | crc | 53.3% | 0.2% | 27.7% | 3.8% | 7.9% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 53.3% | 0.2% | 27.7% | 3.8% | 7.9% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 54.8% | 0.2% | 44.5% | 5.6% | 12.5% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 54.8% | 0.2% | 44.5% | 5.6% | 12.5% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 53.7% | 0.3% | 33.0% | 39.5% | 8.7% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 53.7% | 0.3% | 33.0% | 39.5% | 8.7% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 55.4% | 0.6% | 52.1% | 7.6% | 16.9% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 55.2% | 0.5% | 50.6% | 7.2% | 16.1% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 54.6% | 0.9% | 45.7% | 43.9% | 13.1% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 54.5% | 0.9% | 45.1% | 43.7% | 12.9% | 6.00 | 0 |
| sc6 | S-nll | crc | 53.0% | 0.8% | 22.8% | 26.6% | 17.6% | 6.00 | False |
| sc6 | S-nll | crc_acc | 53.0% | 0.8% | 22.8% | 26.5% | 17.6% | 6.00 | False |
| sc6 | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | False |
| sc6 | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | False |
| sc6 | S-alt | crc | 53.7% | 0.2% | 26.3% | 3.8% | 12.4% | 6.00 | False |
| sc6 | S-alt | crc_acc | 53.7% | 0.2% | 26.3% | 3.8% | 12.4% | 6.00 | False |
| sc6 | S-margin | crc | 59.2% | 0.4% | 74.1% | 22.5% | 73.4% | 6.00 | False |
| sc6 | S-margin | crc_acc | 59.2% | 0.4% | 74.1% | 22.5% | 73.4% | 6.00 | False |
| sc6 | S-margin+nll | crc | 59.5% | 0.4% | 77.2% | 23.4% | 76.5% | 6.00 | False |
| sc6 | S-margin+nll | crc_acc | 59.5% | 0.4% | 77.2% | 23.4% | 76.5% | 6.00 | False |
| vote7 | S-nll | crc | 53.5% | 0.9% | 26.9% | 30.4% | 20.3% | 7.00 | False |
| vote7 | S-nll | crc_acc | 53.5% | 0.9% | 26.9% | 30.3% | 20.3% | 7.00 | False |
| vote7 | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 7.00 | False |
| vote7 | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 7.00 | False |
| vote7 | S-alt | crc | 53.7% | 0.2% | 25.6% | 3.8% | 12.1% | 7.00 | False |
| vote7 | S-alt | crc_acc | 53.7% | 0.2% | 25.6% | 3.8% | 12.1% | 7.00 | False |
| vote7 | S-margin | crc | 59.5% | 0.4% | 74.8% | 22.8% | 72.4% | 7.00 | False |
| vote7 | S-margin | crc_acc | 59.5% | 0.4% | 74.8% | 22.8% | 72.4% | 7.00 | False |
| vote7 | S-margin+nll | crc | 59.7% | 0.4% | 76.5% | 23.2% | 73.8% | 7.00 | False |
| vote7 | S-margin+nll | crc_acc | 59.7% | 0.4% | 76.5% | 23.2% | 73.8% | 7.00 | False |

## E3 gated methods at α = 0.02 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 50.3% | 1.9% | 11.9% | 8.8% | 11.5% | 1.09 | False |
| revision | S-nll | crc_acc | 50.7% | 0.5% | 6.0% | 1.9% | 3.7% | 1.02 | False |
| revision | S-sc0 | crc | 53.0% | 1.6% | 72.6% | 41.8% | 58.9% | 6.42 | False |
| revision | S-sc0 | crc_acc | 53.0% | 1.6% | 72.6% | 41.8% | 58.9% | 6.42 | False |
| revision | S-alt | crc | 52.4% | 0.7% | 47.6% | 9.7% | 16.2% | 6.10 | False |
| revision | S-alt | crc_acc | 52.4% | 0.7% | 47.6% | 9.7% | 16.2% | 6.10 | False |
| revision | S-vote | crc | 53.6% | 0.9% | 78.6% | 5.9% | 19.8% | 7.00 | False |
| revision | S-vote | crc_acc | 53.6% | 0.9% | 78.6% | 5.9% | 19.8% | 7.00 | False |
| revision | S-conf | crc | 50.9% | 1.2% | 19.0% | 6.1% | 13.4% | 2.00 | False |
| revision | S-conf | crc_acc | 50.9% | 1.2% | 19.0% | 5.8% | 12.7% | 2.00 | False |
| revision | S-agree1 | crc | 53.0% | 0.9% | 65.5% | 45.2% | 13.5% | 7.00 | False |
| revision | S-agree1 | crc_acc | 53.0% | 0.9% | 65.5% | 45.2% | 13.5% | 7.00 | False |
| revision | S-nll1 | crc | 51.0% | 0.9% | 17.9% | 23.1% | 19.1% | 2.00 | False |
| revision | S-nll1 | crc_acc | 50.8% | 0.0% | 2.4% | 10.4% | 4.2% | 2.00 | False |
| revision | S-vote+nll | crc | 53.4% | 1.6% | 83.3% | 32.0% | 33.3% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 53.6% | 0.9% | 79.8% | 7.7% | 21.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 52.9% | 1.5% | 70.2% | 48.1% | 18.1% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 53.1% | 0.9% | 66.7% | 45.6% | 14.2% | 7.00 | False |
| revision | S-learned | crc | 53.1% | 1.0% | 69.0% | 38.2% | 15.1% | 7.00 | False |
| revision | S-learned | crc_acc | 53.1% | 1.0% | 69.0% | 38.1% | 14.7% | 7.00 | False |
| resample_mean | S-nll | crc | 50.6% | 2.7% | 13.5% | 12.2% | 12.7% | 1.12 | 0 |
| resample_mean | S-nll | crc_acc | 50.7% | 2.2% | 11.3% | 10.0% | 10.3% | 1.10 | 0 |
| resample_mean | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | 0 |
| resample_mean | S-alt | crc | 55.4% | 1.0% | 54.3% | 9.7% | 18.9% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 55.4% | 1.0% | 54.3% | 9.7% | 18.9% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 56.1% | 0.6% | 59.7% | 9.0% | 20.2% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 56.1% | 0.6% | 59.7% | 9.0% | 20.2% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 55.3% | 0.9% | 52.5% | 45.6% | 15.1% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 55.3% | 0.9% | 52.5% | 45.6% | 15.1% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 56.4% | 1.4% | 68.0% | 17.8% | 27.7% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 56.4% | 1.2% | 66.1% | 15.2% | 25.9% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 55.3% | 1.4% | 55.8% | 47.5% | 17.7% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 55.3% | 1.2% | 54.3% | 46.7% | 16.6% | 6.00 | 0 |
| sc6 | S-nll | crc | 54.5% | 1.3% | 38.4% | 47.5% | 27.9% | 6.00 | False |
| sc6 | S-nll | crc_acc | 54.4% | 1.3% | 37.1% | 46.6% | 27.2% | 6.00 | False |
| sc6 | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | False |
| sc6 | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 6.00 | False |
| sc6 | S-alt | crc | 56.8% | 0.8% | 55.6% | 9.7% | 29.0% | 6.00 | False |
| sc6 | S-alt | crc_acc | 56.8% | 0.8% | 55.6% | 9.7% | 29.0% | 6.00 | False |
| sc6 | S-margin | crc | 60.1% | 0.4% | 82.3% | 25.9% | 84.7% | 6.00 | False |
| sc6 | S-margin | crc_acc | 60.1% | 0.4% | 82.3% | 25.9% | 84.7% | 6.00 | False |
| sc6 | S-margin+nll | crc | 60.2% | 1.0% | 85.3% | 27.7% | 90.4% | 6.00 | False |
| sc6 | S-margin+nll | crc_acc | 60.1% | 0.8% | 84.1% | 26.9% | 87.6% | 6.00 | False |
| vote7 | S-nll | crc | 55.4% | 1.6% | 45.4% | 60.9% | 33.8% | 7.00 | False |
| vote7 | S-nll | crc_acc | 55.2% | 1.6% | 44.1% | 59.0% | 33.0% | 7.00 | False |
| vote7 | S-sc0 | crc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 7.00 | False |
| vote7 | S-sc0 | crc_acc | 50.7% | 0.0% | 0.0% | 0.0% | 0.0% | 7.00 | False |
| vote7 | S-alt | crc | 56.6% | 0.9% | 53.4% | 9.7% | 28.1% | 7.00 | False |
| vote7 | S-alt | crc_acc | 56.6% | 0.9% | 53.4% | 9.7% | 28.1% | 7.00 | False |
| vote7 | S-margin | crc | 60.9% | 0.7% | 88.2% | 28.3% | 89.8% | 7.00 | False |
| vote7 | S-margin | crc_acc | 60.9% | 0.7% | 88.2% | 28.3% | 89.8% | 7.00 | False |
| vote7 | S-margin+nll | crc | 61.1% | 1.1% | 91.6% | 29.3% | 93.2% | 7.00 | False |
| vote7 | S-margin+nll | crc_acc | 61.1% | 1.1% | 91.6% | 29.3% | 93.2% | 7.00 | False |

## E3 gated methods at α = 0.05 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 49.9% | 4.5% | 34.5% | 20.4% | 25.0% | 1.20 | False |
| revision | S-nll | crc_acc | 50.7% | 0.5% | 6.0% | 1.9% | 3.7% | 1.02 | False |
| revision | S-sc0 | crc | 53.0% | 3.0% | 90.5% | 49.2% | 67.7% | 6.49 | False |
| revision | S-sc0 | crc_acc | 53.0% | 1.6% | 72.6% | 41.8% | 58.9% | 6.42 | False |
| revision | S-alt | crc | 52.3% | 2.9% | 72.6% | 24.7% | 38.7% | 6.25 | False |
| revision | S-alt | crc_acc | 52.4% | 0.7% | 47.6% | 9.7% | 16.2% | 6.10 | False |
| revision | S-vote | crc | 53.0% | 3.6% | 97.6% | 91.3% | 70.6% | 7.00 | False |
| revision | S-vote | crc_acc | 53.4% | 2.4% | 92.9% | 89.3% | 63.8% | 7.00 | False |
| revision | S-conf | crc | 50.2% | 4.4% | 41.7% | 19.3% | 36.0% | 2.00 | False |
| revision | S-conf | crc_acc | 50.9% | 1.4% | 21.4% | 6.8% | 14.7% | 2.00 | False |
| revision | S-agree1 | crc | 52.9% | 2.6% | 83.3% | 53.4% | 24.7% | 7.00 | False |
| revision | S-agree1 | crc_acc | 52.9% | 2.6% | 83.3% | 53.4% | 24.7% | 7.00 | False |
| revision | S-nll1 | crc | 50.7% | 3.3% | 40.5% | 39.0% | 38.6% | 2.00 | False |
| revision | S-nll1 | crc_acc | 50.8% | 0.0% | 2.4% | 10.4% | 4.2% | 2.00 | False |
| revision | S-vote+nll | crc | 52.6% | 4.4% | 97.6% | 91.8% | 72.4% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 53.6% | 0.9% | 79.8% | 7.7% | 21.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 52.0% | 4.4% | 84.5% | 57.1% | 33.2% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 53.1% | 0.9% | 66.7% | 45.6% | 14.2% | 7.00 | False |
| revision | S-learned | crc | 51.9% | 5.1% | 89.3% | 57.2% | 53.5% | 7.00 | False |
| revision | S-learned | crc_acc | 53.3% | 1.9% | 83.3% | 45.1% | 22.7% | 7.00 | False |
| resample_mean | S-nll | crc | 50.7% | 4.8% | 25.8% | 23.0% | 23.0% | 1.23 | 0 |
| resample_mean | S-nll | crc_acc | 50.7% | 2.3% | 11.8% | 10.3% | 10.6% | 1.10 | 0 |
| resample_mean | S-sc0 | crc | 56.7% | 2.5% | 76.7% | 41.8% | 72.2% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 56.7% | 2.5% | 76.7% | 41.8% | 72.2% | 6.00 | 0 |
| resample_mean | S-alt | crc | 55.4% | 1.0% | 54.3% | 9.7% | 18.9% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 55.4% | 1.0% | 54.3% | 9.7% | 18.9% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 57.1% | 1.5% | 74.5% | 27.1% | 35.8% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 57.1% | 1.5% | 74.5% | 27.1% | 35.8% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 56.7% | 2.9% | 78.8% | 55.3% | 30.4% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 56.7% | 2.9% | 78.8% | 55.3% | 30.4% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 57.0% | 3.9% | 87.5% | 78.3% | 62.2% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 57.0% | 2.1% | 77.1% | 35.0% | 40.8% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 56.5% | 3.6% | 80.0% | 57.4% | 33.8% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 56.7% | 3.0% | 79.2% | 55.6% | 30.9% | 6.00 | 0 |
| sc6 | S-nll | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 61.6% | 1.6% | 100.0% | 49.2% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 61.6% | 1.6% | 100.0% | 69.9% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 61.6% | 1.6% | 100.0% | 30.6% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 60.8% | 1.3% | 91.8% | 29.0% | 94.8% | 6.00 | True |
| vote7 | S-nll | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 61.7% | 1.9% | 100.0% | 56.4% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 61.7% | 1.9% | 99.6% | 69.9% | 99.7% | 7.00 | True |
| vote7 | S-margin | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 61.7% | 1.9% | 100.0% | 31.5% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 61.7% | 1.9% | 100.0% | 31.5% | 100.0% | 7.00 | True |

## E3 gated methods at α = 0.1 (fixed split; test half)

| policy | score | method | accuracy | harm | gain ret. | accept (all) | accept (candidate ≠ y0) | gens/problem | non-binding |
|---|---|---|---|---|---|---|---|---|---|
| revision | S-nll | crc | 48.5% | 8.9% | 54.8% | 39.6% | 44.3% | 1.40 | False |
| revision | S-nll | crc_acc | 50.7% | 0.5% | 6.0% | 1.9% | 3.7% | 1.02 | False |
| revision | S-sc0 | crc | 52.1% | 5.3% | 96.4% | 56.4% | 75.6% | 6.56 | False |
| revision | S-sc0 | crc_acc | 53.0% | 1.6% | 72.6% | 41.8% | 58.9% | 6.42 | False |
| revision | S-alt | crc | 52.3% | 2.9% | 72.6% | 24.7% | 38.7% | 6.25 | False |
| revision | S-alt | crc_acc | 52.4% | 0.7% | 47.6% | 9.7% | 16.2% | 6.10 | False |
| revision | S-vote | crc | 51.9% | 5.8% | 98.8% | 93.2% | 76.8% | 7.00 | False |
| revision | S-vote | crc_acc | 53.4% | 2.4% | 92.9% | 89.3% | 63.8% | 7.00 | False |
| revision | S-conf | crc | 49.0% | 8.3% | 59.5% | 71.5% | 58.9% | 2.00 | False |
| revision | S-conf | crc_acc | 50.9% | 1.4% | 21.4% | 6.8% | 14.7% | 2.00 | False |
| revision | S-agree1 | crc | 52.9% | 2.6% | 83.3% | 53.4% | 24.7% | 7.00 | False |
| revision | S-agree1 | crc_acc | 52.9% | 2.6% | 83.3% | 53.4% | 24.7% | 7.00 | False |
| revision | S-nll1 | crc | 49.4% | 8.5% | 69.0% | 64.5% | 65.1% | 2.00 | False |
| revision | S-nll1 | crc_acc | 50.8% | 0.0% | 2.4% | 10.4% | 4.2% | 2.00 | False |
| revision | S-vote+nll | crc | 50.8% | 8.2% | 100.0% | 94.7% | 82.1% | 7.00 | False |
| revision | S-vote+nll | crc_acc | 53.6% | 0.9% | 79.8% | 7.7% | 21.2% | 7.00 | False |
| revision | S-agree1+nll | crc | 49.9% | 9.3% | 90.5% | 65.8% | 51.6% | 7.00 | False |
| revision | S-agree1+nll | crc_acc | 53.1% | 0.9% | 66.7% | 45.6% | 14.2% | 7.00 | False |
| revision | S-learned | crc | 50.0% | 9.5% | 95.2% | 65.2% | 76.0% | 7.00 | False |
| revision | S-learned | crc_acc | 53.3% | 1.9% | 83.3% | 45.1% | 22.7% | 7.00 | False |
| resample_mean | S-nll | crc | 50.2% | 9.3% | 44.5% | 45.1% | 42.2% | 1.45 | 0 |
| resample_mean | S-nll | crc_acc | 50.7% | 2.3% | 11.8% | 10.3% | 10.6% | 1.10 | 0 |
| resample_mean | S-sc0 | crc | 56.5% | 5.8% | 92.0% | 49.2% | 83.6% | 6.00 | 0 |
| resample_mean | S-sc0 | crc_acc | 56.7% | 2.5% | 76.7% | 41.8% | 72.2% | 6.00 | 0 |
| resample_mean | S-alt | crc | 56.6% | 4.0% | 84.1% | 24.7% | 45.1% | 6.00 | 0 |
| resample_mean | S-alt | crc_acc | 56.0% | 2.2% | 66.3% | 15.7% | 29.4% | 6.00 | 0 |
| resample_mean | S-vote-k | crc | 56.4% | 6.9% | 96.9% | 93.8% | 86.2% | 6.00 | 0 |
| resample_mean | S-vote-k | crc_acc | 57.2% | 2.8% | 83.3% | 58.3% | 56.5% | 6.00 | 0 |
| resample_mean | S-agree-k | crc | 56.7% | 2.9% | 78.8% | 55.3% | 30.4% | 6.00 | 0 |
| resample_mean | S-agree-k | crc_acc | 56.7% | 2.9% | 78.8% | 55.3% | 30.4% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc | 55.9% | 8.1% | 98.3% | 95.0% | 88.7% | 6.00 | 0 |
| resample_mean | S-vote-k+nll | crc_acc | 57.0% | 2.6% | 80.3% | 47.2% | 48.8% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc | 54.2% | 9.3% | 86.6% | 70.2% | 54.3% | 6.00 | 0 |
| resample_mean | S-agree-k+nll | crc_acc | 56.7% | 3.0% | 79.2% | 55.6% | 30.9% | 6.00 | 0 |
| sc6 | S-nll | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-nll | crc_acc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-sc0 | crc_acc | 61.6% | 1.6% | 100.0% | 49.2% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-alt | crc_acc | 61.6% | 1.6% | 100.0% | 69.9% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin | crc_acc | 61.6% | 1.6% | 100.0% | 30.6% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc | 61.6% | 1.6% | 100.0% | 100.0% | 100.0% | 6.00 | True |
| sc6 | S-margin+nll | crc_acc | 60.8% | 1.3% | 91.8% | 29.0% | 94.8% | 6.00 | True |
| vote7 | S-nll | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-nll | crc_acc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-sc0 | crc_acc | 61.7% | 1.9% | 100.0% | 56.4% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-alt | crc_acc | 61.7% | 1.9% | 99.6% | 69.9% | 99.7% | 7.00 | True |
| vote7 | S-margin | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin | crc_acc | 61.7% | 1.9% | 100.0% | 31.5% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc | 61.7% | 1.9% | 100.0% | 100.0% | 100.0% | 7.00 | True |
| vote7 | S-margin+nll | crc_acc | 61.7% | 1.9% | 100.0% | 31.5% | 100.0% | 7.00 | True |

## E4 validity: primary score per policy, over 100 resplits

resample_mean averages the 5 separate resample experiments.

| policy | score | method | α | mean harm | 5% | 95% | mean gain ret. | mean accuracy |
|---|---|---|---|---|---|---|---|---|
| revision | S-vote+nll | crc | 0.01 | 1.0% | 0.4% | 1.7% | 70.5% | 54.1% |
| revision | S-vote+nll | crc | 0.02 | 2.0% | 1.1% | 3.0% | 85.1% | 54.3% |
| revision | S-vote+nll | crc | 0.05 | 4.9% | 3.5% | 6.6% | 97.3% | 53.3% |
| revision | S-vote+nll | crc | 0.1 | 9.9% | 7.9% | 12.5% | 99.4% | 50.8% |
| revision | S-vote+nll | crc_acc | 0.01 | 0.9% | 0.3% | 1.5% | 68.2% | 54.0% |
| revision | S-vote+nll | crc_acc | 0.02 | 1.2% | 0.8% | 1.9% | 78.7% | 54.4% |
| revision | S-vote+nll | crc_acc | 0.05 | 1.4% | 0.8% | 3.0% | 80.0% | 54.3% |
| revision | S-vote+nll | crc_acc | 0.1 | 1.4% | 0.8% | 3.0% | 80.0% | 54.3% |
| revision | S-vote+nll | naive | 0.01 | 1.1% | 0.5% | 1.9% | 74.0% | 54.2% |
| revision | S-vote+nll | naive | 0.02 | 2.0% | 1.2% | 3.2% | 85.8% | 54.3% |
| revision | S-vote+nll | naive | 0.05 | 5.0% | 3.6% | 6.6% | 97.4% | 53.3% |
| revision | S-vote+nll | naive | 0.1 | 10.0% | 7.9% | 12.6% | 99.4% | 50.8% |
| revision | — | ungated | — | 19.4% | 17.8% | 20.8% | 100.0% | 46.0% |
| revision | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 56.0% |
| resample_mean | S-vote-k+nll | crc | 0.01 | 1.0% | 0.4% | 1.7% | 58.5% | 56.3% |
| resample_mean | S-vote-k+nll | crc | 0.02 | 2.0% | 1.0% | 3.0% | 74.7% | 57.2% |
| resample_mean | S-vote-k+nll | crc | 0.05 | 5.0% | 3.2% | 6.6% | 92.1% | 57.3% |
| resample_mean | S-vote-k+nll | crc | 0.1 | 10.0% | 8.0% | 11.9% | 98.7% | 55.3% |
| resample_mean | S-vote-k+nll | crc_acc | 0.01 | 0.9% | 0.3% | 1.7% | 57.5% | 56.2% |
| resample_mean | S-vote-k+nll | crc_acc | 0.02 | 1.6% | 0.9% | 2.5% | 72.6% | 57.2% |
| resample_mean | S-vote-k+nll | crc_acc | 0.05 | 3.6% | 1.2% | 5.4% | 85.1% | 57.4% |
| resample_mean | S-vote-k+nll | crc_acc | 0.1 | 3.9% | 1.4% | 5.4% | 87.5% | 57.4% |
| resample_mean | S-vote-k+nll | naive | 0.01 | 1.1% | 0.4% | 1.9% | 60.4% | 56.4% |
| resample_mean | S-vote-k+nll | naive | 0.02 | 2.1% | 1.1% | 3.1% | 75.3% | 57.3% |
| resample_mean | S-vote-k+nll | naive | 0.05 | 5.1% | 3.3% | 6.7% | 92.7% | 57.3% |
| resample_mean | S-vote-k+nll | naive | 0.1 | 10.1% | 8.0% | 12.0% | 98.7% | 55.3% |
| resample_mean | — | ungated | — | 17.7% | 16.4% | 18.9% | 100.0% | 51.5% |
| resample_mean | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 60.6% |
| sc6 | S-margin+nll | crc | 0.01 | 1.0% | 0.3% | 1.8% | 84.2% | 60.3% |
| sc6 | S-margin+nll | crc | 0.02 | 2.0% | 1.0% | 3.0% | 94.4% | 61.0% |
| sc6 | S-margin+nll | crc | 0.05 | 2.4% | 1.9% | 3.0% | 100.0% | 61.4% |
| sc6 | S-margin+nll | crc | 0.1 | 2.4% | 1.9% | 3.0% | 100.0% | 61.4% |
| sc6 | S-margin+nll | crc_acc | 0.01 | 0.9% | 0.3% | 1.6% | 83.7% | 60.3% |
| sc6 | S-margin+nll | crc_acc | 0.02 | 1.9% | 0.7% | 3.0% | 93.2% | 60.9% |
| sc6 | S-margin+nll | crc_acc | 0.05 | 2.4% | 1.8% | 3.0% | 99.0% | 61.3% |
| sc6 | S-margin+nll | crc_acc | 0.1 | 2.4% | 1.8% | 3.0% | 99.0% | 61.3% |
| sc6 | S-margin+nll | naive | 0.01 | 1.1% | 0.4% | 1.9% | 85.3% | 60.4% |
| sc6 | S-margin+nll | naive | 0.02 | 2.0% | 1.2% | 3.0% | 95.3% | 61.0% |
| sc6 | S-margin+nll | naive | 0.05 | 2.4% | 1.9% | 3.0% | 100.0% | 61.4% |
| sc6 | S-margin+nll | naive | 0.1 | 2.4% | 1.9% | 3.0% | 100.0% | 61.4% |
| sc6 | — | ungated | — | 2.4% | 1.9% | 3.0% | 100.0% | 61.4% |
| sc6 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 62.6% |
| vote7 | S-margin+nll | crc | 0.01 | 0.9% | 0.4% | 1.8% | 83.3% | 60.5% |
| vote7 | S-margin+nll | crc | 0.02 | 2.0% | 1.0% | 2.9% | 95.5% | 61.4% |
| vote7 | S-margin+nll | crc | 0.05 | 2.2% | 1.7% | 2.9% | 100.0% | 61.8% |
| vote7 | S-margin+nll | crc | 0.1 | 2.2% | 1.7% | 2.9% | 100.0% | 61.8% |
| vote7 | S-margin+nll | crc_acc | 0.01 | 0.9% | 0.4% | 1.8% | 82.7% | 60.5% |
| vote7 | S-margin+nll | crc_acc | 0.02 | 1.9% | 1.0% | 2.8% | 94.5% | 61.4% |
| vote7 | S-margin+nll | crc_acc | 0.05 | 2.2% | 1.7% | 2.8% | 99.2% | 61.7% |
| vote7 | S-margin+nll | crc_acc | 0.1 | 2.2% | 1.7% | 2.8% | 99.2% | 61.7% |
| vote7 | S-margin+nll | naive | 0.01 | 1.0% | 0.5% | 1.8% | 84.7% | 60.7% |
| vote7 | S-margin+nll | naive | 0.02 | 2.0% | 1.1% | 2.9% | 96.4% | 61.5% |
| vote7 | S-margin+nll | naive | 0.05 | 2.2% | 1.7% | 2.9% | 100.0% | 61.8% |
| vote7 | S-margin+nll | naive | 0.1 | 2.2% | 1.7% | 2.9% | 100.0% | 61.8% |
| vote7 | — | ungated | — | 2.2% | 1.7% | 2.9% | 100.0% | 61.8% |
| vote7 | — | oracle | — | 0.0% | 0.0% | 0.0% | 100.0% | 63.0% |

### All scores: mean harm / mean gain retention / mean accuracy over resplits

| policy | score | method | α = 0.01 | α = 0.02 | α = 0.05 | α = 0.1 |
|---|---|---|---|---|---|---|
| revision | S-nll | crc | 0.9% / 9.5% / 51.3% | 1.9% / 14.5% / 51.1% | 5.0% / 33.1% / 50.3% | 9.9% / 54.5% / 48.8% |
| revision | S-nll | crc_acc | 0.3% / 2.6% / 51.3% | 0.4% / 2.8% / 51.3% | 0.4% / 2.8% / 51.3% | 0.4% / 2.8% / 51.3% |
| revision | S-sc0 | crc | 0.0% / 0.0% / 51.4% | 1.3% / 59.3% / 53.4% | 3.2% / 89.0% / 53.8% | 8.6% / 98.2% / 51.4% |
| revision | S-sc0 | crc_acc | 0.0% / 0.0% / 51.4% | 1.3% / 59.3% / 53.4% | 2.2% / 78.1% / 53.8% | 2.2% / 78.1% / 53.8% |
| revision | S-alt | crc | 0.7% / 42.7% / 53.0% | 0.8% / 50.1% / 53.2% | 3.0% / 72.8% / 53.2% | 3.0% / 72.8% / 53.2% |
| revision | S-alt | crc_acc | 0.7% / 42.7% / 53.0% | 0.8% / 50.1% / 53.2% | 1.8% / 58.0% / 53.1% | 1.8% / 58.0% / 53.1% |
| revision | S-vote | crc | 0.6% / 62.0% / 53.9% | 1.1% / 77.3% / 54.3% | 3.9% / 96.5% / 53.8% | 8.6% / 99.1% / 51.5% |
| revision | S-vote | crc_acc | 0.6% / 62.0% / 53.9% | 1.1% / 76.9% / 54.3% | 1.6% / 80.8% / 54.3% | 1.6% / 80.8% / 54.3% |
| revision | S-conf | crc | 1.0% / 10.8% / 51.4% | 2.0% / 23.1% / 51.4% | 4.9% / 44.3% / 50.9% | 10.0% / 65.2% / 49.2% |
| revision | S-conf | crc_acc | 0.6% / 5.5% / 51.3% | 1.3% / 14.1% / 51.4% | 1.4% / 15.3% / 51.3% | 1.4% / 15.3% / 51.3% |
| revision | S-agree1 | crc | 0.7% / 51.0% / 53.4% | 1.1% / 65.0% / 53.8% | 2.8% / 83.9% / 53.8% | 2.8% / 83.9% / 53.8% |
| revision | S-agree1 | crc_acc | 0.7% / 51.0% / 53.4% | 1.1% / 65.0% / 53.8% | 1.8% / 70.7% / 53.7% | 1.8% / 70.7% / 53.7% |
| revision | S-nll1 | crc | 1.0% / 10.7% / 51.4% | 1.9% / 18.9% / 51.2% | 4.7% / 40.3% / 50.8% | 9.9% / 70.6% / 49.5% |
| revision | S-nll1 | crc_acc | 0.5% / 5.0% / 51.3% | 0.8% / 7.1% / 51.3% | 1.0% / 8.4% / 51.2% | 1.0% / 8.4% / 51.2% |
| revision | S-vote+nll | crc | 1.0% / 70.5% / 54.1% | 2.0% / 85.1% / 54.3% | 4.9% / 97.3% / 53.3% | 9.9% / 99.4% / 50.8% |
| revision | S-vote+nll | crc_acc | 0.9% / 68.2% / 54.0% | 1.2% / 78.7% / 54.4% | 1.4% / 80.0% / 54.3% | 1.4% / 80.0% / 54.3% |
| revision | S-agree1+nll | crc | 1.0% / 58.2% / 53.5% | 1.9% / 71.2% / 53.6% | 4.9% / 86.4% / 52.8% | 9.9% / 92.4% / 50.5% |
| revision | S-agree1+nll | crc_acc | 0.9% / 55.7% / 53.4% | 1.3% / 66.0% / 53.7% | 1.7% / 69.5% / 53.7% | 1.7% / 69.5% / 53.7% |
| revision | S-learned | crc | 1.0% / 62.4% / 53.7% | 1.9% / 80.8% / 54.1% | 4.9% / 89.9% / 53.0% | 9.8% / 95.1% / 50.7% |
| revision | S-learned | crc_acc | 0.9% / 60.0% / 53.6% | 1.6% / 77.5% / 54.1% | 1.7% / 79.2% / 54.1% | 1.7% / 79.2% / 54.1% |
| resample_mean | S-nll | crc | 1.0% / 7.6% / 51.6% | 2.0% / 13.8% / 51.6% | 5.1% / 28.1% / 51.4% | 10.1% / 45.5% / 50.4% |
| resample_mean | S-nll | crc_acc | 0.7% / 5.4% / 51.5% | 1.3% / 9.3% / 51.5% | 2.1% / 12.6% / 51.5% | 2.2% / 13.1% / 51.5% |
| resample_mean | S-sc0 | crc | 0.0% / 0.0% / 51.4% | 0.0% / 0.0% / 51.4% | 3.1% / 77.2% / 56.9% | 7.2% / 92.8% / 56.2% |
| resample_mean | S-sc0 | crc_acc | 0.0% / 0.0% / 51.4% | 0.0% / 0.0% / 51.4% | 3.1% / 77.2% / 56.9% | 3.5% / 79.2% / 56.9% |
| resample_mean | S-alt | crc | 0.4% / 36.3% / 54.5% | 1.2% / 56.8% / 56.0% | 3.3% / 72.1% / 56.3% | 4.9% / 84.5% / 56.6% |
| resample_mean | S-alt | crc_acc | 0.4% / 36.3% / 54.5% | 1.2% / 56.8% / 56.0% | 3.3% / 72.1% / 56.3% | 4.7% / 83.1% / 56.6% |
| resample_mean | S-vote-k | crc | 0.4% / 49.7% / 55.7% | 1.3% / 69.9% / 57.2% | 3.9% / 87.8% / 57.5% | 7.9% / 97.4% / 56.3% |
| resample_mean | S-vote-k | crc_acc | 0.4% / 49.7% / 55.7% | 1.3% / 69.9% / 57.2% | 3.7% / 86.3% / 57.4% | 4.1% / 89.8% / 57.5% |
| resample_mean | S-agree-k | crc | 0.6% / 42.8% / 55.0% | 1.0% / 55.5% / 56.0% | 3.5% / 79.8% / 56.9% | 3.5% / 79.8% / 56.9% |
| resample_mean | S-agree-k | crc_acc | 0.6% / 42.8% / 55.0% | 1.0% / 55.5% / 56.0% | 3.5% / 79.8% / 56.9% | 3.5% / 79.8% / 56.9% |
| resample_mean | S-vote-k+nll | crc | 1.0% / 58.5% / 56.3% | 2.0% / 74.7% / 57.2% | 5.0% / 92.1% / 57.3% | 10.0% / 98.7% / 55.3% |
| resample_mean | S-vote-k+nll | crc_acc | 0.9% / 57.5% / 56.2% | 1.6% / 72.6% / 57.2% | 3.6% / 85.1% / 57.4% | 3.9% / 87.5% / 57.4% |
| resample_mean | S-agree-k+nll | crc | 1.0% / 50.8% / 55.5% | 2.0% / 61.8% / 56.0% | 5.0% / 82.2% / 56.4% | 10.1% / 86.9% / 54.2% |
| resample_mean | S-agree-k+nll | crc_acc | 1.0% / 50.1% / 55.5% | 1.5% / 59.1% / 56.0% | 3.5% / 79.5% / 56.9% | 3.5% / 79.5% / 56.9% |
| sc6 | S-nll | crc | 1.0% / 27.5% / 54.0% | 1.9% / 50.4% / 56.0% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-nll | crc_acc | 1.0% / 26.8% / 53.9% | 1.9% / 49.6% / 56.0% | 2.4% / 99.6% / 61.3% | 2.4% / 99.6% / 61.3% |
| sc6 | S-sc0 | crc | 0.0% / 0.0% / 51.4% | 1.5% / 78.9% / 59.5% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-sc0 | crc_acc | 0.0% / 0.0% / 51.4% | 1.5% / 78.9% / 59.5% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-alt | crc | 0.6% / 38.3% / 55.4% | 1.2% / 61.4% / 57.7% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-alt | crc_acc | 0.6% / 38.3% / 55.4% | 1.2% / 61.4% / 57.7% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-margin | crc | 0.8% / 81.3% / 60.1% | 1.0% / 85.2% / 60.5% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-margin | crc_acc | 0.8% / 81.3% / 60.1% | 1.0% / 85.2% / 60.5% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-margin+nll | crc | 1.0% / 84.2% / 60.3% | 2.0% / 94.4% / 61.0% | 2.4% / 100.0% / 61.4% | 2.4% / 100.0% / 61.4% |
| sc6 | S-margin+nll | crc_acc | 0.9% / 83.7% / 60.3% | 1.9% / 93.2% / 60.9% | 2.4% / 99.0% / 61.3% | 2.4% / 99.0% / 61.3% |
| vote7 | S-nll | crc | 1.0% / 30.1% / 54.3% | 1.9% / 57.0% / 57.0% | 2.2% / 100.0% / 61.8% | 2.2% / 100.0% / 61.8% |
| vote7 | S-nll | crc_acc | 1.0% / 29.6% / 54.3% | 1.9% / 56.4% / 56.9% | 2.2% / 99.7% / 61.8% | 2.2% / 99.7% / 61.8% |
| vote7 | S-sc0 | crc | 0.1% / 2.7% / 51.7% | 1.6% / 87.5% / 60.7% | 2.2% / 100.0% / 61.8% | 2.2% / 100.0% / 61.8% |
| vote7 | S-sc0 | crc_acc | 0.1% / 2.7% / 51.7% | 1.6% / 87.3% / 60.7% | 2.2% / 99.2% / 61.8% | 2.2% / 99.2% / 61.8% |
| vote7 | S-alt | crc | 0.6% / 41.3% / 55.8% | 1.3% / 65.7% / 58.3% | 2.2% / 100.0% / 61.8% | 2.2% / 100.0% / 61.8% |
| vote7 | S-alt | crc_acc | 0.6% / 41.3% / 55.8% | 1.3% / 65.7% / 58.3% | 2.2% / 99.8% / 61.8% | 2.2% / 99.8% / 61.8% |
| vote7 | S-margin | crc | 0.8% / 80.6% / 60.3% | 1.3% / 89.7% / 61.1% | 2.2% / 100.0% / 61.8% | 2.2% / 100.0% / 61.8% |
| vote7 | S-margin | crc_acc | 0.8% / 80.6% / 60.3% | 1.3% / 89.7% / 61.1% | 2.2% / 100.0% / 61.8% | 2.2% / 100.0% / 61.8% |
| vote7 | S-margin+nll | crc | 0.9% / 83.3% / 60.5% | 2.0% / 95.5% / 61.4% | 2.2% / 100.0% / 61.8% | 2.2% / 100.0% / 61.8% |
| vote7 | S-margin+nll | crc_acc | 0.9% / 82.7% / 60.5% | 1.9% / 94.5% / 61.4% | 2.2% / 99.2% / 61.7% | 2.2% / 99.2% / 61.7% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.01)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 0.0% | 2.2% | 0.0% | 79.0% |
| 100 | 100/100 | 1.1% | 2.2% | 66.4% | 81.8% |
| 200 | 100/100 | 0.9% | 1.4% | 66.4% | 76.2% |
| 500 | 100/100 | 1.0% | 1.2% | 71.3% | 75.1% |
| 1000 | 97/100 | 1.0% | 1.1% | 71.5% | 74.6% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.02)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 2.2% | 4.5% | 79.0% | 91.0% |
| 100 | 100/100 | 2.2% | 3.3% | 81.8% | 90.2% |
| 200 | 100/100 | 1.9% | 2.4% | 82.9% | 87.0% |
| 500 | 100/100 | 2.0% | 2.2% | 85.4% | 86.7% |
| 1000 | 97/100 | 2.0% | 2.1% | 85.4% | 86.3% |

## E4b CRC vs naive (revision, S-vote+nll, α = 0.05)

| n_c | valid resplits | CRC harm | naive harm | CRC gain ret. | naive gain ret. |
|---|---|---|---|---|---|
| 50 | 100/100 | 4.5% | 6.7% | 91.0% | 96.6% |
| 100 | 100/100 | 5.3% | 6.3% | 96.2% | 97.5% |
| 200 | 100/100 | 4.8% | 5.2% | 96.6% | 97.2% |
| 500 | 100/100 | 4.9% | 5.1% | 97.1% | 97.2% |
| 1000 | 97/100 | 4.9% | 5.0% | 97.3% | 97.4% |

## E2b revision fix rate among initially-wrong, by # samples agreeing with y0

| agree | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| fixed / n | 133/1573 | 31/203 | 14/98 | 3/38 | 2/24 | 1/10 |
| by # correct samples (analysis only) | 30/1061 | 34/370 | 34/227 | 40/157 | 35/97 | 11/34 |

## Diagnostics

```
{
 "recovery_overlap": {
  "revision": 184,
  "sc6": 454,
  "both_rev_sc6": 104,
  "resample_any": 884,
  "both_rev_resample_any": 154
 },
 "revision_fixes_no_correct_sample": {
  "fixes": 184,
  "none_correct": 30,
  "none_correct_y0_extracted": 23,
  "none_correct_y0_missing": 7
 },
 "changed_revision_equals_top_alternative": {
  "n_changed": 1203,
  "share": 0.18453865336658354
 },
 "n_initial_loops": 627,
 "s_conf_sanity": {
  "corr_with_log_len_ratio": 0.1590429758901225,
  "corr_with_copies_y0": 0.15419663187550264,
  "copies_y0_rate": 0.2045,
  "note": "copies_y0 uses text tails when full texts are absent"
 }
}
```
