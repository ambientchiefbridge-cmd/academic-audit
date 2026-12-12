# Audit Report: Generating Practice-Based Evidence in the Use of Guideline-Recommended Combination Therapy for Secondary Prevention of Acute Myocardial Infarction.

- Work ID: `appl-pmc9680510`
- Track: `applied-econ`
- DOI: `10.3390/pharmacy10060147`
- PMCID: `PMC9680510`
- Journal: Pharmacy (Basel, Switzerland), 2022

## Target Work & Canonical Source Anchors

The target is an instrumental-variables analysis of Medicare fee-for-service beneficiaries hospitalized with acute myocardial infarction in 2007 or 2008. Patients were grouped by which of three secondary-prevention drug classes (beta-blockers, ACE inhibitors or ARBs, and statins) they had available within 30 days of discharge, giving eight combinations. The printed cohort is 124,695 patients. The reference group is guideline-recommended therapy (BB+AA+ST, n = 44,540). The outcomes are one-year overall survival, one-year cardiovascular-event-free survival and 90-day adverse events.

The canonical source is the PMC JATS XML (`pmc_pmc9680510`), recorded with its hash in the source snapshot. The article has five tables and two figures. The figures were not read as images. The supplementary files S1 to S3, which contain the covariate list, the abstraction details and the Tables S1 to S3, were not in the cache, so values the text attributes to them were not checked.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims.

1. The Table 1 cohort partition. The sample sizes for the eight combinations are printed as 16,807 (none), 12,104 (BB), 4,790 (AA), 4,768 (ST), 15,357 (BB+AA), 20,142 (BB+ST), 6,187 (AA+ST) and 44,540 (BB+AA+ST), with a total of 124,695. Each group's percentage of the full sample is printed to one decimal.
2. The Results drug-exposure shares. The text states "73.9% had a BB, 56.8% had an AA, and 60.7% had a ST" within 30 days of discharge.
3. The Table 3 coefficients. The one-year overall survival coefficient for BB alone is printed as −8.66 (SE 3.90, p = 0.026). The 90-day adverse event coefficient for BB+AA is printed as −6.10 (SE 2.28, p = 0.007). The one-year CVE-free survival coefficient for ST alone is printed as 0.89 (SE 7.21, p = 0.901).

The Methods state that "All models were estimated with robust standard errors" and that treatment variables were set to 1 when the drug was available within 30 days of discharge.

## Deterministic Forensic Verification

Five checks were run and each reproduced cleanly.

- Check 1 (`contingency`): the eight printed group sizes sum to 124,695, and each printed percentage of the full sample reproduces at one decimal.
- Check 2 (`contingency`): the beta-blocker and ACE/ARB shares in the Results reproduce from the Table 1 group sizes. The beta-blocker-any count is 92,143 (73.9 percent) and the ACE/ARB-any count is 70,874 (56.8 percent). These counts are derived by summing group sizes.
- Check 3 (`regression_consistency`): the BB one-year overall survival coefficient gives a derived two-sided p of 0.0264, inside the rounding range 0.0261 to 0.0267, which contains the printed 0.026.
- Check 4 (`regression_consistency`): the ST one-year CVE-free survival coefficient gives a derived p of 0.9018, inside the range 0.9011 to 0.9024, which contains the printed 0.901.
- Check 5 (`regression_consistency`): the BB+AA 90-day adverse-event coefficient gives a derived p of 0.0075, inside the range 0.0073 to 0.0076, which contains the printed 0.007.

Beyond the formal checks, the same z-test recomputation was applied by hand to all 21 coefficient and p-value pairs in Table 3. The derived p values fall within the printed rounding bounds for every pair (derived). The text states that 19 of the 21 estimates are negative; Table 3 contains 19 negative coefficients (derived by counting). The text states that first-stage F-statistics range from 29.0 to 34.5, which matches the seven printed F values (derived by inspection). The percent differences between the highest and lowest quintile in Table 2 are also consistent with the printed quintile means within rounding bounds (derived). The printed values are the quintile means, and the derived bounds range from 54.05 to 54.97 for the BB+AA+ST row and from 208.2 to 225.5 for the AA+ST row.

