# Audit Report: Reproducibility of Search Strategies Is Poor in Systematic Reviews Published in High-Impact Pediatrics, Cardiology and Surgery Journals: A Cross-Sectional Study.

- Work ID: `clin-pmc5036875`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0163309`
- PMCID: `PMC5036875`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2016 cross-sectional study of systematic reviews published in 2012 in ten Surgery, ten Pediatrics and ten Cardiology journals. The Results section reports 272 included articles. Table 1 gives the per-journal counts, which sum to 143 Surgery, 78 Pediatrics and 51 Cardiology articles. The study codes each article for reported search elements and for whether one or more search strategies were reproducible, and it compares disciplines using chi-square tests and bivariate and multivariable logistic regressions. The article prints seven tables and one figure. The canonical source is the JATS XML record for PMC5036875 retrieved by the audit toolchain, anchored by the SHA-256 digest in `source_snapshot.json`. The precheck found three supplement files, which were not analyzed.

Derived quantities below include discipline-level proportions (count divided by the discipline total), two-by-two chi-square statistics built from the Table 2 counts, and log-scale odds ratios with Wald confidence intervals built from the same counts. Each derived value is labeled where it appears.

## Audited Claims & Verbatim Quotes

Three printed statistics were audited. The first is the Table 2 reproducibility row "Any Search Strategy was Reproducible", where the footnote marks the Pediatrics versus Surgery comparison as p less than .001 and the Pediatrics versus Cardiology comparison as p less than .01. The second is the Table 6 bivariate odds ratio for Cardiology versus Surgery, printed as 1.94 with a 95% interval of .82 to 4.60. The third is the Table 2 and Table 6 pattern of Pediatrics versus Surgery, printed as 5.82 for the bivariate odds ratio.

The methods anchor used for the chi-square checks is the sentence stating that a global chi-square test compared disciplines. The methods anchor for the odds ratio is the sentence stating that bivariate logistic regressions were fitted with odds ratios and 95% confidence intervals. Printed numeric cells are cited as values. The source locators for every counted check are stored in `proof.json`.

## Deterministic Forensic Verification

Three checks were counted and all three reproduce. For the Pediatrics versus Surgery comparison on reproducible articles, the 2 by 2 table is 33 reproducible and 45 not among 78 Pediatrics articles, against 16 reproducible and 127 not among 143 Surgery articles. The uncorrected Pearson chi-square is 28.32 with one degree of freedom, and the Fisher exact p is about 3.6 times 10 to the minus seven. The printed footnote mark p less than .001 is reproduced.

For Pediatrics versus Cardiology, the 2 by 2 table is 33 of 78 against 10 of 51. The uncorrected chi-square p is .0075 and the Fisher exact p is .0080. The printed mark p less than .01 is reproduced. For Surgery versus Cardiology, the uncorrected p is .130 and the Fisher p is .152, and the table prints no mark, which is consistent.

For Cardiology versus Surgery, the bivariate odds ratio from the counts is 1.936, with a Wald 95% interval of .815 to 4.598. Rounded to two decimals, these are 1.94, .82 and 4.60, matching Table 6. The printed interval is therefore consistent with a log-scale Wald interval from the Table 2 and Table 5 counts. The Pediatrics versus Surgery bivariate odds ratio recomputes to 5.82, matching the printed value, and its Wald interval is 2.93 to 11.57. The printed interval of 2.03 to 11.58 is discussed below.

Proportions in the Any Search Strategy row were also recomputed from the discipline totals: 16 of 143 is 11.2 percent, 33 of 78 is 42.3 percent, 10 of 51 is 19.6 percent, and 59 of 272 is 21.7 percent. These round to the printed 11, 42, 20 and 22 percent. The Table 7 column sums also match the printed totals: 272 articles, 59 reproducible, 230 PRISMA diagrams and 45 librarian or information specialist mentions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each counted check. Printed counts from Table 2 and Table 5 form a two by two table, the chi-square statistic and Fisher p are computed from that table, and the result is compared with the printed significance mark. For the odds ratios, the log odds ratio and its standard error are computed from the counts, and the interval is compared with the printed interval. Printed values are the counts, the odds ratios, the intervals and the significance marks. Derived values are the odds ratios, chi-square statistics, Fisher p values, Wald intervals and proportions. No figure image was used.

The rounding sensitivity is small for the counted checks, with one exception. The Cardiology versus Surgery lower limit recomputes to 0.8152, which rounds to .82 only because it sits just above the .815 boundary; a value below .815 would print as .81. This is recorded as a rounding-boundary match. The Pediatrics comparisons are far from any rounding boundary. A counterfactual check on the Pediatrics versus Surgery interval gives a lower limit of about 2.93 under the Wald method, which is the value consistent with the printed odds ratio of 5.82 and the printed upper limit of 11.58 on the log scale.

## Falsification Checks & Alternative Explanations

The counted checks use the disciplines and counts printed in Table 2 and Table 6. The chi-square checks use the Table 2 denominators, which are the discipline totals for the "Any Search Strategy" row because that row does not carry the multi-database footnote. The "All Search Strategies" row carries that footnote, its denominators are not printed, and it was not checked.

Discrepancies seen but not counted:

- Table 6, Pediatrics versus Surgery bivariate interval printed as 2.03 to 11.58. The odds ratio of 5.82 and the upper limit are consistent with a lower limit of about 2.93, so the printed lower limit appears to be a single-cell misprint. It was not counted as a finding.
- Table 6, Pediatrics versus Surgery upper limit: 11.58 printed against 11.57 recomputed. The difference is under 0.2 point.
- Table 2 and Table 3, Cardiology limits row: Table 2 prints 39 (77) and Table 3 prints 39 (76). The count of 39 of 51 is 76.5 percent, so the Table 2 value is one point high. Because the two tables disagree on the same cell, this is treated as a single-cell inconsistency.
- Results text: the abstract and Results state 272 articles from 25 journals. Table 1 and Table 7 each list 26 journals with at least one included article (Table 1 lists 30 journals, four with zero included). The count of 25 in the text is not reconciled with the tables. The mismatch was noted but not counted.
- Results text: 13 percent of articles provided a reproducible strategy for all databases, while Table 2 prints 31 (14). The denominator for the "All Search Strategies" row is not printed. Table 2 and the text are consistent with different denominators: 31 of 214 to 229 rounds to 14 percent, and 31 of 230 to 247 rounds to 13 percent. The denominator is not printed, so the two cannot be separated.
- Table 7 reporting-guideline column sums to 150, while Table 5 prints 152 for reporting or conduct standards mentioned. The two columns may use different definitions, so the mismatch was not counted.
- Table 6, Pediatrics versus Surgery multivariable entry is printed with a doubled parenthesis and was not checked.

Alternative explanations for the counted checks were considered. The Results describe a global chi-square test, and the uncorrected Pearson test and the Fisher exact test reproduce the printed footnote marks. A continuity-corrected test does not: for Pediatrics versus Cardiology the corrected p is .013, which would not carry the p less than .01 mark. The printed marks are therefore consistent with the uncorrected or exact test, which is the reading used for the counted check.

## Limitations & Scope of Verdict

The verdict covers three counted checks: two Table 2 two by two comparisons and one Table 6 interval consistency check. The multivariable model results, the "All Search Strategies" row, the Table 5 and Table 7 cross-tabulations beyond the totals, and the three supplement files were not recomputed. Table 6 multivariable values depend on model inputs that are not printed in full, so they were not reproduced. The article is a 2016 study of 2012 publications, and the verdict concerns the printed values only. It does not assess the search strategies themselves, the coding of individual articles, or the substantive conclusions about reproducibility.
