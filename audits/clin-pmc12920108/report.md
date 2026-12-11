# Audit Report: Implementation and effectiveness of a care process to prioritize weight management in primary care: a stepped-wedge cluster-randomized trial.

- Work ID: `clin-pmc12920108`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-04051-5`
- PMCID: `PMC12920108`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12920108` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12920108&retmode=xml` (SHA-256: `e0ae87934bae242eda230e4916906e6c61c7bd1b7c7c3776d9bb93b88018261f`)
- `ctgov_nct04678752` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04678752` (SHA-256: `203ace641e4f7f75cbeb0de4f1037b1455610ba370dfdb736a8953b61ea7c737`)

The paper reports PATHWEIGH, a stepped-wedge cluster-randomized pragmatic trial in 56 primary care clinics in one Colorado health system. Clinics were randomized into three clusters, and data capture ran from 17 March 2020 to 16 March 2024. The analysis population was 274,182 adults with BMI of at least 25 kg/m2 (printed). Of these, 189,227 were first weighed during usual care and 84,955 during the intervention (printed). The derived sum, 189,227 + 84,955, equals 274,182. Table 1 partitions the never-received-care group into 103,240 patients seen in both phases, 35,505 seen only in usual care, and 66,055 seen only in the intervention (printed). The derived sum of the first two, 103,240 + 35,505 = 138,745, matches the printed first-weight count for usual care. The registry record gives a start date of 2020-03-17 (actual), a first submission date of 2020-11-24, and an estimated enrollment of 100,000 (printed).

## Audited Claims & Verbatim Quotes

Claim A, Table 1 (sex, never-received-care group). The verbatim row reads "Sex Female 51,692 (50.1%) 18,699 (52.7%) 34,140 (51.7%)", with the usual-care column first and the intervention column second.

Claim B, Table 2 (anti-obesity medication referrals). The verbatim row reads "Anti-obesity medications 506 (0.5%) 245 (0.7%) 579 (0.9%) 2,704 (6.1%) 548 (8.7%) 2,799 (14.8%)". The Results text gives the range "8.7-14.8%" for the same contrast.

Claim C, Results (intervention effect). The verbatim text reads "was 0.35 kg (95% CI: 0.30 kg, 0.40 kg) lower at 6 months (P < 0.001)" for patients with an initial visit in usual care who received weight-related care.

Claim D, coprimary outcomes. The Methods read "Two coprimary outcomes were specified: (1) change in patient weight trajectories over the 6 months after the initial weight measured in the usual care and intervention phases and (2) change in patient weight maintenance." The registry lists two primary outcomes with matching wording, one for 0 to 6 months and one for 6 to 18 months.

Unresolved statements (not counted as checks). The Results report chi-square statistics for Table 2 referrals: chi2(1) = 8.38 for the wellness clinic, 7.22 for bariatric surgery, and 107.77 for anti-obesity medications. The wellness and bariatric intervals are printed as "(5.9%, 4.9%)" and "(0.6%, 0.08%)", with the lower bound above the upper bound.

## Deterministic Forensic Verification

Four checks were run. Two `contingency` checks test the printed column percentages in Tables 1 and 2 against their printed counts and column totals, and both reproduced. One `regression_consistency` check tests the 0.35 kg estimate against its printed 95% interval, and it reproduced. One `registry_diff` check compares the published coprimary outcomes with the ClinicalTrials.gov record, and the outcome wording and time frames reproduced. Two further registry items were examined and are not counted: the analyzed count of 274,182 against the registered enrollment of 100,000, which the registry marks as ESTIMATED (ratio 2.74, derived), and the registration date of 2020-11-24, which is 252 days (derived) after the registry start date of 2020-03-17. The paper does not discuss either item. Both admit plausible benign readings, set out below, so neither is treated as a finding, and the overall verdict is REPRODUCED_CLEAN for the four counted checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The schematic above shows the design described in the Methods, with the registry comparison marked by a dashed line. Its counts are printed values.

