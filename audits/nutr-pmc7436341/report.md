# Audit Report: nutr-pmc7436341 (PMC7436341)

Audit model: `antigravity-hourly` | Data license: `CC0-1.0` | Code license: `Apache-2.0`

## Target Work & Canonical Source Anchors

Target work: Casey Crump, Jan Sundquist, and Kristina Sundquist, "Preterm delivery and long term mortality in women: national cohort and co-sibling study." BMJ (2020;370:m2533), DOI `10.1136/bmj.m2533`, `PMC7436341`, PMID `32816755`, OpenAlex `W3075991300` (not retracted, 71 citations in OpenAlex). Funding disclosed in the article text: NHLBI/NIH (`R01 HL139536`), Swedish Research Council, Swedish Heart-Lung Foundation, and ALF project grant, Region Skane/Lund University. JATS history lists acceptance `2020-06-10` and publication `2020-08-19` (no received date or handling editor entries in XML). PubMed returns zero `CommentsCorrections` entries, and web search found no BMJ correction or erratum.

Cross-audit context: `priority_profile.json` lists zero `confirmed_links` and one prior `clean_links` match sharing authors Casey Crump and Jan Sundquist (`psyc-pmc6490674`, verdict `REPRODUCED_CLEAN`, where four adjusted hazard ratios matched log-scale midpoints while two uncounted cells, a `1.02` P value and a Table 3 total discrepancy, were noted).

Two public sources are pinned in `source_snapshot.json`:

- `pmc_pmc7436341` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7436341&retmode=xml`, SHA-256 `920278adca8347afdd87ac2dda5c3b45420f337be0b5fa5be20151d8f49dafa3`.
- `ww_pdf` (`oa_pdf`, 5 pages, 417,887 bytes): `https://pmc-oa-opendata.s3.amazonaws.com/PMC7436341.1/cruc054946.ww.pdf`, SHA-256 `166f455e1eb4fc642eb21b1e623dd3ca5f71d814182f9976d52412c15732e348`.

No publisher main-article PDF is hosted in the PMC S3 manifest (`pdf_url` is empty).

## Audited Claims & Verbatim Quotes

Supplemental Table 1 vs Table 2 (`chk_st1_fullterm_death_conservation`):

- `ww_pdf`, page 2: "No 140.0 (24,776) Reference 174.0 (8,067) 1.17 (1.14, 1.20); P<0.001 248.9 (3,402) 1.51 (1.45, 1.56); P<0.001 1.17 (1.14, 1.20); P<0.001 1.51 (1.45, 1.56); P<0.001 Yes 137.3 (23,640) 0.98 (0.97, 1.00); P=0.05 160.3 (6,917) 1.12 (1.09, 1.15); P<0.001 255.3 (2,885)"
- `pmc_pmc7436341`, `.//table-wrap[@id='tbl2']`: "(1.13 to 1.18) 1.11 (1.09 to 1.13) <0.001 19.5 (16.4 to 22.6) 12.0 3.2 Full term (39-41 weeks) 45 338 142.9 Reference Reference — Reference — — Post-term (≥42 weeks) 4908 158.9 1.05 (1.03 to 1.08)"
- `pmc_pmc7436341`, `.//table-wrap[@id='tbl1']`: "(3.6) 38 366 (2.8) 2029 (2.3) Pre-eclampsia 1030 (11.3) 6999 (15.4) 14 165 (10.1) 35 705 (6.5) 61 312 (4.5) 4101 (4.6) Other hypertensive disorders 102 (1.1) 681 (1.5) 1758 (1.3) 6234 (1.1) 12"

Table 1 Final parity (`chk_table1_parity_col_sum`):

- `pmc_pmc7436341`, `.//table-wrap[@id='tbl1']`: header `n=9107`, category counts `1726`, `3074`, `2500`, `1128`, and `678`.

Primary Table 2 and Table 3 hazard ratios (`REPRODUCED_CLEAN`):

