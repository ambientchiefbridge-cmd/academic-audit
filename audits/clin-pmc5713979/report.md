# Audit Report: Continuous glucose monitoring in pregnant women with type 1 diabetes (CONCEPTT): a multicentre international randomised controlled trial

- Work ID: `clin-pmc5713979`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32400-5`
- PMCID: `PMC5713979`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the CONCEPTT multicentre, open-label, international randomised controlled trial evaluating real-time continuous glucose monitoring (CGM) in women with type 1 diabetes who were pregnant or planning pregnancy across 31 hospitals (DOI 10.1016/s0140-6736(17)32400-5). The canonical anchors recorded in `source_snapshot.json` are the JATS XML full text (`pmc_pmc5713979`) and ClinicalTrials.gov record NCT01788527 (`ctgov_nct01788527`). Between March 25, 2013, and March 22, 2016, 325 women were randomly assigned (215 pregnant: 108 CGM, 107 control; 110 planning pregnancy: 53 CGM, 57 control).

## Audited Claims & Verbatim Quotes

Five claims were verified: (1) Table 2 34-week HbA1c target attainment (`63/95 (66%) 48/92 (52%) 0·0601`); (2) Table 4 large-for-gestational-age neonates (`53 (53%) 69 (69%) 0·0210` out of 100 assessed per group); (3) Table 5 adverse event rate ratio (`Number of events 109 78 RR 1·4 (1·0-1·8) 0·041`); (4) Table 1 continuous baseline characteristics for the pregnant cohort (`n=108` vs `n=107`); and (5) trial registration `NCT01788527`.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

1. `chk-t2-hba1c-target-34w` (`contingency`): REPRODUCED_CLEAN. HbA1c target counts (`63/95 = 66.32%` and `48/92 = 52.17%`) reproduce the printed 66% and 52% at 0 decimals.
2. `chk-t4-lga-neonatal` (`contingency`): REPRODUCED_CLEAN. Large-for-gestational-age counts (`53/100` and `69/100`) match 53% and 69% exactly; derived uncorrected chi-square `p = 0.0204` and Fisher exact `p = 0.0294` align with the adjusted logistic regression `p = 0.0210`.
3. `chk-t5-ae-rate-ratio` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(1.0, 1.8)` is `1.342`, with bound-rounding interval `[1.289, 1.394]` overlapping `[1.35, 1.45)` at 1-decimal rounding.
4. `chk-baseline-carlisle-pregnant` (`baseline_carlisle`): REPRODUCED_CLEAN. Across 8 continuous baseline variables in the pregnant cohort (`n1 = 108, n2 = 107`), the independent Stouffer z-score is `-0.897` (`p = 0.370`) and the correlation-adjusted z-score (`max_corr = 0.5`) is `-0.423` (`p = 0.672`).
5. `chk-registry-nct01788527` (`registry_diff`): REPRODUCED_CLEAN. NCT01788527 was submitted on 2012-12-19 (72 days before the March 2013 start), registered both pre-pregnant (24 weeks or conception) and pregnant (34 weeks gestation) HbA1c primary endpoints, and recorded actual enrollment of 325 matching the 325 randomized participants.

## Counterfactual Mechanism & Sensitivity Analysis

In Table 5 (`Participants with adverse events`), `51 (48%)` of 107 versus `43 (40%)` of 107 prints `OR 1·2 (0·8-1·8), p=0·35`. While the unadjusted crude odds ratio from `[[51, 56], [43, 64]]` is `1.356` and the crude risk ratio `(51/107)/(43/107)` is `1.186` (`1.2`), the printed interval `(0.8-1.8)` has geometric midpoint `1.200`, matching the printed `1.2` estimate (either covariate-adjusted OR or risk ratio). For Table 4 categorical outcomes, unadjusted Fisher exact tests match all printed non-significant p values (`0.13`, `0.68`, `1.0`, `0.10`, `0.18`, `0.57`, `0.19`, `0.31`, `0.62`, `0.43`, `0.17`), while the three adjusted significant outcomes (`0.0210`, `0.0250`, `0.0157`) sit slightly below their unadjusted Fisher p values (`0.0294`, `0.0381`, `0.0258`), consistent with covariate adjustment.

## Falsification Checks & Alternative Explanations

In Table 1, missing-data footnotes explain why one CGM participant withdrew before baseline assessments (`n=107` denominator for `Primiparous`, BMI categories, smoking, and hypoglycaemia rows despite `n=108` column header), and `44/107 = 41.12%`, `53/107 = 49.53%`, `33/107 = 30.84%`, `21/107 = 19.63%` all round cleanly to the printed percentages.

## Limitations & Scope of Verdict

This audit does not re-run the ANCOVA or logistic regression models controlling for baseline HbA1c and insulin delivery method from participant-level records, nor does it audit the supplementary tables for the planning-pregnancy cohort beyond registry alignment.
