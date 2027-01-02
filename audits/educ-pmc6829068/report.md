# Audit Report: Expert-Novice Comparison Reveals Pedagogical Implications for Students' Analysis of Primary Literature

- Work ID: `educ-pmc6829068`
- Track: `education-policy`
- DOI: `10.1187/cbe.18-05-0077`
- PMCID: `PMC6829068`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc6829068` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6829068&retmode=xml` (SHA-256: `c322b49cdb4a803b0e341b9353be3cb9453f1ef15f07e57e94436fdc8e540b32`)

The study is a think-aloud comparison of six biology faculty and 11 undergraduate students reading one research article. The paper states the participant counts in its Methods ("Of the six faculty participants, one held a master's degree and five held PhDs"; "Of the 11 students, six were upper-division and five were lower-division"). The cached full text was used for every quotation and value below.

## Audited Claims & Verbatim Quotes

The audit tested the printed values in Table 2 (N = 6 faculty and N = 11 students, from the table footnote: "N = 6 (faculty); N = 11 (students)") and three Results sentences that cite Table 2.

- Table 2, jargon row, verbatim: "Due to unknown vocabulary/jargon | 4 | 67 | 1.50 ± 0.73 | 8 | 72 | 3.40 ± 1.2". The same row gives 8 of 11 students.
- Results, jargon paragraph, verbatim: "with 67% of faculty and 72% of students encountering jargon at least once while reading the article (Table 2)".
- Table 2, distraction row, verbatim: "Participant becomes distracted focusing on a small detail | 2 | 33 | 0.33 ± 0.21 | 2 | 19 | 0.27 ± 0.19". The same row gives 2 of 11 students.
- Results, distraction paragraph, verbatim: "this affected 33% of faculty compared with 18% of students (Table 2)".
- Results, analysis paragraph, verbatim: "All faculty and 83% of students engaged in analysis while reading the article (Table 2)." The Table 2 analysis row gives 8 of 11 students: "Analysis + | 6 | 100 | 13.6 ± 0.71 | 8 | 73 | 5.6 ± 0.97".
- Results, evaluation paragraph, verbatim: "compared with only 18% of students (Table 2)". The Table 2 evaluation row gives 2 of 11 students at 18.

## Deterministic Forensic Verification

Rows run: 15 contingency rows (the 14 Table 2 rows, with the analysis row used in two checks). Percentage values tested: 29 (28 Table 2 cells and 1 Results sentence). Passed: 26 Table 2 cells. Failed: 3 (two Table 2 cells, one Results sentence). The 27 average-instance values in Table 2 were also tested against whole-number totals: 24 passed and 3 failed. Sealed checks: 9 (3 clean, 6 findings).

Clean checks:

- chk-01, thinking tools (6 rows): all 12 cells reproduce at printed precision on N = 6 and N = 11.
- chk-02, science literacy and process skills (4 rows): all 8 cells reproduce, including evaluation (2 of 11 = 18%) and analysis (8 of 11 = 73%).
- chk-03, comprehension: lack of knowledge and wording (2 rows): all 4 cells reproduce.

Findings (each sealed as a kernel failure):

- chk-04, students, unknown vocabulary or jargon: printed 72%, recomputed 8/11 = 72.7%, which rounds to 73. The faculty cell (4 of 6 = 67%) reproduces.
- chk-05, students, distracted by a small detail: printed 19%, recomputed 2/11 = 18.2%, which rounds to 18. The Results paragraph gives 18%, matching the count. The faculty cell (2 of 6 = 33%) reproduces.
- chk-06, Results analysis sentence: "83% of students engaged in analysis", recomputed from the Table 2 analysis row (8 of 11) as 72.7%, which Table 2 prints as 73.
- chk-07, faculty, understanding research design: printed average 10.9 at n = 6. Totals of 65 and 66 give 10.8 and 11.0.
- chk-08, faculty, analysis: printed average 13.6 at n = 6. Totals of 81 and 82 give 13.5 and 13.7.
- chk-09, students, unknown vocabulary or jargon: printed average 3.40 at n = 11. Totals of 37 and 38 give 3.36 and 3.45.

