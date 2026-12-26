# Audit Report: Using a smartwatch and smartphone to assess early Parkinson's disease in the WATCH-PD study.

- Work ID: `ml-pmc10108794`
- Track: `ml-compbio`
- DOI: `10.1038/s41531-023-00497-x`
- PMCID: `PMC10108794`
- Journal: NPJ Parkinson's disease

## Target Work & Canonical Source Anchors

- `pmc_pmc10108794` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10108794&retmode=xml` (SHA-256: `ffce2761db3e8660702c1be1a5730d02476d096eae1c0c4bcf12227befb31020`)
- `ctgov_nct03681015` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03681015` (SHA-256: `9e3e3969f7799d807c844a55c8d5f79cb5eb0d894796aaf2712be1a2159f2f6c`)

The article reports the baseline analysis of WATCH-PD, a 12-month multicenter observational study of digital measures in early, untreated Parkinson's disease. The baseline cohort has 82 participants with Parkinson's disease and 50 age-matched controls, enrolled at 17 Parkinson Study Group research sites between June 2019 and December 2020. Measures came from research-grade wearable sensors, an Apple Watch, and an iPhone running a Parkinson's application. The article reports smartphone and smartwatch results from the first clinic visit and the at-home monitoring period that followed. The study registration is NCT03681015, and its record is the second anchor above. The PMC full-text XML is the canonical source for every quotation in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the count-and-percentage cells of Table 1 for the three cohorts. Each quotation below is verbatim from the source XML.

- Header: "PD cohort ( n = 82) Control cohort ( n = 50) p value PPMI de novo cohort ( n = 423)".
- Sex and race: "Male, n (%) 46 (56) 18 (36) 0.03 277 (65) Race, n (%) 0.81 White 78 (95) 48 (96) 391 (92)".
- Race, ethnicity and education: "Asian 3 (4) 1 (2) 8 (2) Not specified 1 (1) 1 (2) 18 (4) Hispanic or Latino, n (%) 3 (4) 1 (2) 0.99 9 (2) Education >12 Years, n (%) 78 (95) 48 (96) 0.99 347 (82)".
- Disease stage: "Stage 1 19 (23) 0 (0) 185 (44) Stage 2 62 (76) 0 (0) 236 (56) Stage 3-5 1 (1) 0 (0) 2 (0.5)".
- Table note: "One control cohort participant is missing the Hoehn & Yahr and MDS-UPDRS scores".

## Deterministic Forensic Verification

Eight contingency checks were sealed, covering 27 printed percentages. Each percentage was recomputed as the printed count over the cohort size in the table header. All 27 reproduce at the printed precision.

- Sex, ethnicity and education, PD: 46/82 = 56.1, 3/82 = 3.7 and 78/82 = 95.1 percent (derived), printed 56, 4 and 95.
- Sex, ethnicity and education, controls: 18/50 = 36.0, 1/50 = 2.0 and 48/50 = 96.0 percent (derived), printed 36, 2 and 96.
- Sex, ethnicity and education, PPMI: 277/423 = 65.5, 9/423 = 2.1 and 347/423 = 82.0 percent (derived), printed 65, 2 and 82. The first value is 65.48 before rounding.
- Race: the counts sum to 82, 50 and 423 (derived), and the 12 percentages reproduce.
- Hoehn and Yahr stage: the counts sum to 82 for PD and 423 for PPMI (derived), and the 6 percentages reproduce. PPMI stage 3 to 5 is 2/423 = 0.47 percent (derived), printed 0.5.

The control stage row prints 49 (100) under a header of 50. The table note says that one control participant is missing this score, so the denominator is 49 and the row is explained.

The group means for finger tapping, fine motor function and symbol matching were not tested. They are printed to one decimal with 45 or more participants. At that size almost any printed value is possible, so a whole-number test would show nothing. The p-values and correlations could not be recalculated, because the test statistic, the degrees of freedom or the sample size is not printed. Those items are listed in the inventory as inconclusive or untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks depend on two printed inputs, the count and the cohort size. Moving a single person changes a percentage by 1.2 points for PD, 2.0 points for controls and 0.24 points for PPMI (derived). A one-person error would therefore usually show in the two smaller cohorts, but could pass unnoticed in the PPMI column. The race and stage totals close that gap for their own rows, because they must sum to the cohort size.

For the tremor correlation (r = 0.43, p = 0.003), the sample size is not printed. If the PD tremor sample of 44 applies, the recalculated p-value runs from 0.0032 to 0.0040 across the rounding range of r (derived), so the printed 0.003 is at the edge of what the rounding permits. This item is not sealed because the sample size is an assumption.

## Falsification Checks & Alternative Explanations

- Alternative denominators. The percentages use the header sizes. The only row that needs another denominator is the control stage row, and the table note gives the reason.
- Missing data. The race block has a "Not specified" row, so people without a recorded race are already counted in the total.
- Table 1 sex p-value. An uncorrected 2x2 chi-square on the printed counts gives chi2 = 5.02 and p = 0.025 (derived), which rounds to the printed 0.03. The test is not named, so this is treated as consistent and not as a kernel check.
- Table 1 age p-value. Welch and Student t-tests on the printed means and SDs give p values of about 0.078 and 0.051 (derived). Neither clearly reproduces 0.07, and the test is not named. The value is not counted as a discrepancy and is listed as inconclusive.
- Correlation sample sizes. The Trails A and visuospatial correlations would have p-values of 0.072 and 0.106 at n = 82 (derived), versus the printed 0.14 and 0.16. The printed p-values imply a sample of about 55 to 60. Missing cognitive data would explain this, but the sample sizes are not printed, so the explanation is not confirmed.

## Limitations & Scope of Verdict

- Scope. The audit covers the main text, Table 1, and the Results sentences quoted above. Figures 1 to 5 were not read, and the Supplemental Tables and Figures were not retrieved. Speech, gait and tremor results are therefore audited only where they appear in the text.
- Test identification. The Methods name a Wilcoxon rank-sum test for gait features and a linear regression for the gait cross-device comparison. Other tests (for the speech, tremor and cognitive comparisons) are not named, and most of their p-values are printed without test statistics or sample sizes. Those p-values were not recalculated.
- Inclusion criterion. The Methods limit PD participants to Hoehn and Yahr stage two or less, while Table 1 lists one PD participant at stage 3 to 5. This is a conflict between a stated criterion and a table row. It is a textual and tabular discrepancy, not a numerical recalculation, and it is reported for review rather than sealed as a kernel finding.
- Verdict. REPRODUCED_CLEAN applies only to the 27 Table 1 percentages and the race and stage totals. It does not confirm the study's main comparisons, the device accuracy or the clinical conclusions.
