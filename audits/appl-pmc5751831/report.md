# Audit Report: Effect of adoption of neoadjuvant chemotherapy for advanced ovarian cancer on all cause mortality: quasi-experimental study.

- Work ID: `appl-pmc5751831`
- Track: `applied-econ`
- DOI: `10.1136/bmj.j5463`
- PMCID: `PMC5751831`
- Journal: BMJ (Clinical research ed.), 2018

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMC5751831 (`pmc_pmc5751831`, `jats_xml`), cached from the PMC full-text record. The paper is a quasi-experimental fuzzy regression discontinuity study with a cross-sectional analysis, using National Cancer Database records for women with stage 3C or 4 epithelial ovarian cancer. Two census divisions (New England and east south central) rapidly increased neoadjuvant chemotherapy (NACT) use between 2011 and 2012. Three census divisions (south Atlantic, west north central, east north central) served as controls. The primary outcome is all-cause mortality within three years of diagnosis, analysed with Cox proportional hazards models.

The printed sample sizes are 1157 women in the adopting regions (Table 1 year totals 589 and 568) and 4838 women in the control regions by summing the year totals. The abstract and Results text print 4878 for the control regions, which is discussed below. Table 2 reports 1156 and 4836 analysed participants after the stated missing-survival exclusions.

The cached record lists a supplementary file set (web figure 1 and tables A to E). Those appendices were not in the canonical source and were not examined. The Crossref and precheck records show no retraction, correction or expression of concern for this article, so the `prior_scrutiny` field is not set.

## Audited Claims & Verbatim Quotes

The main claim is that the hazard ratio for death in the adopting regions was reduced in 2012 relative to prior years, with the printed value "0.81 (0.71 to 0.94)" in Table 2, model 2. The control-region hazard ratio is "1.02 (0.93 to 1.12)". The text states that "No differences in age, race/ethnicity, stage, histologic type, grade, or comorbidities were observed between patients with a diagnosis in 2011 versus 2012, in either New England and south central divisions, or control regions." That sentence is the claim tested by the grade check.

The first-stage claim is "odds ratio 1.41, 95% confidence interval 1.16 to 1.71, P=0.001" for the increase in NACT use in 2012 in the adopting regions. Figure 1's caption gives the same odds ratio with a different interval, which is discussed below.

## Deterministic Forensic Verification

Rows run: 5 kernel checks. Rows sealed: 5. Rows released: 0. Substantive checks counted: 5, of which 4 reproduce and 1 is a provisional finding.

Check 1 (`contingency`, control-region grade distribution, provisional finding): the printed counts are 74, 195, 1607 and 514 for 2011 and 65, 155, 1526 and 702 for 2012 (grade 1, grade 2, grade 3, Unknown). Row sums are 2390 and 2448, which match the printed year totals. The printed percentages for the Unknown category (21.5% and 28.7%) reproduce from these counts. The Pearson chi-square p is 0.0000000899, while the printed P is 0.10. The decision changes: the printed value is non-significant and the recomputed value is far below 0.001. Verdict DECISION_P_MISMATCH, recorded as a provisional FINDING_CONFIRMED with headline impact unclear.

Check 2 (`contingency`, New England and east south central grade distribution): counts 9, 46, 375 and 159 for 2011 and 8, 39, 350 and 171 for 2012. Row sums 589 and 568. Pearson p recomputed as 0.6701; printed 0.67. Verdict REPRODUCED_CLEAN.

Check 3 (`contingency`, control-region stage distribution, 2 by 2): counts 1541 and 849 for 2011, 1603 and 845 for 2012. Row sums 2390 and 2448. Pearson p recomputed as 0.4637; printed 0.46. Verdict REPRODUCED_CLEAN.

Check 4 (`table_ratio_and_subgroup`, log-scale CI midpoint, Table 2 model 2 adopting regions): ratio 0.81, CI 0.71 to 0.94. Log-scale midpoint 0.8169. Feasible midpoint range under half-unit rounding of the ratio and both bounds is 0.8119 to 0.8220, which overlaps the rounding range of the printed 0.81 (0.805 to 0.815). Verdict REPRODUCED_CLEAN.

Check 5 (`table_ratio_and_subgroup`, log-scale CI midpoint and P, text odds ratio): ratio 1.41, CI 1.16 to 1.71, printed P 0.001. Log-scale midpoint 1.4084, which rounds to 1.41. The Wald P implied by the CI is about 0.0005, which rounds to 0.001 at three decimals. Verdict REPRODUCED_CLEAN.

Table 1 percentages. The full set of printed percentages in Table 1 was compared with its counts. Every percentage reproduces to one decimal except three cells, which are listed under discrepancies below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two places where the grade claim enters the paper. The printed statistics come from Table 1. The control-region grade test is the only check in this audit that changes a significance decision.

