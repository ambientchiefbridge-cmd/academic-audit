# Audit: sex-specific effects of childhood sugar-sweetened beverage and juice limits (clin-pmc13017498)

## Target Work & Canonical Source Anchors

Work: "Estimating sex-specific population-level effects of limiting sugar-sweetened beverages or 100% fruit juices during childhood on insulin resistance, central adiposity, and glycemic outcomes in late adolescence." American Journal of Epidemiology, 2026, DOI 10.1093/aje/kwaf225, PMCID PMC13017498. The canonical source is the PMC JATS full text. Table 1 is the only table in this audit that carries printed counts beside printed percentages. The linked registry record (NCT02820402) was not compared in this audit. The supplementary tables (S1 to S12) and figures were not retrieved, so the cached source contains no supplement.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Table 1 reports 972 participants by child sex at four visits: Early Childhood (481 females, 491 males), Mid-Childhood (402, 392), Early Teen (367, 371) and Mid-Teen (307, 275). The header sample sizes are printed in the table header. Within the table, the parental and race rows print a percentage with a count in parentheses. The printed text for the parental T2D rows is: "Mother with T2D, % ( n ) 0.6 (3) 0 (0) 0.9 (4) 0 (0) 1.6 (6) 0.5 (2)" and "Father with T2D, % ( n ) 2.3 (11) 1.8 (9) 3.1 (13) 3.6 (15) 4.0 (15) 6.4 (24)". The race row prints "72.3 (348) 10.4 (50) 2.3 (11) 3.1 (15) 11.9 (57)" for Early Childhood females and "67.8 (333) 13.0 (64) 4.7 (23) 3.3 (16) 11.2 (55)" for Early Childhood males. The mother college graduate row prints "76.1 (366) 70.3 (345)".

The Methods state that the parental T2D history was reported by the mother at the pregnancy, Early Childhood, Mid-Childhood and Early Teen visits. The exclusion criteria include "missing data on baseline covariates". The Results state that the proportion of missing observations for each covariate appears in Table S8, which was not retrieved.

Tables 2 and 3 print inverse-probability-weighted estimates with 95% confidence intervals for the sex-specific population averages (16 estimates in Table 2 and 24 in Table 3). The abstract and Results text restate the male estimates for HOMA-IR, waist circumference, truncal fat and fasting glucose.

## Deterministic Forensic Verification

Nine contingency checks were run on the count-and-percentage cells of Table 1. They cover 24 cells: 10 race cells, 2 mother college graduate cells, 6 mother T2D cells and 6 father T2D cells. Each percentage was recomputed as the printed count divided by the printed header sample size for its column, then rounded to one decimal place. The header sample sizes were bound to the header quote, and the counts and printed percentages were bound to their row quotes.

Four checks reproduce. The race row reproduces for both sexes, with each row summing to its header n (481 and 491, derived). The mother college graduate cells reproduce. Five of the six mother T2D cells reproduce. Two of the six father T2D cells reproduce (Early Childhood females and males).

Five checks do not reproduce. Each is sealed as a separate finding.

1. Mother with T2D, Mid-Childhood females: 4 of 402 is 0.995 percent (derived), which rounds to 1.0. The printed value is 0.9.
2. Father with T2D, Mid-Childhood females: 13 of 402 is 3.234 percent (derived). The printed value is 3.1.
3. Father with T2D, Mid-Childhood males: 15 of 392 is 3.827 percent (derived). The printed value is 3.6. The count that the printed percentage implies at n = 392 is 14 (14/392 = 3.571, derived).
4. Father with T2D, Early Teen females: 15 of 367 is 4.087 percent (derived). The printed value is 4.0.
5. Father with T2D, Early Teen males: 24 of 371 is 6.469 percent (derived). The printed value is 6.4.

Counting the checks: 9 contingency checks ran and 9 were sealed. Four are REPRODUCED_CLEAN and five are FINDING_CONFIRMED. Each finding is classed as tier 2 table arithmetic and is marked as not affecting the headline finding, because the printed values are descriptive and the headline estimates are in Tables 2 and 3. The median, mean and SD rows of Table 1 were not testable. The Mid-Teen parental rows are blank.

