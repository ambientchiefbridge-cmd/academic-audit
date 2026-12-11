# Audit Report: appl-pmc10263318

## Target Work & Canonical Source Anchors

This audit evaluates Martinson et al. (2023), "Evaluating systematic targeted universal testing for tuberculosis in primary care clinics of South Africa: A cluster-randomized trial (The TUTT Trial)," published in PLoS Medicine (`DOI: 10.1371/journal.pmed.1004237`, `PMCID: PMC10263318`, `PMID: 37216385`, OpenAlex `https://openalex.org/W4377289583`, `CC BY 4.0`). Forensic verification anchors to two SHA-256-pinned canonical sources: the live NCBI Entrez PMC JATS XML (`PMC10263318_fullText.xml`, `207,848` bytes, SHA-256 `4349911ade0a98f689b365e91b1a6dbdf596402647a5772c17ff3102f739583d`, retrieved `2026-12-11T10:59:40Z` / `2026-12-11 04:59:40 CST`) and the CC BY 4.0 Supplementary Table S1 XML extracted from `journal.pmed.1004237.s002` ([sources/s1_table_document.xml](sources/s1_table_document.xml), `183,773` bytes, pure LF SHA-256 `40c2225b930f1681d9907aa9a8941a34deb80f34ddbaa30155d15a614444e702`). JATS front matter records submission on `2022-10-02`, acceptance on `2023-04-21` (`201` days turnaround), publication on `2023-05-22`, 18 named individual authors (`contrib-type="author"`, led by corresponding author `Neil A. Martinson`) plus `the TUTT Trial team`, and one verified handling Senior Editor (`Philippa Dodd`) in the `editor-report` `sub-article` decision letters (`sub-article` letters also identify Academic Editor `Amitabh Suthar`; no manuscript co-author carries an editorial role).

Live queries against OpenAlex (`is_retracted: false`, `45` citations) and PubMed (`PMID 37216385`, zero `CommentsCorrections`) show no retraction or erratum; Crossref records a routine PLOS Medicine publisher `new_version` self-update dated `2023-06-13`. Priority profiling gives `priority_score: 38.5` (`cited_by_count: 43`) with `confirmed_links` pointing to prior PLoS Medicine audit `nutr-pmc2020496` (`CONTINGENCY_MARGIN_IMPOSSIBILITY` on mispaired count-percentage reporting in Vandenbroucke et al., 2007). In `appl-pmc10263318`, the same taxonomy class (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) recurs across three distinct numerical tables and prose summaries. Neither `clin-pmc7117673` nor `nutr-pmc12844829` in `cluster:author(2)` has an existing audit under `audits/`.

## Audited Claims & Verbatim Quotes

Six deterministic checks anchor verbatim in `PMC10263318_fullText.xml` and `s1_table_document.xml`:

1. Total laboratory test count vs assay breakdown (`//body//p[contains(.,'295,801')]`): `"Using data extracted from the CDW for all 62 trial clinics' study months, from March 2018 through to March 2020, a total of 295,801 TB laboratory tests. Of these, 222,905 (9.6% positive for M . tuberculosis ) were Ultra and 66,746 (10.5% positive for M . tuberculosis ) were liquid mycobacterial culture)."`
2. Table 2 sex vs age stratified `Total Tests` (`//table-wrap[@id='pmed.1004237.t002']`): Trial Intervention sex cells (`30,228` men, `39,228` women, `2,645` unknown sex) vs age cells (`1,324`, `30,711`, `39,553`, `1,219` missing age); Trial Control sex cells (`28,399`, `33,474`, `1,123` unknown) vs age cells (`1,199`, `27,717`, `33,105`, `1,975` missing age).
3. Supplementary Table S1 antiretroviral therapy (`ART`) subgroup totals (`//*[local-name()='tbl'][1]` in `s1_table_document.xml`): `"ART status known † ( #) 8510 655 348 424 On ART † (# [%]) 7421 479 (6.5%) 238 (3.2%) 294 (4 .0 %) Not on ART † (# [%]) 1230 197 (16.0%) 130 (10.6%) 150 (12.2%)"`.
4. Table 1 clinic counts and clinic months (`//table-wrap[@id='pmed.1004237.t001']`): `4 + 13 + 13 = 30` control clinics (`360` months) and `6 + 13 + 13 = 32` intervention clinics (`315` months).
5. Table 2 pretrial sex and age totals (`//table-wrap[@id='pmed.1004237.t002']`): `52,524` tests in pretrial intervention clinics and `64,169` in pretrial control clinics.
6. Competing interests and funding (`//fn[@id='coi001']` and `<funding-group>`): `"NAM's institution receives funding from Pfizer which funds an unrelated observational study. Pfizer had no role in the design or conduct of this trial."`

