# Audit Report: Childhood maltreatment and joint trajectories of social isolation and depression as predictors of cognitive impairment in late midlife: a prospective cohort study.

- Work ID: `psyc-pmc13420169`
- Track: `psych-behavior`
- DOI: `10.1017/s204579602610081x`
- PMCID: `PMC13420169`
- Journal: Epidemiology and psychiatric sciences

## Target Work & Canonical Source Anchors

The target is a 2026 prospective cohort study by Diego A. Díaz-Faes, Molly Maxfield and Cathy S. Widom in Epidemiology and Psychiatric Sciences. The canonical source is the PMC full-text JATS record recorded in `source_snapshot.json` (source `pmc_pmc13420169`, SHA-256 `6ada4a4cebbf73f755717b1cb2b061375aa8f904e9428dd42acddb12f748bd1b`). The study follows 1,196 participants with documented childhood maltreatment and matched controls across five interviews, from ages 29 to 47 for trajectory modelling and to age 59 for the outcome of cognitive impairment with no dementia (CIND). Trajectories were estimated with group-based trajectory modelling, and the outcome was analysed with modified Poisson regression.

The JATS record contains three tables and three figures. Table 1 gives descriptive characteristics by wave, Table 2 gives model-fit indices for the trajectory solutions, and Table 3 gives characteristics by the four trajectory groups. The regression results appear in the text and in Figure 2 and Figure 3. The audit used the numbers printed in the text and in Table 1 and Table 3 as they appear in the XML table elements. Figure values were not used as inputs to any check.

## Audited Claims & Verbatim Quotes

The audit tested the adjusted risk ratios stated in the results text, and the group shares stated in the results. The methods sentence used for every check describes the modified Poisson regression on CIND at age 59.

Printed adjusted risk ratios, each quoted from the results section: age at Interview 1 (1.029, 95% CI 1.007 to 1.051); Black non-Hispanic (1.328, 1.134 to 1.556); childhood maltreatment (1.212, 1.013 to 1.451); years of education (0.951, 0.913 to 0.991); Group 4 against Group 1 (1.415, 1.066 to 1.879); and depression at Interview 4 (1.120, 1.028 to 1.221). Each of these is a printed value from the text.

Printed group shares: Group 1 with n = 810 (67.7%), Group 2 with n = 140 (11.7%), Group 3 with n = 197 (16.5%) and Group 4 with n = 49 (4.1%), as stated in the results and in the Table 3 header.

## Deterministic Forensic Verification

Seven checks were run. Six are `table_ratio_and_subgroup` checks in the log-scale mode, which test whether the printed ratio sits at the geometric midpoint of its printed confidence interval within rounding. One is a `contingency` check that tests whether each printed group share is reachable from its count and the total of 1,196.

The six ratio checks all returned no anomalies. The derived values are:

- age at Interview 1 (per year): printed 1.029 [1.007, 1.051]; log-scale midpoint 1.02876; difference from printed value 0.00024; rounding half-step 0.0005.
- Black non-Hispanic vs White non-Hispanic: printed 1.328 [1.134, 1.556]; log-scale midpoint 1.32835; difference from printed value 0.00035; rounding half-step 0.0005.
- childhood maltreatment: printed 1.212 [1.013, 1.451]; log-scale midpoint 1.21238; difference from printed value 0.00038; rounding half-step 0.0005.
- years of education (per year): printed 0.951 [0.913, 0.991]; log-scale midpoint 0.95120; difference from printed value 0.00020; rounding half-step 0.0005.
- Group 4 vs Group 1: printed 1.415 [1.066, 1.879]; log-scale midpoint 1.41528; difference from printed value 0.00028; rounding half-step 0.0005.
- depression at Interview 4: printed 1.12 [1.028, 1.221]; log-scale midpoint 1.12035; difference from printed value 0.00035; rounding half-step 0.0005.

