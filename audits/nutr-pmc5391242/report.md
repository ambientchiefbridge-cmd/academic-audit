# Audit Report: APOE ε4 specific imbalance of arachidonic acid and docosahexaenoic acid in serum phospholipids identifies individuals with preclinical Mild Cognitive Impairment/Alzheimer's Disease

- Work ID: `nutr-pmc5391242`
- Track: `nutrition-epi`
- DOI: `10.18632/aging.101203`
- PMCID: `PMC5391242`
- Journal: Aging (Albany NY)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5391242, pinned by SHA-256 in `source_snapshot.json`. The study profiles serum phospholipids in 195 cognitively normal participants from a longitudinal cohort, of whom 23 converted to mild cognitive impairment or Alzheimer's disease within three years (13 APOE ε4-negative and 10 APOE ε4-positive). The audit covers the one printed table, Table 1 ("Baseline demographics of the study cohort stratified by the APOE ε4 carrier status"), which gives counts and percentages for sex, race, and fish-oil or omega-3 use, plus means with standard errors for age, education and MMSE across four groups. The lipidomic ratios in the figures and the supplementary tables were not recomputed, and the supplementary material was not retrieved.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Table 1 header and rows, quoted from the canonical source:

> (n =119) APOE ε4- MCI/AD (n = 13) APOE ε4+ control (n = 53) APOE ε4+ MCI/AD (n = 10) N (%) Female 60 (50) 6 (46) 29 (56) 2 (20) Caucasian 117 (98) 13 (100) 51(96) 10 (100) Fish oil/Omega-3 17 (14.3) 0 (0) 5 (9.4) 0 (0) Mean (± SE) Age 76.8 (0.38) 79.1 (1.0) 76.23 (0.50) 78.0 (1.3)

> MMSE 28.8 (0.13) 29.0 (0.25) 29.2 (0.15) 27.8 (0.44)* Note: * indicates p < 0.05 based on ANOVA.

The Results text states: "Among ε4 non-carriers who remained normal, 14.5% consumed fish oil or another form of an omega-3 fatty acid supplement. About 9% of control ε4 carriers consumed fish oil/omega-3 fatty acid supplements (p < 0.05, Table 1)."

The Results text also states that "The APOE ε4 allele was present in 31% of subjects who remained cognitive normal, 40% among those who converted to MCI and 50% in those who converted to AD."

## Deterministic Forensic Verification

Four kernel checks were sealed. Three are findings and one reproduces.

