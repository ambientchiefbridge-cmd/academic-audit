# Audit Report: Incorporating machine learning and social determinants of health indicators into prospective risk adjustment for health plan payments

- Work ID: `appl-pmc7195714`
- Track: `applied-econ`
- DOI: `10.1186/s12889-020-08735-0`
- PMCID: `PMC7195714`
- Journal: BMC Public Health (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7195714` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7195714&retmode=xml` (SHA-256: `79355d27b6b885ae6e46222ab8f8218b0ad61d501218e92796eb23c40e72714c`)

The paper is a prospective risk-adjustment study on claims from one national commercial insurer, covering privately insured adults aged 18 to 64 in 2016 and 2017. It compares linear regression with gradient-boosted trees (LightGBM), with and without ZIP-code social determinants of health (SDH) indicators, and reports overall fit (R2, MAE), discrimination (C-statistic) and subgroup predictive ratios. The training set has 1,058,479 members and the test set has 117,616. The supplementary file, the Table 1 ZIP-level data, and the figures were not in the cached source and were not read.

## Audited Claims & Verbatim Quotes

The headline claim is that machine learning improved overall performance and that SDH indicators reduced underestimation in some vulnerable subgroups. The Results state: "Switching from a linear regression model to the machine learning model significantly improved determination, significantly reduced error, and significantly improved discrimination." Table 3 supports the point estimates: linear R2 0.327 (95% CI 0.300, 0.353), ML R2 0.388 (0.357, 0.420), linear MAE $6992, ML MAE $6637, linear C-statistic 0.703, ML C-statistic 0.717.

The subgroup claim is that "The addition of SDH indicators resolved or reduced underestimation of risk on all of the SDH-based subgroups." Table 4 supports the direction for most rows, with the predictive ratio moving toward 1 for the uninsured, food stamp and non-fluent English subgroups. The abstract gives a broader figure: "Among people living in areas with high poverty, high wealth inequality, or high prevalence of uninsured, SDH indicators reduced underestimation of cost, improving the predictive ratio by 3% (~$200/person/year)."

Table 2 gives the counts that the subgroup denominators rely on: "Female Total, No. (%) 517,364 (48.9%) 57,469 (48.9%)" and "Members from ZIP codes without measured SDH variables, No. (%) 1074 (0.1%) 115 (0.1%)". The Table 4 total row is "Total 117,616 (100) 6677", matching the test set size in Table 2.

## Deterministic Forensic Verification

Rows run: two contingency checks. Sealed: both are REPRODUCED_CLEAN.

The first check (t2_female_and_missing_sdh_pct) covers four printed percentages. 517,364 of 1,058,479 is 48.88%, printed 48.9%. 57,469 of 117,616 is 48.86%, printed 48.9%. 1074 of 1,058,479 is 0.10%, printed 0.1%. 115 of 117,616 is 0.10%, printed 0.1%. All four match at one decimal.

The second check (t4_subgroup_share_pct) covers all 12 subgroup rows of Table 4 against the test-set size of 117,616. Each share matches at one decimal: 4923 is 4.19% (printed 4.2), 7932 is 6.74% (6.7), 6651 is 5.65% (5.7), 7194 is 6.12% (6.1), 9009 is 7.66% (7.7), 10,278 is 8.74% (8.7), 16,155 is 13.73% (13.7), 9482 is 8.06% (8.1), 4169 is 3.54% (3.5), 23,659 is 20.11% (20.1), 9097 is 7.73% (7.7), and 13,656 is 11.61% (11.6).

Derived by hand, not sealed. The Table 4 net-compensation column follows from the predictive ratio and subgroup mean spending. For the Gini row, 6138 multiplied by (1/1.054 minus 1) gives -315, against the printed -312; the printed ratio can be anywhere from 1.0535 to 1.0545, which gives -311 to -317, so the printed value is within rounding. The same relation holds for the food-stamp row (-241 to -249 against -247) and the uninsured row (-516 against -516). The Table 3 CI midpoints match the point estimates to rounding (linear R2 0.3265 against 0.327; ML MAE 6637 against 6637; ML C-statistic 0.7165 against 0.717). No kernel mode covers these relations, so none is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces how the sealed percentage checks connect printed counts to printed shares. Sensitivity was tested on the one point where rounding could matter: the uninsured subgroup's predictive ratio of 1.066 (ML) and 0.990 (ML with SDH). The printed ratio can lie between 1.0655 and 1.0665, so the uninsured reduction is between 7.5 and 7.7 points of ratio, which does not change the direction.

For the 3% claim, the sensitivity range is wider. If the abstract's figure refers to the Gini row alone, the relative gain is 3.1% (1.054 to 1.021) and the dollar gain is $186, close to the stated $200. If it refers to the uninsured row, the relative gain is 7.1%, which is larger than stated. The claim therefore describes a combination of subgroups that is not printed, and the figure cannot be reproduced from the table rows alone.

## Falsification Checks & Alternative Explanations

For the two sealed checks, the benign alternative is that the printed percentages were computed on a different denominator. This is ruled out: each share matches the denominator printed in the same table at one decimal place, and the test-set size 117,616 appears in both Table 2 and Table 4.

For the abstract's 3% claim, the alternative is that the figure is a pooled effect across the high-poverty, high-inequality and uninsured subgroups together. The Results describe the same effect as applying to subgroups defined by "high poverty, high wealth inequality, and high prevalence of uninsured," using "and," while the abstract uses "or." A pooled subgroup is not printed, so the alternative cannot be tested. This is reported as unsealed.

The Table 3 confidence intervals use three different methods (bootstrap for R2, a paired t-test for MAE, and a jackknife for the C-statistic). The printed midpoints agree with the point estimates, but the interval construction cannot be verified from printed numbers. The text's statement that ML "significantly" improved each metric refers to tests that are not printed. These are not sealed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN at the bundle level, with two passing contingency checks. Every printed percentage in the two table blocks that were checked reproduces at its printed precision, and no kernel-level discrepancy was found. Unsealed items are the abstract's pooled 3% and $200 wording, the Table 3 interval constructions, the Table 4 net-compensation relation, and the Table 1 SDH summary statistics, which need member-level data that is not in the source. The supplementary tables and figures were not available, so the claims that depend on them (for example the LightGBM versus random forest comparison in Table S5) were not checked. This audit describes what the printed numbers show and makes no claim about intent.