Values are labelled as printed (taken from tables or text), derived (computed here from printed values), or read off a figure (none). The Table 1 group-size counts are printed. The 92,143 and 70,874 totals, the z statistics, the derived p values and the quintile bounds are derived.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path followed. Printed group sizes feed the partition and share checks. The printed Table 3 coefficients and standard errors feed the normal-approximation p-value checks. The rounding half-widths were applied to each coefficient and standard error separately. At the printed precision, every p value in Table 3 is consistent with the derived range.

Sensitivity to rounding for the regression checks. For the BB one-year survival coefficient, the derived p ranges from 0.0261 to 0.0267 (derived). For the ST CVE-free coefficient, it ranges from 0.9011 to 0.9024 (derived). For the BB+AA adverse-event coefficient, it ranges from 0.0073 to 0.0076 (derived). A two-sided p value of 0.05 for the BB survival coefficient would require a standard error of about 4.42 (derived: 8.66 divided by 1.96), which lies outside the printed standard error of 3.90 plus or minus its rounding half-width.

Counterfactual values for the drug-share text. Summing the four Table 1 groups that contain a beta-blocker reproduces the printed 73.9 percent. Summing only the three groups that contain a beta-blocker other than the BB+AA group gives 76,786 patients, or 61.6 percent (derived), which does not match the printed figure, so the printed 73.9 percent depends on including the BB+AA group.

## Falsification Checks & Alternative Explanations

Each check cites the Methods statement that defines the variable or the model. The coefficient checks cite the statement that all models used robust standard errors. The normal approximation used here matches the paper's stated large-sample 2SLS framework, and no check relies on a distribution the paper does not name.

Alternative explanations for the agreement were considered. A reading error in the printed table would produce a mismatch, and none occurred. Agreement at the printed rounding does not establish that the robust standard errors were computed correctly, only that the printed p values agree with the printed coefficients and standard errors.

Text-level discrepancies noted but not counted as findings:

1. Catheterization rate. The Results state "Less than half (39.2%) underwent cardiac catheterization within 24 h of admission." Table 4 prints the same variable as 39.32 percent, which rounds to 39.3 at one decimal.
2. Catheterization window label. Table 4 labels the row "% cath w/in 24 h" and Table 5 labels the identical full-sample value 39.32 as "% cath w/in 48 h". The Results and Table 4 use 24 hours.
3. Comorbidity wording. The Results state "Almost half of the sample had two or more of the conditions listed in the Charlson Comorbidity Index." Table 1 prints 14.2 percent with two conditions and 28.0 percent with three or more, a total of 42.2 percent (derived).
4. Supplement-dependent values. The text attributes troponin, smoking, LDL, HDL and contraindication-component percentages to Tables S1 to S3, which were not available. These values were not checked.
5. Table 1 significance statements. The Results state that patients receiving more drugs were younger, healthier and had more severe AMI, "all p-value < 0.001". Table 1 prints no p values, so this statement cannot be checked from the printed tables.

## Limitations & Scope of Verdict

The audit covers the printed tables and text. The supplementary files were not in the cache, and the claims-based outcome models could not be re-estimated because the patient-level data are not available. The subgroup sizes behind the Table 4 and Table 5 means are not printed, so the full-sample means cannot be checked as weighted averages. The quintile checks used only the printed Table 2 summaries.

REPRODUCED_CLEAN means that five deterministic checks reproduced within the printed rounding. It does not evaluate the instrumental-variable identification argument, the exclusion restriction, the assumption that area treatment ratios are unrelated to outcomes, the interpretation of the tradeoff, or the causal claims in the Discussion. The text-level discrepancies above are recorded and not counted.
