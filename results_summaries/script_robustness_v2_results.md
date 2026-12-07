# Script robustness v2 run (Kaggle "uz_script_robustness full 2", Version 1, GPU T4 x2, 7h49m, successful; log read 2026-11-28)

Changes vs run 1: learning rate chosen separately per training condition (grid 3e-5, 5e-5, 1e-4; seed 13; validation Macro-F1 in that condition); 5 seeds; LLMs Qwen3-8B and Qwen2.5-7B-Instruct, 0-shot and 5-shot (4-bit, A/B/C/D next-token scoring); deep analysis added.
Source: Kaggle log only (numbers below copied from the log tables). [VERIFICATION REQUIRED: re-derive from results.zip before submission]

## Encoders, SIB-200 uzn_Latn (test n=204), test Macro-F1 mean (sd over 5 seeds)
| Model | train | test latn | test cyrl | D_script (cyrl-latn) | Holm p | collapsed runs |
|---|---|---|---|---|---|---|
| XLM-R base | latn | 0.785 (0.010) | 0.480 (0.033) | -0.305 | 0.0001 | 0 |
| XLM-R base | cyrl | 0.620 (0.154) | 0.560 (0.055) | -0.060 | 0.52 | 0 |
| XLM-R base | mixed | 0.516 (0.419) | 0.417 (0.329) | -0.099 | 0.075 | 2 |
| mBERT | latn | 0.751 (0.011) | 0.535 (0.035) | -0.215 | 0.0004 | 0 |
| mBERT | cyrl | 0.667 (0.010) | 0.658 (0.016) | -0.009 | 0.52 | 0 |
| mBERT | mixed | 0.758 (0.020) | 0.664 (0.031) | -0.094 | 0.0024 | 0 |
| TahrirchiBERT-base | latn | 0.832 (0.015) | 0.092 (0.052) | -0.740 | <0.0001 | 0 |
| TahrirchiBERT-base | cyrl | 0.225 (0.078) | 0.405 (0.170) | +0.180 | 0.056 | 1 |
| TahrirchiBERT-base | mixed | 0.815 (0.016) | 0.495 (0.047) | -0.320 | 0.0007 | 0 |
| TahrirchiBERT-small | latn | 0.788 (0.018) | 0.046 (0.043) | -0.742 | <0.0001 | 0 |
| TahrirchiBERT-small | cyrl | 0.125 (0.031) | 0.328 (0.019) | +0.203 | 0.0005 | 0 |
| TahrirchiBERT-small | mixed | 0.797 (0.009) | 0.350 (0.029) | -0.446 | <0.0001 | 0 |

D_typo (apostrophe control) = exactly 0.0000 for every row: latn and latn_norm gave identical predictions. Either the text already uses one apostrophe form or the control is vacuous for these data. [VERIFICATION REQUIRED]
Per-condition pilot (val Macro-F1, best lr): latn 0.80-0.84 for all models; cyrl 0.37-0.66 (XLM-R 0.535 at the grid's lowest lr 3e-5, i.e. optimum possibly outside grid; mBERT 0.659; Tahrirchi-base 0.532 at 5e-5; Tahrirchi-small 0.440 at 5e-5); mixed 0.61-0.73.
Conclusion: per-condition tuning did not remove the large gap: Cyrillic-trained models stay far below Latin-trained ones on their own script (e.g. Tahrirchi-small 0.328 vs 0.788).

## Tokenizer fertility (tokens/word, SIB-200 uzn_Latn, 18,071 words)
XLM-R latn 2.23 / cyrl 3.15; mBERT 2.83 / 3.43; Tahrirchi-base 1.81 / 3.65; Tahrirchi-small 1.78 / 4.48. unk rate ~0 (mBERT 0.15%/0.13%).

## LLMs, Belebele uzn_Latn (n=900), accuracy; D_script = cyrl - latn; character retention 1.0 for Qwen2.5-7B (and Qwen3-8B)
| Model | shots | latn | cyrl | diff | 95% bootstrap CI | McNemar p | Holm p |
|---|---|---|---|---|---|---|---|
| Qwen3-8B | 0 | 0.6867 | 0.6500 | -0.0367 | [-0.0633, -0.0100] | 0.0090 | 0.027 |
| Qwen3-8B | 5 | 0.7256 | 0.6844 | -0.0411 | [-0.0656, -0.0178] | 0.0014 | 0.0057 |
| Qwen2.5-7B-Instruct | 0 | 0.5356 | 0.5167 | -0.0189 | [-0.0533, 0.0144] | 0.31 | 0.54 |
| Qwen2.5-7B-Instruct | 5 | 0.5900 | 0.5711 | -0.0189 | [-0.0500, 0.0122] | 0.27 | 0.54 |
D_typo = 0 (Qwen3 0-shot -0.0011). Truncation 0.
