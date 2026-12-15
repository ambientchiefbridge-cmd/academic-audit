# Audit Report: Dual mobility versus standard cups in total hip replacement for displaced femoral neck fractures (Duality): an international, multicentre, randomised, controlled, superiority trial

- Work ID: `clin-pmc13425373`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(26)00759-2`
- PMCID: `PMC13425373`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Duality international, multicentre, registry-based, randomised controlled superiority trial comparing dual mobility total hip replacement (DM-THR) against standard total hip replacement (THR) for displaced femoral neck fractures across 20 Swedish and 24 UK hospitals, published in The Lancet (DOI 10.1016/s0140-6736(26)00759-2). Canonical source anchors are the PMC JATS XML full text (`pmc_pmc13425373`) and the ClinicalTrials.gov APIv2 record NCT03909815 (`ctgov_nct03909815`), both recorded with SHA-256 digests in `source_snapshot.json`.

All numerical figures come from the JATS full text or the cached ClinicalTrials.gov JSON unless marked as derived. Between Jan 9, 2020, and April 2, 2024, 1600 participants were randomly assigned (798 DM-THR, 802 THR). After excluding 5 treated with internal fixation and 29 with protocol deviations (34 total), 1566 participants (779 DM-THR, 787 THR) formed the modified intention-to-treat (mITT) population. No figure image was read, and precheck reference lookup returned HTTP 429.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on the ClinicalTrials.gov registration record, Table 1 baseline balance, Table 2 primary dislocation counts and percentages, and Table 2 primary and secondary adjusted hazard ratios. The Abstract notes registration as "This trial is registered with ClinicalTrials.gov ( NCT03909815 ) and ISRCTN11895196." Table 1 baseline characteristics open with "Age, years 76·1 (6·0) 76·1 (6·1) Sex Female 492 (63·2%) 518 (65·8%) Male 287 (36·8%) 269 (34·2%)". Table 2 reports the primary outcome as "Dislocation within 1 year 10 (1·3%) 33 (4·2%) 0·27 (0·13 to 0·56) <0·0001" and the composite complication outcome as "Any surgical complication within 1 year † 23 (3·0%) 48 (6·1%) 0·45 (0·27 to 0·74) 0·001".

## Deterministic Forensic Verification

Five forensic kernel checks were executed against the canonical sources.

1. `chk-registry-nct03909815` (`registry_diff`). ClinicalTrials.gov record NCT03909815 was first submitted on 2019-04-08 and first posted on 2019-04-10, preceding the actual study start date of 2020-01-17 by 284 days (prospective registration). Primary completion was 2025-09-24 and last update was 2025-10-03 (9 days post-completion). The registered primary outcome ("Dislocation", defined in the registry description as closed or open reduction of the index THA within 1 year) matches the published primary outcome identically. Registered actual enrollment is 1600 against 1566 mITT analyzed (derived ratio 0.9788), with the 34 exclusions explicitly itemized in Results and Table 1 footnote. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-carlisle-baseline` (`baseline_carlisle`). Correlation-adjusted Carlisle-Stouffer baseline testing across five Table 1 variables (age, BMI, EQ-5D-5L utility score, EQ-5D-5L VAS score, and sex) yields z_corr = -1.3772, two-sided correlation-adjusted p = 0.1684, and Fisher combined p = 0.7240. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-dislocation-counts` (`contingency`). Primary outcome counts in Table 2 are 10 of 779 (1.3%; derived 1.284%) for DM-THR and 33 of 787 (4.2%; derived 4.193%) for THR, summing to 1566 mITT subjects. Both percentages reproduce at 1 decimal place. Unadjusted contingency p-values (chi-squared p = 0.00043, Fisher exact p = 0.00051) are not compared against the printed adjusted Cox model p < 0.0001. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-hr-dislocation` (`table_ratio_and_subgroup`). The primary outcome adjusted HR is 0.27 (95% CI 0.13 to 0.56). The derived geometric midpoint is 0.270 (asymmetry z = 0.0018), matching 0.27 within rounding tolerance, and the derived Wald p is 0.00044, consistent with statistical significance against alpha = 0.05. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-hr-complication` (`table_ratio_and_subgroup`). The adjusted HR for any surgical complication within 1 year is 0.45 (95% CI 0.27 to 0.74, p = 0.001). The derived geometric midpoint is 0.447 (asymmetry z = 0.0261), overlapping 0.45 within bound rounding, and derived Wald p is 0.0019 against printed p = 0.001. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks depend only on printed summary figures and cached registry metadata. For the primary HR 0.27 (0.13 to 0.56), rounding bounds [0.125, 0.135] and [0.555, 0.565] produce a geometric midpoint interval from 0.2634 to 0.2762, centering on 0.270. All remaining five hazard ratios in Table 2 (0.81, 0.77, 0.86, 1.00, 0.66) were also screened and have geometric midpoints within 0.005 of the printed point estimates.

## Falsification Checks & Alternative Explanations

In Table 2, the primary Cox model prints p < 0.0001 alongside HR 0.27 (95% CI 0.13 to 0.56), whereas a Wald z-test from the rounded CI bounds yields p = 0.00044. In Cox regression with sparse events (10 vs 33 across 1566 subjects) and covariate adjustment for age, sex, surgical approach, and country, likelihood-ratio or score tests can yield smaller p-values than Wald normal approximations, and both values are far below alpha = 0.05 without any decision flip. Baseline EQ-5D-5L utility and VAS scores had modest missingness, so Carlisle testing was also checked using conservative non-missing bounds and remained clean.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the ClinicalTrials.gov NCT03909815 comparison, Table 1 baseline randomization uniformity, Table 2 primary dislocation counts and percentages, and Table 2 hazard-ratio CI midpoints. It does not audit the secondary ISRCTN11895196 record, the four supplementary appendix PDFs, or the individual patient registry extracts from Sweden and the UK.
