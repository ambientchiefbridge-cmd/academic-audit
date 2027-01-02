# Audit report: sertraline dose-ranging trial for cryptococcal meningitis

## Target Work & Canonical Source Anchors

This report covers a 2016 open-label dose-ranging study of adjunctive sertraline in HIV-associated cryptococcal meningitis (Lancet Infectious Diseases). The source is the PubMed Central full-text XML. Table 1 reports baseline characteristics and outcomes for four daily sertraline dose cohorts (100 mg, N=17; 200 mg, N=60; 300 mg, N=50; 400 mg, N=45) and for the All column (N=172). Table 2 reports adverse events and clinical outcomes for the 100 and 200 mg group (N=77) against the 300 and 400 mg group (N=95). Every printed number cited here is taken from the source text or tables. Derived numbers are arithmetic on printed counts and denominators. No number was read off a figure image. The appendices and Figures 2 to 4 were not retrieved.

## Audited Claims & Verbatim Quotes

The audit examined every count and percentage in Table 1 and Table 2, every printed p value in those tables, and the results text that restates them. The Table 1 header row prints "N per group 17 60 50 45 172". Each percentage row was quoted from the source before it was tested. Each percentage was compared with its exact value rounded to zero decimals. The sterility row uses the footnoted denominators (14, 41, 43, 40 and 138), which the footnote states directly. The Table 2 arm sizes (77 and 95) are printed in the N enrolled row.

Eleven Table 1 cells do not reproduce on the column sizes. They are in the receiving ART row (400 mg column), the Glasgow Coma Scale below 15 row (400 mg column), the CSF opening pressure row (all five columns) and the CSF WBC row (200, 300, 400 mg and All columns). None is sealed. Smaller row sizes, consistent with missing measurements, reproduce both the percentages and the printed p values of all four rows, as shown below.

## Deterministic Forensic Verification

Three checks were sealed and all three pass. Table 1 percentage rows run: 10 rows across 5 columns, 50 cells. On the column sizes (or the footnoted sizes for the sterility row), 39 cells reproduce and 11 do not. The passing rows were sealed in two checks: five rows (male sex, prior cryptococcal meningitis, receiving TB therapy, 2-week mortality and 12-week mortality) in one check, and the sterility row on its footnoted denominators in a second. The third check covers Table 2. The 11 cells that miss on the column sizes are listed here. CSF opening pressure: 8 of 17 (printed 53%, exact 47.06%), 36 of 60 (printed 69%, exact 60.00%), 24 of 50 (printed 53%, exact 48.00%), 25 of 45 (printed 61%, exact 55.56%) and 93 of 172 (printed 61%, exact 54.07%). CSF WBC: 15 of 60 (printed 27%, exact 25.00%), 19 of 50 (printed 40%, exact 38.00%), 12 of 45 (printed 28%, exact 26.67%) and 55 of 172 (printed 34%, exact 31.98%). The receiving ART cell at 400 mg is 21 of 45 (printed 48%, exact 46.67%), and the Glasgow Coma Scale cell at 400 mg is 13 of 45 (printed 30%, exact 28.89%).

Table 2 percentage rows run: 8 rows across 2 arms, 16 cells, all 16 passed and were sealed in one check. Two further rows (serotonin syndrome and dose reduction, each 0 of 77 and 1 of 95) reproduce by hand (0 of 77 is 0%, 1 of 95 is 1.05%, which rounds to 1%); their quotes are not unique in the source, so they were not sealed. The Table 2 risk-difference intervals reproduce by the Wald method except for the lower limit of the Grade 5 cryptococcal row (-0.025 against printed -0.02); the interval method is not stated. The eight printed Table 2 p values match Pearson chi-square on the printed counts (0.56, 0.42, 0.38, 0.94, 0.65, 0.08, 0.16 and 0.49). Their decimals are middle-dot printed, so they were not bound as checks.

Text percentages checked by hand: 17 items. All reproduce arithmetically (for example 84 of 172 is 49%, 16 of 68 is 24%, 55 of 121 is 45%). The early discontinuation figure of 4.0% (6 of 150) uses a denominator of 150 that Table 2 does not print.

The cell-by-cell screen also flagged four sterility cells, which are explained by the footnoted denominators, and two paradoxical IRIS cells, which are not testable because their column denominators are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Row sizes that reproduce four Table 1 rows](diagrams/mechanism.svg)

For the four rows that miss on the column sizes, each printed percentage was tested against smaller sizes, and the resulting tables were tested with Pearson chi-square. All sizes in this list are derived; the paper does not print them.

- CSF opening pressure: 15, 52, 45 and 41 (total 153) give 53.3%, 69.2%, 53.3%, 61.0% and 60.8%, which round to the five printed values 53, 69, 53, 61 and 61. The chi-square p value is 0.399, printed 0.40. On the column sizes it is 0.579.
- CSF WBC: 17, 55, 47 and 43 (total 162) give 52.9%, 27.3%, 40.4%, 27.9% and 34.0%, which round to the printed 53, 27, 40, 28 and 34. The p value is 0.144, printed 0.14. On the column sizes it is 0.103.
- Receiving ART: 17, 60, 50 and 44 (total 171) reproduce all five percentages. The p value is 0.577, printed 0.58. On the column sizes it is 0.563.
- Glasgow Coma Scale below 15: 17, 60, 50 and 44 (total 171) reproduce all five percentages. The p value is 0.584, printed 0.58. On the column sizes it is 0.550.

The percentages and the p values are separate printed results, and the same smaller sizes reproduce both. Other nearby sizes also fit some percentages, so the exact number of missing measurements is not established.

The p values for male sex (0.92), 2-week mortality (0.21), 12-week mortality (0.30) and sterility (0.61) reproduce under Pearson chi-square on the sizes used for the sealed checks. The TB therapy p value (0.14) reproduces under the exact test (0.137). The paper does not name its test.

## Falsification Checks & Alternative Explanations

The main alternative to an arithmetic error in the four rows is missing data. The paper does not state how many opening pressure, WBC, Glasgow Coma Scale or ART values were missing, and Table 1 prints only the enrolled number for each column. Sex is recorded for everyone enrolled, so the male-sex row fitting the full column sizes says nothing about whether a laboratory or clinical measurement was missing for some patients. The match between the printed p values and the smaller row sizes supports the missing-data reading. These rows are therefore not deterministic errors. A reader should note that the table gives no row sizes for them.

The sealed rows do not depend on that reading. The five rows in the first check reproduce on the full column sizes, and the sterility row reproduces on sizes the footnote states.

The paradoxical IRIS row is not sealed. Its footnote defines a subset of first-episode, ART-naive participants who began ART, and no column denominator is printed for that subset. The text gives 2 of 43, which matches the All column. The 200 mg and 400 mg cells fit several bases, so they cannot be tested without stating which base the paper used.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the six Table 1 rows and eight Table 2 rows in the three sealed checks. The four Table 1 rows with unstated sizes are outside it. It does not cover the efficacy regression estimate (CSF clearance rate of -0.37), the competing-risks hazard ratio, or the by-dose appendices, which were not retrieved. The hazard ratio 1.27 (95%CI 0.69 to 2.32, P=.45) is consistent in its midpoint and its Wald p over rounding bounds (0.429 to 0.451). Two results text items (a steady-state IQR lower limit of 279 against 278, and a plasma level of 83% against 82% at day 3) are not restated in any table, and the 83% and 82% values differ by one point, within two half-units. The verdict does not address the clinical interpretation of the trial.
