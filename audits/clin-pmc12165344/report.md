# Audit Report: Community health worker-facilitated telehealth for moderate-severe hypertension care in Kenya and Uganda: A randomized controlled trial.

- Work ID: `clin-pmc12165344`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004632`
- PMCID: `PMC12165344`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12165344` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12165344&retmode=xml` (SHA-256: `8a6048e8322d14f59bb5fe1086f3182d4aa4d3ab473184be6f7ff465354e9922`)
- `ctgov_nct04810650` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04810650` (SHA-256: `29a25a42c8c5128315bbb49ef5f3342f1511f41c912a09280bd452ddeff2c9ba`)
- `ctgov_nct05768763` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05768763` (SHA-256: `c06e22c4dedc854986c71a7d18084ab592bd98f9ca26b9db7cb9807ff964a9de`)

The paper reports a two-arm randomized trial of community health worker-facilitated telehealth (intervention, n = 98) against clinic-based follow-up (control, n = 102), 200 participants in total across Kenya and Uganda. Primary outcomes are reported at 24 and 48 weeks in Table 2. The audit used the PMC JATS full text and the two linked ClinicalTrials.gov records listed above. Only the Table 1 count and summary arithmetic and the Table 2 arithmetic were recomputed.

## Audited Claims & Verbatim Quotes

Table 1 footnote: "The denominator for all variables in Table 1 is the same as the column total, except for HIV testing where we excluded those who had an unknown HIV status and declined testing."

Random glucose row, Table 1 (quote verified with the desk quote tool): "Random glucose ≥11 mmol/L 4 (4.1%) 3 (2.9%) 11 (5.5%)".

Blood pressure row, Table 1: "SBP (screening) Mean (SD): 166 (17) 168 (17) 167 (17)"; "SBP (enrollment) Mean (SD): 160 (20) 162 (19) 161 (19)"; "DBP (enrollment) Mean (SD): 96 (10) 96 (13) 96 (11)".

Results text, blood pressure paragraph: the mean enrollment blood pressure is described as "161/96 mmHg (SD 20/11) on repeat measurement in the clinic (Table 1)". The Table 1 total SD for enrollment SBP is 19.

## Deterministic Forensic Verification

Six checks were run. Three are count and percentage reconciliations of Table 1 (contingency kernel), and three are arm-weighted mean and pooled-SD identities (subgroup weighted-mean kernel). All inputs are printed values taken from the JATS table; no value was read from a figure image.

Sex, BMI and hypertension-stage rows (chk-1, chk-2, chk-3). Each row sums to the printed arm totals (98 and 102) and to the printed total (200). Every printed percentage reproduces at one decimal. Derived examples: 69/98 = 70.4%, 70/102 = 68.6%, 139/200 = 69.5%.

Blood pressure weighted means (chk-4, chk-5, chk-6). Screening SBP: (98 x 166 + 102 x 168) / 200 = 167.02, which rounds to the printed 167. Enrollment SBP: (98 x 160 + 102 x 162) / 200 = 161.02, which rounds to the printed 161. Screening DBP: (98 x 101 + 102 x 99) / 200 = 99.98, which rounds to the printed 100. Allowing each arm SD its half-unit rounding bound, the pooled-SD identity gives feasible ranges of 16.49 to 17.48 (screening SBP, printed 17), 18.98 to 19.97 (enrollment SBP, printed 19) and 10.59 to 11.58 (screening DBP, printed 11). All printed totals fall inside their feasible ranges.

Table 2 arithmetic. Differences between printed arm values were compared with printed effect estimates. Two differ by one point from the arm difference: 24-week moderate-severe hypertension (7% minus 25% = -18, printed -17) and 48-week retention (83% minus 50% = 33, printed 32). Allowing each printed arm value its half-unit rounding bound, the feasible arm-difference intervals are (-19, -17) and (32, 34), and each printed effect overlaps its interval within its own rounding bound, so both are compatible with rounding and are not counted. Table 2 denominators are not printed, so GRIM-type tests on those proportions were not run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The clean checks rest on two identities: a complete partition sums to its column total, and an arm-weighted mean and pooled SD must contain the printed overall value within rounding. Both hold for every audited row.

One row was examined and deliberately not entered as a check. In the random glucose row the arm counts are 4 (4.1% of 98) and 3 (2.9% of 102), which sum to 7, but the total cell prints "11 (5.5%)". That total cell is character-for-character identical to the total cell of the self-reported diagnosis row directly above it ("11 (5.5%)"). The diabetes row confirms which value is correct. Diabetes is either a self-reported diagnosis or random glucose of 11 mmol/L or more, so the overlap of the two sub-rows is fixed by inclusion-exclusion. Per arm, the overlap is 6 + 4 - 8 = 2 (intervention) and 5 + 3 - 7 = 1 (control), 3 in total. A glucose total of 7 gives 11 + 7 - 15 = 3, which matches. A glucose total of 11 would give 11 + 11 - 15 = 7, which contradicts the arm overlaps. The "11 (5.5%)" is therefore a single total cell copied from the row above, and the true total is 7 (3.5%). This is a transcription error of the kind the desk does not count as a finding, so no impossibility verdict is claimed.

The enrollment SD printed in the Results text (20) differs from the Table 1 total SD (19) and falls just outside the feasible pooled range (18.98 to 19.97). Table 1 matches the arithmetic, so the text value is treated as a text-level rounding or transcription difference and is not counted.

## Falsification Checks & Alternative Explanations

Table footnote check. The Table 1 footnote states that every denominator equals the column total except HIV testing. All six checks use the printed column totals 98, 102 and 200, and the HIV row was not checked.

Alternative denominators. The partition rows sum exactly to the printed totals, and every printed percentage reproduces with those totals, so no alternative denominator is needed.

Rounding. Every weighted mean and pooled SD comparison allows the half-unit rounding bound of each printed value. No printed value is outside its feasible range.

Random glucose total. The alternatives considered were a hidden subset denominator (ruled out: a subset could not raise the total above the arm sum), and a copy of the adjacent total cell (supported by the identical cell above and by the diabetes inclusion-exclusion arithmetic). Because the benign copy-error explanation fits every printed value, the row is not counted.

## Limitations & Scope of Verdict

The scope is the Table 1 count, percentage and summary arithmetic and the Table 2 difference arithmetic, computed from the PMC JATS text. The ClinicalTrials.gov records were retrieved and hashed in the source snapshot but were not used for any numerical check. The Table 2 analysis is limited to rounding feasibility because its denominators are not printed. The REPRODUCED_CLEAN verdict covers only the six checks listed. The random glucose total cell and the Results-text enrollment SD are noted as transcription-level discrepancies and do not bear on the trial conduct or the reported treatment effects.
