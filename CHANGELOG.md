# Submission preparation — 2026-11-26

## Organization and reproducibility

- Standardized statistical and agreement paths to the repository's data folders and `results/`; tested execution from both the repository root and `notebooks/`.
- Reproduced the statistical workbook and three figures; added an agreement-results workbook.
- Added analysis requirements, exact tested versions, optional generation dependencies, `.gitignore`, file checksums and `scripts/reproduce_results.py`.
- Added structural and label-validation checks; preserved current-data estimators and observed results. Clarified binary versus detailed-label denominators and confidence-interval interpretation. Corrected latent IAA handling of degenerate κ and missing optional original labels.

## Removed from the submission package

The generation notebook no longer includes initial 400-token GPT trials, pilot configuration conflicts, historical retry cells, interrupted optional Qwen diagnostics, duplicate model-load tests, model-download/GPU logs or historical output displays. The originally supplied ZIP remains the unchanged historical record outside this package. The clean notebook contains final-limit generation only, disabled by default, and uses a separate reproduction checkpoint folder.

## Workbook documentation fixes

The first note in the qualitative workbook now distinguishes 328 pre-exclusion candidates, 44 Other-containing exclusions and 284 eligible candidates. Sampling records and selected cases are unchanged.

Historical `Complete_Change_Log` row 218 originally had A=824, B=741, action in C, old question in D and approved question in E. It was realigned to the existing schema: A=741, B=action, C=old question, D=approved question, E=blank. Its approval fields were retained, and the original shifted identifier and repair were recorded in the row's review reason. This changes historical documentation only; final questions are unchanged.

## Preserved and qualified

No final question formulation, reference answer in the final 589 records, response text, human label, analysis-label row or qualitative-case record was altered. Historical freeze-text differences and overlapping evaluation rules are documented in `docs/Data_Notes.md` for team adjudication rather than silently repaired. Upstream permissions and original generation provenance were not reconstructed or invented.
