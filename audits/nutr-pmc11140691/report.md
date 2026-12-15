# Audit Report: Contribution of vaccination to improved survival and health: modelling 50 years of the Expanded Programme on Immunization

- Work ID: `nutr-pmc11140691`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)00850-x`
- PMCID: `PMC11140691`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates Shattock and colleagues' 2024 modelling study in The Lancet quantifying the global impact of 50 years of the Expanded Programme on Immunization (EPI) across 14 pathogens and 194 WHO member states from June 1, 1974, to May 31, 2024. The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc11140691`), recorded with its SHA-256 hash in `source_snapshot.json`. The JATS file contains one timeline panel, three figures, and zero XML tables. No values were extracted from figure images, and the external GitHub/Zenodo simulation repository was not executed.

## Audited Claims & Verbatim Quotes

Four claims from Research in context, Methods, Results, and Discussion were audited:

1. Literature review partition (`cesec30`): of 87 included studies, 81 examined a single vaccine across multiple countries and six examined multiple vaccines.
2. VIMC multi-vaccine breakdown (`cesec30`): of five multi-vaccine studies from the Vaccine Impact Modelling Consortium, two estimated Gavi 10-pathogen impact and three focused on COVID-19 disruptions.
3. Under-5 share of averted deaths (`cesec80` and `cesec90`): Results reports `146 million` deaths averted in children younger than 5 years out of `154 million` total deaths averted, and Discussion reports `95%` of saved lives in children younger than 5 years.
4. Full-text screening (`cesec60`): body text screened for conversational LLM boilerplate.

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-lit-screen-partition` (`supplement_conservation`, mode `denominator_conservation`). The 81 single-vaccine studies and 6 multi-vaccine studies sum exactly to 87 included studies (`81 + 6 = 87`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-vimc-studies` (`supplement_conservation`, mode `denominator_conservation`). The 2 Gavi 10-pathogen studies and 3 COVID-19 disruption studies sum exactly to 5 VIMC studies (`2 + 3 = 5`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-deaths-under5-pct` (`contingency`). Taking the printed rounded totals (`146` million under-5 deaths out of `154` million total deaths) yields `146 / 154 = 94.81%`, which rounds to `95%` at zero decimals, matching Discussion. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Full-text screening of the JATS XML detected zero conversational LLM prompt or refusal artifacts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the two integer study partitions conserve exact totals and how the under-5 death share reproduces under integer-million rounding. Additional headline ratios in Results (`cesec80`) were cross-checked manually: measles deaths averted (`93·7 million` of `154·0 million` = `60·84%`, printed `60·8%`), poliomyelitis years of full health gained (`0·8 billion` of `10·2 billion` = `7·84%`, printed `7·8%`), average life-years per death averted (`9·0 billion / 154 million = 58·4`, printed `58`), and average healthy life-years per death averted (`10·2 billion / 154 million = 66·2`, printed `66`) all align with standard rounding.

## Falsification Checks & Alternative Explanations

Two minor numerical discrepancies were observed during manual reading and recorded without triggering a kernel defect:

1. In Discussion (`cesec90`), the poliomyelitis paragraph writes `accounting for 8% of the 10·8 billion healthy life-years gained`, whereas Summary Findings, Results (`cesec80`), and Discussion paragraph 1 all state `10·2 billion` years of full health gained (`0·8 billion [7·8%] of the 10·2 billion`). Even under the printed `10·8 billion` string, the one-significant-figure interval `[0·75 / 10·85, 0·85 / 10·75] = [6·91%, 7·91%]` still touches `8%` at zero decimals, so this is best explained as an isolated typographic misprint (`10·8` for `10·2`) rather than a mathematical impossibility.
2. In the Figure 1 caption, the seven pathogen-level components of years of full health gained (`5·8 + 1·4 + 1 + 0·9 + 0·2 + 0·8 + 0·3` billion) sum to `10·4 billion` against the headline `10·2 billion`. Because pertussis is rounded to the nearest integer (`1 billion`) and the remaining six terms to `0·1 billion`, cumulative rounding bounds span `+/- 0·8 billion`, fully accommodating the `0·2 billion` gap.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies strictly to the four verified checks in the JATS XML. It does not audit the 22 underlying dynamic and static transmission models, MCMC posterior intervals (which Methods notes were predefined widths rather than empirical outcome bounds), or the external code archive on GitHub and Zenodo.
