# Audit Report: Ecological Momentary Assessment Is a Feasible and Valid Methodological Tool to Measure Older Adults' Physical Activity and Sedentary Behavior

- Work ID: `appl-pmc6104625`
- Track: `applied-econ` (subfield label from the record: Economics)
- DOI: `10.3389/fpsyg.2018.01485`
- PMCID: `PMC6104625`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The target is a 2018 methods study of ecological momentary assessment (EMA) of physical activity and sedentary behavior in 104 community-dwelling older adults, sampled six times daily for ten days with a thigh-worn ActivPAL monitor as the device comparison. The canonical source is the PMC JATS XML record anchored below. The record lists no supplementary files in the cache, and no code repository is linked.

- `pmc_pmc8256627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8256627&retmode=xml` (SHA-256: `254bc45aec25d4297f11f261f9a17840651b40cea58a37e394172634d1180012`)
- `ctgov_nct01647516` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01647516` (SHA-256: `2fd8e8d8c3b1434d738168e76c8b52671bf7e071f3cac6fb7273a3ef878715ef`)
- `ctgov_nct02435992` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02435992` (SHA-256: `1832eba78f1c8a46c4693a0081f656167df34d42b872b33a364c7c49c7cd1636`)
- `ctgov_nct02531126` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02531126` (SHA-256: `e2edc4d4fa38988814dbd2eef33d896d6dc2b50aca3249a079b2985f457dc58f`)

The printed design facts used here are: 108 older adults were initially enrolled, 104 were analyzed, 6,240 EMA surveys were programmed (60 per participant), 5,936 prompts were matched to worn monitor data, and 5,513 answered surveys formed the analytic sample.

## Audited Claims & Verbatim Quotes

Each quote below was returned by `python tools/desk.py quote` and is stored verbatim in `proof.json`.

1. Programmed and excluded prompts (Results, Data Availability): "Of the 6,240 programmed EMA surveys (60 surveys across 104 participants), 209 EMA surveys were not prompted due to the timing". The remaining exclusions are printed in the same paragraph: six prompts with technical problems, 29 prompts without monitor wear, and 60 sleep-period occasions, followed by "a total of 423 prompts were unanswered, resulting in an analytic sample size of 5,513 answered EMA surveys across 104 participants".
2. Enrollment (Results, Data Availability): "Two participants dropped out of the study due to a medical emergency ( n = 1) or participant burden ( n = 1). Additionally, two participants lost their phones while enrolled in the study. These participants were excluded from the analyses."
3. Table 1 sex and ethnicity (printed): "Sex Male 39 (37.5%) Female 65 (62.5%) Ethnicity Hispanic/Latino 12 (11.5%) Non-hispanic/Latino 92 (88.5%)".
4. Table 1 race (printed): "Race White/Caucasian 77 (74.0%) African-American 8 (7.7%) Asian 10 (9.6%) Other 4 (3.8%) Two or more races 5 (4.8%)".
5. Denominator statement (Methods): "Participants’ age, sex, ethnicity, and height and weight were self-reported through a paper-and pencil questionnaire."

## Deterministic Forensic Verification

Five substantive checks were sealed, all of type `supplement_conservation` in denominator_conservation mode.

- chk-1: the 6,240 programmed surveys equal the analytic 5,513 plus the 423 unanswered prompts, plus 304 declared exclusions (209 not prompted, 6 technical, 29 non-wear, 60 sleep-period). Derived: 6,240 - 304 = 5,936, the printed matched count, and 5,936 - 423 = 5,513, the printed analytic count.
- chk-2: 108 enrolled equals 104 analyzed plus 4 declared exclusions (2 dropouts, 1 medical emergency and 1 burden, plus 2 lost phones). The printed exclusions total four participants, so the partition holds.
- chk-3: sex, 39 + 65 = 104. Derived percentages 37.5 and 62.5 match the printed values exactly.
- chk-4: race, 77 + 8 + 10 + 4 + 5 = 104. Derived percentages 74.04, 7.69, 9.62, 3.85 and 4.81 round to the printed 74.0, 7.7, 9.6, 3.8 and 4.8.
- chk-5: ethnicity, 12 + 92 = 104. Derived percentages 11.54 and 88.46 round to the printed 11.5 and 88.5.

The Table 1 percentages in checks 3 through 5 all fall within 0.05 points of the derived values. The printed percentage row for living arrangement, smartphone ownership and marital status also reproduces at a denominator of 104, with the single missing marital response noted in the table footer. The printed PA and SB activity-type percentages each sum to 100.0, but no count was printed for them, so they were not treated as a check.

Verdict basis: REPRODUCED_CLEAN requires two substantive verified checks; five were sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the sealed checks is a partition. A change of k in any printed exclusion or subgroup count would move the sum away from the printed total by k, and every partition checked here sums exactly, so no counterfactual adjustment is needed.

Sensitivity thresholds are derived from the kernel tolerance: a one-decimal percentage flags only when the derived and printed values differ by more than 0.10 points. The weight-status row in Table 1 reproduces at a denominator of 103 (43, 33 and 27 summing to 103); at that denominator, 43/103 = 41.75 (printed 41.7), 27/103 = 26.21 (printed 26.2), and 33/103 = 32.04 (printed 32.1), a difference of 0.06 points, which is inside the tolerance. The same row does not reproduce at 104 (43/104 = 41.35 against printed 41.7). The income row uses 104: 34/104 = 32.69 (printed 32.6, a difference of 0.09 points) and 21/104 = 20.19 (printed 20.3, a difference of 0.11 points). The 0.11-point gap exceeds the 0.10-point tolerance but is below the 0.2-point threshold for a counted finding, so it is recorded as a discrepancy.

The abstract reports three effect estimates that differ from the Results and Table 2. The abstract gives an odds ratio of 3.15 (95% CI 1.43 to 6.92) for sex among overweight and obese participants, where Results and Table 2 give 2.75 (1.35 to 5.62). It gives 1.79 (1.33 to 2.41) for day of week where Results give 1.72 (1.29 to 2.29), and 1.52 where Results give 1.53 for time of day. Each abstract interval is internally consistent with its own point estimate on the log scale: the geometric midpoint of 1.43 and 6.92 is 3.15, and of 1.33 and 2.41 is 1.79. The two sets of values therefore differ as a pair of model summaries, not within one interval. No counterfactual value is derived for these estimates.

## Falsification Checks & Alternative Explanations

- Table 2 observation counts: the two model observation totals, 2,518 and 3,394, sum to 5,912, while the matched prompt count is 5,936. The 24-observation difference is not explained in the text. It would disappear under an exclusion of 24 observations that the paper does not state, so under the reporting rules it is not counted as a finding.
- Table 2 footnote labels: the second model is described as "normal weight" with 60 participants. Table 1 gives 33 + 27 = 60 overweight or obese participants and 43 underweight or normal-weight participants, so the label appears to be a typographical error. The normal-weight model with 44 participants may include the one participant with missing weight status. This is an alternative, not a confirmed explanation.
- Design effects: the printed design effect of 4.21 at an ICC of 0.29 implies an average cluster size of about 12.1 under the standard formula, and 1.98 at an ICC of 0.06 implies about 17.3. Neither implied size is printed. The text reports a median of 55 answered occasions per person, so the two printed design effects cannot both be reproduced from the printed cluster size, and no conclusion is drawn.
- Compliance average: the text reports average compliance of 92 percent. The pooled ratio of analytic to matched prompts is 5,513 / 5,936 = 92.9 percent, and the mean of person-level rates can differ from the pooled ratio. The person-level data are not printed, so this is not counted.
- Table 2 CI rounding: the sex interval for overweight and obese participants is printed as 5.62 in the table and 5.63 in the text. This is a rounding-level difference and was not counted.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic reconciliation of the printed participant flow, enrollment and Table 1 counts and percentages. It makes no statement about the feasibility or validity conclusions of the study, which depend on compliance, correlation and multilevel model results that cannot be recomputed from printed summaries. No individual-level data, supplementary files or code were available in the cache. The Table 2 and Table 3 odds ratios are not checked for confidence-interval midpoint symmetry in this report, because the brief does not list that check as substantive for these values. The five sealed checks are the only substantive checks; the remaining items are listed as derived or discrepant values and were not counted.
