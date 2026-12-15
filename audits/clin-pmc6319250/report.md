# Audit Report: Radiotherapy plus cisplatin or cetuximab in low-risk human papillomavirus-positive oropharyngeal cancer (De-ESCALaTE HPV): an open-label randomised controlled phase 3 trial

- Work ID: `clin-pmc6319250`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32752-1`
- PMCID: `PMC6319250`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the De-ESCALaTE HPV open-label randomised phase 3 trial comparing radiotherapy plus cisplatin versus radiotherapy plus cetuximab in 334 patients with low-risk HPV-positive oropharyngeal cancer across 32 centres, published in The Lancet (DOI `10.1016/s0140-6736(18)32752-1`). The canonical anchor is the PubMed Central JATS XML (`pmc_pmc6319250`), hashed in `source_snapshot.json`.

All numerical values below come from the printed tables and text unless labelled as derived. Between Nov 12, 2012, and Oct 1, 2016, 334 patients were randomly assigned (166 cisplatin, 168 cetuximab). Seven patients withdrew before starting treatment, leaving 162 cisplatin and 165 cetuximab treated patients (shown in Table 3), and 159 and 162 in the per-protocol cohort. The trial is registered with ISRCTN (ISRCTN33522080). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover the Results radiotherapy-interruption percentages, Table 1 sex and tumour-stage counts, and the Results 2-year overall survival and recurrence hazard ratios. Exact locators appear in `proof.json`. In Results (`cesec100`), the radiotherapy paragraph reads "Radiotherapy interruptions or modifications occurred in 12 (9%) patients receiving cisplatin and 14 (7%) receiving cetuximab." Survival and recurrence sentences read "HR 5·0 [95% CI 1·7-14·7], log-rank p=0·0012" and "3·4 [1·6-7·2]; log-rank p=0·0007".

## Deterministic Forensic Verification

1. `chk-res-radiotherapy-interruptions` (contingency). Against the treated denominators used in Table 3 and the adjacent treatment-delivery sentences (162 cisplatin, 165 cetuximab), 12/162 equals 7.41% (7% rounded) rather than 9%, and 14/165 equals 8.48% (8% rounded) rather than 7%. Against the randomised denominators (166 and 168), the ratios are 7.23% and 8.33%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-sex-by-arm` (contingency). Table 1 sex counts (132 men and 34 women in cisplatin; 134 men and 34 women in cetuximab) sum to 166 and 168 (266 men, 68 women, total 334), and all printed percentages (80%, 20%) reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-tumour-stage` (contingency). Table 1 TNM 7 stage counts (109 T1-T2 and 57 T3-T4 in cisplatin; 107 and 61 in cetuximab) sum to 166 and 168 (334 total), and all four percentages (66%, 34%, 64%, 36%) reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-res-os-hr` (table_ratio_and_subgroup). The 2-year overall survival HR 5.0 (95% CI 1.7-14.7; p=0.0012) has geometric midpoint 4.999 (asymmetry z = 0.0004) and excludes 1.0. Verdict: REPRODUCED_CLEAN.
5. `chk-res-recurrence-hr` (table_ratio_and_subgroup). The 2-year recurrence HR 3.4 (95% CI 1.6-7.2; p=0.0007) has geometric midpoint 3.394 (asymmetry z = 0.0045) and excludes 1.0. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Comparing the printed numbers against the treated and per-protocol denominators shows that the percentages (9% and 7%) or counts (12 and 14) were swapped between arms: 14/162 equals 8.64% (9% rounded) and 12/165 equals 7.27% (7% rounded). Outside the checked items, minor half-integer rounding quirks appear in Table 1 for cetuximab planned PEG use (58/168 = 34.52% printed as 34%, and 110/168 = 65.48% printed as 66%, 0.024 percentage points from 34.5%/65.5%) and in five cells of Table 3 where 4/162 = 2.47% or 9/165 = 5.45% were rounded up by 1 percentage point (matching 159/162 denominators).

## Falsification Checks & Alternative Explanations

No missing-data subset can reconcile 14 (7%) in the cetuximab arm: for 14 divided by D to round to 7% (below 7.5%), D must be at least 187, which exceeds the total 168 randomised patients in the cetuximab group. Similarly, 12 divided by D rounding to 9% requires D between 127 and 141, which contradicts the adjacent sentence stating that all 334 patients received at least 65 Gy and 332 (99%) received intensity-modulated radiotherapy.

## Limitations & Scope of Verdict

The confirmed defect is confined to the radiotherapy-interruption percentages in Results. All primary toxicity comparisons (4.81 vs 4.82 events per patient, p=0.98), survival and recurrence hazard ratios, and Table 1 baseline counts stand intact. Individual patient timelines, the online appendix, and ISRCTN33522080 were not examined.
