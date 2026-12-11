# Audit Report: Barriers and Needs for Postpartum Contraception.

- Work ID: `appl-pmc13190350`
- Track: `applied-econ`
- DOI: `10.1007/s10995-026-04265-0`
- PMCID: `PMC13190350`
- Journal: Maternal and child health journal

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML recorded in the source snapshot above (SHA-256 `0dfd2c1c8de47f3df18bc79c21518c9f53986542866941e75a4fca160ae9c0b7`). The JATS header lists receipt on 2025-03-03, acceptance on 2026-04-19, and electronic publication on 2026-05-04. The paper analyses the 2019-2021 Pregnancy Risk Assessment Monitoring System (PRAMS) survey of individuals with a recent live birth in 40 states, New York City, and the District of Columbia. The study sample is 115,917 respondents: 26,492 not using contraception in the postpartum period and 89,425 using it (both group counts are printed in the Table 1 header). Table 2 reports odds ratios for not taking family planning actions in two periods, 2019 (N = 27,251) and 2020-2021 (N = 88,664). The paper contains two tables and two figures. No value in this audit was read from a figure image. The supplementary file listed in the JATS (one supplement) is not in the cached source and was not used. Printed values come from the JATS table markup and abstract text; derived values were computed by this audit from those printed values.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited.

First, the abstract states: "Among the 115,917 sample respondents, 22.9% reported not using contraception in the postpartum period." The two group counts from Table 1 sum to the abstract total, and the 22.9 percent figure was checked against them.

Second, Table 2 reports odds ratios with 95% confidence intervals and significance stars for 2019 and 2020-2021. The table note states: "Weighted odds ratios presented with robust 95% confidence intervals * p < 0.05, ** p < 0.01, *** p < 0.001." Seven starred odds ratios were selected across the age, race/ethnicity, and insurance rows, and each was checked for log-scale midpoint agreement with the printed ratio and for consistency between its star and its confidence interval.

Third, Table 1 gives unweighted counts and weighted proportions by postpartum contraceptive use. Its note states: "Unweighted sample sizes and weighted proportions are presented." The Table 1 proportions and counts were examined for internal arithmetic, and the discrepancies listed below were recorded.

## Deterministic Forensic Verification

Eight registered checks were run. All eight reproduce at the printed precision and carry the verdict REPRODUCED_CLEAN.

- Percentage, abstract (contingency check; derived from printed counts): 26,492 / 115,917 = 22.854 percent (derived), which rounds to the printed 22.9 percent. The two Table 1 counts sum to 115,917 (derived), equal to the abstract total. Because the text does not say whether 22.9 percent is weighted, the match is to the unweighted ratio only.
- Odds ratios with stars, Table 2 (log-ratio checks; derived log-scale CI midpoint, derived Wald p from the printed CI):
  - Age 40+, 2019: OR 2.05***, CI 1.41 to 2.98; midpoint 2.0498 (derived); implied p 0.00017 (derived), consistent with ***.
  - Age 35-39, 2019: OR 1.65**, CI 1.21 to 2.25; midpoint 1.6500 (derived); implied p 0.00155 (derived), consistent with **.
  - Black non-Hispanic, 2019: OR 1.29***, CI 1.11 to 1.49; midpoint 1.2860 (derived); implied p 0.00070 (derived), consistent with ***.
  - Hispanic or Latino, 2019: OR 0.80**, CI 0.69 to 0.94; midpoint 0.8054 (derived); implied p 0.0047 (derived), consistent with **.
  - American Indian or Alaska Native, 2020-2021: OR 1.37**, CI 1.13 to 1.66; midpoint 1.3696 (derived); implied p 0.0013 (derived), consistent with **.
  - Uninsured, 2019: OR 1.31**, CI 1.08 to 1.58; midpoint 1.3063 (derived); implied p 0.0054 (derived), consistent with **.
  - Uninsured, 2020-2021: OR 1.15*, CI 1.02 to 1.29; midpoint 1.1471 (derived); implied p 0.0197 (derived), consistent with *.

Every midpoint range derived from plus or minus 0.005 on each printed CI limit overlaps the rounding interval of the printed ratio.

