# Audit Report: Perspectives on the origin of language: Infants vocalize most during independent vocal play but produce their most speech-like vocalizations during turn taking.

- Work ID: `psyc-pmc9803194`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0279395`
- PMCID: `PMC9803194`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9803194` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9803194&retmode=xml` (SHA-256: `5a530320569d105808f24cdfdd54374438ee47654647b64ada0fdbeb22eb1636`)

This bundle audits a PLoS ONE observational report on 1,572 five-minute home-recording segments from 40 typically developing infants at 7.5, 9.5, and 12 months. The paper compares coder ratings of independent vocal play (VP) and vocal turn taking (TT) and examines canonical babbling ratios (CBR) across those categories. The verification used the PMC JATS full text. Figures and the supplementary Text and Table files are not in the cached source, and they were not read.

## Audited Claims & Verbatim Quotes

The Table 1 caption reads: "10.1371/journal.pone.0279395.t001 Table 1 Distributional statistics for VP and TT. The data revealed extremely different distributions of VP and TT for the 40 infants. All" The crosstabulation is introduced with: "at least half the time, and more than 60% were judged to have VP more than half the time. Crosstabulation analysis ( Table 1B ) shows that the great majority of segments had No TT while having Some VP, and it was extremely rare for segments to be judged as having Some TT and No VP (only 1%" The rating breakdown is described as: "(74%) were judged to have Some VP and No TT. Only 1% of segments showed Some TT and No VP. C. The data breakdown in terms of the individual 1-5 ratings provided by coders for each segment showed that there were no segments judged to have TT occurring throughout the segment (a rating"

Four statements in the text were compared with Table 1. The Results state "73% of the 1,258 segments with No TT were included within the 1,452 segments with Some VP". The Results also state "273 of the 314 segments coded as having Some TT were among the 1,452 that were coded as having Some VP". The Discussion states that turn taking occurred "as much as half the time in only 4% of the segments" and that VP was judged to occur "more than half the time" in "more than 60%" of segments. The Methods describe the segment base as "where all the human coding was conducted, twenty-one 5-minute segments were randomly extracted from each of the 196 all-day recordings, for coding in “Phase 1” of infant utterances. Following coding of each segment, coders completed" and report "consisted of 1,576 five-min segments".

## Deterministic Forensic Verification

The printed values are counts and percentages in Table 1 and the segment totals in the Methods and Results. Derived values are proportions of the printed totals and segment-weighted means reconstructed from printed group means. Three kernel checks were executed, all returning REPRODUCED_CLEAN.

- chk-1 (contingency, Table 1B crosstabulation): printed cells 99, 1159, 21, and 293 sum to 1572. Row totals 1258 and 314 and column totals 120 and 1452 match Table 1A. Printed proportions 0.06, 0.74, 0.01, and 0.19 reproduce as integer percentages (computed 6.30, 73.73, 1.34, and 18.64).
- chk-2 (contingency, VP ratings 1 to 5): 120, 212, 318, 440, and 482 sum to 1572. Computed percentages 7.63, 13.49, 20.23, 27.99, and 30.66 print as 8, 13, 20, 28, and 31.
- chk-3 (contingency, TT ratings 1 to 5): 1258, 262, 40, 12, and 0 sum to 1572. Computed percentages 80.03, 16.67, 2.54, 0.76, and 0.00 print as 80, 17, 3, 1, and 0.

Derived means that the printed 1-to-2 scale averages reproduce: VP 1.9237 (printed 1.92) and TT 1.1997 (printed 1.20). Pooled CBR from the printed syllable totals is 13,775 divided by 108,044, which is 12.75 percent.

Discrepancies not counted, listed for review:

(a) The Results give "73% of the 1,258 segments with No TT" as included in Some VP. Table 1B gives 1159 of 1258, which is 92.13 percent. The Discussion says "more than 90%," which matches the table. The 73.73 percent figure is 1159 of 1572, the whole sample, rather than of the No TT segments.

(b) The Results give 273 as the number of Some TT segments that are also Some VP. Table 1B gives 293, which is 93.31 percent of 314. The Discussion also uses 293. A value of 273 would leave 41 Some TT segments without VP, against the printed 21.

(c) The Discussion says VP occurred more than half the time in "more than 60%" of segments. Ratings 4 and 5 give 922 of 1572, which is 58.65 percent. Using the printed rounded proportions, 0.28 plus 0.31 is 0.59.

(d) The Discussion gives 4% for TT occurring as much as half the time. Ratings 3 to 5 give 52 of 1572, which is 3.31 percent. The printed 4% equals the sum of the printed rounded proportions (0.03 plus 0.01 plus 0.00), so this is a rounding artifact and is not counted.

(e) The Methods state that eight segments were selected from each of 196 recordings. That gives 1568 segments, against the printed total of 1576, which equals 197 times eight. The paper also states that four segments with no protophones were removed, which accounts for 1576 minus 1572 but not the recording count.

(f) The per-age means (13.4, 12.4, and 14.8 segments per infant) sum to 40.6, while 1576 divided by 40 is 39.4. Using the per-age denominators implied by the Methods (37, 40, and 39 infants), the per-age means bound the total between 1563.2 and 1574.8. The per-age denominators are inferred rather than printed, so this item is provisional.

(g) Segment-weighted means reconstructed from the VP split (0.027 over 120 segments and 0.119 over 1,452) lie between 0.1115 and 0.1125. Reconstructed from the TT split (0.105 over 1,258 segments, with a stated difference of 0.089 over 314 segments) they lie between 0.1222 and 0.1234. Both splits cover the same 1,572 segments, so the two cannot both be segment-weighted means of the same values. The Methods state that means were averaged within infant and age before analysis, which would explain the gap; this is not confirmed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For discrepancy (b), the printed Some TT row total of 314 and the No VP cell of 21 fix the Some VP cell at 293. A value of 273 for that cell would require the Some TT total to be 294, contradicting Table 1A.

For discrepancy (a), the counterfactual that 73 percent of the 1,258 No TT segments were in Some VP would require about 918 segments in that cell, while Table 1B prints 1159.

Single-cell changes are weakly detectable at integer percentages: changing 1159 to 1158 leaves the printed 74 percent unchanged (73.66 percent). The margins are the stronger constraint, since a change in any cell breaks the printed row or column totals unless another cell moves with it. The check is therefore most sensitive to the margins.

## Falsification Checks & Alternative Explanations

Each rating or cell check was tested at integer rounding, which is the precision the paper prints. No decimal convention beyond nearest integer was needed.

For discrepancies (a) through (c), the Results may use a subset of segments, such as only segments with protophones, but the text does not name one, and Table 1 covers all 1572 segments.

For discrepancy (g), the Methods describe averaging within infant and age, which would change the weights and explain the gap. The text does not give the segment-level means, so this alternative cannot be tested from the source.

For discrepancies (e) and (f), alternatives include excluded or re-recorded segments and unstated per-recording counts. Those details are not printed.

The coder-agreement correlations and the GEE and t-test statistics were not checked. They cannot be reproduced from printed summaries, since no standard deviations or individual data are given for the cells.

## Limitations & Scope of Verdict

The verdict covers three arithmetic checks on Table 1. It does not verify the inferential results (GEE, t-tests, Cohen's d, or coder-agreement statistics), which require data not printed in the source. The supplementary Text files and Tables S1 and S5 were not available, and the figures were not read. The discrepancies in the Results and Discussion are listed for review. They are not asserted as errors of intent or analysis, and the verdict does not evaluate the fitness-signaling hypothesis or the coding protocol.
