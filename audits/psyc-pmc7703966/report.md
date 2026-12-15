# Audit Report: Computer-based inhibitory control training in children with Attention-Deficit/Hyperactivity Disorder (ADHD): Evidence for behavioral and neural impact.

- Work ID: `psyc-pmc7703966`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0241352`
- PMCID: `PMC7703966`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7703966` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7703966&retmode=xml` (SHA-256: `3153144f80e9ed0ca769126e3ebaf4802e34a9e3d891d9c17b1681c505a0959e`)
- `ctgov_nct03363568` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03363568` (SHA-256: `26a439f65c08e576ccd1a1dfa2b47731147627b05e182d5ec4109dfe345e333b`)

The target is a single-blind randomized trial, published in PLOS ONE (DOI 10.1371/journal.pone.0241352), of a four-week home-based inhibitory-control training program in 40 children with ADHD aged 8 to 11. Twenty children were randomized to an adaptive stop-signal training arm and twenty to a non-adaptive control arm. Outcomes were parent- and teacher-rated symptoms and resting and task EEG measures. The canonical source is the PMC JATS XML cached for this audit. It contains three tables and five figures, and the precheck reported seven supplement references, none of which is in the cache, so no supplement was examined.

The registry record NCT03363568 is in the cache. It shows a study start of 2013-07-18 (actual), a first-submission date of 2017-11-10, and an enrollment of 41 (actual). The paper's Methods state that the study was registered after data collection and give the reason, and the registry dates are consistent with that statement. The precheck found no retracted references among the entries it could check, but the citation lookup returned an HTTP 429 response, so no citation-level check was completed.

## Audited Claims & Verbatim Quotes

The sample and randomization are described as "Of the original 40, 34 children were included in the final EEG analysis, 6 children were excluded (5 treatment, 1 control)." The group-level baseline comparison is stated as "The control group was significantly older than the treatment group ( p = .03)."

The statistics used as checks are quoted from the results. The baseball-game session change is reported as "first (mean PSE = 46.07) and last (mean PSE = 41.28) training sessions of the baseball game ( t (19) = 1.01, p = .33)." The training-session comparison is reported as "Number of training sessions completed differed significantly between groups ( t (38) = 3.32, p < .01, d = 1.08)." The parent-report aggregate interaction is reported as "F = 4.39, p = .04, η 2 = .10." The EEG interactions are reported as "( F = 7.06, p = .01, η 2 = .18)" for left parietal eyes-closed theta and "F = 3.80, p = .06, η2 = .09" for the SNAP-IV parent-rated inattention trend. The correlation reported in the follow-up analyses is "r (19) = .49, p = .04," which is discussed below.

Table 1 reports "Gender (Percent female) 35% 25% .50" and "DISC-IV ADHD (Percent positive diagnosis) 70% 80% .48," with the table note stating that the reported p-values were obtained from independent-samples t-tests.

## Deterministic Forensic Verification

Five checks were run. Each uses a degrees-of-freedom value printed in the text or fixed by the design and sample size stated in the paper. All five reproduce within rounding.

1. Baseball-game session change (chk-1, nhst, t). With t = 1.01 and df = 19, the two-sided p is 0.325. Across the printed rounding interval 1.005 to 1.015 it runs from 0.323 to 0.328, so the printed .33 lies inside the range. The methods describe this comparison as a t-test on a difference score within the training group, which gives df = 19 for n = 20.
2. Training-session comparison (chk-2, nhst, t). With t = 3.32 and df = 38, the two-sided p is 0.00199 (0.00197 to 0.00202 across the rounding interval). This is below .01, matching the printed "p < .01."
3. Parent-report aggregate interaction (chk-3, nhst, F). With F = 4.39 and df = (1, 38), the p is 0.0429 (0.0428 to 0.0430 across rounding), which rounds to the printed .04. The df of 38 is the error df of a two-group, two-time repeated-measures design with 40 children, as the methods describe.
4. Left parietal eyes-closed theta (chk-4, nhst, F). With F = 7.06 and df = (1, 32), the p is 0.0122, rounding to the printed .01. The error df of 32 follows from the 34 children in the EEG analysis, as stated in the text.
5. Parent-report inattention trend (chk-5, nhst, F). With F = 3.80 and df = (1, 38), the p is 0.0587 (0.0585 to 0.0588), rounding to the printed .06.

