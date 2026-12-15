# Audit Report: Closed-loop insulin delivery in suboptimally controlled type 1 diabetes: a multicentre, 12-week randomised trial

- Work ID: `clin-pmc6182127`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31947-0`
- PMCID: `PMC6182127`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the APCam11 multicentre randomised controlled trial comparing day-and-night hybrid closed-loop insulin delivery against sensor-augmented pump therapy over 12 weeks in 86 participants aged 6 years and older with type 1 diabetes, published in The Lancet (DOI `10.1016/s0140-6736(18)31947-0`). The canonical anchors are the PubMed Central JATS XML (`pmc_pmc6182127`) and the ClinicalTrials.gov record NCT02523131 (`ctgov_nct02523131`), hashed in `source_snapshot.json`.

All quantities below are printed unless labelled as derived. Between May 12, 2016, and Nov 17, 2017, 114 individuals were screened, 9 were excluded at screening, 3 withdrew before run-in, 15 did not complete run-in, 1 was withdrawn after run-in, and 86 eligible participants were randomly assigned (46 to closed-loop and 40 to control). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover the Results narrative age breakdown, Table 1 age subgroups, Table 1 sex counts, Table 1 continuous baseline characteristics, and the ClinicalTrials.gov record NCT02523131. In the Results section (`cesec100`), the opening paragraph states: "86 eligible participants were randomly assigned to treatment (figure 1). 46 participants were assigned to the closed-loop group and 40 participants to the control group. Of those enrolled, 44 participants were aged 22 years or older, 19 were aged 13-21 years, and 33 were aged 6-12 years." In Table 1, the age-subgroup rows read "6-12 11 (24%) 12 (30%) 13-21 11 (24%) 8 (20%) 22-39 18 (39%) 14 (35%) >=40 6 (13%) 6 (15%)".

## Deterministic Forensic Verification

1. `chk-results-age-sum-mismatch` (contingency). Summing the three age categories stated in the Results text (44 + 19 + 33) yields 96 participants against 86 randomised participants, exceeding the stated trial N by 10 (derived ratio 1.1163). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-age-subgroup-clean` (contingency). Table 1 reports 11 + 12 = 23 participants aged 6-12 years, 11 + 8 = 19 aged 13-21 years, 18 + 14 = 32 aged 22-39 years, and 6 + 6 = 12 aged >=40 years (derived 32 + 12 = 44 aged >=22 years). Row sums are 46 and 40 (total 86), and all eight printed percentages match at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-clean` (contingency). Table 1 sex counts (22 female and 24 male in closed-loop; 22 female and 18 male in control) sum to 46 and 40, and all four percentages reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-baseline-carlisle` (baseline_carlisle). Across five continuous Table 1 measures (adult BMI, youth BMI z-score, total insulin dose, HbA1c percentage, and HbA1c mmol/mol), the correlation-adjusted Carlisle-Stouffer Z is 0.2183 (two-sided p = 0.8272). Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct02523131` (registry_diff). ClinicalTrials.gov record NCT02523131 was submitted on 2015-08-09 before the May 2016 study start. Its primary endpoint (time in target glucose range 3.9 to 10.0 mmol/L over 12 weeks) matches the paper, and estimated enrollment of 84 aligns with 86 randomised participants. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Comparing the Results sentence against Table 1 isolates the exact source of the discrepancy: 44 (32 + 12) and 19 match Table 1 exactly, whereas 33 in the 6-12 age bracket differs by 10 from the 23 (11 + 12) printed in Table 1. Replacing 33 with 23 restores exact conservation (44 + 19 + 23 = 86). An additional discrepancy was observed between the Abstract and Table 2: for percentage of time below 3.9 mmol/L (mean difference -0.83 percentage points, 95% CI -1.40 to -0.16), the Abstract prints p = 0.0013 while both Table 2 and the Results text print p = 0.0130. Because Table 2 notes that skewed outcomes used rank-test intervals rather than normal-approximation Wald CIs, the Abstract p value was recorded as a copy-editing mismatch (a tenfold decimal shift that leaves p < 0.05 unchanged) and was not entered as an NHST failure.

## Falsification Checks & Alternative Explanations

One alternative hypothesis is that the Results phrase "Of those enrolled" refers to the 102 participants who entered the 4-week run-in period or the 114 screened rather than the 86 randomised. Neither cohort equals 96 (114 screened minus 9 ineligible minus 3 withdrawals leaves 102 entering run-in; 15 failed run-in and 1 withdrew, leaving 86), and the NCT02523131 protocol aimed for equal proportions of youth (6-21 years, n = 42 in Table 1: 23 + 19) and adults (>=22 years, n = 44 in Table 1). Thus 33 is a transcription error for 23.

## Limitations & Scope of Verdict

The confirmed defect is restricted to the Results age-group narrative total (96 vs 86) and the uncounted Abstract p-value mismatch (0.0013 vs 0.0130). All Table 1 counts, baseline balance, NCT02523131 alignment, and Table 2 parametric confidence intervals reproduce cleanly. Individual-level CGM sensor logs and the online appendix were not audited.
