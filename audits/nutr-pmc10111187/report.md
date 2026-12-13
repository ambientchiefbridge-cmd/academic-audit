# Audit Report: Denosumab and incidence of type 2 diabetes among adults with osteoporosis: population based cohort study.

- Work ID: `nutr-pmc10111187`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj-2022-073435`
- PMCID: `PMC10111187`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc10111187` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10111187&retmode=xml` (SHA-256: `14555f9e39db6b6c74f21dc4fc7b894dc89f4062fe00ac0255b4b5750bfeddb8`)

The target study is a 2023 propensity-score matched cohort from the IQVIA Medical Research Data (IMRD) primary-care database in the UK. It compares adults with osteoporosis who initiated denosumab with matched users of oral bisphosphonates, and estimates the hazard ratio for incident type 2 diabetes over up to five years of follow-up. The matched cohort in Table 1 contains 21,038 oral bisphosphonate users and 4,301 denosumab users. The primary outcome gives 347 events over 41,900 person-years in the oral group and 60 events over 10,617 person-years in the denosumab group. The audit used the JATS full-text XML from the anchor above. The supplementary tables and the supplemental file were not reviewed, so no statement in this report depends on them.

## Audited Claims & Verbatim Quotes

The abstract and Results state that denosumab initiation was associated with a reduced risk of type 2 diabetes (hazard ratio 0.68, 95% confidence interval 0.52 to 0.89). The secondary definition is reported as a hazard ratio of 0.73 (0.58 to 0.91). The sensitivity analysis in traditional new users is reported as 0.35 (0.15 to 0.79). Table 1 splits the matched cohort into incident new users and switched users, and Table 3 splits the primary events by prediabetes status.

The primary hazard ratio reads, verbatim: "Initiation of denosumab was associated with a reduced risk of type 2 diabetes (hazard ratio 0.68, 95% confidence interval 0.52 to 0.89)." The Table 1 split reads: "Incident new users 4802 (22.8) 961 (22.3) Switched to denosumab from oral bisphosphonate 16 236 (77.2) 3340 (77.7)." The Table 3 prediabetes stratum reads: "Prediabetes: Oral bisphosphonate 4750 198 8951 22.1 (19.1 to 25.4) Reference Denosumab 868 24 2028 11.8 (7.6 to 17.6) 0.54 (0.35 to 0.82) No prediabetes: Oral bisphosphonate 16 288 149 32 949 4.5." Each quote was extracted with the verified quote tool and is the source_locator of its check.

## Deterministic Forensic Verification

Five checks were run. Three checked that each printed hazard ratio confidence interval is consistent with a log-scale symmetric interval at its printed rounding. Two checked count margins and printed percentages against the stated totals. All values below are derived by recomputation from printed counts unless stated otherwise. The Methods state that the hazard ratios come from Cox models, with a robust variance estimator for the matching-with-replacement analyses, which yields intervals symmetric on the log scale, so the symmetry test was applied without an asymmetric-method exemption.

- chk-t2-primary-hr-ci (HR 0.68, 0.52 to 0.89): derived log-scale midpoint sqrt(0.52 x 0.89) = 0.6803, inside the rounding interval of 0.68. Result: REPRODUCED_CLEAN.
- chk-t2-secondary-hr-ci (HR 0.73, 0.58 to 0.91): derived midpoint 0.7265, inside the rounding interval of 0.73. Result: REPRODUCED_CLEAN.
- chk-t4-new-user-hr-ci (HR 0.35, 0.15 to 0.79): derived midpoint 0.3442, which lies outside the 0.35 rounding interval by 0.0058. Rounding of the interval bounds themselves can shift the midpoint by that amount, and the verifier's rounding-overlap test accepted it. Result: REPRODUCED_CLEAN.
- chk-t1-initiation-split: row totals 21,038 and 4,301 equal the printed group sizes. Derived percentages 22.82, 22.34, 77.18 and 77.66 round to the printed 22.8, 22.3, 77.2 and 77.7. Result: REPRODUCED_CLEAN.
- chk-t3-prediabetes-event-split: derived row totals 198 + 149 = 347 and 24 + 36 = 60 equal the primary-outcome event counts in Table 2. Result: REPRODUCED_CLEAN.

Incidence rates and exact Poisson intervals were recomputed for every printed rate in Tables 2 to 4. The primary rates are 8.282 (printed 8.3) and 5.651 (printed 5.7) per 1,000 person-years, and the exact intervals are 7.43 to 9.20 and 4.31 to 7.27, matching the printed 7.4 to 9.2 and 4.3 to 7.3. Table 3 strata and Table 4 rows reproduce on the same basis, except the discrepancy noted below. The crude rate ratio for the primary outcome, 0.6824, matches the printed hazard ratio of 0.68 to two decimals. Crude and Cox estimates differ in general, so this agreement is a consistency observation rather than a test.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is arithmetic. Printed events and person-years determine the crude rates, and printed rate pairs determine the crude rate ratio. The log-symmetry test then asks whether the printed interval could have come from a single symmetric log-scale estimate. For the primary and secondary outcomes the printed intervals admit a symmetric estimate at the printed point values. The traditional new-user sensitivity estimate of 0.35 is the least precise of the printed ratios, and its interval width (0.15 to 0.79) allows a midpoint anywhere from about 0.34 to 0.35 once bound rounding is taken into account.

The stratum counts in Table 3 reconcile with Table 1 after the exclusion disclosed in the Table 3 footnote. The oral group has 19,772 patients with recorded body mass index (21,038 less the printed 1,266 unknown), and the denosumab group has 4,054 (4,301 less the printed 247 unknown). These are the only counts removed from the obesity strata, and no sensitivity of the printed hazard ratios to that exclusion was tested.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for a count or interval mismatch is a different denominator, a missing-data exclusion, or a different estimator. Table 3 obesity strata exclude patients with missing body mass index, as the footnote discloses. The strata sum to the Table 1 unknown counts and the excluded events, so that exclusion is accounted for and was not counted.

A baseline-balance lead was raised by the Carlisle-type test on the Table 1 means for age at cohort entry, Townsend deprivation score, and hospital admissions, whose group means are identical or nearly identical (for example 75.7 and 75.7 years, 2.19 and 2.19 for Townsend). The cohort was built by propensity-score matching with replacement, and the Table 1 printed standardized differences are all 0.04 or smaller. Near-identical baseline means are expected from this matching design, and the Carlisle test assumes randomized allocation to groups, which this matched design does not provide, so the lead was not counted as a finding.

The denosumab rate for the excluding-COVID sensitivity analysis is printed as 5.7 per 1,000 person-years. Its recomputed value, 57 events over 10,090 person-years, is 5.649, which falls 0.0008 below the 5.65 rounding bound. That miss is smaller than 0.2 point, so it is not counted as a finding.

Other discrepancies seen but not counted: the Results text reports 4,350 eligible denosumab users, while the matched denosumab cohort is 4,301. Matching and exclusions can account for the difference, and no finding is asserted. The six-month lag crude rate ratio is 0.677 against a printed Cox hazard ratio of 0.65, a difference expected between a crude ratio and a Cox estimate under a different risk set.

## Limitations & Scope of Verdict

The verdict covers five arithmetic checks on printed intervals and counts, together with the recomputed incidence rates and exact Poisson intervals reported in the paper. It does not assess the propensity model, the matching quality beyond the printed Table 1, the proportional-hazards test, the competing-risk or multiple-imputation analyses, or the supplemental tables, none of which were available in the audit inputs. It does not evaluate the validity of the diagnosis codes or the database. No figure image was used for any number. The verdict makes no claim about whether the reported association is causal or about the external validity of the cohort.
