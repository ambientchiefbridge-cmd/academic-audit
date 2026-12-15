# Audit Report: On the road to universal health care in Indonesia, 1990–2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc6099123`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30595-6`
- PMCID: `PMC6099123`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a Global Burden of Disease Study 2016 (GBD 2016) analysis quantifying mortality, years of life lost (YLLs), years lived with disability (YLDs), disability-adjusted life-years (DALYs), life expectancy, and risk-attributable burden in Indonesia and seven comparator countries from 1990 to 2016, published in The Lancet on August 18, 2018 (DOI 10.1016/s0140-6736(18)30595-6, catalog cited_by_count 0). The canonical source anchor is the full-text JATS XML (`pmc_pmc6099123`, SHA-256 recorded in `source_snapshot.json`).

The XML includes six figures (`fig1` to `fig6`), one Research in Context box, GATHER compliance references, and zero inline `<table-wrap>` elements. Uncertainty intervals (95% UIs) represent the 25th and 975th ordered draws from 1000 posterior draws. Precheck reference lookups returned HTTP 429 from OpenAlex, so external reference checks were omitted.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to Results (`cesec110`) and Methods (`cesec20`) in the JATS XML:

1. Life expectancy gain (`cesec110`): "Between 1990 and 2016, life expectancy at birth in Indonesia increased by 8·0 years (95% UI 7·3–8·8), from 63·6 years (63·2–64·0) to 71·7 years (71·0–72·3; figure 1)."
2. CMNN DALY decline (`cesec110`): "total CMNN DALYs declined by 58·6% (95% UI 55·6–61·6) from 43·8 million (95% UI 41·4–46·5) to 18·1 million (16·8–19·6)."
3. Diabetes DALY increase (`cesec110`): "The exception to this pattern is diabetes, for which the number of DALYs increased between 2006 and 2016 by 54·9% (48·8 to 61·0), from 2·16 million (1·93 to 2·44) to 3·35 million (2·97 to 3·80)".
4. Dietary risks DALY share (`cesec110`): "Dietary risks account for the highest number of DALYs (13·6% [95% UI 11·8–15·4]) in Indonesia".
5. High systolic blood pressure DALY share (`cesec110`): "High systolic blood pressure is the second leading risk factor, accounting for 13·4% (12·0–15·0) of DALYs".
6. Full-text assistant-boilerplate screen (`cesec20` anchor).

## Deterministic Forensic Verification

All six deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-reg-le-gain` (`regression_consistency`): Point estimate +8.0 years sits inside `[7.3, 8.8]`.
2. `chk-reg-cmnn-daly-decline` (`regression_consistency`): Point estimate 58.6% decline sits inside `[55.6%, 61.6%]`, matching `(43.8 - 18.1) / 43.8 = 58.68%`.
3. `chk-reg-diabetes-daly-rise` (`regression_consistency`): Point estimate +54.9% sits inside `[48.8%, 61.0%]`, matching `(3.35 - 2.16) / 2.16 = 55.09%`.
4. `chk-reg-dietary-risk-share` (`regression_consistency`): Point estimate 13.6% sits inside `[11.8%, 15.4%]`; printed cause contributions (`11.3% + 2.0% + 0.3%`) sum to `13.6%`.
5. `chk-reg-sbp-risk-share` (`regression_consistency`): Point estimate 13.4% sits inside `[12.0%, 15.0%]`; printed cause contributions (`12.5% + 0.9%`) sum to `13.4%`.
6. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Zero conversational assistant prompt or refusal artifacts detected across the XML.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because GBD 2016 uncertainty intervals derive from 1000 posterior draws (2.5th and 97.5th percentiles) rather than normal-approximation SEs, deterministic verification evaluated strict interval containment without imposing symmetric Wald bounds. Secondary endpoint checks across `cesec110` also align within rounding: male life expectancy gain `69.8 - 62.4 = 7.4` years, female `73.6 - 64.9 = 8.7` years, India `68.6 - 59.0 = 9.6` years, Philippines `70.1 - 67.0 = 3.1` years, and ischaemic heart disease DALYs `3.76` to `5.90` million (`+56.91%`, printed `+57.3%`) and `5.90` to `6.52` million (`+10.51%`, printed `+10.5%`).

## Falsification Checks & Alternative Explanations

Discrepancy seen in prose but not counted as a kernel failure: in `cesec110`, neonatal preterm birth complications are reported to have moved from `4.17 million` DALYs in 1990 to `3.38 million` in 2006 (a `18.2%` decrease; ratio gives `18.9%`), and then "remaining at sixth in 2016 (decrease of 33·2% [24·2–40·9], to 2·52 million [1·99–2·61])." Comparing `3.38 million` to `2.52 million` yields a `25.4%` reduction rather than `33.2%`, whereas a `33.2%` decrease from `3.38 million` implies `2.26 million` (which sits near the middle of the printed 95% UI `[1.99–2.61]`, whereas `2.52` sits near the upper bound and reverses the digits of `2.25`). Because GBD percentage changes are computed as medians across 1000 draws and the supplementary appendix is outside the snapshot, this mismatch is documented uncounted. Minor rounding note: Indonesia 1990–2016 life expectancy endpoints `63.6` to `71.7` differ by `8.1` years vs the printed `8.0` years from unrounded draws.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the audited 95% UI containment checks and prompt-residue screening in the JATS main text. The supplementary PDF (`mmc1.pdf`), Figure 3 data tables, and GBD 2016 input datasets in GHDx were not part of the verified snapshot.
