# Audit Report: Impacts of Sharing an Instructor's Religious Identity on Students in a Large-Enrollment Introductory Biology Course.

- Work ID: `educ-pmc13532900`
- Track: `education-policy`
- DOI: `10.1187/cbe.25-09-0205`
- PMCID: `PMC13532900`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

- Source: PMC JATS full text for PMC13532900, the anchored source `pmc_pmc13532900` (SHA-256 `61d8373fd9ddd5436d7f63e70e256adced3d87879faf5541ad4f76b13e5b53ab`). Published in CBE Life Sciences Education, 2026, DOI 10.1187/cbe.25-09-0205.
- Design as the paper states it: a survey of students (n = 165 responses out of 241 enrolled, 68.5 percent response rate) in a large introductory biology course, with open-ended items, and linear regressions of Likert items on a binary religious-identity variable (Christian or not Christian).
- Audited objects: Table 1 (demographics, n = 165), Table 2 (religious affiliation and identity, n = 165), Table 3 (appropriateness coding, n = 110 and n = 16), Table 4 (impacts coding, panel n printed as 70 and 52), Table 5 (regression coefficients, Models 3 to 7), and the Results text giving counts and percentages for RQ1 and RQ2.
- The cached source has no figure images used for values here. The supplement (Tables S1 to S3) is not in the cache.

## Audited Claims & Verbatim Quotes

Table 4 header, verbatim: "Positive %(n) n = 70 Neutral %(n) n = 52". The Figure 2 caption, verbatim: "Percentages are shown compared with the total number of students within each panel." The Results text, verbatim: "Students who felt that the instructor revealing her Christian identity had a neutral impact on their course experience ( n = 70; Figure 2B ; Table 4 )" and "Students who felt that the instructor sharing her Christian identity had a positive impact on their course experience ( n = 52; Figure 2C ; Table 4 )".

Table 1, PEER row, verbatim: "PEER 13.3% (22) No 29.1% (48) not-PEER 87.9% (143)". Table 1 header, verbatim: "Demographics ( n = 165)".

RQ1 and RQ2, verbatim: "The majority, 87.9% ( n = 145)" and "whereas 12.1% ( n = 20) of students thought it was inappropriate"; "We found 58.8% of students ( n = 97)", "38.8% ( n = 64) reported a positive impact", and "(2.4%; n = 4)".

Claim in the text that no whole number of students reproduces: "94.5% of Christian students thought that the disclosure was appropriate ( n = 118)".

## Deterministic Forensic Verification

Kernel checks run: 11 contingency checks and 1 GRIM check. Checks sealed: 12. Two passed (RQ1 appropriateness, 145 and 20 of 165; RQ2 valence, 97, 64 and 4 of 165; all percentages reproduce at one decimal). Ten failed. Nine are contingency checks covering 10 printed rows: the PEER/not-PEER row of Table 1 (chk-1), and the nine Table 4 category rows. Table 4 rows that share printed values are sealed together (Compatibility and Science More Accessible, chk-6). The tenth is the GRIM check on 94.5 percent of n = 118 (chk-12).

Failing rows, with printed values:

- Table 1, not-PEER: 143 of 165 is 86.67 percent, printed 87.9. The PEER row reproduces (22/165 = 13.33). The printed pair sums to 101.2, not 100.
- Table 4, positive panel with printed n = 70: 3/70 = 4.29 (printed 5.8); 36/70 = 51.43 (printed 69.2); 16/70 = 22.86 (30.8); 1/70 = 1.43 (1.9); 12/70 = 17.14 (23.1); 1/70 = 1.43 (1.9); 3/70 = 4.29 (5.8); 1/70 = 1.43 (1.9).
- Table 4, neutral panel with printed n = 52: 58/52 = 111.54 (printed 82.9, and above 100 percent); 3/52 = 5.77 (4.3); 19/52 = 36.54 (27.1); 10/52 = 19.23 (14.3); 3/52 = 5.77 (4.3); 2/52 = 3.85 (2.9).
- Under the swapped panel sizes (positive 52, neutral 70), every one of these rows reproduces at one decimal: for example 36/52 = 69.23 and 58/70 = 82.86. The Results text gives neutral n = 70 and positive n = 52, which matches the swapped reading. The Figure 2 caption gives the same sizes as the text (panel B neutral n = 70, panel C positive n = 52). Only the Table 4 header gives the opposite.

