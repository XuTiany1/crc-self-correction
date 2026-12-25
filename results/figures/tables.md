# Tables (held-out pool)

Accuracy, harm and gain retention in %. Harm = share of initially correct answers broken. **Gain retention is relative to each policy's own ungated gains, so it isn't comparable across policies.** Gens = generations per problem at deployment. Resampling = average of 5 separately calibrated experiments.

## Main table: means over 100 resplits

| Method | Llama-3.1-8B, MATH: Acc / Harm / Gain ret. / Gens | Llama-3.1-8B, GSM8K: Acc / Harm / Gain ret. / Gens | Qwen2.5-7B, MATH: Acc / Harm / Gain ret. / Gens | Qwen2.5-7B, GSM8K: Acc / Harm / Gain ret. / Gens |
|---|---|---|---|---|
| Keep initial | 51.4 / 0.0 / 0.0 / 1 | 84.7 / 0.0 / 0.0 / 1 | 75.5 / 0.0 / 0.0 / 1 | 92.6 / 0.0 / 0.0 / 1 |
| Always revise | 46.0 / 19.4 / 100.0 / 2 | 67.7 / 23.4 / 100.0 / 2 | 75.1 / 2.1 / 100.0 / 2 | 91.0 / 2.2 / 100.0 / 2 |
| Revision + CRC, S-nll (α=0.01) | 51.3 / 0.9 / 9.5 / 1.05 | 84.6 / 0.7 / 17.5 / 1.05 | 75.2 / 1.0 / 38.9 / 1.25 | 92.0 / 1.0 / 86.1 / 1.45 |
| Revision + CRC, S-conf (α=0.01) | 51.4 / 1.0 / 10.8 / 2 | 84.5 / 0.8 / 15.6 / 2 | 75.5 / 1.0 / 58.5 / 2 | 92.0 / 1.0 / 97.0 / 2 |
| Revision + CRC, S-nll1 (α=0.01) | 51.4 / 1.0 / 10.7 / 2 | 84.1 / 0.8 / 5.6 / 2 | 75.7 / 1.0 / 79.1 / 2 | 91.9 / 1.1 / 68.8 / 2 |
| Revision + CRC, S-vote+nll (α=0.01) | 54.1 / 1.0 / 70.5 / 7 | 86.2 / 0.8 / 76.6 / 7 | 75.9 / 1.0 / 95.5 / 7 | 92.0 / 1.0 / 100.0 / 7 |
| Revision + CRC, S-nll (α=0.02) | 51.1 / 1.9 / 14.5 / 1.09 | 83.8 / 1.9 / 23.5 / 1.08 | 75.0 / 1.9 / 77.5 / 1.79 | 91.2 / 1.9 / 100.0 / 1.86 |
| Revision + CRC, S-conf (α=0.02) | 51.4 / 2.0 / 23.1 / 2 | 84.1 / 1.8 / 33.8 / 2 | 75.2 / 1.9 / 95.1 / 2 | 91.2 / 1.9 / 100.0 / 2 |
| Revision + CRC, S-nll1 (α=0.02) | 51.2 / 1.9 / 18.9 / 2 | 83.4 / 1.9 / 10.9 / 2 | 75.2 / 1.9 / 98.5 / 2 | 91.2 / 1.9 / 100.0 / 2 |
| Revision + CRC, S-vote+nll (α=0.02) | 54.3 / 2.0 / 85.1 / 7 | 85.5 / 1.9 / 84.5 / 7 | 75.2 / 1.9 / 99.5 / 7 | 91.2 / 1.9 / 100.0 / 7 |
| Resampling + CRC, S-nll (α=0.01) | 51.6 / 1.0 / 7.6 / 1.05 | 85.2 / 0.8 / 22.6 / 1.06 | 75.7 / 1.0 / 16.2 / 1.07 | 92.4 / 1.0 / 32.5 / 1.08 |
| Resampling + CRC, S-vote-k+nll (α=0.01) | 56.3 / 1.0 / 58.5 / 6 | 88.4 / 0.8 / 82.4 / 6 | 78.6 / 1.0 / 65.5 / 6 | 93.1 / 1.0 / 75.1 / 6 |
| Resampling + CRC, S-nll (α=0.02) | 51.6 / 2.0 / 13.8 / 1.11 | 85.5 / 1.8 / 43.8 / 1.16 | 75.7 / 2.0 / 29.5 / 1.16 | 92.1 / 1.9 / 61.9 / 1.25 |
| Resampling + CRC, S-vote-k+nll (α=0.02) | 57.2 / 2.0 / 74.7 / 6 | 88.0 / 1.8 / 91.0 / 6 | 78.8 / 2.0 / 82.2 / 6 | 92.6 / 2.0 / 91.0 / 6 |
| Oracle revision (not deployable) | 56.0 / 0.0 / 100.0 / 2 | 87.5 / 0.0 / 100.0 / 2 | 76.7 / 0.0 / 100.0 / 2 | 93.0 / 0.0 / 100.0 / 2 |
| Self-consistency | 61.4 / 2.4 / 100.0 / 6 | 89.8 / 0.6 / 100.0 / 6 | 80.1 / 1.5 / 100.0 / 6 | 93.6 / 0.8 / 100.0 / 6 |
| Self-consistency + CRC (α=0.01) | 60.3 / 1.0 / 84.2 / 6 | 89.4 / 0.6 / 93.8 / 6 | 79.4 / 1.0 / 80.7 / 6 | 93.6 / 0.8 / 95.9 / 6 |
| Self-consistency + CRC (α=0.02) | 61.0 / 2.0 / 94.4 / 6 | 89.8 / 0.6 / 100.0 / 6 | 80.1 / 1.5 / 100.0 / 6 | 93.6 / 0.8 / 100.0 / 6 |
| Combined vote | 61.8 / 2.2 / 100.0 / 7 | 89.3 / 0.9 / 100.0 / 7 | 79.3 / 0.8 / 100.0 / 7 | 93.5 / 0.7 / 100.0 / 7 |
| Combined vote + CRC (α=0.01) | 60.5 / 0.9 / 83.3 / 7 | 89.1 / 0.7 / 91.3 / 7 | 79.2 / 0.8 / 98.7 / 7 | 93.5 / 0.7 / 96.8 / 7 |
| Combined vote + CRC (α=0.02) | 61.4 / 2.0 / 95.5 / 7 | 89.3 / 0.9 / 100.0 / 7 | 79.3 / 0.8 / 100.0 / 7 | 93.5 / 0.7 / 100.0 / 7 |

