# Audit Report: Acceptability of an extended duration vaginal ring for HIV prevention and interest in a multi-purpose ring.

- Work ID: `psyc-pmc8863232`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0263664`
- PMCID: `PMC8863232`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2022 report of acceptability and preference data from MTN-038, a Phase 1 randomized trial of a 90-day 1.4-gram tenofovir vaginal ring. The paper states that 49 participants were enrolled, that 48 completed the day-28 visit and that 48 completed the final visit (labelled Day 91/PUEV). The only canonical source is the PubMed Central JATS XML record (`pmc_pmc8863232`), retrieved from the NCBI efetch endpoint with SHA-256 `abc0059f3501db2df14bde7dc8ff473429bad3eb5dff710138552aee1aa5be5b`. Supplementary files were not downloaded and were not retrieved, so nothing in this audit depends on them.

The examined material is the three printed tables and the Results text. Table 1 lists survey items and response options without printed counts, so it contains no recomputable quantity. Table 2 reports baseline characteristics with a stated N of 49. Table 3 reports acceptability measures at Day 28 and Day 91 with a stated N of 48 at each visit.

## Audited Claims & Verbatim Quotes

Table 3 prints, for the wetness item at the final visit, the pair "Vagina was wetter 24 (50) 23 (48)", followed by "Not at all 12 (25)" and "A little/somewhat 11 (23)". The Results text states: "The most common change was increased wetness (48%, n = 23), although most were not bothered by the change (52%, n = 12)." The Results text also states: "Nearly all participants found the ring easy to use (98%, n = 47) and comfortable (96%; n = 46)." These sentences were compared with the matching Table 3 rows, and each of them reproduces from the printed counts (see the next section).

The baseline text states: "Characteristics of the 49 participants included in this analysis are described in Table 2." Its printed percentages (for example "Nearly 60% (n = 28)" and "14% (n = 7)") reproduce from the Table 2 counts over 49.

## Deterministic Forensic Verification

All printed count and percentage pairs in Table 2 (N = 49) and Table 3 (N = 48 at each visit) were recomputed. The audit ran 82 printed counts and 90 printed percentage cells, grouped into 15 contingency checks, and sealed all 15 checks. Each percentage was recomputed as count divided by denominator and rounded half-up to the printed whole number. No percentage differed from its printed value. The row totals of each sibling split were also recomputed: the wetness, dryness, odour and sex-related bother subgroups sum to their parent counts at both visits, and every partition of the 48 or 49 respondents sums to that denominator. The sibling splits were all run, and none failed.

Every value in the checks is a printed token from the JATS table. The denominators 48 and 49 are read from the table totals and table captions. No value in this report was supplied from outside the source.

Text-level values were compared with the tables where both state the same quantity. The Day 91 hygiene text (44%, n = 21 women worried about hygiene) matches Table 3 (21 (44)). The Day 91 menses text (60%, n = 18/30) matches Table 3 (18 (38) not applicable, leaving 30 respondents). The Day 91 worry text (42%, n = 20) is the complement of "Not at all" (28 of 48), so it includes the "Very much" response, which Table 3 prints separately (19 (40) plus 1 (2)). The sex-related text (33%, n = 16/49) and the Table 3 value 16 (33) with N = 48 give the same rounded percentage.

The p value printed in the text for the comparison of 20/22 with 17/26 (p = 0.05) was recomputed under both permitted tests. Fisher's exact test gives p = 0.045, which rounds to the printed 0.05. The uncorrected Pearson chi-square gives p = 0.036, and the Yates-corrected chi-square gives p = 0.080. The paper names Chi-squared or Fisher's exact test without stating which applies to each comparison, so the printed value is consistent with the stated methods and is not sealed as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No kernel check failed, so no counterfactual value is needed to explain a discrepancy. The sensitivity question for each leading item was whether a different denominator would reproduce the printed value. The text value "a little (47%, n = 23)" for worry about infection at enrollment reproduces over 49 enrolled participants (23/49 = 46.9%, rounded to 47%) and does not reproduce over 48 (23/48 = 47.9%). The enrollment denominator of 49 is stated in the text, so the value is explained and is not a finding. The text value "not bothered (52%, n = 12)" reproduces over the 23 women who reported increased wetness (12/23 = 52.2%) and does not reproduce over 48 (25.0%). The denominator is implied rather than printed, and the surrounding sentence states that the comparison is among women who noticed the change.

The text value "33% (N = 16/49)" uses 49 as the denominator, while Table 3 uses 48. Both give 33% (16/49 = 32.7%; 16/48 = 33.3%), so the percentage is the same. The value 49 is the enrolled count, and one of the 49 participants missed the final visit.

Two relative risks were recomputed from the printed counts as point estimates only. The hygiene relative risk of 1.6 (21/48 divided by 13/49) reproduces as 1.649, which rounds to the printed 1.6. The worry relative risk of 0.8 (20/48 divided by 25/49, where 25 is the enrollment count of "a little" plus "somewhat" responses) reproduces as 0.82. Their confidence intervals and p values come from generalized estimating equations with repeated measures, and the printed interval limits cannot be reproduced from the printed counts, so they are not tested here.

The abstract states that about half of participants felt the ring during sex. At the final visit 16 of 48 (33%) reported feeling the ring some, most or all of the time, and 14 answered "Don't know". Over the 34 who gave another answer, 16 is 47%, which fits "about half"; the abstract does not state this denominator. The abstract also gives n = 49 for acceptability, while Table 3 prints N = 48 at each visit. The Table 2 footnote explains this: "one participant missed the day-28 visit and another missed PUEV", so all 49 could contribute data at one visit or the other. Both statements are listed in the examination inventory as explained.

## Falsification Checks & Alternative Explanations

The methods state that categorical variables were summarized as number and percentage in each category, and that group differences were tested with Chi-squared or Fisher's exact tests. The methods also state that changes over time were analysed with Poisson regression and generalized estimating equations. Those models were not recomputed, because no participant-level data are printed.

The remaining items are not sealed, for the reasons given here. (1) The printed p value of 0.05 for the penile-vaginal sex comparison and the long-acting contraceptive comparison uses the same counts (20/22 versus 17/26) for two different groupings. The sex-by-group and contraceptive-by-group cross-tabulations are not printed, so the two groupings cannot be separated from the printed numbers, and the identical counts are noted without a verdict. (2) The average improvement of 1.2 points (95% CI 0.7 to 1.8; p < 0.001) concerns means at enrollment and at follow-up, and neither enrollment means nor per-participant values are printed, so it cannot be tested. The printed medians (8.5 at Day 28, 8 at Day 91) are a different statistic and do not contradict a mean change. (3) The partner-preference percentages (44%, 27%, 19%, 8%, 2%) and the preference percentages (79%, 10%, 10%; 83%, 13%, 4%; 77%, 23%) reproduce from denominators of 48 and sum to 100 in each set, and the counts printed in the text (38, 40, 37 and 11 of 48) match. The counts behind the partner percentages are not printed, so those were tested only for internal consistency. (4) Table 2 race categories sum to 52 because multiple responses were allowed, so they are not a partition and were not tested as one.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and Results text in the JATS record. Supplementary files were not downloaded and were not retrieved. No participant-level data were available, so the generalized estimating equation models, the Poisson relative risks and their confidence intervals, and the covariate-adjusted tests could not be recomputed. The verdict is REPRODUCED_CLEAN because 15 substantive contingency checks reproduce every printed count and percentage in the two tables that print counts, and no discrepancy was found. The scope does not extend to the sample's representativeness, to the trial's design, or to the interpretation given in the Discussion.
