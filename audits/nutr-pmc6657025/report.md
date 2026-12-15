# Audit Report: New WHO prevalence estimates of mental disorders in conflict settings: a systematic review and meta-analysis

- Work ID: `nutr-pmc6657025`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30934-1`
- PMCID: `PMC6657025`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the WHO systematic review and meta-analysis of mental disorder prevalence in conflict-affected populations published in *The Lancet* (2019; DOI `10.1016/s0140-6736(19)30934-1`, PMCID `PMC6657025`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6657025`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this work is a secondary systematic review and Bayesian meta-regression (`cesec30`, `cesec40`), not an interventional clinical trial.

The dataset encompasses `129` studies across `39` countries (`96` post-traumatic stress disorder, `70` depression, `38` anxiety disorder; `51` published between 2000 and 2017). Three numbered tables report comorbidity-adjusted all-disorder severity prevalence (`tbl1`), unadjusted disorder-specific prevalence by severity (`tbl2`), and comorbidity-adjusted age-standardised prevalence across disorder groups and severity tiers (`tbl3`).

## Audited Claims & Verbatim Quotes

Three deterministic checks verify additive partitioning in `tbl1` and `tbl3` expressed in the paper's burden metric of cases per 1000 population (`1% = 10 per 1000`).

1. Table 1 severity-tier partition (`tbl1`): `"Table 1 Point prevalence estimates for mental disorders in conflict-affected populations, adjusted for comorbidity Point prevalence (95% uncertainty interval) Severe disorder (severe anxiety, severe post-traumatic stress disorder, severe depression, schizophrenia, and bipolar disorder) 5·1% (4·0-6·5) Moderate disorder (moderate anxiety, moderate post-traumatic stress disorder, and moderate depression) 4·0% (2·9-5·5) Mild disorder (mild anxiety, mild post-traumatic stress disorder, and mild depression) 13·0% (10·3-16·2) Total 22·1% (18·8-25·7)"`
2. Table 3 disorder-comorbidity partition (`tbl3`): `"Table 3 Age-standardised point prevalence with 95% uncertainty intervals, adjusted for comorbidity Depression (without comorbid anxiety disorder) Any anxiety disorder (without comorbid depression) Any anxiety disorder with comorbid depression * Total Severe disorder 0·6% (0·2-1·3) 3·3% (2·1-4·7) 0·4% (0·1-1·0) 4·3% (3·1-5·6) Moderate disorder 1·1% (0·7-1·5) 2·2% (1·3-3·3) 0·8% (0·5-1·1) 4·0% (2·9-5·5) Mild disorder 3·7% (2·6-5·1) 6·8% (4·4-9·6) 2·6% (1·9-3·6) 13·0% (10·3-16·2) Total 5·3% (4·0-6·9) 12·1% (9·4-15·4) 3·8% (2·8-4·9) 21·2% (17·7-24·7) Estimates of any anxiety disorder include post-traumatic stress disorder. Totals might not equal sum of parts due to rounding."`
3. DisMod-MR Bayesian modeling rule (`cesec40`): `"We used a Bayesian meta-regression model and the adaptive Metropolis Markov-chain Monte Carlo method to draw samples from the posterior distribution of all model parameters simultaneously, with the modelling software package DisMod-MR 1.0. 16 , 28 To explain between-study variability in prevalence, we included a range of study-level and war-related covariates that had previously been shown to have significant associations with mental disorder prevalence. 10 We reported age-standardised point estimates based on the means of functions of these parameter draws, and uncertainty intervals (UIs) corresponding to the 2·5-97·5 percentile values. The UI provides an upper and lower bound that the model predicts to contain the true value with 95% certainty."`

## Deterministic Forensic Verification

1. `chk-t1-severity-conservation` (`supplement_conservation`): Scaling Table 1 percentages to cases per 1000 population, severe (`5.1%` -> `51`), moderate (`4.0%` -> `40`), and mild (`13.0%` -> `130`) mental disorders sum to `221` per 1000 (`22.1%`), matching the printed `22.1%` total with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-total-disorder-conservation` (`supplement_conservation`): Scaling Table 3 bottom-row totals to cases per 1000 population, depression without comorbid anxiety (`5.3%` -> `53`), any anxiety disorder without comorbid depression (`12.1%` -> `121`), and any anxiety disorder with comorbid depression (`3.8%` -> `38`) sum to `212` per 1000 (`21.2%`), matching the printed `21.2%` total exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-severe-disorder-conservation` (`supplement_conservation`): Scaling Table 3 severe-disorder cells to cases per 1000 population, `6 + 33 + 4` equals `43` (`4.3%`), matching the printed severe-disorder Total exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All printed uncertainty ranges in the manuscript are explicitly specified as DisMod-MR 1.0 Bayesian posterior `95% uncertainty intervals` (`2.5–97.5` percentile draws from adaptive Metropolis MCMC, `cesec40`) or Monte Carlo simulation intervals (`Ersatz`). Asymmetric intervals on prevalence bounds reflect posterior skewness and are methodologically expected rather than Wald approximation errors. Table 3's moderate row (`1.1 + 2.2 + 0.8 = 4.1%` vs printed `4.0%`) and mild row (`3.7 + 6.8 + 2.6 = 13.1%` vs printed `13.0%`) show minor 0.1 percentage-point differences explicitly covered by Table 3's rounding footnote (`"Totals might not equal sum of parts due to rounding."`).

## Falsification Checks & Alternative Explanations

We checked Table 1 and Table 3 footnotes and Methods (`cesec40`) for unstated exclusions. In `tbl1`, psychosis estimates (`schizophrenia` and `bipolar disorder`, drawn from GBD 2016 because only two primary conflict studies reported psychosis) are classified entirely under `Severe disorder`, explaining why `tbl1` Total (`22.1%`) and Severe (`5.1%`) exceed `tbl3` Total (`21.2%`) and Severe (`4.3%`) by `0.9` and `0.8` percentage points respectively. Results prose (`cesec60`) also aggregates `moderate to severe` prevalence (`4.0% + 5.1% = 9.1%`) as `"about 9%"`, which is numerically consistent.

## Limitations & Scope of Verdict

This audit is restricted to the JATS XML full text and tables and does not inspect external appendix files. No raw study-level extraction spreadsheets or GBD disability-weight simulation code were re-executed. Within those boundaries, all tested additive partitions in Tables 1 and 3 reproduce cleanly.
