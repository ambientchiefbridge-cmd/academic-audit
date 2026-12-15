# Audit Report: Trends in adult body-mass index in 200 countries from 1975 to 2014: a pooled analysis of 1698 population-based measurement studies with 19·2 million participants

- Work ID: `nutr-pmc7615134`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)30054-x`
- PMCID: `PMC7615134`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

This audit evaluates the NCD Risk Factor Collaboration (NCD-RisC) global adult body-mass index (BMI) pooling analysis published in The Lancet on April 2, 2016 (DOI `10.1016/s0140-6736(16)30054-x`, PMCID `PMC7615134`). The study combines 1,698 population-based measurement studies encompassing more than 19.2 million adult participants across 186 of 200 countries and territories to estimate trends in mean BMI and BMI categories from 1975 to 2014 using a Bayesian hierarchical model.

Two canonical source files are anchored with SHA-256 hashes in `source_snapshot.json`: the PMC JATS XML full text (`pmc_pmc7615134`) and the peer-reviewed Supplementary Appendix PDF (`supp_pmc7615134`, `EMS187842-supplement-Appendix.pdf`, 357 pages). Because the JATS XML contains no embedded `<table-wrap>` elements, verification targets the Results text partitions, Bayesian credible interval bounds, and the Appendix Figure 1 literature-screening flow chart.

## Audited Claims & Verbatim Quotes

Seven claims were audited verbatim against the canonical sources:

1. **Representativeness partition (n=1,698)**: Results (`S12`) states `"827 sources (49%) were national, 236 (14%) were subnational, and the remaining 635 (37%) were community-based"`.
2. **Temporal partition (n=1,698)**: Results (`S12`) states `"525 data sources (31%) were from years before 1995 and another 1173 (69%) data sources from 1995 and later"`.
3. **Sex-coverage partition (n=1,698)**: Results (`S12`) states `"1314 (77%) sources had data on men and women, 144 (8%) only on men, and 240 (14%) only on women"`.
4. **Country-level obesity vs underweight (n=200)**: Results (`S12`) states `"In 2014, more men were obese than underweight in 136 (68%) of 200 countries... For women, obesity surpassed underweight in 165 (83%) countries"`.
5. **Medline screening flow conservation**: Supplementary Appendix Figure 1 (`supp_pmc7615134`, page 144) reports `24,202` retrieved citations, `16,738` title/abstract exclusions, `7,464` full-text articles reviewed, six full-text exclusion categories (`1,363`, `700`, `141`, `260`, `220`, `1,584`), and `3,196` remaining after full-text review.
6. **Global mean BMI credible interval**: Results (`S12`) states `"Global age-standardised mean BMI in men increased from 21·7 kg/m 2 (95% CrI 21·3–22·1) in 1975 to 24·2 kg/m 2 (24·0–24·4) in 2014"`.
7. **Full-text integrity**: Discussion (`S13`) states `"transitioned from a world in which underweight prevalence was more than double that of obesity, to one in which more people are obese than underweight"`.

## Deterministic Forensic Verification

All eight deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-sources-representativeness` (`contingency`): `827 + 236 + 635 = 1,698` exactly, and `48.70%`, `13.90%`, and `37.40%` round to `49%`, `14%`, and `37%`.
2. `chk-sources-time-period` (`contingency`): `525 + 1,173 = 1,698` exactly, and `30.92%` and `69.08%` round to `31%` and `69%`.
3. `chk-sources-sex-coverage` (`contingency`): `1,314 + 144 + 240 = 1,698` exactly, and `77.39%`, `8.48%`, and `14.13%` round to `77%`, `8%`, and `14%` (printed shares sum to 99% because of independent integer rounding).
4. `chk-countries-obesity-gt-underweight` (`contingency`): `136 / 200 = 68.00%` (`68%`) for men.
5. `chk-countries-women-obesity-gt-underweight` (`contingency`): `165 / 200 = 82.50%` (`83%` under round-half-up) for women.
6. `chk-supp-lit-flow` (`supplement_conservation`, `denominator_conservation`): `24,202 - 16,738 = 7,464` reviewed in full text, and `3,196 + 1,363 + 700 + 141 + 260 + 220 + 1,584 = 7,464` (`discrepancy_raw = 0`).
7. `chk-reg-global-bmi-2014` (`regression_consistency`): The 2014 male mean BMI (`24.2`) sits at the exact midpoint of its 95% CrI `[24.0, 24.4]`.
8. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Automated screening of the full JATS XML detected zero assistant prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four data-source and country-count contingency checks test exact integer partitions where any misclassified or dropped source would break the `1,698`-source or `200`-country sum. Notably, in the sex-coverage partition (`77%`, `8%`, `14%`), the printed integer percentages sum to `99%` rather than `100%` solely because each underlying ratio (`77.385%`, `8.481%`, `14.134%`) has a fractional remainder below `0.5` and rounds down independently; this is standard rounding behavior rather than an error. All Bayesian credible intervals (`95% CrI`) reported in Results (`S12`) satisfy `ci_low <= estimate <= ci_high` and reflect posterior draws rather than frequentist Wald intervals.

## Falsification Checks & Alternative Explanations

We verified two potential sources of apparent discrepancy:
- **Half-integer rounding in 200-country shares**: For women (`165 / 200 = 82.50%`), round-half-up yields `83%` while round-half-to-even yields `82%`; the paper prints `83%`, consistent with standard round-half-up convention (`ROUND_HALF_UP`).
- **3,196 Medline articles vs 1,698 pooled sources**: Appendix Figure 1 (`supp_pmc7615134`, page 144) records 3,196 Medline articles remaining after full-text exclusions, whereas the final pooled analysis uses 1,698 sources across primary and secondary routes after de-duplication and secondary extraction described in Appendix 1.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies to the eight audited checks and the data-source accounting in Results and Appendix Figure 1. Individual survey microdata and MCMC chains from the Bayesian hierarchical model are not stored in PMC, so country-level posterior BMI means, category prevalences, and 2025 target probabilities were not re-estimated from raw survey records.
