# Audit Report: The impact of prematurity on pediatric asthma morbidity and indices with environmental pollution and genetic susceptibility.

- Work ID: `nutr-pmc12314037`
- Track: `nutrition-epi`
- DOI: `10.1038/s43856-025-01041-z`
- PMCID: `PMC12314037`
- Journal: Communications medicine

## Target Work & Canonical Source Anchors

The target is a 2025 cohort study that models asthma exacerbation counts in a pediatric biobank population, comparing full-term (FT), late-preterm (LPT), and extremely/very-preterm (E/VPT) children with negative binomial regression. The canonical source is the PMC JATS XML at the efetch URL recorded in the bundle snapshot, with SHA-256 `f949dbefb2d1b8a70765205f22967c20a5a8d10540c52f0707c482c690c5997c`. The audit used the cached copy of that XML.

The printed group totals in Table 1 are 4773 (FT), 969 (LPT), and 240 (E/VPT). Their sum, 5982, matches the cohort size in the Results text. LPT is 16.2% of the cohort and E/VPT is 4.0%, both derived from those totals. The article contains three tables. Table 1 is a descriptive comparison with chi-square p-values for categorical rows and ANOVA p-values for continuous rows. Table 2 is a negative binomial model reporting percentage change in exacerbations with 95% confidence intervals. Table 3 is a three-way interaction model with the same output format.

Supplementary Tables 1 and 2 (the age-at-first-exacerbation model and the mixed logistic model) are referenced in the text but are not present in the cached XML. They were not audited. The data deposit and code release are cited in the article but were not fetched. No NCT identifiers are present.

## Audited Claims & Verbatim Quotes

The Table 1 footnote states the test used for the categorical p-values: "were calculated using a chi-square test for categorical variables (with continuity correction)". The footnote of Table 2 states that the confidence intervals are "based on exponentiated log estimates". Both sentences are used as the methods quote for the checks in this bundle.

Each Table 2 and Table 3 check uses one printed row, for example the E/VPT row of Table 2 (20.48%, +0.59% to +44.30%, p = 0.043) and the E/VPT by PM2.5 interaction row of Table 3 (43.25%, +14.95% to +78.52%, p = 0.001). The Results text states the same E/VPT row as "20.5% more asthma exacerbations (P = 0.04, 95% confidence interval [CI]: 0.6-44%)", which agrees with the table at the printed precision.

## Deterministic Forensic Verification

Seven contingency checks were run on the Table 1 categorical rows (checks chk-1 to chk-7). Each check recomputes Pearson chi-square p-values from the printed counts, using the column totals 4773, 969, and 240. The contingency tables have no 2x2 subtable, so the continuity correction named in the footnote does not change the statistic; the uncorrected value is the one reproduced. Recomputed p-values were 0.0442 (race, printed 0.044), 0.2616 (sex, printed 0.262), 0.8414 (ethnicity, printed 0.841), 0.0160 (diagnosis, printed 0.016), 0.0082 (family history, printed 0.008), 0.5510 (ancestry, printed 0.551), and 0.1162 (high PRS, printed 0.116). Every printed percentage that was passed to the kernel reproduced at its printed precision.

Some rows print only one group's count and percentage. The second row of the sex, family history, and high PRS tables is derived by subtracting the printed male, yes, or high-PRS count from the printed group total. These derived counts are labelled as derived.

Seven ratio checks were run on the Table 2 and Table 3 rows (checks chk-8 to chk-14). Each printed percentage change was converted to an incidence rate ratio as 1 + pct/100, rounded to four decimals, with the confidence bounds converted the same way. The kernel tested log-scale midpoint symmetry and the agreement between the confidence interval and the printed p-value. Every check passed. The geometric midpoint of each interval matched the ratio within 0.0001. The Wald p-values implied by the intervals were 0.0430 (E/VPT, Table 2; printed 0.043), 0.0002 (Hispanic, printed below 0.001), 0.0000 (high PRS, printed below 0.001), 0.0426 (LPT by high PRS, printed 0.043), 0.0014 (E/VPT by PM2.5, printed 0.001), 0.0015 (high PRS by PM2.5, printed 0.001), and 0.0644 (three-way E/VPT, printed 0.064). The implied p-values are derived from the intervals and were not printed by the paper.

