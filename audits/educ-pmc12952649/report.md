# Audit Report: Vaping and mental health: A cross-sectional study among university students in Bangladesh

- Work ID: `educ-pmc12952649`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0343502`
- PMCID: `PMC12952649`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12952649` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12952649&retmode=xml` (SHA-256: `7fc5cd16be6ef4b184d682ab2a7b6adb9a37f6f3d872a3820cda04cbce9f001b`)

The source is a cross-sectional survey of 1,615 undergraduate students at seven universities in Bangladesh, conducted from February to October 2024 with a web-based questionnaire. The paper reports 248 current vape users (15.4%), 144 dual users of cigarettes and vapes (8.9%), and outcomes measured with the K-10, CES-D-10 and GAD-7 scales. All checks in this bundle use the JATS full text of the paper as cached at the time of audit. Six tables are present. No figures, trial registrations or retraction notices were found by the precheck. The four supplementary files listed in the source were not downloaded, so nothing in this bundle depends on them.

## Audited Claims & Verbatim Quotes

The audited claims are the percentages printed in Tables 1 to 6, the unadjusted p values and odds ratios in Tables 4 to 6, and the percentages and interval limits quoted in the Results text and Abstract. Representative verbatim passages are listed below. Each recomputed value is derived from the printed counts.

- Table 2, smoking status block: "Never smoking (cigarettes or vaping) 1,233 (76.4)"; the block sums to 1,615.
- Table 2, smoking pattern block: "Quit smoking >1year ago 16 (0.9)"; the block sums to 1,615.
- Table 3, current vape users and dual users: "Depression (score 10–30) 151 (60.8)" and "Depression (score 10–30) 92 (63.8)"; the column sums are 248 and 144.
- Results: "More than half of the participants (54.0%) were from two private universities." Table 1 prints 870 (53.9) for private university students.
- Results: "more than half (53.0%) exhibited depression." Table 1 prints 858 (53.1) for the depression category.
- Table 6, female row: "Female 672 (94.3) 41 (5.8) 0.23 0.16–3.33"; the unadjusted interval is printed as 0.16 to 3.33 for an odds ratio of 0.23.
- Table 5, daily drug row: "Daily drug (Occasionally + daily) 11 (18.6) 48 (81.4) 55.54 27.93–110.44 5.74 2.13 - 15.48"; the Results text prints 2.13–15.4 for the same adjusted estimate.

## Deterministic Forensic Verification

The percentage checks recompute each printed percentage as count divided by the block or row sum printed in the same table, then compare it with the printed value at the printed number of decimals under half-up and half-even rounding. The kernel used is the contingency check. Across the six tables, 280 printed percentages were examined. 258 of them were bound to the kernel, and 233 of those reproduced while 25 did not. The remaining 22 percentages, in Tables 5 and 6, have row sums above 1,000 (derived). The kernel's sum binding cannot read the thousands separator, so these were recomputed by hand from the printed counts and reproduce (derived), but they are not bound to a sealed check. In total, 255 of the 280 reproduce and 25 do not (derived). The passing values were sealed as one clean check per table. Each failing value was sealed as its own finding.

Six percentages in the Results text that have a printed count and denominator were also run; 6 did not reproduce and 10 did. Unadjusted block p values were run through the contingency kernel using the 2 x 2 counts of each block: 46 blocks were run, 42 reproduced at the printed decimals under a test the Methods describe, and 4 did not. Odds ratios and adjusted odds ratios with their intervals were run through the log-scale midpoint test: 82 intervals were run, 81 passed and 1 did not. One text interval limit was compared with its Table 5 value with the matched-claim check.

Every failing value is listed below. "Recomputed" and "Gap" are derived from the printed counts. Every row is outside the kernel's rounding tolerance. The last column is yes when the printed value equals the exact value truncated at the printed decimal.

| Source | Row | Printed count | Denominator | Printed % | Recomputed % | Gap (points) | Equals truncated value |
|---|---|---:|---:|---:|---:|---:|---|
| T2 | Never smoking (cigarettes or vaping) | 1,233 | 1,615 | 76.4 | 76.3467 | 0.0533 | no |
| T2 | No smoking | 1,225 | 1,615 | 75.8 | 75.8514 | 0.0514 | yes |
| T2 | Quit smoking >1year ago | 16 | 1,615 | 0.9 | 0.9907 | 0.0907 | yes |
| T2 | Without nicotine (no flavors) | 19 | 248 | 7.9 | 7.6613 | 0.2387 | no |
| T2 | ≤9 mg nicotine | 44 | 144 | 30.5 | 30.5556 | 0.0556 | yes |
| T2 | ≤12 mg nicotine | 23 | 144 | 15.9 | 15.9722 | 0.0722 | yes |
| T2 | No | 1,080 | 1,615 | 66.8 | 66.8731 | 0.0731 | yes |
| T2 | Father | 379 | 1,615 | 23.9 | 23.4675 | 0.4325 | no |
| T2 | Chest pain/ Shortness of breath | 15 | 248 | 6.1 | 6.0484 | 0.0516 | no |
| T3 | Low (score 10–15) (current vape users) | 58 | 248 | 23.3 | 23.3871 | 0.0871 | yes |
| T3 | Moderate to very high (score 16–50) (dual users) | 116 | 144 | 80.5 | 80.5556 | 0.0556 | yes |
| T3 | Depression (score 10–30) (current vape users) | 151 | 248 | 60.8 | 60.8871 | 0.0871 | yes |
| T3 | Depression (score 10–30) (dual users) | 92 | 144 | 63.8 | 63.8889 | 0.0889 | yes |
| T3 | Minimal to mild anxiety (score 0–9) (dual users) | 62 | 144 | 43.6 | 43.0556 | 0.5444 | no |
| T3 | Moderate to severe anxiety (score 10–21) (current vape users) | 143 | 248 | 57.6 | 57.6613 | 0.0613 | yes |
| T6 | 23–30 years | 102 | 537 | 18.9 | 18.9944 | 0.0944 | yes |
| T6 | Female | 672 | 713 | 94.3 | 94.2496 | 0.0504 | no |
| T6 | Private university | 124 | 776 | 15.9 | 15.9794 | 0.0794 | yes |
| T6 | Third to final year | 109 | 610 | 17.8 | 17.8689 | 0.0689 | yes |
| T6 | Medium to high-income | 753 | 911 | 82.6 | 82.6564 | 0.0564 | yes |
| T6 | With Family | 560 | 667 | 83.9 | 83.9580 | 0.0580 | yes |
| T6 | Yes | 28 | 187 | 14.9 | 14.9733 | 0.0733 | yes |
| T6 | Low (score 10–15) | 428 | 481 | 88.9 | 88.9813 | 0.0813 | yes |
| T6 | Minimal to mild anxiety (score 0–9) | 687 | 772 | 88.9 | 88.9896 | 0.0896 | yes |
| T6 | Moderate to severe anxiety (score 10–21) | 106 | 663 | 15.9 | 15.9879 | 0.0879 | yes |
| Text | share from two private universities | 870 | 1,615 | 54.0 | 53.8700 | 0.1300 | no |
| Text | depression share | 858 | 1,615 | 53.0 | 53.1269 | 0.1269 | no |
| Text | current vape users | 248 | 1,615 | 15.3 | 15.3560 | 0.0560 | yes |
| Text | dual users | 144 | 1,615 | 9.0 | 8.9164 | 0.0836 | no |
| Text | nicotine share of vape users | 144 | 248 | 58.0 | 58.0645 | 0.0645 | yes |
| Text | perceived less addictive | 402 | 1,615 | 25.0 | 24.8916 | 0.1084 | no |

Of the 31 failing percentages, 21 equal the exact value truncated (not rounded) at the printed decimal (derived). The gaps run from 0.05 to 0.54 percentage points. Under the half-unit rule of the kernel, the values with gaps of 0.1 points or less are rated tier 3 and the larger gaps tier 2.

Four unadjusted block p values do not reproduce under any of five tests: Pearson chi-square, Yates, Fisher, likelihood ratio and the Wald test of a bivariate logistic regression. The Methods describe both chi-square tests and bivariate logistic regression. All recomputed values are derived from the printed 2 x 2 counts.

| Block | Printed p | Pearson | Yates | Fisher | Likelihood ratio | Wald |
|---|---|---|---|---|---|---|
| Table 4 marital status | 0.720 | 0.7285 | 0.8340 | 0.6817 | 0.7309 | 0.7285 |
| Table 4 living status | 0.020 | 0.0255 | 0.0304 | 0.0269 | 0.0257 | 0.0259 |
| Table 6 university type | <0.001 | 0.0012 | 0.0016 | 0.0014 | 0.0011 | 0.0014 |
| Table 6 depression | 0.090 | 0.0922 | 0.1083 | 0.1026 | 0.0920 | 0.0928 |

Four other blocks miss the Pearson value but match the Wald value: Table 4 comorbidities (0.115), Table 5 university type (0.011), Table 5 living status (0.116) and Table 6 marital status (0.364). The paper does not say which test fills the column, so these are not findings. In each of the 46 blocks the decision at alpha 0.05 is unchanged.

The Table 6 female unadjusted odds ratio is printed as 0.23 with an interval of 0.16 to 3.33. The log-scale midpoint of those limits is 0.7299 (derived), far from 0.23. The log-scale midpoint of 0.16 and 0.33 is 0.2299 (derived), which rounds to the printed ratio. The other 81 intervals in Tables 4 to 6 pass the same test, so the paper's intervals are consistent with a log scale, and this interval alone is sealed. The Results text gives the adjusted upper limit for recreational drug use as 15.4, while Table 5 prints 15.48; the gap of 0.08 exceeds the combined half-units of 0.055.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a recomputation from printed counts. For each failing value the recomputed value, the implied count and the denominators that reproduce the printed value are listed in the sealed checks. For example, the printed 23.9% for 379 of 1,615 implies a count of 386 over 1,615 (derived), and the printed 76.4% for 1,233 of 1,615 differs from the exact 76.347% by 0.053 points. The count implied by the printed Father percentage differs from the printed count by seven, which is larger than rounding can explain.

Sensitivity: the corrected values keep every comparison the paper draws. The Abstract figures for dual users (80.5% against 76.6% for distress, 63.8% against 60.8% for depression, and 56.9% against 57.6% for anxiety) become 80.6% against 76.6%, 63.9% against 60.9%, and 56.9% against 57.7% (derived). The ordering and the description of anxiety as similar in both groups are unchanged. The adjusted estimates in Table 4 to 6 are not recomputed here, because the paper prints no test statistics for them.

Two structural points were tested. First, Table 5 uses row sums that total 1,377 (derived), which equals 1,615 less the 238 participants who are smokers-only, vape-only or ex-smokers in Table 2 (100 + 22 + 82 + 34, derived). The 'No' column of Table 5 sums to 1,233, which equals the never-smoking count printed in Table 2. The paper does not state this comparison group, so the denominator is not confirmed from the text and no finding is sealed on it. Second, Table 6 uses row sums that total 1,435, which equals the Table 1 count of participants without a diagnosed mental health problem; that denominator is consistent with the text.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for each failing percentage. The paper states no missing-data exclusion for any table, and its Methods do not describe any weighting. The only denominators that the printed counts and the paper support are the block sums and the overall N of 1,615, or the row sums in Tables 4 to 6. For the values listed above, the printed percentage does not reproduce over those denominators (derived). Where another denominator in the same table does reproduce a printed value, the check is still sealed, because the paper does not state that the other denominator applies.

Rounding was tested under half-up and half-even rules; both rules give the same rounded value for every sealed percentage. Truncation is not a stated rule of the paper. It matches 21 of the 31 failing values (derived), and it is recorded as a pattern only; it is not treated as a benign alternative, because the paper does not state it.

For the p values, the alternatives were the Yates-corrected chi-square, Fisher's exact test, the likelihood-ratio statistic and the logistic Wald test. None reproduces the four sealed values. Of the 42 blocks that are not sealed, 38 match the Pearson test and four match only the Wald test or the likelihood ratio.

The unadjusted odds ratios were also recomputed from the printed counts. Four rows run in the opposite direction to their counts. For a diagnosed mental health problem, 57 of 180 students with a diagnosis vaped (31.7%) against 191 of 1,435 without (13.3%), which gives an odds ratio of 3.02 for Yes against the No reference; Table 4 prints 0.33. In Table 5 the same variable gives 3.62 against the printed 0.27. Comorbidity gives 1.33 against 0.75 in Table 4, and 0.84 against 1.18 in Table 5. Each printed value is the reciprocal of the recomputed one, apart from truncated digits, so the reference category appears to be reversed (derived). This affects the Results statement that students with diagnosed mental health issues were less likely to be dual users, since the counts show 26.0% against 8.8%. The Table 5 satisfaction row prints 0.93 (0.78 to 1.11) where the counts give 0.87 (0.61 to 1.24); the printed values are the square roots, as would follow if the two groups were coded two units apart. No kernel check computes an odds ratio from counts, so these five rows are listed without sealing.

Items checked and not sealed, with the reason: (1) The Table 5 denominator of 1,377 is unstated (see the structural points above). (2) The Results text gives exclusive vape users as 6.5%; the count behind it is not printed in any table. The derived count of 104 (22 plus 82) gives 6.44% (derived), but no printed count can be bound to that figure, so the kernel cannot test it. (3) The Results state that half of the vape users used vapes occasionally (50.0%); no table reports frequency of use, so the value cannot be checked. (4) The Results text describes the diagnosed mental health problem as associated with higher odds while the printed odds ratio is 0.33; the Discussion describes 11 times higher odds among non-vapers, while the printed adjusted odds ratio of 11.43 is for vapers; and the Table 5 text says 'being male' for the AOR 0.19 row, which is the female row. These are wording and reference-category statements, and the printed numbers match the tables. (5) The Methods define depression as a score above 10 and no depression as below 10, while the tables use 10 to 30 and 0 to 9. This is a threshold wording difference, not a numeric discrepancy. (6) Adjusted p values from stepwise logistic regression cannot be recomputed from the printed figures, because no standard error or test statistic is printed.

Some printed values sit inside tolerance and are not sealed as findings. Table 1 depression (53.1%) against the Results text (53.0%) differs by 0.1 points, which equals the combined half-unit tolerance of two printed one-decimal values. The Results text value is checked separately against its exact count (858 of 1,615) and is sealed there, because that check uses the count rather than the printed table value. Table 2 current vape users (15.4%) agrees with the Abstract (15.4%); the Results value of 15.3% is sealed in the text check. Several Results percentages agree with their tables at the printed decimals and are part of the passing text check.

## Limitations & Scope of Verdict

The verdict covers only the numbers printed in the cached JATS full text. The PDF was not compared with the XML, the four supplementary files were not retrieved, and no raw survey data are available. The checks test whether printed percentages, p values and intervals reproduce from printed counts under the rounding rules stated above. They do not test whether the questionnaire, the sampling or the scale cut-offs are valid, and they do not test causal interpretation, which the paper itself describes as limited by its cross-sectional design.

Because the checks depend on the printed denominators, a denominator that the paper does not state would change a result. The Table 5 comparison group is the main example. A further limit is that the text and table comparisons were made on the values as printed; a typesetting cause for any failing value was not investigated, and the bundle does not claim one. Any value marked as not sealed in this report was not judged to be a finding on the evidence available, and each such value is listed above with its reason.


