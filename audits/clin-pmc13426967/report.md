# Audit Report: Association between COMISA and cardiovascular disease: Evidence from the TURKAPNE registry.

- Work ID: `clin-pmc13426967`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0354810`
- PMCID: `PMC13426967`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a cross-sectional registry analysis of baseline data from the TURKAPNE sleep apnea database, published in PloS one in 2026. Its canonical sources are the PMC JATS XML (`pmc_pmc13426967`, SHA-256 `b913baf4a875f3124d9f31abab8924ec5a5eeef855b220bc305b6341a1d1bb13`) and the ClinicalTrials.gov record NCT02784977 (`ctgov_nct02784977`, SHA-256 `5b359200c21e10036d16fbaa92caf104c32d5319d8dbb8f3347b1a952ef25a59`), both listed in the source snapshot.

The printed cohort is 12,715 adults referred for sleep evaluation, split into four mutually exclusive phenotypes: neither condition (n = 910), insomnia only (n = 388), OSA only (n = 8,142) and COMISA (n = 3,275). The printed CVD counts are 4,383 with CVD and 8,332 without. The paper reports a composite CVD outcome (hypertension, coronary artery disease, heart failure, atrial fibrillation and stroke) based on self-reported physician diagnoses. The paper has five tables and three figures. The figures (flowchart, sleep-phenotype distribution and forest plot) were not read as images, and no value in this audit was read off a figure.

## Audited Claims & Verbatim Quotes

The audit tested five claims that the text and tables state in numerical form.

1. The cohort and CVD counts. The Results state that "Overall, 4,383 patients had CVD and 8,332 did not." The Table 1 sleep-phenotype row for each group reads 169, 3.9 and 741, 8.9 for neither condition, 109, 2.5 and 279, 3.3 for insomnia only, 2721, 62.1 and 5421, 65.1 for OSA only, and 1384, 31.6 and 1891, 22.7 for COMISA (CVD positive group first, then CVD negative group, each with its printed percentage).
2. The sex distribution. Table 1 prints "Female/ male (n)" as 1597/2786 for the CVD group and 2406/5926 for the non-CVD group, with p < 0.001.
3. The adjusted association. The Results state "odds ratio 1.108, 95% confidence interval 1.006-1.220; p = 0.038", and the Methods describe the model as multivariable logistic regression reported as odds ratios.
4. The cohort age distribution. Table 1 prints age as 55.8 ± 10.7 for the CVD group and 47.2 ± 11.7 for the non-CVD group. The Results state "the mean age: 50.2 ± 12.1 years".
5. The cohort BMI distribution. Table 1 prints BMI as 33.1 ± 6.3 and 30.9 ± 5.8. The Results state "the mean BMI 31.7 ± 6.1 kg/m²".

## Deterministic Forensic Verification

Five deterministic checks were run and each reproduced cleanly.

- Check 1 (`contingency`): the 4 by 2 sleep-phenotype by CVD table reproduces the printed row totals and column totals. All eight printed column percentages round to the printed values at one decimal. The derived uncorrected chi-square is 200.77 and the p value is below 0.001, consistent with the printed p less than 0.001.
- Check 2 (`contingency`): the 2 by 2 sex by CVD table reproduces the group sizes of 4,383 and 8,332. The derived uncorrected chi-square is 76.09, and the Yates and Fisher p values are also below 0.001.
- Check 3 (`table_ratio_and_subgroup`, log-ratio CI midpoint): the printed OR of 1.108 lies at the log-scale midpoint of the CI (derived 1.1078). The derived Wald p is 0.0371 at the central values, and 0.0354 to 0.0389 across the rounding bounds, which contains the printed p of 0.038.
- Check 4 (`table_ratio_and_subgroup`, subgroup mean and SD conservation, age): pooling the two Table 1 rows gives a mean of 50.16 and an SD of 12.08 (both derived). The printed 50.2 and 12.1 are within the feasible ranges.
- Check 5 (`table_ratio_and_subgroup`, subgroup mean and SD conservation, BMI): pooling the two Table 1 rows gives a mean of 31.66 and an SD of 6.07 (both derived). The printed 31.7 and 6.1 are within the feasible ranges.

Values are labelled as printed (taken from the paper's text or tables), derived (computed in this audit from printed values), or read off a figure (none). Printed values are the cohort sizes, the Table 1 counts, percentages and means, the OR, CI and p value, and the Table 5 totals. Derived values are the chi-square statistics, the Wald p values, the pooled means and SDs, and the rounding ranges.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path the audit followed: the printed phenotype and sex counts feed the contingency recomputation, the printed OR and CI feed the log-scale test, and the subgroup means and SDs feed the pooling checks. No check was adjusted to fit a printed value.

Sensitivity to rounding. For the adjusted OR, the printed OR and both CI limits each carry a rounding half-width of 0.0005. Across all combinations of those bounds, the derived Wald p ranges from 0.0354 to 0.0389 (derived). The printed p of 0.038 is inside that range, so the printed p is consistent with the printed interval. For the pooled age SD, the feasible range is 12.014 to 12.141 (derived), so an SD outside that range, such as 12.0 or 12.2, would not reproduce from the two printed rows. For the pooled BMI SD, the feasible range is 6.010 to 6.125 (derived).

Table 5 sensitivity. Excluding participants classified as insomnia solely on the basis of hypnotic use moves 12 people from insomnia only to neither condition and 101 from COMISA to OSA only. The derived total reclassification is 113, which is 0.889 percent of 12,715 (derived). This matches the printed statement of 113 participants (0.9 percent). The Table 5 totals of 12,715 in both columns are consistent with the cohort.

Counterfactual values. A printed COMISA CVD prevalence of 42.3 percent corresponds to 1,384 of 3,275 (derived 42.26 percent). A printed non-COMISA prevalence of 31.8 percent corresponds to 2,999 of 9,440 (derived 31.77 percent). These are consistent with the printed values.

## Falsification Checks & Alternative Explanations

Each check carries the methods sentence that defines its test. The contingency checks use the Methods statement that group comparisons used the chi-square test for categorical variables. The OR check uses the statement that associations were evaluated by multivariable logistic regression with odds ratios and confidence intervals. The pooling checks use the statement that continuous variables were presented as mean and standard deviation.

Alternative explanations were considered for each result. The recomputed statistics agree with the printed ones. One alternative explanation for the small adjusted OR is that the composite CVD definition, which rests on self-reported physician diagnoses, contributes to the modest magnitude. The Discussion raises this possibility, and this audit does not test it.

Text-level discrepancies that were noted but not counted as findings:

1. Obesity threshold labels differ. Table 1 uses "Obesity (BMI > 30 kg/m2)" and Table 3 uses "Obesity (BMI>=30 kg/m2)".
2. Regression direction. The Abstract and Results describe CVD as associated with COMISA (COMISA is the modelled outcome). The Discussion states that "COMISA was associated with CVD with an adjusted odds ratio of 1.11". The Methods do not name the outcome variable or define the non-COMISA reference group, which contains three phenotypes.
3. Registration date. The text states that the first registration was posted on 03/10/2017. The ClinicalTrials.gov record shows a study first submit date of 2016-05-18, a first post date of 2016-05-27, and a start date of 2017-10-03. The printed date matches the start date only if read as day/month. The registered enrollment is an estimate of 10,000, while 12,715 were analysed.
4. Primary outcome wording. The registered primary outcome concerns AHI and ODI during REM and non-REM sleep in relation to self-reported diabetes and CVD. The paper's analysis centres on COMISA phenotype and CVD prevalence. A registry comparison using a paraphrase of the paper's aims returned a clean result, but that input was this auditor's construction, so the registry check was not counted.
5. Overlapping cohort. Reference 15 (Balcan et al., 2026) is titled as a cross-sectional analysis of 12,715 adults from the TURKAPNE cohort, with overlapping author names. The present paper cites references 14 and 15 for the design and baseline characteristics. No duplication is asserted in this audit.
6. Stroke direction. The text says stroke was consistently more common among COMISA participants. The printed Table 2 p value for stroke is 0.397, so the difference is not significant. The sentence describes direction only.

## Limitations & Scope of Verdict

The audit covers only the numbers printed in the article text and tables. It did not access the underlying TURKAPNE data, the supplementary PDFs (ethics approval and the human-participant checklist), or the registry history. The three figures were not read as images.

The paper reports means and SDs and percentages, but no t, F, or z statistics, so the Table 3 and Table 4 p values could not be recomputed with the nhst check. The contingency and pooling checks were run on the printed counts and summaries.

The REPRODUCED_CLEAN verdict means that five deterministic checks reproduced within the printed rounding. It does not evaluate the causal reading of the association, the regression specification, the choice of covariates, the outcome definition, or the registry discrepancies noted above. Those points are reported as text discrepancies and are not counted as findings.
