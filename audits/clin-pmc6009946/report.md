# Audit Report: Phase Ia study of the indoleamine 2,3-dioxygenase 1 (IDO1) inhibitor navoximod (GDC-0919) in patients with recurrent advanced solid tumors.

- Work ID: `clin-pmc6009946`
- Track: `clinical-trials`
- DOI: `10.1186/s40425-018-0351-9`
- PMCID: `PMC6009946`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML, `pmc_pmc6009946` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6009946&retmode=xml` (SHA-256: `d289a3c5289e58ee0a6b262e6765d24c0ef88260ff630cd43b3992fe9119028d`). The snapshot also lists two ClinicalTrials.gov records, NCT02048709 and NCT02471846. Those records were cached, but no check in this bundle compares them with the published text.

The paper reports a Phase Ia dose-escalation study of navoximod. The Methods state that "All patients were enrolled at the Georgia Cancer Center at Augusta University." The abstract prints the enrolled count as "Patients ( n = 22) received a median of 3 cycles of navoximod." The publication timeline fields in the metadata are null, so no timeline was tested.

Precheck counted three printed tables. Table 1 gives baseline characteristics across six dose groups on the 21/28-day schedule, one 600 mg continuous-schedule group, and a pooled 22-patient column. Table 2 gives all-grade adverse events (AEs) in at least 10% of patients. Table 3 gives grade 3 or higher AEs. Precheck reported no retraction, no prior scrutiny, and no figure-clone leads.

## Audited Claims & Verbatim Quotes

The tested claims are the printed counts and printed percentages in Table 1 for sex and ECOG performance status, and for most common tumor types, together with the printed group sizes (n = 1, 3, 3, 3, 3, 6, 3) and the pooled total of 22. Verbatim anchors used:

- Table 1 caption, `.//table-wrap[@id='Tab1']`: "Table 1 Patient baseline and disease characteristics".
- Abstract: "Patients ( n = 22) received a median of 3 cycles of navoximod."
- Abstract: "Grade ≥ 3 AEs occurred in 14/22 patients (64%)".
- Abstract: "fatigue (59%), cough, decreased appetite, and pruritus (41% each)".

Each printed value was classed as follows. Printed: counts, percentages, group denominators, and row and column totals. Derived: column sums and recomputed percentages (count divided by denominator, rounded to integer percent). Read off a figure image: none; no figure was used for any value.

Two layout conditions apply. First, the XML renders empty cells as dashes. Those cells are treated as zero. The printed column denominators confirm that reading for every Table 1 column. Second, the Leiomyosarcoma row of Table 1 has seven printed cells where eight are expected. Its two "1 (33%)" entries are placed in the 100 mg and continuous-schedule columns. That is the only placement that matches the printed denominators (3 patients per column) and the printed percentages. The placement is inferred, and it is stated here so that a reader can check it.

## Deterministic Forensic Verification

Six `contingency` checks passed. Each one tests a count reconciliation against printed totals and printed percentages. The sealed checks use only cells that are nonzero, because a dash cannot be bound to a printed token.

1. `chk-1-sex-all`: female 15 and male 7 across all 22 patients. Sum 22 equals the printed total. Derived: 15/22 = 68.2% (printed 68%); 7/22 = 31.8% (printed 32%). Result: REPRODUCED_CLEAN.
2. `chk-2-ecog-all`: ECOG 0 at 9 and ECOG 1 at 13. Sum 22. Derived: 9/22 = 40.9% (printed 41%); 13/22 = 59.1% (printed 59%). Result: REPRODUCED_CLEAN.
3. `chk-3-tumor-all`: 11 tumor-type categories with counts 6, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1 (sum 22). Derived: 6/22 = 27.3% (printed 27%); 3/22 = 13.6% (printed 14%); 2/22 = 9.1% (printed 9%) for four categories; 1/22 = 4.5% (printed 5%) for five categories under half-up rounding. Result: REPRODUCED_CLEAN.
4. `chk-4-sex-800mg`: female 3 and male 3 in the 800 mg group (n = 6). Derived: 3/6 = 50% for each sex (printed 50%). Result: REPRODUCED_CLEAN.
5. `chk-5-ecog-800mg`: ECOG 0 at 1 and ECOG 1 at 5 in the 800 mg group. Derived: 1/6 = 16.7% (printed 17%); 5/6 = 83.3% (printed 83%). Result: REPRODUCED_CLEAN.
6. `chk-6-sex-continuous`: female 2 and male 1 in the continuous-schedule group (n = 3). Derived: 2/3 = 66.7% (printed 67%); 1/3 = 33.3% (printed 33%). Result: REPRODUCED_CLEAN.

