# Audit Report: Preterm birth and risk of chronic kidney disease from childhood into mid-adulthood: national cohort study.

- Work ID: `psyc-pmc6490674`
- Track: `psych-behavior`
- DOI: `10.1136/bmj.l1346`
- PMCID: `PMC6490674`
- Journal: BMJ

## Target Work & Canonical Source Anchors

- `pmc_pmc6490674` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6490674&retmode=xml` (SHA-256: `340c726df506624ad5e5eccc2a54c373424c4e659992488158e99d8855745ffe`)

The target is a Swedish national registry cohort study of preterm birth and chronic kidney disease (CKD) from childhood to age 43 years. Table 1 lists six gestational-age groups; their printed participant counts sum to 4,186,615 (derived). The Results text reports 4,305 CKD cases during 87.0 million person-years of follow-up, and the overall rate of 4.95 per 100,000 person-years is reproduced from those two printed figures (derived: 4,305 / 87.0 million, multiplied by 100,000, gives 4.95). The canonical source is the PubMed Central JATS XML cached for this audit. Every number below is either printed in that source or derived from printed numbers, and the report labels which is which.

## Audited Claims & Verbatim Quotes

The article text states, for preterm birth: "adjusted hazard ratio 1.94, 95% confidence interval 1.74 to 2.16; P<0.001". Table 2 (0-43 years, all participants) prints the same cell as "1.94 (1.74 to 2.16)" with "<0.001". The Methods state: "Cox proportional hazards regression was used to compute hazard ratios and 95% confidence intervals for associations between gestational age at birth and risk of CKD."

Four adjusted hazard ratios were selected for verification, each printed with a 95% confidence interval and a P value:

- Table 2, 0-43 years, all participants, preterm: 1.94 (1.74 to 2.16), P <0.001.
- Table 2, 0-43 years, males, preterm: 1.76 (1.52 to 2.04), P <0.001.
- Table 4, congenital anomalies (yes): 19.02 (15.80 to 22.90), P <0.001.
- Table 2, 0-9 years, females, preterm: 4.72 (3.30 to 6.75), P <0.001.

## Deterministic Forensic Verification

Each row was checked with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode at two-decimal precision. The check asks whether the printed ratio sits at the geometric midpoint of the printed confidence limits, within rounding, and whether the printed P value agrees with the confidence interval. The midpoint column below is derived. The rounding range is the spread of midpoints across all rounding corners of the printed ratio and both limits. The implied P value is a two-sided Wald value derived from the printed interval on the log scale.

- Table 2, all participants, preterm: printed 1.94; derived log-scale midpoint 1.9387 (rounding range 1.9336 to 1.9437); printed rounding interval overlaps; implied Wald P about 3e-33, consistent with the printed "<0.001". Result: consistent.
- Table 2, males, preterm: printed 1.76; derived midpoint 1.7609 (range 1.7559 to 1.7660); overlaps; implied P about 5e-14, consistent with "<0.001". Result: consistent.
- Table 4, congenital anomalies: printed 19.02; derived midpoint 19.0216 (range 19.0165 to 19.0267); overlaps; implied P about 2e-212, consistent with "<0.001". Result: consistent.
- Table 2, 0-9 years, females, preterm: printed 4.72; derived midpoint 4.7196 (range 4.7143 to 4.7250); overlaps; implied P about 2e-17, consistent with "<0.001". Result: consistent.

All four checks returned REPRODUCED_CLEAN. Additional arithmetic checks (derived, not used as checks) found that the sex-specific case counts in the 0-43 years block of Table 2 sum to the all-participant count in every gestational-age row (for example, preterm 210 + 169 = 379), that the sex, birth-order, and education rows of Table 4 each sum to 4,305, and that the gestational-age rows of Table 4 (379 + 870 + 2,690 + 366) also sum to 4,305.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain from a printed hazard ratio to its log-scale midpoint and to the implied P value. For the four checked rows, the printed point estimate lies inside the rounding range of the log-scale midpoint, so no alternative rounding of the printed numbers is required to reproduce the printed ratio. Sensitivity to rounding was bounded by enumerating all rounding corners, as described above; the widest midpoint range among the four rows is about 0.01 on a scale of 2 to 19, and all four rounding ranges overlap the printed value.

One printed value does not fit its row. Table 2, 0-43 years, females, post-term group reads "0.79 (0.66 to 0.96)" with a P value of "1.02". A P value cannot exceed 1. The printed interval implies a two-sided Wald P of about 0.014 (derived; log-scale midpoint 0.796, range 0.7909 to 0.8011, which overlaps the printed 0.79). The value 0.014 is a derived figure and was not asserted as the paper's intended value. This cell was not counted as a finding (see below).

## Falsification Checks & Alternative Explanations

The Wald-implied P values are proxies. The paper names Cox regression and 95% confidence intervals but does not state the variance estimator, so a difference between the implied P value and a published P value could come from the variance method rather than from an error. For the four checked rows the implied P values agree with the printed direction and magnitude, so this alternative does not change the result.

Two printed cells are discrepancies that were not counted as findings:

1. Table 2, females, post-term, adjusted hazard ratio row: the P value "1.02" is impossible for a P value. The adjacent cells use the same column format, and the printed interval excludes 1, so the cell appears to be a single transcription problem. It is a single-cell discrepancy and was not counted.
2. Table 3, 0-43 years, early term, males: the printed count is "381 424". The 0-9 years row of the same column prints "318 424", and 318,424 + 300,340 (females) = 618,764, which matches the printed all-participant total for that row. Under the printed value 381,424, the sum would be 681,764. The other cells contradict the printed value, so this is a single-cell typo and was not counted.

Neither discrepancy changes the verdict on the four checked rows, and neither is used as a check.

## Limitations & Scope of Verdict

The verdict covers four adjusted hazard ratios and one arithmetic consistency pattern drawn from the printed tables; it does not cover the full set of about 70 hazard-ratio cells in Tables 2 to 4. Figures 1 and 2 (adjusted hazard-ratio curves and a forest plot) were not read, and no values were taken from them. Supplemental tables referred to in the text were not in the cached source, so the interaction results were not checked. Person-years are not printed by row, so the per-row incidence rates were not recomputed; only the overall rate was reproduced from printed totals. The check confirms internal arithmetic and the agreement of printed intervals with printed P values. It does not re-run the Cox models, does not test the registry data, and does not assess the adjustment set. The verdict is REPRODUCED_CLEAN for the printed values examined.
