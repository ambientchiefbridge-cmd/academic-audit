# Audit Report: Onset Patterns and Course of Myalgic Encephalomyelitis/Chronic Fatigue Syndrome.

- Work ID: `appl-pmc6370741`
- Track: `applied-econ`
- DOI: `10.3389/fped.2019.00012`
- PMCID: `PMC6370741`
- Journal: Frontiers in Pediatrics

## Target Work & Canonical Source Anchors

- `pmc_pmc6370741` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6370741&retmode=xml` (SHA-256: `6b1664ee77f4ddc2b9499979f460c8db75a4065b88af78f7ee5d59e2ef819092`)

The paper is a cross-sectional online survey of 150 adults who fit the Fukuda 1994 criteria for chronic fatigue syndrome, recruited in the San Francisco Bay area between 2010 and 2011 and surveyed in 2013. It reports onset factors, time to onset, symptom prevalence over time, co-morbid conditions, family history, medication use and functional status. Every quantity checked here is a printed count or percentage taken from the cached JATS XML. No figure image was read, so no value in this report was taken from a figure. Eight printed tables were available in the cache. No supplement file was listed.

## Audited Claims & Verbatim Quotes

The audit covers printed percentages in Tables 1, 2, 3, 4 and 5, and text passages that pair a count with a percentage. Table 1 states that its percentages are out of 132 subjects who noted a precipitating event. Table 2 states that its percentages are out of 84 subjects endorsing an infectious illness. Table 5 states that its percentages are out of 141 respondents. The Results state that the text gives 150 as the respondent total.

The quotations behind the sealed checks are held in the `source_locator` and `additional_locators` fields of `proof.json`. The Discussion states that gastrointestinal infections were "endorsed only by 10% of those with an infection peri-onset and 6% overall (out of 150 subjects)." The Illness Course section states that "the two most-cited factors were infectious illnesses (33%) and stress/ major life events (29%)." Table 5 prints the same two factors as 49 (35%) and 44 (31%) out of 141. Table 4 footnote d prints the fatigue change as "97-76% = 23%". The Results give 59% of subjects a fluctuating course, and the Discussion reports "50% endorsing a fluctuating course."

## Deterministic Forensic Verification

Ten checks were sealed: six contingency checks and four matched-claim checks. The contingency checks test printed percentages against the count and base printed next to them, using the kernel's rounding rule for integer percentages. The kernel computes count/base and asks whether the printed integer is one of its possible roundings. The matched-claim checks compare two printed values for the same quantity and allow only the rounding of both.

Two checks reproduce in full. Table 1 has 15 rows and all 15 printed percentages reproduce on the base of 132. Table 2 has 7 rows and all 7 reproduce on the base of 84. Table 5 has 15 rows; 14 reproduce on the base of 141 and one does not, as described below. The other three contingency checks are text statements: a 24-subject count, a 10% figure of the 84-subject base, and a 6% figure of the 150-subject base. The four matched-claim checks cover the two Illness Course figures against Table 5, the fatigue change in Table 4, and the share with a fluctuating course.

Eight checks do not reproduce. The Table 5 row for recent international travel prints 8 subjects and 5%. On the stated base of 141, 8/141 = 5.67%, which rounds to 6%. The printed 5% implies 7 subjects (7/141 = 4.96%). The kernel anomaly is a single cell, so the Table 5 check is a finding of the single-cell kind.

The text statement that 24 (15%) subjects could not determine their onset date or age of onset gives 24/150 = 16.0%. A 15% share of 150 corresponds to 22 or 23 subjects. The base alternatives printed or implied by the paper (141, 144, 147 and 150) give 17.0%, 16.7%, 16.3% and 16.0%, so none reproduces 15%.

The Discussion's 10% figure for gastrointestinal infections among subjects with an infection peri-onset does not reproduce on the printed base of 84. Table 2 itself prints 10 subjects as 12%. The 10% in the text implies 8 subjects. The 6% figure "overall (out of 150 subjects)" does not reproduce either: 10/150 = 6.67%, which rounds to 7%, and the implied count for 6% is 9.

The Illness Course sentence cites Table 5 but prints 33% and 29% where Table 5 prints 35% and 31%. Each pair differs by 2 points, and rounding both integers allows at most 1. The text figures reproduce on a base of 150 (49/150 = 32.7%; 44/150 = 29.3%). Table 5 states that its base is 141, and on that base the same counts give 34.8% and 31.2%, which Table 5 prints as 35% and 31%. No single base reproduces both the text and Table 5, so the discrepancy is between the text and the table as printed. The two checks compare the printed percentages directly and do not assume a base for the text.

Table 4 footnote d gives the fatigue example as "97-76% = 23%", and the change column prints -23. The arithmetic is 97 - 76 = 21. Rounding of the two prevalences allows 20 to 22, and a printed 23 needs at least 22.5. The other 11 change values were recomputed by hand and reproduce.

The Results and Abstract state that 59% of subjects described a fluctuating course. The Discussion states 50% for the same subjects. The gap is 9 points. No count is printed, so the paper does not show which value is correct.

Rerun of each finding under benign alternatives. For Table 5, a base of 150 gives 5.33% and reproduces the printed 5%, but the Table 5 footnote states the base is 141, so that alternative is excluded by the paper. For the 24-subject check, the alternatives above all fail. For the two gastrointestinal checks, the alternative bases (84, 141, 147 and 150) do not produce the printed figures: the 10% figure gives 6.7% to 11.9% and the 6% figure gives 6.7% to 11.9% on the same bases, never the printed value. For the 33% and 29% figures, the base of 150 reproduces the text but not Table 5. None of these reruns clears a finding under the rules for genuine non-findings.

Counts. This report ran 44 comparisons across 10 sealed checks (Table 1: 15; Table 2: 7; Table 5: 15; three text percentages against counts; four matched-claim comparisons). Of the 44, 36 reproduce and 8 do not: one in Table 5, three text percentages against their counts, and the four matched-claim comparisons. Table 3 has 8 further rows, which all reproduce on a base of 147 (150 less the 3 No answer responses), but 147 is not a printed token and so the check could not be sealed; those rows are recorded as unresolved in the examination inventory.

Discrepancies seen but not sealed. Each of the following was recomputed and is recorded as unresolved, with the reason.

1. The Abstract and Results state that 38% of subjects had more than six months from first symptom to illness. The count of 57 is the sum of three printed Table 3 rows (16, 11 and 30). The input-binding schema accepts one printed token or a two-operand sum, so the three-row sum cannot be bound. On 147, 57/147 = 38.8%, which rounds to 39%. On 150 it gives 38.0%. In the same paragraph, the 28% figure for onset within a month (41/147 = 27.9%) reproduces only on the 147 base. The paragraph therefore does not reproduce on one base, and the question is recorded as unresolved.
2. The Results state that responders were 95% Caucasian in the comparison with non-responders, and then that 97% of subjects were Caucasian. The first may come from recruitment records and the second from the survey. The paper does not print the source or base of each, so they are not a matched pair.
3. The Demographics paragraph states that Caucasian subjects make up 97% of the sample, with the remaining subjects African-American 1% (n = 1), Hispanic 1% (n = 2) and Asian 2% (n = 3). The three printed counts total 6, which is 4% of 150, implying Caucasian subjects are 96%. The printed shares total 101%. The Caucasian count is not printed, so no kernel mode binds the remainder.
4. The Illness Course paragraph gives pattern shares of 14%, 7%, 8%, 59% and 7%, which sum to 95%. No base or remainder category is printed.
5. The Illness Onset paragraph states that 85% (n = 123) noted a specific time their illness began. On 150, 123/150 = 82.0%. The figure reproduces only on a base of 144, which is 150 less the 6 subjects who could not remember a time before illness. The paper does not print 144 for this item.
6. The Illness Course paragraph states that 96% (n = 141) reported no improvement over time. On 150, 141/150 = 94.0%. On 147 it gives 95.9%. The base for this item is not printed.
7. The Illness Onset paragraph states that of the 40 subjects who selected one factor, 22% selected a life event. The value 9/40 = 22.5% sits on the rounding boundary, and the count of 9 is not printed.

Table 3, the Table 4 values other than the fatigue change, and the Table 6, 7 and 8 percentages were not checked as sealed claims, for the reasons given in the examination inventory. Table 6 and Table 8 have no printed counts or base. Table 7 prints a base of 150 but no counts.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism for each contingency finding is a printed count, a printed base and a printed percentage that do not agree under the kernel's rounding rule. For each of these, the count that would reproduce the printed percentage was computed from the rounding window of that percentage (the printed value plus or minus half a unit in its last printed digit, multiplied by the base).

Printed 5% of 141 gives a window of 4.5% to 5.5%, or 6.35 to 7.76 subjects, so the implied count is 7. Printed 15% of 150 gives 21.75 to 23.25, so the implied count is 22 or 23. Printed 10% of 84 gives 7.98 to 8.82, so the implied count is 8. Printed 6% of 150 gives 8.25 to 9.75, so the implied count is 9. For the fatigue change, a printed 23 would need 99% at onset or 74% at the survey, holding the other value fixed. These windows are derived by calculation, and none of these implied counts appears in the paper.

The printed counts reproduce the paper's table percentages under the same rule. Table 5 prints 49 and 44 out of 141, which give 34.8% and 31.2%. The text values of 33% and 29% sit at the printed counts on a base of 150. The sensitivity of each finding to the choice of base is set out in the Deterministic Forensic Verification section above.

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

Each finding was tested against the benign alternatives the paper leaves open, as described above. The paper does not state which base the Illness Course text uses, and the Table 5 footnote states 141. The paper does state that statistics were performed on the number of subjects answering each item. That sentence supports item-level bases, but it does not identify the base for the 38%, 85%, 96% or 28% figures, which is why those figures are unresolved rather than sealed. Rounding alone does not explain the discrepancies. Each of the three text percentages differs from its exact value by more than the half-unit rounding tolerance, each matched pair differs by more than the combined rounding of its two values, and the Table 5 discrepancy is a single printed cell that differs from its exact value by 0.67 points. The kernel treats each as a discrepancy, and each is recorded as one.

The findings concern descriptive counts and percentages. None of them changes the paper's stated ordering of onset factors (infection, then stress, then environmental exposure), or the ordering of the top symptoms. The headline impact is therefore recorded as not affecting the headline. One check is marked unclear: the Abstract's 59% for a fluctuating course would no longer be a majority if the Discussion's 50% is the correct value, although it would remain the most common pattern.

One item remains open for a human reviewer: the Abstract's 38% figure, which depends on a three-row sum that the schema cannot bind and on a base the paper does not state.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and text in the cached JATS XML. No figure images were examined, including Figures 1 to 4, and no pixel-level or graphical reading was performed. The paper's questionnaire data are not publicly available, so no raw data were available to recompute a value. The paper's sample was drawn from a clinic, a wait list, support groups and online forums, and the verdict makes no claim about its representativeness.

The checks use integer rounding for percentages printed without decimals. Where a printed percentage fell near a rounding boundary, the report says so. The examination inventory lists every claim that was not sealed and the reason. A claim recorded as unresolved may reproduce under a base the paper does not print, and the report does not claim otherwise.

The verdict is FINDING_CONFIRMED with a severity tier of tier 2 and no effect on the headline. The sealed findings are arithmetic discrepancies, not evidence about the cause of ME/CFS, the validity of the questionnaire, or the conclusions the authors draw from the data.
