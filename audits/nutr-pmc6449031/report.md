# Audit Report: Alcohol use, acculturation and socioeconomic status among Hispanic/Latino men and women: The Hispanic Community Health Study/Study of Latinos.

- Work ID: `nutr-pmc6449031`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0214906`
- PMCID: `PMC6449031`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited paper is a cross-sectional analysis of alcohol use, acculturation and socioeconomic status among Hispanic/Latino adults in the Hispanic Community Health Study/Study of Latinos (HCHS/SOL), published in 2019. The canonical source is the PMC JATS XML, source `pmc_pmc6449031` (`jats_xml`, SHA-256 `47166be6af1f8d932435b4bce8e0c5bb32e31d6b3618a665b49db067234d81bb`). The cached source contains three tables and no figures, supplementary files or data-availability links beyond the cohort description.

Table 1 gives survey-weighted percentages with standard errors for the overall sample (N = 16,011), women (n = 9,590) and men (n = 6,421). Table 2 gives multinomial logistic odds ratios with 95% confidence intervals for women (n = 9,590), and Table 3 gives the same for men (n = 6,421). The text states that 16,415 cohort members were eligible and that 404 participants with incomplete data on key variables were excluded, which leaves the analytic N of 16,011. The methods name SAS version 9.3 and state that the analyses account for cluster sampling and stratified selection. Reference-list and Crossref checks were not retrieved because the automated pre-screen received HTTP 429 responses, so citation integrity was not examined for this paper.

## Audited Claims & Verbatim Quotes

The odds-ratio cells in Tables 2 and 3 carry significance stars. The footnotes define the stars as "* p≤ .05", "** p≤ .01" and "*** p≤ .001". The footnotes do not name the test that produced the stars. The paper's text makes several statements about these odds ratios. The quoted cells below are verbatim from the source, with the en dashes of the printed ranges restored.

The eight rows whose printed stars disagree with their printed intervals are sealed as FINDING_CONFIRMED checks. Each sealed check binds the printed odds ratio and interval from the quoted row, and each quote contains that row's cells. The sealed rows are: Table 2 Puerto-Rican, former drinkers, `1.11 (0.82–1.51) ***`; Table 2 part-time employment, current drinkers, `0.95 (0.76–1.2) **`; Table 2 part-time employment, low-risk, `0.98 (0.77–1.25) ***`; Table 3 Dominican background, current drinkers, `1.38 (0.72–2.65) ***`; Table 3 Dominican background, low-risk, `1.47 (0.77–2.8) ***`; Table 3 Puerto-Rican, former drinkers, `0.96 (0.58–1.58) ***`; Table 3 income under 30,000, former drinkers, `1.21 (0.88–1.65) ***`; and Table 3 income under 30,000, at-risk, `1.21 (0.84–1.76) ***`.

The text statements checked against the tables are these. The paragraph on current drinking among women states: "All differences reported were statistically significant at p < .05 or below (see Table 2)." Table 2 prints part-time employment, current drinking, as `0.95 (0.76–1.2) **`, whose interval includes 1.0; this is sealed. The paragraph on men states: "Being of Dominican background (OR = 1.38) as compared to Mexican background was associated with a greater likelihood of current alcohol use (p < .05)." Table 3 prints `1.38 (0.72–2.65) ***`; this is sealed. The paragraph on at-risk drinking among men states: "Having a lower income (<$30,000/year) (OR = 1.21) versus higher income ($≥30,000/year) increased the odds of at-risk alcohol use (versus no risk) (p < .05) (Table 3)." Table 3 prints `1.21 (0.84–1.76) ***`; this is sealed. The abstract repeats the claim: "For men, having a lower income (vs. higher income) or a higher income (vs. not reported) and being employed fulltime (vs. retired) was associated with at-risk alcohol use." The discussion relies on the same income estimate: "For men, being employed full time (versus retired) and having a lower income predicted at-risk use."

The text's odds ratios were compared with the table cells one by one. Every odds ratio quoted in the results paragraphs (women: 0.65, 0.40, 0.41, 0.46, 0.51, 0.66, 0.7, 0.52, 0.66, 0.95, 1.52, 0.36, 0.64, 0.43, 0.23, 0.33, 3.41; men: 0.27, 0.22, 0.48, 0.69, 0.59, 1.38, 0.24, 0.29, 0.33, 0.38, 1.21) matches the corresponding printed cell exactly. The methods say: "For odds ratios less than 1.0 we calculated and reported the inverse for ease of interpretation of the results." The tables and the results text report odds ratios below 1.0 (for example 0.73 and 0.65) without inversion. This is a conflict between the methods statement and the reporting scale, which no kernel quantity tests, so it is listed as unsealed.

Table 1 percentages were compared with the text's rounded figures. The text's sex-specific percentages for former drinkers (33% women, 27% men), current drinkers (41%, 63%), no risk (39%, 14%), low risk (56%, 74%), at-risk (5%, 12.2%), education above high school (40%), US-born (23%) and English preference (25%) each match the printed Table 1 value at the text's rounding. The text statement "Over half (58%) were women" is not reproduced by the printed counts: 9,590 of 16,011 is 59.9% unweighted, and the weighted share is not printed, so this is unsealed. The text statement "50% were working either full or part-time" is also not reproduced at the text's precision: Table 1 prints part-time employment as 17.1 and full-time as 33.7 for the overall sample, which sum to 50.8 and round to 51. No kernel accepts a derived sum of two printed percentages, and the flow mode requires person counts, so this is unsealed.

## Deterministic Forensic Verification

Every printed odds-ratio cell in Tables 2 and 3 was run through the log-ratio midpoint and CI/p decision kernel, with the printed decimals of the odds ratio and the star thresholds as the p values. Reference cells were excluded. The script counted 136 rows run, 8 flagged by the kernel and 128 passed. The eight flagged rows are the eight sealed checks below. Stars were encoded as reported p values: *** as 0.001, ** as 0.01, * as 0.05, and no star as 0.05 with an ">" operator. The footnote operator "≤" was encoded as "<" because the kernel applies its CI/p rule only to "=" and "<"; for these rows the implied p is far from every threshold, so the flag is the same under either operator.

The sealed checks are:

| Table | Row | Column | Printed OR (95% CI) | Stars | Two-sided p range from rounding bounds | Kernel result |
|---|---|---|---|---|---|---|
| T2 | Puerto-Rican | Former | 1.11 (0.82–1.51) | *** | 0.4778 to 0.5278 | FINDING (sealed) |
| T2 | Part-time | Current | 0.95 (0.76–1.2) | ** | 0.5864 to 0.7204 | FINDING (sealed) |
| T2 | Part-time | LowRisk | 0.98 (0.77–1.25) | *** | 0.8342 to 0.9047 | FINDING (sealed) |
| T3 | Dominican | Current | 1.38 (0.72–2.65) | *** | 0.3239 to 0.3413 | FINDING (sealed) |
| T3 | Dominican | LowRisk | 1.47 (0.77–2.8) | *** | 0.2290 to 0.2551 | FINDING (sealed) |
| T3 | Puerto-Rican | Former | 0.96 (0.58–1.58) | *** | 0.8554 to 0.8905 | FINDING (sealed) |
| T3 | <30,000 | Former | 1.21 (0.88–1.65) | *** | 0.2181 to 0.2514 | FINDING (sealed) |
| T3 | <30,000 | AtRisk | 1.21 (0.84–1.76) | *** | 0.2963 to 0.3287 | FINDING (sealed) |

The two-sided p range column was computed from the printed odds ratio and interval on the log scale, over all combinations of the printed rounding bounds (half a unit in the last printed place of each number). In all eight rows the range lies far above the starred threshold. The kernel's implied Wald p values are 0.50, 0.66, 0.87, 0.33, 0.24, 0.87, 0.23 and 0.31, in the order listed.

A by-hand pass over all 136 printed odds ratios, using the same rounding bounds, found 29 rows whose stars or absence of a star does not match the printed interval. The eight sealed rows are among them. The other 21 rows are listed below. The kernel does not flag them because its CI/p rule flags only *** or ** stars on intervals that include 1.0 with an implied p above 0.10, and it cannot take a no-star row without a printed p. They are reported here as unsealed, with their by-hand ranges:

| Table | Row | Column | Printed OR (95% CI) | Stars | Two-sided p range from rounding bounds | Why not sealed |
|---|---|---|---|---|---|---|
| T2 | Dominican | Former | 1.52 (1.13–2.04) | *** | 0.0046 to 0.0064 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T2 | Dominican | Current | 1.52 (1.12–2.05) | *** | 0.0056 to 0.0077 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T2 | Dominican | LowRisk | 1.4 (1.04–1.9) | *** | 0.0108 to 0.0633 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T2 | Central American | AtRisk | 0.64 (0.37–1.09) | * | 0.0938 to 0.1177 | Star with an interval that includes 1.0; kernel rule needs a printed p below .05 and does not flag a single star |
| T2 | Cuban | AtRisk | 0.43 (0.25–0.76) | *** | 0.0020 to 0.0042 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T2 | South American | Former | 0.57 (0.4–0.8) | none | 0.0000 to 0.0145 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | South American | LowRisk | 0.68 (0.49–0.95) | none | 0.0172 to 0.0286 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | <10 yr | Former | 0.65 (0.44–0.96) | ** | 0.0244 to 0.0374 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T2 | ≥10 yr | AtRisk | 0.41 (0.23–0.72) | none | 0.0015 to 0.0032 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | <30,000 | Current | 0.71 (0.57–0.88) | none | 0.0011 to 0.0034 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | <30,000 | LowRisk | 0.74 (0.59–0.94) | none | 0.0076 to 0.0161 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | Unknown | Current | 0.69 (0.49–0.96) | none | 0.0240 to 0.0382 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | High school | Current | 0.73 (0.59–0.9) | none | 0.0004 to 0.0128 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T2 | High school | LowRisk | 0.77 (0.61–0.96) | none | 0.0170 to 0.0324 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T3 | Dominican | Former | 1.03 (0.54–1.98) | * | 0.9166 to 0.9411 | Star with an interval that includes 1.0; kernel rule needs a printed p below .05 and does not flag a single star |
| T3 | South American | AtRisk | 0.28 (0.12–0.65) | none | 0.0020 to 0.0047 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T3 | ≥10 yr | Former | 1.55 (1.01–2.37) | none | 0.0408 to 0.0474 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |
| T3 | Unknown | Former | 0.62 (0.38–1.01) | ** | 0.0470 to 0.0643 | Star with an interval that includes 1.0; kernel rule needs a printed p below .05 and does not flag a single star |
| T3 | Unknown | AtRisk | 0.33 (0.15–0.73) | *** | 0.0043 to 0.0083 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T3 | High school | Former | 0.69 (0.51–0.95) | ** | 0.0146 to 0.0252 | Star is stronger than the interval allows, but the kernel rule only flags *** or ** when the interval includes 1.0 and the implied p exceeds 0.10 |
| T3 | Retired | LowRisk | 0.63 (0.41–0.98) | none | 0.0310 to 0.0452 | No star printed; the kernel needs a printed p-value to test the interval, and none is printed for this row |

Table 1 block sums were checked. Every block of percentages sums to between 99.9 and 100.1, which is within the rounding of three values printed to one decimal. Cohort counts reconcile: 9,590 + 6,421 = 16,011, and 16,011 + 404 = 16,415, which matches the cohort size in the text. The heritage-group counts in the text (6,472, 2,728, 2,348, 1,732, 1,473 and 1,072) sum to 15,825 of 16,415, and the paper does not print the remaining 590, so that reconciliation is not testable. Row counts: 136 odds-ratio rows were run through the kernel, 128 passed it, 8 were sealed as FINDING_CONFIRMED, and 21 by-hand mismatches remain unsealed. The check count stated here is the count printed by the verification step after the final seal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the standard error implied by the printed interval is (ln upper − ln lower) / 3.92. A two-sided p of .001 or less on the log scale requires |ln(OR)| / SE of at least 3.29. The standard error that would reproduce the star is therefore |ln(OR)| / 3.29. For the eight rows, the printed standard error is between about 2.8 and 20.6 times the standard error that the star would need, as shown in the list below. Every ratio is a derived quantity from printed values.

- Table 2 Puerto-Rican, former: printed SE 0.1558; SE needed 0.0317; ratio 4.91.
- Table 2 part-time, current: printed SE 0.1165; SE needed 0.0156; ratio 7.47.
- Table 2 part-time, low-risk: printed SE 0.1236; SE needed 0.0061; ratio 20.13.
- Table 3 Dominican, current: printed SE 0.3324; SE needed 0.0979; ratio 3.40.
- Table 3 Dominican, low-risk: printed SE 0.3293; SE needed 0.1171; ratio 2.81.
- Table 3 Puerto-Rican, former: printed SE 0.2557; SE needed 0.0124; ratio 20.61.
- Table 3 income under 30,000, former: printed SE 0.1604; SE needed 0.0579; ratio 2.77.
- Table 3 income under 30,000, at-risk: printed SE 0.1887; SE needed 0.0579; ratio 3.26.

Sensitivity to the form of the test is reported in the next section. The one-sided and Mplus-form p values, computed from the same rounding bounds, are:

T2 Puerto-Rican Former: one-sided 0.2389 to 0.2639; Mplus-form 0.5012 to 0.5480
T2 Part-time Current: one-sided 0.2932 to 0.3602; Mplus-form 0.5757 to 0.7141
T2 Part-time LowRisk: one-sided 0.4171 to 0.4524; Mplus-form 0.8321 to 0.9040
T3 Dominican Current: one-sided 0.1620 to 0.1707; Mplus-form 0.3998 to 0.4151
T3 Dominican LowRisk: one-sided 0.1145 to 0.1275; Mplus-form 0.3189 to 0.3441
T3 Puerto-Rican Former: one-sided 0.4277 to 0.4452; Mplus-form 0.8521 to 0.8885
T3 <30,000 Former: one-sided 0.1091 to 0.1257; Mplus-form 0.2632 to 0.2954
T3 <30,000 AtRisk: one-sided 0.1481 to 0.1644; Mplus-form 0.3426 to 0.3729

None of these forms brings any sealed row under its starred threshold. A design-based t reference with small degrees of freedom would only raise these p values, because for a given |z| the t tail is heavier than the normal tail. A multiplicity correction can only raise a p value as well. No stated adjustment in the paper can make a row with an interval that includes 1.0 reach p ≤ .001.

## Falsification Checks & Alternative Explanations

The stars could be read as a joint test of each categorical variable rather than a test of each contrast. The stars vary within a variable: for example, Table 2 employment prints *** for retired and ** for part-time in the current-drinking column, and Table 3 prints different stars across the rows of the same variable, so a single joint test per variable is not what the stars show.

The stars could test a different contrast from the odds ratio beside them. In SAS logistic procedures the default coding of a categorical variable is effect coding, where the p-value printed for a category compares it with the average of all categories, while the odds-ratio table compares it with the reference group. Copying stars from one output and intervals from the other would give the pattern seen here. All 29 star and interval mismatches fall in variables with three or more categories. None falls in the 16 rows for age and language preference, which have two categories, where both codings give the same p-value. The paper names SAS 9.3 but does not state its coding, so this is a plausible cause and not an established one. It would not clear the sealed rows: the tables attach each star to an odds ratio against the reference group, and for three of them (men's income and at-risk drinking, men of Dominican background and current drinking, women in part-time work and current drinking) the text states that same contrast as significant at p < .05.

The stars could come from a one-sided test. The one-sided p ranges above remain far above .001 and .01 for all eight rows, so a one-sided test does not reconcile the stars.

The stars could come from the Mplus-form z of (OR − 1) / (OR × ln(U/L) / 3.92). The paper names SAS 9.3 and not Mplus, so this is a sensitivity form only. Its p ranges also remain far above their stars for all eight rows.

The stars could come from a likelihood-ratio or score test rather than the Wald-type interval. The paper does not state which test produced the stars, and neither alternative test can be computed from the printed values, so this possibility is not excluded. It is the main reason the verdict is limited to the printed values.

The kernel's decision rule was also checked against its own implied p values, not only against the stars. The eight sealed rows have implied Wald p values of 0.23 to 0.87, so the kernel's flag does not depend on a rounding edge.

The 21 unsealed rows fall into two groups. Some carry a star while the interval includes 1.0 at a p threshold the kernel does not flag, or carry a star while the interval excludes 1.0 but the star claims a stronger p than the interval implies. Others carry no star while the interval excludes 1.0. Both groups are reported with their by-hand ranges so a reader can check them; none is sealed because no kernel returns a failing verdict for them.

## Limitations & Scope of Verdict

The verdict is limited to the printed contents of the cached JATS XML. The paper's supplementary material, underlying data, analysis code and reference list were not retrieved, and the Crossref and citation checks returned HTTP 429, so they were not completed. Table 1 percentages are survey-weighted, so sex-specific and overall weighted means were not tested. The paper does not state the test behind the significance stars, and the eight sealed findings read each star as a p value for its own printed contrast at its printed threshold. If the stars come from effect coding or another test, the odds ratios and intervals may be correct and the stars, and the statements of significance built on them, would be what needs correcting. The headline impact is recorded as affecting the abstract because the men's income finding is one of its stated results; the other findings in the abstract do not depend on a sealed row. The 21 by-hand mismatches that the kernel does not flag are reported as unsealed rather than as findings. The verdict does not address whether the paper's substantive conclusions would change if the stars were corrected, beyond the specific rows listed.
