# Uzbek encoders: Latin vs Cyrillic script robustness (SIB-200)

Code and result summaries for experiments with four encoders (XLM-R base, mBERT, TahrirchiBERT-base, TahrirchiBERT-small) on SIB-200 (uzn_Latn) in three script conditions: original Latin (latn), apostrophe-normalised Latin (latn_norm) and rule-based Latin-to-Cyrillic transliteration (cyrl).

- `translit_uz.py` – rule-based transliterator; `prepare_data.py` – builds the three conditions.
- `exp_encoder_sib200.py`, `analyze_encoder.py`, `analyze_deep.py` – training and analysis.
- `analysis/perclass.py` – per-class F1 (tested on a one-seed smoke file only).
- `notebooks/` – Kaggle notebooks; `results_summaries/` and `results/` – text summaries of the runs.

The Cyrillic text is transliterated from Latin, not natural Cyrillic Uzbek. SIB-200 is not redistributed here.
No licence is set yet.
