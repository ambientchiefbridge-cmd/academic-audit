# Audit Report: The unfinished agenda of communicable diseases among children and adolescents before the COVID-19 pandemic, 1990-2019: a systematic analysis of the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc10375221`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00860-7`
- PMCID: `PMC10375221`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a Global Burden of Disease Study (GBD) 2019 systematic analysis in The Lancet quantifying mortality, years lived with disability (YLDs), and disability-adjusted life-years (DALYs) attributable to communicable diseases among children and adolescents aged 0 to 24 years in 2019 (DOI 10.1016/s0140-6736(23)00860-7). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc10375221`), verified by its SHA-256 digest in `source_snapshot.json`.

Table 1 provides age- and sex-specific population, death, YLD, and DALY estimates across five age strata (`Under 5 years`, `5–9 years`, `10–14 years`, `15–19 years`, `20–24 years`) and the `0–24 years` aggregate. Table 2 disaggregates the `0–24 years` communicable disease burden into 16 cause groups by sex.

## Audited Claims & Verbatim Quotes

Four sets of quantitative assertions were audited against their JATS XML locators:

1. Table 1 (`tbl1`), `Under 5 years` mortality: Female `2 311 567` all-cause deaths with `1 154 730` communicable (`50·0%`), and Male `2 732 001` all-cause deaths with `1 245 653` communicable (`45·6%`).
2. Table 1 (`tbl1`), `0–24 years` mortality: Female `3 060 585` all-cause deaths with `1 457 533` communicable (`47·6%`), Male `3 851 711` all-cause deaths with `1 590 018` communicable (`41·3%`), and combined `Female and male` `6 912 296` all-cause deaths with `3 047 551` communicable (`44·1%`).
3. Table 1 (`tbl1`) versus Table 2 (`tbl2`) female communicable disease deaths: `1 457 533` in both tables.
4. Table 1 (`tbl1`), `0–24 years` female population (`1 545 586 080`) versus the sum of the five constituent age bands (`320 443 936`, `316 754 496`, `310 852 512`, `301 758 880`, and `295 776 256`).

## Deterministic Forensic Verification

1. `chk-t1-u5-deaths-by-sex` (`contingency`). Constructing the 2x2 matrix of communicable versus non-communicable deaths by sex (`[[1154730, 1156837], [1245653, 1486348]]`) reproduces both row totals (`2,311,567` and `2,732,001`) and both printed percentages (`50.0%` and `45.6%`) at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-0-24-deaths-by-sex` (`contingency`). The 2x2 matrix for ages 0 to 24 years (`[[1457533, 1603052], [1590018, 2261693]]`) reproduces both row totals (`3,060,585` and `3,851,711`), both column totals (`3,047,551` and `3,864,745`), and all three printed communicable shares (`47.6%`, `41.3%`, `44.1%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-t2-female-deaths-conservation` (`economics_forensics`, `cross_table_sample_conservation`). Table 1 `0–24 years` female communicable deaths (`1,457,533`) match Table 2 `Total communicable diseases` female deaths (`1,457,533`) identically. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-female-pop-age-conservation` (`supplement_conservation`, `denominator_conservation`). The five female age-group populations sum to `1,545,586,080`, matching the printed `0–24 years` female population with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four checks verify exact integer conservation and one-decimal rounding stability across large population denominators (millions to billions). Independent checks of the Table 1 YLD and DALY percentages and Table 2 cause-specific rates per 100,000 population also align with the printed values within rounding of rounded posterior mean draws (1-unit differences on multi-million totals in Table 2 sums, e.g., `1,457,532` across the 16 female causes versus `1,457,533` printed total).

## Falsification Checks & Alternative Explanations

No exclusions or denominator shifts affect the audited tables. As documented in `cesec50`, GBD estimates represent posterior draw means rounded to integers, which explains 1-to-4 unit differences when summing the 16 individual Table 2 causes (`1,457,532` vs `1,457,533` female deaths; `149,909,940` vs `149,909,936` male DALYs) and the 32-person difference between `Female + Male` 0-24 population (`3,179,418,592`) and `Female and male` (`3,179,418,560`, stored as single-precision float sums). None of these represent substantive errors.

## Limitations & Scope of Verdict

This audit verified the printed summary counts, shares, and cross-table identities in Tables 1 and 2 of the JATS full text. Country-level rankings in Table 3, appendix SDI breakdowns, and the underlying 1,000-draw GBD posterior modelling files were outside the scope of the canonical XML source snapshot.