Discrepancies seen and not counted as defects:

- Table 2, 2019 column: the Age 20-24 and Age 25-29 rows both print OR 1.17 with CI 0.87 to 1.56, and the Age 30-34 row prints OR 1.17 with CI 0.87 to 1.58. Identical odds ratio and interval pairs can arise by chance, so this is recorded for reviewer attention.
- Table 1, missing categories: the methods state that missing categories were created for every demographic variable, but Table 1 prints no missing rows. Derived weighted sums are 60.51 percent for the income rows among non-users and 62.05 percent among users, and 99.17 and 99.26 percent for education. Derived unprinted unweighted residuals are 9,661 (non-users) and 31,755 (users) for income. The gaps are consistent with the unprinted missing categories and were not counted.
- Table 2 sample sizes: 27,251 plus 88,664 equals 115,915 (derived), two fewer than the 115,917 in the abstract. The Table 2 analytic samples may differ from the Table 1 population, so this was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage check is a direct ratio of two printed counts. The printed 22.9 percent would be reproduced by any unweighted count pair giving 22.85 to 22.95 percent. The counts used here give 22.854 percent (derived), inside that interval, with the lower margin of about 0.004 percentage points. A weighted proportion would not be recoverable from the printed counts because the survey weights are not printed.

For each odds ratio, the printed ratio is the geometric midpoint of its CI on the log scale, so the check tests symmetry on that scale. Rounding the printed CI limits by plus or minus 0.005 moves the midpoint by at most about 0.005 (derived for each row). Across all combinations of plus or minus 0.005 on the printed ratio and on both CI limits, five of the seven rows keep their printed star class (derived). For Black non-Hispanic 2019 (***) and American Indian or Alaska Native 2020-2021 (**), the bounds allow the adjacent class at their edges (derived implied p-ranges 0.0004 to 0.0012 and 0.0009 to 0.0019), while the printed class holds at the centred values (derived p 0.0007 and 0.0013). The Hispanic 2019 midpoint, 0.8054 (derived), lies just above the printed 0.80, and the midpoint range 0.8003 to 0.8104 (derived) overlaps the rounding interval [0.795, 0.805). The printed value is therefore reachable only near the lower edge of the bounds, which the check accepts.

The diagram summarizes the chain from printed values through the checks to the verdict. The two discrepancy families (identical 2019 rows, unprinted missing categories) are not counted and do not change any check result.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check cites its required methods quote. The seven odds-ratio checks cite "Weighted odds ratios presented with robust 95% confidence intervals." The percentage check cites "Unweighted sample sizes and weighted proportions are presented."

Alternative explanations considered:

- Weighting. The printed odds ratios are described as weighted, and the derived midpoints and p-values are computed from the printed weighted estimates and CIs without any further weighting. The abstract percentage matches the unweighted ratio, so the abstract figure may be unweighted even though the Table 1 note describes weighted proportions. This ambiguity is recorded and is not resolved by any check.
- Rounding. Each check was run at the printed precision, and the rounding bounds above show that every printed value is consistent with its interval.
- Chance identity in Table 2. The identical 2019 age rows could be a transcription error or a chance coincidence. The audit cannot distinguish these, so the entry was not counted.
- Survey-design tests. The table notes say Pearson chi-squared tests were used for Table 1 and that Table 2 uses robust intervals. The Table 1 p-values depend on the design-based variance, which is not printed, so they were not checked and no verdict is attached to them.

## Limitations & Scope of Verdict

The verdict covers the eight printed values listed above, taken from the PMC JATS XML and the abstract text. The audit had no access to the PRAMS microdata, the survey weights, the design variables used for robust variance, the model specification behind Table 2 (covariates, reference categories, and the adjustment set are only partly printed), the supplementary file, or the two figures. The Table 1 p-values, the reason percentages in the abstract (39.3 percent and 32.2 percent, which lack printed denominators in the main text), and the free-text coding were not recomputed. The discrepancies above are reported for reviewer attention and are not counted as defects. This report makes no statement about the authors' conclusions or the policy recommendations.
