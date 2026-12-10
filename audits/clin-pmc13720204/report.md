# Audit Report: SARS-CoV-2-specific monoclonal antibody AER002 in Long COVID: an exploratory randomized phase 2a mechanistic trial.

- Work ID: `clin-pmc13720204`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-026-77925-y`
- PMCID: `PMC13720204`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited work is an exploratory randomized phase 2a mechanistic trial of the SARS-CoV-2-specific monoclonal antibody AER002 in people with Long COVID, published in Nature Communications in 2026. Table 1 of the paper reports 36 participants, of whom 24 were assigned to AER002 and 12 to placebo. The paper links two ClinicalTrials.gov records, NCT04362150 and NCT05877508, and the automated precheck of the full-text record found no flagged statistical, registry, figure-reuse, or text-residue leads. All values in this audit were read from the PubMed Central JATS XML record, identified below by its source anchor and SHA-256 hash.

- `pmc_pmc13720204` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13720204&retmode=xml` (SHA-256: `5ea9b5c6a48d76ef6913db23fbb82aee780911323abd8fe4cdc269a04bd245e6`)
- `ctgov_nct04362150` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04362150` (SHA-256: `673c90d13e9d411fd9b22c8533d8f4a94f3b98c23def28524fd8a1ca019f8fda`)
- `ctgov_nct05877508` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05877508` (SHA-256: `8bd03a3d49fe84c4770ede92960936e18969d5eac34ce87f86e989476985e925`)

The registry records were cached with the checkout but are not used by any of the six checks below. Registry comparison is outside the scope of this verdict.

## Audited Claims & Verbatim Quotes

Two groups of printed values were audited. The first group is the Table 2 results for the PROMIS-29 Physical Health Summary Score (PHSS) and Mental Health Summary Score (MHSS), which the paper reports as baseline-adjusted estimated marginal means with a mean difference, a 95% confidence interval, and a p-value. The verbatim rows are: PHSS day 30, 40.7 versus 41.7, difference -1.0, CI (-5.5, 3.5), p 0.66; PHSS day 180, 41.7 versus 44.4, difference -2.7, CI (-7.2, 1.8), p 0.24; MHSS day 30, 40.3 versus 42.7, difference -2.4, CI (-7.3, 2.5), p 0.34; and MHSS day 180, 41.3 versus 43.8, difference -2.6, CI (-7.5, 2.3), p 0.30.

The second group is the Table 1 baseline characteristics. The sex-at-birth rows read Female 20 (56%), 13 (54%), 7 (58%) and Male 16 (44%), 11 (46%), 5 (42%) for the overall, AER002, and placebo columns. The race and ethnicity rows read Asian 5, 3, 2; Black or African American 1, 0, 1; Hispanic or Latino 3, 2, 1; and White 27, 19, 8. The methods statement relied upon states that linear mixed effects models were used for the primary and secondary patient reported outcomes, with an indicator for randomization group, visit, and a visit-by-randomization group interaction.

## Deterministic Forensic Verification

Checks 1 to 4 use the `nhst` kernel with a two-sided z statistic. For each row the standard error was derived from the printed confidence interval as the interval width divided by 2 times 1.959964, the z value was the mean difference divided by that standard error, and the kernel recomputed the two-sided normal p-value. The recomputed values were 0.6632 for PHSS day 30, 0.2396 for PHSS day 180, 0.3371 for MHSS day 30, and 0.2983 for MHSS day 180. Each rounds to the printed two-decimal p-value. The z value is derived here and is not printed in the paper.

Checks 5 and 6 use the `contingency` kernel on Table 1. The sex-at-birth counts (13 and 11 in the AER002 arm, 7 and 5 in the placebo arm) sum to the arm sizes 24 and 12, to the overall counts 20 and 16, and to a total of 36. The race and ethnicity counts (3, 0, 2, 19 in the AER002 arm and 2, 1, 1, 8 in the placebo arm) sum to 24 and 12 by arm and to 5, 1, 3, and 27 by category. All printed percentages for the sex rows, such as 13 of 24 as 54 percent and 7 of 12 as 58 percent, agree with the counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the p-value checks the relevant sensitivity is rounding in the printed mean differences and confidence limits. Each printed value is rounded to one decimal place, so each can move by up to 0.05 in either direction. Recomputing the p-value at all eight corner combinations of those rounding bounds gives these ranges: 0.6437 to 0.6824 for PHSS day 30, 0.2258 to 0.2537 for PHSS day 180, 0.3221 to 0.3521 for MHSS day 30, and 0.2842 to 0.3126 for MHSS day 180. The printed p-values of 0.66, 0.24, 0.34, and 0.30 each lie inside their range. The central recomputed values also round to the printed values, so the match does not depend on favorable rounding. The ranges are wide enough that these checks can detect a gross inconsistency between an interval and its p-value, but not a discrepancy of a few thousandths.

For the table-sum checks the counterfactual is any altered cell. Changing one count by a single participant would break either a row total of 24 or 12 or a column total, so the printed totals confine every cell exactly.

## Falsification Checks & Alternative Explanations

The z-based recomputation is an approximation, because the paper fits linear mixed effects models whose p-values may use a t distribution with fitted degrees of freedom. A t-based p-value would be slightly larger than the z-based value, yet the printed two-decimal values already agree with the z-based values. The approximation therefore does not hide a mismatch in these four rows. Rows where the z-based p-value differed from the printed value at the second decimal place, such as the COMPASS-31 and CNS Vital Signs rows, were excluded from the kernel checks and were not treated as findings, because the choice of reference distribution can explain differences of that size.

The methods quote confirms that the Table 2 estimates come from mixed models with a group, visit, and group-by-visit interaction, so differences between estimated marginal means are the intended quantity. The footnotes of Table 1 were read and contain no missing-data qualifier that would change the sex or race and ethnicity totals.

## Limitations & Scope of Verdict

This audit covers six printed numeric relationships in one article. It does not re-analyze participant-level data, which were not part of the reviewed source set. It does not test the trial design, the choice of outcomes, the registry records, the figures, or the supplementary proteomics and imaging analyses. The p-value checks rely on a normal approximation derived from the printed confidence intervals. The verdict of reproduced clean means only that the specific values listed above are internally consistent as printed, and it makes no claim about the correctness of any other part of the paper.
