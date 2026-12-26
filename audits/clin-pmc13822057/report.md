# Audit Report: 1-year feasibility assessment of a children's physical activity implementation strategy with college student implementers in a rural middle school.

- Work ID: `clin-pmc13822057`
- Track: `clinical-trials`
- PMCID: `PMC13822057`
- Journal: Pilot and Feasibility Studies (2026)
- Registration: ClinicalTrials.gov NCT06602596 (the registry record was not retrieved for this audit and is not compared)

## Target Work & Canonical Source Anchors

- `pmc_pmc13822057` (`jats_xml`): PMC full-text XML, cached and hashed in `source_snapshot.json`.

The article is a one-year feasibility study of the Hoosier Sport program in one rural middle school. Its abstract reports 21 trained college student implementers and n = 83 children. The Results report retention, fidelity observations (SOSPAN), civic-attitude and agency measures, attendance hours and costs. Table 1 gives child attendance by grade and semester. The cached source contains no supplementary files, so no supplementary table was checked.

## Audited Claims & Verbatim Quotes

1. Enrollment count (Results, Recruitment): "Fifty-two percent of the total middle school students were recruited and enrolled ( n = 78)". Checked as chk-1 against the Retention paragraph and the Abstract.
2. Retention (Results, Retention): "This shows an 81.0% retention of college student implementers. Sixty-eight of the 83 enrolled middle school students stayed through the entirety of the study, demonstrating an 81.9% retention rate for child participants." Checked as chk-2 for the college students; the child count is printed as a word and is not bound.
3. Abstract: "The Hoosier Sport intervention involved enhanced sport-based physical education classes for n = 83 children." Checked as chk-1.
4. College student counts (Methods): "Twenty-one college students were recruited, 17 of which completed the intervention." With "(i.e., 21 total)" in the Results. Used as the source of the chk-2 counts.
5. Fall attendance (Results): "the middle school student participants were present with a mean average of 11.1 days or 69.6% of the intervention days (ranging from 6 days present to 15 days present)." Not sealed; see the unsealed list.

The quotes are verbatim from the cached PMC XML. Spacing inside numbers follows the extraction.

## Deterministic Forensic Verification

Two checks were sealed, one discrepancy and one reproduction.

- chk-1 (`claim_consistency`, mode `matched`, verdict CLAIM_CONSISTENCY_MISMATCH): the enrollment count of 78 in the Recruitment paragraph against 83 in the Retention paragraph. The gap is 5, against a matched tolerance of 1.0.
- chk-2 (`contingency`, reproduced): 17 of 21 college student implementers completed, which is 80.95%, printed as 81.0%.

Hand checks, derived values only (none sealed):

- Child retention: 68/83 = 81.93%, printed as 81.9%, which reproduces with 83. With 78 as the denominator it would be 68/78 = 87.18%.
- College student fall and spring counts: 9 of 12 (fall) and 8 of 9 (spring) give 17 of 21. The printed 81.0% reproduces.
- The sum of the two semester hour totals, 170 h + 184 h = 354 h, matches the Abstract. The total of 375 h + 372 h = 747 h and 317.25 h + 210.75 h = 528 h also reproduce. These are count-only sums and were not counted as substantive.
- Table 1 grade counts 24, 29 and 26 sum to 79 (derived), which matches neither 78 nor 83.
- The 94.12% AUS item equals 16/17 (derived). The count 16 is not printed.

Rows run: two sealed kernel checks. Count and percentage pairs written as digits were run where the count, denominator and percentage are all printed. Items printed as words, such as "Sixty-eight", "Twenty-one" and "Fifty-two percent", were not bound. The listed unsealed items below give their reasons.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mechanism for chk-1. The Recruitment paragraph prints 78 enrolled children. The Retention paragraph and the Abstract print 83. The child retention percentage (68 of 83) is consistent with 83. The paper does not state that the two figures describe different enrollment points. The gap of five children is not a rounding effect: the matched tolerance at zero decimals is 1.0. If the total behind "fifty-two percent" were printed, it would settle which count is the enrollment; the total is not printed. Derived: 78/0.52 = 150 and 83/0.52 = 159.6, so the percentage alone cannot select one value.