Rows run and sealed. Across the six sealed checks, 15 category rows were run on the all-patients column (2 sex, 2 ECOG, 11 tumor type), and 4 category rows were run on the two subgroup columns (sex and ECOG at 800 mg and at the continuous schedule). All 6 checks are sealed.

Sibling columns. The same count sums were also computed by hand for the five single-schedule columns (50, 100, 200, 400 and 600 mg) for sex, ECOG and tumor type. Each column's nonzero counts sum to its printed group size (1, 3, 3, 3 and 3). These columns were not sealed, because their blank cells are dashes that the kernel cannot bind. The 800 mg tumor-type column (4 + 1 + 1 = 6) and the continuous-schedule tumor-type column (1 + 1 + 1 = 3) were also summed by hand and match their printed group sizes. None of the hand-summed sibling columns failed.

One comparison was not sealed separately. The ECOG counts in the continuous-schedule group (2 and 1 of 3) are identical to the sex counts in that group, so the comparison has the same parameters as `chk-6-sex-continuous`. The arithmetic was reproduced by hand. Age (median, range) and prior systemic therapies (median, range) are not count variables and were not tested.

Table 2: 20 AE rows were checked for count sums. For every row, the six dose-group counts sum to the printed 21/28-day total (N = 19), and that total plus the continuous-schedule count equals the printed pooled total (N = 22). All 20 rows passed the count sums. Five printed percentages in Table 2 did not reproduce at integer precision. They are listed below as discrepancies, and Table 2 rows were not used as sealed checks, because count sums alone are not substantive when percentages in the same rows fail.

Table 3: 19 AE rows. Thirteen rows have nine printed cells and were count-summed: all passed. Six rows (AST increased, Dysphagia, Hypokalemia, Hypotension, Lower GI hemorrhage, Mental status changes) have eight printed cells, so their columns could not be aligned, and they were not tested. One printed percentage did not reproduce (listed below).

Discrepancies seen and not counted. These are recorded here and left out of the checks:

- Table 2, Cough, Decreased appetite, and Pruritus, each printed as 9 (40%) at the pooled N = 22. Derived 9/22 = 40.9%. The abstract prints the same three events as 41% each. Under the run's 2 × half-unit tolerance (flag only if the derived and printed values differ by more than 1.0 point) the difference of 0.9 does not flag. Under exact half-up rounding the printed 40 would be reported as a mismatch. No integer denominator from 1 to 199 reproduces 40% for a count of 9, and no count out of 22 reproduces 40%.
- Table 2, Nausea, 800 mg column (n = 6): printed 2 (67%). Derived 2/6 = 33.3%. The row's dose counts sum to the printed total of 8, and the printed count of 2 is consistent with that total. The printed percentage would require 4 of 6, which would make the row total 10. This is a single-cell percentage discrepancy against the printed column denominator. It is recorded here and not counted under the run's single-cell typo rule.
- Table 2, Rash terms (a), 800 mg column (n = 6): printed 1 (33%). Derived 1/6 = 16.7%. The printed count of 1 is consistent with the row total of 4. Recorded here and not counted, for the same reason as Nausea.
- Table 3, Any adverse event, pooled N = 22: printed 14 (63%). Derived 14/22 = 63.6%. The abstract's text prints "14/22 patients (64%)," which matches the derived value. The table and the text disagree, so the table cell is recorded here and not counted.

