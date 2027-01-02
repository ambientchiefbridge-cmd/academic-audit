# Audit Report: Assessment of an App-Based Sleep Program to Improve Sleep Outcomes in a Clinical Insomnia Population: Randomized Controlled Trial.

- Work ID: `clin-pmc12059489`
- Track: `clinical-trials`
- DOI: `10.2196/68665`
- PMCID: `PMC12059489`
- Journal: JMIR mHealth and uHealth

## Target Work & Canonical Source Anchors

The audited article is a two-arm randomized controlled trial of the Headspace Sleep Program, an 18-session app-based, self-guided program, against a waitlist control. The article reports 132 adults with clinical insomnia, 66 per arm, assessed at baseline, postintervention and a follow-up about three weeks after the postintervention assessment. The intention-to-treat sample in Tables 1 to 4 has 66 participants in each arm.

Canonical sources:

- `pmc_pmc12059489` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12059489&retmode=xml` (SHA-256: `4dfd845d3c8e3e659d0e671a6c21df9c4b742468edc0589623726542ed828740`)
- `ctgov_nct05872672` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05872672` (SHA-256: `277ea06e497f6d97ac0a5dd57d850ceed64a3d169a803bab90b3ddabc1c27686`). The registry record lists enrollment of 132 (ACTUAL), status COMPLETED, and a last update posted 2024-06-05.

The supplementary appendices cited by the article (Multimedia Appendices 1 to 7) were not retrieved, so statements that rely only on them are outside this audit.

## Audited Claims & Verbatim Quotes

Table 1 reports the sex, employment, marital status, ethnicity and household income blocks as counts with whole-number percentages for each arm. Each block is printed with n = 66 per arm. The audited block quotes are:

> "Gender, n (%) Male 32 (48) 31 (47) Female 34 (52) 35 (53)" (Table 1, `.//table-wrap[@id='table1']`)

> "Employment, n (%) Full time 35 (53) 32 (48) Part time 17 (26) 14 (21) Retired 2 (3) 4 (6) Unemployed 12 (18) 16 (24)" (Table 1)

> "Household income (US $), n (%) <20,000 9 (14) 9 (14) 20,000-35,000 12 (18) 14 (21) 35,001-50,000 14 (21) 13 (20)" (Table 1)

The results text reports remission and treatment-response counts with percentages:

> "the Headspace Sleep Program group showed greater improvements in insomnia remission rates (8/66, 12%, at postintervention and 9/66, 14%, at follow-up) and treatment response (11/66, 17%, at postintervention and 15/66, 23%, at follow-up)" (Results, `.//body`)

> "(remission rate 2/66, 3%, at postintervention and 0/66, 0%, at follow-up; treatment response 3/66, 5%, at postintervention and 1/66, 2%, at follow-up)" (Results)

The methods state: "All analyses were conducted using the intention-to-treat (ITT) and study-completer approaches."

## Deterministic Forensic Verification

Seven `contingency` checks were run in `reported_percentages` mode. Five cover the Table 1 blocks (sex, employment, marital status, ethnicity, household income). Two cover the remission and treatment-response percentages in the results text, one for the intervention arm and one for the waitlist arm. Each check compares every printed whole-number percentage with its count divided by the printed denominator of 66, rounded to the printed decimals.

Counts of rows, computed by script after the final edit: 50 percentage cells were run (42 in Table 1 and 8 in the results text). 50 of 50 reproduce. 7 checks were sealed, and all returned REPRODUCED_CLEAN. Every block's column counts sum to the printed n of 66 in each arm, so each block is a complete partition. The row counts of the text checks are not partitions, so no margin is claimed for them.

The Table 1 block sums and percentages are printed values. The per-cell percentages shown in the counterfactual summaries are derived values.

Not sealed, with the reason for each (no check was sealed for any of these):

- Sleep medication, waitlist arm at baseline. The results text states "18 of the 66 (27%)" used sleep medication and "48 ... (73%)" did not. Table 1 prints 17 (26) and 49 (74) for the same arm, time point and population. Table 1 also prints 18 (27) at follow-up in both arms, while the text says usage did not change in either group. All eight sleep-medication percentages in Table 1 reproduce on 66; they were recomputed by hand and are outside the 50 sealed cells. Both sets of counts sum to 66, and both reproduce their printed percentages (18/66 = 27.27%, 17/66 = 25.76%). The matched-claim kernel sets its tolerance for whole counts at 1.0 (half a unit on each side), so a one-person gap does not exceed it and the comparison cannot fail. The gap is reported here as an unresolved discrepancy.
- Sleep onset latency direction. The results state that "both groups increased in SOL from pre- to postintervention and follow-up." Table 3 prints intervention-arm SOL of 39.66, 29.45 and 26.97 minutes (a decrease), and waitlist-arm SOL of 38.33, 42.08 and 35.92 minutes. The statement concerns direction of change, which no kernel check tests against printed means, so it is listed without a verdict.
- Abstract effect sizes. For five outcomes the abstract prints a P value and a partial eta squared that differ from the group by time interaction in the results text:
  - Sleep efficiency by diary: abstract P=.01, .03; results P=.01, 0.05.
  - Sleep efficiency by actigraphy: abstract P=.01, .03; results P<.001, .085.
  - Depressive symptoms: abstract P=.01, .04; results P=.01, .03.
  - Anxiety symptoms: abstract P=.02, .02; results P<.001, .11.
  - Mindfulness: abstract P=.01, .03; results P=.01, .04.

  The insomnia severity values agree in both places (P<.001, 0.107). These five are not sealed, because the abstract does not say which test they come from. It describes them as improvements within the program group, and the results text prints within-group P values that match some of them (P=.01 for diary sleep efficiency from preintervention to follow-up, P=.01 for actigraphy, P=.02 for the mental health measures) without a partial eta squared. The abstract may therefore report a different effect from the interaction. No F statistic or degrees of freedom are printed, so none of these values can be recomputed.
