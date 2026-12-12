# Audit Report: Workflow standardization of a novel team care model to improve chronic care: a quasi-experimental study.

- Work ID: `appl-pmc5395876`
- Track: `applied-econ`
- DOI: `10.1186/s12913-017-2240-1`
- PMCID: `PMC5395876`
- Journal: BMC health services research

## Target Work & Canonical Source Anchors

The target is a quasi-experimental study of a standardized team care workflow (the Champion standard work) at one intervention clinic compared with one usual care clinic, published in BMC Health Services Research in 2017. The only canonical source used is the PMC JATS XML record listed in the bundle snapshot (`pmc_pmc5395876`, SHA-256 `7bb9b2e0a047bc0c242988e81a961b7114044346be8a4d68277e33492dc1f3b4`). Precheck reported five tables, two figures, four supplement files, and no registered trial number. The supplement files were not opened, and no figure values were read.

The printed analysis population is 3,156 intervention-clinic patients and 8,034 usual-care patients (Table 1). The printed physician groups are 38 and 37 providers (Table 4), which sum to the 75 physicians stated in Table 1. The cached editorial metadata gives a received date of 2015-08-18, an accepted date of 2017-04-10, and a published date of 2017-04-19.

## Audited Claims & Verbatim Quotes

The audit tested whether the printed counts in Table 1 sum to their stated totals, whether the printed percentages follow from those counts, and whether the printed chi-square decision is consistent with the counts. The verbatim locators were generated with `desk.py quote`. Three locators are used by the checks:

- Table 1 sex row: "Female, # (%) 1,403 44.46 4,002 49.81 <0.001".
- Table 1 diagnosis partition: "Hypertension Only, # (%) 1,257 39.83 4,413 54.93 <0.001".
- Table 1 race rows: "Race/Ethnicity, # (%) White 685 21.70 3,802 47.32 <0.001".

The methods statement used as the falsification anchor is "Chi-square or t-tests were used as appropriate." The text also contains the percentages "21.0% (2,488/11,873) vs. 42.9% (7,320/17,049)" and "34 physicians (response rate = 91.7%)". The first of these is reproduced below. The second is reported as a discrepancy and is not counted in the verdict.

## Deterministic Forensic Verification

Three contingency checks were run, and all three use only printed numbers.

- chk-1 (sex, 2 x 2): row totals 3,156 and 8,034 match the printed clinic sizes. The printed percentages 44.46 and 49.81 reproduce at two decimals (exact values 44.4550 and 49.8133). The uncorrected chi-square is 26.05 with one degree of freedom, p = 3.3 x 10^-7. The Yates-corrected value is 25.84, p = 3.7 x 10^-7. Both are consistent with the printed p < 0.001.
- chk-2 (problem-list diagnoses, 6 x 2): the six diagnosis partitions sum to 3,156 for the intervention clinic and 8,034 for usual care, which match the stated column totals. The derived hypertension totals (1,257 + 894 + 181 + 156 = 2,488, and 4,413 + 1,870 + 680 + 357 = 7,320) and the diabetes totals (609 + 894 + 59 + 156 = 1,718, and 573 + 1,870 + 141 + 357 = 2,941) match the counts quoted in the text. The text percentages 21.0% (2,488 of 11,873) and 42.9% (7,320 of 17,049) reproduce at one decimal, with exact values 20.9551 and 42.9351. The text percentages 14.5% (1,718 of 11,873) and 17.3% (2,941 of 17,049) reproduce with exact values 14.4698 and 17.2503.
- chk-3 (race, 5 x 2): the race rows sum to 3,156 and 8,034. The printed Asian percentages 37.26 and 31.20 reproduce (exact values 37.2624 and 31.2049).

Two further discrepancies were seen and are not counted. First, the text gives 91.7% for usual-care baseline survey response (34 of 37 providers), while Table 4 prints 91.9% for the same ratio. The exact value is 91.8919. Second, the Table 1 age row labelled "mean (SD)" reports 0.22 and 0.15 as its second values. Those magnitudes are small enough to be standard errors rather than standard deviations, but the table label does not say so, and this was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed percentage is treated as the rounding of a ratio of printed integer counts. The counterfactual question is which integer count falls inside the rounding band for each printed value. All band edges below were computed in Python from the printed numbers, with no figure values used.

- Text value 17.3% for 2,941 of 17,049 (usual-care diabetes contrast, denominator from text): the exact value is 17.2503, inside the band [17.25, 17.35) by 0.0003 percentage points. A count of 2,940 gives 17.2444 (rounds to 17.2), and 2,942 gives 17.2561 (rounds to 17.3). The printed 17.3 therefore depends on the count being 2,941 under this denominator. The denominator 17,049 appears only in the text, not in any table.
- Table 1 value 27.2% for 860 of 3,156: the exact value is 27.2497, which is 0.0003 below the band edge 27.25. A count of 861 gives 27.2814 (rounds to 27.3).
- Text value 91.7% for 34 of 37: the exact ratio is 91.8919. No integer numerator over 37 rounds to 91.7. Over 36, 33 gives 91.6667, and over 24, 22 gives 91.6667. The printed 91.7 is therefore consistent with a different denominator, such as 33 of 36 or 22 of 24, but not with 34 of 37.
- Sex percentage 44.46 for 1,403 of 3,156: the exact value is 44.4550 at four decimals, at the lower edge of the band.

The printed values are the inputs. The derived values are the exact ratios and band edges. No value was read from a figure.

## Falsification Checks & Alternative Explanations

The contingency checks for the REPRODUCED_CLEAN verdict use the methods anchor "Chi-square or t-tests were used as appropriate." Each check was run with the printed counts only. The chi-square test used for the sex contrast is not named in the paper, so both uncorrected and Yates-corrected p-values are reported above and both agree with the printed inequality.

The alternative explanations for the two discrepancies are rounding, a different denominator, and a typographical error. Rounding does not explain the 91.7% text value, because no integer over 37 rounds to it. A different denominator would explain it, but the paper does not say which denominator is used. The Table 1 age label is an inference from magnitude and cannot be checked against patient-level data.

A GRIM-style feasibility test was considered for the Table 4 survey means. At N = 34, several 12-month values (3.46, 3.43, 3.20, 2.34) are not reachable by a mean of integer responses on a 1 to 4 scale, and at N = 24, several usual-care 12-month values are not reachable either. This test was not counted. The paper does not report item-level response counts, and item nonresponse would change N for each item. Baseline values at N = 34 and N = 36 are reachable. The GRIM result is therefore reported as unresolved rather than as a defect.

## Limitations & Scope of Verdict

The verdict covers three contingency checks on the printed counts of Table 1 in PMC5395876. No patient-level data were available, so the piecewise growth-curve estimates in Tables 2 and 3, the propensity-score weighting, and the ordered-logit survey models were not recomputed. The four supplement files were not opened, so any analysis they contain is outside scope. No figures were used.

The verdict is REPRODUCED_CLEAN for the checks run. It does not cover the 91.7% text discrepancy, the Table 1 age label, or the unresolved survey feasibility question, each of which is described above as seen but not counted. Whether the text discrepancy should count against the verdict is left to the reviewer, because it is a single printed percentage that differs from the table by 0.2 percentage points.

