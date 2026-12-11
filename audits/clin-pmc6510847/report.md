# Audit Report: Phase Ib study of pevonedistat, a NEDD8-activating enzyme inhibitor, in combination with docetaxel, carboplatin and paclitaxel, or gemcitabine, in patients with advanced solid tumors.

- Work ID: `clin-pmc6510847`
- Track: `clinical-trials`
- DOI: `10.1007/s10637-018-0610-0`
- PMCID: `PMC6510847`
- Journal: Investigational new drugs

## Target Work & Canonical Source Anchors

The target is an open-label, multicenter phase Ib dose-escalation study (ClinicalTrials.gov identifier NCT01862328, as printed in the article) of pevonedistat combined with docetaxel (arm 1), carboplatin plus paclitaxel (arm 2), or gemcitabine (arm 3) in adults with advanced solid tumors. The article prints a safety population of 64 patients (arm 1 n = 22, arm 2a lead-in n = 6, arm 2 n = 26, arm 3 n = 10), a DLT-evaluable population of 56, and a response-evaluable population of 54. Enrollment is printed as running from 10 June 2013 to 04 May 2015 at six US centers.

The canonical source for this audit is the PubMed Central JATS XML, `pmc_pmc6510847` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6510847&retmode=xml` with SHA-256 `c3584ebd8df35a491900d2fb07c78f322f6c6935492d5c1fa060524012dcc2cc`. The snapshot also lists five ClinicalTrials.gov records (NCT01814826, NCT01862328, NCT02610777, NCT03057366, NCT03268954). Only the article's own tables were recomputed here; the registry records were not compared with the article text, and the article's Online Resource supplements were not available to this audit.

The editorial metadata in the bundle records a received date of 2018-03-01, an acceptance date of 2018-05-11, and a publication date of 2018-05-21, with a turnaround field of 71 days. The field matches the 71 days from receipt to acceptance (derived). These dates were not used in any check.

## Audited Claims & Verbatim Quotes

The audit tested the counts and percentages printed in three tables, each restricted to the population label the table itself prints. Verbatim quotes below were extracted with `desk.py quote` against the cached JATS XML.

Table 1 reports sex by arm under the label "Patient demographics and baseline characteristics (safety population)". The printed gender row reads: "Male / female, No. (%) 30 (47) / 34 (53) 9 (41) / 13 (59) 2 (33) / 4 (67) 13 (50) / 13 (50) 6 (60) / 4 (40)".

Table 3 reports patients with at least one grade 3 or higher adverse event. The printed row reads: "Patients with one or more grade ≥3 AE, n (%) 53 (83) 18 (82) 4 (67) 21 (81) 10 (100)".

Table 4 reports best response under the label "Summary of best response to treatment (response-evaluable population)". The printed rows read: "SD, n (%) 29 (54) 9 (47) 3 (50) 12 (52) 5 (83) PD, n (%) 13 (24) 7 (37) 2 (33) 3 (13) 1 (17)", and the same table prints the ORR row as 12 (22), 3 (16), 1 (17), 8 (35), 0 (0).

The Results text on toxicity reads: "Fifteen (23%) patients experienced dose-limiting toxicities during cycle 1" (abstract), and "Of 15 patients with cycle 1 DLTs, 10 had liver function test (LFT) elevations (increased AST/ALT)" (Results). The DLT-evaluable denominator is stated in the text as "Fifty-six (88%) patients were included in the DLT-evaluable population." These toxicity statements were not used as check inputs; they were compared against Table 2 as described below.

Figure 1 (pharmacokinetic concentration curves) was not read for numeric values and is not part of any verdict.

## Deterministic Forensic Verification

Three kernel checks of type `contingency` were run, one per table. Each check takes the printed counts as a two-dimensional table with arms as rows, reports the printed row totals, and tests the printed percentages against the exact quotient from the counts. The stated safety or response-evaluable N was supplied as the stated subject count.

Check chk-1 covers Table 1 sex by arm. The arm cells are male and female counts of 9 and 13 (arm 1, n = 22), 2 and 4 (arm 2a, n = 6), 13 and 13 (arm 2, n = 26), and 6 and 4 (arm 3, n = 10). Row totals reconcile with the printed arm sizes, and the column totals (30 male, 34 female) sum to 64. Ten printed percentages were checked.

Check chk-2 covers Table 4 response by arm. The cells are CR plus PR, SD, and PD, with arm rows 3, 9, 7 (arm 1, n = 19), 1, 3, 2 (arm 2a, n = 6), 8, 12, 3 (arm 2, n = 23), and 0, 5, 1 (arm 3, n = 6). The row totals reconcile with the printed arm sizes, and the grand total of 54 matches the stated response-evaluable N. Fifteen printed percentages were checked, including the total column.

Check chk-3 covers Table 3 grade 3 or higher adverse events. The cells are patients with at least one such event and patients without one, by arm: 18 and 4, 4 and 2, 21 and 5, and 10 and 0. The row totals reconcile with the arm sizes, and the total of 53 with 11 without sums to 64. Five printed percentages were checked.

Across the 30 printed percentages, every value fell within the half-unit rounding interval of its exact quotient. The largest absolute gap was 0.37 percentage points, for arm 1 SD in Table 4 (9 of 19 gives 47.37 percent, printed 47). The smallest gap was zero. All three checks were run with the claimed verdict REPRODUCED_CLEAN, and each carries a methods quote that is the printed population label.

Two further arithmetic checks were made by hand from Table 2, and were not counted as kernel checks. The DLT-evaluable arm counts (3 plus 12 plus 5 in arm 1, 6 in arm 2a, 22 in arm 2 as 5 plus 5 plus 6 plus 6, and 8 in arm 3) sum to 56, which matches the printed DLT-evaluable population. The patients with a grade 3 or higher DLT (4, 2, 6 and 3 by arm) sum to 15, which matches the printed count of 15 in the abstract.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is a count-to-percentage mapping. Each printed percentage is the count divided by the arm denominator and rounded to a whole percent. Because the counts are integers, a single patient moving between cells changes a percentage by a fixed step equal to 100 divided by the denominator. The step sizes are 4.55 percentage points for arm 1 of Table 1 (n = 22), 16.67 for arm 2a (n = 6), 5.26 for an arm 1 responder (n = 19), and 1.56 for the full safety population (n = 64).

For the printed values to be reproduced, the stated count must be the one used. In chk-1, arm 1 female share of 59 is reproduced by 13 of 22 (59.09 percent). A count of 12 gives 54.55 percent, which would print as 55. In chk-2, arm 1 ORR of 16 is reproduced by 3 of 19 (15.79 percent). A count of 2 gives 10.53 percent, which would print as 11. In chk-3, arm 2a grade 3 or higher share of 67 is reproduced by 4 of 6 (66.67 percent), and 3 of 6 would print as 50.

Two derived denominators were compared in the text. The printed statement "Fifteen (23%)" uses the safety population of 64, where 15 divided by 64 is 23.44 percent. Using the 56 DLT-evaluable patients instead gives 15 divided by 56, which is 26.79 percent. The article does not state which denominator the percentage was intended to use. This is a presentation choice and was not counted as a discrepancy.

## Falsification Checks & Alternative Explanations

Each contingency check was run with the methods quote required by the taxonomy for the REPRODUCED_CLEAN verdict. No check returned a margin impossibility, so the footnote and missing-data fields required for a defect verdict were not triggered.

The main alternative explanation for a mismatch between a printed percentage and its counts would be a different denominator, such as a complete-case or safety subset. The arm sizes printed in each table sum to the stated totals (64, 54), so no alternative denominator was needed to reproduce any printed value.

A second alternative is that the printed percentages were computed from different counts than the ones printed. The checks reproduce every printed percentage from the printed counts within rounding, so this explanation is not needed for any of the 30 values checked.

Two discrepancies were noticed and not counted. First, the Results text states that 10 of 15 patients with cycle 1 DLTs had liver function test elevations. Reading the Table 2 DLT entries by arm gives 4 such patients in arm 1, 1 in arm 2a, 5 in arm 2, and 1 in arm 3, which totals 11. This count was read from the flattened text of Table 2 and the arm-level DLT entries are not unambiguous in that rendering, so the count is reported here as an unresolved difference rather than a confirmed one. Second, the Table 3 cell for myalgia in arm 3 is printed as "0" without a percentage, unlike the other cells. It is consistent with the row total of 13 and was not checked as a percentage.

## Limitations & Scope of Verdict

The verdict covers only the printed counts and percentages in Tables 1, 3, and 4 and the arm sizes they report. It does not cover the pharmacokinetic analysis, the Figure 1 curves, the Online Resource supplements (Supplementary Tables 1 to 3 are cited in the text but were not available to this audit), the ERCC1 H-score analysis (the text prints 21 evaluable patients with 10 high and 11 low), or the drug-related adverse event percentages cited in the text as 95 percent and 66 percent, which the text attributes to Supplementary Table 3.

No individual-level data were available, so no mean, standard deviation, or dose-normalized concentration was recomputed. Table 2 was checked only by the hand arithmetic described above, because no kernel check type covers a dose-escalation DLT tabulation.

The registry records in the snapshot were not compared with the article's enrollment or outcome statements, so no statement in this report concerns registration timing or endpoint drift.

The verdict is a narrow arithmetic reproduction of the printed tables. It is not a statement about the clinical conclusions, the appropriateness of the dose-finding design, or the interpretation of the response data.