Tables 2 and 3 were checked only for containment. Every printed estimate lies inside its printed interval (40 of 40 estimates, derived by hand). Containment is not substantive, so these tables are not sealed. Because the paper discloses missing data and prints no n behind the weighted overall values, the weighted means cannot be tested for conservation. The male estimates restated in the abstract and Results text match the corresponding cells of Tables 2 and 3 when compared by hand. These matches are not sealed as claim checks.

## Counterfactual Mechanism & Sensitivity Analysis

Each finding was rerun under the benign alternatives that the paper does not rule out. The first alternative is the printed header n for the column. This reproduces none of the five findings. The second alternative is the total sample of 972. This also reproduces none of them. The third alternative is a larger, unprinted denominator for the parental rows. For the Early Teen father cells, the denominator 375 would reproduce both printed values (15/375 = 4.0 and 24/375 = 6.4, derived). A denominator of 375 exceeds the printed Early Teen female header n of 367, so it cannot be a subset of that visit's participants. For the Mid-Childhood cells, a denominator of 422 in each sex would reproduce the printed values (4/422 = 0.948, 13/422 = 3.081 and 15/422 = 3.555 percent, derived), against printed header n of 402 and 392. One pattern that fits every parental cell is therefore a percentage computed on a sample larger than the visit header n. The paper prints no such parental sample size, so this reading cannot be confirmed, and the printed count, percentage and header n still do not agree with one another.

Missing data cannot explain the findings. Missing observations can only shrink a denominator below the header n, and a smaller denominator raises the percentage. The five printed percentages are all below count divided by header n, so a subset denominator cannot give them. For the Mid-Childhood female mother cell, no integer count gives 0.9 percent at n = 402 (derived). For the Mid-Childhood female father cell, no integer count gives 3.1 percent at n = 402 (derived). For the Early Teen female father cell, no integer count gives 4.0 percent at n = 367 (derived). For the Early Teen male father cell, no integer count gives 6.4 percent at n = 371 (derived). The Mid-Childhood male father cell is the only single-count case. The printed percentage 3.6 implies a count of 14 at n = 392 (derived), against the printed count of 15.

Sensitivity to rounding. The passing cells are close to their rounding boundaries in several places. Race, Early Childhood females, "Other" category: 11.8503 percent rounds to 11.9, and the boundary is 11.85. Race, Early Childhood females, White: 72.3493 percent rounds to 72.3, with the boundary at 72.35. Race, Early Childhood males, Asian: 3.2587 percent rounds to 3.3, with the boundary at 3.25. Mother college graduate, Early Childhood males: 70.2648 percent rounds to 70.3, with the boundary at 70.25. These cells reproduce, so no finding follows from them.

## Falsification Checks & Alternative Explanations

The five findings are not explained by rounding. The printed values sit 0.069 to 0.227 percentage points from the recomputed percentages (derived), and every gap is larger than the 0.05 half-unit tolerance at one decimal place. The header n and the printed counts are internally consistent for the race and college rows, which indicates that the header n values are the denominators used for this block of Table 1.

Missing parental data is the alternative explanation the paper leaves open. The paper says that missingness is reported in Table S8, which was not retrieved. As shown above, missingness can lower a denominator but cannot make a printed percentage smaller than its own count divided by the header n. The findings therefore do not depend on the unretrieved table. The paper does not state a separate denominator for the parental history rows, so the printed percentages cannot be tied to any other sample size from the paper itself.

Table 1 percentages do not enter the printed effect estimates directly, so the findings do not establish any change to Tables 2 and 3. Whether the parental T2D indicator, which the Methods describe as a time-varying covariate, changes the weighted estimates cannot be assessed from the printed material.

## Limitations & Scope of Verdict

The verdict covers Table 1 count-and-percentage cells only. The findings are descriptive arithmetic discrepancies. They do not show that the analysis is wrong, and they do not show which printed value (the count or the percentage) is wrong.

Tables 2 and 3 were checked for containment, and no weighted-mean conservation check was sealed. The supplement was not retrieved. The registry comparison with NCT02820402 was not performed. Medians, IQRs, means and SDs were not tested because they cannot be recomputed from printed values. Rows that are blank in the printed table were not tested.
