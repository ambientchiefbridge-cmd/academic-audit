# Audit Report: Dihydroartemisinin-piperaquine plus sulfadoxine-pyrimethamine versus either drug alone for intermittent preventive treatment of malaria in pregnancy: A double-blind, randomized, controlled phase 3 trial from Uganda.

- Work ID: `clin-pmc12445490`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004582`
- PMCID: `PMC12445490`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12445490` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12445490&retmode=xml` (SHA-256: `e4a7f41044300df21eefaf1abf1abb31557c0f0fcea3aa58b4414ef1f9dbe59b`)
- `ctgov_nct04336189` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04336189` (SHA-256: `4dd5149e6d8b94f21bc6b74a1d2cbc6e23dd6167515cb1cbb4f071b01fb0fc79`)

The study is a double-blind, randomized, three-arm phase 3 trial of monthly intermittent preventive treatment in pregnancy. Arms are sulfadoxine-pyrimethamine (SP, n = 918 randomized), dihydroartemisinin-piperaquine (DP, n = 920) and DP plus SP (DP+SP, n = 919), for 2,757 women in total. The primary outcome is a composite adverse birth outcome. The paper reports four printed tables (Table 1 baseline characteristics, Table 2 secondary efficacy outcomes, Table 3 the same outcomes by gravidity, Table 4 safety). The registry record NCT04336189 was retrieved and recorded in the snapshot; it was not used for any recomputed number. No figure image was read or used for any value in this report.

## Audited Claims & Verbatim Quotes

Verified source locators were produced with `desk.py quote` for each table block that a sealed check uses. Two Table 1 categorical blocks are the source of checks chk-1 and chk-2, and two further blocks (education and bednet ownership) were run without being sealed, with arm sizes printed in the table header (918, 920, 919). Table 3 subgroup denominators (for example, primigravidae 1004 and multigravidae 3346 for the SP arm of the microscopic or sub-microscopic parasitemia row) are the source of chk-5, against the overall denominator 4350 printed in Table 2.

The methods text used as the falsification locator reads, in part: "Statistical analyses were conducted using Stata (version 18). All analyses used a modified intention-to-treat approach and included all participants with evaluable outcomes." The methods also state that dichotomous outcomes were analyzed with log-binomial regression, and that outcomes with repeated measures (parasite prevalence and anemia during pregnancy) were analyzed with generalized estimating equations using a log-binomial model and robust standard errors.

## Deterministic Forensic Verification

Five rows were run as kernel checks and three were sealed as substantive. All three sealed checks reproduce at the printed precision.

- chk-1, contingency, Table 1 gravidity (2 x 3). Column sums are 918, 920 and 919 and match the printed arm sizes. All six printed percentages reproduce to one decimal from their counts and arm sizes. Values are printed.
- chk-2, contingency, Table 1 gestational age categories (2 x 3). Column sums match the arm sizes. All six printed percentages reproduce to one decimal. Values are printed.
- Table 1 highest level of education (4 x 3), run and not sealed. Column sums are 918, 920 and 919 and match the arm sizes. Eleven of twelve printed percentages reproduce to one decimal. The SP cell 263 (28.7%) gives 263/918 = 28.6492%, which rounds to 28.6%; the kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY for the block on this cell. The printed value lies 0.001 point outside the rounding interval and is consistent with rounding to two decimals (28.65) before one.
- Table 1 bednet ownership (3 x 3), run and not sealed. Column sums match the arm sizes. Eight of nine printed percentages reproduce to one decimal. The DP cell 40 (4.4%) gives 40/920 = 4.3478%, which rounds to 4.3%; the kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY for the block on this cell. The printed value lies 0.002 point outside the rounding interval and is consistent with rounding to two decimals (4.35) before one.
- Both blocks fall under the rule that a percentage missing its rounding bound by less than 0.2 point is recorded in the report and not sealed as a check; their count sums are described here and are not counted toward the verdict.
- chk-5, supplement_conservation (denominator_conservation), Table 3 subgroup sizes against the Table 2 overall denominator for the SP arm of the microscopic or sub-microscopic parasitemia row. Primigravidae 1004 plus multigravidae 3346 equals 4350. Values are printed.

Sibling conservation sweep. Before counting any conservation check, the same test was run on every row of Tables 2 and 3 that prints a primigravidae and multigravidae denominator. There are 13 outcome rows across three arms, so 39 cells were tested for both count and denominator conservation (primigravidae count plus multigravidae count equals the Table 2 count; the corresponding denominators are equal as well). All 39 cells reconcile exactly. No sibling failure was found in the Table 2 and Table 3 split.

Sibling sweep on Table 1. The same count-sum test was run on all five categorical blocks of Table 1. Four blocks sum to the printed arm sizes (gravidity, gestational age, education and bednet ownership). The household wealth index block does not: its counts sum to 908 (SP), 909 (DP) and 911 (DP+SP), against arm sizes of 918, 920 and 919 (differences of 10, 11 and 8). The printed wealth percentages reproduce exactly when the denominators are 908, 909 and 911. Because the mismatch disappears under that alternative denominator and the paper does not state a missing-data exclusion for wealth, the block is reported here and was not used as a check.

