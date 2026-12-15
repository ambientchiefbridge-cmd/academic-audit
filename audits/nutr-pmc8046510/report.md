# Audit Report: The first and second waves of the COVID-19 pandemic in Africa: a cross-sectional study

- Work ID: `nutr-pmc8046510`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00632-2`
- PMCID: `PMC8046510`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2021 cross-sectional analysis of the first and second waves of COVID-19 across all 55 African Union (AU) Member States through Dec 31, 2020 by Salyer and colleagues in The Lancet (DOI `10.1016/s0140-6736(21)00632-2`, PMCID `PMC8046510`, 392 citations in catalog metadata). The canonical anchor is the full-text JATS XML (`pmc_pmc8046510`), hashed in `source_snapshot.json`.

All numerical figures reported in this document are printed in the XML unless labelled as derived. The XML contains two tables (`tbl1` covering all 55 AU Member States grouped into five regions, and `tbl2` covering PHSM timing and growth rates in five populous countries) and two figures. No figure images were read; all checks rely on printed prose and XML table cells.

## Audited Claims & Verbatim Quotes

Five numerical claims across `tbl1` and the Results section (`cesec60`) were audited:

1. Continental recoveries and active cases (`cesec60` vs `tbl1`): Results state `"of the 2 763 421 reported cases as of Dec 31, 2020, 2 219 663 (80·3%) were reported as having recovered from COVID-19"` and `"478 156 people with confirmed COVID-19 were considered actively infected"`, whereas Table 1 (`tbl1`) Total prints `2 292 067` recoveries alongside `2 763 421` cases and `65 602` deaths.
2. Libya active cases (`cesec60` vs `tbl1`): Results state `"Most (54·2%) of the active cases were reported from South Africa (n=161 095) and Libya (n=98 418)"`, whereas Table 1 prints Libya Cases `100 744`, Deaths `1478`, and Recoveries `73 252`.
3. Death-reporting Member States percentage (`cesec60`): `"65 602 deaths were reported from 54 (96%) AU Member States"`.
4. Table 1 regional cases and deaths conservation (`tbl1` and `cesec60`): five regional totals (`75 166`, `325 472`, `932 564`, `1 185 617`, `244 602` cases; `1483`, `6082`, `24 323`, `30 453`, `3261` deaths) and regional shares.
5. Top-9 countries case share (`cesec60`): `"Nine countries accounted for 2 283 613 cases, 82·6% of the COVID-19 cases reported in Africa"`.

## Deterministic Forensic Verification

Five deterministic `contingency` checks were executed using the repository's forensic kernel:

1. `chk-recoveries-table1-vs-text` (`contingency`): Tested `[2292067, 65602, 478156]` (Table 1 recoveries + Table 1 deaths + Results active cases) against `2 763 421` total cases. The row sums to `2 835 825`, exceeding total cases by `72 404`, and `2 292 067 / 2 763 421 = 82.94%` contradicts printed `80.3%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-libya-active-cases-vs-table1` (`contingency`): Tested `[73252, 1478, 98418]` (Libya Table 1 recoveries + Table 1 deaths + Results active cases) against Libya Table 1 cases (`100 744`). The row sums to `173 148`, exceeding `100 744` by `72 404`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-deaths-member-states-pct` (`contingency`): Tested `[54, 1]` against `55` AU Member States with reported percentage `96%`. Exact ratio is `54/55 = 98.18%` (`98%`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
4. `chk-t1-regional-cases-deaths` (`contingency`): Verified the five-region case and death sums (`2 763 421` and `65 602`) and all ten printed regional percentages (`3%`, `12%`, `34%`, `43%`, `9%` for cases; `2%`, `9%`, `37%`, `46%`, `5%` for deaths). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-top9-cases-share` (`contingency`): Verified `[2283613, 479808]` against `2 763 421` (`82.64%` reproduces `82.6%`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the exact arithmetic link between the first two contradictions. Methods define active cases as `cumulative cases - deaths - recoveries`. For South Africa, Table 1 values yield `1 057 161 - 28 469 - 867 597 = 161 095`, matching the text (`n=161 095`). For Libya, Table 1 values yield `100 744 - 1478 - 73 252 = 26 014` active cases (and `394` per 100 000 population), whereas the Results text reports `98 418` active cases (`1491` per 100 000). The difference `98 418 - 26 014 = 72 404` equals the exact gap between Table 1 total recoveries (`2 292 067`) and Results text recoveries (`2 219 663`), indicating that the Results narrative retained an un-updated recovery count (`848` rather than `73 252`) for Libya.

## Falsification Checks & Alternative Explanations

We verified Table 1 by summing all 55 country rows directly: every regional subtotal (`Central`, `Eastern`, `Northern`, `Southern`, `Western`) and the Table 1 `Total` (`2 763 421` cases, `65 602` deaths, `2 292 067` recoveries, `26 333 428` tests) match the sum of the 55 individual country rows with zero difference. For the `54 (96%)` death-reporting statement, Table 1 confirms 54 countries reported at least one death and one country (Seychelles) reported `0` out of `55` AU Member States, so `96%` reflects `53/55` (the denominator used in the immediately following sentence for countries reporting >100 cases) rather than `54/55` (`98.2%`).

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict (`does_not_affect_headline`) is limited to the three confirmed arithmetic contradictions above. Minor prose discrepancies were also noted without kernel counts: the Summary states 18 countries exceeded the `2.2%` global CFR while Table 1 contains 19 countries with CFR `>2.2%` (17 actively reporting with >100 cases); five-country death share `(28 469 + 7631 + 7388 + 4730 + 2756) / 65 602 = 77.7%` is printed as `77%`; and Results state the remaining 46 countries reported `34` to `55 000` cases while Ghana reported `55 168`. What still stands: Table 1 continental and regional case, death, and testing totals, country-level CFRs and testing ratios, and Table 2 PHSM growth-rate metrics remain unaffected.
