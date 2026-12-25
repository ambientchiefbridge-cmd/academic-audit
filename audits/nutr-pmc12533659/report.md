# Audit Report: Association of Left Atrial Function With Mitral Regurgitation: The Atherosclerosis Risk in Communities Study.

- Work ID: `nutr-pmc12533659`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.124.040175`
- PMCID: `PMC12533659`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12533659, fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12533659&retmode=xml` (SHA-256 `59b7212ee3e5720ec910c410d1b6ab7a974d815faec730a0039797510dfc5ee2`). The study is an analysis of the Atherosclerosis Risk in Communities (ARIC) cohort. The cross-sectional sample at Visit 5 (2011 to 2013) has n = 4689, of whom 1927 had prevalent mitral regurgitation (MR). The prospective sample runs from Visit 5 to Visit 7 (2018 to 2019) with n = 1480, of whom 409 developed incident MR.

Precheck reported eight tables, four figures, and no retraction, editorial notice or external scrutiny flags. The precheck nhst scanner found no reportable p-values in its pattern set, so the tables were opened before the audit went further. They hold printed counts and percentages, so the paper was audited rather than released. The supplement (Tables S1 to S8) is not in the cached JATS source.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 1 and 2, and the abstract's sample figures. The Table 2 incidence row reads, verbatim from the source: "MR at Visit 7 (n=1480) No MR (%) 2762 (58.9) 1071 (72.4) Stage A (%) 1748 (37.3) 348 (23.5) Stage B (%) 167 (3.56) 42 (2.83) Stage C and D (%) 12 (0.26) 18 (1.22) Mitral valve surgery (%) 0 1 (0.07)."

The abstract gives n = 4689, 41.1% with prevalent MR, 60.2% female and 19.9% Black for the cross-sectional sample, and n = 1480 and 409 incident cases for the prospective sample. Recomputed from the printed tables: 1927/4689 = 41.10%, 2821/4689 = 60.16% (women from Table 1 and Table 4), 934/4689 = 19.92% (Black participants from Table 1), 812/1480 = 54.86% (women from Table 7, reported in the text as 54.9%), and 348 + 42 + 18 + 1 = 409. All of these agree with the abstract at the printed precision.

The Table 1 header reads "No MR (n=2762) MR (n=1927)", and the Table 1 percentages are printed against those column totals.

## Deterministic Forensic Verification

The routine ran 15 contingency checks covering 45 printed percentage cells. Five checks reproduce cleanly (chk-1, chk-2, chk-4, chk-5 and chk-6). Ten checks fail (chk-3 and chk-7 through chk-15), and each failing row is sealed as a separate FINDING_CONFIRMED check.

Passing checks: the prevalent distribution in Table 2 (chk-1, four rows, total 4689); the incident distribution in Table 2 without the Stage B row (chk-2, four rows); the sex partition of Table 1 (chk-4, two rows with column totals 2762 and 1927); the race partition of Table 1 (chk-5, two rows); and five non-exclusive Table 1 rows that reproduce on the printed column n (chk-6, ten cells: under high school, antihypertensive use, coronary heart disease, stroke and diabetes).

Failing checks. Each cell below is the printed count divided by the printed column n, rounded to the printed decimals:

- Table 2 incident, Stage B (chk-3): 42/1480 = 2.838%, printed 2.83. The gap is 0.0078 points against a half-unit tolerance of 0.005. Tier 3.
- Table 1, high school graduate, no-MR column (chk-7): 1144/2762 = 41.42%, printed 41.5. Gap 0.081. Tier 3.
- Table 1, some college, no-MR column (chk-8): 1276/2762 = 46.20%, printed 46.3. Gap 0.102. Tier 2.
- Table 1, current smoker (chk-9): 5.79% and 5.86% against printed 5.9 and 6.0. Gap 0.136. Tier 2.
- Table 1, former smoker (chk-10): 48.44% and 42.55% against printed 49.2 and 43.5. Gap 0.95. Tier 2.
- Table 1, never smoker (chk-11): 36.64% and 42.29% against printed 37.2 and 43.3. Gap 1.01. Tier 2.
- Table 1, current drinker (chk-12): 51.30% and 47.90% against printed 52.9 and 49.7. Gap 1.80. Tier 2.
- Table 1, former drinker (chk-13): 26.47% and 26.57% against printed 27.3 and 27.6. Gap 1.03. Tier 2.
- Table 1, never drinker (chk-14): 19.19% and 21.90% against printed 19.8 and 22.7. Gap 0.80. Tier 2.
- Table 1, hypertension (chk-15): 70.02% and 73.27% against printed 70.7 and 73.8. Gap 0.68. Tier 2.

