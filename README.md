# Evaluating Factual Reliability and Hallucination in LLMs Across MSA and Saudi Arabic Dialects

Data, code and annotation records for a Master's capstone in Data Science at Prince Sattam bin Abdulaziz University.
The study asks whether the same factual question, asked in Modern Standard Arabic (MSA), Najdi or Hijazi Arabic, changes how reliable the answers of large language models are.

**Authors:** Areej Bahshwan, Alshikah Alqahtani, Shahad Almubki, Shahad Alzoman
**Supervisor:** Dr. Ola Alqahtani

## Study at a glance

| | |
|---|---|
| Questions | 589 unique questions adapted from the HalluScore Train split (621 available; 30 pilot items and 2 duplicates excluded) |
| Varieties | MSA, Najdi, Hijazi: 1,767 same-meaning formulations |
| Models | GPT (`gpt-5.6-terra`), ALLaM (`humain-ai/ALLaM-7B-Instruct-preview`), Qwen (`Qwen/Qwen3-8B`) |
| Responses | 5,301 (one per model per formulation), all human-reviewed and labelled in six categories |
| Primary outcome | Hallucination = Full + Partial Hallucination; matched triplets containing "Other" are excluded (n = 1,702) |
| Annotation reliability | Fleiss' κ = 1.00 (binary) and 0.86 (six categories) on 60 responses labelled independently by four annotators |

**Main findings.** Pooled hallucination rates differ strongly by model (GPT 22.5%, ALLaM 63.5%, Qwen 79.2%), while aggregate gaps between dialects are small (under 4 percentage points) and 8 of 9 paired dialect contrasts are equivalent within ±5 points. Even so, 16.7% of matched question–model cases (284 of 1,702) changed hallucination status across equivalent formulations, so similar overall rates do not imply consistent factual reliability across dialects.

These results are computed from the released human labels. Primary denominators are 583 GPT, 575 ALLaM and 544 Qwen question–model triplets. Equivalence uses individual approximate 90% paired confidence intervals, not the 95% intervals shown in the forest plot. Reference and provenance qualifications are documented in `docs/Data_Notes.md`.

## Repository structure

```
data/
  questions/            Questions in three varieties, reference answers, explanations, type and domain
  responses_and_labels/ All 5,301 model responses with human labels
  annotation/           Independent labels of four annotators on 60 responses (anonymised)
  qualitative/          The 15 illustrative cross-dialect disagreement cases and the sampling frame
notebooks/
  HalluScore_Generation_Experiment.ipynb       Generates the model responses (Colab; GPU and OpenAI API key)
  HalluScore_Statistical_Analysis.ipynb        Statistical analysis, tables and figures
  HalluScore_Inter_Annotator_Agreement.ipynb   Inter-annotator agreement
docs/
  Human_Evaluation_Guide.md                    Six-category labelling guide
  Data_Notes.md                               Reference and provenance qualifications
results/                Reproduced statistical and agreement workbooks and three figures
scripts/
  reproduce_results.py                        Runs analysis and agreement only; no model generation
requirements.txt                              Analysis dependencies
requirements-tested.txt                       Exact review-environment versions
requirements-generation.txt                   Optional Colab generation dependencies
CHANGELOG.md                                  Submission-preparation changes
SHA256SUMS.txt                                 Package file checksums
```

## Data

| File | Contents |
|---|---|
| `data/questions/HalluScore_Dialect_589.xlsx` (`.csv`) | Sheet `Final_Data_589`: `Final_MSA_Question`, `Najdi_Question`, `Hijazi_Question`, original and validated reference answers and explanations, normalised type and domain. Further sheets document the changes made to the source data. |
| `data/responses_and_labels/HalluScore_Merged_Final.xlsx` | `Merged_Data`: question, reference answer, response and human label for each variety, per model. `Raw_For_Analysis`: labels only (input of the analysis notebook). `Label_Counts`: label counts per model and variety. |
| `data/annotation/IAA_Annotations.xlsx` | The 60 responses with the four annotators' labels (`Annotator_1` to `Annotator_4`), plus the labelling instructions and agreed rules (Arabic). |
| `data/qualitative/HalluScore_Qualitative_Cases.xlsx` | 15 illustrative cases (five per model). The frame retains 328 pre-exclusion candidates: 44 contain Other, leaving 284 eligible cases. Reviewed replacements mean the final sample is illustrative, not a representative random sample. |

**Labels:** Correct, Correct-Incomplete, Partial Hallucination, Full Hallucination, Refusal, Other. See `docs/Human_Evaluation_Guide.md`.

## Reproducing the results

Use Python 3.12 (the submission-review version) or a compatible environment. From the repository root:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/reproduce_results.py
```

For the exact package versions used in the review, install `requirements-tested.txt` instead. These are review versions, not a reconstructed original generation environment. A Jupyter frontend is optional when opening notebooks manually.

1. **Statistical analysis.** `notebooks/HalluScore_Statistical_Analysis.ipynb` reads `data/responses_and_labels/HalluScore_Merged_Final.xlsx` directly. Paths work from the repository root or `notebooks/`; outputs go to `results/`. In Colab with only the notebook, upload the workbook when prompted.
2. **Inter-annotator agreement.** `notebooks/HalluScore_Inter_Annotator_Agreement.ipynb` reads `data/annotation/IAA_Annotations.xlsx` and exports `results/HalluScore_IAA_Results.xlsx`. In single-notebook Colab mode, upload the workbook to the current folder first. Separate original labels are not supplied; that optional comparison is not reproduced. Neither analysis needs a GPU or API key.
3. **Response generation (optional).** The cleaned `notebooks/HalluScore_Generation_Experiment.ipynb` is for Colab and is disabled by default. Enable only the required model sections. It needs the question workbook, a suitable GPU for ALLaM/Qwen, and the user's Colab secret `OPENAI_API_KEY` for GPT. Final settings: GPT low reasoning effort and 1,200 output tokens; ALLaM/Qwen greedy decoding, float16 and 400 new tokens; Qwen thinking disabled. A separate reproduction checkpoint folder prevents mixing historical runs. Model identifiers are retained as recorded; current availability is not guaranteed. Rerunning may return different responses, so use the released responses for analysis. Historical trials and diagnostic logs remain in the originally supplied ZIP, outside this submission package.

## Source of the questions

The original questions come from **HalluScore** (Alansari & Luqman, 2026, https://arxiv.org/abs/2605.17007). They are shared here with the permission of the authors, who asked that the original source be credited. Please cite HalluScore if you use this data. The Najdi and Hijazi adaptations, reviews, corrections, model responses and human labels are by the project team.

## License

Code: MIT (see `LICENSE`). Data: CC BY 4.0 (see `DATA_LICENSE.md`).
Upstream material remains subject to the actual permission granted by its rights holders; the permission scope should be checked before public redistribution.

## Citation

See `CITATION.cff` (GitHub shows a "Cite this repository" button).
