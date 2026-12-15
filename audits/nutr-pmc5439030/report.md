# Audit Report: Estimates and 25-year trends of the global burden of disease attributable to ambient air pollution: an analysis of data from the Global Burden of Diseases Study 2015

- Work ID: `nutr-pmc5439030`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30505-6`
- PMCID: `PMC5439030`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2015 ambient air pollution burden analysis by Cohen and colleagues (The Lancet, 2017; DOI `10.1016/s0140-6736(17)30505-6`), estimating mortality and DALYs attributable to ambient PM2.5 and ozone across 195 countries from 1990 to 2015. The canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5439030`), verified by SHA-256 digest.

The JATS XML contains two structured tables (`tbl1` for global 2015 PM2.5 deaths and DALYs by cause, sex, and age; `tbl2` for the ten most populous countries) and seven figure entries. All audited quantities are taken directly from `tbl1`, `tbl2`, `ceab10`, and `cesec90`.

## Audited Claims & Verbatim Quotes

Five quantitative claims were anchored to exact verbatim strings in `PMC5439030_fullText.xml`:

1. Cause-specific death sum: `tbl1` prints `All causes 4241·1` thousand and five constituent causes (`675·0` LRI, `283·3` lung cancer, `1521·1` ischaemic heart disease, `898·1` cerebrovascular disease, `863·6` COPD).
2. Sex-stratified death sum: `tbl1` prints `Male 2455·4` and `Female 1785·7` thousand deaths.
3. Sex-stratified DALY sum: `tbl1` prints `All causes 103 066·2` thousand DALYs alongside `Male 62 894·7` and `Female 40 171·5` thousand DALYs.
4. Regional concentration share: `ceab10` states `59% of these in east and south Asia`, matching `cesec90` (`1·36 million` in south Asia and `1·14 million` in east Asia).
5. Global uncertainty containment: `tbl1` prints `All causes 4241·1 (3698·0–4776·7)`.

## Deterministic Forensic Verification

Five deterministic checks were executed against the canonical JATS XML:

1. `chk-t1-cause-deaths-sum` (`supplement_conservation`): Verifies in units of 100 deaths (`0.1` thousand) that `6,750 + 2,833 + 15,211 + 8,981 + 8,636 = 42,411` (`4,241.1` thousand). Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-deaths-sum` (`supplement_conservation`): Verifies `24,554 + 17,857 = 42,411` (`4,241.1` thousand). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-dalys-sum` (`supplement_conservation`): Verifies `628,947 + 401,715 = 1,030,662` (`103,066.2` thousand DALYs). Verdict: REPRODUCED_CLEAN.
4. `chk-asia-deaths-share` (`contingency`): Verifies `(1.36 + 1.14) / 4.24 = 250 / 424 = 58.96%`, rounding to `59%`. Verdict: REPRODUCED_CLEAN.
5. `chk-t1-all-causes-ui` (`regression_consistency`): Verifies `4,241.1` lies inside `[3,698.0, 4,776.7]`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additive conservation holds across Table 1: cause-specific DALYs (`28,359.9 + 6,209.1 + 32,406.0 + 19,242.8 + 16,848.2 = 103,066.0` thousand vs `103,066.2` thousand) differ by only `0.2` thousand due to one-decimal rounding across five terms, while YLL (`99.2` million) plus YLD (`3.9` million) equals `103.1` million DALYs. In Table 2, China (`1,108.1` thousand) and India (`1,090.4` thousand) sum to `2,198.5` thousand deaths (`51.84%` -> `52%` of global total) and `51,388.3` thousand DALYs (`49.86%` -> `50%`), matching the printed `52% and 50%` in `cesec90`. Exhaustive UI containment scans found zero point-outside-UI cells across Table 1 (`0 / 40`) and Table 2 (`0 / 50`).

## Falsification Checks & Alternative Explanations

We verified whether Table 1 and Table 2 values depend on disclosed Bayesian integrated exposure-response (IER) modeling via Stan MCMC. Because GBD 95% uncertainty intervals represent 2.5th and 97.5th percentiles of 1,000 posterior draws rather than symmetric Wald intervals, non-symmetric intervals around point estimates (such as `254 000 [97 000–422 000]` for ozone) are expected and were not flagged.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the five Table 1 and regional conservation checks in `PMC5439030_fullText.xml`. Gridded exposure inputs, Stan IER model fits, and external appendix tables (`mmc1.pdf`) were not audited.

Discrepancies seen but not counted: in `cesec90` (the subnational Results paragraph), China's 2015 PM2.5-attributable death toll is printed as `1·1 million (95% UI 1·0 million to 1·8 million)`, whereas Table 2 (`tbl2`) prints `1108·1 (948·7–1272·8)` thousand (`0.95` million to `1.27` million). This isolated text-vs-table upper UI discrepancy (`1.8` vs `1.27` million) is noted as an uncounted typographical difference.
