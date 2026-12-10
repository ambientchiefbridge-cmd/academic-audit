# Audit Report: nutr-pmc2020496

## Target Work & Canonical Source Anchors

This audit examines Jan Paul Vandenbroucke, Erik B von Elm, Douglas G. Altman, Peter Christian Gøtzsche, Cynthia D. Mulrow, Stuart Pocock, Charles Poole, James J. Schlesselman, Matthias Egger, and the STROBE Initiative, Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration, PLoS Medicine 2007;4(10):e297 (`DOI: 10.1371/journal.pmed.0040297`, `PMCID: PMC2020496`, received `2007-07-20`, accepted `2007-08-30`, published `2007-10-16`, turnaround 41 days, cited 6,471 times in OpenAlex). In the audit priority queue (`rank 5`, `priority_score 63.44`), this work shares co-author Matthias Egger (`0000-0001-7462-5132`) and institution University of Bern (`ror: 02k7v4d05`) with previously audited guideline `appl-pmc8546498` (STROBE-MR explanation and elaboration, BMJ 2021). All ten JATS XML contributor records carry `contrib-type="author"` with no handling editor listed, so `editors` is recorded as empty.

Two canonical open-access records are SHA-256-pinned in `source_snapshot.json`:

- Target article JATS XML (`pmc_pmc2020496`, `PMC2020496`): SHA-256 `56da90c9951978868a91c739c800dbdf2ecb42302841cb901eecd60f3f5a9378`.
- Upstream Reference 137 immutable OpenAlex snapshot (`openalex_morton2006`, Morton, Cahill, and Hartge, Am J Epidemiol 2006;163:197-203, `DOI: 10.1093/aje/kwj036`): SHA-256 `f07c75550412acbea1ef2902799fddea8367887923a6d283ee03fd93ccdeccdd`.

## Audited Claims & Verbatim Quotes

Under Item 13(a) ("Participants: Report the numbers of individuals at each stage of study"), the explanation text summarizes an empirical literature survey of participation reporting across three observational study designs (`XPath: /pmc-articleset/article/body/sec[2]/sec[27]/sec[2]/p[3]`):

- Check 1 (`c1_item13a_case_control_pct_impossibility`): verbatim quote `"47 of 107 case-control studies (59%), 49 of 154 cohort studies (32%), and 51 of 86 cross-sectional studies (59%)"`.
- Check 2 (`c2_item13a_sibling_designs_control`): sibling fractions in the same sentence, `"49 of 154 cohort studies (32%), and 51 of 86 cross-sectional studies (59%)"`.
- Check 3 (`c3_item12e_missing_data_control`, `XPath: /pmc-articleset/article/body/sec[2]/sec[25]/sec[1]/p`): sensitivity-analysis exemplar quoting Dunn et al. (Reference 120), `"missing' dead patients with insufficient data (38/148=25.7%) as compared to live patients (15/437=3.4%)"`.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-verified JATS XML of `PMC2020496` yields one confirmed arithmetic impossibility and two clean controls:

