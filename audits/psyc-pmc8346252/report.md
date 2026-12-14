# Audit Report: Comprehensive Evaluation of the 5XFAD Mouse Model for Preclinical Testing Applications: A MODEL-AD Study.

- Work ID: `psyc-pmc8346252`
- Track: `psych-behavior`
- DOI: `10.3389/fnagi.2021.713726`
- PMCID: `PMC8346252`
- Journal: Frontiers in aging neuroscience

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8346252, cached from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8346252&retmode=xml` (SHA-256: `f6ef8e810276c070e1a43e1dd323075fcaa303d19dfdc97ef044b6d125492048`). The paper is a 2021 report from the MODEL-AD consortium that characterizes 5XFAD transgenic mice on the C57BL/6J background at 4, 6, and 12 months of age, with male and female mice compared against age-matched controls. The precheck found zero parsed tables and eight figures in the record. The precheck also found 20 candidate test statistics in the text, of which one was flagged and is discussed below.

The audited material is the set of printed F statistics in the sleep and spike-wave EEG analyses (Figure 3 and its surrounding Results text). The Figure 3 legend states "n = 4 per group." The total number of animals behind each F test is not stated in the audited sentences, so no sample size beyond what is printed was used. No value in this report was read from a figure image; every audited value is printed in the running text.

## Audited Claims & Verbatim Quotes

The audited claims are the F statistics with printed p values quoted below. Each quotation was extracted with `desk.py quote` from the JATS record and is verbatim apart from the bracketed inline-tag spacing in the source.

- Wake, NREM, and REM comparisons: "F (12, 60) = 1.054, p = 0.41" and "F(12, 60) = 0.8458, p = 0.60".
- Female waking and NREM comparisons: "F (1, 12) = 24.16, p < 0.01" and "F (1, 12) = 22.86, p < 0.01".
- REM simple main effect and interaction terms: "F (3, 24) = 3.409, p = 0.03" and "F (3, 24) = 0.4180, p = 0.74".
- Mean episode duration: "F (6, 36) = 2.039, p = 0.09" and "F (3, 36) = 2.539, p = 0.07".
- Spike-wave comparisons: "F (1, 12) = 0.285, p = 0.60", "F (1, 12) = 8.50, p = 0.01", and "F (1, 12) = 6.64, p = 0.02".

The paper's own description of the test family is quoted in the falsification section. Two further printed statistics, "F (1, 12) = 0.13, p = 0.73" and "F (12, 60) = 0.9535" (no p printed), were handled as described below.

## Deterministic Forensic Verification

Each check recomputes the two-sided p value from the printed F statistic and its two printed degrees of freedom, using the F distribution. The recomputed value is then compared with the printed p at the printed precision. For inequality statements such as "p < 0.01," the recomputed value is compared with the stated bound. Printed values are the F statistic, the degrees of freedom, and the p value. Derived values are exact p values from the F-distribution survival function, rounded to four decimal places in the table (six decimal places for the p < 0.01 rows).

| Check | Printed F (df1, df2) | Printed p | Derived p | Consistent at printed precision |
|---|---|---|---|---|
| 1 | 3.409 (3, 24) | 0.03 | 0.0337 | yes |
| 2 | 0.4180 (3, 24) | 0.74 | 0.7417 | yes |
| 3 | 2.039 (6, 36) | 0.09 | 0.0856 | yes |
| 4 | 2.539 (3, 36) | 0.07 | 0.0718 | yes |
| 5 | 1.054 (12, 60) | 0.41 | 0.4140 | yes |
| 6 | 0.8458 (12, 60) | 0.60 | 0.6042 | yes |
| 7 | 24.16 (1, 12) | below 0.01 | 0.000357 | yes |
| 8 | 0.285 (1, 12) | 0.60 | 0.6032 | yes |
| 9 | 8.50 (1, 12) | 0.01 | 0.0129 | yes |
| 10 | 6.64 (1, 12) | 0.02 | 0.0242 | yes |
| 11 | 22.86 (1, 12) | below 0.01 | 0.000448 | yes |

All eleven recomputed values agree with the printed p value at two decimal places, and none changes the significance decision at alpha 0.05. The eleven checks are the substantive checks behind the REPRODUCED_CLEAN verdict.

Discrepancy not counted: the printed statistic "F (1, 12) = 0.13, p = 0.73" recomputes to a p of 0.7247 at F = 0.13 (the tool flagged this as a minor drift). The printed F is rounded to two decimals, so the true F lies between 0.125 and 0.135. Over that interval the recomputed p runs from about 0.7197 to 0.7298, which includes the printed p of 0.73 at its two-decimal precision. The mismatch is therefore within the rounding of the printed F and is not counted as a finding. It is left out of the checks list.

The precheck screened 20 candidate statistics in total and flagged one, discussed above. "F (12, 60) = 0.9535" has no printed p value and was not used as a check. No check used a value read from a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No defect mechanism is asserted. The diagram shows the recomputation path from the printed F statistic and degrees of freedom to the printed p value.

Sensitivity: a two-decimal printed p has a half-unit of 0.005, so under the rule that a row flags only when the derived and printed values differ by more than 2 times the half-unit, a row would flag only when the difference exceeds 0.01. The largest difference among the eleven checks is 0.0044 (check 3, 2.039 with p = 0.09, derived 0.0856). No check exceeds the 0.01 threshold. The inequality rows (checks 7 and 11) are satisfied by their derived values. The discrepancy of 0.0053 for F = 0.13 is also below that threshold.

## Falsification Checks & Alternative Explanations

The methods text states: "Data were analyzed under coded genotypes (A, B, C, etc.) within sex, as one-way or two-way ANOVA as appropriate versus sex- and age-matched WT controls." The recomputation assumes these printed F tests are two-sided F-tail tests on the printed degrees of freedom. That assumption matches every audited row at printed precision.

A multiplicity correction or a model adjustment applied to the printed values would change the recomputed p. The paper does not state a correction for these EEG F tests. The Benjamini-Hochberg correction described in the paper applies to the differential-expression and enrichment analyses, not to the sleep and spike-wave F statistics. The printed p values agree with the uncorrected F tails, so no evidence of a correction on these rows was found.

Exclusions are a second alternative. The methods state that "No subjects were considered mathematical outliers or excluded based on mathematical determination," and that data were excluded for mice that could not be tested or met inclusion criteria. The audit could not verify the animal counts behind each F test, because the audited sentences do not state them. A different denominator would change the degrees of freedom and therefore the recomputed p. The paper does not state the total N for these tests, so the checks here are limited to internal consistency of each printed df pair with its printed p.

## Limitations & Scope of Verdict

The verdict covers eleven recomputed F statistics from the sleep and spike-wave EEG text, plus one discrepancy that was not counted. It does not cover the transcriptomic analyses, the PET and autoradiography statistics, the cholesterol and open-field comparisons, or the figures. The precheck found one supplementary file in the cache, and the Crossref record lists three supplementary items. None of the supplementary files was examined. The paper does not print a total sample size for the EEG analyses, so the sample size behind each F test could not be checked against the printed degrees of freedom beyond internal consistency. The REPRODUCED_CLEAN verdict is limited to the printed statistics that were recomputed, and it does not assert that the study design, its measurements, or its conclusions are correct.
