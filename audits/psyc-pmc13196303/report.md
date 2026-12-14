# Audit Report: Identifying dominant factors that impact hazardous alcohol use among sexual and gender minority groups.

- Work ID: `psyc-pmc13196303`
- Track: `psych-behavior`
- DOI: `10.1016/j.abrep.2026.100708`
- PMCID: `PMC13196303`
- Journal: Addictive Behaviors Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13196303` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13196303&retmode=xml` (SHA-256: `e556bc691dd76a54c9c4637642401e02a3847bb6d0949bed668330cb5f7eb9b7`)

The paper is a 2026 analysis of survey data from sexual and gender minority (SGM) adults, using dominance analysis to rank predictors of past-year heavy drinking days (Table 2) and alcohol use disorder (Table 3). Table 1 gives sample demographics with N = 1524. The Methods section states that the analysis included 1,524 participants. Tables 2 and 3 are both labelled N = 1389. The cached full text contains no figures, so every number in this report comes from a printed table or from the running text.

Values in this report are labelled as printed (copied from the paper), derived (computed here from printed values), or bounded (rounding intervals computed here). No value was read from an image.

## Audited Claims & Verbatim Quotes

The Methods section states the analytic sample size: "The current analysis included 1,524 SGM participants." Table 1 is headed "Sample demographics (N = 1524)" and prints categorical counts with percentages, for example "Sexual identity Monosexual Plurisexual Queer/other 42.0 (640) 48.4 (738) 09.6 (146)".

The Results also define the dominance statistic: "the standardized dominance statistic, which compares the strength of each variable relative to the others (with the sum of all scores equal to 1)". This is the rule applied to the Table 2 and Table 3 shares in the discrepancy list below.

The audited claims are therefore: (a) each Table 1 categorical breakdown sums to the stated N; (b) the printed percentages follow from the printed counts at that N.

## Deterministic Forensic Verification

Four mutually exclusive Table 1 breakdowns were checked with the denominator-conservation mode, using N = 1524 and zero declared exclusions:

- Sexual identity (printed counts 640, 738, 146): sum 1524 (printed); conserved.
- Race/ethnicity (927, 189, 254, 154): sum 1524 (derived); conserved.
- Drinking status (1145, 260, 119): sum 1524 (derived); conserved.
- Alcohol use disorder (171, 1353): sum 1524 (derived); conserved.

Each row returned REPRODUCED_CLEAN with a minimum unexplained gap of 0. These four are the substantive checks counted toward the verdict.

Discrepancies that were observed but not counted:

1. Gender identity row. Printed counts 580, 587 and 335 sum to 1502 (derived), 22 short of 1524. The printed 23.3 percent corresponds to 355 of 1524 (derived, 23.29), not 335 (derived, 21.98). The count-percent contradiction in one cell is recorded as a possible single-cell typo. The printed 38.6 percent for the 587 cell is 0.08 from the unrounded 38.52 (derived), inside the 0.2-point tolerance.
2. Employment row. Printed counts 962 and 516 sum to 1478 (derived). The printed 65.1 and 34.9 percent reproduce at denominator 1478 (derived, 65.09 and 34.91), not at 1524 (derived, 63.12 and 33.86). The mismatch disappears under a different denominator, and the paper does not disclose a missing-data count.
3. Relationship status and education rows. Counts sum to 1523 (derived), one short of N = 1524. Percentages reproduce at 1524 within rounding.
4. Dominance shares, Table 2. The ten printed standardized dominance statistics sum to 0.9877 (derived; bounded 0.9872 to 0.9882 by rounding at 4 decimals). The Results text says the sum is 1. The gap of about 0.012 exceeds rounding. No registered check type tests shares that should sum to 1, and the printed values do not identify which cell carries the gap, so the item is reported here and not counted. The Table 3 shares sum to 0.9999 (derived; bounded 0.9995 to 1.0003), which is within rounding.
5. Analytic N. Tables 2 and 3 report N = 1389 (printed), while Table 1 and the Methods report 1,524. The 135-case difference (derived) is not explained in the cached text.
6. Significance stars against derived p-values. Table 2 prints *** for depression symptoms (IRR 2.31, 95% CI 1.25 to 4.29). A Wald-type p derived from the printed log-scale interval is 0.0078 (bounded 0.0074 to 0.0082), which corresponds to two stars. Table 2 prints *** for community connectedness (IRR 0.78, CI 0.62 to 0.98); the derived p is 0.0334 (bounded 0.0246 to 0.0439), which corresponds to one star. Both remain below 0.05, so the significance decision is unchanged and the items are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the counting logic. If the four Table 1 breakdowns were exhaustive at N = 1524, the subgroup counts sum to 1524 with no gap, which is what was observed. A single corrected cell (355 in place of 335 in the gender row) would move that row to a sum of 1522 (derived), which still leaves a gap of 2 and is therefore not used as a counted check.

Rounding sensitivity: each printed percentage in the four checked breakdowns is compatible with the printed count over 1524 under half-unit rounding. For example, 640 over 1524 is 41.995 percent (derived), which lies inside the rounding interval of the printed 42.0. The tightest margin among the checked rows is 260 over 1524, 17.060 percent (derived), which sits 0.010 above the lower edge of the rounding interval for the printed 17.1. No value in this sensitivity analysis changes the verdict.

What would have reproduced the employment row is a denominator of 1478 (derived), not 1524. This does not affect the four counted checks.

## Falsification Checks & Alternative Explanations

Alternative explanation for the four counted checks: the same counts could sum to N by coincidence with a different partition. The categories are named as mutually exclusive in the table, and each set of printed percentages matches its counts at 1524 within rounding, so the coincidence explanation is not supported by the printed values.

Alternative explanation for the gender row: a missing-data category of 22 people, with percentages printed on the 1524 denominator. The first two cells fit that reading (580 over 1524 is 38.06 percent, derived, and 587 over 1524 is 38.52 percent, derived, against printed 38.1 and 38.6). The third cell does not: 335 over 1524 is 21.98 percent (derived) against printed 23.3, so the missing-category reading leaves that cell unexplained. The single-cell typo explanation (355 in place of 335) accounts for the printed 23.3 percent but still leaves a 2-count gap (1522 of 1524, derived).

Alternative explanation for the Table 2 share sum: rounding at 4 decimals cannot account for a 0.012 gap. A different dominance-statistic normalization in the software is possible, but the paper defines the statistic as summing to 1, and the printed Table 3 shares do sum to 1.

Alternative explanation for N = 1389: an analysis restricted to participants with complete outcome or covariate data. The paper does not state this, so it is recorded as a discrepancy.

## Limitations & Scope of Verdict

The verdict covers four count reconciliations in Table 1. It does not test the dominance analysis, the regression models, the Tables 2 and 3 CIs against the authors' software output, or any analysis code, because no analysis data or code were used. Derived p-values assume a Wald-type interval on the log scale and are presented as derived, not printed. The paper's supplementary material was not examined, and the authors' reported N = 1389 is not reconciled. The verdict does not assert that any printed value is wrong. The listed discrepancies are reported for the reader to weigh.
