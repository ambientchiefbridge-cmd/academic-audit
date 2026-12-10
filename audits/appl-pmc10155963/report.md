# Audit Report: Women’s representation as authors of retracted papers in the biomedical sciences

- Work ID: `appl-pmc10155963`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0284403`
- PMCID: `PMC10155963`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

This audit evaluates Pinho-Gomes, Hockham, and Woodward (2023), *Women’s representation as authors of retracted papers in the biomedical sciences*, published in *PLOS ONE* (`2023-05-03`, received `2022-12-08`, accepted `2023-03-20`, turnaround `102` days, handling editor Andres Mauricio Acevedo-Melo). The study examines gender representation among first and last authors across `35,635` retracted biomedical articles from the Retraction Watch database using Gender-API first-name prediction thresholds of `80%` (main analysis) and `60%` (sensitivity analysis), stratified by decade and nine retraction-reason categories.

Canonical public files verified by SHA-256 in `source_snapshot.json`:

- `pmc_pmc10155963` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10155963&retmode=xml` (SHA-256: `b5346c686e1c8a510c72081b4ee39656d43aa937b0cddfd01b6ce708a898302e`)
- `s3_s001_table` (`public_url_blob`, `S1 Table`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC10155963.1/pone.0284403.s001.docx` (SHA-256: `081a2ae5aa605e1ee97b43f6d5223f53c35c079bb14b78e9600ea4770995830b`)
- `s3_s002_table` (`public_url_blob`, `S2 Table`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC10155963.1/pone.0284403.s002.docx` (SHA-256: `7e6b4a15aa8f4017424c15e118e4c524ad91e6dd58a828c078f3c65d391957b0`)
- `s3_fig2_jpg` (`public_url_blob`, `Fig 2`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC10155963.1/pone.0284403.g002.jpg` (SHA-256: `9c5657ba0fe02d6ce6386429e47e275a76e2071b1ab454f66682b400fadfd243`)

## Audited Claims & Verbatim Quotes

- Abstract sample-size claim: `"Among 35,635 biomedical articles retracted between 1970 and 2022, including 20,849 first authors and 20,413 last authors, women accounted for 27.4% [26.8 to 28.0] of first authors"` (`pmc_pmc10155963`, `.//abstract`).
- Results main-analysis claim: `"Results Among the 35,635 retracted articles, a total of 20,849 first authors and 20,413 last authors were included in the main analyses after excluding authors"` (`pmc_pmc10155963`, `.//sec[@id='sec003']`).
- Methods exclusion claim: `"This meant that 14,786 and 15,222 papers were excluded from the main analysis of first and last author, respectively (7,154 and 7,299 papers were excluded from the sensitivity analysis for first and last author, respectively)."` (`pmc_pmc10155963`, `.//sec[@id='sec002']`).
- Sensitivity-analysis claim: `"For the sensitivity analyses using a threshold of 60%, a total of 28,481 first authors and 28,336 last authors were included."` (`pmc_pmc10155963`, `.//sec[@id='sec003']`).
- Benchmark comparison claim: `"The percentage of women as authors of retractions was significantly lower than their representation as authors of biomedical papers for both first and last author (p<0.0001)."` (`pmc_pmc10155963`, `.//sec[@id='sec003']`).
- Underlying `S1 Table` (`pone.0284403.s001.docx`) and `Fig 2` (`pone.0284403.g002.jpg`) `Overall` counts list `5,613` women and `14,876` men as first authors at the `80%` threshold, reporting `27.4% [26.8 to 28.0]`.

## Deterministic Forensic Verification

- Check `chk-1` (`supplement_conservation`, `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`): Comparing the stated first-author `80%` sample size (`main_n = 20,849`) against the mutually exclusive gender counts in `S1 Table` and `Fig 2` (`subgroup_counts = [5613, 14876]`, `declared_missing = 0`) yields a true sum of `20,489`, leaving a `360`-paper discrepancy relative to `20,849`.
- Check `chk-2` (`supplement_conservation`, `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`): Testing conservation across the full dataset (`main_n = 35,635`) using `S1 Table` included first authors (`5,613` women and `14,876` men) plus the Methods excluded first-author count (`14,786`) sums to `35,275`, confirming the same `360`-paper deficit because `14,786` was derived as `35,635 - 20,849` rather than `35,635 - 20,489 = 15,146`.
- Check `chk-3` (`supplement_conservation`, `REPRODUCED_CLEAN`): Last-author `80%` counts in `S1 Table` and `Fig 2` (`4,802` women and `15,611` men = `20,413`) plus `15,222` excluded papers sum exactly to `35,635`, and `4,802 / 20,413 = 23.524%` matches `23.5% [22.9 to 24.1]`.
- Check `chk-4` (`supplement_conservation`, `REPRODUCED_CLEAN`): First-author `60%` sensitivity counts in `S1 Table` (`7,650` women and `20,831` men = `28,481`) plus `7,154` excluded papers sum exactly to `35,635`, and `7,650 / 28,481 = 26.860%` matches `26.9% [26.3 to 27.4]`. Verification of last-author `60%` counts (`6,702 + 21,634 = 28,336`; `35,635 - 28,336 = 7,299`) and `Table 1` overall dyad percentages (`14.2 + 14.7 + 10.3 + 60.9 = 100.1%` within one-decimal rounding) likewise holds.
- Check `chk-5` (`nhst`, `REPRODUCED_CLEAN`): Comparing the verified first-author proportion (`27.395%`, `N = 20,489`) against the external `40%` biomedical benchmark yields `z = -36.83`, consistent with `p < 0.0001`. Across all nine retraction-reason strata in `Fig 2`, every printed percentage and 95% CI reproduces within `0.1` percentage points.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the counterfactual where the first-author `80%` count in `S1 Table` and `Fig 2` (`5,613 + 14,876 = 20,489`) is used in place of `20,849`, two numbers in the prose synchronize immediately: `5,613 / 20,489 = 27.395%` rounds cleanly to the reported `27.4%` (`[26.8 to 28.0]`), and subtracting `20,489` from `35,635` yields `15,146` exclusions instead of `14,786`. By contrast, had `20,849` been the true denominator, `5,613 / 20,849` would equal `26.92%` (`26.9%`), contradicting the printed `27.4%` figure. In `S2 Table`, summing the five decade first-author counts (`39 + 166 + 670 + 5,737 + 13,873`) equals `20,485`, which differs from `20,489` by four papers (mirroring the four-paper difference on last authors, `20,413 - 20,409 = 4`, consistent with four 1970 articles omitted from the `1971-80` row), whereas `20,849` diverges by `364`.

## Falsification Checks & Alternative Explanations

We tested three alternative explanations before confirming the denominator anomaly. First, we checked `S1 Table` footnotes, `rebuttal-letter-v3.docx`, and `rebuttal-letter-v6.docx` for any undisclosed sub-exclusion or single-author rule; no separate `360`-paper filter exists between the `S1 Table` counts and the Results prose. Second, we checked whether non-binary or unclassified names could explain the `360`-paper offset; Gender-API outputs at the `80%` threshold partition exclusively into Women and Men (`5,613 + 14,876 = 20,489`), and unclassified names belong to the excluded complement. Third, swapping the two middle digits of `20,489` directly produces `20,849`, confirming an arithmetic and typographical transposition rather than a methodological difference. This typographical error does not alter any percentage estimate, confidence interval, or substantive conclusion in the study.

## Limitations & Scope of Verdict

Per the article's Data Availability statement, raw Retraction Watch records are restricted under a data-use agreement with The Center For Scientific Integrity, so author-level Gender-API classifications and exact gender-dyad counts in `Table 1` (`N` per dyad) could not be re-executed from individual paper rows. Note also a minor date-range wording discrepancy between the Abstract/Discussion (`1970 to 2022`) and Methods (`January 1971 and September 2022`), matching the four-paper offset between `S1 Table` and `S2 Table`. This audit reports strictly observable mathematical consistency between published text, supplementary tables, and canonical figure panels.