The effect sizes printed alongside the F tests are consistent with the same df. Partial eta-squared equals F divided by (F + error df). That gives 0.181 for chk-4 (printed .18), 0.104 for chk-3 (printed .10), and 0.091 for chk-5 (printed .09). Printed values are the statistics and p-values quoted above. Derived values are the p-values, rounding intervals, and partial eta-squared values.

Discrepancies seen but not counted:

- Correlation in the follow-up analyses: the text gives r (19) = .49 with p = .04. With df = 19, the two-sided p is 0.024 (0.023 to 0.026 across rounding). The significance decision is the same under both values, so this mismatch is not counted.
- Cohen's d for the training-session comparison: printed d = 1.08. For two groups of 20 with t = 3.32, d = t times the square root of 2/20 is 1.050, and across the rounding interval of t it runs from 1.048 to 1.051. The printed value misses by 0.03, which is less than 0.2 point, so it is not counted.
- Table 1 gender p = .50: the table note says the p-values come from independent-samples t-tests. Applying a t-test to the 0/1 coding of the proportions gives t = 0.694 and p = 0.49. A Pearson chi-square without continuity correction gives 0.49, and a Fisher exact test gives 0.73. The stated method is not specified for proportions, and the difference from the printed value is less than 0.2 point, so it is not counted.
- Table 1 DISC-IV p = .48: an uncorrected chi-square for 14 of 20 against 16 of 20 gives p = 0.465, and Fisher exact gives 0.72. The method is unstated, and the difference is under 0.2 point, so it is not counted.
- Registry primary outcome: the registry lists the average parent-reported inattention score as a primary outcome. The paper describes that aggregation as a post-hoc analysis. The registry record was first submitted in November 2017, after the 2013 to 2014 data collection, so the record cannot show whether the aggregate was prespecified. This is recorded for the reader and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the audit's three stages: the source anchors, the five checks, and the verdict. The verdict is sensitive only to whether each recomputed p-value rounds to its printed value, and all five reproduce across the printed rounding intervals. For the printed p of .04 to hold at df = 19, the correlation would need to be about 0.451; the printed r of .49 gives p = 0.024. For d to equal 1.08 with t = 3.32, the sum of the reciprocal arm sizes would have to be 0.106, whereas 20 per arm gives 0.100.

## Falsification Checks & Alternative Explanations

The methods statement that the repeated-measures ANOVA used time as a within-subjects factor and group as a between-subjects factor supports the df choices in chk-3, chk-4, and chk-5. The text also reports covariate-adjusted analyses, including an adjusted F of 6.28 (p = .02) that is not used here; the unadjusted statistics are the ones checked.

For chk-1, the methods describe the baseball comparison as a t-test on a difference score. An alternative reading, a paired t-test across the same 20 children, gives the same df, so the reading does not change the result.

For chk-2, the methods describe the comparison as an independent-samples t-test on training compliance, which matches df = 38 for two arms of 20. An alternative reading with unequal arm sizes would change the df, but the text gives 20 per arm.

The EEG check (chk-4) uses 34 children, and the text states that six were excluded. If the excluded children had been included, the df would change, but the paper does not report that analysis. The paper's reported partial eta-squared values agree with the 34-child df, which supports the reading.

The correlation and d discrepancies could reflect a different correlation method, a different sample for the correlation, or a rounding convention. None of these is stated, and neither discrepancy changes a significance decision.

## Limitations & Scope of Verdict

The verdict covers five recomputable F and t tests with stated or design-fixed df. It does not cover the Table 2 and Table 3 within-group change p-values, which depend on pre-post correlations that are not printed, or the Table 3 time-by-group p-values, which lack the df needed for recomputation. No individual-level data or supplement was available, so no reanalysis of the raw data was possible.

The citation lookup returned HTTP 429, so reference-level integrity was not checked. The registry record is a current snapshot and does not provide a version history, so the timing of the primary-outcome listing relative to the analysis cannot be verified from it. The trial is small, with 20 per arm, and the paper's own limitations section says the findings are preliminary.

The REPRODUCED_CLEAN verdict is limited to the five checks listed. The discrepancies above are reported for the reader and are not findings under this audit's rules.
