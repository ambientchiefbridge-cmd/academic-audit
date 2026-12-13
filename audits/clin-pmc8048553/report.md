# Audit Report: Efficacy and safety of tafamidis doses in the Tafamidis in Transthyretin Cardiomyopathy Clinical Trial (ATTR-ACT) and long-term extension study.

- Work ID: `clin-pmc8048553`
- Track: `clinical-trials`
- DOI: `10.1002/ejhf.2027`
- PMCID: `PMC8048553`
- Journal: European Journal of Heart Failure (2021)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC8048553, recorded in `source_snapshot.json` as source `pmc_pmc8048553` (kind `jats_xml`, SHA-256 `5ac27e1c1a5882ea1fdc554bf4b5409cf7a5c2d4a36eccd7a32ac1508452c923`). The article reports a dose-specific analysis of the ATTR-ACT trial and its long-term extension; its introduction states that ATTR-ACT "was not designed for a dose-specific assessment". The Results text states that "Of the 548 patients screened for ATTR-ACT, 441 were randomized to receive tafamidis 80 or 20 mg or placebo (176, 88, and 177, respectively)". The registry identifiers printed in the article are NCT01994889 and NCT02791230. The primary analysis table (Table 1) reports the Finkelstein-Schoenfeld analysis, all-cause mortality, cardiovascular-related hospitalizations and cardiovascular-related events for the three arms.

The audit used only the JATS text and tables. The supplementary Table S1 and the three figures were not used, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the printed treatment-difference estimates and their p-values in Table 1, the Cox estimates for all-cause mortality given in the Abstract and Results, and the arm-level counts and percentages in Table 1. Each located quote is taken from the JATS record through `desk.py quote`.

> Tafamidis vs. placebo treatment difference, RRR (95% CI) 0.70 (0.57-0.85) 0.66 (0.51-0.86) - P-value 0.0005 0.0017

> ... the Cox hazards model (95% confidence interval): 0.690 (0.487-0.979), P = 0.0378] and 20 mg [0.715 (0.450-1.137), P = 0.1564].

> Patients with CV-related hospitalizations, n (%) 96 (54.5) 42 (47.7) 107 (60.5)

The methods text used for the falsification fields reads "Poisson regression analysis was used to analyse frequency of CV-related hospitalization." and "The Cox proportional hazards model was used to analyse all-cause mortality." The Results text reads "Survival status was collected for all 441 patients at Month 30."

## Deterministic Forensic Verification

Six checks were run and each returned an empty anomaly list. Two check types were used. The `table_ratio_and_subgroup` log-ratio mode (four checks) tests whether each printed ratio and confidence interval are log-symmetric and whether the printed p-value agrees with the confidence interval. The `contingency` mode (two checks) tests whether each printed count, denominator and one-decimal percentage are arithmetically compatible, and whether the arm totals sum to the stated subject count.

Check chk-1 uses the printed relative risk ratio 0.70 (0.57 to 0.85) for the 80 mg arm, with printed p = 0.0005. Check chk-2 uses 0.66 (0.51 to 0.86) for the 20 mg arm with printed p = 0.0017. Both were attributed to the Poisson model for cardiovascular-related hospitalization frequency, which the methods text names. Check chk-3 uses the Cox all-cause mortality estimate for the 80 mg arm, 0.690 (0.487 to 0.979) with printed p = 0.0378. Check chk-4 uses 0.715 (0.450 to 1.137) for the 20 mg arm with printed p = 0.1564. The Cox model is named in the methods text.

The printed values in these four checks are the ratio, the two confidence bounds and the p-value. The tool derived a log-midpoint and an implied Wald p-value. Its implied Wald p-values were 0.0004673 (chk-1), 0.001826 (chk-2), 0.03724 (chk-3) and 0.156 (chk-4). Those values are derived, not printed.

Check chk-5 covers the arm-level alive and dead counts: 122 of 176, 64 of 88 and 101 of 177 alive, and 54, 24 and 76 dead. The row totals sum to 441, which matches the stated subject count. The six printed percentages (69.3, 72.7, 57.1, 30.7, 27.3, 42.9) are each compatible with their count and denominator at one decimal. The tool reported no contingency margin anomaly for this table. Its chi-square statistic and p-value were derived by the tool and were not compared with any printed value, because the article does not print a chi-square test for these counts.

Check chk-6 covers the arm-level counts with cardiovascular-related hospitalization: 96 of 176, 42 of 88 and 107 of 177, with printed percentages 54.5, 47.7 and 60.5. The complementary counts (80, 46 and 70) are derived. The totals again sum to 441. All three percentages are compatible with their counts at one decimal.

