# Audit Report: Vaginal progesterone prophylaxis for preterm birth (the OPPTIMUM study): a multicentre, randomised, double-blind trial

- Work ID: `clin-pmc5406617`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)00350-0`
- PMCID: `PMC5406617`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the OPPTIMUM multicentre randomised double-blind placebo-controlled trial by Norman and colleagues published in The Lancet in May 2016 (`10.1016/s0140-6736(16)00350-0`, `PMC5406617`). The trial randomised 1228 pregnant women at risk of preterm birth across 65 UK NHS hospitals and one Swedish hospital (610 placebo, 618 vaginal progesterone 200 mg daily; 1226 in the intention-to-treat population). The canonical source anchored in `source_snapshot.json` is the PMC JATS full-text XML (`pmc_pmc5406617`). The trial is registered at ISRCTN (`ISRCTN14568373`); no ClinicalTrials.gov NCT record is associated with this trial.

## Audited Claims & Verbatim Quotes

Four claims spanning secondary outcomes in Table 4, baseline balance in Table 1, and primary outcomes in Table 2 were anchored verbatim:

1. **Table 4 maternal treatment satisfaction percentage**: Under "Women's views", the row "Women's perception of treatment 1 month post-delivery (proportion extremely or fairly satisfied)" prints placebo `327` / `314 (96·0)` and progesterone `307` / `294 (95·6)` with OR `0·93 (0·42 to 2·04)` and p=`0·85`.
2. **Table 1 continuous baseline characteristics**: Nine continuous baseline variables with explicit sample sizes (`N`) in placebo and progesterone arms, starting with "Age (years) 610 31·4 (5·8) 615 31·5 (5·6)".
3. **Table 2 primary obstetric outcome**: "Fetal death or delivery <34 weeks of gestation 108/597 (18%) 96/600 (16%) 0·86 (0·64 to 1·17) 0·34 0·86 (0·61 to 1·22) 0·67".
4. **Table 2 primary neonatal outcome**: "Neonatal morbidity or death 60/587 (10%) 39/589 (7%) 0·62 (0·41 to 0·94) 0·02 0·62 (0·38 to 1·03) 0·072".

## Deterministic Forensic Verification

Three checks passed cleanly, while one secondary percentage check in Table 4 confirmed an arithmetic discrepancy:

1. `chk-t4-satisfaction-pct` (`contingency`): In the placebo arm, 314/327 = 96.024%, which rounds to the printed 96.0%. In the progesterone arm, 294/307 = 95.765%, which rounds to 95.8% rather than the printed 95.6% (a 0.165 percentage-point gap outside rounding bounds). No integer denominator produces 95.6% for numerator 294, and no integer numerator out of 307 produces 95.6% (293/307 = 95.44%). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across 9 continuous baseline variables (age, education years, height, weight, BMI, systolic blood pressure, diastolic blood pressure, cervical length, gestation at fibronectin testing), correlation-adjusted Carlisle-Stouffer Z is -1.819 (p=0.0689 at rho=0.5), consistent with randomized assignment. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-obstetric-or` (`table_ratio_and_subgroup`): Adjusted primary obstetric OR 0.86 (95% CI 0.61-1.22, p=0.67) yields geometric midpoint 0.8627, reproducing 0.86. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-primary-neonatal-or` (`table_ratio_and_subgroup`): Adjusted primary neonatal OR 0.62 (95% CI 0.38-1.03, p=0.072) yields geometric midpoint 0.6256, consistent with 0.62 within rounding bounds. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Testing all integer denominators from 294 to 5000 shows that 294/307 gives 95.765% and 294/308 gives 95.455%, leaving an empty interval between 95.55% and 95.65%. Conversely, for fixed denominator 307, 293/307 gives 95.440% and 294/307 gives 95.765%. Thus either the numerator was 293/307 with an additional transcription error, or 95.6% reflects a miscalculation or typographical error for 95.8% (or 294/307.5). Note that the printed odds ratio (`0.93`) and p-value (`0.85`) come from the mixed-effects logistic regression adjusting for previous pregnancy >=14 weeks and study centre random effects, rather than a crude 2x2 test (unadjusted 2x2 Fisher p=1.0).

## Falsification Checks & Alternative Explanations

All Table 4 footnotes were inspected. None indicate weighting, multiple imputation, or model-predicted margins for the maternal satisfaction row (which lacks any footnote symbol, while the placebo figure 314/327 = 96.02% matches raw integer division). One minor rounding-convention difference was also noted in Table 4 but not counted: under Neonatal infection, `positive CNS culture` prints `3 (7%)` out of `40`, where 3/40 = 7.5% (floor/truncation gives 7%, whereas standard round-half-up gives 8%). Across Tables 2, 3, and 4, all 49 odds and hazard ratio confidence intervals checked cleanly for log-scale symmetry.

## Limitations & Scope of Verdict

What still stands: all three primary outcomes (obstetric OR 0.86, neonatal OR 0.62, childhood cognitive score mean difference -0.48), Table 1 baseline randomization balance, and all primary and subgroup ratio confidence intervals stand intact. The confirmed finding affects only a single secondary patient-satisfaction percentage in Table 4 and does not alter the trial's clinical conclusions.
