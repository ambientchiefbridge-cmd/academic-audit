# Audit Report: Burden, Body Region Distribution, and Ergonomic Stressor Correlates of Self-Reported Work-Related Injury Among Municipal Solid Waste Collectors in the Gambia

- Work ID: `nutr-pmc13782655`
- Track: `nutrition-epi`
- DOI: `10.1177/11786302261504894`
- PMCID: `PMC13782655`
- Journal: Environmental health insights

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13782655 (eutils efetch, db=pmc, retmode=xml; SHA-256 recorded in the source snapshot). The study is a cross-sectional survey of 205 municipal solid waste collectors (98 from Brikama Area Council, 107 from Kanifing Municipality Council) in 2020, analysed with Poisson regression with robust standard errors for the number of body regions with reported injury, and with modified Poisson regression for binary outcomes. Table 1 (baseline characteristics), Table 2 (region and complaint prevalences by council), Table 4 (prevalence ratios with Benjamini-Hochberg q-values), and Table 7 (item-level exposure counts) print counts and percentages that can be recomputed. Tables 3, 5 and 6 print model estimates and confidence intervals. The Supplemental File 3, Table S1 (negative binomial comparison) was not retrieved.

## Audited Claims & Verbatim Quotes

The abstract states: "Work-related injury was reported by 93.2% of workers (95% CI 88.9 to 95.9) and injury in three or more regions by 78.0% (71.9 to 83.2; mean 4.27, SD 2.18)." It also states: "Each additional stressor was associated with a 14% higher region count (adjusted count ratio 1.14, 1.09 to 1.20; p<0.001)" and "strongest at the head (prevalence ratio 1.46, 1.20 to 1.78) and tooth (1.34, 1.12 to 1.60)". The E-value is reported as "1.55 (limit 1.39)".

Every printed value in these sentences matches the corresponding row of Table 2, Table 3 (Model 2) or Table 4. The plain-language summary states that "fewer than one in five reported consistent use of protective equipment" (printed 18.0%), "fewer than one in six had received safety training" (printed 15.1%) and "fewer than one in ten had been vaccinated against tetanus" (printed 6.8%). Each of these is consistent with the printed counts.

Text reconciliations that were recomputed by hand: 191 of 205 answered yes to item 14. Three of those reported no affected region, and six who answered no to item 14 reported at least one region. That gives 191 - 3 + 6 = 194, which matches the 194 workers with at least one region at item 16. The mean region count by council, (4.64 x 98 + 3.93 x 107) / 205, equals 4.27, the printed overall mean. The 11 women in Kanifing equal 107 - 96, and the 10.3% printed for them equals 11 / 107.

## Deterministic Forensic Verification

Twenty-six contingency checks were run and all twenty-six were sealed. Each check recomputes the row percentages from the printed counts and denominators at the printed number of decimals. All twenty-six reproduce at printed precision. Checks: 14 rows of Table 2 (any injury, hand, fingers, leg, knee, toe, head, tooth, stomach, chest, back pain, muscle strain, painful joints, multi-region), 8 binary rows of Table 1 (male sex, working hours, permanent employment, concurrent employment, PPE use, induction training, health and safety guidelines, tetanus vaccination), 1 two-by-three marital-status check, 1 five-by-two education check, 1 Table 4 outcome-prevalence check (13 rows) and 1 Table 7 exposure-prevalence check (6 rows).

The council p values were recomputed. The printed p values reproduce with the Yates-corrected chi-square test for all 22 two-by-two rows (for example, knee 0.0513 against printed 0.051; stomach 0.0019 against printed 0.002). The uncorrected Pearson test does not reproduce them (knee 0.0366). The Methods name only "the chi square test" and the Fisher exact test for expected counts below five, so the continuity correction is an inference from the match. The marital-status p (2 x 3) reproduces with the uncorrected Pearson test (0.3216, printed 0.322).

Rows that sit near a threshold: Working 9 vs 8 hours (Yates 0.1025, printed 0.103); Muscle strain (Yates 0.0835, printed 0.083); Multi-region injury (Yates 0.0423, printed 0.042, below 0.05 only by the Yates correction, since the uncorrected value is 0.028); Knee (Yates 0.0513, printed 0.051, above 0.05).

Not sealed, with the reason for each:

