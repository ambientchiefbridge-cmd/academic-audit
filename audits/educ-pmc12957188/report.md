# Audit Report: Reducing academic cheating through growth mindset: an intervention study and a mechanism analysis

- Work ID: `educ-pmc12957188`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1684354`
- PMCID: `PMC12957188`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target reports two linked studies. Study 1 is a randomized intervention with 120 university students, 60 per arm, that tests whether a single-session growth-mindset intervention changes growth mindset and later exam cheating. Study 2 is a cross-sectional survey of 475 students retained from 489 recruited after 14 exclusions. It tests whether growth mindset relates to exam cheating through a mindset meaning system composite. The canonical source is the PMC JATS record listed below. Verification used the JATS full text, the printed table blocks and the body text. The supplementary materials and the raw data were not downloaded, and the figures were not read as image data.

- `pmc_pmc12957188` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12957188&retmode=xml` (SHA-256: `5364454cfa986d7772195281e5a23ce6291765a2975a0ef17955bba7d075e290`)

## Audited Claims & Verbatim Quotes

The audit covered six groups of printed claims. The first group is the Study 1 baseline equivalence statement, which reports that the two arms did not differ on gender, age or grade. The printed table gives the counts and p values, and the text gives the test statistics. The second group is the Study 1 manipulation check, which reports main effects of time and group, an interaction, and a simple effect after the intervention. The third group is the Study 1 cheating outcomes: a chi-square on cheating occurrence and a t test on cheating magnitude with a Cohen's d and confidence interval. The fourth group is the Study 1 missing-data statement, a Little's test. The fifth group is the Study 2 sample composition in Table 4. The sixth group is the Study 2 correlation matrix in Table 5.

One text statement disagrees with a printed table. The Study 2 participants paragraph reads "A total of 240 participants were classified as science-track majors, and 235 as arts-track", while Table 4 prints "Science-track 243 (51.16%)" and "Arts-track 232 (48.84%)". The table percentages reproduce exactly from 243 and 232 of 475, so the text figures are the ones that do not reproduce from the table.

## Deterministic Forensic Verification

Seventeen deterministic checks were sealed. Sixteen reproduce within the printed rounding: the Table 1 gender and grade tests, the baseline age t test, the five Study 1 F tests, the cheating magnitude t test (p = 0.003 against the printed p < 0.01), the Little's test (p = 0.26), the four Table 4 blocks, and the two Table 5 correlations printed with three stars. The seventeenth is a finding: the Study 2 major count in the text (240) against Table 4 (243), a gap of 3 against an integer tolerance of 1.

The Table 3 cheating occurrence result was not sealed. The table quotation needed to bind its counts (9 of 60 and 18 of 60) carries a column label that the proof-text safety gate rejects, and the text does not print the degrees of freedom or the test variant for its chi-square. By hand, 9/60 and 18/60 give 15% and 30%, and the uncorrected Pearson statistic on these counts is 3.87 on 1 df, with p = 0.049, consistent with the printed result.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the major count is direct. If the text figures were correct, the Study 2 percentages would be 50.53% for science-track majors and 49.47% for arts-track students. The printed 51.16% and 48.84% correspond exactly to 243 and 232. Both printed pairs sum to 475, so the discrepancy is internal to the paper and not a difference in denominator. The sealed rounding tolerance for two integer counts is 1.0, and the gap is 3.

The Study 1 results are robust to the rounding bands tested. The baseline F(1,118) = 0.001 is printed with p > 0.98. At the printed value the upper-tail p is about 0.975, so the p > 0.98 statement is consistent only with a statistic near the bottom of its rounding band (about 0.0005 to 0.00063, giving p between 0.980 and 0.982). The cheating magnitude confidence interval for d = 0.56 reproduces from a noncentral t distribution with t = 3.07 on 118 df, giving roughly 0.19 to 0.92. The Study 2 power statement (0.95 for r = 0.16 at N = 475) differs from the exact calculation (0.94) by a small margin, and the power method is not stated, so the difference was not treated as a finding.

## Falsification Checks & Alternative Explanations

Rounding cannot explain the major count. Integer counts round exactly, so a three-student gap is outside any plausible printed-precision band. The text pair (240 and 235) is internally consistent with N = 475, so the discrepancy is between the text and the table rather than inside either source on its own. An earlier version of the sample would be an alternative explanation, but the paper states no such version and the table's percentages match the 243 and 232 counts exactly.

The choice of test was checked for the baseline and cheating tables. For the gender table, the uncorrected Pearson statistic reproduces the printed chi-square of 0.85, while the Yates-corrected value is 0.55. By hand, for the cheating occurrence table the Yates-corrected p is 0.080 and Fisher's exact p is 0.079, both above 0.05. The printed p < 0.05 and chi-square of 3.87 match only the uncorrected test, so that is the reading consistent with the paper.

Two printed values were examined and not sealed because the method is unstated. Table 6 reports R-squared values of 0.01, 0.17 and 0.32 beside F values of 1.02, 23.83 and 3.05. The Methods name gender, age and academic major as covariates, so the third model would have about five predictors and 469 residual degrees of freedom. On those derived values, F = 3.05 corresponds to an R-squared of about 0.03, not 0.32, while the first two models reproduce with four predictors. The model degrees of freedom are not printed, so this is reported as a derived observation and not as a sealed finding. Table 5 reports a standard deviation of 2.75 for the mindset meaning composite. The paper defines that composite as the average of five standardized items, and the standard deviation of such an average cannot exceed 1.0. The kernel has no composite-standard-deviation check, so the value was reported as an observation.

## Limitations & Scope of Verdict

The verdict covers the printed text, tables and table footnotes of the PMC full text. It does not cover the supplementary materials, the raw data (stated as available from the authors on request), or the figures, none of which were retrieved or read. The degrees of freedom for the Table 6 regression coefficients are not printed, so those t values were not sealed, and the moderation coefficient without a printed standard error was not checked. The Table 2 means and standard deviations were not sealed. The Study 2 mean age of 19.62 is consistent with the four age categories, with derived bounds of 19.55 to 19.86, but the categories are open at both ends, so the mean was not sealed.

The overall verdict is FINDING_CONFIRMED with one descriptive discrepancy: a Study 2 major count in the text that does not match Table 4. The major split is reported descriptively. The Methods also list academic major as a covariate in the mediation model. The model uses the individual data, which are not available, so whether the difference reaches Table 6 could not be checked. The sealed inferential checks on the Study 1 trial and the Study 2 correlations reproduce within printed rounding.
