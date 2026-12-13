# Audit Report: Identifying Faculty and Peer Interaction Patterns of First-Year Biology Doctoral Students: A Latent Class Analysis

- Work ID: `educ-pmc8727059`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-05-0089`
- PMCID: `PMC8727059`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc8727059` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8727059&retmode=xml` (SHA-256: `a0e063dc48a958f8494643505ff6130d910a37b61e61ca49cd87566683b0a6ac`)

The target is a 2019 article in CBE Life Sciences Education by Jeong, Blaney and Feldon. It reports a latent class analysis (LCA) of eight binary faculty and peer interaction items, using a survey of first-year laboratory biology doctoral students in the United States. The printed sample is 336 students at 53 institutions. The paper reports four LCA classes, multinomial logistic regressions of class membership on demographic groups (Table 4), and multivariate or logistic regressions of eight outcomes on class membership (Table 6). The JATS record contains six tables and two figures. No supplement is attached to the record.

This audit used the printed tables and the running text only. The two figure images were not read, and no value in this report was taken from a figure. The bundle has no raw survey data, so every recomputation below starts from printed numbers.

## Audited Claims & Verbatim Quotes

The checks rely on the following printed extracts from the JATS source, each returned by `desk.py quote`.

- Table 3, race/ethnicity block: "URM student status White ( n = 195) 92 (47%) 87 (45%) 14 (7%) 2 (1%) Asian ( n = 67) 17 (25%) 25 (37%) 7 (11%)".
- Table 3, gender block: "Gender Female ( n = 193) 82 (43%) 81 (42%) 16 (8%) 14 (7%) Male ( n = 127) 53 (42%) 51 (40%) 11 (9%) 12".
- Table 4, international versus domestic row: "International vs. domestic 0.607 (0.509) 0.233 1.835 1.388 (0.660) 0.035* 4.006".
- Table 6, class 1 versus 3 rows: "Class 1 vs. 3 1.284 (0.534) 0.016*" (sense of belonging), "Class 1 vs. 3 -1.600 (2.326) 0.492 1.879 (0.765) 0.014*" (research productivity), and "Class 1 vs. 3 0.423 (0.154) 0.006** 0.477 (0.141) 0.001**" (institutional commitment).
- Text, model selection: "The values for the AIC, BIC, and aBIC were all the smallest with a four-class solution".
- Text, class sizes: class 1 is described as "42.2% (n = 137)" and class 4 as "(n = 27; 8.3%)".

The audited claims are that the printed class-by-demographic counts sum to their printed margins, that the printed Wald statistics (B divided by SE) reproduce the printed p-values, and that the printed fit statistics follow from the printed log-likelihoods and parameter counts.

## Deterministic Forensic Verification

Six checks were run and all six returned REPRODUCED_CLEAN.

- chk-1 (contingency, Table 3 race block): the cell counts sum to the printed row totals 195, 67 and 58, and to the printed column totals 135, 132, 27 and 26, for a subject total of 320.
- chk-2 (contingency, Table 3 gender block): the cell counts sum to the printed row totals 193 and 127, and to the same column totals, for a subject total of 320.
- chk-3 (nhst, z): Table 4, international versus domestic, class 3 versus class 1. From B = 1.388 and SE = 0.660, z = 2.103 and the two-sided p is 0.0355, which rounds to the printed 0.035.
- chk-4 (nhst, z): Table 6, class 1 versus 3, sense of belonging. From B = 1.284 and SE = 0.534, z = 2.404 and p = 0.0162, which rounds to the printed 0.016.
- chk-5 (nhst, z): Table 6, class 1 versus 3, research productivity. From B = 1.879 and SE = 0.765, z = 2.456 and p = 0.0140, which rounds to the printed 0.014.
- chk-6 (nhst, z): Table 6, class 1 versus 3, institutional commitment. From B = 0.477 and SE = 0.141, z = 3.383 and p = 0.0007, which rounds to the printed 0.001.

Values derived outside the check kernel, and therefore not counted as checks, are listed here. First, the LCA fit statistics in Table 2 were recomputed from the printed log-likelihood (LL) and free-parameter count (fp) using AIC = -2LL + 2fp, BIC = -2LL + fp ln N, and aBIC = -2LL + fp ln((N+2)/24). With N = 325, the value of N implied by the printed BIC values and by the text class sizes, all six rows reproduce the printed AIC, BIC and aBIC to within 0.01. Second, the odds ratios in Table 4 equal exp(B) to within the printed rounding. Third, the printed percentages in Table 3 were recomputed from the counts with the subject denominators in that table. Twenty-four of the 28 printed percentages match the nearest integer. The four that do not match are female class 1 (computed 42.49, printed 43), domestic class 4 (3.49, printed 4), Asian class 3 (10.45, printed 11), and URM class 2 (34.48, printed 35). Each misses its rounding bound by less than 0.06 percentage point, so none is counted.

Fourth, the class-size-weighted means of the Table 5 class means, using the Table 3 class sizes 135, 132, 27 and 26, reproduce the Table 1 means. Academic development gives 2.784 against the printed 2.78, and institutional commitment gives 2.652 against the printed 2.65. Degree completion gives 2.943 against the printed 2.95. Rounding the input means to two decimals gives a range of 2.938 to 2.948, which overlaps the printed rounding interval for 2.95, so this is consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarises the verification path: printed counts are summed to their margins, printed coefficients and standard errors are converted to z statistics and two-sided p-values, and the printed p-values are compared at their printed precision. No counterfactual value was needed for a counted check, because every counted check reproduced.

For the sensitivity question of which class size the text intends, two denominators are in play. The text gives class 1 as n = 137 of 325 (42.15 percent), while Table 3 gives 135 of 320 (42.19 percent). Both round to the printed 42 percent. The 325 denominator is the one implied by the LCA fit statistics, so the text and Table 2 agree with each other, and Table 3 uses a smaller subject set. This sensitivity does not change any printed percentage in the class 1 row.

The Table 1 correlation matrix is the one place where a value fails a feasibility test. The precheck reported a minimum eigenvalue of about -0.37 for the rounded 19-by-19 matrix, and the 3-by-3 submatrix for URM, SB and RS has a determinant of -0.108 from the printed values. Its largest possible value inside the rounding box is -0.088. No counterfactual value was computed for this item, since it is not counted (see the next section).

## Falsification Checks & Alternative Explanations

The Table 1 correlation matrix is not positive semi-definite. The 3-by-3 submatrix for URM (r = 0.02 with SB, r = 0.56 with RS) and SB with RS (r = -0.88) cannot come from one set of observations. This impossibility holds only if every pairwise correlation in Table 1 shares one case set. The paper reports FIML for missing data, but it does not state the n used for each Table 1 correlation. The research skills variable is scored from submitted work products, so its available n may differ from the others. Pairwise computation on different case sets is a plausible alternative explanation. URM is also entered as a nominal code (1 = URM, 2 = Asian, 3 = white), which a Pearson correlation does not treat as ordered. Because the paper does not disclose the case set behind these correlations, this is recorded as a discrepancy and left out of the checks.

The class sizes in the text (137, 134, 27 and 27, summing to 325) differ from the Table 3 headers (135, 132, 27 and 26, summing to 320). The five-case difference is consistent with an unreported exclusion of students whose demographic items were missing, but the paper does not say so. Because the mismatch disappears under that exclusion, it is not counted.

The Table 6 p-value for class 1 versus 2 on academic development is printed as 0.017. The Wald z recomputed from B = 0.108 and SE = 0.046 gives p = 0.019. Both values are below 0.05, so the significance decision is unchanged and the difference is not counted.

Table 2 reports the four-versus-three class VLMR and LMR tests as "<0.05", while the text states p < 0.001. Both statements are compatible, and the text does not contradict the table, so it is not counted.

Table 1 codes research productivity as "0 = yes, 1 = no" in its footnote, while the Methods state "no = 0, yes = 1". The Table 5 class means (0.38, 0.25, 0.08, 0.21) and their size-weighted average of 0.29 are consistent with yes = 1, so the footnote appears to carry the wrong label. This is a labelling discrepancy only and is not counted.

## Limitations & Scope of Verdict

The verdict covers six checks on printed values: two contingency margin checks and four Wald z-tests. It does not cover the LCA itself, which was not re-estimated in Mplus, and it does not cover the multinomial or multivariate models, which rest on data not in the bundle. The fit statistics were checked only by recomputation from printed log-likelihoods and parameter counts. The z-tests use printed coefficients and standard errors rounded to three decimals, so the recomputed p-values carry that rounding. The paper's complex-survey (TYPE = COMPLEX) standard errors may differ from a plain normal approximation, and the reported p-values are compared at their printed precision only. No supplement was available, and the two figure images were not used. The verdict is REPRODUCED_CLEAN for the six counted checks and makes no finding about the Table 1 correlation matrix or the other discrepancies listed above.
