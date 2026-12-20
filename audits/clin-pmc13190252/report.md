# Audit Report: Pembrolizumab and olaparib in homologous-recombination-deficient metastatic pancreatic cancer: the phase 2 POLAR trial

- Work ID: `clin-pmc13190252`
- Track: `clinical-trials`
- PMCID: `PMC13190252`
- Journal: Nature Medicine

## Target Work & Canonical Source Anchors

The target is a single-institution, open-label, non-randomized phase 2 trial (NCT04666740) of maintenance olaparib with pembrolizumab in metastatic pancreatic cancer after platinum-based induction. The trial enrolled 63 participants into three biomarker cohorts: cohort A (core HRD, n = 33), cohort B (non-core HRD, n = 15) and cohort C (HRD negative, platinum sensitive, n = 15). The canonical source is the PMC full-text JATS record, anchored as `pmc_pmc13190252`. The audit reads the baseline table (Table 1), the biomarker and response table (Table 2) and the adverse-event table (Table 3). Figures were not used as a source of any number. The protocol and supplementary material are cited but were not in the cache.

The precheck reports three tables, six figures, two NCT identifiers, seven funding groups and eight supplement references. No prior scrutiny notice was returned for this article, so no `prior_scrutiny` entry is recorded.

## Audited Claims & Verbatim Quotes

The Methods state the population directly: "63 participants were treated." The Table 1 footnote gives the same count: "Baseline clinical characteristics are presented for all 63 participants enrolled in the POLAR trial." The audited count blocks are the Sex, Race, ECOG performance status, Stage at diagnosis, Tumor location, Histology and Platinum type blocks of Table 1, and the POLAR BOR (n = 46), TIL density (n = 38) and Mean VAF of ctDNA (n = 30) blocks of Table 2. Each block has printed category counts that must sum to the printed group size.

The response claim audited against Table 2 is the cohort A objective response rate of 35 percent (7 of 20). The Results give the same figure as "the ORR was 35% (7/20; 95% CI: 15−59%)." The table's partial response count (7) and the evaluable counts (PR 7, SD 9, PD 4 in cohort A) reproduce the 7 of 20 figure.

## Deterministic Forensic Verification

Count sums in Table 1 and Table 2. Ten partition blocks were checked in the overall column as flow checks, and each was sealed. Each block's category counts sum to its printed group size: sex 33 + 30 = 63; race 6 + 2 + 2 + 53 = 63; ECOG 36 + 27 = 63; stage 6 + 4 + 53 = 63; tumor location 13 + 30 + 20 = 63; histology 3 + 59 + 1 = 63; platinum 7 + 56 = 63; best response in evaluable patients 1 + 9 + 22 + 14 = 46; TIL density 22 + 16 = 38; ctDNA detection 13 + 3 + 14 = 30. The same blocks were also run in each cohort column. Every cohort column reconciles to its printed group size (33, 15 and 15, or 20, 12 and 14 for the evaluable best-response block). The cohort columns were reconciled but not sealed as separate checks.

Printed percentages. All 120 printed count-percentage cells in Tables 1 and 2 were recomputed as count divided by the block denominator and rounded to the printed precision. All 120 reproduce. The denominators were 63, 33, 15 and 15 for the Table 1 blocks, 46, 20, 12 and 14 for the best-response rows, 38, 18, 8 and 12 for TIL density, and 30, 14, 8 and 8 for ctDNA. Derived values are the counts divided by these denominators. Printed values are the table entries. No figure value was read.

Derived response figures from Table 2. Cohort B objective response is 1 of 12 (8.3 percent), printed as 8 percent. Cohort C is 2 of 14 (14.3 percent), printed as 14 percent. Disease control in cohort A is 16 of 20 (partial response 7 plus stable disease 9), printed as 80 percent. Disease control in cohort B is 9 of 12 (partial response 1 plus stable disease 8), printed as 75 percent. Disease control in cohort C is 7 of 14 (complete response 1, partial response 1, stable disease 5), printed as 50 percent. All five match. The 95 percent confidence intervals were not recomputed.

Other text counts that reconcile. Of 63 participants, 46 (73 percent) were RECIST-evaluable, which matches the evaluable block. The Results state 13 of 33 cohort A patients with undefined disease, which matches the Table 2 undefined count of 13. The BRCA2 (18), PALB2 (6) and BRCA1 (9) subgroup counts sum to 33, the cohort A size. The durable responder counts (8, 2 and 1) sum to 11. The ctDNA sample counts (14, 8 and 8 pairs) sum to 30, and 56 of 60 samples (93.3 percent) passed quality control, with 32 of 56 (57.1 percent) detectable, as printed.

Table 3 adverse events. Seventeen rows were run as cohort sums against the printed total. Fifteen reconcile. Two do not. Nausea is printed as 3 total with cohort cells 2, 0 and 0, which sum to 2. Neutropenia is printed as 2 total with cohort cells 0, 1 and 0, which sum to 1. The Table 3 footnote says that counts "reflect the number of events and the proportion of affected patients," so the partition unit is ambiguous for this table. Table 3 was not sealed. Both rows are listed under discrepancies below.

