# Audit Report: The varieties of contemplative experience: A mixed-methods study of meditation-related challenges in Western Buddhists.

- Work ID: `psyc-pmc5443484`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0176239`
- PMCID: `PMC5443484`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2017 PLoS One report of a qualitative, mixed-methods interview study of Western Buddhist meditators who reported challenging meditation-related experiences. The canonical source is the PMC JATS XML record `pmc_pmc5443484`, retrieved from the NCBI efetch endpoint and pinned by SHA-256 in `source_snapshot.json`. After exclusions, the Results section reports 60 practitioners, and it states that results are based on a sample size of 60 practitioners unless otherwise indicated. The same section reports 32 experts. Table 1 carries a footnote giving n = 59 for its race/ethnicity row, and Table 3 carries footnotes giving n = 57, 58, 59 and 56 for individual rows. Those footnoted denominators are noted here and are discussed under the discrepancy list below.

This audit recomputes only the proportions that the paper prints from its own tables and text. It does not recompute the qualitative coding, the interview content, or the causality score. No value in this audit was read off a figure image. Every number in this report is either printed in the paper (marked as printed), derived from a printed count by the audit (marked as derived), or produced by a deterministic verifier in `tools/forensics/stat_consistency.py` (marked as computed).

## Audited Claims & Verbatim Quotes

The first claim is the gender split of the practitioner sample, printed in Table 1 and repeated in the Results text. The source locator for the table row is the Table 1 entry in the JATS XML, and the same split appears in the sample characteristics paragraph. The second claim is the distribution of lifetime meditation hours in Table 1, which the Results text summarises as "nearly half of the sample (43%) had more than 10,000 lifetime hours." The third claim is the education distribution in Table 1, which the text repeats for the Master's and doctoral rows. The fourth claim is the female share of the 32 experts, printed in the Experts paragraph as 25% female and 75% male. The methods quote used as the falsification anchor for every check is the sentence stating that results are based on a sample size of 60 practitioners unless otherwise indicated.

Verbatim anchors used by the checks are as follows. Table 1 reads "Gender 43% female, 57% male" and "Lifetime meditation hours 100-500 (3%); 500-1000 (5%); 1000-5000 (22%); 5000-10000 (27%); >10000 (43%)." The education row reads "3% high school; 30% Bachelor's degree; 42% Master's degree; 25% Doctoral degree (MD, PhD, PsyD)." The Results text reads "25 (42%) had a Master's degree, and 15 (25%) had an MD, a PhD or equivalent." The expert sentence reads "32 experts were also interviewed (25% female, 75% male)."

## Deterministic Forensic Verification

Four checks were run, and all four returned REPRODUCED_CLEAN.

Check one is a GRIM-type test of the practitioner female share, 43%, at n = 60 with a binary 0/1 indicator. The computed feasible integer sum is 26, with closest feasible means 0.4167 and 0.4500. Check two is a contingency test of the lifetime-hours distribution. The five printed whole-percent values (3, 5, 22, 27, 43) are reproduced by integer counts 2, 3, 13, 16 and 26, which sum to 60 and are the only counts that do so for each printed percentage. Check three is the same contingency test applied to the education distribution, where the printed values (3, 30, 42, 25) are reproduced by counts 2, 18, 25 and 15, which sum to 60. Check four is a GRIM-type test of the expert female share, 25% at n = 32, which is reproduced by 8 of 32 (25.00%).

The counts in checks two and three are derived by the audit from the printed percentages and the stated total. The printed percentages themselves are printed values. The rounding intervals used by the verifier are the printed value plus or minus half a unit in the last printed place. The verifier output for check one reports feasible integer sums [26], and for the expert check reports feasible sum 8 under the same rule.

Several items were observed but not counted toward the verdict, because each has a plausible benign explanation or cannot be settled from the paper alone. First, the race/ethnicity row of Table 1 prints 94% White, 2% Native American and 4% mixed/other. At n = 59 the candidate shares are 55/59 = 93.22% and 56/59 = 94.92%, and at n = 60 they are 56/60 = 93.33% and 57/60 = 95.00%, so 94% is not reproduced at either footnoted or stated denominator. The Results text prints 94.5%, which is not reproduced at one decimal by any count out of 59 or 60. The three printed shares are reproduced exactly as counts 50, 1 and 2 out of 53 (94.34%, 1.89%, 3.77%), which suggests a different base for that row. The Hispanic row (5%) is consistent with n = 59 or 60 but not with 53, so no single denominator explains the whole row.

Second, the expert split prints Theravadin 40%. The exact share is 13/32 = 40.63%, which rounds to 41% under round-half-up. The four printed expert shares (40, 25, 19, 16) sum to 100, while the four rounded shares sum to 101, which is consistent with a forced sum to 100.

Third, Table 5 prints re-challenge as 61%. The count 37/60 equals 61.67% and rounds to 62%. The GRIM verifier reports this value as arithmetically infeasible at n = 60 under round-to-nearest, with closest feasible means 0.6000 and 0.6167. The other five printed values in Table 5 (93, 85, 58, 88, 60) are consistent with both rounding and truncation, and 61.67% truncates to 61%, so a truncation convention is a plausible explanation. Table 5 also has no footnote stating its denominator.

Fourth, the Results text reports the causality score as mean 4.2 with SD 1.1 and range 2 to 6. The six printed criterion percentages in Table 5 sum to 445, which would give a mean of 4.45 criteria met if all six share the denominator 60 and the same practitioners. Bounds on that sum are 4.42 to 4.48 under round-to-nearest of each printed value, and 4.45 to 4.51 under truncation. The printed mean of 4.2 lies outside both ranges. The audit did not count this, because the paper does not state a per-criterion denominator for Table 5, and no check type in the forensic kernel encodes the identity that a mean of a sum equals the sum of criterion proportions. It is listed for human triage.

Fifth, the Results text says "73% earning graduate or doctoral degrees." Table 1 and the Results text print 42% Master's and 25% doctoral, which sum to 67%, or 40 of 60 practitioners (66.7%). A value of 73% would require 44 of 60. This was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a denominator test. Each printed whole-percent value defines an interval of width one percentage point around the printed value, and for a denominator n that interval admits at most one or two integer counts. For n = 60 the rounding interval for 43% is 42.5% to 43.5%, which contains only 26/60 (43.33%). The interval for 3% contains only 2/60 (3.33%), the interval for 22% only 13/60 (21.67%), the interval for 27% only 16/60 (26.67%), and the interval for 25% only 15/60 (25.00%). The counts in the distribution checks therefore sum to exactly 60, which is the stated sample size.

Sensitivity to the denominator is the main finding of the distribution checks. The audit tested the denominators 53, 56, 57, 58, 59 and 60 for the lifetime-hours and education distributions. Only n = 60 admits integer counts that reproduce every printed percentage and sum to the denominator. Under n = 59, 26/59 = 44.07% would print as 44%, not 43%. Changing any single count by one unit breaks the printed percentage for that category: for lifetime hours, 12 or 14 in place of 13 prints 20% or 23%, and 25 or 27 in place of 26 prints 42% or 45%.

The gender check does not carry the same discriminating power. A female count of 26 at n = 60 reproduces 43%, but 23, 24 and 25 also reproduce 43% at n = 53, 56 and 58. The gender check is therefore reported as consistent with n = 60 without being decisive about the denominator. The expert check is similarly local: at n = 32 the printed 25% admits only 8, and at n = 33 the count of 8 would print 24.2%.

## Falsification Checks & Alternative Explanations

The falsification anchor for every check is the Results sentence stating a sample size of 60 practitioners unless otherwise indicated. The main alternative explanation is that different rows use different denominators, which is consistent with the footnotes in Table 1 (n = 59) and Table 3 (n = 56 to 59). That alternative was tested directly. If the table rows were computed on the footnoted or questionnaire denominators, the lifetime-hours and education distributions would not reproduce, because no integer count set reproduces them at 53, 56, 57, 58 or 59. The alternative therefore does not explain the two distribution checks, which are the checks carrying the verdict.

A second alternative is that the discrepancies listed above are typographical or rounding artifacts. For the expert row, the sum-to-100 explanation is consistent with the printed values. For Table 5, the truncation explanation is consistent with five of six values. For the mean causality score, no single explanation was tested, because the paper does not print the per-criterion denominator or the individual causality scores. The audit therefore does not treat the 4.2 mean as resolved and does not treat it as a confirmed defect.

A third alternative concerns the race row. Its counts are reproduced at n = 53, the number of practitioners who completed the follow-up questionnaire, and not at 59 or 60. That row is not used in any verified check, so the verdict does not depend on it. The Hispanic share is consistent with 59 or 60, so the race and ethnicity row may involve a multi-select base. None of these alternatives changes the four verified checks.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on four checks. It is a statement that the printed proportions in the gender, lifetime-hours, education and expert rows are arithmetically consistent with stated integer denominators. It is not a statement about the qualitative findings, the phenomenology categories, the coding reliability, or the causality conclusions. The S3 data file cited in the table footnotes was not available in the cached bundle, so no individual-level data were checked. The audit did not recompute the causality score from individual responses, and it did not evaluate the analysis choices of the authors.

Only four checks are counted toward the verdict. The gender check and the expert check are arithmetically consistent but are not decisive about the denominator. The two distribution checks carry the verdict and are the discriminating checks. The discrepancies on the race row, the expert rounding, the Table 5 re-challenge value, the mean causality score and the graduate-degree percentage are reported above and were not counted. The mean causality discrepancy in particular needs a human decision about whether the per-criterion denominator in Table 5 matches the denominator of the mean. This report does not assert that any value was misreported, and it does not infer any reason for the differences observed.
