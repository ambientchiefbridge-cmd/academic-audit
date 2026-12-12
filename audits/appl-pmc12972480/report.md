# Audit Report: Life-extending interventions do not necessarily result in compression of morbidity: a case example offering a robust statistical approach.

- Work ID: `appl-pmc12972480`
- Track: `applied-econ`
- DOI: `10.1007/s11357-025-01925-x`
- PMCID: `PMC12972480`
- Journal: GeroScience

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text record for PMC12972480, recorded in `source_snapshot.json` with the anchor `pmc_pmc12972480` (`jats_xml`). The paper is a methods case example. It applies an exponential decay model to frailty-derived vitality trajectories and a Cox proportional hazards model to survival in three previously published mouse studies: Di Francesco et al. (2024, outbred DRiDO females), Green et al. (2023, UM-HET3 males and females on amino acid diets), and Shahmirzadi et al. (2020, C57BL/6 males and females on alpha-ketoglutarate). Table 1 lists the group sizes: Di Francesco 937 females across five groups, Green 89 females and 92 males across three groups, and Shahmirzadi 44 females and 46 males across two groups. The group sizes sum correctly to the stated study totals, which was checked by hand arithmetic.

The paper's central comparison uses the difference between the rate of vitality decline and the rate of survival decline. Table 2 reports these within each group, and Table 3 reports a difference-in-differences (DiD) between each treatment and its control. The data are not included in the cached source. The two supplementary files (a DOCX and an XLSX) are listed in the precheck output but were not in the local cache, so no supplementary value is used in this audit.

## Audited Claims & Verbatim Quotes

The methods state how the between-group comparison was tested. The verbatim sentence is: "the means of these difference scores were compared using one-way ANOVA, the Kruskal‒Wallis test, and linear regression." For the within-group comparison, the verbatim sentence is: "For within-group (difference) analysis, the rates of decline in vitality and survival were compared using paired t -tests and the Wilcoxon signed-rank test."

Six printed test statistics were selected for recomputation because they have printed degrees of freedom and a printed p-value. Each is quoted from the table in the source. Table 3 reports, for Di Francesco et al. female mice, "F = 4.56, P = 0.002" with a Kruskal-Wallis value of "17.52 0.002". For Green et al., Table 3 reports "F = 0.46, P = 0.631" for female mice and "F = 1.08, P = 0.348" for male mice. For Table 2, the Shahmirzadi male control row reports a mean difference of "- 0.00111" with SE "0.00041" and paired P "0.014". The Green male Low Ile row reports "- 0.00088", SE "0.00023", and paired P "0.001".

The paper's Results text makes several significance statements. These are quoted and assessed in the discrepancy section below. The Results text says that for Green et al. male mice, significant within-group differences were found "only in the 7% amino acid diet (Low AA) group." Table 2 prints a paired P of "< 0.001" for the male Control AA row and "0.001" for the male Low Ile row, so the text and the table differ on this point. The text does not name a table for that sentence. It appears in a paragraph that also cites Supplementary Table 1, so the statement may refer to that supplement, which could not be checked.

## Deterministic Forensic Verification

Six `nhst` checks were run with the scipy survival functions. Each recomputed p-value is listed with the printed value and the rounding bounds computed from the printed precision.

Check chk-1 (F, df 4 and 134) recomputes to p = 0.00175. The denominator degrees of freedom are derived as N minus k, where N = 139 (25 + 23 + 27 + 30 + 34) and k = 5. Rounding the F statistic to 4.555 through 4.565 gives p from 0.00173 to 0.00176. The printed p of 0.002 is consistent at three decimals.

Check chk-2 (F, df 2 and 55) recomputes to p = 0.63369. The derived N is 58 (18 + 21 + 19). Rounding bounds on F give p from 0.63058 to 0.63681. The printed value 0.631 lies inside this range.

Check chk-3 (F, df 2 and 58) recomputes to p = 0.34633. The derived N is 61 (20 + 19 + 22). Rounding bounds on F give p from 0.34466 to 0.34800. The printed value 0.348 lies inside this range.

