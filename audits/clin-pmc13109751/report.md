# Audit Report: Rapid improvement of itch with nemolizumab in atopic dermatitis and prurigo nodularis phase 3 studies.

- Work ID: `clin-pmc13109751`
- Track: `clinical-trials`
- DOI: `10.1111/jdv.70250`
- PMCID: `PMC13109751`
- Journal: Journal of the European Academy of Dermatology and Venereology : JEADV

## Target Work & Canonical Source Anchors

This paper is a post hoc analysis of four randomized trials: ARCADIA 1 and 2 (atopic dermatitis, pooled N = 1728) and OLYMPIA 1 and 2 (prurigo nodularis, pooled N = 560). The article's JATS full text (PMC13109751) was used as the canonical source for all quotes and for the single printed table (Table 1). Four ClinicalTrials.gov records (NCT03985943, NCT03989349, NCT04501666, NCT04501679) were cached as registry anchors. The registry records were not used for any sealed check in this audit. Precheck found one table, four figures, no supplementary files and no printed test statistics that could be recomputed from text alone.

## Audited Claims & Verbatim Quotes

The audit tested the demographic counts and percentages printed in Table 1. The main text states that "Patient demographics and disease characteristics were generally well-balanced between treatment groups across the respective AD and PN studies, as shown in Table 1." The text also reports Day 2 responder differences, for example "17.2% vs. 3.7% by Day 2; 95% CI = 6.8, 16.7; p < 0.0001" for OLYMPIA itch response, and "13.4% versus 4.3% (95% CI: 4.0-13.0; p = 0.0013)" for PN sleep response. The methods state: "The analyses were conducted on the intention-to-treat population, which included all randomized participants." Quotes were extracted with the desk quote tool and are carried in proof.json.

## Deterministic Forensic Verification

Ten categorical blocks of Table 1 were run through the contingency kernel. Each block has two arm columns, the active arm (nemolizumab) and placebo, with arm denominators printed in the table header (1142 and 586 for ARCADIA, 373 and 187 for OLYMPIA). Each printed percentage for the arm columns and the pooled total column was reproduced from its count and denominator at one decimal. Row totals were supplied and checked against the row sums. Column totals were checked against the arm denominators. All 10 checks reproduced: sex (ARCADIA), ethnicity (ARCADIA), race (ARCADIA), age group (ARCADIA), IGA (ARCADIA), sex (OLYMPIA), ethnicity (OLYMPIA), race (OLYMPIA), IGA (OLYMPIA) and lesion count (OLYMPIA).

Counts run: 11 categorical blocks in Table 1 were tested by hand (the 10 partitions above plus the OLYMPIA weight of 90 kg or more subgroup row, which is a subgroup and not a partition, so it was checked for percentages only). In total 87 printed percentage cells were reproduced; none failed the half-unit tolerance. Sealed checks: 10 contingency checks, all REPRODUCED_CLEAN. Rows run: 11 blocks. Rows sealed: 10 blocks.

Raw arm means in Table 1 (16 continuous rows: ARCADIA age, weight, BMI, EASI, PP-NRS, SD-NRS, BSA, SCORAD, DLQI and cDLQI; OLYMPIA age, weight, PP-NRS, SD-NRS, time since diagnosis and DLQI) were tested for conservation of the pooled mean from the two arm means and arm sizes, with each printed mean allowed a plus or minus 0.05 rounding bound. All 16 derived pooled-mean ranges intersect the printed pooled mean. These were computed but not sealed as checks, because the arm sizes used for continuous rows assume complete data for every patient. No standard deviations were checked.

Day 2 responder rows in the text were compared with their printed 95% confidence intervals by midpoint. The ARCADIA itch row (10.7% vs 2.9%, CI 5.6 to 10.1), the ARCADIA sleep row (9.9% vs 4.6%, CI 2.8 to 7.7) and the ARCADIA Day 14 row (25.5% vs 8.9%, CI 13.2 to 20.0) are internally consistent: the printed difference lies at or near the CI midpoint. Day 2 p-values could not be recomputed because the text does not print the test statistics or the responder counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the check path: each printed count is divided by its printed arm denominator, the quotient is rounded to one decimal, and the rounded value is compared with the printed percentage. A count would have to differ by about 0.05 percentage points of its denominator to change the printed value. For the ARCADIA sex row, 575 of 1142 gives 50.3503 percent, which rounds to the printed 50.4. This value sits 0.0003 percentage points above the boundary at 50.35, so a count of 574 would print as 50.3 and would not match. The row passes only because the count is exactly 575.

