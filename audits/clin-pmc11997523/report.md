# Audit Report: Design and Baseline Evaluation of Social Media Vaping Prevention Trial: Randomized Controlled Trial Study.

- Work ID: `clin-pmc11997523`
- Track: `clinical-trials`
- DOI: `10.2196/72002`
- PMCID: `PMC11997523`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc11997523` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11997523&retmode=xml` (SHA-256: `efdf0efb3ab4f3160a357e059cf5cb27dc29abfc4cf1db9cf1b42d1c6ec416ca`)
- `ctgov_nct04867668` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04867668` (SHA-256: `d4a5351c749eb9417173841106366f7dcd263b955418d04f4cf7203fa8cbb589`)

The target is the baseline report of a social media randomized trial registered as NCT04867668. The JATS metadata gives a publication date of 2025-03-31. The paper states that it "reports solely on the baseline evaluation," and the final baseline sample is 8347 participants: 5026 current or former vapers in the vaper cohort and 3321 nonvapers in the nonvaper cohort. Each cohort is split across four arms (control, low, middle, high). The printed vaper-cohort arm counts are 1253, 1306, 1250 and 1217; the nonvaper-cohort counts are 857, 794, 865 and 805. The JATS full text contains four tables and no figures. The precheck reported two supplement files; they were not opened for this audit.

## Audited Claims & Verbatim Quotes

The Methods state the baseline analysis plan: "compare the 4 study arms by cross-tabulating the arm with categorical baseline variables and conducting Pearson chi-square tests; and for continuous variables, by obtaining arm-specific means and carrying out one-way ANOVA." This sentence is the stated basis for the Table 3 p values checked here.

The Table 3 race/ethnicity row prints "Non-Hispanic White 3728 (44.7) 603 (48.1) 627 (48) 573 (45.8) 557 (45.8)" with a printed p of .35 for vapers and .60 for nonvapers. The Table 3 income row prints "Do not meet basic expenses 1692 (20.3) 302 (24.1) 317 (24.3) 279 (22.3) 287 (23.6)" with printed p values of .80 and .18.

For Table 4, the Results state that "Table 4 provides a bivariate analysis of differences in outcome variables and scales by previous exposure to branded antitobacco advertising." The Methods do not name the test used for Table 4. Printed rows used in this audit include "Vape intention for next year 3125 (62.2) 2001 (61) 1124 (64.4) .02", "Current use hookah 794 (46.8) 533 (44.3) 261 (52.7) .002 74 (56.1) 46 (50) 28 (70) .033", "Ever smoked 3278 (65.2) 2223 (67.7) 1055 (60.5) <.001 179 (5.4) 121 (6) 58 (4.4) .047", and "Current use of oral nicotine 578 (64.3) 326 (61.2) 252 (68.9) .02 63 (80.8) 24 (66.7) 39 (92.9) .003".

Two text claims were compared with the tables and are listed under discrepancies below: "20.1% were Hispanic" and "79.3% reported meeting basic needs or better". The Results also state that "More than 88% of participants mentioned often seeing advertisements or promotions," with 88.6% printed.

## Deterministic Forensic Verification

Values were read from the JATS table cells and recomputed in Python. No figure images were used; every value below is either printed in a table or derived from printed counts.

1. Count arithmetic. For all seven categorical blocks of Table 3, the category counts sum exactly to each printed column total (8347 total; 1253, 1306, 1250, 1217 for vaper arms; 857, 794, 865, 805 for nonvaper arms). Table 4 subgroup counts also sum to their group totals (for example 3282 + 1744 = 5026 and 2011 + 1310 = 3321).
2. Percentage recomputation. Of the 260 printed n (%) cells in Table 3, every cell reproduces its percentage to the printed decimal. Of the 132 n (%) cells in Table 2, 131 reproduce against the cohort totals 5026 and 3321; one does not (discrepancy D1). All 159 n (%) cells in Table 4 reproduce against the group totals and, for the "current use" rows, against the ever-user subgroup totals (for example 74 of 132 = 56.1%).
3. Pearson chi-square p values. Using an uncorrected Pearson statistic, the printed p values were recomputed. Results for the ten sealed checks, with computed value first and printed value second, are:
   - Race/ethnicity, vapers arms (5 by 4): 0.3485 versus .35.
   - Race/ethnicity, nonvaper arms (5 by 4): 0.6028 versus .60.
   - Income, nonvaper arms (4 by 4): 0.1781 versus .18.
   - Education, vaper arms (6 by 4): 0.0704 versus .07.
   - Vape intention, vapers (2 by 2 with the 3282 and 1744 denominators): 0.0154 versus .02.
   - Current hookah use, nonvapers (2 by 2 on the 92 and 40 ever-users): 0.0334 versus .033.
   - Ever smoked, nonvapers (2 by 2 on 2011 and 1310): 0.0474 versus .047.
   - Message agreement 2, vapers (2 by 2 on 3282 and 1744): 0.00004 versus <.001.
   - Current oral nicotine, nonvapers (2 by 2 on the 36 and 42 ever-users): 0.0034 versus .003.
4. Race/ethnicity total percentages. The total-column percentages 44.66, 20.83, 16.10, 9.73 and 8.67 (derived from 3728, 1739, 1344, 812 and 724 out of 8347) round to the printed 44.7, 20.8, 16.1, 9.7 and 8.7.

Beyond the ten sealed checks, the remaining 28 two-group categorical comparisons in Table 4 that print a p value were also recomputed with the same uncorrected Pearson statistic, and all reproduce at the printed precision. The two ordinal rows "Anti-industry" and "Nonvaping identity" were recomputed as chi-square across all printed categories including the Missing row. The vaper nonvaping-identity value is 0.0429, which rounds to the printed .04; without the Missing row it is 0.0452, which would round to .05, so the printed value corresponds to the version that keeps the Missing row. The other three ordinal p values are below .001, as printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is direct: printed counts give group proportions, the uncorrected Pearson statistic gives the p value, and the printed p matches at its printed precision. Under the derived rounding interval implied by two decimals, a printed .02 covers 0.015 to 0.025. The computed vape-intention value of 0.0154 lies 0.0004 above the lower limit, so it is inside but close to the boundary. A printed .047 covers 0.0465 to 0.0475; the computed 0.04744 lies 0.00006 below the upper limit.

Sensitivity to the test choice is material for two Table 4 comparisons. With a Yates continuity correction, the nonvaper ever-smoked p becomes 0.0569 (printed .047) and the nonvaper current-hookah p becomes 0.0528 (printed .033), so both would fall above .05. Fisher's exact test gives 0.0494 and 0.0374, which keep the printed significance decisions. Because the Methods name only Pearson chi-square tests and do not name the Table 4 test, the printed decisions for these two comparisons depend on an unstated choice.

Printed percentages carry zero or one decimal, so their rounding half-widths are 0.5 or 0.05 points. Every recomputed percentage in this audit lies within its half-width. For the Table 2 hookah cell, a percentage of 12.2 on n = 3321 would require a count of about 405; the printed count is 74, which gives 2.2%.

## Falsification Checks & Alternative Explanations

Alternative test schemes were compared against the printed values. The uncorrected Pearson statistic reproduces all printed Table 3 and Table 4 values checked here; Yates and Fisher alter some borderline values as described above. The conditional "current use" rows reproduce only with the ever-user subgroup as denominator, which is the explanation for the printed 56.1% and 46.8% values. Four education cells in the vaper arms have expected counts below 5 (minimum 2.42); the printed p still matches the Pearson statistic, and the Methods state no sparse-cell rule.

The Table 3 Age row was not decided. Means are printed to one decimal and several SDs are printed as integers: the Low-dose SD (2) in the vaper cohort and three of four SDs in the nonvaper cohort. Corner enumeration of the rounding box plus 20,000 random draws gives a p range of 0.000 to 0.548 for the vaper cohort (printed .18) and 0.025 to 1.000 for the nonvaper cohort (printed .91). Both printed values lie inside these ranges. Point estimates from the printed means and SDs (F = 3.08, p = 0.026 for vapers; F = 0.52, p = 0.670 for nonvapers) are not used as evidence because the rounding box allows the printed values.

Discrepancies seen but not counted:

- D1. Table 2, nonvaper "Current use hookah": printed 74 (12.2). 74 of 3321 is 2.2%, the same table prints 2.2% for a neighboring smokeless cell, and Table 4 prints 74 (56.1) for the same count of 132. Treated as a single-cell typo contradicted by other cells; not counted.
- D2. Results text: "20.1% were Hispanic." Table 3 prints 1739 (20.8) and the printed race percentages sum to 100.0 only with 20.8. Treated as a text typo; not counted.
- D3. Results text: "79.3% reported meeting basic needs or better." The three income categories above basic expenses total 3456 + 2029 + 1170 = 6655, which is 79.7% of 8347. The difference is a single-digit mismatch; not counted.
- D4. Results text: "More than 88% ... (88.6%)." The figure 88.6% equals 4454 of 5026 vapers (any online tobacco advertisement exposure). Over all 8347 participants the same quantity is 7081 of 8347, or 84.8%. The mismatch disappears under the vaper-cohort denominator; not counted.
- D5. Sample-size text: 2474 endline vapers at 50% attrition implies 4948 at enrollment; the paper prints 4949. A one-unit difference consistent with an unrounded endline figure; not counted.
- D6. The power calculation (Table 1 prevalences, 2474 and 1569 endline sample sizes) was not recomputed because the trend test and allocation are not specified. This is a scope limit, not a discrepancy.

## Limitations & Scope of Verdict

The verdict covers the baseline arithmetic and chi-square p values in Tables 2, 3 and 4, as printed. It does not cover follow-up outcomes, which the paper says will be reported later, nor the validity of the randomization design, the power analysis, or the supplement files. The Table 4 test is not named in the Methods, so the uncorrected Pearson reading is an inference that reproduces the printed values; the Yates sensitivity above shows which decisions depend on it. The Table 4 mean comparisons (for example perceived risk, p = .005) were not recomputed because their test is not named and the rounded means and SDs leave bounds wide enough to contain the printed values. The Table 3 Age ANOVA p values were bounded and not decided. The REPRODUCED_CLEAN verdict rests on ten sealed chi-square and percentage checks and does not assess the study's conclusions or its generalizability to young adults beyond the convenience sample.