Check chk-4 (chi-square, df 4, Kruskal-Wallis for Di Francesco female) recomputes to p = 0.00153. Rounding bounds on the statistic do not change the value at five decimals. The printed p of 0.002 is consistent at three decimals, because the difference of 0.00047 is within half of 0.001.

Check chk-5 (paired t, df 19) takes the statistic as the printed mean difference divided by the printed SE, giving t = 2.71 after rounding. Rounding bounds on the mean and SE give t from 2.663 to 2.753 and p from 0.01265 to 0.01538. The printed p of 0.014 lies inside this range.

Check chk-6 (paired t, df 21) takes t = 3.83 from the printed mean and SE. Rounding bounds give t from 3.723 to 3.933 and p from 0.00076 to 0.00126. The printed p of 0.001 lies inside this range.

Separately, every printed DiD value in Table 3 that is derived from the printed group means matches the difference of the printed means within the rounding of the last printed digit. This was computed for all ten treatment rows. Those figures are derived values, not printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The DiD column is the treatment mean of vitality-minus-survival rates minus the control mean. A positive DiD means the treatment gap is less negative than the control gap, which under the paper's own definition (vitality decline slower than survival decline indicates compression) points away from compression. Table 3 prints positive DiD values for the 20% and 40% caloric restriction groups, with SE 0.00012 and printed P values of 0.016 and 0.001. The derived t statistics are 2.42 and 3.25 respectively. These are derived from printed values, not printed values themselves.

A counterfactual check of what would reproduce the printed significance was not run. The printed p values for the 20% and 40% CR rows are consistent with the printed DiD and SE at the printed precision. The rounding on the SE (0.00012, printed to five decimals) is the dominant source of uncertainty in those t statistics. The bootstrapped P values were not recomputed, because the bootstrap resampling procedure and seed are not reported.

## Falsification Checks & Alternative Explanations

The six recomputed statistics match the printed values, so no statistic-level defect was found. The alternative explanations for the interpretive claims are as follows. First, the within-group rows in Table 2 are all negative, meaning the vitality decline rate is below the survival decline rate in every group, including control groups. Under the paper's Methods definition, controls therefore also meet the compression criterion. The DiD is the only comparison that separates treatment from control, and it is nonsignificant in nine of the eleven comparisons where a P value is printed.

Second, the Abstract describes "a greater difference between the rates of vitality decline and survival decline in the intervention group than in the control group." In Table 3, the signed DiD is positive for the CR groups, so the treatment gap is less negative. The wording "greater difference" therefore refers to the signed DiD, not to the absolute gap. This is a wording ambiguity, not a computed defect.

Third, the within-group and DiD tests use the n values from Table 2 as independent units. The Table 2 footnote states that n is the number of measurement points (ages), not the number of mice. Successive 30-day ages from the same animals are not independent observations, so the nominal degrees of freedom may overstate the independent information. This is a methods concern and is not counted as a defect.

## Limitations & Scope of Verdict

The verdict covers only the six printed statistics listed above. It does not cover the bootstrapped P values, the Wilcoxon and Kruskal-Wallis P values other than chk-4, the Supplementary Tables 1 through 13, or the Kaplan-Meier and Cox survival estimates, because the underlying survival data are not in the cached source. The derivative estimates of vitality and survival rates are not reproduced, because the fitted parameters are not printed.

The discrepancy list below is reported without being counted as defects. The Results text on Green et al. male mice does not match Table 2 when read against that table. The Results text on Di Francesco et al. states that differences were "not statistically significant in any of the groups," while Table 2 prints paired P values of "< 0.001" for all five groups. The paragraph containing these sentences also cites Supplementary Table 1, so the statements may describe the supplement rather than Table 2. The supplement was not available, so the question cannot be settled here.

The REPRODUCED_CLEAN verdict means that the six printed statistics reproduce at their printed precision. It does not evaluate whether the DIRE framework measures compression of morbidity, whether the survival derivatives are appropriate, or whether the conclusion of no compression follows from the data.
