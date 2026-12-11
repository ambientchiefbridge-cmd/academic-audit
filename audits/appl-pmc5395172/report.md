# Audit Report: Changes in prices, sales, consumer spending, and beverage consumption one year after a tax on sugar-sweetened beverages in Berkeley, California, US: A before-and-after study.

- Work ID: `appl-pmc5395172`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002283`
- PMCID: `PMC5395172`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

Silver et al. (2017) evaluated the first-year effects of Berkeley, California's $0.01/oz sugar-sweetened beverage (SSB) excise tax using three observational datasets: (1) repeated store price surveys across 26 Berkeley retailers (December 2014, June 2015, and March 2016); (2) electronic point-of-sale (POS) scanner data covering 15.5 million transactions across three Berkeley and six non-Berkeley supermarkets (January 2013–February 2016); and (3) repeated cross-sectional telephone dietary and shopping behavior surveys of adult Berkeley residents at baseline (November–December 2014; 649 interviewed, 623 in the final analytic sample) and follow-up (November–December 2015; 654 interviewed, 613 in the final analytic sample, including 346 repeat respondents). The study was received by PLoS Medicine on 2016-11-09, accepted on 2017-03-10 (121-day review turnaround), and published on 2017-04-18 under a CC-BY 4.0 license.

Canonical source anchors verified by SHA-256 digest:

- `pmc_pmc5395172` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5395172&retmode=xml` (SHA-256: `3f3de06aad16b35ccb646902da343e4114486cc0a54a1749c6ce9f57b2708663`)
- `pmed_s004_txt` (`authorized_text`, extracted from CC-BY 4.0 S2 Table `pmed.1002283.s004.docx`): `sources/pmed.1002283.s004.txt`
- `pmed_s006_txt` (`authorized_text`, extracted from CC-BY 4.0 S4 Table `pmed.1002283.s006.docx`): `sources/pmed.1002283.s006.txt`
- `pmed_s015_txt` (`authorized_text`, extracted from CC-BY 4.0 S13 Table `pmed.1002283.s015.docx`): `sources/pmed.1002283.s015.txt`
- `pmed_s016_txt` (`authorized_text`, extracted from CC-BY 4.0 S1 Text `pmed.1002283.s016.docx`): `sources/pmed.1002283.s016.txt`

## Audited Claims & Verbatim Quotes

In the main article (`pmc_pmc5395172`), Methods and Results state the final analytic sample sizes for the 2014 and 2015 dietary surveys:

> "After exclusion due to missing values on self-reported race/ethnicity, age, education, income, and monthly intake of SSBs, the final analytic sample included 623 at baseline and 613 at follow-up." (`sec013`)

Table 1 (`pmed.1002283.t001`) repeats `Pre-tax (Nov.–Dec. 2014), n = 623` and `Post-tax (Nov.–Dec. 2015), n = 613` and reports taxed beverage intake changes of `-6.4, p = 0.56` kcal/capita/day (45.1 to 38.7) and `-24.0, p = 0.24` grams/capita/day (121.0 to 97.0), alongside untaxed beverage changes of `31.9*, p = 0.04` kcal/capita/day (115.7 to 147.6) and `57.1, p = 0.22` grams/capita/day (1,839.4 to 1,896.5). By contrast, the Abstract states:

> "Reductions in self-reported mean daily SSB intake in grams (-19.8%, p = 0.49) and in mean per capita SSB caloric intake (-13.3%, p = 0.56) from baseline to post-tax were not statistically significant." (`abstract`)

And the Results text (`sec013`) states:

> "Daily usual taxed beverage intake was 121 g/d pre-tax and 97 g/d post-tax (-13.3%, p = 0.49), while mean caloric intake of taxed beverages went from 45 kcal/d to 39 kcal/d (-19.8%, p = 0.56) (Table 1); neither difference is statistically significant."

In the supplementary files, S13 Table (`pmed_s015_txt`) lists demographic counts under `2014 (n=623)`:

> "Gender, No. (%) | | | 0.6 | |
> Male | 287 (48%) | 255 (51%) | | | 2323 (49%)
> Female | 345 (52%) | 358 (49%) | | | 2347 (51%)"

For the store price surveys, S1 Text (`pmed_s016_txt`) states:

> "In the pre-tax round conducted in December 2014, 744 prices were collected for beverages (560 for the standard beverage panel, and 184 for the supplemental beverage panel) (S2 Table). In the June 2015 round, 798 prices were collected (602 for beverages in the standard beverage panel, and 196 for supplemental beverages)."

In S2 Table (`pmed_s004_txt`), `All Stores (N=26)` sums to 560, 602, and 511 standard-panel prices across the three rounds, while `Large chain supermarkets (N=6)` reports 44 Soda + 11 Energy + 1 Sport + 13 Tea (69 taxed) and 27 Soda + 11 Energy + 2 Sport + 1 Tea + 11 Juice + 13 Milk + 10 Water (75 untaxed), totaling 144 prices in December 2014. By contrast, S4 Table (`pmed_s006_txt`) reports `Round 1: December 2014 | 48 | 15.01 | 2.29 | 51 | 10.79 | 1.45` (99 prices) for `Large supermarkets (n=6)`.

## Deterministic Forensic Verification