Discrepancies recorded but not sealed. These are listed for transparency. Under the audit's rules for this paper, each is a single printed value that conflicts with a text or cell value, or a table whose unit is ambiguous. They are not sealed as findings.

(1) Discussion, undefined disease in cohort A: the text reads "42% (n = 13/33)." The count gives 13 of 33 = 39.4 percent, and the Results text gives 39 percent. The printed 42 percent would correspond to 14 of 33 (42.4 percent). The 42 percent figure is a single printed value that conflicts with both the count and the Results text.

(2) Table 3, nausea (olaparib, grade 2): total 3 against cohort cells that sum to 2. The total of 3 corresponds to 4.8 percent of 63 and the cohort A cell of 2 to 6.1 percent of 33, so both printed percentages reproduce. The one-count gap sits in the cohort cells or in the event and patient mix described in the footnote.

(3) Table 3, neutropenia (olaparib, grade 2): total 2 against cohort cells summing to 1. The total corresponds to 3.2 percent of 63 and the cohort B cell of 1 to 6.7 percent of 15.

(4) Safety text and Table 3 footnote, grade 3 anemia: the text reads "anemia (n = 10, 15%)" and the footnote reads "grade 3 anemia occurred in 10 patients." Table 3 prints 13 patients (20.6 percent), with cohort cells 9, 2 and 2 summing to 13. Ten of 63 is 15.9 percent, not 15 percent.

(5) Table 3 footnote: the symbol "**" is printed with "25 events across seven patients" but no row carries the double-asterisk marker, so that note cannot be tied to a row.

(6) Text-table names: the Safety text lists a grade 2 pancreatitis irAE (n = 1) and a grade 3 abdominal infection (n = 1, 1.6 percent). Neither appears as a row in Table 3. The Table 3 footnote gives grade 2 olaparib events in 15 patients and grade 3 pembrolizumab events in three patients. The table rows do not allow these patient counts to be recomputed, because the rows mix events and patients.

Interaction and survival figures were not recomputed. Median PFS, median OS, hazard ratios and their confidence intervals depend on patient-level data not printed in the article.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the audit path from the printed group sizes to the ten sealed partition checks and the verdict. The diagram contains no estimate.

Sensitivity of the flagged cells. The 42 percent undefined-disease value would match 13 of 33 only at a denominator of 31 (13 divided by 31 is 41.9 percent). The paper does not state an exclusion that would make the denominator 31, and the Table 2 undefined count of 13 and the Results text both use the cohort A size of 33. Under the printed count of 13, the printed percentage would need to be 39 percent (13 of 33). Under the printed 42 percent, the count implied would be 14 of 33 (42.4 percent).

Sensitivity of the Table 3 partitions. If some cohort cells were counted as events and others as patients, the cohort cells could sum below the patient total with no single cell in error. The footnote does not state which cells use which unit, so the nausea and neutropenia gaps cannot be assigned to one cell. Each gap is a single count.

Sensitivity of the anemia count. The printed 13 patients equals the sum of the cohort cells and matches the printed 20.6 percent. The text value of 10 patients, and its 15 percent label, do not match either the table cells or the table percentage. The Table 3 footnote gives 10 patients where the table gives 13, so the source of the difference cannot be determined from the article.

## Falsification Checks & Alternative Explanations

Each sealed check tests whether the printed category counts of one block add to the printed group size. Benign alternatives were considered. (a) A different group size, such as an analyzed subset, would make the category sum fall short of the printed total. No category sum falls short in any sealed block, so no exclusion is implied by the counts. (b) Unknown categories. Race includes its Unknown row in the sum. The TIL and ctDNA blocks sum their known categories to the printed n in the header and exclude the Unknown rows. Those rows reconcile with the group size: 38 + 25 = 63 for TIL, 30 + 33 = 63 for ctDNA, and 46 + 17 = 63 for best response. (c) A different denominator for percentages, such as evaluable participants only, would change the printed percentages. Every percentage reproduces with the block denominator printed in its header, so the header denominator is the one the paper uses.

The sibling rule was applied across Tables 1 and 2. All ten sealed blocks reconcile in the overall column, and the cohort columns reconcile in every block. The only failing sibling counts appear in Table 3, which is not sealed. The Table 3 nausea and neutropenia gaps and the text-table mismatches are listed above.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the printed count blocks in Tables 1 and 2 (ten sealed partition checks in the overall column) and the recomputation of printed percentages and response figures. It does not assess the trial design, the choice of biomarker cutoffs, the statistical methods for survival, the confidence intervals or the immune and genomic analyses. Table 3 was not sealed because its footnote states that counts mix events and patients. Six discrepancies are listed above, including a 42 percent value that conflicts with its count and the Results text. The protocol and supplementary material were not in the cache. Figure values were not used. The verdict is REPRODUCED_CLEAN on ten substantive count checks, each with a methods quote. It does not state that the trial's conclusions are correct.
