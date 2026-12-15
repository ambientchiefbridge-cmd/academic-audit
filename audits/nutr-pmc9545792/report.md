# Audit Report: Neighborhood poverty is associated with failure to be waitlisted and death during liver transplantation evaluation.

- Work ID: `nutr-pmc9545792`
- Track: `nutrition-epi`
- DOI: `10.1002/lt.26473`
- PMCID: `PMC9545792`
- Journal: Liver transplantation : official publication of the American Association for the Study of Liver Diseases and the International Liver Transplantation Society

## Target Work & Canonical Source Anchors

- `pmc_pmc9545792` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9545792&retmode=xml` (SHA-256: `c2fdff123c7973c01b34befc1bf45c2fee222e8ec4c303d11737cf5295eb8e17`)

The target is a single-center retrospective cohort (Mohamed et al., Liver Transplantation 2022) of 3454 adults referred for liver transplantation evaluation at one Indiana academic center between December 2011 and March 2018. The canonical source is the JATS XML of PMC9545792, cached locally at the anchor above. Every quotation and table value in this bundle was taken from that XML through `desk.py quote`. The cache holds five tables and three figures. No value in this report was read from a figure image. The supplementary Table S1 was not in the cache and is outside this audit.

The audit relies on the cohort denominators printed in Table 1. The table note states that the column N gives the total number referred and the row N gives the number with complete data. The printed row N values used here are 3447 (sex), 3260 (race), 3356 (diagnosis), and 3131 (insurance type), against 3454 referred.

## Audited Claims & Verbatim Quotes

Table 1 reports p values for four bivariate comparisons of referred patients by waitlisting status: sex (p = 0.14), rural versus urban residence (p = 0.34), race (p = 0.02), and insurance type (p < 0.001). The methods section states: "Categorical variables were described with number and percentage and compared with chi-square test." Each comparison was recomputed from the Table 1 cell counts. The denominators of the four splits were also reconciled against the referred total.

The Results text also reports a poverty hazard ratio of 1.49 (95% CI 1.09 to 2.05) for death during evaluation and an odds ratio of 0.56 (95% CI 0.38 to 0.82) for waitlisting. These estimates come from individual-level models, and the individual-level data are not public, so they were not recomputed. Only their internal consistency on the log scale was examined, and that examination is not counted as a check.

## Deterministic Forensic Verification

Seven checks were run and are recorded in `proof.json`.

Checks chk-1 to chk-4 are contingency tests. Each uses Pearson chi-square without continuity correction on the Table 1 waitlisting counts.
- Sex: chi-square 2.209 on 1 degree of freedom, p = 0.137. The printed value is 0.14.
- Rural versus urban: chi-square 0.927 on 1 degree of freedom, p = 0.336. The printed value is 0.34.
- Race (3 by 2 table): chi-square 7.798 on 2 degrees of freedom, p = 0.020. The printed value is 0.02.
- Insurance type (3 by 2 table): chi-square 37.25 on 2 degrees of freedom, p = 8.2 x 10^-9. The printed value is below 0.001.

Checks chk-5 to chk-7 reconcile denominators.
- Race: 3007 + 190 + 63 = 3260, and 3260 + 194 declared missing = 3454.
- Sex: 2112 + 1335 = 3447, and 3447 + 7 declared missing = 3454.
- Diagnosis: 1017 + 739 + 702 + 133 + 230 + 60 + 475 = 3356, and 3356 + 98 declared missing = 3454.

The one-decimal percentages printed for these splits reproduce from the counts. Examples are 3007/3260 = 92.2 percent, 2112/3447 = 61.3 percent, and 1017/3356 = 30.3 percent. The printed p values and printed N values are labeled as printed. The chi-square statistics, recomputed p values, and denominator sums are derived.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chain runs from the Table 1 counts to the recomputed p values. The printed p values match the uncorrected Pearson test. With Yates continuity correction the sex comparison would give p = 0.148 and the rural comparison p = 0.367, which would print as 0.15 and 0.37. The printed 0.14 and 0.34 therefore depend on the uncorrected test.

Rounding bounds were applied to each printed p value. A printed 0.14 admits true values from 0.135 to below 0.145, and the recomputed 0.137 lies inside. A printed 0.34 admits values from 0.335 to below 0.345. The recomputed 0.336 lies inside, close to the lower edge. A printed 0.02 admits values from 0.015 to below 0.025, and the recomputed 0.020 lies inside. The insurance value of 8.2 x 10^-9 is consistent with the printed bound below 0.001 for any rounding of the printed value.

No counterfactual value was needed to reproduce a printed figure, because each printed p value was reproduced within its rounding bound.

## Falsification Checks & Alternative Explanations

The denominators reconcile exactly to 3454 for each split, which argues against a denominator-based explanation for the printed p values. A second explanation is a different test, such as Fisher exact or a Yates-corrected chi-square. The Yates values do not match the printed sex and rural p values, so the uncorrected test is the better match. A third explanation is a covariate-adjusted model. The methods section describes these comparisons as chi-square tests, so the printed p values are not presented as model-based.

The following discrepancies were seen but not counted as findings, under the single-cell and transcription rules. They are listed so the reader can classify them.

1. Table 2 insurance counts for waitlisting: Medicare is printed as 288 and Medicaid as 258. Table 1 gives Medicare 258 and Medicaid 288. The printed Medicaid percentage of 22.6 matches 288 of 1277 (22.55). The printed Medicare percentage of 22.5, repeated in the Results text, matches neither count: 258 of 921 is 28.0 percent and 288 of 921 is 31.3 percent.
2. Results text: 447 deaths among 1954 patients who started evaluation is printed as 22.3 percent. The count gives 22.9 percent, and 22.3 percent corresponds to 436 deaths.
3. Table 2 rural waitlisting: 99 of 417 is 23.7 percent, printed as 23.4. The gap is 0.3 points, which is larger than the 0.2-point tolerance. It is a single printed cell and is not counted under the single-cell rule. A reviewer could reclassify it.
4. Table 2 education quartile Q1 financial approval is printed as "24.6", while 615 of 836 is 73.6 percent.
5. Table 1 Medicaid quartile rows Q2 to Q4 show middle values of 631, 638, and 608. These match the financial-approval counts in Table 2 for the same rows, not the waitlisting counts. The Table 2 waitlisting counts for those rows are 222, 222, and 160, and they sum with Q1 to 856, the same waitlisted total as the other neighborhood rows. This looks like column misalignment in Table 1 and was not counted.
6. Abstract and Table 4 disagree on the upper confidence bound of the poverty hazard ratio: 2.09 in the abstract, 2.05 in Table 4 and the Results. The printed hazard ratio of 1.49 with 2.05 is consistent on the log scale, while 2.09 would give a midpoint near 1.51.
7. Table 4 contains transcription problems: "1.08 (1.06-1.010)", "057 (0.30-1.10)" for a value that appears to be 0.57, and "1.20 (0.62-2.3)". The rural lower bound is 0.50 in Table 4 and 0.51 in the text. Both are consistent with the printed 0.71 under rounding bounds.
8. The Discussion states that 5.9 percent of referrals were Black. Table 1 gives 190 of 3260, or 5.83 percent. The gap is within tolerance.

## Limitations & Scope of Verdict

The verdict covers four Table 1 contingency p values and three denominator reconciliations. It does not recompute the logistic, competing-risk, or Cox estimates in Tables 3 and 4, because individual-level data are not available. Table S1 was not in the cache. The figures were not used for any value. The audit is limited to one center, and the cohort's waitlisting and mortality conclusions are not tested beyond the printed arithmetic. The verdict is REPRODUCED_CLEAN for the checks listed. The discrepancies above are reported and were not counted as findings.


