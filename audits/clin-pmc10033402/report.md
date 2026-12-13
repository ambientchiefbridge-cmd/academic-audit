# Audit Report: Neoadjuvant chemotherapy plus nivolumab with or without ipilimumab in operable non-small cell lung cancer: the phase 2 platform NEOSTAR trial.

- Work ID: `clin-pmc10033402`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-022-02189-0`
- PMCID: `PMC10033402`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the phase 2 NEOSTAR platform report in Nature Medicine (DOI 10.1038/s41591-022-02189-0), classed under the clinical-trials track. The canonical anchors are the JATS full text (`pmc_pmc10033402`) and the ClinicalTrials.gov record NCT03158129 (`ctgov_nct03158129`), both recorded with SHA-256 hashes in `source_snapshot.json`.

Values in this section are printed unless labelled otherwise. The Results report 22 patients enrolled on the Nivo+CT arm and 22 on the Ipi+Nivo+CT arm. The Methods describe a Simon minimax two-stage design per arm, with 15 patients in stage 1 and 21 in total and an assumed historical MPR rate of 15%. The registry record lists an enrollment count of 101 with type ACTUAL. The JATS file contains one table (Table 1) and 15 figure entries. No figure image was read, so no value in this report was taken from a figure. The precheck reference lookup returned HTTP 429, so no reference-level citation checks were performed.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 sex and ECOG counts and percentages by arm, the registry primary outcome and enrollment, and three printed subgroup odds ratios with 95% confidence intervals. The verbatim locators are stored in each check in `proof.json`. The Table 1 sex row reads "Female 12 (55) 7 (32) Male 10 (45) 15 (68)". The ECOG row reads "ECOG PS—number (%) 0 10 (45) 16 (73) 1 12 (55) 6 (27)". The registry-linked sentence reads "multi-arm study ( NCT03158129 )". The odds-ratio sentences read "9.60 (95% CI 1.73-53.4)" for squamous histology, "23.6 (95% CI 1.11-498)" for former or current smokers, and "16.0 (95% CI 1.54-166)" for stage IIIA.

The primary MPR sentence reads "MPR rates were 32.1% (7/22, 80% confidence interval (CI) 18.7-43.1%)". That figure was not counted as a finding; see the Falsification section and the discrepancy list below.

## Deterministic Forensic Verification

Six checks were run with the repository's forensic verifiers.

1. `chk-t1-sex-by-arm` (contingency). The arm-by-sex counts are 12 and 10 for Nivo+CT and 7 and 15 for Ipi+Nivo+CT. Row totals are 22 and 22, matching the printed arm sizes. All four printed percentages (55, 45, 32, 68) reproduce at zero decimals. The derived two-sided Fisher exact p is 0.223. The paper prints no test for Table 1, so no p value was compared. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-ecog-by-arm` (contingency). The ECOG counts are 10 and 12 for Nivo+CT and 16 and 6 for Ipi+Nivo+CT. Row totals are 22 and 22. The four printed percentages (45, 55, 73, 27) reproduce at zero decimals. The derived two-sided Fisher exact p is 0.124, again unprinted. Verdict: REPRODUCED_CLEAN.
3. `chk-registry-nct03158129` (registry_diff). The registered primary outcome is "Major Pathologic Response (mPR)", and the paper's endpoint is MPR, giving a derived token overlap of 1.00. The registered enrollment is 101 against 44 analyzed (22 plus 22), a derived ratio of 0.4356. The registry start date is 2017-06-16 and the first submission date is 2017-05-16, so registration preceded start by 31 days (derived), and the retrospective-registration rule does not flag. The enrollment-ratio rule does flag the difference. It is marked disclosed because the Methods state that the first two randomized arms were reported separately and that later arms are "expected to be analyzed and reported separately." Verdict: REPRODUCED_CLEAN under that disclosure.
4. `chk-or-squamous-9-60`. The derived geometric midpoint of the printed bounds is 9.61 (9.612 unrounded). Rounding the bounds gives a midpoint range of 9.593 to 9.630, which overlaps the printed rounding interval 9.595 to 9.605. Verdict: REPRODUCED_CLEAN.
5. `chk-or-smoker-23-6`. The derived geometric midpoint is 23.51. The bound-rounding range is 23.446 to 23.576, which overlaps the printed rounding interval 23.55 to 23.65 only between 23.55 and 23.576. The printed value is feasible but sits at the edge of the range. Verdict: REPRODUCED_CLEAN.
6. `chk-or-stage-iiia-16-0`. The derived geometric midpoint is 15.99. The bound-rounding range is 15.939 to 16.039, which overlaps the printed rounding interval 15.95 to 16.05. Verdict: REPRODUCED_CLEAN.

