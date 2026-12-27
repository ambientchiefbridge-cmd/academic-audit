# Audit Report: Incidence of Tetraplegia After Cervical Laminectomy Versus Laminoplasty: A Propensity Score Matched Analysis Using US Collaborative Network Database in TriNetX.

- Work ID: `nutr-pmc13452888`
- Track: `nutrition-epi`
- DOI: `10.1177/21925682261477356`
- PMCID: `PMC13452888`
- Journal: Global spine journal

## Target Work & Canonical Source Anchors

The audited article is a retrospective cohort study in the Global Spine Journal (DOI 10.1177/21925682261477356, PMCID PMC13452888) comparing tetraplegia after cervical laminectomy with and without fusion against cervical laminoplasty, using the TriNetX US Collaborative Network. The canonical source is the JATS full text of PMC13452888 (anchor `pmc_pmc13452888`). The cached text contains seven printed tables: Table 1 (pre-matching cohorts, 14,198 laminectomy and 3,975 laminoplasty patients), Table 2 (post-matching cohorts, 3,958 each), Table 3 (upper cervical C1-C4 tetraplegia at five time points), Table 4 (upper cervical incomplete tetraplegia), Table 5 (lower cervical C5-C7 tetraplegia), Table 6 (lower cervical incomplete tetraplegia) and Table 7 (12-month mortality). Supplementary code-list tables and Figure 1 were not retrieved.

## Audited Claims & Verbatim Quotes

Thirteen claims were sealed as failing kernel checks. Five concern P-values printed under z-scores: Table 3 at 6 and 12 months (z = 3.694 and 3.815, both printed "<0.0001"), Table 4 at 48 hours and 7 days (z = 1.583 and 2.254, printed 0.1130 and 0.0240) and Table 6 at 12 months (z = 2.058, printed 0.039). Three concern Table 3 hazard ratio intervals: "1.8 (1.3 - 3.2)", "1.9 (1.4 - 3.1)" and "2.0 (1.4 - 2.4)". Five concern exclusion arithmetic: the 12-month columns of Table 4 (laminectomy and laminoplasty) and three columns of Table 6 (laminoplasty at 6 months, laminectomy and laminoplasty at 12 months). The quotes are the printed table rows and captions, and the Results sentence "There were a total of 3,958 patients in both cohorts after PSM." supplies the cohort total.

## Deterministic Forensic Verification

Rows run: every z-score in Tables 3 to 7, every ratio interval in Tables 3 to 7, every risk against its count, every Table 2 percentage, and every exclusion sum. Rows sealed: thirteen. Five z-tests (C01, C09 to C12) are sealed as MINOR_NHST_DRIFT. Recomputed two-tailed P-values are 0.00022, 0.00014, 0.1134, 0.0242 and 0.0396. Three hazard ratios (C13 to C15) are sealed as RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY: the log midpoints of their limits are 2.04, 2.08 and 1.83 against printed 1.8, 1.9 and 2.0. Five flow checks (C04 to C08) are sealed as CLAIM_CONSISTENCY_MISMATCH: each takes the analysed and excluded counts printed in one column and compares their sum with the post-matching total of 3,958. Two log-rank chi-square checks were not sealed because the printed table gives no degrees of freedom and no quote binds them; the kernel reports a missing df1 and cannot run them.

Columns that sum correctly are reported as consistent. Table 3 (all five time points), Table 4 for 6 months, Table 5 for all time points and Table 6 for 6 months (laminectomy) and the 12-month laminectomy row of Table 3 all sum to 3,958 after exclusions. The t-statistics reproduce their P-values under a normal approximation, except the Table 4 6-month cell (t = 2.331, recomputed 0.0198, printed 0.019), which is unsealed because no degrees of freedom are printed. All Table 2 percentages reproduce on 3,958.

Three risks do not match their counts: 43 of 3,941 is 0.0109 (printed 0.010, Table 4), 50 of 3,936 is 0.0127 (printed 0.012, Table 6) and 48 of 3,940 is 0.0122 (printed 0.013, Table 6). They are unsealed because the contingency check takes percentages and these cells print proportions.