Two of these discrepancies (Nausea and Rash terms) would flag under the 2 × half-unit tolerance. They are excluded from the checks only under the single-cell typo rule, and that classification can be reversed by the reader.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is simple count addition. Each Table 1 group's counts must sum to the printed group size, and each printed percentage must equal its count divided by its denominator after rounding. For the six sealed checks, every condition holds without any adjustment. No counterfactual change to a printed value is needed to reach these results.

Rounding sensitivity. For an integer percentage, the printed value implies a window of half a point either side. Every printed Table 1 percentage used in the sealed checks lies inside its window. For example, 15/22 = 68.18% lies in [67.5, 68.5), so 68% reproduces. The ECOG 0 cell at 800 mg, 1/6 = 16.67%, lies in [16.5, 17.5), so 17% reproduces. The tolerance statement used for the discrepancy list is 2 × half-unit, so a row flags only when the derived and printed values differ by more than 1.0 point. Under that rule, Cough, Decreased appetite, and Pruritus (0.9 point) and Table 3 Any adverse event (0.6 point) would not flag, while Nausea (33.7 points) and Rash terms (16.3 points) would.

Counterfactual for the non-reproducing cells. For Nausea at 800 mg, the printed 67% would be reproduced by 4 of 6 patients. Substituting 4 for the printed count of 2 would break the printed row total of 8, so the printed count and row total point to 33% as the intended percentage. For Rash terms at 800 mg, the printed 33% would be reproduced by 2 of 6; that count would break the row total of 4. For the Table 2 40% cells, no integer count of 22 reproduces 40%: 8/22 gives 36.4% and 9/22 gives 40.9%. The printed 40% would only follow from a denominator of about 22.5, which is not a printed value in the paper.

## Falsification Checks & Alternative Explanations

Each sealed check cites the Methods sentence "All patients were enrolled at the Georgia Cancer Center at Augusta University" as its methods quote. That sentence supports reading the printed group sizes as patient counts. Three alternative explanations were considered.

First, the dash cells could be missing data rather than zero. The printed column totals rule this out: the counts in each column equal the printed group size only when the dash cells are zero. Second, the denominators could be per-visit or per-cycle counts. The paper's text reports patient numbers throughout (for example, "Patients ( n = 22) received a median of 3 cycles"), and the printed denominators reproduce the printed percentages, so this reading is not supported. Third, the Leiomyosarcoma placement could be different. Other placements break the three-patient totals of the 600 mg or continuous-schedule columns, so the placement used here is the only one consistent with the printed totals. The result does not depend on any choice of denominator or exclusion, because no exclusion is disclosed and none was used.

The 40% cells in Table 2 were tested against alternative denominators. No integer denominator reproduces 40% for a count of 9 under half-up rounding (the interval 39.5 to 40.5 maps to denominators between about 22.2 and 22.8, and no integer lies in that range). The abstract prints 41% for the same three events, which matches the derived value. The discrepancy is therefore between the table and the text, not between the table and an alternative denominator.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six count reconciliations from Table 1: sex, ECOG performance status and tumor type across all 22 patients, and sex and ECOG in the 800 mg group and the continuous-schedule group. The verdict does not assert that Table 2 or Table 3 percentages reproduce; five Table 2 cells and one Table 3 cell are listed above as discrepancies. It does not verify the single-schedule dose columns through the kernel, the median age or the median prior-therapy rows, the assay precision and accuracy statements, the pharmacokinetic statements, or any figure. The two ClinicalTrials.gov records were not compared with the published outcomes, so no registry-divergence statement is made. Six Table 3 rows could not be aligned from the printed text. The verdict is limited to what the printed values support and makes no statement about the conduct of the trial or the interpretation of its results.
