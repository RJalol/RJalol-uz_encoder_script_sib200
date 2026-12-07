# Script robustness: lr-grid repeat (1e-5 added) and Belebele apostrophe check
Run: Kaggle "uz-script-robustness-lr-grid" the successful version after Version 8 (number not checked, 8805 s, GPU T4 x2), 2026-12-05. Encoders only, grid 1e-5, 3e-5, 5e-5, 1e-4, 5 seeds, pilot seed 13.
Status: sensitivity check on top of the main v2 run (Tables 1-2 of the manuscript). Numbers read from the Kaggle log; results.zip not downloaded.

## Belebele / SIB-200 apostrophe code points (check_apostrophes.py)
- SIB-200 uzn_Latn (1,004 texts): U+0027 2,283; U+02BB 6; U+02BC 1; others 0 (none in test split).
- Belebele passages (900): U+0027 7,512; U+02BB 28 (14 texts); U+02BC 4 (4 texts) -> 32 non-ASCII in about 18 passages.
- Belebele questions (900): U+0027 1,281; no other variants.
- Belebele answer options (3,600): U+0027 1,428; no other variants.

## Pilot (val Macro-F1, seed 13), best lr per training condition
- XLM-R: latn 3e-5 (0.8218), cyrl 3e-5 (0.5431), mixed 3e-5 (0.7244)
- mBERT: latn 5e-5 (0.8012), cyrl 5e-5 (0.7140), mixed 3e-5 (0.7231)
- TahrirchiBERT-base: latn 5e-5 (0.8359), cyrl 5e-5 (0.5365), mixed 5e-5 (0.7441)
- TahrirchiBERT-small: latn 1e-4 (0.8006), cyrl 5e-5 (0.4389), mixed 1e-5 (0.6190; +0.0035 over 3e-5)
- 1e-5 never best except small/mixed (noise-level margin).
- Not reproducible exactly: same seed and lr differed by up to 0.064 (mBERT cyrl 5e-5: 0.6496 vs 0.7140).

## Final test Macro-F1 (mean of 5 seeds), repeat
- cyrl->cyrl: XLM-R 0.473 (1 collapse), mBERT 0.646, base 0.347 (2 collapses), small 0.332
- latn->latn: 0.785, 0.751, 0.832, 0.788 (identical to main run)
- D_script, Cyrillic training: XLM-R -0.036 (Holm p 0.46), mBERT +0.020 (0.43), base +0.116 (0.23), small +0.216 (0.0003)
- D_script, mixed training: XLM-R -0.162 (0.025), mBERT -0.089 (0.001), base -0.310 (<0.001), small -0.504 (<0.001)
- Latin training: D_script identical to main run (-0.305, -0.215, -0.740, -0.742).

## Conclusion
Adding 1e-5 does not remove the Latin-to-Cyrillic gap. Cyrillic and mixed training are noisy across runs (collapse counts change), so report the main run with this repeat as a sensitivity check. Decision (2026-12-05): kept as Table S1 in the manuscript.