Rows checked by hand and not sealed, all reproducing: Table 1 gender (46, 5, 114; sum 165), year (14, 126, 13, 10, 2; sum 165), STEM major (118, 47), graduate STEM degree (117, 48), biology major (53, 112), LGBTQIA+ identity (144, 19, 2), first generation (28, 137), race (multi-select, not a partition); Table 2 affiliation (nine rows, sum 165), identity (118, 41) and subgroup (7, 34); Table 3 (13 categories, n = 110 and n = 16). Each printed percentage was recomputed from its printed count and denominator.

Near or at a threshold: in Table 3, the n = 16 column contains 1/16 = 6.25, printed 6.3, an exact tie that passes only under half-up rounding, and 3/16 = 18.75, printed 18.8, a tie that passes under both rounding rules.

Values printed in the paper: all counts, percentages and sample sizes. Values derived by this audit: the recomputed percentages, the swapped-denominator values, and the rounding windows. No value was read from a figure image.

Not sealed, with the reason: the Model 6 intercept CI in Table 5 (see Limitations).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Table 4 swap. The Methods state that percentages were calculated within the positive and neutral groups, and the Table 4 header prints 70 for the positive panel and 52 for the neutral panel. Under those printed denominators, nine of nine rows fail. Under the text's denominators, all nine rows reproduce. The swap changes every printed value in both panels, so no rounding tolerance accounts for it. The mismatch is between the table header and the text and figure caption, not between counts and percentages.

PEER row. For the printed percentage 87.9 with the printed N of 165, the count is 145 (145/165 = 87.88). Keeping 22 as the PEER count, 145 would give 167 students, which exceeds the printed total. The count 143 is internally consistent with 22 and 165, and its percentage would be 86.7. The printed percentage is therefore the value that does not reproduce. The value 87.9 is also the printed RQ1 percentage for appropriateness (145 of 165), which may be a transcription source; this audit does not assert how the error arose.

Regression, Model 6 intercept. If the SE is 0.20, a 95 percent half-width is at least 1.96 times 0.195 = 0.382 for any degrees of freedom, so the printed half-width of 0.37 would be impossible. The SE is printed with one decimal, however, so it may lie anywhere in 0.15 to 0.25, and at that precision the smallest half-width is 0.294, which is consistent. The row is therefore not sealed.

## Falsification Checks & Alternative Explanations

- Table 4 swap: the alternative that the text's panel sizes are correct is the strongest alternative, and it reproduces every printed percentage. It is not one of the genuine non-findings (rounding tolerance, footnote-explained subgroup denominators, unstated degrees of freedom). The text and the Figure 2 caption both support the swapped reading, so the likely error is in the two header labels, not in the counts or percentages. The table as printed still does not reproduce, so the rows remain findings.
- PEER row: no alternative denominator reproduces 87.9 with count 143 at the printed total. Alternative count 145 breaks the printed total of 165.
- Text wording on the 71.5 percent figure: the Results sentence says the 71.5 percent Christian share is "of students who identified as religious". The printed 71.5 percent equals 118 of 165 respondents, not of the religious subset. Among the 125 students who named a religion (118 Christian and 7 other), 118/125 = 94.4 percent. This is a wording point and is not sealed.
- Text claim 94.5 percent of Christian students (n = 118): no integer count out of 118 rounds to 94.5 at one decimal (111/118 = 94.07 and 112/118 = 94.92), and the claim is sealed as chk-12. One alternative is a different denominator: 104 of 110 is 94.55, and 110 is a sample size printed elsewhere in the paper for a different group. The paper attaches n = 118 to this figure, so that reading is not supported by the text.
- Text claim 65.9 percent of non-Christian students (n = 41): 27/41 = 65.85 rounds to 65.9, so it is feasible. The count 27 is not printed.
- Regression rows near the threshold: under two-decimal reading of the SEs, the Model 4 Christian row (SE 0.23, half-width 0.44) and Model 5 intercept (SE 0.21, half-width 0.40) sit at the edge of their rounding windows. They are feasible but tight.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED with headline_finding_impact recorded as does_not_affect_headline. The headline claims rest on the regression coefficients and on the RQ1 and RQ2 totals, which reproduce; the failing items are descriptive percentages and one table label. The audit covers printed counts and percentages, printed sample sizes, and the printed regression rows. It does not cover the regression models themselves, because the degrees of freedom and sample size of each model are not printed, and no kernel check could bind them. The supplement (S1 to S3) is not in the cache. The precheck reported two linked code repositories and one funding group; these were not audited here.

Severity tier: tier2_table_arithmetic. Printed values, derived values and sealed checks are as stated above.
