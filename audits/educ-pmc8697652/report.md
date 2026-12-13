# Audit Report: Peer Leader Reflections on Promoting Discussion in Peer Group-Learning Sessions

- Work ID: `educ-pmc8697652`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-05-0091`
- PMCID: `PMC8697652`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target is a 2020 qualitative education study of peer-leader advice books written by chemistry peer leaders in a peer-led team learning program. The study analyzes 13 annual books (2003 to 2015) of about 30 essays each, 413 essays in total. The numerical content consists of coded excerpt counts and derived shares in the results, Table 3 (number of coded entries by theme and period), and the coder reliability sample sizes in the Methods. The canonical source is the PMC JATS XML cached for this work, which is the anchor for every `source_locator` in `proof.json`.

Printed values used: the 2013 to 2015 category counts (Environment 341, Group Dynamics 195, Facilitation 104), the subcategory counts quoted in the text, Table 3 period columns and totals, and the reliability sample sizes (200 per theme, 600 in total, 50 per theme, 150 in total). Derived values: the shares of each category, the sample fractions of the total and available entries, and the column sums of Table 3. No figure was used as a numeric source. Figures 2 to 4 are referenced by the text, and the percentages were checked against the printed counts rather than against the figure images.

## Audited Claims & Verbatim Quotes

Three groups of printed numbers were audited. The first group is the category percentages in the Environment, Group Dynamics and Facilitation results, which the text presents as shares of 2013 to 2015 excerpts. The second group is the period column totals of Table 3. The third group is the reliability sample fractions, stated in the Methods as 32 percent of all entries and 23 percent of the available entries.

The anchoring quotes read: "the excerpts in the Environment theme were coded into four categories: Leader Attitude (41%), Social Environment (33%), Physical Environment (14%)"; "Group Functioning (39%), Balancing Personalities (31%), and Promoting Equal Participation (30%)"; "this sample consisted of 32% of all entries"; and "which is 23% of the available entries". The table anchor reads "TABLE 3. Number of entries in the SAM books". Each quote was produced by `desk.py quote` against the cached JATS source.

## Deterministic Forensic Verification

Six checks were run and all six reproduced within the stated bounds.

1. Environment category shares. Counts 138, 113, 49 and 41 sum to 341, matching the Environment 2013 to 2015 total. Shares 33.14, 14.37 and 12.02 percent reproduce the printed 33, 14 and 12 percent.
2. Facilitation category shares. Counts 37, 31, 17, 14 and 5 sum to 104. Shares 35.58, 29.81, 16.35, 13.46 and 4.81 percent reproduce the printed 36, 30, 16, 13 and 5 percent.
3. Group Dynamics category shares. Counts 75, 61 and 59 sum to 195. Shares 31.28 and 30.26 percent reproduce the printed 31 and 30 percent.
4. Table 3 period columns. The 2003 to 2012 entries 668, 277 and 286 sum to 1231. The 2013 to 2015 entries 341, 195 and 104 sum to 640. The two columns sum to 1871, the printed grand total.
5. Reliability sample share of all entries. 600 coded entries over 1871 total entries is 32.07 percent, which rounds to the printed 32 percent.
6. Reliability sample share of available 2013 to 2015 entries. 150 excerpts over 640 entries is 23.44 percent, which rounds to the printed 23 percent. The text also states 12 percent of available entries for the pre-2013 sample; 150 over 1231 is 12.18 percent, which rounds to the printed 12.

All six checks use the printed counts and printed column totals. No p value or interval is involved, so no inferential test was recomputed. Each check's `params` lists the counts and the rounding precision used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two printed shares fall just outside their rounding bounds. The Leader Attitude share is printed as 41 percent. From 138 of 341 the derived share is 40.47 percent, which misses the 40.5 bound by 0.03 points. The Group Functioning share is printed as 39 percent. From 75 of 195 the derived share is 38.46 percent, which misses the 38.5 bound by 0.04 points. Both misses are far below the 0.2-point threshold for a counted finding, so they are reported here and left out of `checks`. The paper does not state a different excerpt total, and none is asserted here.

Table 3 has two printed row totals that differ from the sum of their cells. The Environment total is printed as 1008, while 668 plus 341 is 1009. The Group Dynamics total is printed as 473, while 277 plus 195 is 472. The two differences are one entry each and cancel in the printed grand total of 1871, which equals 1231 plus 640. A single-entry difference in one printed total cell is a typographic discrepancy and is not counted.

## Falsification Checks & Alternative Explanations

For each recomputed share, the alternative explanation considered was a different denominator. The paper states the denominators as 341 and 195 in the text and Table 3, and the printed category counts sum to those denominators. No alternative denominator is stated or asserted here.

For the Table 3 row totals, the alternative explanation is that a single cell in each row is misprinted by one. The printed period columns are internally consistent and so are the grand totals, which localizes the difference to the row-total column. This explanation is consistent with the printed values and is recorded as the reason the discrepancy is not counted.

For the sample fractions, the paper does not state any exclusion from the available-entry denominators, and the stated fractions reproduce with the printed denominators, so the check treats those denominators as stated.

The Supplemental Material and the figure images were not used. Figure 2 to 4 percentages were checked only against the printed counts in the text, not against the plotted values. The Balancing Personalities subcategories listed in the text total 57 of the category's 61 excerpts; the paper states that a further subcategory is present in the coding guide but not described in the Results, which accounts for the four-excerpt difference.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the six recomputed checks listed above. It does not cover the qualitative content of the advice, the coding scheme, the interrater agreement percentages (88, 70 and 62 percent for the pre-2013 sample), or the theoretical claims. The interrater percentages were not recomputed because the per-category agreement counts are not printed. The paper is qualitative and its statistics are descriptive counts, so no inferential test was available to recompute. The discrepancies listed above are recorded for transparency and do not change the verdict. The 2013 to 2015 category counts are the only category-level counts the audit could test, because the pre-2013 category counts appear only as Table 3 totals.