For the OLYMPIA ethnicity placebo cell, 21 of 560 gives exactly 3.75 percent, which rounds to the printed 3.8 under either the half-up or the half-even rule. No printed value in the sealed blocks missed its rounding tolerance, so no alternative count was needed.

Day 2 confidence intervals were examined as a sensitivity test. Two PN rows do not center on their printed differences. OLYMPIA itch on day 2 has a crude difference of 17.2 minus 3.7 = 13.5 percentage points, with a printed CI of 6.8 to 16.7 (midpoint 11.75). PN sleep on day 2 has a crude difference of 13.4 minus 4.3 = 9.1 points, with a printed CI of 4.0 to 13.0 (midpoint 8.5). A Wald interval from the crude proportions and the arm sizes 373 and 187 would be about 8.8 to 18.2 for itch, not the printed 6.8 to 16.7. The paper states that these CIs are strata-adjusted Mantel-Haenszel intervals. A stratified point estimate can sit away from the crude difference, so this mismatch disappears under a plausible alternative the paper discloses. It was not counted.

## Falsification Checks & Alternative Explanations

Alternative explanations for the printed percentages were checked. The denominators used are the arm totals printed in Table 1, which the methods describe as the intention-to-treat population. A different denominator (for example, patients with available data) would change the percentages for categories with missing data. The Not reported or unknown rows are listed as printed, and the column totals reconcile without them being excluded. No subgroup in Table 1 was found to be a partition that fails to sum.

The following discrepancies were seen and not counted, for stated reasons:

- OLYMPIA day 2 itch: printed difference 13.5 points, CI midpoint 11.75 points. Not counted; the paper reports strata-adjusted CIs and the stratified point estimate is not printed (see the counterfactual section).
- OLYMPIA day 2 sleep: printed 13.4 versus 4.3 (crude difference 9.1), CI midpoint 8.5. Not counted for the same reason.
- Table 1 OLYMPIA DLQI placebo cell reads "16.9 w6.8", which contains a stray character. This is a single-cell typo that the table's other cells and the text do not contradict, so it was not counted.
- The text reads "Dsay 2" for "Day 2" in the OLYMPIA results sentence. This is a printed typo with no numeric effect.

Near-threshold rows: ARCADIA sex, nemolizumab column (575 of 1142, 0.0003 points from a rounding boundary); OLYMPIA ethnicity, placebo column (21 of 560, an exact tie at 3.75 that prints as 3.8). Both pass the half-unit kernel tolerance. Nothing in Table 1 missed the tolerance.

## Limitations & Scope of Verdict

The verdict covers the demographic counts and percentages in Table 1, and the arithmetic of the pooled means in that table. It does not cover the Day 2 responder p-values, the Day 14 values, the Week 16 predictive percentages, the sleep response analyses in the text beyond the CI midpoint comparison, or any figure. The figures (four in the main text, showing daily responder curves) were not read off their images in this audit, so no value in them is used or reported. The four ClinicalTrials.gov records were cached but were not compared against the paper's analysis populations, because the paper's analyses are post hoc and the registry comparison was not needed for the sealed checks. No supplementary tables were available. The sealed verdict is REPRODUCED_CLEAN with ten substantive checks. It is limited to recomputable tables and does not assess the efficacy conclusions or the trial design.

Values in this report are of three kinds. Printed values are those in the article text or Table 1. Derived values are those computed in this audit from printed counts, denominators or CI limits, including the pooled means, the Wald comparison and the midpoints. The figure-image values are none, since no figure was read. This report counts 10 sealed checks, 11 table blocks run, and 87 printed percentage cells reproduced.
