# Audit Report: Microbes, Histology, Blood Analysis, Enterotoxins, and Cytokines: Findings From the ASERF Systemic Symptoms in Women-Biospecimen Analysis Study: Part 3.

- Work ID: `appl-pmc9896138`
- Track: `applied-econ`
- DOI: `10.1093/asj/sjac225`
- PMCID: `PMC9896138`
- Journal: Aesthetic surgery journal

## Target Work & Canonical Source Anchors

- `pmc_pmc9896138` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9896138&retmode=xml` (SHA-256: `baaf5cc98ef44fd4473ea4e37c915308e5f231e27860e6e2d05335b7b6ecf8fa`)
- `ctgov_nct04255810` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04255810` (SHA-256: `760fcd229881551e2b74a9d1e72627efe7d4e1064056a440276c266b331d1a68`)

The source is a prospective, three-cohort study of women reporting systemic symptoms they attribute to breast implants (Cohort A), women with implants but no such symptoms (Cohort B), and women undergoing mastopexy with no implanted device (Cohort C). The abstract reports 150 enrolled subjects. The printed group sizes differ between tables: Tables 1 and 2 print 50 per cohort for the sequencing results, Table 7 prints 50, 50 and 48 for cytokines, and Tables 9 and 10 print 49, 48 and 46 for the antibody assays. The ClinicalTrials.gov record for NCT04255810 is cached, but its registered outcomes were not compared in this bundle. The paper has no supplement in the cached source.

## Audited Claims & Verbatim Quotes

The claims tested are the printed percentages and P values in the tables, and the sentences that restate them in the Results. The tables read as follows in the cached source.

- Table 1, next-generation sequencing positivity: Cohort A "24 (48%)" and "26 (52%)" on n = 50; Cohort B "23 (46%)" and "27 (54%)" on n = 50; footnote "P = 1.0".
- Table 2, bacteria at baseline: 39 printed percentages on n = 50 per cohort; the Cutibacterium acnes row reads "22 (44.0)" and "16 (32.0)" with P = 0.3030.
- Table 4, Cohort A block: "3 (42.9)" and "21 (48.8)" for any bacterial growth under the printed header n = 7 and n = 43.
- Table 6, Cohort A block: "9 (56.3)" and "15 (44.1)" under the printed header n = 16 and n = 34; S. epidermidis "7 (43.8)" and "2 (5.9)" with P = 0.0027.
- Table 9, IgE antibodies: Cohort B row "3 (6.2%) 2 (4.1%) 8 (16%) 1 (20.8%) 2 (4.1%)" on n = 48; Cohort C row "1 (2.1%) 3 (6.5%) 11 (24%) 11 (23.9%) 5 (10.8%)" on n = 46; Cohort A row "2 (4.0%) 2 (4.0%) 7 (14.2%) 9 (18.3%) 3 (6.1%)" on n = 49.
- Table 10, IgG antibodies: Cohort A row "13 (26.5%) 5 (10.2%) 7 (14.3%) 18 (36.7%)" on n = 49; Cohort B row "7 (14.6%) 4 (8.2%) 4 (8.2%) 9 (18.8%)" on n = 48; Cohort C row "3 (6.5%) 5 (10.8%) 5 (10.8%) 7 (15.2%)" on n = 46.
- Results text, IgG anti-SEA: "There was a statistical difference between Cohorts A and B in detected level of IgG anti-SEA ( P = 0.0068) ( Table 10 )". Table 8 prints, for IgG anti-SEA (continuous), "1.023 0.0973" for Cohort A vs Cohort B and "1.052 0.0068" for Cohort A vs Cohort C.
- Results text, S. epidermidis: "a P value of 0.002 for S. epidermidis between gel and saline" in Cohort A, and "only 7% of those with Grade I or II capsules" in Cohort B, against the Table 4 cell "3 (7.9)".
- Tables 4, 5 and 6, Cohort B, any bacterial growth: "9 (75.0) 14 (36.8)", "11 (40.7) 12 (52.2)" and "18 (46.2) 5 (45.5)", under the headers n = 7 and 43, n = 5 and 45, and n = 16 and 34.

## Deterministic Forensic Verification

Seventeen checks were sealed: fourteen contingency checks and three text-against-table checks. Six are substantive passes: the Table 1 partition with its printed P value of 1.0, the Table 2 percentages on n = 50 (39 cells), the Table 4, 5 and 6 Cohort A blocks under their printed header n values, and the Table 10 Cohort A row on n = 49. The Table 2 Fisher P value for C. acnes (0.3030) and the Table 6 Fisher P value for S. epidermidis (0.0027) also reproduce, but on 2x2 counts derived by subtraction (28 and 34; 9 and 32) that the paper does not print, so they were recomputed and not sealed. Eleven are verifier failures. Five are percentage rows: the Table 9 Cohort A, Cohort B and Cohort C rows, and the Table 10 Cohort B and Cohort C rows. Each failing row is its own check, and each check holds the whole row, so passing cells in those rows were also run.

