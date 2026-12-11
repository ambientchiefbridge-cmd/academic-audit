# Audit Report: Vagus Nerve Stimulation Paired with Tones for the Treatment of Tinnitus

- Work ID: `clin-pmc5607328`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-017-12178-w`
- PMCID: `PMC5607328`
- Journal: Scientific reports
- Registry record: NCT01962558

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind pilot study of paired vagus nerve stimulation (VNS) with tones for tinnitus, published in Scientific Reports in September 2017. The canonical source is the JATS XML full text from PubMed Central (`pmc_pmc5607328`), with its SHA-256 recorded in `source_snapshot.json`. According to Table 1 and the registry enrollment count, 30 participants were enrolled: 16 in the paired VNS arm and 14 in the control arm. The six-week randomized portion compared change from baseline between arms, and both arms received paired VNS after week six. The statistical methods are stated in the paper's Statistical Analysis section. Baseline characteristics were compared between groups with a t-test or a chi-squared test. Within-group change was tested with a one-sample t-test, and between-group comparisons used a two-sample t-test at alpha 0.05 with no multiplicity adjustment. The registry record was retrieved as a cached ClinicalTrials.gov file and is used only for the comparison in section 5.

## Audited Claims & Verbatim Quotes

Five reported test results were selected because each has printed test statistics and a printed p value that can be recomputed from the paper's own tables, text, or counts:

1. Table 1, age: t = 0.33, p = 0.74 (check chk-1).
2. Table 1, tinnitus duration: t = 1.65, p = 0.11 (check chk-2).
3. Results text, change in tinnitus handicap between arms: t = 1.02, p = 0.32 (check chk-3).
4. Table 1, sex by arm: chi-square = 2.68, p = 0.10 (check chk-4).
5. Results text, responder rates of 8 of 16 versus 4 of 14: chi-square = 1.43, p = 0.23 (check chk-5).

The verbatim source locators for each claim were produced with `desk.py quote` and are stored in `proof.json`. Quoted fragments in this report are limited to the printed values.

## Deterministic Forensic Verification

Each check below lists the printed values from the paper and the values computed from them. Printed values come from the paper. Derived values were computed from the printed means, standard deviations, sample sizes, or 2x2 counts. Rounding bounds were computed by enumerating every combination of the printed means and standard deviations within half a unit of their last printed digit (integer-scale values) or 0.05 (one-decimal values).

- chk-1 (age, t test, df 28): printed t 0.33 and p 0.74. The two-sided p for t = 0.33 at df 28 is 0.744. The pooled t computed from the printed values (55.9 (7.6), n = 16; 54.9 (9.1), n = 14) is 0.328, with rounding bounds 0.293 to 0.363 and a corresponding p range of 0.719 to 0.772. The decision at alpha 0.05 does not change over these bounds.
- chk-2 (tinnitus duration, t test, df 28): printed t 1.65 and p 0.11. The two-sided p for t = 1.65 at df 28 is 0.110. The pooled t computed from the printed values (18.8 (17.1), n = 16; 10.1 (10.3), n = 14) is 1.657, with rounding bounds 1.632 to 1.681 and a p range of 0.104 to 0.114. The decision does not change over these bounds.
- chk-3 (change in tinnitus handicap between arms, t test, df 28): printed t 1.02 and p 0.32. The results text reports a mean suppression of 17.71% (SD 19.45) in the paired arm and 7.39% (SD 34.97) in the control arm, with n = 16 and n = 14. The pooled two-sample t computed from these values is 1.016, with rounding bounds 1.004 to 1.024 and a p range of 0.315 to 0.324. The difference of 10.32 percentage points is consistent with the difference column of Table 2. A Welch form gives t = 0.98, which does not reproduce the printed 1.02, so the pooled form is the closer reading.
- chk-4 (sex by arm, contingency test): the 2x2 counts are paired VNS 15 male and 1 female, control 10 male and 4 female. The uncorrected Pearson chi-square is 2.679 with p = 0.102, matching the printed 2.68 and 0.10. For reference, the Yates-corrected p is 0.252 and the Fisher exact p is 0.157. The printed statistic corresponds to the uncorrected form. The counts are integers, so no rounding bounds apply.
- chk-5 (responder rates, contingency test): the 2x2 counts are paired VNS 8 responders of 16 and control 4 responders of 14. The uncorrected chi-square is 1.429 with p = 0.232, matching the printed 1.43 and 0.23. The Yates-corrected p is 0.411, so the printed value again corresponds to the uncorrected form.

All five checks reproduce their printed p values, and none of them changes its decision at alpha 0.05 under the rounding bounds above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the canonical source through the five checks to the verdict. For each check the sensitivity question is whether any value within the printed rounding bounds would change the decision at alpha 0.05. For chk-1, chk-2, and chk-3 it would not, because every p value in the computed range lies above 0.05. For chk-4 and chk-5 the inputs are exact integer counts, so there is no rounding range to test.

The reverse question is which printed value would have reproduced a different statistic. For chk-3, the printed t of 1.02 is reproduced by the reported suppression values and standard deviations. For the tinnitus pitch row discussed in section 5, no value within the rounding bounds of the printed means and standard deviations gives the printed t of 1.39. Under a pooled test the bounds are 1.460 to 1.463, and under a Welch test they are 1.436 to 1.439. The printed statistic would therefore require different underlying values from the ones printed.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the five counted checks. First, the test form for the Table 1 rows is named only as "a t-test," so pooled and Welch forms were both computed. For the age row the pooled form gives 0.328 and the Welch form gives 0.324. For the tinnitus duration row the pooled form gives 1.657 and the Welch form gives 1.711, against the printed 1.65. The pooled form is therefore the closer match on the printed rows, and chk-1 to chk-3 use it. Second, a continuity correction was considered for the 2x2 tables. The printed chi-square values match the uncorrected form, and the Yates-corrected values differ from the printed p values, so the uncorrected form is used. Third, the sphericity correction was considered for the repeated-measures results. The five counted checks are between-group or 2x2 statistics and do not depend on that correction.

Discrepancies were seen but are not counted toward the verdict. First, Table 1 tinnitus pitch reports t = 1.39 and p = 0.18. The printed means and standard deviations (6460 (2283), n = 16; 7853 (2931), n = 14) give a pooled t of 1.462 with a p of 0.155. The printed t and p agree with each other, since t = 1.39 at df 28 gives a two-sided p of 0.176. The mismatch is therefore between the table's descriptive values and its test statistic. The decision at alpha 0.05 is unchanged in both readings. Second, the Table 3 interaction effect for tinnitus handicap reports F = 0.10 with p = 0.94, while the results text reports the same F with p = 0.91. Using denominator degrees of freedom of 2 and 56 gives p = 0.905, which agrees with the text. The printed time-effect p values fit a sphericity-corrected denominator with an implied epsilon of about 0.79 to 0.86, which the paper does not report, so the table p cannot be recomputed deterministically. Third, the registry record lists serious adverse events as its single primary outcome. The paper states, "Since this was a pilot study, no primary outcome measure was designated." The cached registry record lists the percent change in tinnitus handicap as a secondary outcome. The registry_diff check was not run, and no amendment history was searched. Fourth, the registry baseline sex counts are control 10 female and 4 male, with totals of 11 female and 19 male. Table 1 reports control 10 male and 4 female, and the paper's text reports 25 males and 5 females. The paper is internally consistent, and the registry differs. The registry's age values (55.9 (7.6) and 54.9 (9.1)) match Table 1.

## Limitations & Scope of Verdict

The verdict covers five reported test results that could be recomputed from printed statistics, printed means and standard deviations, printed 2x2 counts, or the paper's stated methods. It does not cover the trial's efficacy conclusions, the safety data, the figures, or the supplementary materials, and none of those were used for any check. The test form for the Table 1 rows is inferred from the printed values, since the paper names only "a t-test." The one-year results in Table 4 are not counted, because their test statistics are not printed and recomputing them from the CI endpoints would require rounding bounds that were not computed. The registry comparison used the cached ClinicalTrials.gov record only, and no amendment history was retrieved. Individual participant data were not available, so no check tests individual records. The reproduced verdict is limited to the five counted checks. The discrepancies in section 5 are reported in full and are not counted toward any verdict.
