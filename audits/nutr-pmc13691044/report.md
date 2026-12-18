# Audit Report: Cardiovascular-Related Mortality and Hospitalizations in Patients with Transthyretin Amyloid Cardiomyopathy Treated with Tafamidis: A Post Hoc Analysis of the Phase 3 ATTR-ACT and Long-Term Extension.

- Work ID: `nutr-pmc13691044`
- Track: `nutrition-epi`
- DOI: `10.1007/s40119-026-00470-8`
- PMCID: `PMC13691044`
- Journal: Cardiology and therapy

## Target Work & Canonical Source Anchors

This post hoc analysis reports cardiovascular-related events and cardiovascular-related mortality in patients with transthyretin amyloid cardiomyopathy who received tafamidis. The data come from the ATTR-ACT phase 3 trial and its open-label long-term extension (LTE). The analysed population is 176 patients randomized to tafamidis 80 mg and 177 randomized to placebo, of whom 121 and 114 had NYHA class I/II and 55 and 63 had NYHA class III at baseline. The article prints four tables and five figures.

The canonical anchors are the PubMed Central JATS XML for PMC13691044 (`pmc_pmc13691044`, SHA-256 c54429226cf2037f7c894e06ef7456fb89064749c8a76ccf52c517a717e61cd9) and the ClinicalTrials.gov records NCT01994889 and NCT02791230 (`ctgov_nct01994889`, `ctgov_nct02791230`). The funder is listed as Pfizer. The precheck found no retraction notices, no expression of concern and no prior public scrutiny in the sources it could reach.

## Audited Claims & Verbatim Quotes

The audit tested the printed numbers in the following sentences and table rows. Each quote below was extracted with `desk.py quote` and is verbatim from the JATS XML.

- Age 80 or older in the NYHA class I/II cohort: "aged ≥ 80 years (28.1%) compared with placebo (14.9%; p = 0.0142)" (check chk-1).
- Baseline counts and means by NYHA class (Table 1): "III 55 (31.3) 63 (35.6)" and "75.2 (7.2) 74.1 (6.7)" (checks chk-2 to chk-5).
- Overall CV-related events, month 24: HR 0.713 with 95% CI 0.524 to 0.970 and p 0.0310 (chk-6), from the row "0.713 [0.524, 0.970]" in Table 2.
- Overall CV-related events, month 90: HR 0.629 with 95% CI 0.491 to 0.806 and p 0.0002 (chk-7), from Table 2.
- NYHA class I/II CV-related mortality, month 24: HR 0.570 with 95% CI 0.295 to 1.103 and p 0.0954 (chk-8), from Table 3.

Two text statements were compared with the tables but not counted (see the falsification section). The Results sentence reads "remained significant up until month 90 (37%; HR 0.629 [95% CI 0.491-0.806; p = 0.002])", while Table 2 and the Discussion give p = 0.0002. The Results also state that hazard reduction in the NYHA class I/II events analysis was "relatively constant at approximately 54-56%".

## Deterministic Forensic Verification

Eight substantive checks were sealed. All eight returned REPRODUCED_CLEAN.

- chk-1, contingency: a 2x2 table of patients aged 80 or older by arm in the NYHA class I/II cohort (34 of 121 tafamidis; 17 of 114 placebo). The printed p = 0.0142 reproduces only as the uncorrected Pearson chi-square (chi2 = 6.007, p = 0.01425, derived). The Yates-corrected value is 0.0219 and the Fisher exact value is 0.0174. The paper does not name the test, so the uncorrected Pearson form is an assumption stated here.
- chk-2 and chk-3, denominator conservation: NYHA class rows sum to 176 for tafamidis (16 + 105 + 55) and to 177 for placebo (13 + 101 + 63). Both match the printed arm totals, and the printed percentages reproduce at one decimal.
- chk-4 and chk-5, subgroup weighted-mean conservation for age: the tafamidis arm gives an implied mean of 75.156 against a printed 75.2, and the placebo arm gives an implied mean of 74.025 against a printed 74.1. Both are within the rounding tolerance. The implied pooled SD ranges (7.19 to 7.29 for tafamidis, 6.65 to 6.76 for placebo) bracket the printed SDs of 7.2 and 6.7.
- chk-6 to chk-8, log-ratio CI midpoint and p-decision consistency: the three HR rows were checked for log-scale CI symmetry and for agreement between the CI and the printed p. None shows a decision contradiction.

Run counts. Beyond the eight sealed checks, the same arithmetic was run on the rest of the printed rows. This was done in scratch computation and only the sealed rows are counted as substantive.

