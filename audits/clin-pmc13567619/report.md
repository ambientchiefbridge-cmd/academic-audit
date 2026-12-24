# Audit Report: Whole Grain Oats and Barley Products Modify Lipoproteins and Cardiometabolic Risk Markers in Adults: A 6-Week, Double-Blind, Parallel Design, Randomized Controlled Feeding Trial

- Work ID: `clin-pmc13567619`
- Track: `clinical-trials`
- DOI: `10.3390/nu18172873`
- PMCID: `PMC13567619`
- Journal: Nutrients

**Correction (2026-12-23): this audit was first published as reproducing cleanly; it now reports a finding.** The first version noted two totals that do not equal their printed parts and left them out of the verdict as typing errors. They are arithmetic mismatches in the published text and are now sealed as checks 3 and 4. The clean checks are unchanged in result.

## Target Work & Canonical Source Anchors

- `pmc_pmc13567619` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13567619&retmode=xml`

The target is a 2026 report of a six-week, double-blind feeding trial with three parallel arms (control, whole grain oat, whole grain barley), registered as NCT01293604. The Results state that 72 participants were randomized, that four withdrew, and that 68 completed the protocol: 21 control, 23 oat and 24 barley. The audit used the JATS full text with its eleven tables. Figure 1, the participant flow diagram, is an image and was not read.

Registry source note (2026-12-23): the retrieved ClinicalTrials.gov record for NCT01293604 no longer matched the SHA-256 saved at first retrieval. It was retrieved again and the current SHA-256 is recorded. No check in this audit reads that record.

## Audited Claims & Verbatim Quotes

- Results: "Approximately 16% of subjects ( n = 10) used antihypertensive medications, with 14.3% ( n = 3) in the control arm, 17.4% ( n = 4) in the oat arm, and 16.7% ( n = 4) in the barley arm."
- Statistical analysis: "19 participants/arm or 19x3 = 54 subjects for the study. Five additional participants were enrolled per arm to account for possible attrition."
- Table 1: "Sex (n) M = 11, F = 10 M = 11, F = 12 M = 11, F = 13".
- Results: "females ( n = 35) and males ( n = 33)".

## Deterministic Forensic Verification

| Check | Printed parts | Recomputed | Printed total or share | Result |
| --- | --- | --- | --- | --- |
| 1. Sex counts | 11, 11, 11 and 10, 12, 13 | 33, 35; arms 21, 23, 24 | 33, 35; 21, 23, 24 | agrees |
| 2. Medication shares by arm | 3/21, 4/23, 4/24 | 14.29, 17.39, 16.67 % | 14.3, 17.4, 16.7 % | agrees |
| 3. Medication total | 3 + 4 + 4 | 11 | 10 | differs by 1 |
| 4. Required sample | 19 x 3 | 57 | 54 | differs by 3 |

Between-arm Cohen's d values were also recomputed from the post-intervention means and standard errors, with each standard error converted to a standard deviation by the square root of the arm size. For this correction the calculation was repeated for 78 rows: 21 in Table 5, 9 in Table 7, and all 39 in Table 9 and 9 in Table 11. Every repeated row agrees with the printed d within the rounding of its inputs. This is a supporting calculation and is not a sealed check.

## Counterfactual Mechanism & Sensitivity Analysis

![Printed and recomputed totals](diagrams/mechanism.svg)

For check 3, the rest of the sentence points to 11. Eleven of 68 is 16.2 %, which fits "Approximately 16%". Ten of 68 is 14.7 %. Each arm count also matches its own percentage, and changing any one of them by a single person would break that match. The printed 10 is the only number in the sentence that does not fit.

For check 4, the paper's enrollment supports 19 per arm. Five more per arm gives 24 per arm and 72 in total, which is the number randomized. A total of 54 would need 18 per arm, and 18 plus five would give 69. The printed 54 is the number that does not fit.

## Falsification Checks & Alternative Explanations

The three arms are separate groups, so nobody can be counted twice and the arm counts must add to the total. The same arm sizes are used for the baseline table and for the medication percentages, so a different population does not explain the gap. The word "Approximately" applies to the percentage and not to the count. The mismatch between 10 of 68 and 16 % is the same difference seen from another side, so it is not sealed separately.

For the sample size, the printed text gives the multiplication itself. No rounding, attrition allowance or design factor is placed between 19x3 and 54.

Three other observations have a possible explanation or cannot be settled from the paper, so they are described and not sealed:

- Baseline blood pressure differs between Table 1 and the pre-intervention columns of Table 10. Systolic values are 115.5, 119.3 and 109.5 in Table 1 against 115.8, 117.7 and 106.1 in Table 10. Diastolic values are 70.5, 73.2 and 68.2 against 71.0, 73.1 and 66.3. The two tables may come from different visits. The paper does not say.
- In Table 8 the VCAM values carry the letters a (control), b (oat) and a,b (barley). Read in the usual way, barley does not differ from control, while the Results say it does (p = 0.0320). If a shared letter instead marks a pair that differs, the table agrees with the text. The footnote reads "Different superscript letters in a row indicate statistically significant differences".
- The pre-intervention apolipoprotein B48 value in Table 4 is 0.109 for control and 0.666 and 0.686 for the other arms. The text does not comment on it.

The oat soluble fiber total in Table 3 (4.1 from 0.9 and 3.1) is within the rounding of its parts.

## Limitations & Scope of Verdict

The verdict covers counts and products printed in the text and in Table 1. It does not test the mixed-model p-values, the adjusted means or the participant flow figure. The two sealed differences do not enter the lipid, blood pressure or inflammation results, and nothing here shows that those results are wrong. If 57 was the intended requirement, the 68 completers still exceed it. This report does not state how either difference arose.
