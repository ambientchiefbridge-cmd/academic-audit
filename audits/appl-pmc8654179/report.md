# Audit Report: Mothers of children with major congenital anomalies have increased health care utilization over a 20-year post-birth time horizon.

- Work ID: `appl-pmc8654179`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0260962`
- PMCID: `PMC8654179`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8654179` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8654179&retmode=xml` (SHA-256: `46ecb553921852fcdbe80998a126ff4b61a31eaaf876576faa3058038c4ef37e`)

The study is a population-based matched cohort study of Danish mothers. The exposed cohort is 23,927 mothers of a singleton infant with a major congenital anomaly (MCA) born 1997 to 2017. The comparison cohort is 239,076 mothers matched up to 10:1 on maternal age, parity and infant birth year, with replacement. The paper reports period prevalence and rate ratios of health care use. The title describes a 20-year post-birth horizon, and the outcome categories run to child age 18.

The only table in the canonical JATS full text is Table 1 (`pone.0260962.t001`), which gives counts and percentages for maternal, pregnancy and infant characteristics in both cohorts. Nine figures are present in the JATS, but their values are not in the text layer and were not used in any check. The JATS table has no footnote block.

Derived from the text: 23,927 divided by 1,273,917 eligible mothers is 1.88 percent, which matches the printed 1.9 percent. 239,076 divided by 23,927 is 9.99, which is consistent with the stated maximum of 10 comparison mothers per exposed mother.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 subgroup counts and percentages, and the Methods statement of the comparison-cohort size. The Methods sentence reads: "A second cohort of 239,076 women was randomly matched for comparison purposes." The Table 1 header row reads "Mothers 239076 23927", and the first age row reads "Age at index delivery ≤25 years 33868 (14.2) 3378 (14.1)". The Methods sentence that governs exclusions reads: "Mothers with missing values for matching variables were also excluded."

Results-text percentages were recomputed against Table 1 and all reproduce at one decimal place. Spontaneous abortions were 16.8 percent of exposed mothers (4,026 of 23,927 gives 16.83) and 15.2 percent of comparison mothers (36,258 of 239,076 gives 15.17). Low birth weight was 15.4 percent (3,674 of 23,927 gives 15.36) and 3.7 percent (8,757 of 239,076 gives 3.66). First-year mortality without hospitalization was 0.5 percent in the exposed cohort (31 of 6,395 gives 0.48) and 0.01 percent in the comparison cohort (23 of 185,765 gives 0.012).

The Results also state that exposed mothers had about 50,000 more outpatient visits and about 12,500 more inpatient stays over six years. Dividing these by 23,927 gives 2.09 and 0.52 per exposed mother. These are consistent with the text's stated magnitudes, but the underlying utilization counts are not in the text layer.

## Deterministic Forensic Verification

Each categorical block of Table 1 was run as a denominator-conservation check. The printed subgroup counts were summed and compared with the printed cohort total, with `declared_missing_or_excluded` set to 0, and each printed percentage was recomputed as count divided by that total. A percentage reproduces when the exact value lies within 0.05 of the printed value at one decimal place.

Twenty-eight cohort-level sums were run. Thirteen categorical blocks were summed for both cohorts (26 sums), and two MCA-only blocks were summed once each (2 sums). The results were as follows.

- Twelve sums reconcile exactly to the printed total, and every printed percentage in those blocks reproduces. These are sealed as `REPRODUCED_CLEAN` checks chk-1 to chk-12: age (both cohorts), parity (both cohorts), first-year hospitalizations (both cohorts), birth year (both cohorts), modified Charlson index (both cohorts), single or multiple pregnancies (MCA), and single or multiple organ involvement (MCA).
- Sixteen sums do not reconcile. In each, the printed subgroup counts sum to less than the printed cohort total, and the table prints no missing-data category. These were examined and are not sealed or counted. The gaps fit the pattern of unreported missing covariate values, discussed in the falsification section, and the printed text cannot separate that benign reading from an error.

The two first-year death sub-partitions (31 + 67 + 61 = 159 in the MCA cohort; 23 + 29 + 9 = 61 in the comparison cohort) also reconcile exactly. They share totals with the printed infant-death row and with the organ-type split, so they were reported here and not sealed as separate checks, to avoid counting one total twice.

No rate-ratio, confidence-interval or p-value check was run. The Table 1 counts do not contain the person-time or period-prevalence denominators needed to recompute the adjusted risk ratios and rate ratios, and confidence-interval containment is not substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 1 counts to the sealed checks. Each subgroup sum is compared with its printed total, and each printed percentage is compared with the exact value. No single printed count was identified whose change would account for a gap while also reproducing the printed percentages, so no alternative count is asserted for any of the sixteen unreconciled blocks. Each gap equals the printed cohort total minus the printed subgroup sum.

Benign alternative denominators were rerun for each unreconciled block. The alternative denominator is the sum of the printed subgroups. Under that denominator, at least one printed percentage in each of the sixteen blocks fails the 0.05 bound, so the printed percentages use the full cohort total as denominator. That is the usual layout of a descriptive table that keeps every mother in the denominator and leaves the unknown-value row out: the printed percentages in those blocks sum to less than 100 (for example 91.9 and 90.5 for smoking). The Maternal BMI block, which the table restricts to 2004 to 2017, also sums to 96.8 percent, which shows the same layout elsewhere in the table.

Sensitivity to rounding was computed directly for every printed cell. Cells in the twelve clean blocks that sit at least 0.04 points from their printed value, meaning within 0.01 point of the 0.05 bound, are listed in the falsification section. In the unreconciled blocks, comparison income quartile 2 is 59,634 of 239,076, which gives 24.94 percent against a printed 25.0. The distance is 0.06 points. That is above the half-unit bound but inside the 0.2 point tolerance, and against the block's subgroup sum (238,818) the value is 24.97 percent, which rounds to 25.0. It is recorded here as a non-finding and was not sealed.

## Falsification Checks & Alternative Explanations

The sixteen unreconciled blocks are listed below with the subgroup sum, printed total, gap, the sum of printed percentages, and the number of printed percentages that fail under the sum-of-subgroups alternative denominator. They are recorded as inconclusive and not counted.

| Block | Subgroup sum | Printed total | Gap | Printed % sum | Alt. denominator failures |
|---|---|---|---|---|---|
| Marital status, comparison cohort | 233,443 | 239,076 | 5,633 | 97.7 | 2 |
| Marital status, MCA cohort | 23,897 | 23,927 | 30 | 99.9 | 1 |
| Income quartile, comparison cohort | 238,818 | 239,076 | 258 | 99.9 | 1 |
| Income quartile, MCA cohort | 23,895 | 23,927 | 32 | 99.8 | 2 |
| Highest attained education, comparison cohort | 229,991 | 239,076 | 9,085 | 96.3 | 3 |
| Highest attained education, MCA cohort | 22,995 | 23,927 | 932 | 96.1 | 3 |
| Employment status, comparison cohort | 237,139 | 239,076 | 1,937 | 99.2 | 2 |
| Employment status, MCA cohort | 23,678 | 23,927 | 249 | 99.0 | 2 |
| Maternal smoking, comparison cohort | 219,877 | 239,076 | 19,199 | 91.9 | 2 |
| Maternal smoking, MCA cohort | 21,645 | 23,927 | 2,282 | 90.5 | 2 |
| Infant sex, comparison cohort | 238,106 | 239,076 | 970 | 99.6 | 2 |
| Infant sex, MCA cohort | 22,808 | 23,927 | 1,119 | 95.3 | 2 |
| Birthweight, comparison cohort | 238,402 | 239,076 | 674 | 99.7 | 2 |
| Birthweight, MCA cohort | 23,804 | 23,927 | 123 | 99.5 | 2 |
| Gestational age, comparison cohort | 237,867 | 239,076 | 1,209 | 99.4 | 3 |
| Gestational age, MCA cohort | 23,786 | 23,927 | 141 | 99.4 | 2 |

Four of the sixteen blocks (marital status, income quartile, education and smoking) are covariates of the adjusted model, which the paper states includes all listed covariates. How missing covariate values were handled therefore bears on the adjusted estimates. The adjusted estimates were not recomputed. The Methods disclose exclusion only for women with fewer than two years of prior data and for missing values on the matching variables (age, parity and birth year), and the age, parity and birth-year blocks all reconcile exactly, which is what that exclusion predicts. None of the sixteen unreconciled blocks uses a matching variable, so the gaps are not covered by a disclosed exclusion; they are consistent with mothers whose covariate value is unrecorded in the registers and who stay in the cohort. The gaps are largest for smoking (8.0 and 9.5 percent of each cohort) and education (3.8 and 3.9 percent), and small for income and marital status in the MCA cohort (30 and 32 mothers). That pattern varies by variable, as unrecorded register values do, and is not the pattern of a single transcription error. A printed count of mothers with unknown values would be needed to call any gap a defect, and neither the main text nor the table gives one. For these reasons the sixteen blocks do not meet the bar for a deterministic finding. How the adjusted models handled the missing covariate values is a reporting question that this audit cannot answer from the text.

Near-threshold cells in the twelve clean blocks, with the distance from the printed value, are:

- Age, MCA, 36+: exact 19.948 percent, printed 19.9, distance 0.048 points (half-unit bound 0.05).
- Parity, MCA, >=3: exact 18.657 percent, printed 18.7, distance 0.043 points (half-unit bound 0.05).
- Organ involvement, MCA, single: exact 89.246 percent, printed 89.2, distance 0.046 points (half-unit bound 0.05).
- Organ involvement, MCA, multiple: exact 10.754 percent, printed 10.8, distance 0.046 points (half-unit bound 0.05).
- First-year hospitalizations, MCA, >=4: exact 20.241 percent, printed 20.2, distance 0.041 points (half-unit bound 0.05).
- Birth year, comparison, 1997-2003: exact 32.954 percent, printed 33.0, distance 0.046 points (half-unit bound 0.05).
- Birth year, comparison, 2011-2017: exact 33.752 percent, printed 33.8, distance 0.048 points (half-unit bound 0.05).
- Birth year, MCA, 1997-2003: exact 32.950 percent, printed 33.0, distance 0.050 points (half-unit bound 0.05).
- Birth year, MCA, 2011-2017: exact 33.757 percent, printed 33.8, distance 0.043 points (half-unit bound 0.05).
- Charlson, MCA, 1: exact 5.542 percent, printed 5.5, distance 0.042 points (half-unit bound 0.05).

None of these reaches the bound. They are recorded because they sit close to it.

Alternative explanations were considered. A different total for any block would have to reproduce both the printed counts and printed percentages, and no such total was found. The supplementary files, which may contain the missing-data handling, were not retrieved. The peer-review text in the canonical JATS asks how many matched comparison women had missing values or were excluded, which is the same question these gaps raise. The Table 1 counts alone do not answer it, and this report does not assert an answer.

Other discrepancies seen: the text's statement that the characteristics of the two cohorts were "the same" is a comparison judgment that was not tested.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on the twelve Table 1 blocks that reconcile exactly to the printed cohort totals with every printed percentage reproducing. Sixteen further blocks fall short of the printed totals with no missing-data row; they are recorded as inconclusive because unreported missing covariate data is a benign explanation the printed text cannot exclude, and they are not counted in either direction. The verdict does not address the adjusted risk ratios, rate ratios, confidence intervals, or length-of-stay model. Those depend on person-time and period-prevalence counts that appear only in figures (Figs 2 to 9), and figure values were not read or used.

The twelve clean checks verify internal arithmetic in Table 1. They do not verify the utilization results. The supplementary files were listed as present in the canonical source but were not retrieved, so no check depends on them. The precheck found no retraction, expression of concern or public correction.

Every number in this report was computed from printed Table 1 counts or printed text. Printed values are labelled as printed, and values computed from them are labelled as derived. No value was read off a figure image.