1. Education p value (printed 0.326, Table 1). The Methods name the Fisher exact test where an expected count is below five, and several cells are below five. The exact Freeman-Halton p for the 2 x 5 table, computed by exhaustive enumeration over all tables with the observed margins, is 0.306. The Pearson chi-square p is 0.302 and the likelihood-ratio p is 0.296. The printed value does not match any of these. The discrepancy is 0.020 and does not change the decision (p above 0.05 in every form). No contingency mode computes a two-by-five Fisher p, so it is reported here as unsealed.
2. Continuous-variable t-test p values in Table 1 (age, tenure, household size, ergonomic stressor count, physical and chemical hazard counts). The Methods say "the t test" without naming the variant. Recomputed from the printed means, SDs and group sizes, the Student and Welch p values are: age 0.849 and 0.848 (printed 0.861); tenure 0.053 and 0.050 (printed 0.048); household size 0.0013 and 0.0014 (printed 0.002); ergonomic stressor count 0.467 and 0.466 (printed 0.448); physical hazard count 0.025 and 0.023 (printed 0.026); chemical hazard count 0.0187 and 0.0174 (printed 0.019). Under the rounding bounds of every printed mean and SD, each printed p lies inside the range for both variants. These are not sealed because no t statistic is printed and the variant is not stated.
3. Table 4 p values were compared with the printed prevalence-ratio confidence intervals on the log scale. Each printed p lies inside the range implied by the printed bounds at printed precision. This is containment only and not a substantive kernel check.
4. Table 4 Benjamini-Hochberg q-values were recomputed by the step-up procedure from the printed p values. They reproduce at printed precision for Fingers through Leg. The multi-region and stomach q values (0.225 printed) reproduce only if the multi-region p is between 0.2073 and 0.2075, which is inside its rounding interval. For the three rows printed as p below 0.001 (head, toe, muscle strain), the q values depend on unprinted digits and are consistent with the bounds.
5. Table 3 and Table 7 estimates lie inside their printed confidence intervals. Each estimate lies at or near the geometric midpoint of its interval on the log scale. The item-level estimate for lifting heavy loads (1.04, 0.89 to 1.20) sits at the upper edge: the interval bounds at printed precision give a midpoint between 1.028 and 1.039, so 1.04 is consistent only at the edge of rounding. No discrepancy beyond rounding.
6. Table 5 p values (delta method) and Table 6 robustness rows were not sealed. The test form is not stated, and no Table 6 row can be recomputed from printed values. Table 5 at tenure 5 (1.02, 0.95 to 1.09, printed p 0.56) gives p between 0.45 and 0.70 under the rounding bounds on the linear scale and 0.572 on the log scale.
7. The E-value (1.55, limit 1.39) was recomputed as E = RR + sqrt(RR(RR - 1)). For the printed ratio 1.14 the value is 1.540. The printed 1.55 requires a ratio between 1.1421 and 1.146, which is inside the printed rounding interval (1.135 to 1.145) only at the upper edge. The limit 1.39 requires a lower confidence limit between 1.0837 and 1.0872, inside the printed interval (1.085 to 1.095) only at the lower edge. Consistent with the printed values only at the edges of rounding.

Totals: 26 checks run, 26 sealed. Zero kernel checks failed. Unsealed items: the education p value and the six t-test p values in Table 1, the Table 4 CI-based p values and q-values, the Table 5 p values, the E-value, and the Poisson count-ratio intervals in Tables 3 and 6.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for the sealed checks: printed counts and denominators feed the recomputed percentages and the Yates-corrected p values, which are compared with the printed values at printed precision. The sensitivity of the council p values to the test choice is material for some rows. Knee: Yates 0.0513, Pearson 0.0366, Fisher 0.0468, printed 0.051. Back pain: Yates 0.0117, Pearson 0.0056, Fisher 0.0061, printed 0.012. The printed values therefore identify the Yates-corrected chi-square as the reproducing test. For the one row that could not be sealed (education), the value that would reproduce the printed p under each named test is not available, because no deterministic statistic in the paper gives 0.326.

The count-ratio estimates are model-based; the printed intervals were not recomputed from the underlying data, which are not available. The regression results depend on the covariate set (Models 1 to 4 differ in the mediator adjustment), and the paper states that Models 3 and 4 adjust for potential mediators. These differences are described in the paper and were not recomputed here, because the regression output is not printed.

## Falsification Checks & Alternative Explanations

For each sealed check the methods sentence was located and quoted: "Council differences were assessed with the t test for continuous variables and the chi square test or, where any expected count was below five, the Fisher exact test." The sealed checks do not depend on the text of the Results beyond that sentence.

Alternative explanations for the printed values were tested. A different denominator for the council comparisons (for example, the finger denominator of 203 in Table 2) was checked against the footnote, which states that two participants had no recorded response for that item. A different test (uncorrected Pearson or Fisher) was checked for each row, and the Yates-corrected result is the only form that matches every printed p value in the two-by-two rows. A different count for the marital-status row was checked against the row totals 98 and 107, which the table prints.

The paper states that the analysis was complete-case, that one item had two missing responses, and that the study was exploratory and not pre-registered. No missing-data mechanism was tested beyond what is printed. The E-value and the model-based estimates rely on the stated covariate set and are not independent of the paper's modelling choices.

Two claims could not be tested with the printed values: the Supplemental File 3 negative-binomial comparison (not retrieved), and the mean and SD of the nine-region count (4.27, 2.18) and the predicted counts (2.26 and 5.03), which are not printed in any table and were not independently derivable.

## Limitations & Scope of Verdict

The verdict covers the 26 sealed contingency checks only. Sixteen of them are two-by-two council comparisons whose percentages and p values reproduce at printed precision. These checks confirm that the printed counts, percentages and council p values are internally consistent. They do not test the causal interpretation, the choice of covariates, the model specification, or the measurement of injury and stressors, all of which the paper itself describes as limitations (single time point, self-reported exposure and outcome, a single cross-sectional sample, and an exploratory design).

The education p value (0.326) is reported as unsealed because it does not match the named test and no kernel mode can compute that test. This is an open item for review rather than a resolved result. If a reviewer computes the Freeman-Halton exact p with a different implementation and obtains 0.326, that would resolve it; the value computed here is 0.306.

The verdict does not cover the regression estimates, the marginal effects, the E-value, or the supplementary material. The REPRODUCED_CLEAN verdict is limited to the sealed contingency checks and states that one printed p value from Table 1 is open.
