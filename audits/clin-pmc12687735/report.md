# Audit Report: Physical health outcomes and step cadence improvements: a digital physical activity intervention in cancer survivors.

- Work ID: `clin-pmc12687735`
- Track: `clinical-trials`
- DOI: `10.1093/jncics/pkaf106`
- PMCID: `PMC12687735`
- Journal: JNCI cancer spectrum

## Target Work & Canonical Source Anchors

- `pmc_pmc12687735` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12687735&retmode=xml` (SHA-256: `944d5bc9526c82e8e83123cd8cae7c2d06c9624800fe0648ee435d1cce7e8c85`)
- `ctgov_nct05356988` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05356988` (SHA-256: `e08474eac1bc45c4d81a65b533ca1ec2d1d72b767b713617574ec149ef0ec630`)

The target is a 2025 two-arm trial within a cohort. Participants were drawn from the American Cancer Society's Cancer Prevention Study-3 cohort and randomized 2:1 to a 12-month digital moderate-to-vigorous physical activity website paired with a Fitbit Charge 5, or to a static balance-and-flexibility website. The trial is registered as NCT05356988. The Methods state that 391 participants were included in the outcome analyses, with a 270 intervention and 121 control split given in the Results. The primary text analysis is an intention-to-treat analysis with models adjusted for baseline age.

The audit anchors on the PMC JATS full text and the ClinicalTrials.gov record listed in the snapshot. No value was taken from the ClinicalTrials.gov record. The cache holds no supplement file for the Figure S1 flow diagram, and no figure image was opened. Figure 4 subgroup counts were read from the caption text in the JATS XML, not from the image.

## Audited Claims & Verbatim Quotes

The audit tested whether the printed Table 1 counts reconcile with the analysed total of 391 and with the arm totals. The Methods passage used as the falsification anchor is: "resulting in 391 participants in these analyses".

Verified table passages used as source locators: the sex row, "Sex .3 Male 23 (6) 18 (7) 5 (4) Female 368 (94) 252 (93) 116 (96)"; the work status row, "Full-time 182 (47) 124 (46) 58 (48) Part-time 26 (7) 17 (6) 9 (7) Retired, unemployed, or unknown 183"; the baseline pain row, "0, no pain 95 (24) 30 (25) 65 (24) 1-2 189 (48) 62 (51) 127 (47) ≥3 107 (27) 29 (24) 78 (29)"; and the baseline mobility row, "Completely mobile 306 (78) 99 (82) 207 (77) Mostly, moderately, a little, not at all 85 (22) 22 (18) 63 (23)".

Printed values are the Table 1 counts, percentages, and the N = 391, 270, and 121 headers, along with the 391 count in the Methods. Derived values are the category sums and the percentages I recomputed from the counts and the totals.

## Deterministic Forensic Verification

Four substantive checks were run in the denominator-conservation mode. Each tests whether the printed category counts for one Table 1 variable partition the 391 analysed participants.

Check chk-1 (sex): 23 male plus 368 female equals 391 (derived; difference 0). Printed percentages reproduce: 23/391 is 5.9%, the value also printed in the Results, and 368/391 is 94.1%.

Check chk-2 (work status): 182 full-time, 26 part-time, and 183 retired, unemployed, or unknown equal 391 (derived; difference 0). Derived percentages are 46.5%, 6.6%, and 46.8%, which round to the printed 47, 7, and 47.

Check chk-3 (baseline pain): 95 with no pain, 189 with 1-2, and 107 with 3 or more equal 391 (derived; difference 0). Derived percentages are 24.3%, 48.3%, and 27.4%, matching the printed 24, 48, and 27. The text's figure-caption counts agree with these: 296 with any pain (189 + 107) and 95 with zero average pain.

Check chk-4 (baseline mobility): 306 completely mobile and 85 in the other categories equal 391 (derived; difference 0). Derived percentages are 78.3% and 21.7%, matching the printed 78 and 22.

Each check therefore reproduces. The REPRODUCED_CLEAN verdict rests on these four checks, which meet the two-check minimum. Additional hand arithmetic, not counted as kernel checks, also reproduced: the intervention-arm sex split (18 + 252 = 270) and control-arm split (5 + 116 = 121); the all-participant race counts (9 + 14 + 6 + 362 = 391); the cancer-type counts for all participants (11 + 282 + 1 + 26 + 48 + 21 + 2 = 391); and the arm-level work-status counts (270 and 121). The figure-caption subgroup sizes for the sit-to-stand, pain, mobility, and walk pace exclusions (300 + 91, 110 + 281, 95 + 296, 306 + 85) each sum to 391 as well.

