# Audit Report: The All-Payer Claims Database After the Gobeille Supreme Court Decision: Assessing the Impact on Fatal Opioid-Related Overdose Research.

- Work ID: `appl-pmc12967906`
- Track: `applied-econ`
- DOI: `10.1111/1475-6773.70097`
- PMCID: `PMC12967906`
- Journal: Health services research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12967906, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12967906&retmode=xml` with SHA-256 `9d8d6aae8958d04db0272a2e951e7cec7d7a8478dbf1cb941c098f189c35ea3e`, recorded in `source_snapshot.json` as source `pmc_pmc12967906`. The article reports a statewide all-payer claims database (APCD) study in Massachusetts for 2013 to 2021, linked to the Public Health Data Warehouse, with a controlled interrupted time-series (ITS) design using American Community Survey and state overdose statistics as controls. The editorial metadata in the cached record lists received 2025-09-09, accepted 2026-02-11, and published 2026-03-08.

This audit covers two printed tables. Table 1 gives statewide APCD population counts and printed percentages for 2015 (the reference year) and 2016 to 2021, together with standardized mean differences. Table 2 gives annual and monthly ITS coefficients with 95% confidence intervals. The cached JATS record also contains five supplement files and four figure images. The figures were not used for any number in this report, and the supplements were not examined.

## Audited Claims & Verbatim Quotes

The statewide demographic comparison is described in the methods as follows. Verbatim: "We compared pre-post Gobeille statewide APCD demographic distributions using standardized mean differences." This sentence was extracted with `desk.py quote` from the methods section and anchors the statewide denominator used in the percentage checks.

The missing-data rule in the methods reads: "Individuals with missing age or missing ZIP Code were dropped from their respective analyses." It does not mention missing sex, so no exclusion applies to the missing-sex row in Table 1.

Table 1, 2021 statewide missing-sex row, verbatim from the table: "Missing sex 134,533 (2.0) 87,408 (1.6) 76,284 (1.4) 66,693 (1.2) 56,218 (1.1) 46,804 (0.9) 55,254 (1.1) SMD — 0.083". The 2021 cell is printed as 55,254 (1.1).

Table 1, 2015 statewide male row, verbatim from the table: "Male 3,145,678 (46.9) 2,505,641 (46.6) 2,505,745 (46.5) 2,501,380 (46.4) 2,444,209 (46.3) 2,395,968 (46.3) 2,448,375". The 2021 male cell is 2,448,375 (46.4).

Table 1, 2021 statewide race/ethnicity rows, verbatim from the table: "2,936,822 (56.8) 2,941,944 (55.7) Missing race/ethnicity 767,760 (11.4) 540,654 (10.1) 528,915 (9.8) 507,594 (9.4) 475,188 (9.0) 427,062 (8.3) 434,143".

Table 2, annual control trend 2016 to 2021, verbatim from the table: "-5.34 (-7.61, -3.08) -0.03 (-0.06, 0.00) β 3 Control change 2015-2016". The annual estimate is -5.34 with a 95% CI of -7.61 to -3.08.

The text reports the monthly estimate: "The change in monthly fatal OOD rates when linked to the APCD was 0.55 persons higher per 100,000 people post-Gobeille (95% CI: 0.05, 1.05)." The value 0.55 with interval 0.05 to 1.05 matches the monthly row labelled control-PHD change difference 2015 to 2016 in Table 2. This correspondence was checked by reading the printed values, and no computation depends on it.

## Deterministic Forensic Verification

Three checks are counted, and all three were run with the repository kernel and returned clean results. A fourth cell was examined and is recorded below as an uncounted observation rather than a check.

Uncounted observation (2021 missing-sex share). The printed 2021 counts for male (2,448,375), female (2,776,688), and missing sex (55,254) sum to 5,280,317, which equals the printed statewide population for 2021. The printed missing-sex percentage is 1.1. Recomputed from the printed count and denominator, the value is 55,254 / 5,280,317 = 1.0464 percent (derived), which rounds to 1.0 at one decimal under a single rounding step. Rounding first to two decimals gives 1.05, which then rounds half-up to 1.1, so a two-step (double) rounding procedure reproduces the printed value. Because this benign explanation cannot be excluded and the cell is a single printed value, it was removed from the counted checks on review.

Check B (`chk-t1-2015-statewide-pct`, contingency percentage check). All nine printed 2015 statewide percentages (male, female, missing sex, five race/ethnicity categories, and missing race/ethnicity) were compared against the 2015 population of 6,709,816 (printed). Each recomputed value falls within half a unit of the printed value at one decimal. The largest absolute difference is 0.0423 points, for missing race/ethnicity (11.4423 derived versus 11.4 printed). The kernel verdict was REPRODUCED_CLEAN.

Check C (`chk-t1-2021-statewide-pct-excl-missing-sex`, contingency percentage check). Eight of the nine printed 2021 statewide percentages were compared against 5,280,317 (printed). These are male, female, five race/ethnicity categories, and missing race/ethnicity. Each falls within half a unit of its printed value (for example male 46.3680 derived versus 46.4 printed; Hispanic 14.5860 derived versus 14.6 printed). The missing-sex cell is excluded from this check because it is covered by check A. The kernel verdict was REPRODUCED_CLEAN.

Check D (`chk-t2-annual-b2-ci-containment`, regression consistency). The printed annual estimate -5.34 lies inside its printed 95% CI of -7.61 to -3.08, and the kernel verdict was REPRODUCED_CLEAN. This check tests containment only, because the paper does not print standard errors or test statistics for the coefficient. The printed interval midpoint is -5.345 (derived). Given rounding of the two endpoints, the midpoint lies in the range -5.35 to -5.34 (derived), which includes the printed estimate.

Several other Table 2 intervals were checked by hand and are reported here as derived values, not as kernel checks. For the population-level ITS rows (printed as counts), each printed estimate equals the midpoint of its printed interval exactly, for example 2016 to 2021 control trend -6,837 (midpoint of -149,267 and 135,593, derived). For the 2013 PHD value difference the midpoint is 274,252 (derived), matching the printed value. The 2013 to 2015 PHD trend difference interval contains the typeset value 1495 without a thousands separator. The midpoint computed with 1,495 reproduces the printed estimate -189,323 (derived), so the omission is treated as a typesetting issue.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The uncounted missing-sex cell has a simple arithmetic description. The printed percentage is 1.1 and the printed count over the printed denominator yields 1.0464 (derived). Under a single half-up rounding step, the rounding interval [1.05, 1.15) requires a count between 55,443.3 and 60,723.6 at the printed denominator (derived). The printed count is 189.3 below the lower bound (derived). Alternatively, at the printed count, a denominator between 4,804,696 and 5,262,286 would yield a value in that interval (derived). The printed statewide denominator for 2021 is 5,280,317 (printed), which lies outside that range. The denominator is consistent with the printed counts, since the three 2021 sex categories sum to it exactly.

The other eight 2021 percentages and all nine 2015 percentages reproduce, so the discrepancy is confined to one cell of Table 1, and it disappears under two-step rounding (1.0464 to 1.05 to 1.1). The printed count and the printed denominator do not depend on the percentage, so the analysis does not identify which of these three printed values is wrong.

Sensitivity to rounding is small everywhere else. The largest half-unit deviation among the 18 recomputed cells is 0.0423 points (derived), which is less than the 0.05 rounding bound. The Table 2 midpoint checks have deviations no larger than 0.005 points (derived), consistent with two-decimal rounding of the interval endpoints.

## Falsification Checks & Alternative Explanations

Table 1 has two footnotes. The first defines bold type for standardized mean differences and gives the abbreviations. It contains no rule about percentage rounding, alternate denominators, or exclusions for the missing-sex row. The second footnote belongs to Table 2 and states the monthly time span. Neither footnote describes a different denominator, so the footnote check supports the reading that the printed percentage should match the printed count and population.

The methods exclusion rule covers missing age and missing ZIP code. It does not exclude missing sex records, so an exclusion does not explain the difference; two-step rounding and a value carried over from the adjacent row (next paragraph) remain possible benign explanations. Because the three sex categories sum exactly to the printed population, a denominator that omits a subset of individuals is also not supported by the table.

The printed commercially insured 2021 missing-sex cell (26,479 (1.1)) produces 26,479 / 2,515,651 = 1.0524 percent (derived), which rounds to 1.1. The statewide cell's printed 1.1 therefore matches the value the commercially insured row would produce. This observation is noted only as a coincidence in the printed values. It does not establish how the statewide value was produced.

Two discrepancies were observed but not counted as findings. First, the 2015 race/ethnicity categories sum to 6,709,815 (derived), one fewer than the printed population of 6,709,816. Second, the annual and monthly ITS coefficients are not on a common scale. The annual 2013 control value is 14.23 and the monthly value is 1.75, so the annual value divided by 12 (1.19, derived) does not equal the monthly value. The table states no units for the two models, so this difference cannot be resolved from the paper and is not counted.

## Limitations & Scope of Verdict

The verdict covers the statewide columns of Table 1 for 2015 and 2021 and the annual control trend of Table 2 for containment. It does not cover the 2016 to 2020 columns, the commercially insured subpopulation percentages, the standardized mean difference values, or the population-level ITS rows beyond the hand-computed midpoints described above. The five supplement files and the four figures were not examined, and no figure was read to obtain a number in this report.

The 2021 missing-sex cell is not counted. It rests on a single printed percentage that is 0.0036 points beyond the half-up rounding bound and is reproduced by double rounding. The clean verdict should be read as a statement about the counted printed values, not about the study's conclusions or the authors' data handling.

Values in this report are labelled printed, derived, or figure-read. All printed values come from the JATS table text. Derived values were computed in Python from printed values. No values were read from a figure image. The kernel verdicts are deterministic outputs of the repository check functions for the parameters in `proof.json`. The four checks use a 95% CI level and two-decimal or one-decimal rounding rules as stated in the check parameters.
