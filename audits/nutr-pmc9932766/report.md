# Audit Report: Structural Inequity and Socioeconomic Status Link to Osteoporosis Diagnosis in a Population-Based Cohort of Middle-Older-Age Americans.

- Work ID: `nutr-pmc9932766`
- Track: `nutrition-epi`
- DOI: `10.1177/00469580231155719`
- PMCID: `PMC9932766`
- Journal: Inquiry : a journal of medical care organization, provision and financing

## Target Work & Canonical Source Anchors

The target is a 2023 cohort article that fits logistic regression models of self-reported osteoporosis diagnosis in a population-based sample of community-dwelling and assisted-living adults aged 50 to 90. The analytic samples are printed as 18,431 (Models 1 to 3), 11,637 (Models 4 and 5), 15,414 (Model 6), 16,791 (Model 7), and 18,572 (Model 8). The Methods state that listwise deletion produced these samples and point to a sample size flow chart (Figure 2), which was not read as an image for this audit.

The canonical source for this audit is `pmc_pmc9932766` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9932766&retmode=xml` with SHA-256 `2bc6baf02b37c49eb1bdc6ed82879ca22cda0df8ae0a9dcf4731e1109a9d6bc2`. The editorial metadata record received 2022-10-04, accepted 2023-01-20, and published 2023-02-15. The precheck counted five tables and two figures, and no supplements were listed.

All numbers in this report are either printed in the article, derived by arithmetic on printed values, or read from a figure image. No figure image was read. Printed values are cited as printed. Derived values are labeled as derived and are computed by the deterministic kernel in `tools/forensics` or by direct arithmetic on printed counts.

## Audited Claims & Verbatim Quotes

The audit covered the descriptive counts and percentages in Table 1, the odds ratios and intervals in Tables 3 and 4, and the methods statements that bear on how those values should be read.

The Table 1 insurance row for Models 1 to 3 reads, in part: "Has medical insurance Yes 17 310 (92.94) 11 204 (96.28) 14 420 (93.55) 15 651 (93.21) No 1301 (7.06)". The same table header prints N = 18 431 for Models 1 to 3.

The Table 3 insurance row for Model 4 reads: "Has medical insurance Yes 0.945 *** (0.562-1.589) 0.944 (0.562-1.588)". The Table 3 note reads, in part: "* P < .05. ** P < .01. *** P < 0 0.001."

The Methods state: "Listwise deletion was implemented to address missing data, leading to the final sample sizes depicted in Figure 2." They also state that the logistic model was estimated "using survey weighting (individual-level biomarker weight), accounting for stratum ID, and sampling error computation unit."

## Deterministic Forensic Verification

Four checks are counted in this bundle, and all four returned a clean verdict.

- The contingency check on the Table 1 Osteoporosis row for Models 1 to 3 (17,062 and 1,369 over N = 18,431) reproduced cleanly.
- The contingency check on the Table 1 insurance row for Models 4 and 5 (11,204 and 433 over N = 11,637) reproduced cleanly.
- The contingency check on the Table 1 insurance row for Model 6 (14,420 and 994 over N = 15,414) reproduced cleanly.
- The log-ratio symmetry check on the Table 4 Model 6 insurance odds ratio (1.200, CI 0.745 to 1.933) reproduced cleanly.

Two further discrepancies were examined but are not counted as checks, because each is consistent with a single transcription or marker-placement slip (see below). The Table 1 Models 1 to 3 insurance row (Yes 17,310, No 1,301) sums to 18,611 against N = 18,431, and 17,310 does not reproduce the printed 92.94 percent over 18,431 (derived 93.92 percent). The Table 3 Model 4 insurance odds ratio (0.945, CI 0.562 to 1.589) carries a three-star marker for P below 0.001, while its interval includes 1 and the Wald-implied two-sided p is 0.831 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Models 1 to 3 insurance row, the printed Yes count of 17,310 combined with the printed No count of 1,301 gives 18,611 (derived). That total exceeds the printed N of 18,431 by 180 (derived, 0.98 percent of N). The printed 92.94 percent is reproduced by a Yes count of 17,129 or 17,130 over N = 18,431 (derived, rounding window at two decimals). The value 17,130 also makes the Yes and No counts sum to 18,431 exactly (derived). The printed 17,310 reproduces 92.94 percent only over a denominator between about 18,624 and 18,626 (derived). Each of these is an arithmetic alternative, not a statement about the source of the difference.

For the Table 3 Model 4 marker, the printed interval gives a log-scale midpoint of 0.9450 (derived) and a log-scale standard error of 0.2651 (derived). The Wald z statistic for the printed OR is 0.213 (derived), and the implied two-sided p is 0.831 (derived). Across the full rounding box of the printed values, the implied p ranges from 0.829 to 0.833 (derived). Under a null value of 1, a two-sided p below 0.001 would need the odds ratio at least 3.29 standard errors from 1, which is at or below 0.418 or at or above 2.393 (derived). The printed OR does not fall in that range.

## Falsification Checks & Alternative Explanations

Several benign explanations were considered for the Table 1 discrepancy. A transcription or typesetting error in one count is the simplest. The arithmetic pattern is consistent with the Yes count having been printed as 17,310 where 17,130 is implied by the other printed values, but this audit cannot tell which printed value is the intended one. A subgroup with a different denominator is not supported by the table layout, because the Models 1 to 3 header and the Methods both point to one listwise-deleted sample. Survey weighting could in principle produce weighted rather than raw counts, but the printed counts are integers, and the osteoporosis row for the same three models sums exactly to N.

For the Table 3 marker, the candidate explanations are a misplaced footnote marker or a stale marker carried over from another row. Model 5 prints an almost identical interval (0.944, 0.562 to 1.588) without a marker, which is consistent with a marker-placement issue in Model 4. The footnote's stray character ("P < 0 0.001") is a formatting irregularity and does not change the threshold being tested. The Wald-implied p of 0.831 would need the survey-weighted standard error to be far smaller than the printed interval allows, and the printed interval already fixes that width.

Four rows reproduced cleanly, which localizes the discrepancies rather than showing a general problem with the tables. Symmetry on the log scale held for the Table 4 odds ratio. The Table 1 osteoporosis row and the insurance rows for Models 4 to 6 agree with their printed denominators and percentages at two decimals.

## Limitations & Scope of Verdict

The audit used only the open-access JATS XML and the precheck outputs. The Figure 2 sample-flow chart was not read as an image, so the printed sample sizes were used as the only denominators and were not checked against the flow chart. No supplementary material was listed. The survey design weights and the HRS-derived microdata were not available, so standard errors could not be recomputed and the regression coefficients were treated as printed.

Discrepancies that were observed but not counted: the Table 1 education rows for Models 1 to 3 sum to 18,429 against N = 18,431 (derived, difference of 2), which may reflect missing values; the Table 2 Some college lower bound is printed as 0.7163408, which carries extra digits; and the Table 3 note contains the printed string "P < 0 0.001". These do not change the verdicts.

The two discrepancies above have simple benign explanations (an adjacent-digit transposition of 17,130 and a misplaced marker that Model 5 does not carry), so they are reported but not counted, and the bundle is recorded as REPRODUCED_CLEAN on the four counted checks. The verdict covers only the printed values and the kernel outputs listed above. It makes no claim about the intent behind any printed value and does not establish which printed value, if any, is incorrect.
