# Audit Report: Long COVID after breakthrough SARS-CoV-2 infection

- Work ID: `psyc-pmc9307472`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-022-01840-0`
- PMCID: `PMC9307472`
- Journal: Nature Medicine, 2022

## Target Work & Canonical Source Anchors

The target is a 2022 observational study of veterans in the US Veterans Health Administration. It compares 33,940 people with a breakthrough SARS-CoV-2 infection (infection after complete vaccination) with a contemporary control group of 4,983,491 users with no positive test, and with a second group of 113,474 people infected without prior vaccination. Outcomes are death and post-acute sequelae of SARS-CoV-2 infection (PASC), measured from 30 days after the positive test. Hazard ratios come from overlap-weighted Cox survival models, and excess burden is expressed per 1,000 persons at six months.

The audit used the JATS full text cached from the PMC record. The supplementary data file, the figure images and the extended data figures were not retrieved. Every quotation below was taken from the cached text with the verification tool, and every printed number comes from the text or from Extended Data Table 1.

![Mechanism diagram of the hazard-ratio checks and the fatigue transcription slip](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four groups of claims were checked.

1. The main-text death hazard ratio for breakthrough infection against the contemporary control. The Results give "HR = 1.75, 95% CI: 1.59, 1.93".
2. The positive-control fatigue hazard ratio in Extended Data Table 1A. The contemporary-control row gives "2.79 (2.57, 3.03)" and the historical-control row gives "2.93 (2.68, 3.21)".
3. The same positive-control fatigue estimate in the Results text, which reads "HR = 2.79 (2.57, 303)".
4. The method for the hazard ratios. The Methods state "Weights were then applied to Cox survival models to estimate HRs".

## Deterministic Forensic Verification

Four checks are sealed in this bundle: three `table_ratio_and_subgroup` checks in log-ratio CI midpoint mode and one `claim_consistency` matched check. Three checks reproduce and one records a discrepancy.

The death hazard ratio reproduces. The geometric midpoint of the printed interval is sqrt(1.59 x 1.93) = 1.7517 (derived), which rounds to 1.75 and differs from the printed estimate by 0.0010 on the log scale (derived). Sealed as chk-hr-death-main.

The fatigue contemporary-control interval reproduces. The geometric midpoint is sqrt(2.57 x 3.03) = 2.7905 (derived), which rounds to 2.79. Sealed as chk-hr-fatigue-contemp.

The fatigue historical-control interval reproduces. The geometric midpoint is sqrt(2.68 x 3.21) = 2.9331 (derived), which rounds to 2.93. Sealed as chk-hr-fatigue-hist.

The fatigue upper limit does not agree between the text and the table. The text prints 303 and the table prints 3.03; the gap is 299.97 (derived). The point estimate 2.79 is the same in both places. Sealed as chk-hr-fatigue-typo with a `CLAIM_CONSISTENCY_MISMATCH` verdict.

Items not sealed, with reasons:

- Main-text sequelae hazard ratio, 1.50 (1.46, 1.54). The geometric midpoint is 1.4997 (derived), which is consistent, but it was not sealed as a separate kernel check.
- The other main-text hazard ratios in the Results (for example 2.48 (2.33, 2.64) and 2.43 (2.18, 2.71)). Each was checked by hand on the log scale and the geometric midpoints agree with the printed estimates to within rounding (derived). They were not sealed.
- The eighteen negative control rows: six outcome controls in Extended Data Table 1A and twelve negative exposure control outcomes in Extended Data Table 1B. Each geometric midpoint is within 0.01 of the printed estimate (derived). They were not sealed.
- Burden estimates, for example 13.36 (11.36, 15.55) excess deaths per 1,000 persons. These are differences on the absolute scale; the kernel has no mode for them, and the source data were not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

The fatigue discrepancy is most likely a dropped decimal point. Writing 3.03 as 303 produces exactly the value in the text, and no other reading of the paper gives 303. A value of 303 as an upper limit would be about 109 times the point estimate (303 / 2.79 = 108.6, derived), which does not fit a ratio interval centred on 2.79 (the geometric midpoint from the printed table is 2.7905, derived). The table's 3.03 is consistent with the printed point estimate and the lower limit 2.57.

The effect of this slip on the paper's conclusions is small. The fatigue row is a positive control, included to show the approach reproduces a known association. The text discrepancy affects only how that control is reported and does not change its direction or its size. The headline death and post-acute sequelae hazard ratios were not affected by any check in this bundle, and their intervals reproduce.

If the Results sentence and the table were both correct under some other reading, the difference would have to come from a second comparison or a rescaling that the paper does not describe. None is described, so the most conservative reading is a transcription error in one place.

## Falsification Checks & Alternative Explanations

For the fatigue discrepancy, the alternative explanations considered were a different scale, a per-unit rescaling, and a second comparison. The paper states none of them, and the table value is the only figure consistent with the printed point estimate. The text value is therefore treated as a transcription error, and the alternative is recorded as not supported by the paper.

For the two positive-control rows and the death row, no falsification was needed because each reproduces. The methods quote about Cox survival models was recorded for each reproduced row so that the model class behind the intervals is stated.

No check in this bundle depends on the figure images, the supplement or any outside data. Every number in this report was computed from a printed value in the cached text or in Extended Data Table 1.

## Limitations & Scope of Verdict

The verdict covers only the four sealed checks. It does not refit the Cox models, does not assess the overlap-weighting method or the covariate choices, and does not check the burden estimates, the historical-control population or the influenza comparison. The supplementary data tables, the extended data figures and the figure images were not retrieved, so no value from them is used.

The verdict is FINDING_CONFIRMED because one kernel-checkable transcription error was found, in a positive-control row. The headline impact is marked as not affected, because the error is outside the headline death and sequelae results and the headline results were not refit here.
