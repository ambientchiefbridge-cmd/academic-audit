# Audit Report: Global health 2050: the path to halving premature death by mid-century

- Work ID: `nutr-pmc12320876`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01439-9`
- PMCID: `PMC12320876`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the third report of The Lancet Commission on Investing in Health (CIH 3.0), examining 1970 to 2023 mortality trends, the "50 by 50" goal of halving the probability of premature death before age 70 (PPD) by 2050, 15 priority conditions, and global health financing (DOI 10.1016/s0140-6736(24)01439-9). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc12320876`), verified by its SHA-256 digest in `source_snapshot.json`.

The report contains 18 tables covering historical country successes (`T3`), countries projected to achieve 30% and 50% PPD reductions (`T4`), priority-condition life-expectancy decompositions (`T5`, `T6`), demographic projections (`T11`, `T12`), pandemic risk (`T15`, `T16`), and global health funding (`T17`).

## Audited Claims & Verbatim Quotes

Four deterministic count and conservation claims were audited against their XML anchors:

1. Table 3 (`T3`), `Halving premature death in 31 years: 37 country successes in the past half century`: regional counts across six CIH regions.
2. Section `S20` and Table 4 (`T4`), on-track countries: `Globally, 33 countries had an annual rate of decline equal to or better than 2.2% from 2010–2019`.
3. Section `S20`, 30 most populous countries breakdown: `eight countries had an annual rate of decline equal to or better than 2.2% from 2010–2019... though an acceleration in progress would be needed for the other 22 countries. At the other end, 10 out of the 30 most-populous countries had rates of decline in PPD of less than 1% per year`.
4. Table 12 (`T12`), 2019 working-age population (`thousands`): `World 5,041,000` versus the ten constituent CIH regions (`Central & Eastern Europe 221,000`, `Central Asia 207,000`, `China 991,000`, `India 926,000`, `Latin America & Caribbean 435,000`, `Middle East & North Africa 361,000`, `North Atlantic 296,000`, `Sub-Saharan Africa 612,000`, `United States 219,000`, and `Western Pacific & Southeast Asia 773,000`).

## Deterministic Forensic Verification

1. `chk-t3-37-country-successes` (`supplement_conservation`, `denominator_conservation`). The six regional sublists in Table 3 (`2`, `5`, `11`, `7`, `2`, and `10`) sum exactly to `37`, matching the title claim. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t4-33-countries-on-track` (`supplement_conservation`, `denominator_conservation`). The seven regional sublists in Table 4 (`3`, `3`, `1`, `8`, `3`, `11`, and `4`) sum exactly to `33`, matching the text claim in Section `S20`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-s20-30-populous-partition` (`contingency`). The three pace categories (`8` at >=2.2%/yr, `12` at 1.0% to <2.2%/yr, `10` at <1.0%/yr) sum exactly to `30`, and the `8` on-track countries match the eight footnote-`a` entries in Table 4 (`Russian Federation`, `Iran`, `Türkiye`, `Ethiopia`, `South Africa`, `United Republic of Tanzania`, `Bangladesh`, `Republic of Korea`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t12-working-age-pop-conservation` (`supplement_conservation`, `denominator_conservation`). The ten CIH regional 2019 working-age population figures sum identically to `5,041,000` thousand with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additional independent arithmetic checks across the remaining tables also reproduce within stated table rounding: Table 2 full-income changes equal income plus mortality changes within 1 percentage point for all 30 countries; Table 5 `I-8` plus `NCD-7` sums match `Priority conditions` within 1 percentage point; Table 6 priority-condition sums match `Total I-8`, `Total NCD-7`, and `Total change` within 0.1 years; Table 15 multi-year pandemic probabilities (`28%`, `48%`, `80%`, etc.) follow `1 - (1 - p)^k` within 0.5 percentage points; and Table 17 sub-functions and parent totals match the `Total` line within two-significant-figure rounding disclosed in its footnote.

## Falsification Checks & Alternative Explanations

In Table 7, the printed 2019-2021 average annual rate of change for tuberculosis death rates (`1.4%`) differs from the ratio of the printed two-significant-figure rates (`18/17`, implying `2.9%`/year), which is consistent with computing the annual rate of change from unrounded underlying rates before rounding `17` and `18` per 100,000 (for instance, `17.4` to `17.9` gives `1.43%`/year), as disclosed by Table 7's footnote (`Note: Numbers are rounded`).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four verified country-count and regional-conservation checks. Two uncounted cross-table discrepancies were observed in the `PPD, 2019 (%)` column between Table 1 and Table 4: `Bangladesh` is listed as `30%` in Table 1 versus `38%` in Table 4, and `Republic of Korea` is listed as `12%` in Table 1 (and Section `S21`) versus `14%` in Table 4, whereas all six other overlapping countries (`Russian Federation 34%`, `Iran 23%`, `Türkiye 22%`, `Ethiopia 42%`, `South Africa 48%`, `Tanzania 43%`) match identically. Because PPD is a modeled life-table probability rather than a sample count, these two values are recorded as uncounted observations rather than deterministic sample-conservation defects.
