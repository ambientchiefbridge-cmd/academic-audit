# Audit Report: Rosie en Español, a Chatbot-Delivered Intervention for Spanish-Speaking, US-Based Latina Mothers: Pilot Randomized Controlled Trial.

- Work ID: `psyc-pmc13737348`
- Track: `psych-behavior`
- DOI: `10.2196/101898`
- PMCID: `PMC13737348`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

The single canonical source is the PMC JATS XML for PMC13737348 (SHA-256 `aab595ab00d625f1280309d5ce116055b408f41b0bc12b5e022f2feb1fdcba2c`, recorded in `source_snapshot.json`). The paper reports a 3-month pilot randomized controlled trial of Rosie, a Spanish-language AI chatbot, against a book club comparison condition, with 30 randomized participants (15 per arm). Table 2 prints group sizes of 15 (Rosie) and 13 (book club) at follow-up. The Methods state that analytic sample sizes varied by outcome because of item-level missingness, and that denominators are reported separately for each table and outcome. The precheck found seven tables, three figures, no NCT identifiers, retracted_refs=0 and external_checks=0. The regression sensitivity analysis is cited to Multimedia Appendix 2, which is not part of the cached source.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 1 to 5, the printed P values in Table 1 and Table 2, the Fisher-test P value for any emergency department visit, four percentages in the Results text, and the anxiety change in the Abstract. Representative printed text includes the Results sentence "Of 305 ratings provided, 92.3% (n=281) were positive ratings", the Results sentence "At least half of the time, 28.5% (4/14) of participants reported clicking", the Results sentence "At least 64.3% (10/14) of participants reported using each of Rosie's nonchatbot features", and the Abstract phrase "mean change −2.00, SD 2.94; P=.02". The Table 1 pregnancy block prints ".14" beside the rows "No 7 (46.7) 12 (80.0)" and "Yes 8 (53.3) 3 (20.0)". The Table 2 row "Pre- to posttest change" prints the Rosie and book club changes with their SDs and the between-group P values ".47", ".65" and ".18".

## Deterministic Forensic Verification

The proof contains 21 checks. Fifteen are REPRODUCED_CLEAN and six are findings. Twelve clean checks recompute counts, totals and printed percentages (chk-2 to chk-13). One (chk-17) compares the Abstract with Table 2 and is documentary. Two (chk-20 and chk-21) test whether a printed mean and SD can come from whole-number scores. A P value is sealed only for two-by-two tables, because the kernel does not run the Fisher-Freeman-Halton test on tables with more than two rows.

Findings. None changes a significance decision.

1. chk-1, Table 1 pregnancy block (tier 3). Counts [[7,12],[8,3]] with column totals 15 and 15. The two-sided Fisher exact P is 0.128, which prints as .13. The Yates-corrected chi-square gives 0.130 and the uncorrected chi-square gives 0.058. The printed .14 does not follow from any of the three. The four percentages in the block reproduce.
2. chk-14, Results text "92.3% (n=281)" (tier 2). 281/305 = 92.13%, which prints as 92.1.
3. chk-15, Results text "28.5% (4/14)" (tier 3). 4/14 = 28.57%, which prints as 28.6.
4. chk-16, Results text "At least 64.3% (10/14)" (tier 2). 10/14 = 71.4%. The printed 64.3% corresponds to 9/14, which is the Table 5 video library row (1 + 1 + 3 + 4 = 9 of 14 at least a few times).
5. chk-18, ratings figure caption "7.7%, n=24" of 305 ratings (tier 2). 24/305 = 7.87%, which prints as 7.9. This is the complement of finding 2.
6. chk-19, Table 2 book club pretest stress mean 26.60 (tier 2). The column header gives n = 13. The Perceived Stress Scale total is a sum of whole-number items, and no whole-number total divided by 13 prints as 26.60: 345/13 = 26.54 and 346/13 = 26.62. The mean is possible at n = 15 (399/15), the size of the randomized arm.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The book club stress row does not close. The printed means 26.60 and 22.23 differ by 4.37, while the printed change is 4.62. A change of 60/13 = 4.62 and a posttest mean of 289/13 = 22.23 require a pretest mean of 349/13 = 26.85 for the same 13 people. The printed numbers fit a pretest mean taken over all 15 randomized participants and a change taken over the 13 who completed follow-up. The paper does not print a separate n for that cell.