Count-sum observations for the same Table 1 blocks, computed from the printed rows: education rows sum to 2754 (no MR) and 1926 (MR), against printed totals of 2762 and 1927. Smoking rows sum to 2510 and 1748. Drinking rows sum to 2678 and 1857. The paper prints no missing-data count for any of these blocks. Hypertension has no printed row sum.

Hand checks that are not counted. Each odds ratio in Tables 3 to 8 was checked by hand against its printed confidence interval. The printed p-values fall inside the range implied by rounding the interval endpoints in every case, so none is flagged. These rows print no standard error or t statistic, so the kernel's regression_consistency mode tests only interval containment and the rows are not counted as substantive. The mean age in Table 1 (74.6 and 76.0, with n = 2762 and 1927) gives a weighted mean of 75.18 and a pooled SD of 5.02, which agree with the printed 75.2 and 5.0. The LA reservoir strain means in Table 1 and Table 4 both give a weighted mean of 32.98.

Rows run and sealed: 45 percentage cells in 15 checks. Every printed categorical row of Tables 1 and 2 was run. The printed surgery count of 0 in the prevalent column has no percentage and was not bound.

Unsealed discrepancies, with reasons. (1) The prospective exclusions are stated as 3472 in total, made up of 2508 (missing data) and 1986 (MR at Visit 5). The parts sum to 4494, which exceeds 3472 by 1022. The paper does not state an overlap, so the arithmetic cannot be tested. (2) The Results text says the Table 6 association is "1.14 times higher odds of incident MR in Models 1 to 3". Table 6 Model 1 prints 1.15, and Models 2 and 3 print 1.14. The sentence is a range claim, so no single quantity is compared and it is not sealed. (3) Table 8 prints 346 incident cases among 1207 at risk. Neither number is explained in the text, and the 346 does not match the 409 incident cases in Table 2, so the relation cannot be tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Stage B cell, the printed count of 42 over the printed incidence denominator of 1480 gives 2.838%. Printed 2.83 requires an exact value in [2.825, 2.835). The exact value lies 0.0028 points above that interval, so the cell fails the half-unit rounding tolerance. The count-implied percentages are 41/1480 = 2.770% and 43/1480 = 2.905%, so no integer count over 1480 prints 2.83. The printed value would be reproduced by a denominator between 1482 and 1486, and the paper states no such denominator. Because the sibling rows of the same column reproduce on 1480, a different denominator for this row alone is not supported by the paper.

For the Table 1 cells, the printed percentages reproduce only on denominators the paper does not print: education on 2754 and 1926, drinking on 2678 and 1857, and hypertension on 2736 and 1913 (for the printed 70.7 and 73.8). These differences are 0.08 to 1.80 percentage points. They are consistent with covariate data missing from the analysis, but the paper does not say so, so the sensitivity analysis cannot adopt that explanation. The sealed checks use the printed column n as the denominator.

## Falsification Checks & Alternative Explanations

The checks were rerun under the benign alternatives that the paper does not rule out. For Table 2 incident, the alternative denominators are listed above and none is stated. For Table 1, the alternative is undisclosed missing covariate data, which would lower each block's denominator. The Methods report missing data only for the analytic exclusions (263 participants missing LA reservoir strain or MR diagnosis at Visit 5). They do not report missing covariate counts for education, smoking, drinking or hypertension. A reviewer who obtains the authors' missing-data counts could clear these checks, and the verdict would then change.

The rounding tolerance is the kernel's half-unit tolerance on the printed decimals. Stage B exceeds it by 0.0028 points, so it is not a rounding artefact. The failing Table 1 cells miss by 0.08 to 1.80 points, far above the 0.05 tolerance at one decimal, so they are not rounding artefacts either.

Alternative explanations for the sex difference and the interaction terms in the text are not testable here, because the interaction P values are printed without counts. The odds ratios are not recomputed from counts for the same reason.

## Limitations & Scope of Verdict

This verdict covers the printed tables and text of the cached JATS source. The supplement (Tables S1 to S8) is not in the source, so the supplementary sensitivity analyses and the cross-sectional MR jet-ratio estimate of 0.27 units are not audited. No individual-level data were available, and no standard error or t statistic is printed for any odds ratio, so the regression estimates were not recomputed. The verdict is FINDING_CONFIRMED on the basis of the ten failing contingency cells. None of these cells appears in the abstract, the Results text or the Conclusions. The failing Stage B cell is a single-cell rounding discrepancy of 0.0078 points. The Table 1 cells are sealed against the printed column n, and whether they reflect undisclosed missing data is a question the paper leaves open. The three unsealed text discrepancies listed above are reported for a reviewer and are not part of the verdict.