The odds-ratio checks assume symmetric intervals on the log scale. The Methods name a univariate logistic regression but do not state the interval construction, so this assumption is part of each verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed quantities were recomputed and which were not. Every check that passed depends only on printed counts, printed percentages, or printed interval bounds.

The one printed rate that does not follow from the printed counts is the MPR figure of 32.1% for the Nivo+CT arm. The derived count-based proportion is 7/22 = 31.8% (derived). The gap to the lower rounding bound of the printed value (32.05%) is 0.23 point. No count-based denominator reproduces the printed value. With 21 evaluable patients, 7/21 is 33.3% (derived), and with 22 it is 31.8%. The Methods and the figure footnote state that the MPR rate is a uniformly minimum variance unbiased estimator (UMVUE) following Jung and Kim. That estimator depends on the stage-1 count, which the paper does not print, so the printed 32.1% cannot be recomputed here. For that reason the gap is listed as a discrepancy and not counted.

The sensitivity of the odds-ratio checks to rounding is small. The derived width of the bound-rounding range is 0.037 for the squamous ratio, 0.130 for the smoker ratio, and 0.100 for the stage IIIA ratio. In each case the printed point estimate lies inside that range. The counterfactual in each check's `counterfactual_summary` field uses only these derived quantities.

## Falsification Checks & Alternative Explanations

Alternative denominator. For the Table 1 percentages, 22 is the only denominator between 18 and 25 that reproduces all four ECOG percentages and all four sex percentages. Alternative explanation for the registry enrollment difference: the registry figure of 101 may include the earlier randomized arms. The paper's Introduction cites 44 patients in those arms (derived 101 minus 44 is 57, which matches no printed arm size), so this explanation is not confirmed by the printed text. The enrollment difference is therefore recorded as a disclosed scope difference and not as an undisclosed change.

Registry timing. The record's last update (2026-04-06) falls 509 days after the primary completion date of 2024-11-13 (derived). No pre-completion registry snapshot was available, so no amendment comparison could be made. This post-completion update is recorded as an observation, not as a divergence.

Adaptive-design statistics. The primary P values (0.036 and 0.00012 against the 15% historical rate) and the 80% confidence intervals are attributed in the Methods to the Koyama and Chen adjustment for the two-stage design. That adjustment depends on stage-1 data that are not printed, so these values were not recomputed. A naive exact binomial test would not be the paper's stated method and was not reported as a check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the six checks listed. It does not assess the primary efficacy estimates, the adaptive-design P values or intervals, survival outcomes, correlative analyses, or the biomarker data. The supplementary tables cited for the odds ratios (Supplementary Table 4) are not part of the audit's source snapshot, so those ratios were checked only against their printed bounds. The data deposit linked in the JATS record was not examined. The reference lookup returned HTTP 429 and no reference was checked.

Discrepancies seen but not counted: (a) the printed MPR of 32.1% versus the derived 31.8%, described above as the UMVUE estimate; (b) the printed R0 resection rate of 90% for 20/22, where 20/22 is 90.9% (derived), consistent with truncation rather than rounding; (c) the printed landmark EFS of 42% for 3/7, where 3/7 is 42.9% (derived), while the printed 47% for 7/15 is consistent with rounding of 46.7% (derived); (d) the registry enrollment of 101 against 44 analyzed, not reconciled from printed text; (e) the adaptive-design P values and intervals, which use a method the paper names but whose inputs are not printed.

Neutral reading: all six counted checks use printed values and deterministic recomputation. Where a value depends on a method whose inputs are not printed, the value is reported as not recomputed.
