# Audit Report: Spatial, temporal, and demographic patterns in prevalence of smoking tobacco use and attributable disease burden in 204 countries and territories, 1990–2019: a systematic analysis from the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc8223261`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01169-7`
- PMCID: `PMC8223261`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease (GBD) 2019 smoking tobacco prevalence and attributable burden study published in The Lancet (DOI `10.1016/s0140-6736(21)01169-7`, PMCID `PMC8223261`), analyzing 3625 surveys across 204 countries and territories from 1990 to 2019. The canonical anchor is the PubMed Central JATS full-text XML (`pmc_pmc8223261`), hashed in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a secondary global epidemiological modelling study adhering to GATHER reporting standards.

The JATS XML contains one table (`tbl1`, 233 rows covering Global, seven super-regions, 21 regions, and 204 countries) and four figures. No figure image was digitized; all audited quantities were extracted from `tbl1` and the Results prose.

## Audited Claims & Verbatim Quotes

Four claims were verified against the JATS XML:

1. Results (`sec[@id='cesec90']`) low-income and middle-income share among countries with >20% male smoking-attributable deaths: `43 (59%) of 73 countries were designated as low-income or middle-income countries.`
2. Results (`sec[@id='cesec90']`) low-income and middle-income share among countries with significant mortality-share increases: `66 (93%) of 71 countries with significant increases in the proportion of all-cause deaths attributable to smoking tobacco`.
3. Table 1 (`tbl1`) global 2019 age-standardised smoking prevalence among males aged 15 years and older: `32·7 (32·3 to 33·0)`.
4. Table 1 (`tbl1`) global 2019 age-standardised smoking prevalence among females aged 15 years and older: `6·62 (6·43 to 6·83)`.

## Deterministic Forensic Verification

Four deterministic checks were executed using the repository kernel:

1. `chk-country-lmic-male-deaths` (`contingency`): Verifies `43 / 73 = 58.90%`, matching `59%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-country-lmic-death-increase` (`contingency`): Verifies `66 / 71 = 92.96%`, matching `93%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-global-male-prev` (`regression_consistency`): Verifies `32.7` inside `[32.3, 33.0]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-global-female-prev` (`regression_consistency`): Verifies `6.62` inside `[6.43, 6.83]`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 231 geographic rows in Table 1 and all Results prose counts were checked programmatically against the JATS XML:

1. Table 1 country counts above `20%` prevalence: Across the 204 individual country and territory rows in `tbl1`, exactly `151` have male prevalence exceeding `20%` and `42` have female prevalence exceeding `20%`, matching the Results statement (`Smoking prevalence exceeded 20% among males in 151 countries and among females in 42 countries`) without discrepancy.
2. Table 1 UI containment and range extremes: Every cell across all 231 geographic rows in `tbl1` falls inside its printed 95% UI, and the printed national extremes match Table 1 exactly (males: Peru `7.33%` to Timor-Leste `64.6%`; females: Eritrea `0.696%` to Greenland `42.3%`).
3. Results prose totals: Attributable deaths by sex (`6.18 + 1.51 = 7.69` million, `6.18/7.69 = 80.36%` -> `80%`), YLLs plus YLDs (`168 + 31.6 = 199.6` million vs `200` million DALYs), top four cause deaths (`1.68 + 1.59 + 1.31 + 0.931 = 5.511` million, `5.511/7.69 = 71.66%` -> `approximately 72%`), and global country trend partition (`68 + 71 + 65 = 204` countries) all reconcile.

## Falsification Checks & Alternative Explanations

In Table 1, 27 country rows inside North Africa and the Middle East and South Asia use a `colspan="2"` layout rather than a leading empty cell, which initially caused naive XML parsers to undercount countries (`178` instead of `204`). Parsing by aggregate-name exclusion confirms all `204` countries and reproduces the exact `151` and `42` counts. Crossref metadata notes a published erratum (`10.1016/s0140-6736(21)01282-4`); in the archived PMC XML used here, all audited Table 1 and Results statistics are internally consistent.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers all printed Table 1 prevalence estimates, uncertainty intervals, and Results prose proportions in the JATS XML. Online appendix tables (pp 5–187), primary survey microdata, and figure graphics were not part of the XML source snapshot and were not audited.
