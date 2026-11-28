# Reproduced results

`HalluScore_Statistical_Results.xlsx` contains statistical summaries, label counts, sensitivity scenarios, paired dialect contrasts, question-clustered logistic regressions, model comparisons, consistency metrics and exploratory type analyses.

`HalluScore_IAA_Results.xlsx` contains numeric agreement summaries, a formatted report table, pairwise agreement and Cohen's κ, disagreements and leave-one-annotator-out results. The optional comparison with separate original labels is not supplied.

The figures are `dialect_forest_plot.png` (95% intervals), `rates_by_model_dialect.png` (primary Other-excluded rates) and `type_by_model_heatmap.png` (primary rates; small groups marked). Equivalence decisions use the paired 90% intervals in the workbook, not the 95% intervals displayed in the forest plot.

Holm-adjusted paired p-values are provided both within each model and across nine comparisons per scenario. Qwen MSA–Hijazi has within-model adjusted p ≈ 0.0296 and all-nine adjusted p ≈ 0.0887. The correction scope must accompany significance statements.

In `Consistency`, `n` is the primary binary denominator; `n_detailed_labels` is the denominator for six-category agreement (589 per model). Perfect binary IAA κ and its degenerate empirical bootstrap interval do not establish zero population uncertainty. The unanimity lower endpoint belongs to a two-sided exact 95% interval, not to a κ interval.

Recomputed from released labels on 2026-11-26 using `python scripts/reproduce_results.py`. Input response texts and labels were not modified. See `docs/Data_Notes.md` for reference-consistency qualifications.
