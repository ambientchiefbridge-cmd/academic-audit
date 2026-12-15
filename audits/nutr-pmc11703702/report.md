# Audit Report: Global, regional, and national progress towards the 2030 global nutrition targets and forecasts to 2050: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11703702`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01821-x`
- PMCID: `PMC11703702`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2024 Global Burden of Disease (GBD) 2021 systematic analysis by Arndt and colleagues published in The Lancet (DOI `10.1016/s0140-6736(24)01821-x`, PMCID `PMC11703702`, 188 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc11703702`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures reported below are printed in the XML unless marked as derived. The study evaluates six WHO Global Nutrition Targets (low birthweight, exclusive breastfeeding, child stunting, child wasting, child overweight, and anaemia in females of reproductive age) across 204 countries and territories from 2012 to 2021, with forecasts to 2030 and 2050. The XML contains two tables (`tbl1` and `tbl2`, with `tbl2` enumerating all 204 countries and territories for 2012, 2021, and 2030) and five figures. No figure image was read; all audited quantities come from printed prose and XML table cells.

## Audited Claims & Verbatim Quotes

Four country-count partitions of the 204 modelled countries and territories were audited:

1. 2021 overall target-attainment partition (`chk-2021-target-attainment-partition`, section `cesec120`): `"In 2021, we found that seven countries had already met two of six targets (Georgia, Mongolia, South Korea, Peru, Rwanda, American Samoa, and Puerto Rico), 94 had met one target, and 100 had met no targets."`
2. 2030 projected target-attainment partition (`chk-2030-target-attainment-partition`, section `cesec150`): `"In 2030, we project that 94 countries will meet one of the six targets, 21 countries will meet two targets, and 89 countries will meet no targets ( figure 5 )."`
3. 2050 projected target-attainment partition (`chk-2050-target-attainment-partition`, section `cesec120`): `"Looking forward to 2050, we project that 77 countries will meet two or more of the six targets, 94 countries will meet one target, and 33 countries will meet no targets, mostly in central and western sub-Saharan Africa ( appendix 2 p 59 )."`
4. 2021 child overweight trend partition (`chk-2021-child-overweight-partition`, `abstract` and `cesec120`): `"the annualised rates of change (ARC) in the prevalence of child overweight increased in 201 countries and territories"` paired with `"Three countries in 2021 met the original GNT of no increase in the prevalence of child overweight: Georgia, Mongolia, and Albania."`

## Deterministic Forensic Verification

Four `contingency` checks were executed using the repository's forensic kernel:

1. `chk-2021-target-attainment-partition` (`contingency`): Tested `[7, 94, 100]` against the stated total of `204` countries and territories. The printed counts sum to `201` (derived), leaving `3` countries unaccounted for (`row_total_mismatch`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-2030-target-attainment-partition` (`contingency`): Tested `[21, 94, 89]` against `204`. The projected counts sum exactly to `204`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-2050-target-attainment-partition` (`contingency`): Tested `[77, 94, 33]` against `204`. The projected counts sum exactly to `204`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-2021-child-overweight-partition` (`contingency`): Tested `[3, 201]` against `204`. The 3 countries meeting no increase and 201 countries with increasing prevalence sum exactly to `204`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Direct enumeration of all 204 country entries in Table 2 (`tbl2`) and the Results text reconciles the discrepancy. In 2021, the paper reports `0` countries meeting the low birthweight target, `5` meeting exclusive breastfeeding (Rwanda, Burundi, Sri Lanka, Solomon Islands, Peru), `4` meeting stunting (American Samoa, South Korea, Puerto Rico, Syria), `96` meeting child wasting (`<3%` prevalence), `3` meeting child overweight (Georgia, Mongolia, Albania), and `0` meeting anaemia. The sum of indicator-level attainments is `0 + 5 + 4 + 96 + 3 + 0 = 108` (derived). Meanwhile, `7` countries meeting two targets plus `94` countries meeting one target yields `7 * 2 + 94 * 1 = 108` attainments (derived). Because `108` equals `108`, zero countries met three or more targets, and the exact number of countries meeting zero targets is `204 - 7 - 94 = 103` (derived), rather than the printed `100`.

For comparison, the 2030 forecast partition passes both the country-sum check (`21 + 94 + 89 = 204`) and the attainment-sum check (`21 * 2 + 94 * 1 = 136`, matching `0 + 7 + 28 + 101 + 0 + 0 = 136` across indicators).

## Falsification Checks & Alternative Explanations

Two alternative explanations for `7 + 94 + 100 = 201` were tested and ruled out. First, we checked whether 3 of the 204 countries met three or more targets in 2021 and were omitted from the sentence. Indicator-by-indicator cross-tabulation of all 204 countries in Table 2 and the named stunting countries confirms that only 7 countries met two targets (Georgia, Mongolia, South Korea, Peru, Puerto Rico, American Samoa, Rwanda) and zero countries met three or more targets; the remaining 103 countries met zero targets. Second, we checked whether 3 locations were excluded from GBD modelling in 2021. The Methods exclude unmodelled territories (such as Western Sahara, French Guiana, and Svalbard) from the 204-country set itself, and Table 2 prints 2012, 2021, and 2030 estimates for all 204 countries.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict (`does_not_affect_headline`) is restricted to the 2021 country-count partition error (`100` printed instead of `103` zero-target countries, summing to `201` rather than `204`). A minor UI transcription difference was also noted without a kernel count: section `cesec120` prints the 2012 global low birthweight 95% UI as `12.94 to 13.02`, whereas Table 2 prints `12.85–13.02`. The paper's 95% uncertainty intervals (GBD posterior simulation intervals) were not tested with symmetric Wald midpoint checks. What still stands: all prevalence estimates, indicator-level target counts, Socio-demographic Index analyses, and 2030 and 2050 forecasts remain intact.