The average test rests on the Methods: "we used the number of times each code was observed to calculate the average usage of a code by group". A count of observed codes is a whole number, so each average must be a whole-number total divided by 6 or 11.

## Counterfactual Mechanism & Sensitivity Analysis

For chk-04 and chk-05, the printed cell was compared with every integer count out of 11 and with the rounding rules the paper's other cells follow.

- No integer count out of 11 rounds to 72. Counts of 7 and 8 give 63.6 and 72.7.
- No integer count out of 11 rounds to 19. Counts of 1, 2 and 3 give 9.1, 18.2 and 27.3.
- The paper's other cells round to nearest. Seven of 11 is printed as 64 (63.6 rounds up), so truncation does not fit. Five of 11 is printed as 45 (45.5 rounds down), so ceiling does not fit.
- Denominator alternatives do not reproduce either printed value: 8/10 = 80%, 8/12 = 66.7%, 2/10 = 20%, 2/12 = 16.7%.

For chk-06, the sentence gives 83% for students.

- No integer count out of 11 rounds to 83. Counts of 9 and 10 give 81.8 and 90.9.
- Table 2 prints no "Analysis −" row. A broader count of any analysis would still need 9 students, which gives 82%.
- Denominator 12 would give 83% at 10 of 12, but the paper states N = 11 for students.

For chk-07 and chk-08, totals that include half counts (65.5 and 81.5) would give the printed values, as would happen if two coders' counts were averaged. The paper describes consensus coding and does not describe averaging. For chk-09, a mean first rounded to 3.4 and then printed with an added zero would explain the cell. The paper does not say so, and half counts do not reproduce it.

The severity tiers are tier 3 (minor rounding) for chk-04, chk-05 and chk-07 to chk-09, and tier 2 (text-table arithmetic) for chk-06. None of the six changes the direction of the faculty-versus-student comparison in the abstract: faculty reproduce at 100% on every analysis and evaluation row, and the student values remain lower (18% and 73% on the evaluation and analysis rows).

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

Each finding was rerun under every alternative the paper leaves open: the stated denominators (6 and 11), the rounding method the table's other cells follow, and the Table 2 row structure. No alternative reproduces a printed value in chk-04, chk-05 or chk-06. The Table 2 header prints "No. out of 11" for every student row and the footnote repeats N = 11, so no row has a smaller student base.

Ratios stated in the Results text are derived from averages printed to one or two decimals, and the text words them loosely, so there is no printed ratio for a kernel check to compare. Derived values: rereading 33/10 = 3.3 (text: about three times); research design 10.9/3.1 = 3.5 (text: almost four times); evaluation 9.2/0.55 = 16.7 (text: 17 times); analysis 13.6/5.6 = 2.4 (text: twice as often); summarizing 14.7/4.6 = 3.2 and notes 5.2/2 = 2.6 (text: about three times).

The Table 3 constructive and active shares sum to 100 in every column, but Table 3 prints no counts, so the kernel cannot recompute them. The comprehension shares of code instances (2% faculty and 10% students) need the total number of code instances, which the paper does not print.

Participant composition reconciles by hand: 1 Asian, 1 Latinx and 15 Caucasian make 17; 8 female, 8 male and 1 no answer make 17; 6 upper-division and 5 lower-division make 11.

## Limitations & Scope of Verdict

The verdict covers the printed values in Table 2 and the three Results sentences above. The averages in Table 2 were tested only for whether a whole-number total could produce them. The standard errors were not tested, because the per-participant counts are not printed. Supplementary Appendices 1 to 3 (demographic survey, article with line numbers, discussion questions) were not retrieved, so their contents are not verified. Table 1 prints no counts. The audit does not assess the qualitative coding itself, the choice of the article, or the interpretation of the think-aloud data.
