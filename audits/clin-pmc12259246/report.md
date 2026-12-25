# Audit Report: First-generation and preclinical evaluation of an EphA5-targeted antibody-drug conjugate in solid tumors.

- Work ID: `clin-pmc12259246`
- Track: `clinical-trials`
- DOI: `10.1172/jci188492`
- PMCID: `PMC12259246`
- Journal: The Journal of Clinical Investigation (2025)
- Registration: NCT06014658

## Target Work & Canonical Source Anchors

The audited source is the PMC full-text XML for PMC12259246 (source id `pmc_pmc12259246`; SHA-256 recorded in `source_snapshot.json`). The article reports preclinical work on MBRC-101, a humanized antibody-drug conjugate that targets EphA5, including immunohistochemistry (IHC) of EphA5 in human tumour samples, epitope mapping, cell-binding assays and animal studies. The registration NCT06014658 is linked in the article. The article's body text was audited. The three tables are images only and are not in the XML, and the two supplementary items were not downloaded. The registry record was retrieved for scope comparison only.

## Audited Claims & Verbatim Quotes

Claim 1, tumour expression. The Results state that EphA5 "is also expressed in several other human solid tumors, including 84% of breast (estrogen-receptor-positive, n = 23 of 26 [88%]; triple-negative breast cancer [TNBC], n = 18 of 23 [78%]), 70% of gastric ( n = 7 of 10), and 68% of colon ( n = 15 of 22) cancers". Each percentage is audited against the count printed beside it.

Claim 2, scoring method. The Methods state: "The percentage of EphA5 + cells was determined based on EphA5 expression analysis conducted by board-certified pathologists."

Claim 3, membrane H-scores. The Methods, describing the patient-derived xenograft models, state that one tumour "had a membrane H-score of 55, with 5% of cells scoring at 1+ intensity; 10% of cells scoring at 2+, and 30% of cells scoring at 3+." Other stated scores follow the same format, for example "membrane H-score of 120, with 10% of cells scoring at 1+ intensity, 10% of cells scoring at 2+, and 30% of cells scoring at 3+."

## Deterministic Forensic Verification

Ten checks were sealed: four sample percentages and six H-scores. Nine reproduce and one does not. Each of the first four takes a printed count, a printed denominator and a printed whole-number percentage, and the kernel recomputes the percentage and compares it at the printed number of decimals.

Check 1 (`chk-breast-er-23-of-26`). Twenty-three of 26 gives 88.46 percent (computed), which rounds to 88. The printed 88 reproduces.

Check 2 (`chk-breast-tnbc-18-of-23`). Eighteen of 23 gives 78.26 percent (computed), which rounds to 78. The printed 78 reproduces.

Check 3 (`chk-gastric-7-of-10`). Seven of 10 gives 70.00 percent (computed). The printed 70 reproduces.

Check 4 (`chk-colon-15-of-22`). Fifteen of 22 gives 68.18 percent (computed), which rounds to 68. The printed 68 reproduces.

The first four checks use the same Results sentence for their counts and percentages, and the Methods sentence is recorded as the falsification quote. Each check is a separate row, so a failure in one would not carry to the others.

Not sealed: the combined breast figure. The printed subgroup counts sum to 41 of 49 (computed), which rounds to 84, matching the printed 84 percent. The text does not state that the two subgroups make up the 49 breast samples, so this reconciliation was recorded as untested and not sealed.

Checks 5 to 10 (`chk-hscore-55`, `chk-hscore-120`, `chk-hscore-18`, `chk-hscore-45`, `chk-hscore-95`, `chk-hscore-29`) test the six membrane H-scores that are printed with their cell shares. An H-score is 1 times the percentage of cells at 1+, plus 2 times the percentage at 2+, plus 3 times the percentage at 3+, so it runs from 0 to 300. Divided by 100 it is the mean staining intensity per cell, which is how the weighted-mean kernel tests it. The unstained share is derived as 100 minus the printed shares.