Two further arithmetic relations were derived by hand and are reported as descriptive arithmetic only. The arm totals 176, 88 and 177 sum to 441, which the Results text states. Each arm's alive count plus its all-cause death count equals its arm total: 122 + 54 = 176, 64 + 24 = 88 and 101 + 76 = 177.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed table and abstract values to the six checks. The sensitivity analysis asks how much the printed values could move before a check would change its result.

For the ratio checks, every printed ratio, bound and p-value is rounded. The rounding interval for the last printed digit is half a unit. I recomputed the Wald p-value over a grid that varies the ratio and each confidence bound by plus or minus half a unit of its last printed digit, using the log-scale standard error implied by the confidence interval at the 0.95 level. These bounds are derived, not printed. Over the grid, the Wald p-value for chk-1 ranges from 0.00021 to 0.00094, which contains the printed 0.0005. For chk-2 the range is 0.00107 to 0.00296, which contains the printed 0.0017. For chk-3 the range is 0.03646 to 0.03804, which contains the printed 0.0378. For chk-4 the range is 0.15442 to 0.15753, which contains the printed 0.1564. Each printed p-value therefore sits inside the rounding-derived range for its confidence interval. The bounds are wide for the two relative risk ratio p-values, so those agreements are coarse.

For the percentage checks, the exact arm-level values are 122/176 = 69.318 percent, 64/88 = 72.727 percent, 101/177 = 57.062 percent, 54/176 = 30.682 percent, 24/88 = 27.273 percent and 76/177 = 42.938 percent. Each lies within half a unit of its printed one-decimal value. For chk-6 the exact values are 96/176 = 54.545 percent, 42/88 = 47.727 percent and 107/177 = 60.452 percent. The first value sits 0.005 percentage points below the rounding boundary at 54.55, so the printed 54.5 agrees with the counts but with little margin.

Because the arm totals are printed as row totals, a change to any single arm count would break the printed row total, so the counts in chk-5 and chk-6 are constrained by those totals. This is a statement about the printed table layout and was not tested by perturbation.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed p-values were produced by a test other than the Wald test used for the re-derivation. The methods text names a Poisson model for hospitalization frequency and a Cox model for mortality, and neither model's test statistic is printed. A robust or score-based test would give a different p-value. The consistency reported here is therefore agreement at printed precision, not a reproduction of the authors' test.

The second alternative explanation concerns the cardiovascular-event hazard ratios printed in Table 1 as 0.69 (0.47 to 1.01) with p = 0.0579 and 0.68 (0.40 to 1.14) with p = 0.1421. The methods text does not name a model for these cardiovascular-event hazard ratios. They were not included in the verified set, so no result is reported for them.

The third alternative explanation is that the Finkelstein-Schoenfeld p-values printed in Table 1 (0.0030 and 0.0048) and the arm-level counts were computed on different analysis populations, for example after the handling of transplants and assist-device implantations described in the table footnote. The footnote states that those patients were counted as deaths for the Finkelstein-Schoenfeld analysis. The printed all-cause death totals decompose as the Deaths row plus the Heart transplants row plus the Implantation of a CMAD row: 46 + 6 + 2 = 54 (80 mg), 23 + 1 + 0 = 24 (20 mg) and 72 + 4 + 0 = 76 (placebo). This derived decomposition matches the table footnote, which counts transplant and assist-device patients as deaths for the Finkelstein-Schoenfeld analysis. The Finkelstein-Schoenfeld p-values depend on patient-level ranking and cannot be recomputed from the printed table.

The fourth alternative explanation is rounding. For chk-6 the percentage 54.5 sits close to a rounding boundary, so a slightly different denominator or count could produce the same printed value. No alternative denominator was tested beyond the printed arm totals.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that the six checks listed in this report passed. It applies to the printed ratio, confidence interval, p-value, count and percentage values in the JATS record for PMC8048553, and to the methods statements quoted above. It does not assess the trial design, the choice of the Finkelstein-Schoenfeld method, the handling of missing data, or the clinical interpretation of the results.

No patient-level data were available, so the Wald re-derivations cannot confirm the test that produced each printed p-value. The supplementary Table S1 and the three figures were not examined. The cardiovascular-event hazard ratios were not checked because the methods text does not name their model. The registry records for NCT01994889 and NCT02791230 were not compared with the published outcomes. The rounding bounds are derived from the printed precision and are not claims about the underlying data.
