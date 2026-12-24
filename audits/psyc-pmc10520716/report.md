# Audit Report: A multimodal dialog approach to mental state characterization in clinically depressed, anxious, and suicidal populations

- Work ID: `psyc-pmc10520716`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2023.1135469`
- PMCID: `PMC10520716`
- Journal: Frontiers in psychology (2023)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC10520716, retrieved and hashed as recorded in `source_snapshot.json`. The study reports a machine-learning feasibility analysis of a cloud-based multimodal dialog agent. Its Methods state that 68 participants enrolled between October 2021 and April 2022 and provided 73 sessions. Table 1 gives participant and session counts by sex and race, with the number of case sessions screening positive on the PHQ-9 (depression), GAD-7 (anxiety) and C-SSRS (suicide risk) instruments. Three authors are full-time employees of the funder, Clarigent Health, and the paper discloses this. Supplementary Table 1, which describes control participants, was not retrieved and was not checked. The reference-integrity lookup returned HTTP 429 during precheck, so citation integrity was not tested.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 1. The Methods sentence "Sixty-eight participants enrolled in the study between October 2021 and April 2022, providing a total of 73 sessions." fixes the two denominators used: 68 participants and 73 sessions. Footnote 5 states that one of the 68 participants did not specify sex at birth and that this participant's session was excluded from the speech and facial analysis. The count row of Table 1 prints "15 (20.6%)" for PHQ-9 case sessions. The Abstract repeats the same value, so the 20.6% figure appears in three places in the paper. The classifier AUC values in Table 6 were read but not recomputed; the scope section explains why.

## Deterministic Forensic Verification

Eight `contingency` checks were run on Table 1. Together they cover the count row, the three sex rows and the four race rows, across the five columns (participants, sessions, PHQ-9, GAD-7 and C-SSRS). That is 8 printed rows and 35 printed percentages, with 10 column totals checked. Rows run: 8 printed rows, in 8 checks. Rows sealed: all 8 checks, which are chk-1 through chk-8 in `proof.json`. Five checks reproduce cleanly and three are sealed as findings.

Sibling variables were run on the same footing. The sex split and the race split were each checked against every column total they print. Every column sum closes. Each printed percentage was compared with its exact value at the printed precision. Three printed cells do not reproduce:

1. Sex split, GAD-7 female cell, "15 (20.6%)". Exact value 15/73 = 20.548%, which rounds to 20.5%. Sealed as chk-2.
2. Race split, sessions column, Asian row, "5 (6.9%)". Exact value 5/73 = 6.849%, which rounds to 6.8%. Sealed as chk-4.
3. Count row, PHQ-9 cell, "15 (20.6%)". The same arithmetic as item 1. Sealed as chk-8.

Each miss is one last digit away from the value its count gives. Both 20.6% and 6.9% lie just beyond the rounding boundary: 15/73 falls 0.002 percentage points short of 20.55%, and 5/73 falls 0.0007 points short of 6.85%. No integer denominator reproduces 20.6% with a count of 15. The only integer denominator that reproduces 6.9% with a count of 5 is 72. That value is excluded because the paper states 73 sessions, and every other cell in that column reproduces at 73. For example, 54 sessions printed as 74% would print as 75.0% at 72.

The five clean checks are chk-1 (sex split, participant and session columns, six percentages), chk-3 (sex split, C-SSRS column, three percentages), chk-5 (race split, PHQ-9 column, three percentages), chk-6 (race split, GAD-7 column, three percentages) and chk-7 (race split, C-SSRS column, three percentages). Each is a column-sum reconciliation whose printed percentages reproduce, so each is substantive. Five substantive clean checks are present, which exceeds the two required for REPRODUCED_CLEAN, but the paper's overall verdict is FINDING_CONFIRMED because of the three sealed misses.

Cells printed as a dash were left out of the contingency tables rather than entered as zero. The binding gate cannot bind a dash to a numeric zero. The dashes contribute nothing to any column sum, so the sums are unchanged. The sex split for PHQ-9 and GAD-7 therefore has two rows, and the race splits for each case column have the rows that print a number.

Not sealed, with the reason for each:
- Pearson correlations in the Results text (r = 0.268 with p = 0.025; r = -0.346 with p = 0.003; r = -0.320 with p = 0.007). The sample size for these correlations is not stated. Two-sided p values for N = 68 are 0.027, 0.004 and 0.008. For N = 73 they are 0.022, 0.003 and 0.006. Neither N reproduces all three printed values, but because N is unstated the test cannot be bound deterministically, so none of the three is sealed.
- Table 6 AUC values with 95% confidence intervals. The interval method (cross-validation pooling or resampling) is not stated, so the intervals cannot be recomputed. Only containment of each point estimate was read, which is not substantive.
- Table 1 mean age, interview length and word count. No subgroup means are printed, so no conservation check applies.
- The statement that five participants completed a second session (68 + 5 = 73). This is a count identity and is not substantive by itself.

Values used: all Table 1 counts, percentages and totals are printed values. The denominators 68 and 73 are printed. Percentages recomputed from counts are derived. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 1 counts through the exact-rounding comparison to the sealed results. The kernel compares each printed percentage with the exact value rounded at the printed precision. Under that comparison, chk-2 and chk-8 would reproduce at 20.5% and chk-4 would reproduce at 6.8%. Each of those is a one-digit change to the printed value, and the counts themselves are unchanged.

Sensitivity. Alternative denominators were run for the 20.6% cell: 68, 72 and 74. They give 22.1%, 20.8% and 20.3%, so none reproduces the printed value. For the 6.9% cell, 68 gives 7.4% and 72 gives 6.9%. The 72 rerun is recorded here but does not clear the check, for the reason given in the verification section.

The kernel tests exact rounding at the printed precision, so all three misses are flagged. A reading in which a row flags only when the values differ by more than twice the half-unit (0.1 percentage points) would not flag them, because both differences are about 0.05 points. The sealed checks follow the kernel and the uniform finding threshold, and they are classed as tier 3 minor rounding with no effect on the headline.

## Falsification Checks & Alternative Explanations

Footnote 5 explains the single participant with unspecified sex, which accounts for the "Prefer not to answer" row. It does not explain any of the three percentage misses. No footnote gives a different denominator for these cells, and the text uses 73 sessions throughout.

The alternative of a different denominator was tested for each miss, as described above. The alternative of a different count was not needed, because each count is consistent with its column total and with its sibling percentages. The misses do not change any count, any column total, or any comparison in the Results.

The headline finding is limited to descriptive Table 1 percentages. The classifier results (Tables 5 to 7) do not use these percentages, and the paper's conclusions about AUC and feature selection do not depend on them. The impact is therefore recorded as does_not_affect_headline.

## Limitations & Scope of Verdict

The verdict covers Table 1 only. The Table 6 classifier AUCs, the Table 7 effect sizes, the Results correlations and the feature-selection procedure were not recomputed, because their methods (interval construction, sample size for the correlations and cross-validation details) are not fully stated in the text. The supplementary control-participant table was not retrieved. The software link in the data-deposit field points to the rpy2 library repository, which is a third-party tool. It does not provide the study data or analysis code, so no code re-execution was attempted.

The three sealed checks are minor rounding findings. The five clean checks are substantive descriptive reconciliations. The verdict is neutral and limited to what the printed numbers reproduce. It does not characterize the study's machine-learning conclusions, which were not recomputed.
