# Audit Report: CancerLLM: a large language model in cancer domain

- Work ID: `ml-pmc13036061`
- DOI: `10.1038/s41746-026-02441-8`
- PMCID: `PMC13036061`
- Journal: NPJ digital medicine (2026)

## Target Work & Canonical Source Anchors

The source is a 2026 research article that introduces CancerLLM, a 7-billion-parameter language model adapted to cancer clinical text, and compares it with published medical language models on two tasks: cancer phenotype extraction and diagnosis generation. The audited source is the JATS full text cached from PubMed Central under PMCID PMC13036061. The paper reports eight tables and three figures. The figures are not machine-readable in the cached text, so their values were not tested. No supplementary files are listed by the source and none was retrieved.

The independent cohort is described as 2,000 patients divided into 1,600 for training, 200 for validation and 200 for testing. The test split contains 553 clinical notes.

## Audited Claims & Verbatim Quotes

- Table 1, Llama-2 7B row: "Llama-2 7B 33.18 33.18 33.18 42.80 42.80 42.80 55.09 55.09 55.09 43.96". The last value is the Average.
- Introduction, definition of the average: "the average F1 score, which includes Exact Match, BLEU-2, and ROUGE-L".
- Table 5, Exact Match F1: 65.28 (Bio-Mistral 7B), 68.17 (LLama3 8B), 45.57 (Qwen-7B), 59.67 (PMC LLaMA 13B) and 82.10 (CancerLLM).
- Independent cohort: "the validation and testing subsets included 728 and 553 notes, respectively".

## Deterministic Forensic Verification

Six checks were sealed. Five reproduce and one fails.

| Check | Printed value | Recomputed (derived) | Outcome |
| --- | --- | --- | --- |
| Table 1 Average, Llama-2 7B | 43.96 | (33.18 + 42.80 + 55.09) / 3 = 43.69 | discrepancy |
| Table 5 Bio-Mistral 7B | 65.28% | 361 / 553 = 65.280% | reproduced |
| Table 5 LLama3 8B | 68.17% | 377 / 553 = 68.174% | reproduced |
| Table 5 Qwen-7B | 45.57% | 252 / 553 = 45.570% | reproduced |
| Table 5 PMC LLaMA 13B | 59.67% | 330 / 553 = 59.675% | reproduced |
| Table 5 CancerLLM | 82.10% | 454 / 553 = 82.098% | reproduced |

The Average check uses equal weights, which is how the paper defines its average F1. Every other row of Tables 1, 2, 4 and 5 agrees with that definition to within 0.007 (derived), inside the 0.01 rounding allowance. The Llama-2 7B row misses by 0.27.

The published significance tests support the Table 5 counts. The exact McNemar p-values for 105 against 28, 105 against 12 and 146 against 22 recompute to the printed 1.12e-11, 1.04e-19 and 1.20e-23. The differences of 77, 93 and 124 notes equal the differences between the counts in the table above, and divided by 553 they give the printed 0.139, 0.168 and 0.224 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exchanging the last two digits of 43.69 gives the printed 43.96. The source does not show how the value arose. With either value Llama-2 7B has the lowest average of the 17 models in Table 1, so no ranking changes. The CancerLLM averages of 86.81 and 91.78 reproduce from their cells.

## Falsification Checks & Alternative Explanations

For the average, no alternative in the paper explains the value. Averaging all nine cells gives the same 43.69, because precision, recall and F1 are identical within each metric. Rounding of the printed cells can move the mean by at most 0.005.

For the Table 5 scores, a denominator of 200 patients was also tested. None of the five values is a multiple of 0.5%, so they cannot be shares of 200 patients. The text also prints 553 test notes, and 553 is the only denominator up to 1,000 that reproduces all five. The scores are therefore shares of notes, and they are not findings.

Items left unsealed:

- The text says "Each test instance corresponds to a unique patient case". The scores use 553 notes from 200 patients, so some patients contribute more than one instance. This is a description, and no kernel check can test it.
- Table 3 prints 62,86 where Table 1 prints 62.86, which is a decimal comma. It also prints 3767 MB for ClinicalCamel-70B on diagnosis generation, against 37,716 MB on phenotype extraction. No kernel check tests memory figures.

## Limitations & Scope of Verdict

The verdict covers one average in Table 1 and the five Exact Match values in Table 5. It does not test the training procedure, the data sources, or values shown only in figures. The audit used the cached JATS full text, the PDF was not compared with it, and the source lists no supplementary file.
