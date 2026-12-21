# Audit Report: Sonelokimab, an IL-17A/IL-17F-inhibiting nanobody for active psoriatic arthritis: a randomized, placebo-controlled phase 2 trial.

- Work ID: `clin-pmc12705426`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-03971-6`
- PMCID: `PMC12705426`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the phase 2 ARGO trial of sonelokimab (SLK), a nanobody that inhibits IL-17A and IL-17F, in adults with active psoriatic arthritis. All printed numbers come from the JATS full text (`pmc_pmc12705426`). The registry record `ctgov_nct05640245` (ClinicalTrials.gov, status COMPLETED, enrollment 207 ACTUAL) was used for one check. The two other registrations listed in the paper, NCT06641076 and NCT06641089, were fetched by precheck but not used. NCT06641076 is a separate study with enrollment 960 in a biologic-naive population. The paper reports 207 randomized patients across five arms: SLK 60 mg no induction (NI, n = 41), SLK 60 mg with induction (WI, n = 41), SLK 120 mg WI (n = 43), placebo (PBO, n = 40) and an adalimumab reference arm (ADA, n = 42). The paper was received 2025-04-14, accepted 2025-08-15 and published 2025-10-06.

Source anchors and SHA-256 digests for the JATS file and the three ClinicalTrials.gov records are recorded in `source_snapshot.json`. Precheck found 6 tables and 7 figures. The prior-scrutiny leads were empty and precheck reported zero retracted references. The reference-level citation lookup returned HTTP 429, so the reference list was not screened for retractions.

## Audited Claims & Verbatim Quotes

The first audited statement is the randomized total: "Of 265 patients screened between 13 December 2022 and 23 May 2023, 207 were randomized to SLK 60-mg NI ( n = 41), SLK 60-mg WI ( n = 41), SLK 120-mg WI ( n = 43), PBO ( n = 40) or an ADA 40-mg Q2W ref arm ( n = 42)." The second is the safety-set exclusion: "All but one patient, who was randomized to the PBO group, received treatment." The Part A safety denominators are printed in the header of Table 2 as "PBO, n = 39", with the other arms at 41, 41, 43 and 42. The third audited statement is the registered and published primary endpoint, quoted from the Figure 2 legend as "Proportion of patients achieving ACR50 response at week 12 (primary endpoint)". The methods sentence "The efficacy analyses were based on the full analysis set, comprising all randomized patients (ITT population)" is the falsification anchor for the denominator checks.

## Deterministic Forensic Verification

Three checks were sealed and all three reproduced, so the overall verdict is REPRODUCED_CLEAN with three substantive checks. Rows run: four. Rows sealed: three. The fourth row, the Table 1 prior-biologic reconciliation, was run as a derived calculation but not sealed, because its integer counts are not printed and cannot be bound to source cells. Rows that missed: none.

Check chk-1 is a supplement conservation check in denominator mode. The main-text randomized total is 207. The five arm denominators 40, 41, 41, 43 and 42 sum to 207, with zero declared exclusions. Both the total and the arm sizes are printed values. The check passes with no residual.

Check chk-2 applies the same mode to the Part A safety set. The denominators 39, 41, 41, 43 and 42 sum to 206. The one excluded patient is declared in the text, so the declared exclusion count is 1 and 206 + 1 = 207. The check passes. Sibling variables in Table 2 were run as well. The pooled SLK 60 mg denominator of 82 equals 41 + 41 and passes. The pooled SLK 120 mg denominator of 97 and the pooled ADA denominator of 47 cannot be decomposed from printed numbers, so they were not counted.

Check chk-3 is a registry comparison for NCT05640245. The registered primary outcome is the percentage of participants achieving an ACR50 response at week 12, which matches the paper's primary endpoint. The registered enrollment is 207 (ACTUAL), which matches the analyzed ITT count of 207. The registration was first submitted on 2022-11-28, before the study start date of 2022-12-13, so the registration is prospective and not retrospective. The precheck flag on the last update reflects a post-completion update made 1101 days after the primary completion date. That update is a routine record change and does not fail any check.

The unsealed Table 1 reconciliation is recorded for transparency. The prior-biologic percentages were converted to whole-patient counts (PBO 34, 5 and 1; SLK 60 mg NI 33, 8 and 0; SLK 60 mg WI 34, 5 and 2; SLK 120 mg WI 35, 3 and 5; ADA 35, 6 and 1, in the order zero, one and two prior biologics). These derived counts sum to each arm size. Across the 15 cells, the largest difference between count over denominator and the printed percentage is 0.033 points, inside the half-unit bound of 0.05 for one decimal. The Prior biologic use row equals the one-prior plus two-prior rows in every arm (15.0, 19.5, 17.1, 18.6 and 16.7).

Values were classified as follows. Printed values are the arm sizes, the total of 207, the Table 1 and Table 2 percentages and counts, the primary endpoint wording, the abstract count pairs and the registry fields. Derived values are the integer category counts in the unsealed reconciliation, the sums in chk-1 and chk-2, and the percentage recomputations. No value was read off a figure image.

Discrepancies seen but not counted:

1. The printed ACR50 odds ratio for SLK 120 mg WI versus PBO is 4.0 (95% CI 1.4 to 11.3). An unadjusted odds ratio from the printed counts (20 of 43 versus 8 of 40) is 3.48. The paper uses logistic regression with fixed effects for sex and prior biologic exposure, and the covariate data are not printed, so the difference is expected and is not a finding.
2. The week 12 MDA comparison (43.9%, 18 of 41, versus 20.0%, 8 of 40) has a nominal P of 0.022. The unadjusted uncorrected chi-square gives P = 0.021 and Fisher's exact test gives P = 0.032. The paper names a covariate-adjusted model, so no P mismatch was counted, and the significance decision is the same under both unadjusted tests.
3. Several Results statements describe increases in percent for switched PBO patients (34.1, 35.5, 30.7, 42.2 and 59.6). They reproduce as percentage points against printed PBO week 12 values for ACR50 (54.1 minus 34.1 equals 20.0), ACR20 (73.0 minus 35.5 equals 37.5) and MDA (62.2 minus 42.2 equals 20.0). The PASI 100 statement reproduces only as 15.4 points. The labeling is ambiguous, so the statements were not counted.
4. The three drug-class rows under prior biologic use sum to the prior-biologic exposures implied by the one-prior and two-prior rows in every arm: PBO 2 + 2 + 3 = 7 equals 5 + 2 x 1, NI 8, WI 60 mg 9, WI 120 mg 13 and ADA 8. The rows are multi-select, so this identity is not counted as a partition check.
5. Table 1 reports the SLK 60 mg NI baseline LDI mean as 238.8 (266.9). The authors footnote one patient with LDI 602.2. The disclosure is explicit, so it was not counted.
6. Table 1 percentages in the PBO column for rows marked with footnote a use a denominator of 39 instead of 40. Each reproduces with the footnoted denominator. These are GRIM-type recomputations at n of 10 or more and are not substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the denominator checks, the counterfactual is an arm size changed by one patient. That change would make chk-1 fail by exactly one, because the printed total of 207 would no longer be reproduced. Moving a patient between arms leaves the total unchanged, so the total check cannot detect allocation errors. The same logic applies to chk-2 with the declared exclusion of one patient. For the unsealed Table 1 reconciliation, a change of one patient in any cell moves the percentage by 100 divided by the arm size. For these arm sizes that is 2.3 to 2.5 percentage points, far outside the 0.05-point half unit for one decimal. The derived counts are therefore the integer counts that reproduce each printed value, and any neighbouring integer would fail.

The printed ACR50 and ACR20 odds ratios are covariate-adjusted, so their sensitivity to covariate choice cannot be bounded from printed numbers. The unadjusted odds ratio of 3.48 for SLK 120 mg WI versus PBO is reported only to show the scale of the adjustment, not as an alternative value.

## Falsification Checks & Alternative Explanations

For chk-2, the benign alternative is that the safety denominator equals the randomized set minus the one excluded patient. That gives the same 206 and matches the declared exclusion. For the unsealed Table 1 reconciliation, the alternative denominator of 39 for PBO was tested. A count over 39 cannot reproduce 85.0 exactly, while the count over 40 reproduces it, so the n = 40 denominator is the one that matches the printed value.

The class-exposure identity in discrepancy 4 was tested against the alternative that the class rows partition patients. Under that alternative the three class counts would sum to the number of patients with any prior biologic, which is 6 in PBO (5 with one prior and 1 with two). The printed class counts sum to 7 in PBO, which exceeds 6, so the rows cannot be a partition of patients, and the partition alternative is rejected.

The MDA P value was tested against the uncorrected chi-square and Fisher's exact test. Both fall below 0.05, so the significance decision does not change under either alternative.

For chk-3, an alternative explanation for a registry mismatch would be a registry amendment. The primary outcome and the enrollment both match the paper, so no amendment is needed to explain the paper's endpoint or sample size.

## Limitations & Scope of Verdict

The verdict covers three sealed checks: two denominator conservation checks on the randomized and safety populations, and one registry comparison for NCT05640245. It does not cover the adjusted efficacy estimates, the Extended Data Tables 1 to 4, or any figure. Extended Data Tables 1 to 4 appear in the JATS only as image graphics, and their image files were not downloaded, so the primary endpoint table with odds ratios, confidence intervals and P values was not checked. The supplementary PDFs (MOESM1 and MOESM2) were not read.

The reference list was not checked for retractions, because the citation lookup returned HTTP 429. Only the current ClinicalTrials.gov record was retrieved, so no archived prior registry versions were examined. The Table 1 prior-biologic reconciliation was calculated but not sealed, because its integer counts are derived and cannot be bound to printed cells. Within this scope, the three sealed checks reproduce, and no kernel check failed.