## Appendix table: single fixed split (seed 0 test half)

| Method | Llama-3.1-8B, MATH: Acc / Harm / Gain ret. / Gens | Llama-3.1-8B, GSM8K: Acc / Harm / Gain ret. / Gens | Qwen2.5-7B, MATH: Acc / Harm / Gain ret. / Gens | Qwen2.5-7B, GSM8K: Acc / Harm / Gain ret. / Gens |
|---|---|---|---|---|
| Keep initial | 50.7 / 0.0 / 0.0 / 1 | 87.7 / 0.0 / 0.0 / 1 | 75.5 / 0.0 / 0.0 / 1 | 92.3 / 0.0 / 0.0 / 1 |
| Always revise | 45.6 / 18.3 / 100.0 / 2 | 69.8 / 23.7 / 100.0 / 2 | 75.6 / 1.9 / 100.0 / 2 | 90.2 / 2.3 / — / 2 |
| Revision + CRC, S-nll (α=0.01) | 50.8 / 0.6 / 8.3 / 1.03 | 87.7 / 0.6 / 18.8 / 1.03 | 75.8 / 0.5 / 43.3 / 1.2 | 91.4 / 1.0 / — / 1.4 |
| Revision + CRC, S-conf (α=0.01) | 50.8 / 0.4 / 7.1 / 2 | 87.5 / 0.4 / 6.2 / 2 | 76.2 / 0.3 / 56.7 / 2 | 91.6 / 0.8 / — / 2 |
| Revision + CRC, S-nll1 (α=0.01) | 50.8 / 0.6 / 8.3 / 2 | 87.3 / 0.6 / 6.2 / 2 | 75.8 / 0.9 / 66.7 / 2 | 91.6 / 0.8 / — / 2 |
| Revision + CRC, S-vote+nll (α=0.01) | 53.3 / 0.5 / 66.7 / 7 | 89.4 / 0.2 / 68.8 / 7 | 76.6 / 0.5 / 93.3 / 7 | 91.1 / 1.4 / — / 7 |
| Revision + CRC, S-nll (α=0.02) | 50.3 / 1.9 / 11.9 / 1.09 | 86.8 / 1.8 / 25.0 / 1.06 | 75.7 / 1.2 / 70.0 / 1.51 | 91.2 / 1.2 / — / 1.75 |
| Revision + CRC, S-conf (α=0.02) | 50.9 / 1.2 / 19.0 / 2 | 87.3 / 1.6 / 37.5 / 2 | 75.7 / 1.5 / 86.7 / 2 | 90.3 / 2.1 / — / 2 |
| Revision + CRC, S-nll1 (α=0.02) | 51.0 / 0.9 / 17.9 / 2 | 86.6 / 1.4 / 6.2 / 2 | 75.7 / 1.7 / 96.7 / 2 | 90.3 / 2.1 / — / 2 |
| Revision + CRC, S-vote+nll (α=0.02) | 53.4 / 1.6 / 83.3 / 7 | 89.6 / 0.4 / 81.2 / 7 | 75.8 / 1.6 / 96.7 / 7 | 90.9 / 1.6 / — / 7 |
| Resampling + CRC, S-nll (α=0.01) | 50.9 / 0.8 / 5.7 / 1.04 | 87.8 / 0.2 / 6.8 / 1.02 | 75.7 / 0.7 / 12.8 / 1.06 | 92.2 / 1.0 / 38.2 / 1.09 |
| Resampling + CRC, S-vote-k+nll (α=0.01) | 55.4 / 0.6 / 52.1 / 6 | 90.1 / 0.9 / 82.0 / 6 | 78.4 / 1.0 / 63.9 / 6 | 93.0 / 1.1 / 73.8 / 6 |
| Resampling + CRC, S-nll (α=0.02) | 50.6 / 2.7 / 13.5 / 1.12 | 88.1 / 1.0 / 32.9 / 1.11 | 76.0 / 1.6 / 29.8 / 1.15 | 91.8 / 2.2 / 69.2 / 1.27 |
| Resampling + CRC, S-vote-k+nll (α=0.02) | 56.4 / 1.4 / 68.0 / 6 | 89.7 / 1.6 / 87.4 / 6 | 78.7 / 1.7 / 79.3 / 6 | 92.8 / 1.6 / 84.0 / 6 |
| Oracle revision (not deployable) | 54.9 / 0.0 / 100.0 / 2 | 90.5 / 0.0 / 100.0 / 2 | 77.0 / 0.0 / 100.0 / 2 | 92.3 / 0.0 / — / 2 |
| Self-consistency | 61.6 / 1.6 / 100.0 / 6 | 91.2 / 0.6 / 100.0 / 6 | 79.8 / 1.5 / 100.0 / 6 | 93.2 / 1.2 / 100.0 / 6 |
| Self-consistency + CRC (α=0.01) | 59.5 / 0.4 / 77.2 / 6 | 91.2 / 0.6 / 100.0 / 6 | 79.2 / 1.1 / 81.7 / 6 | 93.2 / 1.2 / 100.0 / 6 |
| Self-consistency + CRC (α=0.02) | 60.2 / 1.0 / 85.3 / 6 | 91.2 / 0.6 / 100.0 / 6 | 79.8 / 1.5 / 100.0 / 6 | 93.2 / 1.2 / 100.0 / 6 |
| Combined vote | 61.7 / 1.9 / 100.0 / 7 | 90.9 / 0.8 / 100.0 / 7 | 79.0 / 0.9 / 100.0 / 7 | 93.0 / 1.0 / 100.0 / 7 |
| Combined vote + CRC (α=0.01) | 59.7 / 0.4 / 76.5 / 7 | 90.9 / 0.8 / 100.0 / 7 | 79.0 / 0.9 / 100.0 / 7 | 93.0 / 1.0 / 100.0 / 7 |
| Combined vote + CRC (α=0.02) | 61.1 / 1.1 / 91.6 / 7 | 90.9 / 0.8 / 100.0 / 7 | 79.0 / 0.9 / 100.0 / 7 | 93.0 / 1.0 / 100.0 / 7 |