Table 2 prints means and SDs but no t statistics, so its P values were recomputed by hand and carry no kernel verdict. The result depends on which SD the paper printed. If the SDs use the divisor n - 1, many of the printed mean and SD pairs cannot come from whole-number scores, including Rosie depression at pretest (3.93, 3.82) and the book club anxiety change (-1.46, 3.00). If the SDs use the divisor n, every pair in Table 2 is possible except the 26.60 cell above. The paper does not state the divisor. The Table 7 confidence intervals point the same way: converting the Table 2 SDs from divisor n to n - 1 gives -2.52 to 1.18, -3.69 to -0.32 and -19.65 to -4.75, against the printed -2.51 to 1.18, -3.69 to -0.31 and -19.65 to -4.75.

With the divisor n reading, the paired and pooled t tests give the following P values over the rounding range of the inputs.

- Rosie depression change: 0.445 to 0.453, printed .45.
- Rosie anxiety change: 0.023 to 0.024, printed .02.
- Rosie stress change: 0.003, printed .003.
- Book club depression change: 0.809 to 0.822, printed .81.
- Book club stress change: 0.304 to 0.305, printed .30.
- Between-group anxiety: 0.641 to 0.654, printed .65.
- Between-group stress: 0.177 to 0.178, printed .18.
- Book club anxiety change: 0.116 to 0.119, printed .11. This prints as .12.
- Between-group depression: 0.632 to 0.646, printed .47.

The between-group depression value is the one large gap. Welch's test gives 0.623 to 0.637. Reading the SDs with divisor n - 1 gives 0.610 to 0.634. A P value of .47 needs a t statistic of about 0.73, and the printed summaries give about 0.48. Both .47 and .64 are non-significant.

The sensitivity analysis that excludes the PHQ-9 outlier (pretest 4, posttest 12) agrees with the full-sample means. The full-sample sums are 59 and 49 across 15 participants. Removing the outlier gives 55/14 = 3.93 and 37/14 = 2.64, as printed, and a mean change of -18/14 = -1.29.

## Falsification Checks & Alternative Explanations

For the pregnancy block, the Fisher exact, Yates and uncorrected chi-square variants were run, and none rounds to .14. For the four percentages, the counts and denominators are the ones printed beside them, and 92.13, 7.87, 28.57 and 71.43 are not near a rounding boundary. Truncation would give 28.5 for 4/14, but it does not give 92.3 or 7.7.

For the 26.60 mean, the Methods state that "Analytic sample sizes varied by outcome because of item-level missingness at follow-up" and that denominators are reported separately. The Table 2 column prints only n = 13, and no footnote assigns another n to this row. A pretest mean over all 15 randomized participants would explain the value. That reading means the pretest cell and the change cell describe different groups of people under one column header.

The Table 1 education, income, country and marital status P values, and the Table 2 emergency department P value, come from an exact test on more than two rows. An exact enumeration outside the kernel gives 0.232 (printed .23), 0.171 (printed .17), 0.376 (printed .37), 0.051 (printed .05) and 0.533 (printed .54). Country of origin and emergency department visits each differ by one unit in the last digit. They carry no kernel verdict.

Other items without a check: the Table 1 "Parenting" row prints a stray "12" in the Rosie column with no percentage, and the remaining Parenting cells repeat the pregnancy counts with the categories reversed. The Results text gives an age difference at P = .02 from a rank test, which needs individual data. The well-baby visit rows also use rank tests. The Results describe weekly use as "More than 67% (10/15)"; 10/15 is 66.7%, which rounds to 67, so the number agrees and the words "more than" overstate it.

## Limitations & Scope of Verdict

The verdict covers the printed contents of the cached JATS XML: the seven tables, the text, the Abstract and the figure captions. The figures were not examined as images. Multimedia Appendix 2 was not available, so the adjusted regression results were not checked. The Table 2 P values were recomputed from printed means, SDs and group sizes, so that comparison tests whether the printed numbers agree with each other. It does not test the authors' analysis files.

The overall verdict rests on the six sealed findings. Each is a printed value that does not follow from the numbers beside it, and none changes a conclusion. All reported between-group comparisons are non-significant under printed and recomputed values, and the within-group anxiety and stress reductions in the Rosie arm remain significant. The audit does not assess the trial design, the sample size or the clinical conclusions, and it does not establish why any printed value differs from the recomputed value.
