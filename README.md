# Conformally gated self-correction

Code for gating LLM self-revision with conformal risk control (CRC), on MATH and GSM8K with
Llama-3.1-8B-Instruct and Qwen2.5-7B-Instruct. The gate decides when to replace the initial answer
with a revised one. CRC keeps the expected share of correct initial answers that get broken (the
*harm*) below a chosen level α.

## Results

Accuracy / harm in %, on held-out problems, with α = 1% for the CRC rows. Each value is a mean over 100
random calibration/test splits.

| Method | Llama MATH | Llama GSM8K | Qwen MATH | Qwen GSM8K |
|---|---|---|---|---|
| Keep the initial answer | 51.4 / 0.0 | 84.7 / 0.0 | 75.5 / 0.0 | 92.6 / 0.0 |
| Always revise | 46.0 / 19.4 | 67.7 / 23.4 | 75.1 / 2.1 | 91.0 / 2.2 |
| Revision + CRC | 54.1 / 1.0 | 86.2 / 0.8 | 75.9 / 1.0 | 92.0 / 1.0 |
| Resampling + CRC | 56.3 / 1.0 | 88.4 / 0.8 | 78.6 / 1.0 | 93.1 / 1.0 |
| Self-consistency, no gate | 61.4 / 2.4 | 89.8 / 0.6 | 80.1 / 1.5 | 93.6 / 0.8 |
| Self-consistency + CRC | 60.3 / 1.0 | 89.4 / 0.6 | 79.4 / 1.0 | 93.6 / 0.8 |

- Always revising lowers accuracy in all four settings. The gate brings harm down to about 1%.
- Gated revision beats keeping the initial answer in three settings, but not on Qwen GSM8K, where
  revision fixes only 4 answers.
- Self-consistency (a majority vote over the initial answer and 5 samples) is more accurate than gated
  revision in all four settings.


## Data splits

- **dev**: 1,000 MATH and 200 GSM8K problems. Score parameters are fitted on MATH dev only.
- **pool**: the remaining 4,000 MATH and 1,119 GSM8K problems, held out for the results. The pool is
  split in half: one half calibrates the gate and the other tests it.

## Layout

Start with `crc.py` (the threshold rule), then `scores.py` and `policies.py`.

```
configs/default.yaml     seeds, models, decoding, output location
src/crcsc/
  crc.py                 CRC threshold and the naive baseline
  scores.py              reference-free gating scores
  policies.py            candidate answers: revision, resampling, voting
  evaluate.py            metrics, calibration/test splits
  analysis.py            all experiments for one model and dataset
  data.py, prompts.py, generate.py    datasets, prompts, vLLM generation
  checker.py, label.py, diagnostics.py  answer extraction, equivalence, labels
  fit_dev.py             fits score parameters on the MATH dev split
scripts/                 analysis, figures and tables
tests/                   unit tests
results/pool/            results on the pool per setting (report.md, analysis.json)
results/figures/         figures and tables
results/frozen/          score parameters fitted on dev
```

## Setup

```
pip install -e ".[test]"        # add ",generate" for vLLM (needs a GPU)
pytest -q
```

## Reproducing

Figures and tables, from the included results:

```
python scripts/figures.py
```

Everything from scratch (repeat for `qwen` and `gsm8k`; score parameters are always fitted on MATH dev):

```
python -m crcsc.data                                              # download data, make dev/pool splits
python -m crcsc.generate --model llama --dataset math --split all
python -m crcsc.fit_dev --model llama
python scripts/analyze.py --model llama --dataset math --split pool
python scripts/figures_data.py --model llama --dataset math
python scripts/figures.py
```

Datasets and generations are written to `outputs/`; change `output_root` in the config to move them.

## License

MIT, see [LICENSE](LICENSE).