- Check 1 (`c1_item13a_case_control_pct_impossibility`): `table = [[47, 60]]`, `reported_row_totals = [107]`, `reported_pct = 59` (`decimals = 0`). Exact percentage is `47 / 107 * 100 = 43.9252%`, which rounds to `44%` under both half-up and half-even rounding. The printed `59%` exceeds the exact value by `+15.07` percentage points (`anomaly = percentage_mismatch`, `feasible = false`, `verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Check 2 (`c2_item13a_sibling_designs_control`): `49 / 154 = 31.818%` (`32%`) and `51 / 86 = 59.302%` (`59%`), `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 3 (`c3_item12e_missing_data_control`): `38 / 148 = 25.676%` (`25.7%`) and `15 / 437 = 3.432%` (`3.4%`), `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.

All three XPath quote anchors verify verbatim against `PMC2020496_fullText.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The SHA-256-pinned canonical OpenAlex record for cited Reference 137 (Morton, Cahill, and Hartge 2006, `10.1093/aje/kwj036`) establishes the exact transcription mechanism. Morton et al.'s abstract reports the three study designs in descending percentage order: `"At least some information regarding participation was provided in 59% of cross-sectional studies, 44% of case-control studies, and 32% of cohort studies."` When the STROBE authors reordered the list to place case-control studies first, cohort studies second, and cross-sectional studies third, the first percentage from Morton et al.'s abstract (`59%`, belonging to cross-sectional studies) was copied onto `47 of 107 case-control studies`, while `59%` also stayed attached to `51 of 86 cross-sectional studies`. The true `44%` figure for case-control studies was lost during reordering, creating an error that originated during secondary summarization in `PMC2020496` rather than in Morton et al. (2006).

A complete scan of every other explicit fraction and ratio in the JATS XML prose and boxes shows generally consistent arithmetic with three minor rounding or unrounded-input differences that we do not elevate to defects. First, under Item 9 (citing Tooth et al. 2005, Reference 5), `"14 of 49 (28%)"` evaluates to `28.571%` (standard rounding `29%`, a `0.57` percentage-point floor truncation difference), whereas the sibling count `"35 (71%)"` (`71.429%`) and Item 6(a)'s `"17 of 49 reports (35%)"` (`34.694%`) round normally. Second, Box 7 prints `1001/619` as `1.61` instead of `1.62` (`1.6171`), while `249/17 = 14.647` (`14.6`) and the rate differences (`232` and `382`) are exact. Third, Box 8 prints `3.7 x 6.9` as `25.7` rather than `25.53`, which is consistent with multiplying unrounded odds ratios from Vandenbroucke et al. (1994) prior to one-decimal display (`3.7 + 6.9 - 1 = 9.6` and `34.7 - 9.6 = 25.1` are exact). All remaining explicit survey and exemplar fractions verify cleanly: Item 11 (`42/50 = 84%`, `22/110 = 20%`), Item 12(a) (`93/169 = 55.03% -> 55%`), and Item 13(a)'s bartender cohort exemplar (`105 - 13 - 9 = 83`, `83 - 22 - 36 = 25`, `54/67 = 80.60% -> 81%`, `53/54 = 98.15% -> 98%`).

## Falsification Checks & Alternative Explanations

Rounding conventions cannot explain `47 / 107 = 59%`: under floor (`43%`), half-up (`44%`), half-even (`44%`), and ceiling (`44%`) rounding, every valid integer percentage lies 15 to 16 points below `59%`. Missing-data exclusion cannot explain the figure either: achieving `59%` with numerator `47` requires an integer denominator of `79` (`59.49%`) or `80` (`58.75%`), contradicting the explicit denominator `107` in the text and the verbatim `44%` in Morton et al. (2006). Europe PMC search confirms no published erratum or correction for `10.1371/journal.pmed.0040297`, and OpenAlex confirms `is_retracted = false`. Precheck screening also found zero spinbot tortured phrases and non-commercial public research funding (ESF, MRC HSRC, NHS R&D) consistent with the authors' competing-interests declaration.

## Limitations & Scope of Verdict

This audit confirms one deterministic percentage-margin impossibility (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) in Item 13(a) of `PMC2020496` and traces its origin to transcription during secondary summarization of Morton et al. (2006). All ten `<table-wrap>` elements in `PMC2020496_fullText.xml` are embedded as raster `.jpg` images (`pmed.0040297.t001.jpg` through `pmed.0040297.t010.jpg`) rather than structured JATS XML tables, so deterministic verification covers all prose and boxed-text statistics present in the canonical XML and does not extend to OCR of table images. The finding documents a localized reporting-text transcription error rather than any broader flaw in the STROBE checklist recommendations.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC XML and canonical OpenAlex metadata records.
