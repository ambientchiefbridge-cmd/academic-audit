# Audit Report: Phase II trial of AKT inhibitor MK-2206 in patients with advanced breast cancer who have tumors with PIK3CA or AKT mutations, and/or PTEN loss/ PTEN mutation

- Work ID: `clin-pmc6612080`
- Track: `clinical-trials`
- DOI: `10.1186/s13058-019-1154-8`
- PMCID: `PMC6612080`
- Journal: Breast Cancer Research

## Target Work & Canonical Source Anchors

- `pmc_pmc6612080` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6612080&retmode=xml` (SHA-256: `311e30e7444a2c81947601deb297d9b3e16783c805076ca0e8616a89431a3d59`)
- `ctgov_nct01277757` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01277757` (SHA-256: `6b66b9cd2098da393e506c7652be7bb725e99ae412f272302776c7e9d8e123c6`)

The target is a single-arm phase II trial (NCT01277757) of MK-2206, an oral allosteric AKT inhibitor given at 200 mg once weekly, in advanced breast cancer. Two cohorts were enrolled: cohort A with PIK3CA or AKT1 mutations (n = 18) and cohort B with PTEN loss or mutation (n = 9). Thirty patients were enrolled and 27 received the drug. The primary endpoint is objective response rate. The article reports one partial response in cohort A and no responses in cohort B, and the study was stopped early for futility. The editorial metadata give receipt on 15 October 2018, acceptance on 15 May 2019 and publication on 5 July 2019.

Supplementary material: the precheck found one supplement. Additional file 1 (Figure S1) is a PPTX and Additional file 2 (Table S1) is a DOCX. Neither was in the cached bundle, and neither is used here.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed patient-characteristic counts and percentages in Table 1 (race, ECOG performance status, subtype, molecular subtype and number of prior therapies), the adverse-event counts and percentages in Table 2 (n = 27), and the response and survival fractions stated in the abstract and results. Quotes were extracted with `desk.py quote` and serve as source locators.

- Table 1 header: "Patient and tumor characteristics by study cohort", with total n = 27, cohort A n = 18 and cohort B n = 9.
- Table 1 race and ECOG rows: "Caucasian 24 (89%) 16 (89%) 8 (89%)" and "ECOG performance status 0 19 (70%) 13 (72%) 6 (67%)".
- Table 1 subtype and molecular rows: "HR+ 15 (56%) 12 (67%) 3 (33%)" and "PIK3CA mutant 13 (48%) 13 (72%)".
- Methods statement: "We used a Bayesian adaptive phase II design".

Figure 1 is a set of swimmer plots, Figure 2 shows signaling measurements in PBMC and platelet samples, and Figure 3 shows immunohistochemistry panels. No values were read from any figure, and no figure is used in a check.

## Deterministic Forensic Verification

Rows run: 28 printed percentages in Table 1 that were grouped into five contingency checks, plus the row and column totals those checks use. Rows also recomputed and not sealed: the 16 Table 2 adverse-event rows, the response and survival fractions in the text, and the PTEN concordance fraction (19 of 22). Rows sealed: 5 (chk-1 through chk-5). Rows released: 0.

- chk-1 (race, rows cohort A and cohort B, columns Caucasian and African-American, row totals 18 and 9, column totals 24 and 3): six printed percentages (89, 11 for the total, 89, 11 for cohort A and 89, 11 for cohort B). All reproduce.
- chk-2 (ECOG performance status): six printed percentages (70, 30 total; 72, 28 cohort A; 67, 33 cohort B). All reproduce.
- chk-3 (subtype, HR+, TNBC, HER+): nine printed percentages. All reproduce.
- chk-4 (molecular subtype, all 27 patients, one row of counts 13, 4, 1 and 9): four printed percentages (48, 15, 4, 33). All reproduce.
- chk-5 (molecular subtype, PIK3CA/AKT cohort, one row of counts 13, 4 and 1 over 18): three printed percentages (72, 22, 6). All reproduce.

Checks chk-4 and chk-5 are one-row tables over the molecular categories, so the printed dash entries were not bound as zero cells.

Printed, derived and figure values. Every count, denominator and total in the checks is printed in Table 1. Every percentage was recomputed from printed counts. Rounding bounds were computed as the half-unit interval at the printed precision. No value was read from a figure.

Recomputed and not sealed. The 16 Table 2 adverse-event rows are not a partition of patients, so they are not a conservation check. Each reproduces from its count over 27 except the diarrhea row, which is listed below. The text fractions also reproduce: the objective response rate of 1 of 18 is 5.56 percent, the progression-free survival of 1 of 9 is 11.1 percent, and the PTEN concordance of 19 of 22 is 86.36 percent, printed as 86. The cohort-level counts also reconcile: 15 paired and 8 pretreatment-only biopsy patients sum to 23, which is 24 biopsy patients less one excluded, and the 15 patients with screening samples plus the 13 with C1D1 pretreatment samples, less the 2 patients with both, sum to 26, the number with post-treatment samples.

