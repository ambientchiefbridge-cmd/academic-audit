# Audit Report: The third Intensive Care Bundle with Blood Pressure Reduction in Acute Cerebral Haemorrhage Trial (INTERACT3): an international, stepped wedge cluster randomised controlled trial

- Work ID: `clin-pmc10401723`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)00806-1`
- PMCID: `PMC10401723`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the INTERACT3 stepped wedge cluster randomised trial in The Lancet (DOI 10.1016/s0140-6736(23)00806-1), audited under the clinical-trials track. The canonical anchors are the JATS XML full text (`pmc_pmc10401723`) and the ClinicalTrials.gov record NCT03209258 (`ctgov_nct03209258`), both hashed in `source_snapshot.json`.

All numerical values below are printed unless labelled as derived. Between Dec 12, 2017, and Dec 31, 2021, 10 857 patients were screened, 3821 were excluded, and 7036 patients from 121 hospitals formed the modified intention-to-treat population (3221 care bundle, 3815 usual care). Primary outcome data on the modified Rankin scale (mRS) at 6 months were available for 2892 patients in the care bundle group and 3363 in the usual care group (total n=6255). The JATS file contains three tables (Tables 1, 2, and 3) and three figure captions; no figure image was read.

## Audited Claims & Verbatim Quotes

Six claims were verified against the cached XML and registry JSON: Table 1 baseline sex counts by group (`Sex Female 1146 (35·6%) 1387 (36·4%) Male 2075 (64·4%) 2428 (63·6%)`), Table 1 continuous baseline characteristics (`Age, years 61·8 (12·6) 62·1 (12·6)` plus BMI, systolic blood pressure, and diastolic blood pressure), ClinicalTrials.gov registration (`NCT03209258`), the unadjusted primary ordinal mRS shift (`0·86 (0·76 to 0·97) p=0·015`), the covariate-adjusted primary mRS shift (`0·84 (0·73 to 0·97) p=0·017`), and 6-month mortality (`0·77 (0·63 to 0·95) p=0·015`).

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Care bundle sex counts (1146 female, 2075 male) sum to 3221, and usual care counts (1387 female, 2428 male) sum to 3815, giving 7036 total. All four printed 1-decimal percentages (35.6%, 64.4%, 36.4%, 63.6%) match exact values. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across age, BMI, systolic blood pressure, and diastolic blood pressure, the correlation-adjusted Carlisle-Stouffer Z is -1.7194 (two-sided correlation-adjusted p=0.0855; Fisher combined p=0.5226). No baseline randomization anomaly appears. Verdict: REPRODUCED_CLEAN.
3. `chk-registry-nct03209258` (`registry_diff`): NCT03209258 was submitted on 2017-07-01, 164 days before the trial start date (2017-12-12), and the trial was also registered on ChiCTR-IOC-17011787. The registered primary outcome (mRS shift at 6 months) matches the published primary outcome. Registered actual enrollment is 7067 against 7036 analyzed (ratio 0.9956); the paper discloses that one hospital was withdrawn and its enrolled patients' data were deleted because regulatory approval was not obtained. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-mrs-unadjusted` (`table_ratio_and_subgroup`): For OR 0.86 (95% CI 0.76 to 0.97, p=0.015), the derived geometric midpoint is 0.859 (asymmetry z=0.0252) and implied Wald p is 0.0155. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-mrs-adjusted` (`table_ratio_and_subgroup`): For adjusted OR 0.84 (95% CI 0.73 to 0.97, p=0.017), the derived geometric midpoint is 0.841 (asymmetry z=0.0241) and implied Wald p is 0.0159. Verdict: REPRODUCED_CLEAN.
6. `chk-t3-death-6m` (`table_ratio_and_subgroup`): For 6-month death OR 0.77 (95% CI 0.63 to 0.95, p=0.015), the derived geometric midpoint is 0.774 (asymmetry z=0.0445) and implied Wald p is 0.0132. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every audited table count, percentage, baseline balance statistic, registry milestone, and regression odds ratio is verified directly against printed values and canonical sources. In addition, an independent arithmetic scan across all percentage entries in Tables 1 and 2 found zero rounding or denominator mismatches. Missing primary outcome counts also reconcile exactly: 3221 minus 2892 equals 329 (222 lost to follow-up plus 107 missing final mRS), and 3815 minus 3363 equals 452 (374 lost to follow-up plus 78 missing final mRS).

## Falsification Checks & Alternative Explanations

One non-quantitative editorial discrepancy was observed and is recorded without counting as a forensic failure: Figure 3's caption and one sentence in the Results prose refer to "mRS at 90 days" and "death or disability at 90 days", whereas the Abstract, Methods, Table 3, and Discussion consistently specify 6 months as the assessment timepoint (matching NCT03209258). Because Table 3 and NCT03209258 match at 6 months and all point estimates, confidence intervals, and p values align, this reflects a text-and-caption wording slip rather than an analytical error.

Alternative calendar-time adjustment (post-hoc change from study period to 6-month calendar time windows after unmasking heterogeneity in cluster transition dates) is explicitly disclosed in both the Statistical analysis and Results sections, along with the null result when using the originally planned study-period model.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the verified Table 1 baseline counts and continuous summaries, ClinicalTrials.gov alignment, and Table 3 primary and mortality odds ratios. It does not re-estimate individual-patient mixed-effects ordinal regression models, post-hoc restricted cubic spline models, or supplementary appendix tables, which lie outside the JATS XML and NCT JSON anchors.
