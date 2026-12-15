# Audit Report: Safety and immunogenicity of two novel type 2 oral poliovirus vaccine candidates compared with a monovalent type 2 oral poliovirus vaccine in healthy adults: two clinical trials

- Work ID: `clin-pmc7811203`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32541-1`
- PMCID: `PMC7811203`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited paper reports two randomised studies of novel type 2 oral poliovirus vaccine candidates (OPV2-c1 and OPV2-c2) and a monovalent OPV2 historical control. The canonical source is the PMC JATS full text, retrieved as `pmc_pmc7811203` (SHA-256 recorded in `source_snapshot.json`). The published date in the JATS metadata is 2020-12-09.

The design section describes 350 enrolled participants. The historical monovalent OPV2 study enrolled 100 participants between 25 January and 18 March 2016 (groups 1 and 2, 50 each). The novel OPV2 study enrolled 250 participants between 15 October 2018 and 27 February 2019: 200 previously OPV-vaccinated and 50 previously IPV-vaccinated. Table 1 prints arm sizes of 50, 50, 50, 50, 50, 50, 17, 16 and 17, which sum to 350.

The bundle lists two ClinicalTrials.gov records. `ctgov_nct04544787` is the registry entry for the novel OPV2 phase 2 study that the paper describes; its enrolment is recorded as 250 (ACTUAL). `ctgov_nct04529538` is a different study, a phase 1 trial of type 1 and 3 vaccines that the Discussion mentions. It was not used as the registry for the data in this paper. Reference-level citation checks did not complete because the lookup service returned HTTP 429, so no reference-level result is reported.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 sex counts. The table prints Female and Male counts with percentages for each of the nine arms. Verbatim table text: "Female 31 (62%) 25 (50%) 22 (44%) 29 (58%) 28 (56%) 32 (64%) 11 (65%) 13 (81%) 14 (82%) Male 19 (38%) 25 (50%)" (table `tbl1`).

Claim 2, Table 1 race counts. The table prints White, Asian, Black or African American and Other counts with percentages. Verbatim table text: "White 48 (96%) 49 (98%) 49 (98%) 49 (98%) 49 (98%) 49 (98%) 16 (94%) 16 (100%) 15 (88%)" (table `tbl1`).

Claim 3, narrative sex composition. The Results text states: "In OPV-vaccinated groups across both studies, 133 (44%) of 300 were men and 167 (56%) were women, and in the IPV-vaccinated groups, 12 (24%) of 50 were men and 38 (76%) were women." These values are derived from the Table 1 sums and were consistent with them. Claim 3 was not tested as a separate check because it re-expresses the Claim 1 values.

Claim 4, per-protocol exclusions. The Results text states: "Eight participants were excluded from the per-protocol population for immunogenicity analyses." This statement was compared with the Table 3 denominators (see Limitations).

Claim 5, Table 4 shedding. The row "Participants with SIE, n (%)" for the after-dose-2 per-protocol population prints "27 (54%) 42 (88%) 47 (96%) 13 (77%) 14 (93%) 12 (75%)" against printed N values of 50, 49, 49, 17, 15 and 16. This row was not counted as a check (see Falsification Checks).

## Deterministic Forensic Verification

Two contingency checks were run with the desk contingency kernel.

Check `chk-1-table1-sex-count-sum` used a two-row by nine-column matrix (Female, Male by arm). Each column sum equals the printed arm size (50, 50, 50, 50, 50, 50, 17, 16, 17). All 18 printed percentages reproduce at integer precision when computed as count divided by arm size. Verdict: REPRODUCED_CLEAN.

Check `chk-2-table1-race-count-sum` used a four-row by nine-column matrix (White, Asian, Black or African American, Other). Each column sum equals the printed arm size, and all 18 printed nonzero percentages reproduce at integer precision. Zero cells carry no printed percentage and were not tested. Verdict: REPRODUCED_CLEAN.

Printed values are the cell counts, arm sizes and percentages in Table 1. Derived values are the column sums, the recomputed percentages, and the study total of 350 (the sum of the nine arm sizes, which matches the enrolment text). No value in either check was read from a figure image.

Derived text values from Claim 3 also reconcile with the Table 1 sums. There were 133 men and 167 women in the OPV-vaccinated arms (133/300 = 44.3 percent, 167/300 = 55.7 percent), and 12 men and 38 women in the IPV-vaccinated arms (12/50 = 24.0 percent, 38/50 = 76.0 percent).

Discrepancies seen but not counted:

1. Table 4, after dose 2, novel OPV2-c1 groups 1 and 2: the row prints "42 (88%)" against a printed N of 49. The count 42 over 49 gives 85.7 percent, which rounds to 86 percent. The printed 88 percent is reproduced only by a denominator of 48 (42/48 = 87.5 percent), and no denominator of 48 is disclosed for this row. The mismatch therefore disappears under a denominator the paper does not report, so it was not counted.

2. Exclusion count: the Results text says eight participants were excluded from the per-protocol population. The printed Table 3 N values sum to 343 at day 0 and to 343 at day 28 after dose 1, against the 350 enrolled, which implies seven exclusions. The one-participant difference was not counted.

3. Registry primary safety window: the registered primary measure for NCT04544787 reads "Number of Participants With Serious Adverse Events (SAEs) and Severe Adverse Events", with timeframe "Up to 42 days after each vaccination". The paper's coprimary safety objective reads "serious and severe adverse events up to day 28 after the first dose of vaccine". The paper does not describe an amendment. The registry_diff kernel compares the published timeframe with the best-matching registered timeframe. Its seroprotection timeframe ("Baseline (Day 0 prior to vaccination) and Day 28") overlaps the published wording enough to avoid a flag, so the kernel did not report a divergence. No registry_diff check was sealed. The registered window and the published window differ, and this difference is reported here rather than as a finding.

4. Registration timing: the ClinicalTrials.gov record for NCT04544787 lists a start date of 2018-10-22 and a first submission date of 2020-07-14, 631 days after the registered start. The paper also cites EudraCT registration 2018-001684-22 for the same study. The timing was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism is the arithmetic chain from printed cell counts to printed column totals to printed percentages. A printed percentage at integer precision is reproduced when the exact count divided by the denominator lies within half a unit of the printed integer. Under the kernel tolerance, a row flags only when the derived and printed values differ by more than 2 times half a unit, which is 1.0 percentage point at integer precision.

Both Table 1 checks reproduce every printed value, so neither has a flagged row. The smallest margin among the sex percentages is for 6/17 (35.3 percent, printed 35), which is 0.3 point from the printed value and inside the half-unit bound.

For the Table 4 row described in Discrepancy 1, the printed value 88 percent would be reproduced at the printed denominator of 49 by a count of 43 (43/49 = 87.8 percent). At the printed count of 42, the printed 88 percent would be reproduced by a denominator of 48 (42/48 = 87.5 percent). The printed count of 42 at the printed denominator of 49 differs from the printed 88 percent by 2.3 points, which is above the 1.0-point flag tolerance. This sensitivity result depends on the denominator, which the paper does not state for that row.

## Falsification Checks & Alternative Explanations

The required falsification field for each REPRODUCED_CLEAN contingency check is the methods quote. The quote used is: "Demographics were generally similar across studies and groups in terms of age, race, and body-mass index, except for the male to female ratio". The authors state that the male to female ratio differed between groups. The sex check therefore tests the arithmetic of the printed counts and percentages only. It does not test whether the arms were balanced.

Alternative explanation for the sex and race checks: the arm sizes in the column headers could be wrong and the counts could be right for other denominators. This is ruled out for the printed sizes because the printed counts sum exactly to those sizes in every column, and the Results text states 300 OPV-vaccinated and 50 IPV-vaccinated participants, which matches the column totals.

Alternative explanation for the Table 4 row: the printed 42 could be a typographical error for 43, or the denominator could be 48. Both would explain the printed 88 percent. The paper does not state a per-protocol exclusion for this row, so the text cannot choose between them. This is why the row was reported as a discrepancy and not as a confirmed defect.

Alternative explanation for the registry window: the published primary safety window could reflect a protocol change made before enrolment, or a post-hoc narrowing. The bundle contains no pre-completion registry snapshot, so the timing of any change cannot be established from the materials available. The registry record was last updated on 2021-10-15, after the paper's publication date.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers two checks: the arithmetic consistency of the Table 1 sex rows and the Table 1 race rows. These are the only substantive checks in this bundle. The verdict does not cover the immunogenicity, safety or shedding analyses in Tables 2, 3 and 4, which were not recomputed from raw data because no participant-level data were available. Non-inferiority margins, Fisher exact tests, confidence intervals and bootstrap summaries were not recomputed, and the paper prints no p values for the comparisons that the Methods describe.

The discrepancies listed above were not counted as findings. The registry comparison is limited to the registered record cached in the bundle, and the pre-completion record was not available. The reference citation check did not complete because of the HTTP 429 response, so reference integrity is outside the scope of this verdict. The supplementary appendix was not reviewed, and the figure in the paper was not used for any value.