Scope of the Table 1 percentage sweep. Beyond the four count-sum blocks and the wealth block, the single-row detection percentages were recomputed. Microscopy detection reproduces in all three arms (36.2%, 37.7%, 40.0%). Microscopy or qPCR detection reproduces in the DP arm (69.2%) and the DP+SP arm (71.5%). The SP arm value is discussed below. Table 2 and Table 3 percentages were not recomputed one by one; the conservation sweep above covers their denominators and counts.

Derived and printed values. Printed values are those in the tables and text. Derived values are the percentages, sums and crude two-by-two quantities recomputed from counts. No value was read from a figure image.

Crude two-by-two checks, not counted. The primary composite outcome from the text was recomputed from its printed counts as a crude comparison. DP vs SP gives 261/846 versus 222/842, a derived risk ratio of 1.170 with Wald 95% CI 1.006 to 1.361 and p = 0.042, against printed RR 1.17 (1.01 to 1.36), p = 0.04. DP+SP vs SP gives 255/850 versus 222/842, a derived RR of 1.138 with CI 0.977 to 1.325 and p = 0.097, against printed RR 1.14 (0.98 to 1.33), p = 0.10. Both reproduce at the printed precision. These are not counted as sealed checks because the paper's stated method is log-binomial regression, and the crude Wald values are a different scheme from that model, so they are reported as consistent rather than as a verified recomputation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain tested by the sealed checks: printed counts in each Table 1 block are summed and compared with the printed arm sizes, each printed percentage is recomputed from its count and arm size, and Table 3 subgroup denominators are added back to the Table 2 overall denominators.

Rounding sensitivity. For a percentage printed to one decimal, the half-unit is 0.05 percentage points. The kernel's contingency check flags any printed percentage that lies outside the interval of values that round to it, which is why the education and bednet blocks return CONTINGENCY_MARGIN_IMPOSSIBILITY. The largest distance outside a rounding interval among the cells in this report is 0.007 points (the 70.1% detection cell); the largest raw difference between derived and printed values is 0.052 points (the bednet 4.4% cell). For the wealth block, the printed percentages reproduce exactly with denominators 908, 909 and 911, which would change the count-sum result but not the percentages. The sealed checks do not depend on the wealth block.

## Falsification Checks & Alternative Explanations

Rows run and sealed. Three substantive contingency and conservation checks were sealed. Within Table 1, five categorical blocks and two single-row detection lines were run, and four blocks were run through the kernel (two sealed); within Tables 2 and 3, 39 count and denominator cells were run.

Rows that miss or sit near a threshold, all listed here and none sealed:

- Table 1 household wealth index block: counts sum to 908, 909 and 911 against arm sizes of 918, 920 and 919. Percentages reproduce with the smaller denominators. See the sibling sweep above.
- Table 1 bednet ownership, DP column, untreated net 40 (4.4%): 40/920 = 4.3478%, which rounds to 4.3%. The printed value misses the rounding interval by 0.002 percentage points. This is below the 0.2-point threshold, so the bednet block was not sealed.
- Table 1 highest level of education, SP column, secondary school 263 (28.7%): 263/918 = 28.6492%, which rounds to 28.6%. The printed value misses by 0.001 percentage points, so the education block was not sealed.
- Table 1 detection by microscopy or qPCR, SP column, 643 (70.1%): 643/918 = 70.0436%, which rounds to 70.0%. The printed value misses by 0.007 percentage points; this single-row line was not run as a kernel check.

Alternative explanations for the Table 2 effect estimates. The printed relative risks for the repeated-measure outcomes do not reproduce from crude counts with a Wald interval, and the paper says these were analyzed with generalized estimating equations and robust standard errors. Examples: any anemia DP vs SP prints RR 0.85 (0.77 to 0.94), while the crude Wald value is 0.85 (0.79 to 0.91); severe anemia DP vs SP prints RR 0.28 (0.10 to 0.77), while the crude value is 0.31 (0.15 to 0.65). These differences are consistent with the stated estimator. The estimates were not recomputed under the GEE model because the model inputs (visit-level data) are not printed.

Multiple comparisons. The paper states that p-values were not adjusted for multiple comparisons. No check here depends on a p-value, so no correction scheme was tested.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed quantities tested: Table 1 categorical count and percentage blocks (two sealed: gravidity and gestational age), and the Table 3 to Table 2 denominator conservation (one sealed, with a 39-cell sweep). It does not cover the log-binomial or GEE estimates in Tables 2 to 4, the continuous baseline summaries, the safety table, the primary analysis set definition, or any claim that depends on individual-participant data. The data deposit at the URL in the paper's data availability statement was not accessed. The wealth-block count mismatch is listed as a discrepancy and not as a finding. The verdict does not state any view about how the discrepancies arose.
