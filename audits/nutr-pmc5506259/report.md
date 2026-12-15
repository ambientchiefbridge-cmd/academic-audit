# Audit Report: Diagnostic accuracy of post-mortem CT with targeted coronary angiography versus autopsy for coroner-requested post-mortem investigations: a prospective, masked, comparison study

- Work ID: `nutr-pmc5506259`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30333-1`
- PMCID: `PMC5506259`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the prospective diagnostic-accuracy comparison study by Rutty and colleagues published in The Lancet (2017; 390: 145-154, DOI `10.1016/s0140-6736(17)30333-1`), comparing post-mortem CT with targeted coronary angiography (PMCTA) against invasive autopsy in `241` selected HM Coroner adult death referrals (`210` in the diagnostic accuracy cohort and `193` with a PMCTA-derived cause of death). Because this is a non-interventional diagnostic comparison on post-mortem referrals rather than a clinical trial, no ClinicalTrials.gov registration applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5506259`), recorded with its SHA-256 hash in `source_snapshot.json`.

All values checked here are taken from the Abstract, Methods, Results, and Tables 1-4 of the cached JATS XML. Figures 1-3 and the online appendix were not digitized or retrieved.

## Audited Claims & Verbatim Quotes

Four claims spanning Table 1, Table 3, and Results were verified:

1. Table 1 all-cases (`n = 241`) sex and PMCTA technical-success counts: Men `158 (66%)`, Women `83 (34%)`, Fail `37 (15%)`, Successful `204 (85%)` (`.//table-wrap[@id='tbl1']`).
2. Table 1 diagnostic-accuracy (`n = 210`) sex and PMCTA technical-success counts: Men `132 (63%)`, Women `78 (37%)`, Fail `29 (14%)`, Successful `181 (86%)` (`.//table-wrap[@id='tbl1']`).
3. Table 3 and Results major discrepancy comparison (`n = 193`): PMCTA `12 (6%)`, Autopsy `9 (5%)`, `p=0·65` (`.//table-wrap[@id='tbl3']`, `.//sec[@id='cesec80']`).
4. Table 3 and Results minor discrepancy comparison (`n = 193`): PMCTA `21 (11%)`, Autopsy `13 (7%)`, `p=0·21` (`.//table-wrap[@id='tbl3']`, `.//sec[@id='cesec80']`).

## Deterministic Forensic Verification

All four `contingency` checks passed cleanly:

1. `chk-t1-sex-and-pmcta-241` (`contingency`). Sex (`158 + 83 = 241`) and PMCTA success (`204 + 37 = 241`) sum to the stated cohort size, and exact percentages (`65.56%`, `34.44%`, `84.65%`, `15.35%`) round to `66%`, `34%`, `85%`, and `15%`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-diag-pop-sex` (`contingency`). Sex (`132 + 78 = 210`) and PMCTA success (`181 + 29 = 210`) sum to `210`, matching exclusions (`241 - 24 - 4 - 3 = 210`), and exact percentages (`62.86%`, `37.14%`, `86.19%`, `13.81%`) round to `63%`, `37%`, `86%`, and `14%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-major-discrepancy` (`contingency`). `12/193 = 6.22%` (`6%`) and `9/193 = 4.66%` (`5%`); Yates-corrected chi-square (`p = 0.6536`) and Fisher exact (`p = 0.6546`) match `p = 0.65`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-minor-discrepancy` (`contingency`). `21/193 = 10.88%` (`11%`) and `13/193 = 6.74%` (`7%`); Yates-corrected chi-square (`p = 0.2087`) and Fisher exact (`p = 0.2082`) match `p = 0.21`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All percentages in Table 1 and Table 3 are printed as whole numbers (`0` decimals). In `n = 241`, `n = 210`, and `n = 193`, no cell lies within `0.15` percentage points of a half-integer rounding boundary, so half-up and half-to-even rounding yield identical integer percentages across every tested cell. In Table 4, the exact paired McNemar binomial tests for discordant pulmonary thromboembolism errors (`9` vs `0`, `p = 0.0039 -> 0.004`) and discordant trauma errors (`0` vs `8`, `p = 0.0078 -> 0.008`) match the printed Table 4 p-values exactly.

## Falsification Checks & Alternative Explanations

Methods state that McNemar's test was used for paired proportions and chi-square tests for unpaired proportions. For Table 3's minor discrepancies, the footnote discloses that six cases had minor discrepancies under both methods, leaving `21 - 6 = 15` PMCTA-only and `13 - 6 = 7` autopsy-only discordant cases. A two-sided exact McNemar test on `(15, 7)` gives `p = 0.134`, whereas the printed `p = 0.21` matches a Yates-corrected chi-square or Fisher exact test on `21/193` versus `13/193` (`p = 0.209`). Similarly, major discrepancies (`12` vs `9`) give `p = 0.654` by Yates chi-square/Fisher versus `p = 0.664` by exact McNemar assuming zero overlap. Both paired and unpaired tests are well above `0.05`, producing no decision flip.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers Table 1 counts and percentages, Table 3 discrepancy counts, percentages, and p-values, and Table 4 discordant-pair p-values. Case-level autopsy reports, CT images, and appendix sensitivity/specificity tables were not part of the XML snapshot.
