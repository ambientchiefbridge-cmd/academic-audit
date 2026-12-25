# Audit Report: The social cure effects of United Voices: a randomized waitlist-controlled pilot trial of an online group-singing intervention for older adults with HIV.

- Work ID: `psyc-pmc13796196`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1838051`
- PMCID: `PMC13796196`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13796196` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13796196&retmode=xml` (SHA-256: `b944867438d8fc940665899a12c31bc9ad5c2fbdda6f6fa963671fc2459b6768`)

The paper is a randomized waitlist-controlled pilot trial of United Voices, an online group-singing program for adults aged 50 and older living with HIV. It reports 23 randomized participants (13 immediate-start, 10 delayed-start), a feasibility and acceptability design with no efficacy comparison, and six tables. Table 2 (sample characteristics, n = 18), Table 3 (screening, enrollment and randomization), Table 4 (feasibility in the immediate-start arm), Table 5 (acceptability survey, immediate-start arm, n = 7) and Table 6 (means and standard deviations pooled across arms) are the numeric tables. The supplementary tables S1 and S2 were not retrieved, and the two figures (CONSORT diagram and conceptual model) were not used for any value.

## Audited Claims & Verbatim Quotes

The principal quoted row is the Table 5 item "Satisfied with level of staff support", printed as `7 4 5 4.57 0.54` (n, minimum, maximum, mean, standard deviation). The Results text describes the same survey with counts such as "staff support (100%, 7/7)" and "confidence in their ability to participate (86%, 6/7)". The Abstract and Results counts for the immediate-start arm, "9 (69.2%) completed baseline", "7 (77.8%) attended at least 10 of 12 rehearsals" and "23 (85%) were randomized", agree with Tables 3 and 4.

The methods state that "all items were rated on a Likert-type scale from 1 to 5", and that "Descriptive statistics were generated from responses."

## Deterministic Forensic Verification

Rows run and sealed:

- Percentage rows (contingency kernel): 70 rows were run. These are 27 rows in Table 2, 6 rows in Table 4, 1 row in Table 3 (23/27 printed as 85%), 3 attrition percentages in the Discussion paragraph that begins "In a randomized waitlist-controlled pilot trial", 18 percentages in the Results paragraph that begins "Acceptability was mixed", and 15 in the Results paragraph that begins "Most participants gave". All 70 reproduce at the printed precision. Sealed as checks: 7 rows (the Table 2 sex-at-birth block, chk-2, and the Table 2 race-and-ethnicity block, chk-3). The remaining 63 rows reproduced and were not written into proof.json.
- Table 5 (GRIM and GRIMMER, n = 7 except one row with n = 6): 23 rows were run through both kernels. GRIM passes for all 23 rows. GRIMMER passes for 22 rows. One row fails: "Satisfied with level of staff support" (mean 4.57, SD 0.54). It is sealed as chk-1 with verdict ARITHMETIC_IMPOSSIBILITY.
- Table 3 count means, computed by hand: 41 screened over 13 weeks gives 3.15, printed 3.2; 27 enrolled over 4 weeks gives 6.75, printed 6.8. The second value sits exactly on the rounding boundary and matches only under half-up rounding. It is listed here and not sealed.
- Table 6 (means and SDs at 2 decimals, n = 17 and 18): not tested. Most rows are composite scores, the number of items per score is not stated, and the personal-control VAS is on a 0 to 100 scale. A GRIM or GRIMMER result would depend on an unstated item count, so these rows were not sealed.

Summary of the sealed checks, as computed by the kernel: chk-1 is ARITHMETIC_IMPOSSIBILITY, with the nearest attainable sample SD at 0.5345 (0.53 at two decimals). The printed 0.54 is 0.0055 from that value, which is outside the half-unit tolerance of 0.005. chk-2 and chk-3 are REPRODUCED_CLEAN.

Results text that does not reduce to a kernel check: in the Results paragraph that begins "Acceptability was mixed", the favorable threshold is described as "e.g., rated a 3 [Good] or higher on a 5-point scale". Under that reading, the incentive-amount item (Table 5: n = 7, minimum 2, maximum 4, mean 3.29, sum 23) cannot have four favorable ratings, because three ratings of 2 leave at most 22. The help-desk item (n = 6, minimum 3) would be 6/6 favorable, not 4/6, and the confidence item (minimum 3) would be 7/7, not 6/7. Under a rating of 4 or higher, all three counts are feasible. The paper does not state the cutoff for each item, so this is not sealed as a finding. It is reported as unresolved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the sealed finding is arithmetic. With n = 7 and whole-number ratings, the sum of the seven responses must be 32 for the printed mean 4.57 (4.565 to 4.575 requires a sum of 32). The sum of squared deviations must then lie in a narrow band for an SD that rounds to 0.54. The kernel finds no integer sum of squares that falls in that band, under either the sample divisor (n - 1) or the population divisor (n). The closest attainable sample SD is 0.5345, which rounds to 0.53. A printed value of 0.53 is reproduced exactly; 0.54 is not. The sensitivity bound is the kernel's half-unit tolerance of 0.005 at two decimals. The printed value differs from the nearest attainable value by 0.0055, which is outside that bound by 0.0005. The discrepancy is one digit, in the second decimal of an SD, and does not change any mean, count or percentage reported in the Abstract.

## Falsification Checks & Alternative Explanations

Each alternative was rerun through the kernel for chk-1:

- Population SD (divisor n) instead of sample SD: the nearest attainable value is 0.4949. Still infeasible.
- Denominator of 6 instead of 7: the printed mean 4.57 is not attainable with n = 6 (no integer sum gives 4.57 at two decimals), so the mismatch is not explained by a smaller n.
- Scale range 4 to 5, the observed minimum and maximum, instead of 1 to 5: the sum of 32 forces four 5s and three 4s, giving 0.5345. Still infeasible.
- Rounding mode: 0.5345 rounds to 0.53 under both half-up and half-even rounding.

No alternative explains the gap. The item is a single Likert question (items per score = 1), and the paper describes the statistics as generated from the responses, with no weighting described. The kernel's falsification fields for this check (items per score, items quote, unweighted sample) are filled from the paper's text.

Other alternatives considered and not sealed:

- Identical summary statistics. Several items print identical pairs, for example "Satisfied with the UV choir" and "Would recommend the UV choir" (3.71, 1.60, range 1 to 5), and "Rehearsal structure", "Website helpful" and "Very confident" (4.00, 0.58, range 3 to 5). Each pair is arithmetically feasible on its own, and no kernel check flags them. No inference is drawn from the repetition.
- Delayed-arm counts. the note to Table 6 gives 10 delayed-arm participants at the 6-week and 12-week assessments, but 9 delayed-arm completers at baseline. The paper states that pooled values include "all participants who completed each assessment", so a participant may have missed baseline and completed follow-up. This depends on details the paper does not state and is reported without a finding.

## Limitations & Scope of Verdict

The verdict covers the printed tables and Results text in the cached JATS XML and nothing else. The supplementary tables S1 and S2, the figures, and any underlying item-level data were not retrieved, so the audit cannot test values that appear only there. Table 6 composite scores were not tested because the number of items per score is not stated. The acceptability paragraph gives favorable-rating cutoffs as examples only, so the favorable-percentage counts for the incentive-amount, help-desk and confidence items were not resolved; this report does not decide which cutoff the authors used. The sealed finding is a single standard deviation in a supporting table, with one-digit size, and it is classed as tier 3 minor rounding with no effect on the Abstract's headline statements. The paper's own limitations, including the small sample of 18 and 7, the non-concealed allocation and the non-blinded assessment, are outside what this deterministic audit tests, and the verdict does not assess them. The verdict is FINDING_CONFIRMED on the basis of one kernel-failing row among 23 GRIMMER rows and 70 percentage rows, and it applies to the figures as printed in this JATS version of the article.