Table 1 percentages mostly fail on the printed cohort sizes but reproduce on 14,045 and 3,965, the sums of the male and female counts. Two laminectomy cells fit neither denominator: 3,523 printed as 25.4% and 13,257 printed as 94.9% (25.1% and 94.4% on 14,045). They are unsealed because the paper does not print the denominator it used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Methods do not name one or two tails, but the printed rows settle it: z = 1.388 carries P 0.165 and z = 2.456 carries P 0.014, which are two-tailed values. The z-score of 3.694 gives a two-tailed P of 0.00022 and a one-tailed P of 0.00011; both exceed the printed bound of 0.0001. The 12-month z-score of 3.815 gives a two-tailed P of 0.00014, above the bound. Its one-tailed P of 0.00007 would be below it, but the same row uses two-tailed values. The three remaining z cells miss by less than 0.001 and look like truncation rather than rounding.

For the hazard ratios, each interval still excludes 1, so the significance decision does not change. The odds ratio intervals printed for the same time points are centred on their estimates.

The flow checks depend on which column is taken as the cohort total. The post-matching total of 3,958 is printed in Table 2 and the Results, and the Table 3 and Table 4 6-month columns each reproduce it. The 12-month column of Table 4 and the Table 6 columns for laminoplasty at 6 months and for laminectomy and laminoplasty at 12 months miss it by one or two patients. Taking the Table 5 analysed counts as the reference, the same exclusions give 3,958 in each case, which points to the Table 6 and Table 4 figures rather than to the cohort size.

The unsealed items and the printed discrepancies are recorded in the examination inventory. The principal ones are a risk-difference CI upper limit of 0.05 in Table 4 at 48 hours, an upper limit of 0.09 in Table 6 at 12 months, a positive risk difference in Table 6 at 48 hours beside a negative z-score, a stray slash in a Table 4 count, and Table 4 incomplete-event counts that differ from the Table 3 totals although no complete tetraplegia is recorded.

## Falsification Checks & Alternative Explanations

Test choice. The Methods state that statistical significance was set at P < 0.05 and do not name the test for the risk difference. The printed z-scores are those of a normal-approximation test on the difference in proportions. The Methods also state propensity matching, 1:1 with a caliper of 0.25 SD, with no further model for these tests, so the model-adjustment field records that no further covariate adjustment is named.

Exclusions. The Table 3 header states that 39 laminectomy and 21 laminoplasty patients were excluded for each analysis, which sums to 3,958 in both cohorts. The Table 4 and Table 6 headers state different exclusion counts for different windows; the Table 4 6-month columns and the Table 6 6-month laminectomy column are consistent, while the Table 4 12-month columns, the Table 6 6-month laminoplasty column and both Table 6 12-month columns are not. The paper gives no reason for a one- or two-patient change between windows, so the flow checks record a mismatch rather than an explanation.

Subgroup counts. The Results state that no complete C1-C4 tetraplegia was recorded. If that holds, the incomplete-event counts in Table 4 should equal the total-event counts in Table 3 for each window, but they do not (for example 87 total and 77 incomplete at 12 months for laminectomy). This may reflect the different analysis populations, but the paper does not reconcile them, so it is reported as inconclusive and not sealed.

Mortality. The 12-month mortality risk difference is printed as 0.011, while the counts 108 of 3,952 and 62 of 3,947 give 0.0116. The gap is a rounding question that no kernel mode covers, so it is reported and not sealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on thirteen sealed kernel checks. These are small numerical discrepancies in the printed tables. None of them changes the direction or the significance decision of the main comparison, so each is recorded with headline_finding_impact does_not_affect_headline. The audit does not test whether the propensity matching balances confounders beyond the printed standardised differences, whether ICD-coded tetraplegia is valid, or whether the observational design supports a causal reading. The supplementary code lists and Figure 1 were not retrieved, so claims that depend on them are untested.
