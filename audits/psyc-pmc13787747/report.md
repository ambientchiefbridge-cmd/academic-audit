# Audit Report: Environmental Context and Reporting Completeness of Event-Based Ecological Momentary Assessment in Cigarette and Cannabis Use.

- Work ID: `psyc-pmc13787747`
- Track: `psych-behavior`
- DOI: `10.1111/dar.70267`
- PMCID: `PMC13787747`
- Journal: Drug and alcohol review

## Target Work & Canonical Source Anchors

- `pmc_pmc13787747` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13787747&retmode=xml` (SHA-256: `0dc1d34aca5874d57232364a88ba72bc8dab2e8ddb674c942b1fe8eceffae3e2`)

The target is a 2026 study of event-based ecological momentary assessment (EMA) in young adults who smoke cigarettes and use cannabis. The abstract reports 34 participants and 730 participant days. Each participant day is classified by whether the EMA count of use events was lower than, equal to, or higher than the same-day daily diary count (EMA-Low, Match, EMA-High), and the same days are classified against the participant's baseline use. Table 1 prints counts and percentages for these classes. Table 2 prints Bayesian multinomial odds ratios with 95% credible intervals (CrI) for the primary dataset.

The Supporting Information (Tables SA1 to SA4 and the analytic code) was not retrieved. The validation dataset of 118 participants is therefore not checked here. The audit covers the PMC full-text XML of the article as cached at the source anchor above.

## Audited Claims & Verbatim Quotes

The denominator sentence in the Abstract (Methods) reads: "We analysed 30 days of GPS-enabled EMA and daily diary data from 34 young adults in California (730 participant days)." The Results text gives the Table 1 cannabis reporting-completeness figures as: "For cannabis use, 37.9% of days showed agreement, 51.9% showed lower EMA reports compared to the daily diary, and 10.2% showed higher EMA reports." The same 10.2% appears in Table 1 (cannabis, EMA-High row, 74 days), and the text and table agree with each other.

The Methods also state that the primary dataset is 34 participants: "Among these 37 participants, 3 did not report their home locations (information needed for the analysis), resulting in n = 34 participants included in the current manuscript." The Table 1 sex, race, education and waking blocks each sum to 34, which matches this statement.

The text sentence "On most EMA-Low days, EMA counts were below baseline for cigarettes 97.3% and cannabis 90.2%" matches the Table 1 EMA-Low-days cells (256 of 263 and 342 of 379), which were recomputed and reproduce.

Each claim above was compared with its source table by hand. The two numbers that do not reproduce from the printed counts are the Table 1 cells quoted in the next section.

## Deterministic Forensic Verification

Scope of the kernel run: all 56 percentage cells printed in Table 1 were recomputed as count divided by the block denominator and compared with the printed one-decimal value. The 20 blocks are the exposure block, the gender, race/ethnicity, education and two waking blocks, the two reporting-completeness blocks, and the six EMA-versus-baseline and six daily-diary-versus-baseline blocks split by product and discrepancy group. Every block was tested on its own sum. The block denominators are 730 (exposure and reporting completeness, from the abstract), 34 (demographic and waking blocks, from the abstract), and 263, 379, 411, 277, 56 and 74 (the EMA-Low, Match and EMA-High counts printed in the reporting-completeness block). All 20 blocks sum exactly to their denominators.

Checks sealed: 22 `contingency` checks in `reported_percentages` mode. Twenty checks are REPRODUCED_CLEAN. Two are sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY, because the percentage fails at its printed precision:

- Table 1, reporting completeness, cannabis EMA-High row: printed count 74, denominator 730, printed 10.2. The exact value is 74 / 730 = 10.137, which rounds to 10.1 at one decimal. The difference from the printed value is 0.063 points, which is outside the half-unit rounding tolerance of 0.05.
- Table 1, daily diary versus baseline, cannabis EMA-High days, more-than-baseline row: printed count 23, denominator 74, printed 31.0. The exact value is 23 / 74 = 31.081, which rounds to 31.1. The difference is 0.081 points, outside the half-unit tolerance of 0.05.

Rows run: 56 percentage cells. Rows that reproduce under half-up rounding: 54. Rows sealed as failing: 2. Both failing values are the same block family (cannabis EMA-High) and each sits in its own check, so the passing rows of those two blocks are sealed separately in one check each.

Rows near a rounding threshold (within 0.005 points of the x.x5 boundary). All seven reproduce under half-up rounding, so they are listed and not flagged: cannabis reporting, Match days, 277 (37.9; exact 37.945); cigarette Match days, 322 (78.3; exact 78.346); cannabis Match days, 204 (73.6; exact 73.646); cannabis Match days, 32 (11.6; exact 11.552); cannabis EMA-Low days, 18 (4.7; exact 4.749); cigarette EMA-Low diary, 53 (20.2; exact 20.152); and cannabis EMA-High diary, 3 (4.1; exact 4.054).

Table 2 (40 odds ratios with 95% CrI): no kernel mode tests a Bayesian credible interval, so these cells were not sealed. Each estimate lies inside its own CrI (40 of 40). The significance arrows agree with the CrI containment of 1.0 in all 40 cells (18 cells have a CrI that excludes 1). The odds ratios quoted in the Results text (1.55, 10.03, 11.88, 1.74, 2.37, 0.24, 2.18, 0.91, 1.28, 2.42, 2.51, 1.60, 3.27, 0.22, 1.87, 3.95, 0.08, 0.36) match the Table 2 values and intervals, compared by hand. None of this is a kernel-substantive check.

Leads from the precheck pass: the count/percentage lead flagged six cannabis cells in the Total column. Recomputed on the stated denominators, four of them reproduce (379, 277, 48 and 3) and two miss (74 and 23), which are the two sealed findings. No estimate-versus-CI lead was raised.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed 10.2 against 74 / 730 = 10.137 (exact). The printed-precision band for 10.2 is 10.15 to 10.25. A count out of 730 would need to lie between 74.10 and 74.82 to round to 10.2, and no whole number does. The value 10.2 is reproduced only when the denominator is between 722 and 729 (74 / 729 = 10.151 is the closest), so the printed value implies a denominator of 722 to 729 and not the 730 that the block sums to and that the abstract gives.

Printed 31.0 against 23 / 74 = 31.081 (exact). The printed-precision band for 31.0 is 30.95 to 31.05. A count out of 74 would need to lie between 22.90 and 22.98 to round to 31.0, and no whole number does. No whole denominator near 74 gives 31.0 from a count of 23, because 23 / N falls in the band only for N between 74.08 and 74.31. The printed value therefore implies no integer count and no integer denominator in the neighbourhood of the printed block. The closest printed-consistent value from the printed count is 31.1.

Both rounding bounds were computed from the printed decimals; they were not asserted. Every value in this section is either printed in the paper (74, 730, 23, 74, 10.2, 31.0) or derived from them by the arithmetic above.

## Falsification Checks & Alternative Explanations

Benign alternative for the 10.2 cell, denominator: the block counts 379, 277 and 74 sum to 730, the abstract states 730 participant days, and the cigarette block on the same days also sums to 730. No footnote states a missing-day exclusion. The implied denominators 722 to 729 are therefore excluded by the paper's own counts and are not used to clear the row.

Benign alternative for the 31.0 cell, denominator and count: the diary rows 48, 3 and 23 sum to 74, the EMA-High day count printed in the reporting-completeness block. No denominator near 74 reproduces 31.0 from the count 23, so no alternative denominator clears the row.

Benign alternative, rounding scheme: truncation rather than half-up rounding would reproduce 31.0 (31.081 truncates to 31.0). It would not reproduce the other printed values in the same block, since 48 / 74 = 64.86 would truncate to 64.8 (printed 64.9) and 3 / 74 = 4.05 would truncate to 4.0 (printed 4.1). Across all 56 printed cells, truncation reproduces 36 and half-up rounding reproduces 54. The printed values therefore follow half-up rounding, and truncation is not the table's scheme. Truncation does not clear the 10.2 cell either, since 74 / 730 truncates to 10.1.

Benign alternative, forcing each block to 100.0: the printed cannabis shares 51.9 + 37.9 + 10.2 and 64.9 + 4.1 + 31.0 each add to exactly 100.0, while correct rounding gives 99.9 and 100.1. An adjustment of the last cell to reach 100.0 would explain both values. The paper does not state such an adjustment, and other blocks are left at 99.9 (for example 90.2 + 4.7 + 5.0), so it is not a rule of the table.

Benign alternative, another test or correction: the percentages are descriptive counts with no test, p value or correction printed, so no multiple-testing correction applies.

Sibling-variable run: the same percentage check was run on every sibling block in Table 1 (exposure, gender, race/ethnicity, education, both waking blocks, both reporting blocks, and the twelve EMA and diary blocks). The only failures are the two cells above.

Alternative explanations for the two 0.1-point differences that the paper does not rule out: a transcription error in the printed value, a rounding step applied to an unrounded count upstream of the table, or a different day classification for the cannabis block. These cannot be distinguished from the printed numbers. The printed counts themselves are internally consistent in every block, so the discrepancy sits in the printed percentage, not in a count.

## Limitations & Scope of Verdict

This verdict covers the descriptive counts and percentages printed in Table 1 and the arithmetic in the text that repeats them. It does not cover Table 2 or the Bayesian model, because a credible interval cannot be recomputed from printed summaries. The Supporting Information, including the validation dataset (Tables SA1 and SA2), GPS coverage (SA3), and the directional stratification (SA4), was not retrieved, and the analytic code was not run. Figure 1 illustrates one participant day and was not evaluated.

The two findings are 0.1-point differences in printed percentages. Neither changes a count, a sample size, or an odds ratio. The headline finding of the paper, a positive association between activity-space social vulnerability and EMA-Low reporting, rests on Table 2 and is not affected by these two cells. The impact is therefore recorded as does_not_affect_headline, severity tier 3 (minor rounding).

No prior retraction, correction notice or public scrutiny was flagged for this article in the precheck output.
