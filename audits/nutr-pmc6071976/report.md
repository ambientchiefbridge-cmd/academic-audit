# Audit Report: Prenatal Phthalates, Maternal Thyroid Function, and Risk of Attention-Deficit Hyperactivity Disorder in the Norwegian Mother and Child Cohort.

- Work ID: `nutr-pmc6071976`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp2358`
- PMCID: `PMC6071976`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

- `pmc_pmc6071976` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6071976&retmode=xml` (SHA-256: `a17de5f537817754fae0e178149fdbf6d078d1090d1641b07cc90362c187da29`)

The study is a nested case-control analysis of attention-deficit hyperactivity disorder (ADHD) within the Norwegian Mother and Child Cohort (MoBa), with 297 registry-confirmed cases and 553 randomly sampled controls as printed in the abstract and in Table 1. Maternal urinary phthalate metabolites were measured at about 17 weeks of gestation. The audited tables are Table 1 (sample characteristics), Table 2 (metabolite distributions), Table 3 (sex interactions, Bayesian odds ratios with 90% credible intervals) and Table 4 (mediation by thyroid hormones and preterm delivery). The canonical source is the PMC JATS XML cached at the anchor above. The supplementary tables S1 to S5 were not downloaded, so no check relies on them.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in Table 1, the block totals and missing-count rows that define their denominators, and the text comparisons that can be matched to printed values. Table 1 prints 38 percentage cells (19 per group). The control-group child-sex cells print "Boy | 273 (49.6)" and "Girl | 278 (50.4)". The control-group birth-year cell prints "2003-2004 | 55 (10.0)", and the remaining rows print their own counts and percentages as quoted in the check records. The sum-of-DEHP log-linear odds ratio printed in the Results, 1.47 (95% CI 1.09, 1.94), is identical to the combined estimate in Table 3. The text statement that mothers of cases were slightly younger matches the Table 1 means (29.2 plus or minus 5.08 against 30.9 plus or minus 4.19). The quintile odds ratio of 2.99 (1.47, 5.49) appears only in Figure 1 and was not tested.

## Deterministic Forensic Verification

Every percentage in Table 1 was recomputed from its count and from the block denominator that the printed missing-count rows imply. Case blocks sum to 297 minus their missing rows and control blocks to 553 minus theirs. The denominators were taken in this order: the block sum, then the printed group total. Sixteen contingency checks were sealed. Thirteen cover blocks whose printed percentages reproduce at the printed precision (35 cells). Three cover single cells whose printed percentages do not reproduce (3 cells). Recomputation with the kernel tolerance of one half unit in the last printed digit gives the following results.

- Control boys, 273 of 551: exact 49.546%, printed 49.6%. Miss of 0.054 points, outside the 0.05 tolerance.
- Control girls, 278 of 551: exact 50.454%, printed 50.4%. Miss of 0.054 points, outside the 0.05 tolerance.
- Control birth year 2003-2004, 55 of 553: exact 9.946%, printed 10.0%. Miss of 0.054 points, outside the 0.05 tolerance.

The control-group count rows sum to their printed blocks (551 and 553), and the printed totals and missing-count rows reconcile to 553. Thirty-five cells reproduce. Counts in Table 1 are therefore internally consistent, and the three misses are in the printed percentages only.

Counting the checks after the final seal: 16 contingency checks were run, 13 passed and 3 were sealed as findings. Rows run: 38 percentage cells. Rows passing: 35. Rows sealed as failing: 3.

## Counterfactual Mechanism & Sensitivity Analysis

A different denominator would have reproduced each printed value, but no single denominator reproduces the paired values. For control boys, only a denominator of 550 gives 49.6 (273/550 = 49.636). At 550 the control girls would print 50.5 (278/550 = 50.545), not 50.4, so the pair cannot share one denominator. For control girls, only 552 gives 50.4 (278/552 = 50.362), and at 552 the boys print 49.5. For birth year 2003-2004, any denominator from 548 to 552 gives 10.0, but each of those denominators misprints the other three control year cells (for example 130/550 = 23.6 against the printed 23.5). The block denominator of 553 reproduces those three cells exactly. No alternative denominator is stated in the paper, and the paper does not mention any exclusion that would give 550 or 552 for the control group.

The sensitivity threshold for these rows is the kernel tolerance of one half unit at one decimal, which is 0.05 percentage points. Each sealed miss is 0.054 points, about 0.004 points beyond that threshold. Each miss would be cleared only if the printed value were 49.5, 50.5 or 9.9 respectively, which are the values the counts give at the printed block denominators.

The three misses do not enter the regression models. Table 1 is descriptive and the phthalate odds ratios in Table 3 were not recomputed from the counts.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested for each sealed row. The first is a different denominator, addressed in the counterfactual section above. The second is a rounding convention. Half-up and half-even rounding give the same result for every sealed row, so the choice of convention does not explain the misses in a single rounding step. Rounding twice does: first to two decimals (49.55, 50.45 and 9.95) and then to one decimal with half-to-even rounding gives 49.6, 50.4 and 10.0, the three printed values. That is a plausible benign mechanism, but the paper does not state it and the results are still not the correctly rounded percentages. The third is a missing-count explanation: the printed missing counts (2 for control sex, 0 for control birth year) reconcile the block totals to the printed Total N of 553, and no printed denominator gives the printed percentages.

The following statements were compared with printed values but were not sealed, because the printed numbers do not allow a deterministic recomputation. First, Table 2 reports 297 cases and 552 controls with phthalate measures, while Table 1 prints 553 controls. The Methods exclude one control for unusually low values and two participants for a missing single metabolite, and do not state the group of the two. The control count therefore cannot be reconciled from the printed text. Second, Table 3 prints subgroup sizes of 458 boys and 344 girls (802 combined). These are smaller than the Table 1 child-sex totals of 486 boys and 360 girls. The Methods describe a complete-case analysis, but no covariate-complete count is printed, so the 44-participant difference is not explained in print. Third, the quintile odds ratio in the abstract is not in a printed table. Fourth, the Table 2 geometric means and percentiles are summary statistics of unprinted distributions and have no kernel mode. Fifth, the Table 4 natural direct and indirect effects depend on unprinted mediator-model parameters. Sixth, the Bayesian credible intervals in Table 3 are posterior quantities and are not tested as frequentist intervals.

## Limitations & Scope of Verdict

The verdict covers the printed percentages and counts of Table 1 and the text comparisons described above. It does not cover the regression results, the credible intervals, the mediation estimates, or the supplementary tables, which were not downloaded. The three sealed rows are rounding-scale misses of 0.054 percentage points in descriptive percentages. They are reported as findings under the anti-sycophancy threshold and are marked as not affecting the headline association. The unsealed discrepancies in sample size reconciliation (Table 2 and Table 3 counts) are listed with their printed values and the reason that no kernel check decides them. The verdict is limited to the cached JATS text and its tables, and it does not evaluate the study design or the choice of confounders.
