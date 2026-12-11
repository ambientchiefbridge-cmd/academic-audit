# Audit report: appl-pmc7352694

## Target Work & Canonical Source Anchors

The target is Wolfson and Leung, "Food Insecurity and COVID-19: Disparities in Early Effects for US Adults", published in Nutrients in 2020 (DOI 10.3390/nu12061648; PMC7352694). The canonical source is the PMC JATS full-text XML recorded in source_snapshot.json (source_id pmc_pmc7352694). The audit uses the two printed tables in that XML: Table 1 (demographics by food security status, n = 1478) and Table 2 (workplace and job-security items among working adults, n = 655). The methods sentence that names the test is the only methods statement used as a falsification anchor.

Value provenance is stated for every number below. Printed values are copied from the tables or the prose. Derived values were computed by the audit script from printed counts. No value was read off a figure image. The paper's Figures 1 and 2 give percentages for stockpiling and basic-needs challenges; those values appear in the Results prose but were not recomputed, because the figures do not print their numerators and denominators.

## Audited Claims & Verbatim Quotes

Four printed p-values in the two tables were tested. Each is a claim that a chi-squared test of the printed counts gives the printed p-value at the printed precision.

Table 1, sex row: "Male 733 (50) 285 (39) 135 (18) 128 (17) 185 (25) 0.100" with the matching female row "Female 745 (50) 247 (33) 155 (21) 128 (17) 215 (29)" (check chk-1).

Table 1, age row: "18–39 635 (43) 168 (26) 116 (18) 140 (22) 211 (33) <0.001" (check chk-2).

Table 2, job-loss item: "If I miss too many days of work I could lose my job 61 (10) 11 (18) 9 (15) 9 (15) 32 (52) <0.001" (check chk-3).

Table 2, income-loss item: "I do not have sick days so if I am not able to work I will lose income 260 (41) 72 (28) 49 (19) 45 (17) 94 (36) 0.002" (check chk-4).

The methods statement used as the falsification anchor reads: "Significant differences by food security status were assessed using chi-squared tests." The abstract states "Overall, 36% of low-income adults in the US were food secure, 20% had marginal food security, and 44% were food insecure." The audit recomputed those percentages from the Table 1 header counts and found them consistent.

## Deterministic Forensic Verification

Four contingency checks were run with the contingency kernel. All four are REPRODUCED_CLEAN.

chk-1 (sex by food security status, 2 by 4, n = 1478): the printed row totals 733 and 745 and column totals 532, 290, 256 and 400 match the cell sums. The recomputed Pearson chi-squared statistic is 6.247 on 3 degrees of freedom, p = 0.10021. This rounds to the printed 0.100.

chk-2 (age group by food security status, 3 by 4): the printed row totals 635, 429 and 414 and the column totals match. The recomputed statistic is 90.645 on 6 degrees of freedom, p = 2.2 x 10^-17, consistent with the printed "<0.001".

chk-3 (job-loss item, 2 by 4, working adults): the yes counts 11, 9, 9 and 32 sum to the printed 61. The "no" counts (214, 111, 115, 154) are derived by subtracting each yes count from the Table 2 group sizes (225, 120, 124, 186). The recomputed statistic is 20.016 on 3 degrees of freedom, p = 1.7 x 10^-4, consistent with the printed "<0.001".

chk-4 (income-loss item, 2 by 4): the yes counts 72, 49, 45 and 94 sum to the printed 260. The derived "no" counts are 153, 71, 79 and 92. The recomputed statistic is 15.366 on 3 degrees of freedom, p = 0.00153, which rounds to the printed 0.002.

Derived percentages from the printed Table 1 header counts: 532/1478 = 36.0%, 290/1478 = 19.6%, 256/1478 = 17.3%, 400/1478 = 27.1%. The food-insecure total is 656/1478 = 44.4%, and the working subsample is 655/1478 = 44.3%. In Table 2, 32/61 = 52.5% and 11/61 = 18.0% of job-loss responders fall in the very low and high groups, matching the printed 52% and 18%.

Discrepancies that were observed but not counted toward the verdict:

1. Table 2 p-values for "I will be able to use vacation days" (printed 0.573) and "I will have to go into work even if I am sick" (printed 0.180) do not match a Pearson chi-squared test on the derived yes/no counts (recomputed 0.661 and 0.200). The paper does not name the test for check-all-that-apply items, so these were not counted. The sick-days row (printed 0.022) recomputes to 0.021.

2. The Table 2 workplace-adjustment rows sum to 630 of 655 respondents. The column sums are 221, 116, 121 and 172, against group sizes of 225, 120, 124 and 186. The methods list an "other" response option, but no row for it is printed. A chi-squared test on the eight printed rows gives p = 0.022, while the printed p for the item is 0.004.

3. The Methods state that "250% of the FPL for a four-person household is $655,000 per year". The same sentence gives 100% as $26,200, and 2.5 x $26,200 = $65,500. This is an arithmetic discrepancy in the prose.

![Audit mechanism for appl-pmc7352694](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism in the diagram runs from the printed counts to the recomputed statistic and then to the printed p-value. Every step other than the recomputation is printed. The derived "no" counts are the only inputs that the paper does not print in the tables.

The rounding of chk-4 is sensitive to a single respondent. The printed 0.002 corresponds to a recomputed p of 0.00153, which is 0.00003 above the lower rounding boundary of 0.0015. Moving one respondent out of the very low yes cell (yes count 93) gives p = 0.00230, which still rounds to 0.002. Moving one respondent into it (yes count 95) gives p = 0.00100, which would print as 0.001. Moving two respondents out (yes count 92) gives p = 0.00342, which would print as 0.003. Under this test the printed 0.002 is consistent only with a very low yes count of 93 or 94.

chk-1 sits at 0.10021, which is 0.00029 below the upper boundary of its rounding interval (0.1005). The printed value is consistent with the counts but is not far from the boundary. chk-2 and chk-3 are far from any rounding boundary, since their p-values are orders of magnitude below 0.001.

## Falsification Checks & Alternative Explanations

The four matches support the reading that the printed p-values for the demographic and job-loss rows come from a Pearson chi-squared test on the printed counts, consistent with the methods sentence. The falsification check for REPRODUCED_CLEAN is the methods quote; it is satisfied for these four rows.

Two alternative explanations account for the non-counted discrepancies. First, the authors may have used a different test for the check-all-that-apply items, for example a test on a different denominator or on a one-versus-rest split. Second, the authors may have used a larger denominator or an unlisted "other" category for the workplace items, which would explain the 25 respondents who appear in no printed row. Neither explanation can be tested from the printed tables. The supplementary data are not part of this bundle, and the paper states that the Results for some comparisons are "not shown, but available upon request".

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four printed contingency p-values and the printed margins of Tables 1 and 2. It does not verify the percentages printed in the Results prose for Figures 1 and 2 (for example 60%, 18.8%, 41.3% and 49.9%), the expected-income comparison (54% versus 23%, stated as not shown), or any individual-level data. The paper states that its web panel is not probability-based and not nationally representative. That is a design limitation the audit does not assess.

The verdict makes no statement about the study's design, its sampling, or its substantive conclusions. It reports only what the printed counts and the named test reproduce.