- `tbl2`, 0-44 years: Preterm `1.41 (1.38 to 1.45) <0.001`, Early term `1.11 (1.09 to 1.13) <0.001`, Extremely preterm `1.70 (1.54 to 1.89) <0.001`.
- `tbl3`, 0-44 years: Preterm `1.39 (1.30 to 1.48) <0.001`.

Additional discrepancies checked in `repro.py`:

- Table 3 `<10 years`: `Preterm (<37 weeks) 940` and `Early term (37-38 weeks) 1694` vs Table 2 `Preterm (<37 weeks) 849` and `Early term (37-38 weeks) 1532`.
- Table 1 percentages: `Other and unknown` Late preterm `139 (1.0)` and `Depression` Full term `54 434 (5.0)`.

## Deterministic Forensic Verification

![PMC7436341 death-count conservation comparisons against Table 2 and 44-year person-year ceiling](diagrams/mechanism.svg)

Kernel check 1 (`chk_st1_fullterm_death_conservation`, verdict `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`): In `supplement_conservation` (`denominator_conservation` mode), full-term deaths in Supplemental Table 1 partitioned by pre-eclampsia (`24,776` No plus `23,640` Yes) sum to `48,416`, exceeding Table 2's full-term total (`45,338`) by `+3,078` deaths.

