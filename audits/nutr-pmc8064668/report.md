# Audit Report: COVID-19 vaccine coverage in health-care workers in England and effectiveness of BNT162b2 mRNA vaccine against infection (SIREN): a prospective, multicentre, cohort study

- Work ID: `nutr-pmc8064668`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00790-x`
- PMCID: `PMC8064668`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an interim analysis of the SIREN prospective cohort study published in The Lancet in 2021 evaluating COVID-19 vaccine coverage and BNT162b2 vaccine effectiveness among 23 324 UK health-care workers across 104 sites in England (DOI 10.1016/s0140-6736(21)00790-x, PMCID PMC8064668). The canonical anchor is the PubMed Central JATS full text (`pmc_pmc8064668`), whose SHA-256 digest is recorded in `source_snapshot.json`. The paper notes prospective registration of the SIREN observational cohort study with ISRCTN (`ISRCTN11041050`).

The JATS file contains two tables (Table 1 for vaccine coverage and multivariable logistic regression odds ratios; Table 2 for person-time, PCR-positive counts, incidence densities, and hazard ratios) and two figures. No figure image was inspected for numerical extraction.

## Audited Claims & Verbatim Quotes

The audited claims cover Table 1 counts, percentages, and adjusted odds ratios for previous COVID-19 infection and gender, together with Table 2 person-time and PCR-positive event conservation between the full cohort and the negative and positive subcohorts. All quotes are verified in the JATS XML.

Table 1 reports "Previous COVID-19 infection * Negative 1405 (9·3%) 13 716 (90·7%)" and "Positive 1278 (15·6%) 6925 (84·4%)" with adjusted OR "0·59 (0·54-0·64)", and "Gender Male 333 (9·2%) 3270 (90·8%)", "Female 2346 (11·9%) 17 346 (88·1%)" with adjusted OR "0·72 (0·63-0·82)", and "Other 4 (13·8%) 25 (86·2%)". Table 2 reports unvaccinated follow-up as "Full cohort Unvaccinated 710 587 977", "Negative cohort Unvaccinated 442 605 902", and "Positive cohort Unvaccinated 267 982 75".

## Deterministic Forensic Verification

Six deterministic checks were run on Table 1 and Table 2.

1. `chk-t1-cohort-coverage` (contingency). Prior-infection counts sum to 1405 + 13 716 = 15 121 (negative cohort) and 1278 + 6925 = 8203 (positive cohort), totalling 23 324 participants. All four printed percentages (9.3%, 90.7%, 15.6%, 84.4%) reproduce at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-gender-coverage` (contingency). Gender counts sum to 333 + 3270 = 3603 (male), 2346 + 17 346 = 19 692 (female), and 4 + 25 = 29 (other), totalling 23 324 participants. All six printed percentages (9.2%, 90.8%, 11.9%, 88.1%, 13.8%, 86.2%) reproduce at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-aor-female` (table_ratio_and_subgroup). The geometric midpoint of the 95% CI bounds (0.63 and 0.82) for female gender adjusted odds ratio is 0.7187, matching the printed 0.72 at two decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-aor-positive` (table_ratio_and_subgroup). The geometric midpoint of 0.54 and 0.64 for positive-cohort adjusted odds ratio is 0.5879, matching the printed 0.59 at two decimals. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-unvacc-person-time` (supplement_conservation). Unvaccinated person-days in the negative (442 605) and positive (267 982) cohorts sum to 710 587, matching the full-cohort unvaccinated follow-up. Verdict: REPRODUCED_CLEAN.
6. `chk-t2-unvacc-pcr-pos` (supplement_conservation). Unvaccinated PCR-positive infections in the negative (902) and positive (75) cohorts sum to 977, matching the full-cohort count. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram maps the three classes of deterministic verification applied to Tables 1 and 2. For the Table 1 adjusted odds ratios, bound rounding gives geometric-midpoint intervals of 0.713 to 0.725 around 0.72 and 0.582 to 0.594 around 0.59, placing both printed point estimates inside their feasible ranges.

Across all remaining Table 1 demographic and occupational strata, unvaccinated plus vaccinated counts sum to 23 324 (2683 unvaccinated plus 20 641 vaccinated) and all printed percentages match one-decimal rounding. In Table 2, post-interval vaccinated person-days and PCR-positive counts also conserve between the stratified and full cohorts (Dose 1: 59 748 + 27 530 = 87 278 days and 66 + 5 = 71 events; Dose 2: 14 746 + 6232 = 20 978 days and 8 + 1 = 9 events).

## Falsification Checks & Alternative Explanations

We examined the Table 2 hazard ratios and 95% confidence intervals (for example, full-cohort Dose 1 adjusted HR 0.30, 95% CI 0.15-0.45, and Dose 2 adjusted HR 0.15, 95% CI 0.04-0.26). Unlike Table 1 logistic-regression ORs, the Table 2 HRs are symmetric on the linear scale and correspond exactly to 1 minus the vaccine effectiveness estimates and CIs printed in the Abstract and Results (70% [95% CI 55-85] and 85% [74-96]). The Statistical analysis section states that post-interval hazard ratios were calculated "using a weighted average method" in Stata with VE defined as 1 minus adjusted HR, explaining linear-scale delta-method symmetry around the weighted average without indicating an error.

Because SIREN is an observational cohort study registered prospectively on ISRCTN (`ISRCTN11041050`), retrospective-registration flags do not apply.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is restricted to the six Table 1 and Table 2 checks listed above. Individual-level linked NHS testing and immunization records, random-effects Stata outputs, and the online appendix were not part of the JATS source and were not re-executed.