## Deterministic Forensic Verification

Three confirmed margin-conservation failures (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and three clean supporting checks establish `FINDING_CONFIRMED`:

```
check_id                                 kernel       verdict                          summary
chk-p025-ultra-culture-total-mismatch    contingency  CONTINGENCY_MARGIN_IMPOSSIBILITY 222,905 + 66,746 = 289,651 != 295,801 (-6,150)
chk-table2-trial-sex-vs-age-tests        contingency  CONTINGENCY_MARGIN_IMPOSSIBILITY Sex vs Age sums: 72,101 vs 72,807; 62,996 vs 63,996
chk-s1-table-art-status-conservation     contingency  CONTINGENCY_MARGIN_IMPOSSIBILITY On ART + Not on ART exceeds Known in all 4 cols
chk-table1-clinic-allocation-clean       contingency  REPRODUCED_CLEAN                 30 Control + 32 Intervention = 62 clinics exact
chk-table2-pretrial-sex-age-clean        contingency  REPRODUCED_CLEAN                 Pretrial Sex == Age exact (52,524; 64,169)
chk-coi-and-funders-disclosed            funding_coi  REPRODUCED_CLEAN                 Pfizer, BMGF OPP1191585, SA DoH, NIH disclosed
```

In [proof.json](proof.json), `verify_contingency` verifies exact arithmetic conservation violations at all three confirmed loci. Across `[P025]`, `222,905` Ultra tests plus `66,746` culture tests equal `289,651`, leaving `6,150` tests unaccounted for relative to the stated total `295,801`. In `Table 2`, Sex and Age `Total Tests` agree identically in the Pretrial columns (`52,524` and `64,169`) yet diverge by `-706` (`72,101` vs `72,807`) in Trial Intervention and exactly `-1,000` (`62,996` vs `63,996`) in Trial Control. In `Supplementary Table S1`, `On ART` plus `Not on ART` exceeds `ART status known` simultaneously across Overall (`8,651` vs `8,510`, `+141`), Xpert trace included (`676` vs `655`, `+21`), Xpert trace excluded (`368` vs `348`, `+20`), and Xpert/culture positive (`444` vs `424`, `+20`).

![Forensic Verification Diagram for appl-pmc10263318](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Cross-reconciling `Table 2` and `[P030]` isolates the exact source of the `6,150`-test discrepancy in `[P025]`: summing Table 2's four `Xpert Ultra` columns (`47,660 + 58,057 + 67,384 + 55,954`) equals `229,055` (NOT `222,905`), and summing Table 2's four culture columns (`10,323 + 10,132 + 34,402 + 11,889`) equals `66,746`. Adding `229,055 + 66,746` equals `295,801` identically, matching the four period totals listed in `[P030]` (`57,983 + 101,786 + 67,843 + 68,189 = 295,801`). Likewise, summing Table 2's four Ultra positive counts (`4,911 + 5,849 + 5,315 + 5,286 = 21,361`) over `229,055` equals `9.33%` (`9.3%`), whereas dividing `21,361` by `222,905` equals `9.58%` (`9.6%` as printed in `[P025]`). Thus `222,905` in `[P025]` appears to reflect either a numeral transcription error (`229,055` vs `222,905`) or an unstated valid-assay subset used in `9.6%` while leaving `295,801` unadjusted.

In `Table 2`, all four arm-periods preserve identical `Positive` counts across Sex and Age partitions (`6,330`, `7,332`, `6,777`, `6,750`). Every single Sex-stratified rate per clinic month reproduces `positive / 315` or `positive / 360` (`12.18`, `7.28`, `0.64`, `12.00`, `7.82`, `0.55`, `12.79`, `8.01`, `0.71`, `11.41`, `6.89`, `0.44`), whereas in `Trial Control` `Missing age` (`113` cases over `360` months = `0.314`) prints rate `0.1` alongside `>45` printing `9.3` (`3,293 / 360 = 9.15`), indicating a `0.2` rate transposition between `>45` and `Missing age`. Furthermore, Pretrial `Table 2` Sex/Age totals (`52,524` and `64,169`) reflect unique individual-month tests (`Ultra` and/or `culture` combined per footnote), confirming that Sex and Age sums should conserve equally in Trial columns (`72,101 == 72,807` and `62,996 == 63,996`).

In `Supplementary Table S1`, positivity percentages inside `On ART` (`479/7,421 = 6.5%`, `238/7,421 = 3.2%`, `294/7,421 = 4.0%`) and `Not on ART` (`197/1,230 = 16.0%`, `130/1,230 = 10.6%`, `150/1,230 = 12.2%`) compute internally from `7,421` and `1,230`. Notice `CD4 count known` directly above equals `8,665`, nearly equal to `7,421 + 1,230 = 8,651`, whereas `ART status known` prints `8,510` (plus `655`, `348`, `424`), leaving `141` (`21`, `20`, `20`) discordant entries relative to `On ART + Not on ART`.

## Falsification Checks & Alternative Explanations

Before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY`, four benign explanations were tested and ruled out:

1. Unreported third laboratory test type in `[P025]`: Methods `[P014]` through `[P016]` specify only `Xpert MTB/RIF Ultra` and `MGIT` liquid culture, and Table 2's Ultra (`229,055`) plus culture (`66,746`) sum equals `295,801` identically, ruling out any residual assay category for the `6,150` difference.
2. Age `>99` missingness reallocation or uncaptured missing sex/age rows in `Table 2`: Footnote `*` (`*Ages >99 years were assumed to be missing`) moves counts between `>45` and `Missing age` without altering total tests across all four Age categories, and both partitions include explicit `Unknown sex` and `Missing age` rows under the exact same `‡` footnote, yielding identical sums in Pretrial (`52,524`, `64,169`) and all four `Positive` columns.
3. Overlapping high-risk groups vs mutually exclusive `ART` status in `S1 Table`: While `PLHIV` (`21,734`), `TB contact` (`12,492`), and `Prior TB` (`1,573`) legitimately exceed `30,513` due to overlapping eligibility criteria (`[P029]`), `On ART` and `Not on ART` are mutually exclusive binary status categories within `ART status known` (`8,510`) and cannot sum to `8,651` (`+141`) or exceed `655`, `348`, and `424` in positive subcolumns. Note also that footnote `†` explains partial missingness relative to all `21,734` PLHIV because ART questions were added partway through the trial, but it cannot explain why `On ART + Not on ART` (`8,651`) exceeds the stated `ART status known` denominator (`8,510`).
4. Editorial-letter contributor role check and prior version updates: Verifying `<contrib>` tags across `article-meta` and `sub-article[1..7]` confirmed `Philippa Dodd` is strictly the `PLoS Medicine` Senior Editor (`sub-article[@article-type='editor-report']`) and not a trial co-author, and neither OpenAlex nor PubMed records any erratum explaining the `Table 2` or `S1 Table` discrepancies.

## Limitations & Scope of Verdict

This audit relies solely on canonical public JATS XML and `CC BY 4.0` Supplementary Table S1 (`s1_table_document.xml`), as clinic-level NHLS CDW extracts require IRB and PHRU Data Access Committee approval (`Data Availability` note). Primary cluster-level outcome conclusions in the trial (contemporaneous `IRR 1.14`, `95% CI 0.94-1.38`, `p = 0.46`; difference-in-differences `IRR 1.17`, `95% CI 1.14-1.19`, `p < 0.001`) depend on unique TB case totals (`6,777` intervention vs `6,750` control), which match identically across Sex and Age in `Table 2` (`6,330`, `7,332`, `6,777`, `6,750`), so these `Total Tests` and `S1 Table` ART denominator inconsistencies do not overturn the reported primary case-rate IRRs. Instead, the confirmed discrepancies reflect objective internal count-conservation errors within descriptive assay, testing, and subgroup summary reporting under `CONTINGENCY_MARGIN_IMPOSSIBILITY`.

## License & AI-Assistance Disclosure

This audit report (`report.md`), canonical snapshot (`source_snapshot.json`), proof record (`proof.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. The staged supplementary XML ([sources/s1_table_document.xml](sources/s1_table_document.xml)) remains licensed under `CC-BY-4.0` per the original authors and `PLoS Medicine`. Verification kernel scripts under `tools/` remain licensed under `Apache-2.0`. Automated inspection, forensic verification, and report drafting were assisted by `antigravity-hourly`, with every quote anchor and integer identity verified deterministically against the pinned canonical files.
