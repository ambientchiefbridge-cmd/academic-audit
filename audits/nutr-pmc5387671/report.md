# Audit Report: Future life expectancy in 35 industrialised countries: projections with a Bayesian model ensemble

- Work ID: `nutr-pmc5387671`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)32381-9`
- PMCID: `PMC5387671`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the Bayesian model averaging (BMA) mortality projection study by Kontis and colleagues (The Lancet, 2017; DOI `10.1016/s0140-6736(16)32381-9`), which projects life expectancy to 2030 across 35 industrialised countries using an ensemble of 21 forecasting models. The canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5387671`), verified by SHA-256 hash.

The JATS XML contains one structured table (`tbl1`, Mortality data availability by country) and eight figure entries, alongside a supplementary appendix reference (`mmc1.pdf`) and a code repository URL (`github.com/vkontis/maple`). No values were read from figure images; all audited quantities were extracted directly from `tbl1`, `cesec40`, `cesec50`, `ceab10`, and `cesec70`.

## Audited Claims & Verbatim Quotes

Four claims were anchored to exact verbatim strings in `PMC5387671_fullText.xml`:

1. Country data-availability split: `cesec40` states `All countries had data from 1985 onwards; 24 countries had data from 1960 onwards and were used for testing the performance of BMA projections`, corresponding to the 24 asterisk-marked rows out of 35 total country rows in Table 1 (`tbl1`).
2. Sex-gap trend partition: `cesec70` reports that the female life expectancy advantage will shrink by 2030 in every analysed country except `Mexico` (widening) and `Chile, France, and Greece` (similar gains), giving a 31 / 1 / 3 partition of 35 countries.
3. Age-65 female longevity thresholds: `cesec70` reports `19 of the countries` likely (>50% probability) to exceed 23 years at age 65 by 2030, and `11 of these countries` likely to surpass 24 years.
4. Full-text screening anchor: `ceab10` describes the `ensemble of 21 forecasting models` contributing probabilistically to the projections.

## Deterministic Forensic Verification

Four deterministic checks were run on the JATS XML:

1. `chk-t1-country-coverage-35` (`supplement_conservation`): Verifies that the 24 Table 1 countries starting in 1960 (`*`) and the 11 Table 1 countries starting in 1961–1985 (`Bulgaria`, `Croatia`, `Czech Republic`, `Germany`, `Greece`, `Macedonia`, `Serbia`, `Singapore`, `Slovakia`, `Slovenia`, `South Korea`) sum to exactly 35 countries. Verdict: REPRODUCED_CLEAN.
2. `chk-female-advantage-partition` (`supplement_conservation`): Verifies the mutually exclusive partition of 31 narrowing + 1 widening + 3 unchanged = 35 countries. Verdict: REPRODUCED_CLEAN.
3. `chk-women-age65-23yr-threshold` (`contingency`): Verifies the nested 2x2 country table `[[11, 8], [0, 16]]` summing to 19 countries above 23 years, 16 at or below 23 years, and 35 total countries. Verdict: REPRODUCED_CLEAN.
4. `chk-llm-residue-clean` (`llm_and_reference_forensics`): Scans the full JATS text for conversational prompt-residue artifacts and returns zero hits. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four audited checks rely on exact country counts across Table 1 and the Results text rather than continuous Bayesian posterior summaries. In Table 1, every single country marked with an asterisk has start year `1960` (`24` rows), while all `11` non-asterisk rows have start years strictly later than `1960` (`1961` to `1985`), ruling out footnote mislabeling. The `2 x 2` threshold check confirms that the 11 countries surpassing 24 years are a proper subset of the 19 surpassing 23 years.

## Falsification Checks & Alternative Explanations

Disclosed Bayesian posterior uncertainty intervals (such as Japanese women's 2010 life expectancy at age 65 of `24·3 years [95% credible interval 23·6–24·7]` and French women's `23·0 years [22·7–23·2]`) are explicitly identified as Bayesian credible intervals from an ensemble of 21 models; asymmetric posterior quantiles are expected under BMA and were not flagged as Wald confidence interval errors. Likewise, the `90.2%` female and `83.9%` male empirical coverage rates over the 22-year validation window are reported directly as model-validation metrics in `cesec50` without discrepancy.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the Table 1 country counts, mutually exclusive country partitions in Results, and full-text residue screening in `PMC5387671_fullText.xml`. Posterior mortality draws in Figures 1–8, the external supplementary appendix (`mmc1.pdf`), and the linked GitHub code (`vkontis/maple`) were not executed or audited here.