The Fitbit results (7397 steps per day overall, and arm-level and adherence-level means) cannot be checked by weighted-mean conservation, because the arm and adherence sample sizes for the step analysis are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is partition arithmetic. Where the printed category counts sum to the stated total, the printed percentages reproduce, and the verdict stands. Where they do not, the checks in this audit would flag a row only when the derived and printed values differ by more than 2 times the half-unit of the printed integer, which is a threshold of 1.0 percentage point for integer percentages.

Three Table 1 rows do not reproduce under the labels printed in the table, and they are discussed in the falsification section. Each reproduces under a different denominator, which is noted there. Under the header labels, the control column of the walk pace, pain, and mobility rows sums to 270, which exceeds the control N of 121, so the rows reproduce only if the intervention and control denominators are exchanged. Under the exchanged denominators, the printed intervention mobility of 82% equals 99/121 (81.8%), and the control mobility of 77% equals 207/270 (76.7%).

For the cancer stage row, the printed control percentages reproduce with a denominator of 80 (55/80 = 68.75, printed 69; 15/80 = 18.75, printed 19), while the control counts sum to 74. The printed intervention percentages reproduce with a denominator of 175 (107/175 = 61.1, printed 61), while the intervention counts sum to 173. Neither alternative appears in the paper.

## Falsification Checks & Alternative Explanations

The principal discrepancy is in Table 1. The walk pace, baseline pain, and baseline mobility rows carry intervention-column counts that sum to 121 (for example 99 + 22 = 121 for mobility, 30 + 62 + 29 = 121 for pain, and 20 + 63 + 38 = 121 for walk pace) and control-column counts that sum to 270 (207 + 63, 65 + 127 + 78, and 37 + 161 + 72). The table headers give the intervention arm as n = 270 and the control arm as n = 121. The Results text reports the same counts with the arm labels reversed: intervention completely mobile 77% and control 82%, against the table's intervention column of 82% and control column of 77%. The sex, race, region, marital, cancer type, and work status rows instead sum to the header totals. This is a column-attribution question that the paper does not explain. It was treated as a possible swapped label and not counted as a finding. It is the main unresolved item in this bundle and should be reviewed by a person with the source tables.

Other Table 1 discrepancies were noted and not counted. First, the cancer stage row: the overall counts (25, 162, 60) sum to 247, and the printed overall percentages 10, 63, and 24 do not share one denominator. 162/247 is 65.6%, and the closest common denominator tested (257) is not a count total in the paper. Second, the control education row: 29/110 is 26.4%, printed 27. That is 0.14 point below the 26.5 lower rounding bound, which is under the 0.2-point tolerance. Third, the control race row "Other races" reads 3 (3), where 3/121 is 2.48%, printed 3. That is 0.02 point below the rounding bound, and the same pattern appears in the control marital row "Living as married". Fourth, the education counts overall (88, 128, 143) sum to 359 rather than 391, a shortfall the footnote attributes generically to missing data.

Two further notes were recorded, neither counted. The randomization split is printed as 286 intervention and 129 control among 415 returned baselines, a ratio of about 2.2 to 1 against the stated 2:1 allocation. The steps and cadence results cannot be checked, as noted above.

Alternative explanations considered for the Table 1 pattern: within the table, the walk pace, pain, and mobility rows match a 121 and 270 split with the arm columns reversed, while the other rows match the header split. A transcription error confined to those three rows is one possibility, and a labeling error in the Results text is another; the paper does not state which, and the bundle cannot decide between them. Missing data cannot explain the control column sum of 270 under the header labels, because that sum exceeds the control N of 121. The Results percentages match the table values with the arm labels reversed, so the table and the text agree on the numbers but not on which arm they describe.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is scoped to the four Table 1 partition checks: sex, work status, baseline pain, and baseline mobility, each over the 391 analysed participants. It does not assess the trial's ITT or per-protocol results, the sit-to-stand or mobility model estimates, the walk pace or pain analyses by arm, the step and cadence results, or the Figure 2 to Figure 4 model outputs. Those depend on models whose inputs are not printed in full.

The Table 1 arm-column question is unresolved in this bundle and is not part of the verdict's checks. The cache holds no supplement file, the Figure S1 flow diagram was not read, and no figure image was opened. Precheck reported four figures, one table, one NCT identifier, one funding group, one supplement reference, and no retracted references or external checks. The ClinicalTrials.gov record was not used for any printed value. Two or more substantive checks meet the minimum for REPRODUCED_CLEAN, and the verdict is limited to the four listed.