Text against tables (three failures):
- IgG anti-SEA, Cohort A versus Cohort B: the text prints P = 0.0068 and Table 8 prints 0.0973. Table 8 prints 0.0068 in the neighbouring Cohort A versus Cohort C column.
- S. epidermidis by implant fill, Cohort A: the text prints P = 0.002 and Table 6 prints 0.0027, which rounds to 0.003.
- S. epidermidis in Grade I or II capsules, Cohort B: the text prints 7% and Table 4 prints 7.9%, which rounds to 8%.

Column sizes (three failures): the headers of Tables 4, 5 and 6 print one pair of group sizes above both cohorts. Those sizes fit Cohort A only. In Cohort B, the counts for any bacterial growth (9, 11 and 18) are larger than the printed column sizes (7, 5 and 16). The Cohort B percentages reproduce on 12 and 38, 27 and 23, and 39 and 11 (derived), sizes that the tables do not print. One row per table is sealed; the other Cohort B rows use the same derived sizes.

Rows run: 2 rows of Table 1 (4 percentages), 29 rows of Table 2 (39 percentages), 22 Cohort A cells of Table 4 (the printed header n = 7 and 43), 23 of Table 5 (n = 5 and 45), 25 of Table 6 (n = 16 and 34), 3 rows of Table 9 (15 cells), and 3 rows of Table 10 (12 cells). Fisher P values: the Table 1 value (1.0) was sealed as a check. The Table 2 C. acnes value (0.3030) and the Table 6 S. epidermidis value (0.0027) were recomputed and matched on derived counts, and are not sealed.

Rows that miss at the printed n:
- Table 9, Cohort A: 2/49 = 4.08% (printed 4.0%), 2/49 for anti-SEB (printed 4.0%), 7/49 = 14.29% (printed 14.2%), 9/49 = 18.37% (printed 18.3%).
- Table 9, Cohort B: 2/48 = 4.17% (printed 4.1%) for anti-SEB and for IgE above 0.35 kUa/L; 8/48 = 16.67% (printed 16%); the union cell prints the count 1 beside 20.8%, which is 2.08% of 48.
- Table 9, Cohort C: 1/46 = 2.17% (printed 2.1%) and 5/46 = 10.87% (printed 10.8%) for IgE above 0.35 kUa/L.
- Table 10, Cohort B: 4/48 = 8.33% (printed 8.2%) for anti-SEB and anti-TSST.
- Table 10, Cohort C: 5/46 = 10.87% (printed 10.8%) for anti-SEB and anti-TSST.

Rows near the threshold that passed: Table 9 Cohort B anti-SEA, 3/48 = 6.25%, printed 6.2%, which passes under half-to-even rounding; Table 10 Cohort C union, 7/46 = 15.22%, printed 15.2%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All printed values are counts and percentages from the cached JATS XML. Every percentage shown here was recomputed from a printed count and a printed n. No value was read off a figure image. Derived values are the exact percentages and the implied counts.

Sensitivity to the denominator. For each failing row, the percentages were recomputed on each n from 46 to 50, the range of printed cohort sizes in Tables 7, 9 and 10. No n clears every cell of any failing row:
- Table 9, Cohort A: n = 49 fails four of five cells. n = 50 fails three of five (the anti-TSST, the union and the IgE cells).
- Table 9, Cohort B: n = 48 fails four of five cells. n = 49 fails two (the union count and anti-SEA), and no n reproduces the count 1 beside 20.8%.
- Table 9, Cohort C: n = 46 fails two cells. n = 47 and n = 48 fail four.
- Table 10, Cohort B: n = 48 fails two cells, the anti-SEB and anti-TSST cells, which reproduce on n = 49. On n = 49 the anti-SEA and union cells fail.
- Table 10, Cohort C: n = 46 fails two cells, and the 10.8% cells fail on every n from 46 to 50.

Implied count. The Table 9 Cohort B union cell prints 1 beside 20.8%. The count that reproduces 20.8% on n = 48 is 10 (10/48 = 20.83%). The count 1 is also smaller than the anti-TSST count of 8 in the same row, so a union of 1 cannot be correct. The count reading is a single digit dropped, and it is the likely explanation for that cell. The cell is sealed as printed.

Pattern of the misses. Several printed values match truncation of the exact percentage to one decimal rather than rounding: 4.08 to 4.0, 14.29 to 14.2, 18.37 to 18.3, 2.17 to 2.1, and 10.87 to 10.8. The paper does not state a rounding rule. Under truncation the Table 9 misses and the Table 10 Cohort C misses all resolve (with the count 10 in the union cell), but the Table 10 Cohort B cells (8.33 printed 8.2 on n = 48) do not fit truncation. The mismatches are therefore reported as printed and not explained away. Most misses are between 0.07 and 0.13 percentage points. The exception is the Table 9 Cohort B anti-TSST cell, printed as an integer 16% for 8/48 = 16.67%, a miss of 0.67 points, and the union count discussed above.