1. **`chk-supp-s13-gender` (`supplement_conservation`, `denominator_conservation`)**: Testing `main_text_n = 623` against S13 Table's 2014 Gender counts `[287, 345]` with `declared_missing_or_excluded = 0` yields `supplement_sum = 632` and `min_unexplained_gap = 9`, returning `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`. Every other 2014 partition in S13 Table sums exactly to 623 (`122 + 501 = 623`, `70 + 100 + 453 = 623`, `428 + 65 + 67 + 63 = 623`), and all 2015 partitions sum to 613 (`255 + 358 = 613`).
2. **`chk-supp-s2-stores` (`supplement_conservation`, `denominator_conservation`)**: Testing `main_text_n = 560` (December 2014 standard-panel total in S2 Table `All Stores (N=26)` and S1 Text) against the four mutually exclusive store-type panels in S2 Table (`[144, 74, 58, 329]`) yields `supplement_sum = 605` and `min_unexplained_gap = 45`, returning `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`. Across rounds 2 and 3, the same store-type panels sum to 644 (vs. 602) and 553 (vs. 511).
3. **Clean verification controls (`chk-reg-table1-untaxed-kcal`, `chk-ed-timeline`, `chk-llm-residue`)**: In Table 1, post-tax untaxed caloric intake (`beta = 147.6`, `95% CI [116.3, 178.9]`, `df_resid = 612`) passes `regression_consistency` (`REPRODUCED_CLEAN`), as do the POS price models in S8 and S9 Tables. The editorial timeline (`2016-11-09` to `2017-03-10`, 121 days) passes `editorial_and_cartel_forensics` (`REPRODUCED_CLEAN`), and full-text screening passes `llm_and_reference_forensics` (`REPRODUCED_CLEAN`). All 18 reference DOIs resolved to matching OpenAlex works with zero retractions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In S13 Table, the 2014 Gender sum of 632 differs from `n = 623` by `+9`, matching a digit transposition of `278` to `287` (`278 + 345 = 623`), or alternatively `287 + 336 = 623`, or retention of 9 participants excluded from the analytic sample (`n = 649` baseline interviews minus `26` excluded). Because percentages in S13 Table are raked survey-weighted estimates (48% Male, 52% Female), a typographical count error does not alter weighted proportions or regression models.

In S2 Table, comparing all four store-type panels directly against S4 Table (`pmed.1002283.s006.txt`) localizes the exact source of the `+45` gap: in December 2014, Small chain supermarkets/gas stations (`36 + 38 = 74`), Pharmacies (`29 + 29 = 58`), and Independent stores (`168 + 161 = 329`) are identical between S2 Table and S4 Table, whereas S4 Table lists `48 + 51 = 99` prices for `Large supermarkets (n=6)`, which sums to `99 + 74 + 58 + 329 = 560` (matching S2 `All Stores` 281 taxed + 279 untaxed = 560). Across June 2015 and March 2016, S4 Table similarly sums to `298 + 304 = 602` and `263 + 248 = 511`.

In the main paper, Results (`sec013`) inverts the percent changes for taxed grams (`(97 - 121) / 121 = -19.83%`, misprinted as `-13.3%`) and taxed calories (`(39 - 45) / 45 = -13.33%`, misprinted as `-19.8%`; unrounded `-6.4 / 45.1 = -14.19%`), while Abstract, Editors' Summary, and Results all report `p = 0.49` for taxed grams against `p = 0.24` in Table 1. Results also reports `p = 0.02` vs. Table 1 `p = 0.04` for untaxed calories, `p = 0.21` vs. `p = 0.22` for untaxed grams, and `+0.69¢/oz` vs. `+0.65¢/oz` (Abstract and S9 Table) for sales-weighted price pass-through.

## Falsification Checks & Alternative Explanations

1. **Missingness or non-binary coding in S13 Table**: Missing gender values would yield a sum below `n = 623`, not `632 > 623`; only two mutually exclusive rows (Male, Female) are listed, and all other 2014 demographic rows sum exactly to 623.
2. **Supplemental panel inclusion or store overlap in S2 Table**: Including supplemental-panel prices gives 744 (December 2014) and 798 (June 2015), not 605 and 644. Moreover, store-type double-counting cannot explain `Tea (Untaxed)` in June 2015 and March 2016, where the four store-type panels sum to `2 + 0 + 0 + 1 = 3 < 5` and `1 + 2 + 1 + 3 = 7 < 8` relative to `All Stores (N=26)`.
3. **Significance-threshold impact**: Neither the `p = 0.49` vs. `p = 0.24` discrepancy for taxed beverage grams nor the `p = 0.02` vs. `p = 0.04` discrepancy for untaxed beverage calories crosses the `alpha = 0.05` significance threshold.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic consistency, table-to-text correspondence, regression CI bounds, editorial chronology, and bibliographic DOI integrity from the published JATS XML and CC-BY 4.0 supplementary tables. Raw store-scanner microdata, store price survey spreadsheets, and telephone survey microdata were not publicly deposited (`data_deposit_urls: []`), so econometric regressions and NCI bootstrap procedures were not re-estimated from raw participant or barcode records. The confirmed conservation findings in S13 Table and S2 Table, together with the narrative text-versus-table discrepancies in Table 1 and S9 Table, document reporting and tabulation inconsistencies in the published record without implying intent or altering the statistical significance direction of the study's main POS or intake conclusions.
