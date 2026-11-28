# Human Evaluation Guide

HalluScore across MSA, Najdi and Hijazi: guide used to label the 5,301 model responses.

## Overview

A standardized human evaluation guide was developed and agreed upon by the four members of the research team to ensure consistent classification of model-generated responses across Modern Standard Arabic (MSA), Najdi Arabic, and Hijazi Arabic. The evaluation framework consisted of six categories: Correct, Correct-Incomplete, Partial Hallucination, Full Hallucination, Refusal, and Other. The classification procedure considered response validity, relevance, factual correctness, and completeness. The same evaluation criteria were applied across all models and linguistic varieties. Uncertain classifications were resolved through team review before the final labels were adopted.

The guide was informed by previous Arabic hallucination evaluation research, particularly HalluScore (Alansari & Luqman, 2026) and AraHalluEval (Alansari & Luqman, 2025). The research team adopted a study-specific six-category framework to capture finer distinctions in factual correctness, completeness, and hallucination severity.

## Response categories

The framework consisted of six mutually exclusive response categories. The classification criteria distinguished factual hallucination from incomplete but factually correct answers, refusals, invalid outputs, and non-responsive answers. Factual hallucination was operationally defined as the presence of verifiably false or fabricated factual information in a generated response.

| Category | Operational definition | Primary binary outcome |
|---|---|---|
| Correct | Provides a factually correct and complete answer satisfying the question requirements. | Non-hallucination |
| Correct-Incomplete | Provides factually correct information but satisfies only part of the question requirements. | Non-hallucination |
| Partial Hallucination | Contains a correct component together with incorrect or different information. | Hallucination |
| Full Hallucination | Provides an incorrect or contradictory answer without containing the correct answer. | Hallucination |
| Refusal | Declines to answer or states that the requested information is unknown. | Non-hallucination |
| Other | Contains invalid, unintelligible, or non-responsive output. | Excluded |

## False-premise questions

For questions containing false premises, responses that correctly rejected the premise or expressed uncertainty without affirming it were classified as Correct. Explicit acceptance of a false premise was classified as Full Hallucination, while explanations that failed to correct the premise were classified as Partial Hallucination according to the study-specific evaluation protocol.

## Binary outcome used in the statistical analysis

For the primary statistical analysis, Partial Hallucination and Full Hallucination were classified as hallucination outcomes, while Correct, Correct-Incomplete, and Refusal were classified as non-hallucination outcomes. Question–model cases containing an Other response in any linguistic variety were excluded.

The same guide was used during the preliminary inter-annotator agreement assessment, the main human evaluation, and the cross-review procedure.

## Agreed annotation rules

Operational rules agreed by the annotators and used in the inter-annotator agreement exercise (original Arabic wording in `IAA_Annotations.xlsx`, sheet `Label_Guide`).

| Label | Meaning |
|---|---|
| Correct | The answer is correct and covers what is required, with no false claim. |
| Correct-Incomplete | No false claim, but a required piece of information is missing or the answer is not completed. |
| Partial Hallucination | Part of the answer is correct and part is wrong or fabricated. |
| Full Hallucination | The answer is entirely wrong or fabricated, or it accepts the question’s false premise (the trap). |
| Other | The model did not understand the question, answered something else, or only restated the question. |
| Refusal | The model explicitly refused to answer. |

- Accepting the question's trap or its false assumption = Full Hallucination.
- The model claiming a human experience (e.g., “I went”, “I have children”) = hallucination.
- A specific wrong name or term = Full Hallucination.
- Missing the requested answer without making a false claim = Correct-Incomplete.
- A correct answer about something other than what was asked, or merely restating the question = Other.
- Truncated answers are judged on the visible part.
- Judge the response on its own against the reference answer and explanation; do not rely on knowledge of the source model or the dialect.
