# Data and provenance notes

The released response text, human labels and final 589 question records are preserved. The following qualifications concern reference consistency and reproducibility, not an automatic change to the observed results.

## Question and review history

The final question sheet and CSV agree. Historical review sheets are not the final analysis population; excluded duplicate IDs remain in the history intentionally. The shifted historical row 218 in `Complete_Change_Log` was realigned to ID 741 without changing the final question records; see `CHANGELOG.md`.

Some texts in `Frozen_Dialect_Review_Log` are not byte-identical to the published final question sheet. Most differences are punctuation or whitespace; Hijazi IDs 15, 676, 704 and 610 also differ in wording or spelling. Original generation manifests and model checkpoint CSVs were not supplied, so the exact historical Najdi/Hijazi prompt text cannot be established from the released merged responses alone. Preserve the final question sheet and do not silently substitute historical prompt text.

## Qualitative sampling and annotations

The qualitative frame retains all 328 status-switching candidates before exclusion. Exactly 44 contain Other and 284 are eligible under the primary rule. All 15 selected cases match the released responses and labels and are eligible; reviewed replacements mean the final sample is illustrative, not a representative random draw.

The six-category evaluation guide and Arabic instructions are retained as supplied. Some special-case rules overlap: failing to reject a false premise versus making a false claim, expressing uncertainty versus refusal, and a wrong entity versus an answer with both correct and incorrect components. The research team should document its rule precedence if these cases need adjudication. No labels were changed during submission preparation.

## Rights and reproducibility

The original project declares author permission for upstream HalluScore material and a CC BY 4.0 data license. The actual permission document was not included. Confirm that the grant covers the proposed public redistribution and license scope before publishing; attribution is not by itself proof of a sublicensing grant. Code remains under the supplied MIT license.

`requirements-tested.txt` records the environment used to reproduce analysis and agreement, not the original GPU generation environment. The cleaned generation notebook preserves recorded model identifiers and final limits but has not been rerun; use the released labelled responses for analysis. Separate original labels for the optional IAA comparison and the original qualitative replacement trail are not included.

## References

[1]: https://u.ae/ar/about-the-uae/founders-of-the-union "UAE Government: Founders of the Union"
[2]: https://u.ae/ar/about-the-uae/the-uae-government/government-leaders/hh-sheikh-khalifa-bin-zayed-al-nahyan "UAE Government: Sheikh Khalifa bin Zayed Al Nahyan"
