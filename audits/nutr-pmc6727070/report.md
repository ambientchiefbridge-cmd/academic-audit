# Audit Report: Causes of severe pneumonia requiring hospital admission in children without HIV infection from Africa and Asia: the PERCH multi-country case-control study

- Work ID: `nutr-pmc6727070`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30721-4`
- PMCID: `PMC6727070`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the multi-country Pneumonia Etiology Research for Child Health (PERCH) case-control study (`4232` hospitalised severe/very severe pneumonia cases and `5119` community controls across nine sites in seven countries) published in *The Lancet* (2019; DOI `10.1016/s0140-6736(19)30721-4`, PMCID `PMC6727070`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6727070`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational case-control study.

Table 2 (`tbl2`) summarises demographic, clinical, and chest x-ray distributions across all `3981` HIV-uninfected cases, the `1769` primary-analysis cases with positive chest x-rays, and `5102` HIV-uninfected controls. Table 3 (`tbl3`) stratifies these metrics across all seven sites, and Table 4 (`tbl4`) reports lung-aspirate (`n = 37`) and pleural-fluid (`n = 15`) culture and PCR results.

## Audited Claims & Verbatim Quotes

Four deterministic checks verify enrolment partitioning, Table 2 chest x-ray conservation, Table 4 specimen positivity percentages, and logistic-regression odds-ratio CI symmetry:

1. HIV-status enrolment partition (`cesec70`): `"Cases (251 [5·9%] of 4232) and controls (17 [0·3%] of 5119) with HIV infection were otherwise excluded from analyses in this report, leaving 3981 (94·1%) of 4232 cases and 5102 (99·7%) of 5119 controls categorised as without HIV infection"`
2. Table 2 chest x-ray outcomes (`tbl2`): `"Chest x-ray findings Positive 1769 (44·4%) 1769 (100%) .. .. Consolidation 841 (21·1%) 841 (47·5%) .. .. Other infiltrate 928 (23·3%) 928 (52·5%) .. .. Negative 1627 (40·9%) .. .. .. Uninterpretable 351 (8·8%) .. .. .. Missing 234 (5·9%)"`
3. Table 4 lung-aspirate specimen positivity (`tbl4`): `"Lung aspirate Cases with available results (n) 37 25 37 Any positive * 5 (13·5%) 9 (36·0%) 11 (29·7%) Streptococcus pneumoniae † 5 (13·5%) 6 (24·0%) 8 (21·6%) Haemophilus influenzae non-b ‡ 1 (2·7%) 4 (16·0%) 4 (10·8%) Chlamydophila pneumoniae 0 1 (4·0%) 1 (2·7%) Moraxella catarrhalis 0 4 (16·0%) 4 (10·8%) Human metapneumovirus NA 1 (4·0%) 1 (2·7%) Adenovirus NA 1 (4·0%) 1 (2·7%) Combinations S pneumoniae + H influenzae 1 (2·7%) § 1 (4·0%) 1 (2·7%) S pneumoniae + M catarrhalis 0 2 (8·0%) 2 (5·4%) Adenovirus + C pneumoniae NA 1 (4·0%) 1 (2·7%) H influenzae + M catarrhalis + S pneumoniae NA 1 (4·0%) 1 (2·7%) § H influenzae + M catarrhalis + human metapneumovirus NA 1 (4·0%) 1 (2·7%) Negative 32 (86·5%) 16 (64·0%) 26 (70·3%)"`
4. NP-OP PCR adjusted RSV odds ratio (`cesec70`): `"Compared with controls, having a positive chest x-ray in cases was significantly associated with the presence of 15 different pathogens in NP-OP specimens ( figure 3 ). The adjusted ORs for NP-OP PCR results ranged widely across pathogens, with RSV (OR 14·0, 95% CI 11·4-17·1), parainfluenza 1 (7·7, 4·6-13·0), and human metapneumovirus A or B (6·3, 4·8-8·2) having the highest adjusted ORs, followed by influenza A (3·6, 2·4-5·3) and Bordetella pertussis (3·3, 1·6-7·2); parainfluenza 1, influenza A, and B pertussis were infrequently detected in cases ( figure 3 , appendix ). M catarrhalis was the only pathogen significantly negatively associated with case status (OR 0·6, 95% CI 0·5-0·7). We observed only minor changes in the magnitude and direction of the ORs after removing the adjustment for detection of the other pathogens"`

## Deterministic Forensic Verification

1. `chk-hiv-exclusion-contingency` (`contingency`): Enrolled cases (`251 + 3981 = 4232`) and controls (`17 + 5102 = 5119`) reproduce all printed HIV-infection proportions (`5.9%`, `94.1%`, `0.3%`, `99.7%`) cleanly at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-cxr-partition-conservation` (`supplement_conservation`): In Table 2, Positive (`1769`, split into `841` consolidation and `928` other infiltrate), Negative (`1627`), Uninterpretable (`351`), and Missing (`234`) chest x-rays sum to `3981` exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t4-aspirate-fluid-contingency` (`contingency`): Table 4 lung aspirates (`11/37 = 29.73%`, printed `29.7%`; `26/37 = 70.27%`, printed `70.3%`) and pleural fluid specimens (`12/15 = 80.0%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rsv-npop-or-ci` (`table_ratio_and_subgroup`): For NP-OP RSV detection, the log-scale midpoint of `[11.4, 17.1]` is `13.962` (asymmetry `z = 0.026`), matching `OR 14.0` cleanly within one-decimal rounding. Other prominent NP-OP ORs in the same passage—parainfluenza 1 (`7.7 [4.6–13.0]`, midpoint `7.733`), human metapneumovirus A/B (`6.3 [4.8–8.2]`, midpoint `6.274`), and whole-blood *S pneumoniae* (`1.6 [1.2–2.1]`, midpoint `1.587`)—also check cleanly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Discrepancy seen but not counted: in `cesec70` (`para380`) and Discussion (`para600`), the prose writes `"11 (29%) of 37 lung aspirates"` and `"(29% overall)"`, truncating `11/37 = 29.73%` to `29%`, whereas Table 4 (`tbl4`) prints the exact rounded value `11 (29.7%)`. Similarly, `para370` prints `19 [34%] of 56` (`33.93%`) while the Abstract prints the exact `19 [33.9%] of 56`. Because the exact underlying counts (`11/37`, `19/56`) and exact rounded percentages (`29.7%`, `33.9%`) appear in Table 4 and the Abstract respectively, this prose integer truncation is recorded as an uncounted note. In addition, the Bayesian latent class aetiology estimates report disclosed `95% credible intervals (CrIs)`, which are not flagged under the Wald-symmetry check.

## Falsification Checks & Alternative Explanations

We checked Table 2 and Table 3 age, sex, and vital-status denominators (`3981`, `1769`, `5102`), confirming `1619 + 908 + 903 + 551 = 3981` and `691 + 425 + 436 + 217 = 1769` with zero unexplained exclusions (`1769 / 3396 interpretable x-rays = 52.09%`, printed `52.1%`).

## Limitations & Scope of Verdict

This audit checks JATS XML tables, text counts, and logistic-regression odds ratios only; it does not re-run the Bayesian PERCH Integrated Analysis latent-class model or inspect the external appendix. Within these bounds, all primary case-control partitions and odds-ratio intervals reproduce cleanly.
