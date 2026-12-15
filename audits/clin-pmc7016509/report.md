# Audit Report: clin-pmc7016509

## Plain-language summary

This audit examined statistical reporting and trial registration alignment for the ROCSS multicentre randomised controlled trial comparing prophylactic biological mesh reinforcement against standard closure of a stoma site (DOI 10.1016/S0140-6736(19)32637-6, PMC7016509). Four deterministic checks verified the 2-year primary clinical hernia relative risk, the 12-month radiological hernia relative risk, the baseline sex distribution across treatment groups, and alignment with the ClinicalTrials.gov record NCT02238964. All tested counts, percentages, confidence intervals, p values, and primary endpoint specifications reproduced cleanly.

## Target Work & Canonical Source Anchors

The publication reports 790 patients randomly assigned between Nov 28, 2012, and Nov 11, 2015, across 37 hospitals to biological mesh reinforcement (n=394) or standard stoma closure (n=396). Primary evaluation occurred at 2 years post-randomisation for clinically detectable parastomal hernia, analysed via log-binomial regression adjusted for minimisation variables. We audited the cached Europe PMC JATS XML full text and the ClinicalTrials.gov API v2 record NCT02238964. Verification focused on reported contingency table margins, published adjusted relative risk intervals and Wald consistency, and prospective registration details.

## Audited Claims & Verbatim Quotes

From Table 1, baseline sex counts were male 263 (67%) vs 251 (63%) and female 131 (33%) vs 145 (37%) in the mesh and control groups, totalling 514 (65%) male and 276 (35%) female participants across 790 randomly assigned patients. From Table 3, the primary outcome of clinical hernia at 2 years occurred in 39 of 323 (12%) mesh patients and 64 of 327 (20%) control patients, yielding an adjusted relative risk of 0.62 (95% CI 0.43 to 0.90; p=0.012). Secondary radiological hernia at 12 months occurred in 20 of 229 (9%) mesh patients and 47 of 226 (21%) control patients, yielding an adjusted relative risk of 0.42 (95% CI 0.26 to 0.69; p<0.001). Methods explicitly report prospective registration under ISRCTN46330337 prior to patient recruitment in 2012, followed by secondary posting on ClinicalTrials.gov as NCT02238964.

## Deterministic Forensic Verification

1. Log-scale confidence interval check on the primary 2-year clinical hernia outcome (RR 0.62, 95% CI 0.43 to 0.90, p=0.012): the implied log-scale midpoint is 0.622, asymmetry z is 0.0179, and the implied Wald p value is 0.0112, confirming full symmetry and directional consistency.
2. Contingency margin and percentage check on Table 1 baseline sex counts ([263, 251] male and [131, 145] female): row totals (514 and 276), column totals (394 and 396), grand total (790), and all six integer percentages reproduce without discrepancy.
3. Log-scale confidence interval check on 12-month radiological hernia (RR 0.42, 95% CI 0.26 to 0.69, p<0.001): the implied log-scale midpoint is 0.424, asymmetry z is 0.0339, and the implied Wald p value is 0.00049, consistent with the printed p<0.001.
4. Registry alignment check comparing NCT02238964 (registered enrollment 790, primary outcome rate of clinically detectable hernias at two years post-randomisation): enrollment matches 1:1 (ratio 1.0) and outcome wording aligns cleanly. Because ISRCTN46330337 predated recruitment in 2012, secondary ClinicalTrials.gov posting dates do not indicate unregistered initiation.

## Counterfactual Mechanism & Sensitivity Analysis

No primary contingency or interval anomaly was detected; sensitivity assessment compares the unadjusted 2x2 counts against the model-adjusted log-binomial relative risk and checks trial registration chronology across primary ISRCTN46330337 and secondary NCT02238964 records. Model covariates explain the narrow difference between unadjusted cell risk ratios and adjusted relative risk estimates, while log-scale CI midpoints match reported ratios within 0.004.

## Falsification Checks & Alternative Explanations

Model adjustment terms explain minor differences between unadjusted 2x2 counts and adjusted log-binomial estimates, and integer percentage rounding matches Lancet conventions. Because ISRCTN46330337 predated recruitment in 2012, secondary ClinicalTrials.gov posting dates do not reflect unregistered trial initiation.

## Limitations & Scope of Verdict

Only summary tables, adjusted regression outputs, and public registry metadata were audited; participant-level trial datasets and minimisation covariates were not available. All audited statistics and trial registration records reproduce cleanly.

## Mechanism diagram

![Mechanism diagram](diagrams/mechanism.svg)