Kernel check 2 (`chk_table1_parity_col_sum`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In `contingency` mode, the five Final parity rows for Extremely preterm (`1,726`, `3,074`, `2,500`, `1,128`, `678`) sum to `9,106`, one below the column header `9,107`. All five other columns sum exactly to their headers, and all other multi-category variables in Extremely preterm sum to `9,107`.

Kernel checks 3 through 6 (`REPRODUCED_CLEAN`): Using `table_ratio_and_subgroup` (`log_ratio_ci_midpoint` mode), the primary 0-44 year adjusted hazard ratios for preterm (`1.41`, CI `1.38-1.45`, P `<0.001`), early term (`1.11`, CI `1.09-1.13`, P `<0.001`), extremely preterm (`1.70`, CI `1.54-1.89`, P `<0.001`), and co-sibling preterm (`1.39`, CI `1.30-1.48`, P `<0.001`) all match log-scale midpoint symmetry and Wald P-value bounds under rounding.

Offline verification in `repro.py` documents four further checks:

1. Supplemental Table 1 person-years and rates: Table 1 lists `61,312` full-term women with pre-eclampsia (`4.5%`) and `123,312` across all pregnancy lengths (`5.6%`). At the printed rate of `137.3` deaths per `100,000` person-years, `23,640` deaths implies `17.22` million person-years (`280.8` years per woman). Over the `44`-year maximum follow-up, `61,312` women yield at most `2.70` million person-years (`3,704` deaths at `137.3/100,000`), so `23,640` is `6.38` times that ceiling. Both Supplemental Table 1 preterm rates (`248.9` No and `255.3` Yes) also exceed Table 2's overall preterm rate (`206.5`). By contrast, Supplemental Table 2 (fetal growth) satisfies every upper bound (`33,912 + 5,304 = 39,216 <= 45,338` full term, `13,292 + 1,620 = 14,912 <= 17,671` early term, `6,531 + 1,015 = 7,546 <= 8,618` preterm).
2. Table 3 `<10 years` subset bound: Methods defines the co-sibling cohort as `1,188,730` women (`54.3%`) with at least one sister who had a singleton delivery. In `<10 years`, Table 3 lists `940` preterm deaths vs `849` in Table 2 (`110.7%`) and `1,694` early-term deaths vs `1,532` in Table 2 (`110.6%`), while `20-44 years` drops to `42.9%` and `42.5%` (and `0-44 years` sums internally to `5,018`, `10,077`, and `19,738`).
3. Table 1 percentage cells: `Other and unknown` birth country in Late preterm prints `139 (1.0)` where `139 / 140,262 = 0.0991%` (`0.1%`). `Depression` in Full term prints `54,434 (5.0)` where `54,434 / 1,353,288 = 4.0224%` (`4.0%`).
4. Table 2 and Table 4 totals and AF checks: Deaths in Table 2 (`0-44 years`) sum to `76,535`, matching Table 4 excluding nested breast cancer (`76,535`). Two Table 2 AF values differ slightly from `RD / Rate`: Extremely preterm `0-44 years` (`84.1 / 227.0 = 37.05%` vs `37.8%`) and Late preterm `<10 years` (`20.1 / 50.2 = 40.04%` vs `41.3%`). Implied person-years across Table 2 (`0-44 years`) sum to `49.87` million vs `50.7` million reported in Results.

## Counterfactual Mechanism & Sensitivity Analysis

In Supplemental Table 1, deaths split nearly evenly between pre-eclampsia No (`36,245`, `52.0%`) and Yes (`33,442`, `48.0%`), summing to `46.36` million implied person-years, and the adjusted hazard ratio for pre-eclampsia among full-term women is `0.98` (`0.97-1.00`, P `= 0.05`). That balanced split and null full-term ratio conflict sharply with pre-eclampsia's `4.5%` to `5.6%` prevalence in Table 1. One plausible mechanism is a mislabeled binary stratification variable or misplaced output block in Supplemental Table 1, though individual-level registry data would be required to identify the source variable.

For Table 3, `<10 years` represents `16.3%` of co-sibling deaths vs `8.7%` of full-cohort deaths in Table 2, and `10-19 years` ratios sit at `91.3%` (preterm) and `93.3%` (early term), while `20-44 years` ratios sit at `42.9%` and `42.5%`. Even accounting for younger birth-cohort concentration in sister sets, a subset cannot exceed `100%` of full-cohort deaths (`110.7%` and `110.6%`), indicating either a different follow-up window definition, woman duplication across strata, or stale event counts in Table 3. Crucially, neither Table 3 nor Supplemental Table 1 alters the primary Table 2 all-cause hazard ratios (`1.41`, `1.70`, `1.11`) or the Supplemental Table 2 fetal-growth interaction results.

## Falsification Checks & Alternative Explanations

For `chk_st1_fullterm_death_conservation`, I checked Supplemental Table 1 footnotes a and b in `cruc054946.ww.pdf` page 2. No footnote discloses overlapping categories, duplicated women, or an alternate cohort. I also tested whether "ever had pre-eclampsia" across multiple pregnancies could reconcile `23,640` deaths: even all `123,312` women with pre-eclampsia across every gestational-age category in Table 1 yield at most `5.43` million person-years over 44 years, still less than one-quarter of the `22.66` million implied person-years in the Yes row of Supplemental Table 1. Moreover, missing data can only lower subgroup counts, never lift the sum `3,078` above Table 2's total of `45,338`.

For `chk_table1_parity_col_sum`, Table 1 has no footnote element in XML, Methods states covariates other than BMI and smoking were over `99%` complete, and every woman entering the cohort had at least one delivery (so parity is at least `1`). Because the PMC S3 manifest provides no publisher PDF, XML conversion error cannot be ruled out for the three Table 1 cells (`9,106` vs `9,107`, `139 (1.0)`, and `54,434 (5.0)`). In contrast, `cruc054946.ww.pdf` is a direct publisher-supplied PDF.

## Limitations & Scope of Verdict

De-identified Swedish registry microdata are not publicly available ("No additional data available"), so Cox models, multiple imputation, and person-year totals could not be re-estimated. OpenAlex returned HTTP 429 during reference retraction screening for the 36 reference DOIs, though the target article (`W3075991300`) was confirmed not retracted. The `FINDING_CONFIRMED` verdict rests on two kernel-verified discrepancies: Supplemental Table 1 full-term death conservation (`48,416` vs `45,338`) and Table 1 Final parity column sum (`9,106` vs `9,107`). Both are classified `tier2_table_arithmetic` and `does_not_affect_headline`, because the primary Table 2 and 3 hazard ratios remain consistent.