- chk-1, `contingency`, 11 cells (Female in three groups, all four Caucasian cells, Fish oil/Omega-3 in four groups). Each denominator is a printed header n (119, 13, 53 or 10), bound to the column header. All 11 cells reproduce at their printed precision. Verdict: `REPRODUCED_CLEAN`.
- chk-2, `contingency`, the single cell Female, APOE ε4+ control, printed 29 (56). With the printed n = 53, 29 / 53 = 54.72%, which rounds to 55%, not 56%. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`, sealed as a finding with severity tier 2 (table arithmetic). Changing the printed 56 to 55 would close the check.
- chk-3, `claim_consistency` (mode `matched`), the Results sentence "14.5% consumed fish oil" against the Table 1 cell 17 (14.3) for APOE ε4- control. Both describe the same 119 participants and the same supplement use, so the two values should agree within rounding. They differ by 0.2 points, while the allowance is 0.1. Verdict: `CLAIM_CONSISTENCY_MISMATCH`, sealed as a finding with severity tier 3 (minor rounding).

- chk-4, `contingency`, the Results statement that supplement use differed at p < 0.05. Table 1 gives 17 users of 119 ε4- controls and 5 users of 53 ε4+ controls. The Methods name chi-square for baseline differences. The chi-square p value is 0.379 (0.527 with continuity correction, Fisher 0.465). Verdict: `DECISION_P_MISMATCH`, sealed as a finding with severity tier 2.

Not sealed, with reasons:

- MMSE asterisk. The table prints no F statistic, degrees of freedom or p value, so the `nhst` kernel cannot run. From the printed means, SEs and group sizes (SD = SE x sqrt(n)), one-way ANOVA gives F(3, 191) = 3.51 and p = 0.016 (computed). The asterisk is consistent with that value, but the statistic is derived, not printed.
- Age and education means. The table prints no all-sample column, so no weighted-mean check applies.
- Abstract and text figures (31%, 40%, 50%, about 9%, and the "no baseline differences" statement). The 31% reproduces as 53 / 172 = 30.8%. The 40% and 50% figures are not in Table 1; 6 of 15 and 4 of 8 are integers that sum to the printed 10 ε4+ MCI/AD participants. "About 9%" matches 5 / 53 = 9.4%. The "no baseline differences" statement cites tests whose outputs are not printed.

Totals: 4 checks sealed (1 reproduced, 3 findings). Of the 12 percentage cells in Table 1, 11 are in chk-1 and 1 is in chk-2. One mean row (MMSE) and two further mean rows were not checked: the MMSE row was not sealed, and the age and education rows have no combined column.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the printed table, the recomputation and the verdict. All values below were computed from printed counts and group sizes.

For chk-2, no integer count gives 56% with n = 53: 29 gives 54.7% and 30 gives 56.6%. The printed 56% is reproduced by 29 of 52 (55.8%), so the implied denominator is 52, not the printed 53. The paper does not state an excluded or missing participant for this group. Rerunning the kernel with 52 would clear the printed value, but a missing-sex explanation is not stated in the paper and does not match a footnote, so the check stays a finding. The rerun with n = 53 and a one-digit change to 55 is the other reading that closes the check.

For chk-3, the text value 14.5% equals 17 / 117 = 14.53%. The 117 is the printed count of Caucasian participants in the same column (117 of 119). The paper does not state that the sentence uses that subset. Over the printed n of 119 the value is 14.3%. Rerunning the matched comparison with 117 as the denominator would clear it, but the paper does not state that denominator, so the finding is sealed as printed.

For chk-4, the sentence does not name its comparison, so every reading of the printed counts was run. All four groups together give chi-square p = 0.243. All 172 controls against all 23 converters give 0.069 (Fisher 0.082). No reading gives a two-sided p below 0.05. With 17 of 119 users among non-carriers held fixed, the carrier controls would need 2 users or fewer for the uncorrected chi-square p to fall below 0.05, against the printed 5.

The MMSE asterisk was tested by hand under the stated summary-statistic assumptions. Rerunning ANOVA with SD = SE x sqrt(n) gives p = 0.016, which supports the printed asterisk. This result depends on the SE-to-SD conversion, which is why it is not sealed.

## Falsification Checks & Alternative Explanations

The findings sit in descriptive baseline values, but chk-2 cannot be placed on the headline from the printed material alone. The Methods state that the Cox regressions include gender as a covariate, so the female share describes a covariate in the analysis. The printed table does not show whether the individual-level data behind the 56% figure are the data that entered those models, so chk-2 is recorded with `headline_finding_impact` set to `unclear`. The fish-oil figure in chk-3 describes a supplement-use exposure that is discussed alongside the lipid ratios. The lipid analyses were not recomputed here, so chk-3 is recorded as `does_not_affect_headline` with that scope stated, and the proof-level value is `unclear`. The p value in chk-4 describes who used supplements, not the lipid ratios of users, so it is recorded as `does_not_affect_headline`.

The paper's Methods name Student's t-test and chi-square tests for baseline differences. No test statistics appear in Table 1 except the MMSE asterisk, so the t-test results cannot be checked. The chi-square test for supplement use can be rebuilt from the printed counts (chk-4). The note on Table 1 defines only the asterisk; it states no missing-data handling.

Two Results sentences were checked against the table and are consistent with it: none of the MCI/AD participants reported fish-oil use, which matches the printed zeros, and the group sizes sum to 195 and 23 as stated in the Abstract.

## Limitations & Scope of Verdict

The verdict covers Table 1 and two sentences in the Results text. The lipid ratios in Figure 1 and the supplementary tables were not recomputed. The supplementary material was not retrieved, so no check depends on it.

The time point for the text sentence in chk-3 is not stated in the paper. The check matches it to baseline because Table 1 is titled as baseline demographics and the text cites Table 1 for these comparisons. If the sentence refers to a different time point, the comparison would not be like-for-like and the finding would not stand.

Two findings are small: one percentage is off by 1.3 points against the printed n of 53, and one text value is off by 0.2 points. The third is a stated significance level that the printed counts do not support. None depends on information outside the paper's printed tables and text, apart from the stated time point in chk-3.

The verdict makes no statement about why these values differ. It reports only that the printed values do not reproduce from the printed counts and group sizes under the kernel's rounding rules.
