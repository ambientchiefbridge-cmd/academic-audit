# Audit Report: Which Data Do Elementary School Teachers Use to Determine Reading Difficulties in Their Students?

- Work ID: `educ-pmc8358535`
- Track: `education-policy`
- DOI: `10.1177/0022219420981990`
- PMCID: `PMC8358535`
- Journal: Journal of learning disabilities
- Overall verdict: FINDING_CONFIRMED (two tier-3 rounding-level discrepancies in Table 1; both do not affect the headline result)

## Target Work & Canonical Source Anchors

- `pmc_pmc8358535` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8358535&retmode=xml` (SHA-256: `0a61d99df220ae3298a50548b366e6682b8aed60865bd2b049a09b9620b932d2`). The source was read from the JATS XML. The PDF was not retrieved.

The study reports a German sample of 64 third-grade teachers and 697 students in the group sessions, with 370 students in the individual sessions (text, Participants). Teachers rated each student as not, potentially or definitely needing a reading intervention, and those ratings were compared with weighted kappa (kw) against grouped standardized scores for word, sentence, text and spelling tests (Table 3, Table 4). Multilevel regressions (Table 6, Table 7) relate the ratings to the student scores and class means. The audit used the six tables and the full results and discussion text.

## Audited Claims & Verbatim Quotes

Table 1 (background characteristics) prints counts and percentages for the group sample and the individual sample. The two denominators used are 697 (text: "Of the remaining 697 children") and 370 (text: "teachers nominated 370 (53%) students"). Footnote a states that the parent-information rows are "Based on the information given by 91% of the parents."

Verbatim Table 1 rows used: "Monolingual German 414 60 163 44", "Received support a , c 42 61 9 16", "Other impairments a , d 119 19 69 22".

Table 3 prints four 3 x 3 teacher-by-test contingency tables with weighted kappa footnotes (a = 0.28, b = 0.37, c = 0.242, d = 0.56). The results text states that agreement was "moderate for both text reading and spelling". Table 4 prints the differences between these agreements, for example "Text reading versus word reading 0.14 0.05 0.05 0.23".

## Deterministic Forensic Verification

Checks sealed in this bundle (8 checks, counted from the verify output):

- Two FINDING_CONFIRMED checks (CONTINGENCY_MARGIN_IMPOSSIBILITY class, tier 3, does not affect the headline):
  1. Group-sample language background: 414/697 = 59.40 (printed 60), 106/697 = 15.21 (printed 15), 177/697 = 25.39 (printed 25). The first cell is 0.60 points from its printed value, outside the 0.5 half-unit.
  2. Group-sample literacy impairment, "Received support": 42/68 = 61.76 (printed 61). The miss is 0.76 points, outside the 0.5 half-unit.
- Six REPRODUCED_CLEAN contingency checks (passing): group gender (386/697 = 55.38, 311/697 = 44.62); individual gender (199/370 = 53.78, 171/370 = 46.22); individual language (163/370 = 44.05, 49/370 = 13.24, 158/370 = 42.70); individual received support (9/57 = 15.79); individual other-impairment support (21/69 = 30.43); group other-impairment support (45/119 = 37.82).

Table 1 percentage cells run: 18. Sealed: 14 (the eight checks above contain 14 of them). Not sealed: 4 (see the next paragraph).

Not sealed, Table 1 impairment rows. Printed: literacy impairments 68 (11) and other impairments 119 (19) in the group sample; literacy 57 (18) and other 69 (22) in the individual sample. Footnote a says these rows are based on the 91% of parents who gave information. The number of parents is not printed. For the group sample, 91% of 697 is 634.3, and 68/634 = 10.73 (printed 11) and 119/634 = 18.77 (printed 19) both reproduce. For the individual sample, 91% of 370 is 336.7, and 57/337 = 16.9 and 69/337 = 20.5 do not reproduce the printed 18 and 22. The printed individual values imply a base between 309 and 320. The paper does not state that base, so these four cells are listed here and not sealed as findings.

Table 3 (teacher-by-test contingency). Every row total (352, 172, 173), every column total, the diagonal sums (388, 402, 406, 431) and the total of 697 reproduce in all four blocks. The two percentages in the results text reproduce from Table 3 counts: 173/697 = 24.82 (text 24.8) and 172/697 = 24.68 (text 24.7). Count sums alone are not substantive checks and are not sealed.

Weighted kappa, recomputed by hand. The paper states squared-distance weights (Cohen, 1968). Recomputing from the Table 3 counts with those weights gives: word 0.2844 (printed 0.28), sentence 0.3730 (printed 0.37), text 0.4201 (printed 0.242), spelling 0.5555 (printed 0.56). Linear weights do not reproduce any of the four printed values (0.2401, 0.3077, 0.3465, 0.4752), so the squared weights are the ones the paper used. Three printed values reproduce. The text-reading value does not.

This discrepancy is supported by the paper's own Table 4 and text. The Table 4 point values match differences of the recomputed kappas: spelling minus word 0.271 (printed 0.27), spelling minus sentence 0.183 (printed 0.18), spelling minus text 0.135 (printed 0.14), sentence minus word 0.089 (printed 0.09), text minus word 0.136 (printed 0.14), text minus sentence 0.047 (printed 0.05). Those Table 4 differences are consistent with a text-reading kappa of about 0.42. With the printed 0.242, the text-minus-word and text-minus-sentence differences would be negative, but Table 4 reports them as positive. The results text also says agreement was "moderate" for text reading, which matches 0.42 and not the printed 0.242 on the Landis and Koch bands the paper cites. No check type in this set computes weighted kappa, so this discrepancy is reported here and is not sealed as a kernel finding.

Table 4 (bootstrap differences). The means reproduce the recomputed kappa differences above. The confidence limits come from a 1,000-draw bootstrap and cannot be reproduced from printed values, so the limits are not tested. The significance statements in the text (spelling above all reading tests; text and sentence above word) match the printed limits.

Table 6 and Table 7 (multilevel coefficients). Each coefficient row was checked by hand: 27 rows (Table 6: 6 group-sample rows and 15 individual-sample rows; Table 7: 6 rows). For each row the printed t lies inside the range obtained from the half-unit rounding bounds of beta and SE, and the printed significance stars agree with the printed t (for example, individual Model 5 text reading t = -3.29 with two stars, which corresponds to p of about .001). Rows were not sealed with regression_consistency, because none carries a discrepancy.

Table A1 (correlations, appendix). All 45 printed correlations were tested by hand with the t statistic for Pearson r at n = 697 (variables 1 to 8) and n = 370 (variables 9 and 10, which exist only for the individual sample, as Table 2 states). Every printed significance symbol agrees: the three 'c' entries (p > .05) are p = .084, .055 and .179 at n = 370, the 'a' entries (p < .01) are p = .002, and the 'b' entries (p < .05) are p = .021. Every unmarked correlation has p < .001 at its n. These were computed outside the nhst kernel and are not sealed.

Table A2 (model comparisons). The six chi-square values (90.77, 88.01, 28.94, 38.07, 20.44, 13.01, each with df = 1) print p < .001, and each is above the chi-square value for p = .001 at df = 1 (10.83). The printed values are consistent.

Table 2 (descriptives and reliability). Means, SDs and T-values depend on norm tables that are not printed, so they cannot be recomputed. The sample sizes 697 and 370 agree with Table 1, Table 3 and the text. The text values 10.89 students per class (697/64 = 10.89) and 5.78 individual-session children per class (370/64 = 5.78) reproduce.

Table 5 (teacher self-reports on a 1 to 5 scale). The items are single whole-number ratings with n of 53 or 52. All eight means and all eight mean and SD pairs are arithmetically possible at the printed precision (GRIM and GRIMMER logic, run by hand). No discrepancy was found and no check was sealed on them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the group-sample language row, the printed values 60, 15 and 25 sum to 100. Largest-remainder rounding of 59.40, 15.21 and 25.39 gives 60, 15 and 25, which is one benign convention that would reproduce the row. The paper does not state a rounding method, so the check was kept as a finding; this choice does not change the result.

For the group-sample literacy support row, the row's own printed base is 68. The value 61 is reproduced by base 69 (42/69 = 60.87) but 69 is not printed. A base smaller than 68, which missing answers would produce, gives a higher percentage and moves further from 61. The row was therefore tested against the printed base.

Sensitivity: the two sealed discrepancies are 0.60 and 0.76 points at whole-percent precision. Each is about 1.2 to 1.5 times the half-unit. Neither changes a printed count, a total or a comparison in the text.

## Falsification Checks & Alternative Explanations

- Rounding: the half-unit tolerance at whole-percent precision is 0.5 points. Both sealed misses exceed it. The largest-remainder convention is the only benign alternative found for the language row, and it is noted above.
- Denominator: for the language row, the text base 697 is the only printed group-sample base. The footnote base (91% of parents) applies to the impairment rows, not to the language rows. For the literacy support row, footnote a was considered. It cannot explain the row, because the support count is a subset of the literacy count printed in that same row.
- Sample overlap: the individual sample is the 370 nominated children stated in the text. The group sample of 697 is stated in the text and Table 2. Table 1 counts agree with both.
- Kappa: the paper's stated squared-distance weights reproduce three of the four printed kappas exactly to two decimals. An alternative weighting, such as linear weights, reproduces none. No other interpretation reproduces 0.242 from the printed counts.
- Impairment rows: the footnote 91% base is the paper's own explanation. The individual rows do not reproduce under it, and the paper does not state the individual base, so those rows are listed above and not sealed.

## Limitations & Scope of Verdict

This audit covers the printed values in the JATS XML: Tables 1 to 7, the text of the results and discussion, and the sample descriptions. Appendix Tables A1 and A2 are in the same XML and were compared by hand, as described above, but no check was sealed on them. The raw data were not available, so no check recomputes a statistic from individual records. Bootstrap confidence limits, multilevel model estimates and Table 2 norm-based T-values are not reproducible from printed values and were not tested. The weighted kappa values were recomputed by hand with the paper's stated weights, and no kernel check covers that statistic, so the discrepancy in the text-reading kappa is a reported observation and not a sealed kernel finding.

The overall verdict is FINDING_CONFIRMED on two tier-3 percentage discrepancies in Table 1 that do not bear on the headline result. The verdict does not cover the correctness of the regression models, the bootstrap differences or the interpretations of the paper.
