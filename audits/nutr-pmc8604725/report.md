# Audit Report: The SGLT2 inhibitor dapagliflozin in heart failure with preserved ejection fraction: a multicenter randomized trial.

- Work ID: `nutr-pmc8604725`
- Track: `nutrition-epi`
- DOI: `10.1038/s41591-021-01536-x`
- PMCID: `PMC8604725`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The paper reports PRESERVED-HF, a 12-week, double-blind, placebo-controlled, multicenter trial of dapagliflozin 10 mg once daily against placebo in chronic, symptomatic heart failure with preserved ejection fraction. The text reports 324 randomized patients, 162 per arm, enrolled at 26 United States sites.

Source anchors: the full-text JATS XML from PubMed Central (`pmc_pmc8604725`, SHA-256 `b8ec86d0f7b17452628fcc37a9179266b8854ee9cb69664952393fcb4c8a9282`) and the ClinicalTrials.gov record NCT03030235 (`ctgov_nct03030235`, SHA-256 `3e1c951afff255c358a5984c19e7083398ef959f257f5c32d14811d18246d501`). The registry record lists the primary outcome as KCCQ-CS from baseline to week 12 and an actual enrollment of 324. It was read for context only; no registry comparison is sealed in this bundle.

Supplementary Tables 1 to 5 and the extended data figures were not retrieved. Figure images were not used for any sealed value. Every sealed number comes from the three printed tables in the XML or from the Results text.

## Audited Claims & Verbatim Quotes

The audit covered the three printed tables and the Results, Methods and Abstract statements that restate them.

1. Table 1 (baseline characteristics, two arms of n = 162): count rows printed as "n (%)". Sealed as `chk-t1-baseline-counts`.
2. Table 3 (safety analyses, two arms of n = 162): printed as "n (%)" for patients with events. Sealed as `chk-t3-safety-counts`.
3. Results, Primary endpoint and responder analysis: "A numerically greater number of patients treated with dapagliflozin versus placebo had a 5-point or greater improvement in KCCQ-CS at 12 weeks (49.4 versus 38.2%". The same paragraph gives the primary-endpoint denominator as "152 (93.8%) in the dapagliflozin group". Sealed as `chk-kccq-cs-responder-n152`.
4. Methods, Statistical analysis: "The unadjusted proportion of patients achieving ≥5-point improvement in KCCQ-CS and -OS at 12 weeks was calculated". This sentence defines the responder percentages as unadjusted.
5. Results, Safety outcomes: "One death occurred in the dapagliflozin group and two in the placebo group". Table 3 prints 1 and 2 all-cause deaths, which matches.

## Deterministic Forensic Verification

Three checks were sealed.

`chk-t1-baseline-counts` (contingency) covers 17 count rows of Table 1, 34 cells. Every printed percentage equals the printed count divided by 162, rounded to the printed decimals. The rows are not a partition and no total is printed, so no sum was tested.

`chk-t3-safety-counts` (contingency) covers the 12 count rows of Table 3, 24 cells. All 24 printed percentages reproduce on 162. The rows overlap, so no total was tested.

`chk-kccq-cs-responder-n152` (grim) tests the printed 49.4% against the dapagliflozin denominator of 152 from the Primary endpoint paragraph. The printed value cannot be produced. The integer counts give 75/152 = 49.34% and 76/152 = 50.00%, and no integer count rounds to 49.4% at one decimal. The check is a FINDING_CONFIRMED discrepancy, provisional under the rerun rule. Severity tier: tier3_minor_rounding. Headline impact: does_not_affect_headline, because the responder percentage belongs to a supportive analysis and the primary result is the adjusted continuous score in Table 2.

Row accounting. Table 1 count rows run: 19 (38 cells). Sealed: 17 rows (34 cells). Unsealed: the two race rows (4 cells), listed below. Table 3 rows run: 12 (24 cells), all sealed. Responder percentages run: four (49.4, 38.2, 45.4 and 34.9). One is sealed. The other three reproduce on n = 152 by hand (58/152, 69/152 and 53/152) and were not sealed, because passing grim values are not counted. Text counts run by hand and reproduced: 304 patients with a primary-endpoint value (152 per arm, 93.8%); 291 six-minute-walk patients (148 and 143, 91.4% and 88.3%, 89.8% overall); nine HF hospitalization or urgent visit events per arm (5.6%); and the 8.2% six-minute-walk change, derived as 20.1 divided by 244.4.

Not sealed, with reasons:

