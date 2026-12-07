# Verification log: manuscript numbers vs Kaggle logs (script robustness paper)

## 2026-11-28 / 2026-12-04
- Table 1 and encoder text (Cyrillic/mixed training, D_script, bootstrap CI, Holm p, collapse counts, pilot ranges): matched the "full 2" log. One sentence on lowest lr corrected (mBERT also best at 3e-5 for Cyrillic training in the main run).

## 2026-12-05: Tables 3-4 (LLM, tokenizer fertility) vs "full 2" log (analyze_llm.py output, exp_diagnostics lines)
- Table 3: all 4 rows match (accuracy Latin/Cyrillic, difference, bootstrap interval, McNemar p, Holm p). Qwen3-8B 0-shot -3.7 pts (Holm 0.027), 5-shot -4.1 (0.0057); Qwen2.5-7B-Instruct -1.9 in both settings (Holm 0.54).
- D_typo: 0 for Qwen2.5-7B both settings and Qwen3-8B 5-shot; -0.0011 (one answer) for Qwen3-8B 0-shot. D_pure -0.0356 (Qwen3 0-shot) vs D_script -0.0367.
- Truncated questions 0; tokenizer character retention 1.0 in all four LLM runs.
- Table 4: all 4 rows match (tokens per word and ratio; 1,004 sentences, 18,071 words). Ratios 1.41, 1.21, 2.02, 2.51.
- No discrepancies found. Source: Kaggle log text, not results.zip. [VERIFICATION REQUIRED: recheck against results.zip before submission]
