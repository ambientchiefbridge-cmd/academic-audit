# Audit Report: Evolution and patterns of global health financing 1995-2014: development assistance for health, and government, prepaid private, and out-of-pocket health spending in 184 countries

- Work ID: `nutr-pmc5440770`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30874-7`
- PMCID: `PMC5440770`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease Health Financing Collaborator Network descriptive study published in The Lancet (2017; 389: 1981-2004, DOI `10.1016/s0140-6736(17)30874-7`), which analyzes health spending across 184 countries from 1995 to 2014 and development assistance for health from 1990 to 2016. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5440770`), recorded with its SHA-256 hash in `source_snapshot.json`. Because this is a retrospective observational econometric analysis rather than a clinical trial, no trial registry record applies.

All values evaluated in this report are taken from the Abstract, Methods, Results, and Tables 1-2 of the cached JATS XML. No figure images were digitized and no supplementary appendix files were retrieved.

## Audited Claims & Verbatim Quotes

Three integer-count claims spanning Methods, Results, and Abstract were verified against the JATS XML and cross-checked against Tables 1 and 2:

1. National Health Account (NHA) report inclusion count in Methods: "Of the 1050 NHA reports identified for this research, only 964 NHA reports included the necessary data" (`.//sec[@id='cesec20']`), formed from 872 reports in an earlier systematic review plus 178 newly identified reports.
2. Count of countries with rising per-capita spending from 1995 to 2014 in Results: "Although we observed increases in spending per capita between 1995 and 2014 in 170 of 184 countries" (`.//sec[@id='cesec100']`).
3. Count of countries spending less than 50% of modelled expected health spending in 2014 in Abstract: "whereas 11 countries spend less than 50% their expected amount" (`.//abstract`).

## Deterministic Forensic Verification

Three `contingency` conservation checks were run via the repository kernel, supplemented by exhaustive row checks of Table 1 and Table 2:

1. `chk-nha-reports-964-of-1050` (`contingency`). Matrix `[[964, 86]]` conserves the stated `1050` identified NHA reports (`872 + 178 = 1050`, `964 + 86 = 1050`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-countries-increased-170-of-184` (`contingency`). Matrix `[[170, 14]]` conserves the `184`-country panel (`92.4%` vs `7.6%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-tbl2-under-50pct-11-of-184` (`contingency`). Matrix `[[11, 173]]` conserves `184` countries and matches an exact programmatic count of Table 2 column 1 (`11` countries below `50.0%`). Verdict: `REPRODUCED_CLEAN`.

Additionally, programmatic verification of all 184 country rows and all aggregate rows in Table 1 confirmed that the four financing-source shares (domestic government, prepaid private, out-of-pocket, and development assistance for health) sum to `100.0%` within `0.3` percentage points in every row, and all Table 1 headline figures match the Abstract and Results prose.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each audited count depends on direct arithmetic partitioning of a stated denominator (`1050` NHA reports or `184` countries) without hidden sub-samples or unstated exclusions. In addition, the 1995-2014 per-capita absolute increases reported in Results (`+$2244` high income, `+$605` upper-middle income, `+$162` lower-middle income, `+$69` low income) imply 1995 baselines of `$2977`, `$309`, `$105`, and `$51`, whose 19-year compound annual growth rates (`3.00%`, `5.87%`, `5.03%`, and `4.61%`) match the printed Table 1 growth rates (`3.0%`, `5.9%`, `5.0%`, and `4.6%`) at one decimal place.

## Falsification Checks & Alternative Explanations

In Table 2 column 1, `11` countries have values strictly below `50.0%` (ranging from `33.0%` in Timor-Leste to `49.2%` in Bangladesh), matching the Abstract's `11 countries` exactly. For the companion Abstract statement that `"29 countries spend at least 50% more than expected per capita"`, Table 2 shows `29` countries strictly above `150.0%` (`150.1%` to `575.9%`) and one country (`France`) printed at `150.0%`. If `France`'s unrounded ratio was slightly below `150.0%` (for example `149.96%`), rounding to one decimal place explains `29` rather than `30` without error. In Results, the phrasing `"Upper-income and lower-income countries added $605 and $162 per capita respectively"` omits the `-middle-` qualifier by context, as the preceding sentence defines upper-middle and lower-middle income groups and the figures match `$914 - $309 = $605` and `$267 - $105 = $162`.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the audited NHA and country counts, Table 1 financing-source share totals across all 184 countries, and Table 2 threshold counts. It does not re-estimate the Amelia II multiple imputations, penalised spline regressions, or development-assistance disbursements from raw WHO, IMF, or OECD microdata, and does not audit figures or supplementary appendix pages.