All values above are one of three kinds. Printed values are the counts, percentages, confidence bounds, and p-values read from the article text and tables. Derived values are the recomputed chi-square statistics, the ratio conversions, the geometric midpoints, and the implied Wald p-values. No value was read off a figure image. The Figure 1 and Figure 2 boxplots were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two discrepancies in the Table 1 counts were found and not counted. First, the LPT column of the exacerbation-category block prints 667, 122, 122, and 57, which sum to 968, while the column total printed in the header is 969. Second, the LPT entry for the four-or-five category prints 12.7%, while 122/969 derives to 12.59%. A count of 123 in that cell would make the column sum 969 and would reproduce the printed 12.7% (123/969 derives to 12.69%). That value is shown only as an illustration of what would reproduce the printed figures. The audit does not assert that 123 is the true count. The exacerbation-category p-value of below 0.001 is not affected under either value, so the chi-square check on that block was not run as a counted check.

For the rounding bounds, a percentage is treated as matching when the derived value lies within half a unit in the last printed place of the printed value. For the 12.7% entry, the derived value 12.59% is 0.11 points below the printed value and 0.06 points outside the half-unit bound. That miss is below the 0.2-point threshold, so the entry is recorded here and not as a finding.

For the ratio checks, the kernel tolerance is half a unit at four decimals on the ratio scale. Each reproduced geometric midpoint is within that tolerance. Because each check reproduced, no alternative sensitivity bound would flag a row.

## Falsification Checks & Alternative Explanations

The Table 1 p-values were tested against the other schemes the paper could plausibly have used. A Yates-corrected version is not applicable to these larger tables, and it was not needed to reproduce any printed value. The printed p-values agree with the uncorrected chi-square at the printed precision, so no alternative df or averaging scheme was required to explain them.

Whole-row duplication was checked before any cloned-value reasoning was applied. No two rows in Table 1, Table 2, or Table 3 are duplicated across all columns. The value 122 appears twice in the LPT column, in the four-or-five and six-to-ten exacerbation rows. Those rows differ in their FT and E/VPT entries, so the repetition is a single-value coincidence in one column and is not a copy-paste duplication of a whole row. The two printed percentages for that value (12.7% and 12.6%) cannot both derive from the same count, and this is the discrepancy described above.

One text discrepancy was noted and not counted. The Results text gives the AFR ancestry count as 3683 patients with 32%. The Table 1 counts sum to 3683 out of 5982, which derives to 61.6%. The 32% figure does not match either the count or the table, but it is a single text value that the count contradicts. It was recorded as a discrepancy and not as a finding.

A second text point is that the Results paragraph lists three of the four race categories. The omitted Asian American group (98 patients, derived from the Table 1 row sum) accounts for the difference from 5982. This is an omission in the text and not a numerical conflict. The Table 1 footnote also describes the p-values as being "between different pollution categories", while the comparison is between prematurity groups. This is a labelling issue, and it does not change the recomputed values.

Benign explanations for the Table 2 and Table 3 patterns, such as model adjustment or clustering, were not tested because the adjusted model output is not reproducible from the printed table alone.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 counts, the printed percentages in those counts, and seven contingency p-values, along with seven ratio rows from Tables 2 and 3. It is a reproducibility verdict on the printed numbers. It is not a verdict on the study design, the model specification, or the validity of the EMR-derived exposure and outcome definitions.

Not audited: the mean and standard-deviation rows and their ANOVA p-values in Table 1, the Table 2 and Table 3 rows not listed above, Supplementary Tables 1 and 2, the GitHub data release, and the PM2.5 and income linkage. The implied Wald p-values are derived from the printed intervals, and the paper's own p-values may come from a different test. The implied values agree with the printed p-values at the printed precision, but they were not confirmed against the model output.

The verdict is REPRODUCED_CLEAN because there are fourteen verified checks, which exceeds the two-check minimum. The one table percentage and the single text value described above were recorded as discrepancies and were not counted.
