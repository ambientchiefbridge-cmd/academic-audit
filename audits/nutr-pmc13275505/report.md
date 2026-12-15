# Audit Report: Non-Tobacco Nicotine Is Associated With Increased Complications Following Posterior Cervical Fusion: A Retrospective Cohort Study.

- Work ID: `nutr-pmc13275505`
- Track: `nutrition-epi`
- DOI: `10.1177/21925682261454228`
- PMCID: `PMC13275505`
- Journal: Global spine journal

## Target Work & Canonical Source Anchors

- `pmc_pmc13275505` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13275505&retmode=xml` (SHA-256: `d7df47c3ca380b0e8312383377c083e56e5dc83cb48e5cc322e52d461f1c87f5`)

The paper is a retrospective cohort study that uses the TriNetX database to compare postoperative complications after posterior cervical fusion across three groups: non-tobacco nicotine dependence (NTND), tobacco dependence (TD), and a control group. Three separate pairwise 1:1 propensity-matched comparisons were run (NTND vs control, 7,102 per arm; TD vs control, 19,093 per arm; NTND vs TD, 7,160 per arm). Each comparison is reported in one table (Tables 1 to 3). Each table has 17 rows: pseudarthrosis at 1 to 3 years, and eight outcomes at 0 to 90 days and at 1 to 3 years. Each row prints patient counts, event counts, risk per arm, a risk difference, a risk ratio with a 95% confidence interval, and a p-value. The audit used only the printed table values and the sentence in the methods that names the test. Forest plots (Figures 2 to 4) were not read as data. The supplemental section of the article XML contains only a title and an author line, so no supplementary counts were used.

## Audited Claims & Verbatim Quotes

The methods state the test used for every p-value: "A two-sided z-test of proportions is used to generate P -values for each independently analyzed outcome." This sentence fixes the form of the test that the audit reproduces.

Table 1, pseudarthrosis at 1 to 3 years, NTND vs control, reads: "Pseudoarthrosis 1-3 years 4826 vs 5547 121 vs 102 2.507% vs 1.839% 0.67% 1.364 (1.051-1.769) 0.0192." This row is the subject of check chk-1.

Table 2, DVT/PE at 1 to 3 years, TD vs control, reads: "1-3 years 16,560 vs 16,876 260 vs 199 1.57% vs 1.179% 0.39% 1.331 (1.108-1.599) 0.0021." This row is the subject of check chk-2.

The text also states that the NTND cohort had a risk ratio of 1.36 for pseudarthrosis at 3 years (95% CI 1.05 to 1.77), which matches the Table 1 row above.

## Deterministic Forensic Verification

Every printed count in Tables 1 to 3 was used. Event and patient counts give the risk in each arm, the risk difference, the risk ratio, a log-scale Wald confidence interval, and a pooled two-sided z-test p-value. These values are derived by recomputation. They are not printed values. The 51 rows and their 102 printed risk percentages, 51 risk differences, 51 risk ratios, 102 confidence limits and 51 p-values were compared with the recomputed values at the printed precision.

Results of that comparison:

- All 102 printed risk percentages reproduce from events over patients at the printed number of decimals.
- All 51 printed risk ratios reproduce at the printed number of decimals.
- All 51 printed p-values reproduce as the pooled two-sided z-test at the printed precision. The p-values do not reproduce as the unpooled Wald test in every row. For example, the Table 1 pseudarthrosis p-value is 0.0192 under the pooled test and 0.0197 under the Wald test, so the pooled test is the one that matches the printed value.
- Printed risk differences match the exact counts at the printed precision in 50 of 51 rows. The remaining row (Table 2, readmission, 0 to 90 days) is within the kernel tolerance and is discussed below.

Two substantive checks were sealed as contingency-table checks. Each check uses the printed counts to build a 2 by 2 table (events and non-events by arm), then tests the printed row totals, the printed risk percentages, and the printed p-value.

Check chk-1 (Table 1, pseudarthrosis, 1 to 3 years) uses the table [[121, 4705], [102, 5445]]. The non-event counts (4,705 and 5,445) are derived as patients minus events. The row totals reproduce (4,826 and 5,547). The risk percentages reproduce (2.507% and 1.839%). The uncorrected chi-square statistic is 5.4812, and its two-sided p-value is 0.01922, which matches the printed 0.0192. The Yates-corrected value (0.0230) and the Fisher exact value (0.0209) do not round to the printed value, consistent with the methods naming the uncorrected z-test.

Check chk-2 (Table 2, DVT/PE, 1 to 3 years) uses the table [[260, 16300], [199, 16677]]. The row totals reproduce (16,560 and 16,876). The risk percentages reproduce (1.57% and 1.179%). The uncorrected chi-square statistic is 9.4311, and its two-sided p-value is 0.002133, which matches the printed 0.0021. The Yates value (0.00249) and the Fisher value (0.00223) do not match the printed value at four decimals.

Both checks return REPRODUCED_CLEAN, and each cites the methods sentence as its falsification field.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the two sealed checks. No value was changed to make a check pass. Under the kernel tolerance, a row is flagged only when the derived value and the printed value differ by more than two times the half-unit of the printed last digit. At two decimal places that threshold is 0.01 percentage points.

The one printed risk difference that differs from exact counts is the Table 2 readmission row at 0 to 90 days, printed as 13.74%. The exact difference of the two risks is 13.7345 points. The difference of the printed risks (44.862 minus 31.127) is 13.735, which rounds to 13.74. The gap between the exact value and the printed value is 0.0055 points, below the 0.01 threshold. This row would not be flagged.

Two lower confidence limits differ from the Wald recomputation by about 0.0015 on the ratio scale. For Table 1 sepsis at 0 to 90 days, the derived lower limit is 1.1795 and the printed limit is 1.181. For Table 3 postoperative infection at 0 to 90 days, the derived lower limit is 0.9595 and the printed limit is 0.961. These values are discrepancies that were not counted, because they are small and the printed ratios and p-values for those rows reproduce. The printed p-values for both rows also reproduce.

## Falsification Checks & Alternative Explanations

Each sealed check was tested against the alternative tests that a reader might expect. For both checks, the printed p-value matches the uncorrected two-sided z-test, which is the test named in the methods. The Yates and Fisher alternatives give different values at the printed precision, so they are not the source of the printed p-values.

An alternative explanation for the non-event denominators is that some patients may have been counted under a different denominator. This explanation does not fit the data. If the risks were computed on different denominators, the printed risk percentages would not reproduce from patients minus events, and they do reproduce in all 102 printed cases.

Other discrepancies were noted but not counted, as the audit rules require for small or disclosed differences:

- The denominators for the 1 to 3 year pseudarthrosis rows (for example 4,826 and 5,547) differ from the matched cohort sizes of 7,102 per arm stated in the text. The paper attributes outcome-specific denominators to follow-up data availability. The printed values are internally consistent, but the text does not reconcile every denominator.
- The identified cohort sizes differ between the pairwise comparisons. The NTND group is 7,241 in the control comparison and 7,298 in the NTND vs TD comparison. The control group is 74,132 in one comparison and 75,124 in the TD comparison. These are separate queries, so this difference is not an arithmetic error.
- The methods say that odds ratios are output by the analysis, but the tables print only risk ratios. The audit did not check odds ratios because none are printed.
- The two lower confidence limits noted above differ from the Wald recomputation by about 0.0015.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to arithmetic reproduction of the printed tables. It confirms that the printed counts, risks, risk ratios, confidence limits and p-values are internally consistent under the methods the paper names. It does not confirm the underlying TriNetX data, the coding of exposures or outcomes, or the propensity matching itself, because none of those data are accessible from the published article.

The outcomes are administrative billing and diagnosis codes, as the paper states. Pseudarthrosis in particular is inferred from codes and is not radiographically confirmed. The audit does not evaluate whether those codes measure the outcomes that the paper names.

The audit did not read figure images as data. The supplemental section of the article XML contains only a title and an author line, so no supplementary data were available. The audit does not assess causality, and the paper does not claim causality in the sections checked.

Two substantive checks are sealed. Both are contingency-table checks, and both reproduce. The verdict rests on those two checks together with the full-table recomputation described above.