- Table 1 race rows. White is printed as 108 (67.1%) and 109 (69.0%), and African American as 50 (31.1%) and 47 (29.7%). Each percentage reproduces only on an unprinted denominator: 161 for dapagliflozin (108/161 = 67.08%, 50/161 = 31.06%) and 158 for placebo (109/158 = 68.99%, 47/158 = 29.75%). The block has no printed total and no missing-data count, so these are unanswered items and are listed as unsealed.
- Table 1 NYHA class. Dapagliflozin prints 96 (class II) and 65 (class III/IV), a sum of 161, while the percentages use 162. This is a block that a patient can leave unanswered, with no missing count printed. Listed as unsealed.
- Discussion, women. The Discussion gives "58 versus 43 and 45%" for PRESERVED-HF. The Results give 57%, and Table 1 gives 92 + 92 = 184 women of 324 (56.8%). A 58% share needs 187 to 189 women. At integer precision the two printed text values differ by one point, which is within the two-half-unit tolerance of a claim comparison, so no kernel failure is sealed. Listed as an unsealed text-level difference.
- Results, discontinuation. Dapagliflozin: 162 - 15 - 1 death = 146, matching the printed figure. Placebo: 162 - 13 - 2 deaths - 2 patients without adherence data = 145, matching the printed figure. The Figure 1 footnote gives the two missing placebo adherence records. The paper therefore explains the gap, and it is not counted.
- Table 2, KCCQ-OS. Means 68.9 and 64.5 differ by 4.4, while the printed difference is 4.5. The interval midpoint is 4.45, and the rounding range of the difference is 4.3 to 4.5. Inside rounding; not a finding. The printed P of 0.009 matches the midpoint estimate (derived 0.009).
- Table 2, systolic blood pressure. The interval midpoint is -0.55 and the interval width gives an approximate standard error of 1.96. The implied two-sided P is about 0.780, matching the printed value. Printed effect -0.6 is the rounded midpoint. Inside rounding.
- Table 2, weight. The interval midpoint is -0.715 with width 1.41. Across rounding bounds the implied two-sided P ranges from about 0.044 to 0.050. The printed 0.046 is inside that range.
- Table 2, NTproBNP and BNP ratios. These are ratio-scale intervals from a gamma model with log link. The printed P values lie inside the rounding range. No kernel check is applicable without the model inputs.
- Table 2 primary effect and P values. Only intervals and P values are printed, with no standard error or t statistic. Only interval containment could be tested, and that is not counted.
- Responder odds ratios (1.64 and 1.73) and the 49.4 and 38.2 counts under the adjusted model. These depend on Supplementary Table 1, which was not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed responder value, the printed 49.4% at one decimal means a true proportion from 49.35% to 49.45%. At n = 152 that corresponds to counts from 75.01 to 75.17, so no integer count lies inside it. This bound is derived, not printed. The nearest possible counts are 75 (49.34%, a gap of 0.058 percentage points) and 76 (50.00%, a gap of 0.56 points). The gap of 0.058 is larger than the half-unit of 0.05 at one decimal, so it is outside rounding.

Sensitivity to the denominator: no single denominator between 140 and 200 reproduces all four printed responder values. Denominator 162 gives 80/162 = 49.38% for dapagliflozin, but the placebo and KCCQ-OS values do not reproduce on it. Denominator 152 reproduces 38.2%, 45.4% and 34.9% (58, 69 and 53 patients) but not 49.4%. This derived search shows that the printed 49.4% is the only value in the paragraph that does not sit on the same denominator as its neighbours.

The mechanism therefore looks like a single printed value that does not match the paper's own denominator. The text does not show whether the percentage, the denominator, or a supplementary count is the printed value that is off. That choice cannot be made from the paper alone, and the sealed finding does not choose it.

## Falsification Checks & Alternative Explanations

The sealed responder discrepancy is provisional. The benign alternatives below were rerun or checked against the text.

1. Denominator 162, the randomized count. This reproduces 49.4% but not the other responder values. The Methods state that patients without evaluable follow-up data for an outcome are excluded from its analysis, and a patient without a 12-week KCCQ-CS value cannot be a responder. Rejected on the paper's own exclusion statement.
2. Other denominators. Between 100 and 164, only 154, 156, 158, 160, 162 and 164 can print 49.4% (derived), and none of these six reproduces 38.2%, 45.4% or 34.9%. No denominator from 100 to 153 can print 49.4%, so a smaller analysis sample with further missing values does not explain it either.
3. Rounding convention. 75/152 is 49.34%, which is not a tie, so half-up and half-even rounding both give 49.3. The discrepancy does not depend on the rounding rule.
4. Adjusted rather than unadjusted proportion. The Methods say the responder proportions are unadjusted, and no adjusted count is printed. Not an alternative under the paper's stated method.
5. Supplementary Table 1 may print different counts for these responder proportions. It was not retrieved, so this cannot be tested here. This is the one alternative the paper does not rule out, and it is the reason the finding stays provisional.

Other sealed checks. The Table 1 and Table 3 checks use the printed denominators of 162 stated in the column headers. The Methods state that safety outcomes were assessed with descriptive statistics and that no P values were calculated, so no test is applied to Table 3. No alternative denominator was needed for any sealed Table 1 or Table 3 row, because every printed percentage reproduces on 162.

Explained or non-findings: the race rows and NYHA block (unanswered items, see the list above), the discontinuation completer counts (Figure 1 footnote), the KCCQ-OS mean difference and the SBP and weight P values (rounding), and the NTproBNP and BNP ratios (log-scale intervals with no printed standard errors).

## Limitations & Scope of Verdict

The verdict covers the three sealed checks: two count-table contingency checks that reproduce, and one responder percentage that does not reproduce at its stated denominator. It does not cover the ANCOVA model for the primary endpoint with restricted cubic splines, the subgroup analyses (shown only in Figure 2d), the adjusted odds ratios, the Table 2 P values (no standard errors printed), or the sample size calculation. The sample size statement (82% power for a 4.7-point difference with standard deviation 13.7) does not state the test or attrition method in enough detail to reproduce, so it was not checked.

Supplementary Tables 1 to 5 were not retrieved, and the figure images were not used. Their counts may explain the responder discrepancy, and this audit cannot exclude that. The verdict is provisional for that discrepancy only. The headline primary result, the adjusted 5.8-point KCCQ-CS difference, was not tested by a sealed kernel check, because its standard error is not printed.