## Appendix: no-loop sensitivity (full pool, no gate)

"Without loops" drops problems whose initial answer is a repetition loop. "Both extracted" keeps only problems where the initial and the revised output each contain an answer. Cells are accuracy (harm).

| Setting | Problems | n | Keep initial | Always revise | Self-consistency | Combined vote |
|---|---|---|---|---|---|---|
| Llama-3.1-8B, MATH | All | 4,000 | 51.3 | 45.9 (19.5) | 61.5 (2.4) | 61.9 (2.2) |
| Llama-3.1-8B, MATH | Without loops | 3,373 | 60.8 | 53.4 (19.6) | 68.3 (2.4) | 68.8 (2.2) |
| Llama-3.1-8B, MATH | Both extracted | 2,282 | 65.0 | 54.1 (27.0) | — | — |
| Llama-3.1-8B, GSM8K | All | 1,119 | 84.7 | 67.8 (23.3) | 89.8 (0.6) | 89.5 (0.9) |
| Llama-3.1-8B, GSM8K | Without loops | 1,100 | 86.2 | 68.9 (23.3) | 90.4 (0.6) | 90.0 (0.9) |
| Llama-3.1-8B, GSM8K | Both extracted | 788 | 85.2 | 60.9 (32.9) | — | — |
| Qwen2.5-7B, MATH | All | 4,000 | 75.5 | 75.1 (2.1) | 80.1 (1.5) | 79.2 (0.8) |
| Qwen2.5-7B, MATH | Without loops | 3,969 | 76.1 | 75.6 (2.1) | 80.4 (1.5) | 79.6 (0.8) |
| Qwen2.5-7B, MATH | Both extracted | 3,956 | 76.4 | 75.8 (2.1) | — | — |
| Qwen2.5-7B, GSM8K | All | 1,119 | 92.6 | 91.0 (2.1) | 93.7 (0.8) | 93.6 (0.7) |
| Qwen2.5-7B, GSM8K | Without loops | 1,119 | 92.6 | 91.0 (2.1) | 93.7 (0.8) | 93.6 (0.7) |
| Qwen2.5-7B, GSM8K | Both extracted | 1,119 | 92.6 | 91.0 (2.1) | — | — |

## Appendix: recovery overlap (full pool, no gate)

| Setting | Fixed by revision | Fixed by self-consistency | Both | Fixed by ≥ 1 of 5 samples | Revision fixes with no correct sample |
|---|---|---|---|---|---|
| Llama-3.1-8B, MATH | 184 | 454 | 104 | 884 | 30 of 184 |
| Llama-3.1-8B, GSM8K | 32 | 63 | 15 | 113 | 6 of 32 |
| Qwen2.5-7B, MATH | 48 | 229 | 29 | 493 | 6 of 48 |
| Qwen2.5-7B, GSM8K | 4 | 20 | 4 | 43 | 0 of 4 |