Discrepancies not counted (listed for the reviewer).

1. Table 1, number of prior therapies, total column, "22 (82%)": 22 of 27 is 81.48 percent. This misses the half-unit bound [81.5, 82.5) by 0.02 point, which is inside the 0.2-point tolerance in the routine brief, so it is not counted.
2. Table 1, number of prior therapies, cohort A, "1 (5%)" for two prior therapies and "1 (5%)" for three prior therapies: 1 of 18 is 5.56 percent, printed as 5. This is a truncation pattern and misses by 0.06 point, so it is not counted.
3. Table 1, number of prior therapies, cohort A, "16 (90%)": 16 of 18 is 88.89 percent, which misses the bound [89.5, 90.5) by 0.61 point. The count of 16 is corroborated by the total row (22 = 16 + 6), so the printed percentage is the contradicted cell. The printed cohort A values of 5, 5 and 90 sum to 100 while their exact values sum to 100.0, so the 90 is not a standard rounding of its count. This is not counted under the routine brief's single-cell rule, and it is flagged for reviewer decision.
4. Table 2, diarrhea, "7 (16%)": 7 of 27 is 25.93 percent. The nausea row lists the same count of 7 as 26 percent. No integer count over 27 gives 16 percent (4 of 27 is 14.8 and 5 of 27 is 18.5). This single-cell pattern is not counted and is flagged for reviewer decision.
5. Results, safety text, "nausea (28%)": Table 2 gives 7 of 27 (26 percent). No integer count over 27 gives 28 percent, so this text value is not counted and is flagged.
6. Table 1, cohort B molecular rows: the table lists 9 patients as PTEN loss, while the text describes cohort B as 4 PTEN mutations and 5 PTEN loss by IHC. The totals agree and no count is wrong, so nothing is counted.
7. Table 1, age: the table gives a mean of 52 overall and the text gives a median of 51. These are different statistics, and the cohort means (54 and 48) weight to exactly 52.0, so the table mean is internally consistent. No check was run on the median.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the prior-therapy item in cohort A, no integer count over a denominator of 18 reproduces 90 percent: 16 of 18 gives 88.89 and 17 of 18 gives 94.44. The printed figure would require a count between 16.11 and 16.29, so no count in the row explains it. For the diarrhea item, the printed 16 percent over 27 patients would require a count between 4.19 and 4.46, so no count explains it either. For the nausea sentence, 28 percent over 27 patients would require a count between 7.4 and 7.7. In each case the printed value is not produced by any integer count over the stated denominator.

Rounding sensitivity of the sealed checks. Each sealed percentage has its exact value inside its half-unit interval. The closest approaches to an edge are: the HR+ total (55.56 against a lower edge of 55.5, margin 0.06), the TNBC cohort B value (55.56 against 55.5, margin 0.06), the cohort A PIK3CA-plus-PTEN value (5.56, printed as 6, margin 0.06 above the lower edge of 5.5), and the ECOG total of 30 percent (29.63 against 29.5, margin 0.13). The objective response rate of 5.6 percent (5.556 against a lower edge of 5.55, margin 0.006) is the closest of the text values.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested. The total percentages use 27 patients, which is the printed treated population. The cohort percentages use 18 and 9, which are printed.

Alternative category labels were tested for the molecular rows. The four molecular categories sum to 27, and the cohort A categories sum to 18, so the rows partition the cohorts. Under the text's description of cohort B (4 PTEN mutations and 5 PTEN loss), the table's single PTEN loss row is a label difference only and does not change any count.

Alternative explanations for the uncounted items: a typing error in one cell, a rounding adjustment to force a column to 100, or a text value taken from a different analysis set. The paper does not state a rounding rule or a different analysis set for Table 1 or Table 2, so these explanations cannot be confirmed from the article.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in Table 1 and the cohort rows in those counts, plus the text fractions that were recomputed and not sealed. It does not judge the Bayesian design, the response criteria, the interim stopping decision, the pharmacodynamic conclusions, or the biomarker analyses. The supplementary files were not in the cached bundle. The adverse-event table was recomputed but not sealed because its rows are not a partition. The five uncounted discrepancies above are listed for the reviewer, and the AGENTS.md rule that kernel-failing percentages are sealed as findings conflicts with the routine brief's single-cell exclusion. The brief was followed here, and the decision is left to the reviewer.

The verdict is REPRODUCED_CLEAN on five substantive checks covering 28 percentages. The bundle makes no claim about intent.
