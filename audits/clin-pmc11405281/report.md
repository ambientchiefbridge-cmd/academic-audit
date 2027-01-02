# Audit Report: Botensilimab plus balstilimab in relapsed/refractory microsatellite stable metastatic colorectal cancer: a phase 1 trial.

- Work ID: `clin-pmc11405281`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03083-7`
- PMCID: `PMC11405281`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a phase 1 report of botensilimab (BOT) with or without balstilimab (BAL) in patients with microsatellite stable metastatic colorectal cancer (MSS mCRC). The analysed population is 148 treated patients: six from the dose-escalation portion and 142 from the expansion portion. Of these, 101 patients with at least six months of follow-up are described as response evaluable. The cached sources are the PMC JATS XML for PMC11405281 (SHA-256 `b045810e2c8e9215a9883f5d7fa465cce758b135b0eff040fcb2a918fb368996`) and two ClinicalTrials.gov records: NCT03860272 (SHA-256 `676fdd86558e743d6d694d931fcf0f7857cad52824ca93d3368d1403e4edfc25`) and NCT05608044 (SHA-256 `70ed5d6c4e7d7e10c680ff392afbe0f2b28b054ea2188dbc1e2d9d26a6fd7ddf`). The registry records were not used as a comparison in this verdict. Extended Data Tables 1 to 3 and the figure and supplementary images were not retrieved, so their cell contents are outside every check below.

## Audited Claims & Verbatim Quotes

The audit covers three groups of printed content. The first group is the two numbered tables, Table 1 (baseline characteristics, N = 148) and Table 2 (grade-specific TRAEs). The second group is the count-and-percentage sentences in the abstract, Results, Safety and Efficacy. The third group is the conservation of subgroup totals that the text states.

The main claims were checked against their source wording. Examples of the wording checked include "Objective responses were observed in 17 of 101 patients" and "the DCR was 61% (62/101" in the abstract. The safety count "TRAEs of any grade occurred in 89% of patients with MSS mCRC (131/148)" was also checked.

Two safety sentences were examined closely and are unsealed. The first is the diarrhea and colitis paragraph, which states "(30 events; four grade 1 events, 13 grade 2 events, two grade 3 events)". The second is hepatitis, printed as "3% grade 3" in one paragraph and as "two cases each (1%)" of immune-mediated hepatitis in another. The reasons are given under the falsification heading.

A further printed statement, "TMB status was unknown in 108 patients, whereas RAS and BRAF statuses were unknown in 103 patients.", supplies the declared missing counts used in two conservation checks.

## Deterministic Forensic Verification

The kernel ran 21 checks, and all 21 reproduce.

- Contingency checks (chk-1 to chk-8): 78 table rows and 138 printed percentages run; 138 of 138 reproduce at the printed precision.
  - chk-1: Table 1, 21 rows, 21 percentages, all reproduce.
  - chk-2: Table 2, 28 AE rows, 28 printed all-grade totals and 59 grade-column percentages; all reproduce, and each row's grade columns sum to its printed total.
  - chk-3: safety paragraph, 9 rows, all reproduce.
  - chk-4: grade 3 and grade 4 sentence counts, 8 rows, all reproduce. Counts for diarrhea, enterocolitis, colitis, pyrexia, fatigue and nausea are the Table 2 digits.
  - chk-5: efficacy, 6 rows (response-evaluable and NLM and active-LM subgroups), all reproduce.
  - chk-6: dose-escalation stable disease and monotherapy and combination TRAE counts, 3 rows, all reproduce.
  - chk-7: overall objective response 17 equals NLM 17 plus active LM 0, 1 row and 2 cells, reproduces.
  - chk-8: immunosuppressed patients of 36, 2 rows, reproduce.
- Supplement conservation (chk-9 to chk-21): 13 denominator checks run and 13 pass. Table 1 ECOG, BOT dose, liver involvement, treated and no-history LM, TMB data and mutation data each sum to their printed denominators. The response-evaluable, dose-escalation, immunosuppression and grade sub-splits also sum exactly.

The sibling rule was applied to the Table 1 splits. Each split in the table was run, and all of them pass, so no sibling failure was omitted.

Automated screening leads were checked one by one against the source. Their reasons are listed in the examination inventory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the diarrhea and colitis sentence, the grade counts 4, 13 and 2 add to 19. The same sentence opens with "Nineteen of these 36 patients", so the counts equal the number of patients described. Read as events, they would leave 11 of the 30 events without a printed grade. Read as patients by grade, the sentence is complete.

For hepatitis, 3% of 148 needs four or five patients, and two cases of 148 is 1.35 percent, printed as 1%. The values would conflict only if both sentences described the same quantity. They do not: one is a category and the other is a single preferred term.

Sensitivity to rounding was computed from the printed precision. At 0 decimals, a printed percentage holds the exact value within 0.5 of the printed integer, and all 138 tested percentages fall inside that bound.

Exact binomial intervals were computed for the response-evaluable objective response (17/101: 10.1 to 25.6 percent), the disease control rate (62/101: 51.2 to 70.9 percent), the NLM objective response (17/77: 13.4 to 33.0 percent) and the active-LM objective response (0/24: 0.0 to 14.2 percent). Each agrees with its printed limits at 0 decimals. No kernel mode tests a single-rate interval, so these are recorded here and not sealed.

## Falsification Checks & Alternative Explanations

Diarrhea and colitis events, unsealed. The paper labels the three grade counts as events, but it does not say that they account for all 30. Their sum equals the 19 patients in the same sentence, which fits a count of patients by grade. A conservation check would need a partition of the 30 events that the paper does not state, so the sentence is recorded as ambiguous wording.

Grade 3 hepatitis, unsealed. The 3% figure is for hepatitis as an immune-mediated TRAE category (18/148 at any grade). The paper defines immune-mediated TRAEs by treatment with steroids or other immunosuppressants and says they "comprised multiple preferred terms". The two cases (1%) are the preferred term immune-mediated hepatitis in the list of grade 3 TRAEs. A category can include more patients than one of its terms. The same pattern appears for diarrhea/colitis, printed at 10% grade 3 as a category, with eight diarrhea cases (5%) and four colitis cases (3%) as separate terms. Supplementary Table 6, which holds the category detail, was not retrieved.

Three further candidate differences were examined and not sealed:

- The abstract describes "a 12% discontinuation rate due to a TRAE (18/148)". The Safety paragraph gives 18 patients (12%) who discontinued both drugs, and 42 patients (28%) who discontinued any study drug. The abstract label does not name the population. The printed figure reproduces for the "both drugs" population, so no kernel mode compares these definitions.
- Table 1 prints "Prior regorafenib, n (%) 30 (20)", "Prior trifluridine/tipiracil, n (%) 24 (16)" and "Prior regorafenib as well as trifluridine/tipiracil, n (%) 43 (29)". Read as inclusive subsets, the third count exceeds both of the first two. The rows are not printed as exclusive categories, and no kernel mode tests subset ordering, so the row is recorded and not sealed.
- Figure 4 is labelled "Responder characteristics (n = 19)", with 17 no-history and 2 treated NLM patients. The text gives 17 NLM responders (17/77) and 18 after the later confirmed PR. The figure population is not defined in the text, and the figure image was not retrieved.

The statement about response-evaluable prior therapy (regorafenib 75%, trifluridine/tipiracil 86%, both 69% not received) depends on Extended Data Table 3, which was not retrieved. It is recorded as unavailable.

## Limitations & Scope of Verdict

The verdict covers the text and tables of the cached JATS XML, the count-and-percentage sentences in the abstract and Results, and the subgroup totals that the text states. It does not cover the Extended Data tables, the figure images, the nine supplementary files or the registry records as data. The Table 2 cells printed as "<1" were not tested, and the single-rate intervals were recomputed without a kernel check.

The verdict is REPRODUCED_CLEAN on the 21 sealed checks. They confirm the printed counts and percentages at their printed precision, and they do not confirm the trial's clinical conclusions. The unsealed items above remain open for a reader with access to the supplementary tables.