| Printed H-score | Shares at 1+, 2+, 3+ (percent) | Computed | Result |
| --- | --- | --- | --- |
| 55 (TM00098) | 5, 10, 30 | 115 | does not match |
| 120 (TM01141) | 10, 10, 30 | 120 | matches |
| 18 | 2, 5, 2 | 18 | matches |
| 45 (TM00226) | 20, 5, 5 | 45 | matches |
| 95 (TM00219) | 15, 10, 20 | 95 | matches |
| 29 (TM00188) | 10, 2, 5 | 29 | matches |

The score of 55 is sealed as a finding with the verdict `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`. The gap is 60 points (computed). The other five scores are sealed as reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the four sealed percentages and the H-score of 55 relate to the printed counts. The breast, gastric and colon percentages are printed against small denominators, so each whole-number rounding band is wide relative to one sample. For the breast ER-positive figure, one fewer positive sample (22 of 26) would give 84.62 percent (computed), which rounds to 85 and would not match the printed 88. One more positive sample (24 of 26) gives 92.31 percent (computed), which also would not match. The printed 88 therefore identifies the count 23 against the denominator 26 uniquely among the nearby values.

For the TNBC figure, 18 of 23 is the only count near 18 that rounds to 78 against 23 (computed: 17 of 23 gives 73.91 and 19 of 23 gives 82.61). The gastric and colon figures are sensitive in the same way.

For the H-score of 55, the stated value would be reproduced if the 3+ share were 10 percent instead of 30 (5 + 20 + 30 = 55, computed), or if the 3+ cells were given a weight of 1. The article does not show which printed number is off, so neither reading is claimed as the cause. If every printed share were off by half a point, the computed score would still lie between 112 and 118 (computed).

## Falsification Checks & Alternative Explanations

Alternative 1, a different denominator for the breast figure. The text prints 26 and 23 as the denominators for the ER-positive and TNBC groups. A different denominator would change the printed percentage. None of the printed percentages requires a denominator other than the one printed, so the four sealed checks do not depend on an unprinted denominator.

Alternative 2, the combined breast figure. The 84 percent may come from a different breast sample set that includes samples not counted in the two subgroups. The text does not say this. The combined figure reproduces only under the assumption that the subgroups make up the 49 samples, so it was not sealed.

Alternative 3, rounding convention. Half-up and half-even rounding give the same result for all four sealed checks, because no exact value falls on a rounding tie.

Alternative 4, the H-score of 55. A scoring convention different from the one used for the other five stated scores would explain the difference. The article does not state such a convention. The same arithmetic reproduces the other five scores, and the Results give an H-score range of 0 to 290, which fits the standard 0 to 300 scale. The article does not write out the formula, so the weights 1, 2 and 3 rest on the standard definition and on those five matches.

Alternative 5, the colon figures. The Results give 68 percent of colon samples (n = 15 of 22) and separately state that "approximately 45% of cancer cells showed positive EphA5 staining". These sentences use different measures, a percentage of samples and a percentage of cells, so they are not in direct conflict, and the text does not reconcile them.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because one of the six H-scores does not follow from its printed cell shares. The score describes the staining of one model tumour, and no efficacy or safety result was recomputed from it, so the headline impact is marked as not affected. The four sample percentages and the other five H-scores reproduce. The verdict does not cover the pharmacokinetic and toxicology values in Tables 1 to 3, which are images only, or the TROP2 score of 230, which was printed without cell percentages and so cannot be recomputed. The monkey and rat group arithmetic is count-only and was not sealed. The registry record lists Phase 1/1b and Phase 2, while the article refers to the Phase 1/1b part only; this scope difference was recorded and not sealed. Supplementary material was not downloaded.

A PubPeer thread with one comment, last dated 2026-12-07, is listed as prior scrutiny in the precheck. Its content was not reviewed for this audit. Only the thread's existence and date are recorded here. No retraction or expression of concern is listed for this article.
