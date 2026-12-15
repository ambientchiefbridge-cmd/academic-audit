# Audit Report: 1-year outcomes in hospital survivors with COVID-19: a longitudinal cohort study

- Work ID: `nutr-pmc8389999`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01755-4`
- PMCID: `PMC8389999`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the longitudinal cohort study by Huang and colleagues evaluating 6-month and 12-month health outcomes among 1,276 hospital survivors of COVID-19 from Jin Yin-tan Hospital (Wuhan, China), published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)01755-4`, PMCID `PMC8389999`). The canonical source anchor is the JATS XML full text (`pmc_pmc8389999`), recorded with its SHA-256 hash in `source_snapshot.json`. No trial registry identifier applies because this is an observational ambidirectional cohort study.

The JATS XML contains four tables: Table 1 (baseline characteristics across severity scales 3, 4, and 5–6), Table 2 (6-month vs 12-month sequelae symptoms, quality of life, and 6-minute walk distance), Table 3 (6-month vs 12-month lung function and chest CT findings), and Table 4 (post-discharge health-care use and work status).

## Audited Claims & Verbatim Quotes

The audited claims are the Table 3 Scale 3 comparison for `FVC <80%, % of predicted`, the Table 1 sex-by-severity distribution and chi-square p value, and two multivariable logistic regression odds ratios (ORs) for female sex reported in the Results. In Table 3, for patients in Scale 3 (not requiring supplemental oxygen), `59` patients completed lung function testing at 6 months and `56` at 12 months. For `FVC <80%, % of predicted`, Table 3 prints `3 (5%)` at 6 months, `2 (4%)` at 12 months, and `p < 0·0001`. In Table 1, Sex is reported as `681 (53%)` men and `595 (47%)` women across Scale 3 (`157` vs `161`, `n=318`), Scale 4 (`461` vs `403`, `n=864`), and Scale 5–6 (`63` vs `31`, `n=94`), with `p = 0·011`. In the Results prose, women versus men had adjusted ORs of `1·43 (95% CI 1·04–1·96)` for fatigue or muscle weakness and `2·97 (1·50–5·88)` for diffusion impairment.

## Deterministic Forensic Verification

Four deterministic checks were run on the JATS tables and Results text:

1. `chk-t3-scale3-fvc-p-mismatch` (`contingency`). For Scale 3 `FVC <80%` (`3/59` at 6 months vs `2/56` at 12 months), unpaired two-sided Fisher exact p is `1.0000` and uncorrected chi-square p is `0.6894`, contradicting the printed `p < 0·0001` across the `alpha = 0.05` significance threshold. Verdict: `DECISION_P_MISMATCH`.
2. `chk-t1-sex-by-severity` (`contingency`). All Table 1 sex counts sum to `318`, `864`, `94`, `681`, `595`, and `1,276`, all eight percentages match at 0 decimals, and Pearson chi-square p is `0.01106`, matching `0.011` exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-or-female-fatigue` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Printed OR `1.43 (1.04–1.96)` yields geometric midpoint `1.4277`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-female-diffusion` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). Printed OR `2.97 (1.50–5.88)` yields geometric midpoint `2.9698`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 3 compares 6-month and 12-month proportions in patients invited for repeat testing, the Methods state that paired tests (McNemar test for categorical variables) were used alongside Wilcoxon signed-rank tests. We therefore computed the exact feasible range of McNemar p values over all mathematically possible `2x2` paired concordance tables on the `n = 56` patients who completed both visits, given that at most 3 of 56 had `FVC <80%` at 6 months and exactly 2 of 56 had `FVC <80%` at 12 months. For any valid paired table `[[a, b], [c, d]]`, the discordant difference `b - c` lies in `{-2, -1, 0, +1}` and the discordant total `b + c <= 5`. The most extreme possible paired split (`b = 0, c = 2`) yields McNemar `chi2 = 4 / 2 = 2.0` (`p = 0.1573` asymptotic; `p = 0.500` exact binomial). Under both unpaired and paired tests, `p < 0.0001` is mathematically impossible. In the adjacent Table 3 CT section (`At least one abnormal CT pattern`), Scale 3 drops from `33 (100%)` to `11 (39%)` (`p < 0·0001`), which provides a plausible typographical or copy-paste origin for the `<0·0001` string.

## Falsification Checks & Alternative Explanations

We screened every other categorical p value across Table 1 (`17` comorbidity and treatment rows), Table 2 (`22` symptom and QoL rows across four columns), and Table 3 (`18` lung function and CT rows across three severity scales). Every other Table 1 chi-square p value reproduced directly (`0.0571` -> `0.06`, `0.9220` -> `0.92`, `0.1002` -> `0.10`, etc.), and every other Table 3 p value was consistent with McNemar paired testing on the observed margins (`2/70` vs `0/70` -> `chi2 = 2`, `p = 0.16`; `0/39` vs `4/38` -> `chi2 = 4`, `p = 0.046`). We also checked `2.00 (1.48–2.69)` (geometric midpoint `1.9953`) and all `n/N (%)` entries across Tables 1–4; zero percentage or OR anomalies were found.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is confined to the isolated `p < 0·0001` entry for Scale 3 `FVC <80%` in Table 3, which is not discussed in the text and does not alter the study's conclusions on pulmonary recovery. As stated in `what_still_stands`, all Table 1 baseline statistics, Table 2 symptom comparisons, remaining Table 3 lung function and CT findings, Table 4 work-status results, and multivariable ORs remain intact. Raw individual-level longitudinal data, cytokine assays, and matched control appendix tables were not audited.
