# Audit Report: Home blood pressure monitoring and the risk of falls in older adults with hypertension: The AMBROSIA-HOME study.

- Work ID: `nutr-pmc13136764`
- DOI: `10.1016/j.ahjo.2026.100791`
- PMCID: `PMC13136764`
- Journal: 

## Target Work & Canonical Source Anchors

- `pmc_pmc13136764` (`jats_xml`): the cached PMC full-text XML for PMC13136764. All table values were read from the XML, and quotes are exact substrings of the table row nodes or the Methods paragraph.

The paper reports a cohort of 499 older adults with hypertension, followed for falls over 379 person-years, with 187 falls recorded. Home blood pressure monitoring (HBPM) readings were summarized by quartile of mean systolic home blood pressure. Table 1 gives participant characteristics for the full sample and for each quartile, with quartile sizes of 124, 125, 125 and 125. Table 2 gives fall rates and hazard ratios for three exposures (mean systolic home pressure, white coat effect, and sustained diastolic-to-systolic difference) across three adjustment models. The only source was the JATS XML full text. The supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

The audit tested two groups of printed values in Table 1. The first group is every categorical row: 33 rows of counts with percentages, covering 165 printed cells across the overall column (N = 499) and the four quartile columns (N = 124, 125, 125, 125). Each printed percentage was tested against its own column N. The second group is the seven continuous rows that print a mean and SD for the overall sample and for each quartile. These were tested for internal consistency: the four quartile means and SDs, weighted by their printed sizes, should reproduce the overall mean and pooled SD at the printed precision. The Methods sentence used as the methods quote for every check is "We summarized participant characteristics using means with standard deviation or percentages for the full sample and by quartiles of mean systolic HBPM." Table 2 hazard ratios were also tested for log-scale midpoint symmetry, and all 36 cells pass.

Sample examples from the sealed rows make the scope concrete. The sex row reads "Sex, male, N (%) 213 (42.7) 50 (40.3) 42 (33.6) 61 (48.8) 60 (48.0)". The age row reads "Age, years, mean (SD) 74.2 (6.1) 73.1 (5.6) 74.0 (5.7) 74.3 (6.2) 75.6 (6.8)". The home systolic row reads "Systolic BP, mm Hg, mean (SD) 135.7 (14.0) 119.1 (5.6) 130.0 (2.2) 139.3 (2.9) 154.2 (9.0)".

## Deterministic Forensic Verification

Categorical percentages. Of the 165 printed cells, all 165 reproduce at the printed precision when each count is divided by its column N and rounded half-up or half-even. The check was run as one contingency check (chk-01). Several rows that look like they might not reproduce against the overall N do reproduce against their own quartile N. For example, the age-group row 65 to 70 prints 29.7 for 148 of 499, and 148/499 = 29.66, which rounds to 29.7; the Q1 cell 46 (37.1) reproduces on 124, since 46/124 = 37.10. No categorical cell fails, so no finding is sealed from this group.

Continuous rows. Each of the seven continuous rows was checked by subgroup weighted-mean conservation with quartile sizes 124, 125, 125 and 125 and total N 499, using the printed means and SDs at one decimal. Age reproduces at 74.2 (6.1). Body mass index reproduces at 29.0 (5.3). Clinic systolic reproduces at 133.1 (12.6), clinic diastolic at 70.2 (9.8), home systolic at 135.7 (14.0), home diastolic at 73.7 (7.9), and life-space mobility at 81.6 (23.6). Each of these seven checks (chk-s01 to chk-s07) returned REPRODUCED_CLEAN.

Two rows are not testable at the printed precision. The eGFR mean (SD) row prints 72.6 (18.0) overall and 72.6 (16.4), 75.2 (17.1), 72.0 (18.3) and 70.8 (19.9) by quartile, but the quartile sizes behind the eGFR row are not printed, and the eGFR category blocks (110 plus 385) sum to 495 rather than 499. The eGFR mean was therefore left unsealed, and the shortfall is reported as inconclusive. The MoCA category counts sum to 495 for the overall sample with no missing count printed, so four participants are unaccounted for in that row. This is a reporting gap, not a finding.

Table 2. All 36 hazard-ratio cells pass the log-scale midpoint test, and each interval contains its hazard ratio. The rate rows were not tested as ratios, since their intervals are not on a ratio scale. Event counts sum to 187 in each of the three blocks. Person-years sum to 379 in the systolic and white-coat blocks and to 380 in the sustained-difference block, which is within the rounding of four integer values and is not a finding.

Total checks sealed: 8 (chk-01 and chk-s01 to chk-s07), all REPRODUCED_CLEAN. Two items remain inconclusive, and the Table 2 hazard ratios were run but not sealed individually.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the verification chain works. Each categorical cell is a count over a column N, so the printed percentage is determined by those two integers. The rounding rule (half-up and half-even at the printed decimals) gives a set of accepted values, and a cell fails only if the printed value falls outside that set. No cell falls outside it. For the continuous rows, the quartile means and SDs weight to the overall mean and pooled SD. The printed overall values are reproduced at one decimal, so the printed quartile values are internally consistent.

Sensitivity to the printed precision. A one-unit change in the last printed digit of a mean would move the weighted overall mean by at most 0.1 for a quartile of about 125 participants, since each quartile carries about a quarter of the weight. This is the same scale as the rounding tolerance, so a conservation check at one decimal is the appropriate test. For the eGFR shortfall, if the missing 4 participants fell in one category, the category percentages would change by about 0.8 points, which is not verifiable from the printed table. This is why the eGFR block is reported as inconclusive rather than as a finding.

## Falsification Checks & Alternative Explanations

For each categorical check, the alternative explanation of a failure would be a wrong denominator (overall N for a quartile column, or the reverse). Every cell was tested against both its own column N and the overall N, and only the column N reproduces the printed values, so this explanation does not apply. For the continuous checks, the alternative explanation is that the printed overall mean and SD were computed on a different set of participants, or that the quartile SDs were pooled differently. The kernel was run with sample SD, and the printed values reproduce at one decimal, which argues against a different pooling. The methods sentence gives "means with standard deviation" for both the full sample and each quartile, consistent with the sealed reading.

For the eGFR and MoCA shortfalls, the alternative explanations are missing data (participants without a measurement) or a participant-level category assignment. The Methods paragraph does not describe missing data for these variables, and no missing count is printed for them. These explanations cannot be excluded from the printed table, so they are reported as unresolved rather than as a finding.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and the Table 2 hazard ratios as published. The individual-level data are not available, so the quartile sizes and the printed values cannot be checked against the source records. The supplementary material was not retrieved. The eGFR mean row (with no printed quartile sizes), the MoCA counts (sum 495) and the eGFR categories (sum 495) remain inconclusive, and the eGFR mean was not sealed. The Table 2 hazard ratios were tested as a group but not sealed one by one, and the rate rows were not tested. The audit does not assess model specification, the choice of adjustment set, or the clinical interpretation in the discussion.