Mechanism for the fall attendance figures (unsealed). The printed fall planned days are 13, in the Results, in Table 1 and in the Discussion. The printed day means for each grade (10.3, 11.8 and 12) and the Table 1 fall percentages (64.2%, 73.8% and 75.0%) reproduce only with a 16-day denominator: 10.27, 11.81 and 12.00 days. With 13 days they would be 79.2%, 90.8% and 92.3%. The printed overall 69.6% also reproduces only with 16 days (11.1/16 = 69.4%, and 69.6% lies within the rounding bounds of 11.1, which are 11.05 to 11.15). The printed maximum of 15 days present exceeds the 13 fall days. The 16 days match the spring count, but the paper's Discussion states that all 13 fall days were completed.

Derived and printed values are labelled throughout. Printed values come from the cached XML. Derived values come from hand arithmetic on printed values. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

For chk-1, the alternative that 78 counts children enrolled at a different stage was considered. The Discussion reports mid-semester roster changes in the spring "which shifted who was able to be included in the final portion of the study", so enrollment did move during the study. The paper does not connect either 78 or 83 to a time point or to those changes, and the Abstract and Retention paragraph both use 83, so this reading is possible but is not stated in the text. The Table 1 counts sum to 79, which is a third value. The discrepancy therefore remains as printed.

For chk-2, the alternative denominators were considered: the printed 21 is the only denominator in the text, and the counts 9 + 8 and 12 + 9 both give 17 of 21. No alternative denominator is printed.

The fall attendance inconsistency has several explanations, none of which the paper states: a change in the number of fall days after the attendance tables were prepared, a miscount in the Table 1 denominators, or day means computed on a different calendar. The grade-level means cannot be weighted to the printed overall mean (11.1). Using the Table 1 counts 24, 29 and 26, the weighted mean is (24 x 10.3 + 29 x 11.8 + 26 x 12.0)/79 = 11.41, which differs from 11.1. The paper discloses roster changes midway through the spring semester, and the varying counts for each grade mean that the subset behind the overall figure cannot be fixed. Under the rule for weighted means with undisclosed n, this comparison is inconclusive and is not sealed.

Unsealed items, each with its reason:

- Fall mean 11.1 days or 69.6%, and the 6-to-15-day range: the printed 13 fall days cannot give 69.6% (11.1/13 = 85.4%), and a maximum of 15 days present exceeds 13. No kernel mode takes a mean of day counts.
- Table 1 fall percentages and the grade day means: they reproduce only with 16 days. The kernel has no mode for a percentage of days averaged over children.
- Grade-level counts 24, 29 and 26 (sum 79): the semester and enrollment point are not stated, and no total is printed.
- Per-student hours of 21.25 and 20.44: the denominators are not printed. The text says the averages exclude students who did not attend, but gives no count. The printed 9 fall and 8 spring implementers give 18.89 and 23.00 instead.
- "Less than or equal to 0.01%" of undergraduates: the school's undergraduate count is not printed. The printed university total is over 36,000, and 21 of 36,000 is 0.058%.
- "Sixty-eight of the 83": the count is printed as a word and cannot be bound. By hand, 68/83 = 81.93%, which reproduces the printed 81.9%.
- SOSPAN "69% of observations": the scan counts are not printed. The figure is the unweighted mean of 64% and 74%.
- AUS "94.12%": the count 16 is not printed. 16/17 gives the printed figure.
- "13 of the Hoosier Sport team members ... 72%": the team size is not printed. 13/18 = 72.2%.

## Limitations & Scope of Verdict

This verdict covers the printed numbers in the PMC full text, Table 1, and the Abstract and Results sentences that quote them. The cached source contains no supplementary files, and the registry record was not retrieved, so neither was compared. The verdict covers two sealed checks. The enrollment-count discrepancy is one printed value that appears three times (78 once, 83 twice) in the paper. The fall attendance figures carry a larger internal inconsistency (13 planned days against the printed percentages and day counts), but no kernel check can test it, so it is listed as unsealed rather than sealed. The verdict does not assess the feasibility conclusions, the quality of the measures, or the choice of thresholds, and it does not judge the costs or the civic outcomes, which the audit did not recompute.
