# Audit Report: Global, regional, and national comparative risk assessment of 84 behavioural, environmental and occupational, and metabolic risks or clusters of risks, 1990-2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc5614451`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32366-8`
- PMCID: `PMC5614451`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2016 (GBD 2016) comparative risk assessment published in *The Lancet* (DOI `10.1016/s0140-6736(17)32366-8`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5614451`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study evaluates 84 behavioural, environmental and occupational, and metabolic risks or clusters of risks and 481 risk-outcome pairs across 195 countries and territories from 1990 to 2016. All uncertainty intervals in Tables 3 and 4 are Bayesian `95% UI` bounds across posterior draws and were not evaluated as frequentist log-ratio confidence intervals.

## Audited Claims & Verbatim Quotes

Five quantitative checks were anchored to Table 1 (`tbl1`) and Table 4 (`tbl4`). In Table 1 (`Descriptive cataloguing of the epidemiological evidence`), four RCT evidence rows read: `"No access to handwashing facility Lower respiratory infections 8 0 50"`, `"Diet high in sugar-sweetened beverages Body-mass index 10 0 60"`, `"Diet low in polyunsaturated fatty acids Ischaemic heart disease 8 0 75"`, and `"High systolic blood pressure Atrial fibrillation and flutter 20 5 60"` (reporting `n` RCTs, `%` significant in the opposite direction, and `%` null). In Table 4, the top row reads `"All risk factors: all causes 31 848·45 (31 122·54 to 32 552·54) 32 756·24 (31 855·63 to 33 694·29)"` thousand attributable deaths in 2006 and 2016.

## Deterministic Forensic Verification

Five deterministic checks were executed by the repository verification kernel.

1. `chk-t1-handwashing-lri-rcts` (contingency): `8` RCTs with `0%` (`0/8`) opposite and `50%` (`4/8`) null findings reproduce cleanly. Verdict: clean.
2. `chk-t1-ssb-bmi-rcts` (contingency): `10` RCTs with `0%` (`0/10`) opposite and `60%` (`6/10`) null findings reproduce cleanly. Verdict: clean.
3. `chk-t1-pufa-ihd-rcts` (contingency): `8` RCTs with `0%` (`0/8`) opposite and `75%` (`6/8`) null findings reproduce cleanly. Verdict: clean.
4. `chk-t1-sbp-afib-rcts` (contingency): `20` RCTs with `5%` (`1/20`) opposite and `60%` (`12/20`) null findings reproduce cleanly. Verdict: clean.
5. `chk-t4-all-risks-ui` (regression consistency): Global 2016 all-risk attributable deaths (`32 756.24` thousand) lie strictly inside `[31 855.63, 33 694.29]`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Expanding beyond the five anchored checks, all `311` integer study-count and rounded-percentage pairs across the `289` rows of Table 1 (`RCTs`, `Prospective observational studies`, and `Case-control studies`) were tested for integer numerator feasibility (`k / n` rounding to the printed integer percentage): all `311` pairs (`100%`) are arithmetically feasible. In Table 3, all `384` male and female summary exposure value (SEV) percentage-change cells agree with `(v2 - v1) / v1` within underlying precision (`15` cells differ from rounded inputs by `> 1.5` percentage points solely because baseline SEVs are `<= 0.35`). In Table 4, `535` pairs of `2006` and `2016` deaths and DALYs agree with printed percentage changes (`32` small-magnitude rows `< 0.3` thousand differ by `> 1.5` percentage points due to rounding of tiny counts).

## Falsification Checks & Alternative Explanations

We scanned all `81` rows of Table 3 and all `566` rows of Table 4 for uncertainty-interval containment violations (`point < lower` or `point > upper`): zero violations occurred across every row and column. Note that Table 4 risk-factor attributable deaths and DALYs are not additive across individual risks because of joint mediation and overlapping population-attributable fractions, so additive conservation across separate risks was properly not applied.

## Limitations & Scope of Verdict

The clean verdict covers the audited Table 1 study-count and percentage-feasibility checks, Table 3 SEV percentage-change screening, and Table 4 attributable-burden percentage-change and uncertainty-interval containment checks. DisMod-MR 2.1 exposure models, relative-risk meta-regressions, and theoretical minimum risk exposure level derivations were not re-estimated from primary studies.
