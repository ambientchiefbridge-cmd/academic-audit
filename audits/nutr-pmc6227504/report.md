# Audit Report: Global, regional, and national age-sex-specific mortality and life expectancy, 1950-2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6227504`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31891-9`
- PMCID: `PMC6227504`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2017 all-cause mortality and life expectancy systematic analysis published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)31891-9`, PMCID `PMC6227504`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6227504`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational demographic study.

Table 1 (`tbl1`, 233 rows) tabulates `2017` probability of death (`5q0`, `45q15`), life expectancy at birth and at age 60 years, and total deaths in thousands by sex across Global, five Socio-demographic Index (SDI) quintiles, seven GBD super-regions, `21` regions, `195` countries and territories, and four UK subnational units.

## Audited Claims & Verbatim Quotes

Five hierarchical conservation checks audit the Table 1 death counts (`Total deaths (thousands)`, Male and Female) against Methods (`cesec20`): `"organised by geographic units or locations, with seven super-regions, 21 regions nested within those super-regions, and 195 countries or territories within the 21 regions."`

1. East Asia and its three listed locations (`tbl1`): `"East Asia ... 6375 (6121 to 6624) 4670 (4483 to 4866) China ... 6052 (5802 to 6297) 4400 (4214 to 4591) North Korea ... 113 (101 to 126) 122 (101 to 146) Taiwan (province of China) ... 106 (100 to 112) 73 (69 to 78)"`.
2. Global row (`tbl1`): `"Global ... 30 387 (29 986 to 30 775) 25 558 (25 224 to 25 885)"`.
3. Seven super-regions (`tbl1`): `Central Europe, eastern Europe, and central Asia` (`2427`, `2303`), `High income` (`4885`, `4784`), `Latin America and Caribbean` (`1895`, `1501`), `North Africa and Middle East` (`1684`, `1179`), `South Asia` (`6587`, `5813`), `Southeast Asia, east Asia, and Oceania` (`8837`, `6574`), and `Sub-Saharan Africa` (`4072`, `3404`).
4. Constituent regions of `Southeast Asia, east Asia, and Oceania` (`tbl1`): `East Asia` (`6375`, `4670`), `Oceania` (`65`, `45`), and `Southeast Asia` (`2397`, `1859`).

## Deterministic Forensic Verification

1. `chk-t1-east-asia-male-conservation` (`supplement_conservation`): The three listed East Asia locations sum to `6052 + 113 + 106 = 6271` thousand male deaths against the printed regional total of `6375` thousand, leaving `104` thousand male deaths unaccounted for. Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
2. `chk-t1-east-asia-female-conservation` (`supplement_conservation`): The three listed East Asia locations sum to `4400 + 122 + 73 = 4595` thousand female deaths against the printed regional total of `4670` thousand, leaving `75` thousand female deaths unaccounted for (`179` thousand deaths total across sexes). Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
3. `chk-t1-global-superregions-male` (`supplement_conservation`): All seven super-regions (`2427 + 4885 + 1895 + 1684 + 6587 + 8837 + 4072`) sum exactly to `30 387` thousand Global male deaths. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-global-superregions-female` (`supplement_conservation`): All seven super-regions (`2303 + 4784 + 1501 + 1179 + 5813 + 6574 + 3404`) sum exactly to `25 558` thousand Global female deaths. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-sea-eao-superregion` (`supplement_conservation`): `East Asia` (`6375`) + `Oceania` (`65`) + `Southeast Asia` (`2397`) sum exactly to `8837` thousand male deaths (`4670 + 45 + 1859 = 6574` female), confirming that `6375` and `4670` propagate upward into super-region and global totals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the 21 GBD regions in Table 1, 19 regions reconcile cleanly to their listed countries within integer rounding (when UK subnational rows `England`, `Northern Ireland`, `Scotland`, and `Wales` are not double-counted alongside `UK`). Only `East Asia` shows a gap: `+104` thousand males and `+75` thousand females (`+179` thousand total). Notably, `104` thousand males and `75` thousand females lie within `2` thousand of the printed `Taiwan (province of China)` counts (`106` thousand males and `73` thousand females). Meanwhile, the global total (`30 387 + 25 558 = 55 945` thousand) matches the GBD 2017 Causes of Death total (`55 945.7` thousand in `PMC6227606`).

## Falsification Checks & Alternative Explanations

Table 1 footnotes (`"Data in parentheses are 95% uncertainty intervals. Super-regions, regions, and countries are listed in alphabetical order. SDI=Socio-demographic Index."`) declare no omitted East Asian territories or excluded deaths. Table 1 already contains all `195` GBD countries and territories. Hong Kong and Macao are subnational units within China in GBD and total roughly 50,000 deaths per year, less than one-third of the `179,000`-death gap.

Two additional uncounted observations were recorded without flagging: (a) the five SDI quintiles sum to `30 280` thousand male and `25 457` thousand female deaths (`107`k male and `101`k female below Global), where Methods note cutoffs were applied from countries with populations above 1 million; and (b) Results prose (`cesec160`) states global population grew `"from 2·57 billion (2·52–2·62) in 1950 to 7·64 billion (7·39–7·87) in 2017—increase of 297·2% (293·6–299·9)"`, reporting the ratio `7.64 / 2.57 = 2.973` (`297.2%`) instead of the percentage increase `(7.64 - 2.57) / 2.57 = 197.3%`.

## Limitations & Scope of Verdict

This audit examines the JATS XML only and does not inspect external appendix tables (`appendix 1` and `appendix 2`). Because the `179,000`-death country-sum gap is isolated to the `East Asia` rows in Table 1 while Global totals, all seven super-regions, all 19 other regions, and GBD 2017 cause-of-death totals reconcile cleanly, the paper's headline global mortality and life-expectancy findings remain intact.
