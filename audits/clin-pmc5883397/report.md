# Audit Report: clin-pmc5883397

## Target Work & Canonical Source Anchors

This audit evaluates "Real-world evidence: How pragmatic are randomized controlled trials labeled as pragmatic?" by Rafael Dal-Ré (ORCID 0000-0002-0980-2486; Hospital Universitario Fundación Jiménez Díaz, ROR 049nvyb15, and Universidad Autónoma de Madrid, ROR 01cby8j38), Perrine Janiaud (ORCID 0000-0001-7684-8014; Stanford University, ROR 00f54p054), and John P. A. Ioannidis (ORCID 0000-0003-3118-6859; Stanford University, ROR 00f54p054), published in BMC Medicine (ISSN 1741-7015) on 2018-04-03 (DOI 10.1186/s12916-018-1038-2, PMCID PMC5883397, PMID 29615035, OpenAlex W2804017805). Manuscript submission to acceptance spanned 105 days (received 2017-11-30, accepted 2018-03-15), and no handling editor name appears in the JATS `<front>` element (`editors: []`).

All claims anchor to the pinned Europe PMC full-text JATS XML (`source_id`: `pmc_pmc5883397`), retrieved at `2026-12-10T06:59:22Z` (`2026-12-10 00:59:22` CST) and pinned at SHA-256 `bab14a9f5499419937cea6fa63647433270200a40c027015d7f0d54efc8a0972`. Catalog priority scoring (`priority_score: 26.66`) recorded nine author-linked catalog entries (`cluster:author(9)`) and zero prior confirmed findings (`confirmed_links: []`). OpenAlex funder records match the disclosed Laura and John Arnold Foundation grant and Sue and Bob O'Donnell unrestricted gift, with no undisclosed financial conflict detected.

![Forensic verification diagram for clin-pmc5883397](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three contiguous numerical claims in Discussion subsection "Illustration of the prevalence of pragmatic medicine randomized clinical trials" (`//body/sec[2]/sec[2]/p[1]`) were verified against canonical JATS XML text:

1. Medicine RCT share discrepancy (`c1_medicines_pct_impossibility`, `//body/sec[2]/sec[2]/p[1]`): "We found 615 RCTs, from 1977 to 2017, self-labeled as pragmatic in their titles. They have recently increased geometrically with 58% (354/615) of articles published in the last 3 years and a half (2014-2017). Only 89 (16%) of the 615 trials were on medicines."
2. Recent growth sibling control (`c2_recent_growth_control`, `//body/sec[2]/sec[2]/p[1]`): "They have recently increased geometrically with 58% (354/615) of articles published in the last 3 years and a half (2014-2017)."
3. Non-pragmatic medicines control (`c3_nonpragmatic_medicine_control`, `//body/sec[2]/sec[2]/p[1]`): "Overall, 32 of the 89 RCTs (36%) were pre-licensing, single-center, or placebo-controlled: in these circumstances, they cannot be appropriately termed ‘pragmatic’."

## Deterministic Forensic Verification

Deterministic evaluation using `verify_contingency` confirms one integer-percentage arithmetic impossibility (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, overall verdict `FINDING_CONFIRMED`) alongside two exact sibling controls:

1. Medicines proportion impossibility (`c1_medicines_pct_impossibility`): Entering the contingency partition `[[89, 526]]` with stated row denominator `615` and reported percentage `16` (`decimals = 0`) produces exact proportion `89 / 615 = 0.14471545` (`14.47%`). Under standard half-to-even or half-up integer rounding this equals `14%`, and even truncation (`14%`) or ceiling (`15%`) cannot produce `16%`. The published `16%` exceeds the exact ratio by `+1.53` percentage points (`anomaly kind: percentage_mismatch`).
2. Recent publication growth (`c2_recent_growth_control`): In the immediately preceding sentence of the same paragraph, `354 / 615 = 0.575610` (`57.56%`) rounds cleanly to the printed `58%` (`0` anomalies, `REPRODUCED_CLEAN`), confirming that `615` is used consistently as the denominator for the PubMed sample.
3. Non-pragmatic medicine trials (`c3_nonpragmatic_medicine_control`): In the closing sentence of the same paragraph, `32 / 89 = 0.359551` (`35.96%`) rounds cleanly to the printed `36%` (`0` anomalies, `REPRODUCED_CLEAN`), and the four enumerated explanatory features sum to `5 + 16 + 4 + 14 = 39 >= 32`, consistent with trials meeting multiple exclusion criteria simultaneously.

## Counterfactual Mechanism & Sensitivity Analysis

Solving the integer bounds around `16%` (`[15.5%, 16.5%)`) yields two exact quantitative counterfactuals:

1. Fixed stated denominator (`N = 615`): Producing a rounded value of `16%` requires an integer numerator `k` between `96` (`96 / 615 = 15.61%`) and `101` (`101 / 615 = 16.42%`). Notably, `k = 98` (`98 / 615 = 15.935%`, rounding to `16%`) differs from the printed `89` by a single adjacent-digit transposition.
2. Fixed stated numerator (`k = 89`): Producing a rounded value of `16%` requires an integer denominator `N` in `[540, 574]` (`89 / 574 = 15.51%`, `89 / 556 = 16.01%`, `89 / 540 = 16.48%`), which omits `41 to 75` trials from the explicitly stated `615` trial total.

## Falsification Checks & Alternative Explanations

Before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY`, four alternative explanations were evaluated against the full XML and external bibliographic records:

1. Trial deduplication denominator (`check_any_integer_denominator`): Although the paragraph notes deduplicating multiple articles describing the same RCT into a single trial, the very next sentence explicitly defines the deduplicated total as `615` ("we have counted only one trial. We found 615 RCTs") and uses `615` in the immediately adjacent ratio (`354/615`) as well as in the Abstract ("retrieved 615 RCTs ... We focused on 89 of these trials"). No smaller deduplicated denominator in `[540, 574]` appears anywhere in the manuscript.
2. Table footnotes and supplements: The paper contains one table (`Table 1`, which reproduces the 9-domain PRECIS-2 scoring instrument from cited Reference 12) and zero supplementary files (`SD = 0`). No footnote qualifies the `615` or `89` counts.
3. Secondary citation figures: Background growth statistics (`27%`, `59%`, `70%` in `[SEC 1]`) belong to cited Reference 11 rather than the authors' own PubMed search.
4. Post-publication corrections: Crossref relation metadata (`update-to`, `updated-by`) and PubMed links for `PMID 29615035` list zero errata, corrigenda, or published corrections.

## Limitations & Scope of Verdict

This audit establishes an internal arithmetic discrepancy between `89 / 615` (`14.47%`) and the printed `16%` using the canonical JATS XML text alone. Because the `Availability of data and materials` statement requires contacting the corresponding author for the underlying PubMed screening spreadsheet and trial list, external inspection cannot determine whether the published text transposed the numerator (`98` printed as `89`), transposed or miscalculated the percentage (`14%` printed as `16%`), or divided `89` by an unprinted subgroup count in `[540, 574]`. This audit does not evaluate the authors' qualitative PRECIS-2 framework recommendations or external literature outside the verified manuscript counts.

## License & AI-Assistance Disclosure

Data, structured checks, and SVG diagram are dedicated under CC0-1.0, and executable verification components are licensed under Apache-2.0. This audit was authored and verified using model `antigravity-hourly` against locally cached Europe PMC XML (`PMC5883397`), `tools/forensics/stat_consistency.py`, OpenAlex and Crossref metadata, and repository Gate A, Gate B, and Gate C validators.