Sensitivity of the control-region grade finding was tested under the benign alternatives the paper does not rule out. Excluding the Unknown column leaves a Pearson p of 0.274, which is not 0.10. A G-test on the full table gives p of 0.0000000847, which is also not 0.10. Changing one count to move the Pearson p to about 0.10 requires a change of roughly 150 or more, which is not a digit typo. Grouping grades 1 and 2 against grade 3 gives 0.126, grade 2 against grade 3 gives 0.116, and a linear trend across the three known grades gives 0.209. No alternative version reproduces the printed P, so the printed value is not explained by any of the alternatives checked.

One alternative does change the reading. If the Unknown category is excluded, the recomputed P (0.274) is non-significant, like the printed 0.10. The paper does not state such an exclusion, and the adopting-region grade P in the same row (0.67) reproduces only with Unknown included (0.670; 0.914 without). The control-region race P, however, reproduces only with Unknown excluded (0.1785 against a printed 0.18; 0.215 with Unknown), so handling of Unknown appears to vary within Table 1. The significant result in the full table comes from the growth of the Unknown category, not from a shift among known grades.

Values in this section are derived: the chi-square p-values, the G-test p, the Unknown shares (21.5% from 514 of 2390 and 28.7% from 702 of 2448), the log-scale midpoints and the rounding ranges. Printed values are the counts, percentages, ratios, intervals and P values quoted above. No value was read off a figure image.

Discrepancies not counted (report only): (1) The text and Table 1 header print 4878 control-region women, while the printed year totals 2390 and 2448 sum to 4838; the Table 2 footnote and the 4836 analysed participants are consistent with 4838. This differs by a single digit and is read as a typo in the total. (2) New England and east south central comorbidity index 0 in 2012 prints 80.0%, while 443 of 568 is 78.0%. With 78.0 the printed 2012 percentages sum to 100.0. A single-cell typo. (3) Control-region comorbidity index 0 in 2012 prints 78.2%, while 1913 of 2448 is 78.145%. (4) Control-region hospital type Academic in 2011 prints 39.9%, while 952 of 2389 is 39.85%. Items 3 and 4 miss their rounding bound by under 0.2 points and are not counted.

(5) The New England and east south central stage P value prints 0.55; the recomputed Pearson P is 0.974. (6) The hospital volume P prints 0.37; the recomputed value is 0.485. (7) The control-region race P prints 0.18; the recomputed value is 0.215 with the Unknown row and 0.1785 without it, so excluding Unknown explains the printed value. Items 5 and 6 do not change the significance decision and are not counted.

(8) Figure 1's caption gives OR 1.41 with 95% CI 1.25 to 1.72 and P<0.001. The text gives 1.16 to 1.71 and P=0.001 for the same odds ratio. The caption interval is not symmetric on the log scale about 1.41 (midpoint 1.466). The paper does not say which model produced the caption, so this is recorded and not counted. The author should state the model.

(9) The model 2 difference-in-differences P of 0.001 cannot be checked from the printed CIs. Treating the two regional estimates as independent gives a Wald P near 0.007. The paper fits a joint model whose covariance is not printed, so that reconstruction is not a valid test and is not counted.

(10) The Results say the increase in NACT use "was entirely the result of" the interval-debulking component. The printed components change by 9.2 minus 0.6 points, which is 8.6, against a total change of 9.9 points (36.2% to 46.1%). The residual of about 1.3 points is not described.

## Falsification Checks & Alternative Explanations

For the grade finding, the required falsification fields were recorded: the methods quote states that the printed P values are based on Pearson chi-square tests, the test is two-sided, and no model adjustment applies to the descriptive Table 1 tests. Each benign alternative tested (excluding Unknown, a G-test, and single-cell adjustments) left the printed P of 0.10 unreproduced. The provisional status remains because the paper gives no other test description that would account for the printed value.

The clean checks were tested against the same alternatives in the sense that each printed P was compared with both the uncorrected Pearson value and the Yates-corrected or Fisher value for 2 by 2 tables. The stage check reproduces with the uncorrected Pearson statistic, which is the test the paper names. The hazard-ratio and odds-ratio checks depend only on printed intervals and P values.

An alternative explanation for the control-region grade difference is differential missingness: the Unknown category grew from 21.5% to 28.7% of control-region cases. That would be a data-quality effect rather than a change in the grade distribution. The paper does not discuss grade missingness, and this audit cannot determine its source from the printed table.

The interval-midpoint checks test only symmetry of printed intervals on the log scale. They do not test the causal design, the exclusion rules, or the choice of comparison regions, all of which are outside this audit.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. It rests on one provisional check, the control-region grade P value, and on four clean checks. The finding is provisional because the paper's appendix, which may describe the grade test, was not available. The headline impact is recorded as unclear, because the grade variable is a covariate balance statement and the headline hazard ratios are estimated from year-based models that do not use grade as a predictor in the printed analysis. The main text states that the results were insensitive to models adjusting for patient covariates including grade (appendix table C); that appendix was not examined.

The audit did not examine the supplementary appendix, the individual-level National Cancer Database data (which are restricted to participating institutions), or the Figure 1 model. The discrepancies listed above are recorded without counting them and are open for the author or a reviewer to resolve.

This report describes printed numbers and their recomputation. It does not assess whether NACT adoption caused the observed mortality change, which is the paper's causal claim.
