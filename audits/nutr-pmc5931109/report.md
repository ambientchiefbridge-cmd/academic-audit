# Audit Report: Tobacco, alcohol use and risk of hepatocellular carcinoma and intrahepatic cholangiocarcinoma: The Liver Cancer Pooling Project.

- Work ID: `nutr-pmc5931109`
- Track: `nutrition-epi`
- DOI: `10.1038/s41416-018-0007-z`
- PMCID: `PMC5931109`
- Journal: British journal of cancer

## Target Work & Canonical Source Anchors

The target is the Liver Cancer Pooling Project report by Petrick and colleagues, published in the British Journal of Cancer in 2018. The canonical source is the PMC JATS XML record, source anchor `pmc_pmc5931109` (`jats_xml`), whose SHA-256 is recorded in `source_snapshot.json`. The Methods state that all 14 participating studies contributed data, and that the analysis included 1423 HCC cases, 410 ICC cases and 1,516,908 non-cases. Those three group totals are the denominators used throughout this audit. The two figure images and the supplementary .doc file listed in the media manifest were not used, so no value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The audited claim is that the Table 1 category counts partition each stated group total, and that the printed percentages are the counts divided by the group totals. The quotes that anchor the checks are the Methods sentence "The current study included 1423 HCC cases, 410 ICC cases, and 1,516,908 non-cases." the Table 1 header "Pooling Project Non-cases ( N = 1,516,908) HCC ( N = 1423) ICC ( N = 410)", the age row "Age at entry <50 219,059 (14.4) 33 (2.3) 10 (2.4) 50-59 502,903 (33.2)", the race row "Race White 1,328,057 (88.6) 1,175 (84.6) 364 (89.7)", and the cohort row "Cohort NIH-AARP Diet and Health Study 564,499 (37.2)". Each quote was extracted with `desk.py quote` and is stored as the source locator of the matching check.

## Deterministic Forensic Verification

Four checks were run in the `denominator_conservation` mode of the supplement conservation kernel. Values marked printed were read from Table 1. Values marked derived were computed from the printed counts.

- chk-1, age at entry, non-cases: the printed counts 219,059, 502,903, 667,261, 127,649 and the missing row 36 sum to a derived 1,516,908, which equals the printed non-case total. The derived percentages 14.4, 33.2, 44.0 and 8.4 match the printed values at one decimal.
- chk-2, cohort membership, non-cases: the 14 printed cohort counts sum to a derived 1,516,908. All 14 printed percentages reproduce at one decimal with that denominator.
- chk-3, race, non-cases: the five printed category counts sum to a derived 1,499,221. Adding the printed missing count of 17,687 gives 1,516,908. The printed percentages 88.6, 7.5, 1.3, 0.2 and 2.4 reproduce when the derived denominator 1,499,221 is used.
- chk-4, race, HCC cases: the five printed category counts sum to a derived 1,389. Adding the printed missing count of 34 gives 1,423. The printed percentages 84.6, 5.4, 2.4, 0.4 and 7.3 reproduce with the denominator 1,389.

These four checks are the substantive checks behind the REPRODUCED_CLEAN verdict. The sex, body mass index and diabetes partitions of Table 1 also sum exactly in the same computation, but they were not entered as checks.

Tables 2 and 3 were examined only at the level of the log-scale confidence interval midpoint. For the 35 printed Table 2 hazard ratios with a printed interval, the geometric midpoint of the printed limits differs from the printed ratio by at most 0.009 (derived). This observation is not entered as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a partition identity. If the subgroup counts are a complete and non-overlapping partition of the group total, their sum equals that total. Under the kernel tolerance, a count partition flags only when the derived and printed totals differ by more than 2 x 0.5 = 1 count, and a one-decimal percentage flags only when they differ by more than 2 x 0.05 = 0.10 points.

The education column of the non-case group is the one partition that does not reconcile. Its five printed counts (82,207; 275,237; 451,277; 314,268; 332,474) and its printed missing count of 61,450 sum to a derived 1,516,913, which is 5 counts above the printed total of 1,516,908. That difference exceeds the 1-count threshold, so this partition would be flagged under the kernel tolerance. The printed education percentages reproduce under both possible denominators, 1,455,458 and 1,455,463, so the percentages do not identify which count is off. Reducing the printed missing count from 61,450 to 61,445 would reconcile the column, but the printed data do not show that this is the correct value. No single cell is proposed.

The HCC and ICC education columns sum exactly to 1423 and 410 (derived).

## Falsification Checks & Alternative Explanations

Three alternative explanations were considered for the education column. First, a missing-category convention: the printed missing rows are subgroups of each partition, and every other partition reconciles only when the printed missing row is included, so the convention is consistent across the table. Second, a transcription or tabulation artifact of 5 counts in one column: this cannot be tested from the paper, and the table notes do not describe it. Third, a denominator that excludes some participants: the percentages reproduce with both candidate denominators, so they do not discriminate between these readings.

Several printed values were examined and are not counted as checks. The cohort HCC percentage for NIH-AARP is printed as 64.0, while the derived value is 63.9 (910 divided by 1423 gives 63.949). The HPFS HCC percentage is printed as 2.3, while the derived value is 2.2 (32 divided by 1423 gives 2.249). Both differ from the printed value by less than 0.2 point. In Table 3 the HCC non-drinker non-case count is printed as "3,34,649", while the same row in the ICC column prints 334,649; this is a single-cell formatting typo. In the any-alcohol section of Table 3 the 5 to less than 7 drinks row has a non-case count of 13,200 for HCC and 26,886 for ICC, and the paper does not explain the different denominators. In Table 2 the never-smoker non-case count differs across exposure partitions, 591,378 for smoking status, 591,381 for intensity, 573,113 for cessation, 373,171 for duration and 394,092 for pack-years. The per-variable missing counts are not printed, so these differences were not counted.

## Limitations & Scope of Verdict

The verdict covers the four Table 1 partition checks listed above, and nothing else. Tables 2 and 3 were not re-estimated, and no p-for-trend value was recomputed, because the person-level data are not available. The supplementary file was not retrieved. The education non-case discrepancy of 5 counts is reported and not counted; a reviewer applying the kernel tolerance literally could treat it as a flagged partition, and that decision is left to the orchestrator. The verdict does not address the validity of the cohort pooling, the exposure definitions, or the adjustment set.