Text values. If the anti-SEA sentence is read as Cohort A versus Cohort C, it matches Table 8 exactly. The 7% matches 3 of 43 (6.98 percent, derived), the column size printed in the Table 4 header, while the 7.9 in the table matches 3 of 38. The 0.002 matches truncation of 0.0027.

## Falsification Checks & Alternative Explanations

Alternative denominators. The benign alternatives considered were the other printed cohort sizes (46 to 50), truncation in place of rounding, and a count-typo reading of the union cell. None clears all cells of any failing row. The count-typo reading resolves only the union cell in Table 9 Cohort B, and it is recorded as the likely cause of that cell.

Text against tables. The anti-SEA sentence cites Table 10, which prints prevalence counts and no P value; Table 8 is the only table with P values for this variable. A separate A versus B test that happened to give the same 0.0068 cannot be excluded, but the paper describes none. On the Table 10 prevalence counts, Fisher P is 0.210 for A versus B (13 of 49, 7 of 48) and 0.013 for A versus C (13 of 49, 3 of 46), both derived. Column sizes. The benign reading of the Table 4 to 6 headers is that they were written for Cohort A and the Cohort B sizes were left out. That reading explains the percentages, and the tables do not state it. The check used the JATS text; a second header row present only in the typeset version could not be excluded.

Items not sealed, with the reason for each:
- Table 3, reduction in symptom number. The Cohort A and Cohort B percentages reproduce on denominators of 21 and 27 (3 to 6 weeks) and 22 and 27 (6 months), and the Cohort B rows on 7, 28, 5 and 24. The printed header n values are 22 and 28. The footnote limits results to patients with at least one reported symptom, which is consistent with the Cohort A denominators of 21, 22 and 27; the number of excluded patients is not printed, so this was not sealed as a finding. The Cohort B denominators are not printed, so those rows are inconclusive. The Fisher P values in Table 3 reproduce on the derived denominators.
- Text, sample size. The Microbes paragraph states 94 subjects, 47 per cohort, after data aggregation and filtering. The same paragraph gives NGS positivity of 48% and 46%, which reproduce only on 50 per cohort (24/50 and 23/50). The filtering is not described, so the population behind the 47 is unstated and the claim was not sealed.
- Text, capsule counts. The Histology paragraph reports 96 capsules in Cohort A and 50 capsules in the amorphous-material counts. The capsule units are not defined, so no test was made.
- Text, enrollment. The abstract reports 150 enrolled subjects. Tables 7, 9 and 10 print 148, 143 and 143 analysed subjects in total, and the difference is not explained, so no count was tested against 150.
- Table 8. The odds ratios and P values come from logistic regression, and standard errors are not printed. Several odds ratios differ from the ratio implied by the Table 7 counts: for IL-6, Cohort A versus B, the counts 9 of 50 and 8 of 50 imply 1.15 (derived) and the table prints 1.000; for TNF-alpha the counts 8 of 50 and 9 of 50 imply 0.87 (derived) and the table prints 0.334. The number of subjects behind Table 8 is not printed, so the two tables may describe different samples and the difference is unresolved.
- Text, cytokines. The Results say that IL-17A, IL-13 and IL-22 were higher in Cohort A than in Cohorts B and C. Table 8 prints P values of 0.3219 and 0.1956 for IL-17A and IL-13 against Cohort C. The sentence prints no number to compare, so no check applies.
- Table 7, cytokine counts. Counts are printed without a percentage or statistic, so no verifier check applies. The footnote's significance statements rest on Table 8.

Leads from the automated count and percentage scan were checked one by one. Table 4, 5 and 6 leads for the Cohort A cells were produced by applying the Cohort B denominators; with the printed Cohort A header n values they reproduce, so they are cleared. Table 3 leads were produced by the unstated denominators and are covered above. The Table 10 "own denominators" lead was reviewed: three of three rows reproduce on their own printed n, and the failures listed above are the rows that do not.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables and the sentences that restate them, as recorded in the cached JATS XML. The raw sequencing, cytokine and ImmunoCAP data are not available, so the printed denominators were used as printed. The registry record was not compared in this bundle. The abstract's enterotoxin statement names no comparison group and was not tested. The anti-SEA mismatch crosses the 0.05 line, so it bears on the statement that Cohorts A and B differ; whether it changes the abstract's wording is recorded as unclear. The five percentage-row failures are arithmetic mismatches of 0.07 to 0.13 percentage points in most cells, one 0.67-point integer rounding miss, and one count reading; whether they change any conclusion in the paper was not established and is marked unclear for headline impact.
