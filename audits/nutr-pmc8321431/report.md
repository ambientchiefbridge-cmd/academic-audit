# Audit Report: Risk of acute myocardial infarction and ischaemic stroke following COVID-19 in Sweden: a self-controlled case series and matched cohort study

- Work ID: `nutr-pmc8321431`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00896-5`
- PMCID: `PMC8321431`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is Katsoularis et al. (2021) in *The Lancet* (DOI `10.1016/s0140-6736(21)00896-5`, PMCID `PMC8321431`), a nationwide Swedish register-based self-controlled case series (SCCS) and matched cohort study evaluating first acute myocardial infarction (AMI) and first ischaemic stroke following laboratory-confirmed COVID-19 between Feb 1 and Sept 14, 2020. The canonical source anchor is the full-text JATS XML (`pmc_pmc8321431`, SHA-256 `e46760e81832eccdd22b5bce1da36cfeaac2b0d9ad3bf3c5d452f7e120e829d`), recorded in `source_snapshot.json`.

The study includes 86 742 patients with COVID-19 in the SCCS and 348 481 matched control individuals (424 369 individuals in the AMI matched-cohort analysis and 424 468 in the ischaemic stroke matched-cohort analysis after excluding prior events). The JATS XML contains four data tables (Tables 1 to 4) and two figures. No figure image was digitized, and all checked values come directly from the JATS XML tables and Results text.

## Audited Claims & Verbatim Quotes

Seven claims were extracted verbatim from Tables 1, 2, and 4 and the Results section (`cesec70`). Three discrepancies were identified in secondary reported values:

1. In Table 2 (`tbl2`), the univariable conditional logistic regression row for middle-income country of birth reads `5·76 (1·54-21·63; p=0·094)`.
2. In the Results narrative (`cesec70`), the sex breakdown of the 254 SCCS ischaemic stroke cases reads `with 134 (43%) men and 120 (47%) women`.
3. In Table 4 (`tbl4`), the stroke-free column header reads `No (n=424 406)` while the Education rows report `Tertiary 154 519`, `Secondary 173 072`, `Primary 76 412`, and `Data missing 20 406`.

Four primary endpoint and table-margin claims were also audited: the multivariable COVID-19 AMI odds ratio `3·41 (1·58-7·36; p=0·0017)` (`tbl2`), the multivariable COVID-19 stroke odds ratio `3·63 (1·69-7·80; p=0·0009)` (`tbl4`), the SCCS days 1 to 7 AMI incidence rate ratio `2·89 (1·51-5·55)` with `p=0·0014` (`tbl1`), and the Table 2 COVID-19 diagnosis 2x2 counts (`340 407`, `25`, `83 913`, `24`).

## Deterministic Forensic Verification

1. `chk-t2-middle-income-p-flip` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `OR 5.76 (95% CI 1.54-21.63; p=0.094)`, the lower CI bound `1.54` strictly exceeds `1.0` and the geometric midpoint is `5.771`. The derived Wald test statistic from the log OR and CI width is `z=2.5976`, giving an implied two-sided `p=0.0094`. The printed `p=0.094` exceeds `alpha=0.05` and contradicts the confidence interval. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-sccs-stroke-sex-pct` (`contingency`): For `254` SCCS stroke events (`134` men, `120` women), `120/254 = 47.24%` matches `47%`, whereas `134/254 = 52.76%` rounds to `53%`, not the printed `43%`. The printed percentages sum to `90%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t4-education-col-sum` (`contingency`): The four Education counts in the Table 4 No-stroke column (`154 519 + 173 072 + 76 412 + 20 406`) sum to `424 409`, exceeding the printed column total `424 406` by 3 individuals. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
4. `chk-t2-ami-covid-or-multi` (`table_ratio_and_subgroup`): `OR 3.41 (1.58-7.36; p=0.0017)` yields a geometric midpoint of `3.410` and an implied Wald `p=0.00178`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-stroke-covid-or-multi` (`table_ratio_and_subgroup`): `OR 3.63 (1.69-7.80; p=0.0009)` yields a geometric midpoint of `3.631` and an implied Wald `p=0.00095`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t1-ami-sccs-irr` (`table_ratio_and_subgroup`): `IRR 2.89 (1.51-5.55; p=0.0014)` yields a geometric midpoint of `2.895` (overlapping the printed rounding interval `[2.885, 2.895]`) and an implied Wald `p=0.00138`. Verdict: `REPRODUCED_CLEAN`.
7. `chk-t2-ami-covid-counts` (`contingency`): The Table 2 COVID-19 diagnosis 2x2 cells sum exactly to `340 432` controls, `83 937` COVID-19 cases, `424 320` AMI-free individuals, and `49` AMI cases, and all four row percentages reproduce at two decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the conditional logistic regression tables (Tables 2 and 4) and SCCS tables (Tables 1 and 3), every other printed OR or IRR with a CI and p-value agrees with its implied Wald p-value within rounding (for example, `1.30 [0.13-12.58; p=0.82]` yields implied `p=0.822`). For Table 2's middle-income birth country row, dropping one zero after the decimal point turns `p=0.0094` into `p=0.094`, flipping a statistically significant univariable association (`p < 0.01`) to non-significance (`p >= 0.05`), although the corresponding multivariable model remains non-significant (`OR 1.71, 95% CI 0.23-12.97; p=0.60`).

For the SCCS stroke sex count (`134` men and `120` women), `43%` appears earlier in the Results paragraph as the male proportion of the overall COVID-19 cohort (`37 235 / 86 742 = 42.93%`), whereas `134 / 254` is `52.76%` (`53%`). For Table 4's Education column, the discrepancy of `+3` (`424 409` vs `424 406`) equals `0.0007%` of the stroke-free group and does not alter the printed missing-data percentage (`20 406 / 424 406 = 4.808%`, printed `4.81%`).

## Falsification Checks & Alternative Explanations

We checked whether Table 2's `p=0.094` could reflect an asymmetric confidence interval or non-Wald test (such as a likelihood-ratio or score test). Because `1.54` to `21.63` is log-symmetric around `5.76` (geometric midpoint `5.771`, `asymmetry_z = 0.003`) and every other row in Tables 2 and 4 matches the symmetric Wald p-value, a score or likelihood-ratio discrepancy of an order of magnitude (`0.0094` vs `0.094`) is unsupported. We also checked whether Table 4's `424 409` sum could be explained by non-mutually-exclusive education categories or inclusion of the 62 stroke cases; neither explanation fits, as the other three variables in the same column sum exactly to `424 406` and the `Yes` stroke column Education counts sum exactly to `62` (`17 + 25 + 19 + 1`).

## Limitations & Scope of Verdict

This audit evaluates printed counts, percentages, ratios, confidence intervals, and p-values in the published JATS XML. Underlying Swedish national register microdata are protected by confidentiality law and were not accessed, and online supplementary appendix tables (such as day-0-included matched cohort models) were not part of the canonical JATS XML snapshot. Within the published article, the primary SCCS and multivariable matched-cohort findings for COVID-19 exposure reproduce cleanly; the confirmed discrepancies are localized to three secondary entries.
