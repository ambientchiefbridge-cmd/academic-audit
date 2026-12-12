# Audit Report: Sales of antibiotics and hydroxychloroquine in India during the COVID-19 epidemic: An interrupted time series analysis.

- Work ID: `nutr-pmc8248656`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003682`
- PMCID: `PMC8248656`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8248656` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8248656&retmode=xml` (SHA-256: `9eb7713ed7df5bccfced8adc2c30970b6bede7529437d85197c99194e4186526`)

The target is a 2021 PLoS Medicine interrupted time series of monthly antibiotic and hydroxychloroquine (HCQ) sales volumes in India, covering January 2018 to December 2020 and reported in standard units. The canonical source is the PMC JATS XML pinned in `source_snapshot.json` by the SHA-256 above. The JATS file contains three tables and four figures. Table 1 gives cumulative sales for 2018, 2019 and 2020, split into non-child-appropriate formulations (non-CAF) and child-appropriate formulations (CAF), with AWaRe and ATC breakdowns. Tables 2 and 3 give segmented regression estimates with 95% confidence intervals and P values for total antibiotics, azithromycin and HCQ. The supplementary files were not used. Every number in this report is either printed in the paper (Table 1 counts and percentages, Table 2 and Table 3 estimates, intervals and P values, and the text values quoted below) or derived by the auditor from those printed values. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Claim A (Table 1, printed). The non-CAF and CAF rows read "Non-CAFs * 13,068 72.6 13,169 72.5 12,512 76.8 CAFs * 4,934 27.4 4,998 27.5 3,779 23.2", with all-antibiotic totals of "18,002", "18,167" and "16,290". The table footnote states "Percentages are calculated relative to all antibacterial drugs."

Claim B (Table 1, printed). The AWaRe rows for non-CAF formulations are checked for 2018 and 2020. The 2020 values are Access 5,621 (44.9), Watch 4,569 (36.5), Reserve 115 (0.9), Discouraged 2,142 (17.1) and Not included in AWaRe 65 (0.5). The footnote states "Percentages are calculated relative to non-CAFs of antibacterial drugs."

Claim C (Tables 2 and 3, printed). The text reports the 2020 azithromycin trend change as "-20.8 million doses [95% CI: -26.93 to -14.73]" with P below 0.001, and the cumulative excess non-CAF antibiotic doses as "216.4 million (95% CI: 68.0 to 364.8 million; P = 0.008)". Tables 2 and 3 print the matching intervals without standard errors or residual degrees of freedom.

## Deterministic Forensic Verification

Three `contingency` checks were run on printed Table 1.

Check 1 (non-CAF and CAF shares by year). The 2 by 3 table holds the printed non-CAF and CAF counts for each year. Each printed share was compared with the share of the printed all-antibiotic total for that year. The recomputed non-CAF shares are 72.5919 percent for 2018, 72.4886 for 2019 and 76.8079 for 2020 (all derived), against printed values 72.6, 72.5 and 76.8. The recomputed CAF shares are 27.4081, 27.5114 and 23.1983 (derived), against printed 27.4, 27.5 and 23.2. All six match at one decimal. Result: REPRODUCED_CLEAN.

Check 2 (2018 AWaRe row, non-CAF). The printed counts 5,479, 4,821, 87, 2,578 and 103 sum to 13,068 (derived), which equals the printed 2018 non-CAF total with zero difference. Recomputed shares against 13,068 are 41.9268, 36.8916, 0.6657, 19.7276 and 0.7882 percent (derived), against printed 41.9, 36.9, 0.7, 19.7 and 0.8. Result: REPRODUCED_CLEAN.

Check 3 (2020 AWaRe row, non-CAF). The printed counts 5,621, 4,569, 115, 2,142 and 65 sum to 12,512 (derived), which equals the printed 2020 non-CAF total. Recomputed shares against 12,512 are 44.9249, 36.5169, 0.9191, 17.1196 and 0.5195 percent (derived), against printed 44.9, 36.5, 0.9, 17.1 and 0.5. Result: REPRODUCED_CLEAN.

Column-sum difference (observed, not counted). For 2018 and 2019 the non-CAF and CAF counts sum exactly to the printed totals (18,002 and 18,167). For 2020 they sum to 16,291 (derived), against a printed 16,290. Each printed count is an integer, so each can differ from its unrounded value by at most 0.5. The difference of two rounded parts minus a rounded total is therefore bounded by 1.5 (derived), and a difference of 1 lies inside that bound. One unrounded set consistent with all three printed values is non-CAF 12,511.6, CAF 3,778.6 and total 16,290.2, each of which rounds to the printed value (derived). The difference is not recorded as a defect.

Regression tables (not run as checks). Tables 2 and 3 print point estimates, intervals and P values but no standard errors or residual degrees of freedom. The regression consistency kernel cannot test those P values without a degrees-of-freedom value, and with only an interval it tests containment alone, which the printed intervals satisfy. Midpoints of the printed intervals are reported under Falsification Checks.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the path used by each check: printed counts, then the printed denominator, then the recomputed share, then the comparison with the printed one-decimal value. For the three share checks, the sensitivity is the rounding of the printed integer counts. Allowing each count to be off by up to 0.5 moves the 2018 non-CAF share within 72.5871 to 72.5967 percent, the 2019 share within 72.4838 to 72.4933 percent and the 2020 share within 76.8024 to 76.8133 percent (all derived). Each interval rounds to the printed value. Including rounding of the denominator, the largest shift for any AWaRe share is 0.0058 percentage points, for the 2020 Access count of 5,621 (derived). A printed share would conflict with the printed counts only if the exact share fell outside its rounding interval, and none of the 16 shares checked here (six in Check 1 and ten in Checks 2 and 3) does.

For the 2020 column difference, the counterfactual is the unrounded set given above. It shows that a one-unit gap is compatible with integer rounding of all three printed values. No counterfactual value is asserted for Tables 2 and 3.

## Falsification Checks & Alternative Explanations

Each check cites the printed footnote that defines its denominator. Check 1 uses "Percentages are calculated relative to all antibacterial drugs", and Checks 2 and 3 use "Percentages are calculated relative to non-CAFs of antibacterial drugs". The alternative tested is that the printed percentages were computed on a different denominator. The kernel found no mismatch for the printed denominators, so this alternative is not supported by the printed values.

Several observations from the regression tables were recorded and not counted. These are computed from printed intervals under a symmetric normal approximation, so they are not verdicts. First, the all-antibiotic trend change after lockdown is 54.1 with interval 17.0 to 91.2 and P = 0.008. The implied two-sided P from that interval is 0.0043 (derived), and 0.0053 to 0.0064 at 20 to 40 degrees of freedom (derived). Second, the HCQ trend change after March 2020 is -0.6 with interval -1.01 to -0.14 and P = 0.010. The implied two-sided P is 0.0069 (derived). Third, the cumulative excess antibiotic doses of 38.0 million with interval 26.4 to 49.2 have an interval midpoint of 37.8 (derived). The models include autocorrelation and seasonal adjustments, and their degrees of freedom and standard errors are not printed, so these differences were not evaluated further. In each of these rows the printed P value and the implied P value fall on the same side of 0.05.

Across the 15 interval rows of Tables 2 and 3, the midpoint of each printed interval lies within 0.05 of the printed point estimate (derived). For example, the azithromycin trend change after the peak has a midpoint of -20.83 (derived) from the two-decimal text endpoints, against a printed -20.8.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN applies to three contingency checks on printed Table 1: the non-CAF and CAF shares for 2018 to 2020, and the AWaRe category rows for 2018 and 2020. It does not cover the P values, degrees of freedom or model specification in Tables 2 and 3, the sensitivity analyses, Figures 1 to 4 (no figure value was read), or the supplementary files. The one-unit 2020 column difference is within the rounding bound and was not counted. The observations on P values are not verdicts, because the variance model and degrees of freedom are not printed. All rounding bounds assume integer counts with an error of at most 0.5 and percentages printed to one decimal. The verdict is limited to what the printed numbers permit and does not evaluate study design, confounding or the interpretation of the interrupted time series.