The group-share check returned no anomalies. The group counts sum to 1196, which matches the printed total of 1,196. The derived shares are 67.73 for Group 1, 11.71 for Group 2, 16.47 for Group 3 and 4.1 for Group 4. Each rounds to the printed one-decimal value.

Every derived number in this section was computed from the printed values using the rounding conventions described above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the figure is a log-scale midpoint. A symmetric Wald-type interval on the log scale has its ratio at the square root of the product of its bounds. A printed ratio that sits within rounding of that midpoint is consistent with a symmetric interval. Each of the six ratios sits within 0.0005 of its midpoint, as shown above, so no alternative interval construction is required to reproduce them. The check does not establish that the paper used a Wald interval, and the verdict does not depend on that assumption.

For the group shares, the counterfactual is the count that would be needed to print each share. With a denominator of 1,196, a printed 67.7 requires a count between 809.1 and 810.3 at the stated rounding, and the printed count of 810 is the only whole number inside that window. The same logic applies to the other three groups.

Table 3 is not used as a sensitivity input. Of the 72 categorical percentages in Table 3, 39 cannot be reproduced as a whole-number count over the group size printed in the header. Those cells are discussed under the falsification checks below. The derived ratios and group shares are the only values this audit relies on.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed ratios were computed on a different scale or from a different interval method. The methods state that the regression was a modified Poisson model, which yields risk ratios, and the midpoint test is symmetric under any log-scale Wald interval. The check was therefore run with the ratio kind set to risk ratio. The asymmetric-method flag was left false, which means any asymmetry beyond rounding would have been flagged. None was.

The second alternative concerns Table 3. Thirty-nine of the 72 categorical percentages in Table 3 cannot be reproduced as a whole-number count over the printed group size. Examples include the CIND row, where 66.3 percent of 140 and 81.8 percent of 49 have no integer count that rounds to the printed value. The methods state that missing data were handled with multiple imputation and that group differences in continuous variables were tested with pooled F statistics. Under multiple imputation the percentages can be averages over imputed datasets, and the valid denominator for CIND is not printed. The CIND outcome was measured at Interview 5, and Table 1 gives an interview-5 sample of 447. The group-level denominators for CIND are therefore not the group sizes in the Table 3 header. Because the denominators are not printed, these cells cannot be reproduced deterministically and are recorded as discrepancies rather than findings.

The third alternative concerns the education ANOVA. The text reports an F statistic of 20.09 with eta squared of .049. The printed statistic was pooled across imputations, and its second degrees of freedom are not printed. With a second degree of freedom of 1,192, partial eta squared is 0.0481, which rounds to .048. With 1,169 it is 0.0490, which rounds to .049. The printed value is therefore reproduced only under a second degree of freedom that the paper does not state. This is not counted as a finding.

The fourth alternative is that the standard-deviation column in Table 3 is in fact a standard-error column. The age and education rows give parenthetical values of 0.1 to 0.5 under an "M (SD)" header. Those values are about the size expected for a standard error of a mean in the printed group sizes, for example 3.6 divided by the square root of 810 is 0.13. The header and the values do not agree, and this is recorded as a labelling discrepancy. It does not affect any check.

## Limitations & Scope of Verdict

The verdict covers the seven checks listed above and nothing else. The six adjusted risk ratios were checked for internal consistency between the printed ratio and its printed interval. They were not re-estimated, because the regression data and the model code are not part of the source record. The group shares were checked against the printed total only. The audit did not test the trajectory model, the choice of groups, the imputation model, or the sensitivity analysis.

The Table 3 percentages and the education statistic could not be recomputed deterministically, because the printed values depend on multiple imputation and on degrees of freedom that the paper does not print. The data are described as available on request, and no individual-level data were available to this audit. Figure 2 and Figure 3 values were not used.

The discrepancies recorded above are not findings. They are listed so that a reader can see which printed values were not checked and why. The verdict REPRODUCED_CLEAN applies only to the seven checks. This report makes no statement about the authors or about why any value was printed as it was.