- Registered follow-up time point. The registry lists the measures as "Change from baseline to immediately post-intervention and 2-week follow-up." The article reports a follow-up "three weeks later," with a 7-day follow-up period. The article does not state whether the three weeks are counted from the postintervention assessment or from the end of its 7-day postintervention period. Under the second reading, the two intervals are consistent, so the discrepancy depends on a reference point the article does not state. It is listed without a verdict.
- Registered content of the program. The registry describes the program as including "sleep restriction" among its behavioral components. The article states that "the program excludes traditional CBT-I sleep restriction protocols" and offers it only as an option. This is a description of content, not an outcome, and it is listed without a verdict.
- Registered sleep diary measure. The registry lists "total wake time" (TWT) as a sleep diary measure. The article reports sleep efficiency, sleep onset latency, wake after sleep onset and total sleep time, and does not report TWT. The article does not say whether TWT is the same quantity as wake after sleep onset, so no outcome is matched or unmatched on this basis.
- Subgroup naming. The methods describe mild versus severe insomnia subgroups. The results describe mild versus moderate subgroups, with moderate defined as an ISI of 15 to 21 and mild as 8 to 14. Screening required an ISI of 11 or higher. The baseline ISI values within the 8 to 14 range are therefore not fully described by the screening criterion, which the article does not address. The group sizes of 63 and 69 sum to 132 (computed), so no count conflicts.

Values recomputed by hand and found to reproduce, not sealed because no kernel check takes percentage changes from means: the insomnia severity index changes from the printed means were 19.26% (14.80 to 11.95), 27.70% (14.80 to 10.70) and 10.46% (11.95 to 10.70), all computed and all matching the results text. The pooled age of the two Table 1 arms, computed from the printed means and standard deviations with equal arm sizes, is 37.15 years with a pooled standard deviation of 10.55, which matches the abstract's 37.2 (10.6) at the printed precision. The adherence counts 13 of 18 sessions (72.2%), 65 of 66 (98.5%) completing at least two sessions, 24 of 66 (36.4%) completing all 18 and 51 of 66 (77.3%) completing at least half reproduce.


## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each percentage fails only if its count divided by the denominator, rounded to the printed decimals, differs from the printed value. At 0 decimals the acceptance band for each printed value is half a percentage point on either side. For example, 32 of 66 is 48.48%, inside the band for 48 (47.5 to 48.5). The adjacent counts 31 (46.97%) and 33 (50.00%) fall outside it, so only 32 reproduces the printed 48.

Denominator sensitivity was computed for every printed value over the range 60 to 70. Every value reproduces at 66. Across all 50 percentage cells, 66 is the only denominator in that range that reproduces every cell, so the printed arm size of 66 is the denominator that accounts for all of the printed percentages. No alternative denominator in the range is needed to explain them.

For the waitlist sleep-medication discrepancy described above, the two competing counts each reproduce their printed percentages. Therefore the percentages cannot determine which count the article intended, and the discrepancy is not resolved by the percentages.

## Falsification Checks & Alternative Explanations

The remission and response percentages are described in the results text. These values appear only in the results text, so no text-to-table comparison is possible for them. The recomputation tests arithmetic only, not whether the article's analysis is correct.

No printed value in the checked cells sits on a half-unit boundary. The closest cases are 3 of 66 (4.55%, printed 5) and 1 of 66 (1.52%, printed 2), which round without ambiguity. No other rounding differences were found among the printed percentages.

Alternative explanations for the unsealed items: for the sleep-medication count, the article may have a one-person correction in the text that was not carried into Table 1, or a differing baseline classification. The article does not say which. For the sleep onset latency direction, the statement may refer only to the waitlist arm's pre-to-postintervention change (38.33 to 42.08, an increase) and the follow-up comparison; as written, it applies to both arms and the intervention arm's printed values do not match that reading. For the registered follow-up, the reference point for "three weeks" is not stated and is not determined by the article.

No retraction, expression of concern, or published correction was found in the cached sources for this check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the seven sealed `contingency` checks. Those checks recompute whole-number percentages from printed counts in Table 1 and in the results text. No F statistic, t statistic, p value or confidence interval was recomputed, because the article prints no test statistic with a degree of freedom that the kernel could bind. The intention-to-treat analysis uses multiple imputation for 15 of 132 participants (11.4%, computed), and the imputed estimates are not reproducible from the printed summaries.

The registry record was read from the cached ClinicalTrials.gov API response. It was not compared with an archived pre-completion snapshot. The supplementary appendices were not retrieved.

The unsealed items above are discrepancies between text and tables, or between text and registry, that the kernel's tolerances or the article's wording do not allow to be tested. They are listed so that a reader can examine them. They are not treated as confirmed findings and do not change the sealed checks.