- Partition rows: 14 count-sum rows were run (NYHA class overall for each arm, NYHA class I/II and III sub-cohort rows, NAC stage for each arm and for the I/II and III cohorts, sex, age categories and genotype for each arm). All 14 conserve to the printed arm or cohort totals. Two were sealed (chk-2, chk-3).
- Mean rows: 12 weighted-mean rows were run (age, NT-proBNP, KCCQ-OSS, eGFR, TTR concentration and 6MWT distance, each for both arms). All 12 pass the kernel's mean and pooled-SD conditions. Two were sealed (chk-4, chk-5). For NT-proBNP, KCCQ-OSS, eGFR and 6MWT the subgroup denominators are not printed; the arm sizes from Table 1 were used, and the identities hold with those sizes. The TTR rows use the printed n values (156 and 158 overall).
- Hazard ratio rows: all 28 HR rows in Tables 2 and 3 (14 overall, 14 NYHA class I/II, each endpoint at seven time points) were checked by hand for log-scale CI symmetry and for the implied Wald p. All 28 agree with the printed p within rounding. Three were sealed (chk-6 to chk-8).
- Printed incidence percentages: 56 printed percentages in Tables 2 and 3 were recomputed from the printed counts and the arm denominators (176, 177, 121, 114). All 56 reproduce at one decimal.
- Number needed to treat: all 28 NNT values in Tables 2 and 3 match the value obtained from the exact counts by taking the ceiling of the reciprocal of the absolute risk difference. Where the printed percentages alone are used, the overall CV-related mortality row at month 24 gives 13 rather than 12, which is a rounding effect and is not counted.

Rows that were not run. The multi-select medical-history rows in Table 1 (AF/AFL, IHD, stroke, COPD, diabetes) are not mutually exclusive and were excluded from conservation checks. The figures and the supplementary Table S1 were not used for any numeric check.

Derived values. The implied Wald p values, the uncorrected chi-square statistic, the weighted means, and the NNT values are derived by the audit arithmetic. The HR, CI, p and count values are printed in the paper. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts and HR confidence intervals to the kernel checks. Each printed value was treated as a rounded value with a half-unit bound (0.0005 for three-decimal HRs and CI limits, 0.05 for one-decimal means, 0.05 for one-decimal percentages).

For chk-6, perturbing the HR and both CI limits across their rounding bounds gives an implied Wald p between 0.03055 and 0.03206. The printed p of 0.0310 lies inside that range. For chk-8, the implied p ranges from 0.09371 to 0.09582, and the printed 0.0954 lies inside it. For chk-7, the implied p ranges from 0.00023 to 0.00026, which rounds to the printed 0.0002. The Results sentence that gives p = 0.002 for the same row lies outside this range by an order of magnitude; the value implied by the CI is 0.00025, which supports the table and not the sentence.

For chk-1, the printed p = 0.0142 falls inside the rounding interval of the uncorrected chi-square p (0.01425). A continuity-corrected test would give 0.0219, outside it.

For chk-4 and chk-5, the placebo arm age mean has the least slack. The implied weighted mean (74.025) lies 0.075 from the printed 74.1, against a kernel tolerance of 0.10 (twice the half-unit). Under the exact rounding bounds on the subgroup means, the feasible range is about 74.05 to 74.08, so the printed value is consistent but close to the edge.

## Falsification Checks & Alternative Explanations

Discrepancies recorded but not counted. Each of these is either a p-value mismatch that does not change the significance decision, or a prose summary that differs from the tables.

- Results p-value at month 90. The Results sentence gives p = 0.002 for HR 0.629 (overall CV-related events, month 90). Table 2 and the Discussion give p = 0.0002, and the CI-implied value is 0.00025. The significance decision is unchanged, so this is recorded here and not counted.
- Hazard reduction range. The Results state the NYHA class I/II CV-related event hazard reduction was "approximately 54-56%" over months 24 to 90. The printed HRs give reductions of 54.4% to 58.0%. The two time points at months 42 and 54 (HR 0.420) give 58%. This is a prose range that differs from the table and is not a kernel check; it is flagged for reviewer attention.
- Follow-up difference. The text says the median follow-up in the tafamidis arm was "approximately 24 months longer" in the overall and NYHA class I/II cohorts. Table 1 gives a difference of 24.3 months overall and 22.8 months for NYHA class I/II. This is within the word "approximately" and is not counted.
- Registry timing. The precheck notes that NCT01994889 was last updated 441 days after its primary completion date and NCT02791230 was updated 466 days after its primary completion date. Both registrations were first submitted before the start of their trials. These are dates from the registry record and are recorded here for context only.
- Citation integrity. The reference check returned HTTP 429 (rate limit) and did not run. References were not checked.

Alternative explanations. For chk-1 the test family is not stated, so the uncorrected Pearson chi-square is the only version that reproduces the printed p. This is recorded as an assumption, not as a confirmed test. For the HR rows the CI-implied p is a Wald-type value. The paper uses an LWYY model and a Cox model, which do not necessarily produce Wald p values that match the CI exactly, but the implied values agree with the printed p within rounding, so no alternative is needed to explain the printed numbers.

## Limitations & Scope of Verdict

The verdict covers only the recomputation of the printed numbers that the kernel can test. It does not evaluate the modelling choices, the post hoc design, or whether the analysis population is appropriate. The analysis is post hoc, and the paper states that its sample becomes small toward the end of the LTE.

The tables print cumulative counts over fixed denominators of 176, 177, 121 and 114. Censoring is not printed in the tables, so the incidence values are checked as printed counts over the arm totals rather than as Kaplan-Meier estimates. The Kaplan-Meier figures were not read and no value was taken from a figure.

For NT-proBNP, KCCQ-OSS, eGFR and 6MWT distance, the subgroup denominators are not printed in Table 1. The arm sizes were used, and the identities hold with them, but if any patients were missing for those variables the conservation result would not apply. The supplementary Table S1 was not analysed. The statistical test for the age comparison is not named in the paper, so chk-1 depends on the stated assumption.