Percentage rounding. The female percentages reproduce at one decimal. For usual care, 18,699 / 35,505 = 52.67 percent (derived), which rounds to the printed 52.7. For intervention, 34,140 / 66,055 = 51.68 percent (derived), which rounds to the printed 51.7. The anti-obesity percentages also reproduce: 548 / 6,267 = 8.74 percent and 2,799 / 18,900 = 14.81 percent (both derived).

Interval-implied standard error. The printed 0.35 kg estimate with interval 0.30 to 0.40 implies a standard error of (0.40 - 0.30) / (2 x 1.96) = 0.0255 (derived), a z value of 13.7 (derived), and a two-sided normal p value far below 0.001 (derived). Rounding each printed bound by up to 0.005 gives standard errors between 0.0230 and 0.0281 (derived), and the corresponding z values lie between 12.3 and 15.5 (derived). The printed P less than 0.001 therefore holds under the rounding tolerance.

Edge case in the total. The ITT period differences are printed as 0.29 kg and 0.28 kg, with a total of 0.58 kg. Their sum is 0.57 kg (derived). The rounding tolerance on the components gives a sum between 0.56 and 0.58, so the printed total sits at the upper edge of what the components allow. This is reported and not counted as a discrepancy.

Registry counterfactual. If the paper stated the registered estimate and the EHR-based analysis basis, or the registration date and its relation to the start of the intervention, the two uncounted registry items would not be unexplained. The registration date (2020-11-24) precedes the intervention start stated as March 2021 by about three months (derived from the stated month), so the registration preceded the intervention phase.

## Falsification Checks & Alternative Explanations

Enrollment comparison. The registry enrollment of 100,000 is marked ESTIMATED. The paper states that no patient was recruited and that care was delivered through the EHR under a consent waiver, so the registry enrollment field may describe a planning estimate of a different unit than the EHR-based analysis population. This is a plausible benign explanation. It is not confirmed by the text, and the paper does not state it.

Registration timing. The registry start date (2020-03-17, actual) equals the paper's data-capture start, and the paper says it was unknown whether patients had received care before that date. The registration date falls about eight months after that start but before the stated intervention start. Whether the registry start date is the trial start, the data-capture start, or the usual-care observation start is not stated. This is a plausible benign explanation.

Chi-square statistics. Each printed chi-square value was recomputed from the Table 2 counts, using usual-care and intervention columns for the never-received and received-care groups, pooled sets of those columns, and both Yates-corrected and uncorrected forms. None reproduced 8.38, 7.22, or 107.77 at the printed precision. The Methods do not state the population, unit, or model for these tests, so a benign explanation remains open. These statistics are not counted as a finding.

Interval order and subgroup percentages. The wellness and bariatric intervals are printed with the lower bound above the upper bound. The text gives 67% and 62% for commercial insurance among patients who did and did not receive care, while Table 1 gives 64.1% and 57.8% for the same contrast in the both-phases columns. The text gives 51% for women in the never-received group, while Table 1 prints 50.1%. These may reflect different denominators. They are reported as printed.

Amendment search. The paper states that the full protocol was published. No amendment, version history, or pre-completion snapshot was available, so post-completion edits to the registry record were not checked.

## Limitations & Scope of Verdict

The verdict covers four counted checks. The enrollment and registration-timing items were compared with a cached registry record and are not counted, because the registered enrollment is an estimate for an EHR-based design without recruited participants and the registration preceded the stated intervention start. A reader who weighs those items differently should note that the registry record has no cached version history. It does not re-estimate the mixed or piecewise linear models, the generalized estimating equation logistic model, or the counterfactual analyses. Patient-level EHR data were not available, so the weight trajectories were not reconstructed. The Extended Data tables were not recomputed. The chi-square statements and the interval-order issue remain unresolved. The result does not establish the trial's effect size or its suitability for population-level inference.
