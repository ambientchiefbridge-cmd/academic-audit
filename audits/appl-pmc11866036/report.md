# Audit Report: Endoscopic transpapillary gallbladder stenting vs percutaneous cholecystostomy for managing acute cholecystitis: Nationwide propensity score study.

- Work ID: `appl-pmc11866036`
- Track: `applied-econ`
- DOI: `10.1055/a-2521-0084`
- PMCID: `PMC11866036`
- Journal: Endoscopy International Open (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc11866036` (`jats_xml`): the cached full-text JATS article, PMC11866036 (`.desk` cache). The JATS file is the source for every quotation and number in this bundle. The title in the JATS matches the title on the work record.

The study is a retrospective cohort from the Nationwide Readmissions Database (NRD) for 2016 to 2019. It compares 3,592 patients who underwent ERCP-guided gallbladder drainage with 80,372 patients who underwent percutaneous cholecystostomy for acute cholecystitis. The outcomes are 30-day readmission, index-admission mortality and in-hospital adverse events. The Methods state that all analyses accounted for the complex sampling design and weighting of the NRD, and that a propensity-matched sensitivity analysis was run. Tables 1 and 2 are the two printed tables. The figures are forest plots and Kaplan-Meier curves; their values were not read from the images. The supplement (Supplementary Table 1 and Supplementary Figures 1 and 2) was not retrieved.

## Audited Claims & Verbatim Quotes

The abstract states: "During the study period, 3,592 patients (average age 63.0 years) underwent endoscopic drainage, whereas 80,372 patients (average 70.8 years) underwent Interventional Radiology drainage." The Results text gives the same group's mean age as "mean age 70.97 vs. 63.01 years," and Table 1 prints "Mean age 63.01 (62.07 to 63.96) 70.97 (70.76 to 71.17)." The abstract value of 70.8 disagrees with both. This is sealed as chk-01 (CLAIM_CONSISTENCY_MISMATCH, matched comparison).

The Results text on readmission causes states "Acute biliary pancreatitis was responsible for 0.28% of ERCP readmissions" and "Choledocholithiasis led to readmission in 0.56% of ERCP cases," with 0.24% and 0.48% for PTC. Table 2 prints other values for all four cells. These are sealed as chk-02 to chk-05.

The headline claims are an adjusted hazard ratio of 1.47 (95% CI 1.27 to 1.71; P < 0.001) for 30-day readmission, and a readmission rate of 2.72% vs 0.86% for cholecystitis (P < 0.005). Both agree with Table 2 at printed precision (2.72% and 0.86% match the table row exactly). The Cox risk of 3.41-fold (95% CI 1.99 to 5.84) is also in the abstract. The Results text states "ERCP-guided drainage was associated with substantially lower 30-day readmission rates compared with PTC (12.76% vs. 20.67%, P < 0.001)," and Table 2 prints the same values.

## Deterministic Forensic Verification

Mean age. Check chk-01 compares the abstract's 70.8 years (one decimal, tolerance 0.05) with Table 1's 70.97 years (two decimals, tolerance 0.005) for the same population and endpoint. The two values differ by 0.17 years. The combined half-unit tolerance is 0.055, so the pair fails. Both sides are unadjusted descriptive means for the same 80,372 patients. This check carries two locators: the abstract sentence (primary) and the Table 1 mean-age row (additional).

Hand checks, not sealed. Each reported ratio was checked against its printed confidence interval. For the adjusted hazard ratio 1.47 (1.27 to 1.71), the geometric midpoint of the interval is 1.474, and the standard error on the log scale is 0.0759, which gives z = 5.08 and a two-sided P below 0.001. For the adjusted odds ratio 2.20 (1.51 to 3.20), the geometric midpoint is 2.198 and z = 4.12, consistent with P < 0.001. For the Cox risk 3.41 (1.99 to 5.84), the geometric midpoint is 3.409 and z = 4.47. All three agree with their printed P values. These ratios come from weighted models, so they are not deterministic without the weights and covariates, and none is sealed.

Percentages. Table 1 has eight mutually exclusive categorical blocks with percentages and no counts (sex, insurance, income quartile, bed size, teaching status, rurality, weekend admission, patient location), and Table 2 has 14 secondary-outcome rows with percentages and P values. Each of the eight Table 1 blocks sums to 100 within rounding (for example, ERCP insurance: 56.27 + 12.57 + 26.81 + 4.34 = 99.99). The comorbidity rows are not mutually exclusive and were not summed. Because the Methods state that the estimates are weighted, the printed totals (3,592 and 80,372) are not weighted counts, and no GRIM-style denominator test applies. As one illustration, 2.50% of 3,592 would need the count 90, which gives 2.506%, not 2.50%, so the printed value is consistent only with a different weighted denominator. That is a weighting question, not a finding.

Text against Table 2, readmission causes (chk-02 to chk-05). The Results paragraph gives pancreatitis readmission as 0.28% for ERCP (95% CI 0.13 to 0.64) and 0.24% for percutaneous drainage, PTC (95% CI 0.19 to 0.29). Table 2 prints 0.24% and 0.30%. The paragraph gives choledocholithiasis as 0.56% for ERCP (95% CI 0.32 to 1.00) and 0.48% for PTC (95% CI 0.41 to 0.57). Table 2 prints 0.48% and 0.60%. The gaps are 0.04, 0.06, 0.08 and 0.12 percentage points against a combined tolerance of 0.01, so all four comparisons fail. The ERCP values in Table 2 (0.24% and 0.48%) equal the PTC values in the text, and the two PTC values in Table 2 lie outside the PTC intervals in the text. In the text ERCP has the higher rate for both causes; in Table 2 PTC does.

Cholecystitis readmission. The same paragraph gives 1.06% (ERCP) and 3.53% (PTC), where Table 2 prints 0.86% and 2.72%. A later paragraph identifies 1.06% and 3.53% as the propensity-matched results, so this difference is explained and is not sealed.

Composite biliary readmission. Table 2 prints 2.78% vs 3.62% with P = 0.771. The printed intervals (2.10 to 3.68 and 3.42 to 3.83) suggest a smaller P on a Wald approximation, but the paper does not state the test or the design effects behind this P, so it is not sealed.

Formatting. The Table 2 cholangitis value for ERCP is printed as "1,16%" (a comma in place of the decimal point). The Results text gives 1.16% with CI 0.72 to 1.89. The comma cannot be bound to a numeric input, so the row is listed as unsealed.

Counts. Five claim_consistency comparisons are sealed, and all five fail. The Table 1 and Table 2 percentage blocks are reported above and in the examination inventory with their reasons.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the mean-age comparison. For the printed value 70.97 to produce 70.8 in the abstract, the abstract would need a different summary. Rounding 70.97 to one decimal gives 71.0, and truncating gives 70.9, so neither standard rounding convention produces 70.8. The smallest change that would reconcile the two is a difference of about 0.16 years in the abstract, which is larger than any printed rounding tolerance. These values are computed from the printed numbers.

For the readmission-cause pairs, the counterfactual is a change in cohort. If the text values came from the matched analysis, Table 2 would not be the comparator. The printed intervals do not fit that reading. The matched PTC rate for cholecystitis, 3.53%, has an interval 3.42 points wide (2.20 to 5.62). The full-cohort PTC composite rate, 3.62%, has an interval 0.41 points wide (3.42 to 3.83). The PTC intervals for pancreatitis and choledocholithiasis are 0.10 and 0.16 points wide, which fits the full cohort. The paper does not show whether the text or Table 2 holds the correct values.

## Falsification Checks & Alternative Explanations

For chk-01, the alternatives were: (a) a different summary statistic in the abstract, (b) a rounding or transcription error, and (c) a different weighting or population. The abstract states no different definition, weighting or subgroup. The Results text and Table 1 agree with each other at 70.97. A transcription error in the abstract is the most direct reading, but the paper does not say so. The cohort description (80,372 patients with percutaneous cholecystostomy) is the same in the abstract and in Table 1, so the population is the same under every reading the paper supports.

For the readmission-cause pairs, the alternative that the paragraph uses the matched cohort for every cause was considered. The cholecystitis figures in that paragraph (1.06% and 3.53%) are matched values. The composite rates (2.78% and 3.62%) and the cholangitis rates (1.16% and 0.36%) in the same paragraph equal Table 2, which is the full cohort, and the narrow PTC intervals also fit the full cohort. The matched-cohort reading therefore does not explain the four pairs.

## Limitations & Scope of Verdict

The audit is limited to the printed tables, the abstract and the Results and Discussion text in the cached JATS XML. The figures were not read from images. The Cox and logistic models are weighted and their covariates are not printed, so the hazard ratio and odds ratio were checked only for internal consistency with their intervals and P values. The supplement was not retrieved.

The verdict is FINDING_CONFIRMED on five sealed claim_consistency mismatches: mean age (abstract vs Table 1) and four readmission-cause rates (Results text vs Table 2). Severity tier 2 (table arithmetic) is assigned because no rounding convention explains the gaps. The headline impact is recorded as does_not_affect_headline: the readmission rates, the adjusted hazard ratio and the mortality percentages in the abstract reproduce at printed precision. The sealed findings concern the descriptive age of the comparison group and two secondary readmission causes, not the primary comparison. The report makes no statement about the causal interpretation of the comparison or the clinical choice between the two procedures.
