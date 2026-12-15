# Audit Report: 6-month consequences of COVID-19 in patients discharged from hospital: a cohort study

- Work ID: `nutr-pmc10258565`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00810-3`
- PMCID: `PMC10258565`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

- `pmc_pmc10258565` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10258565&retmode=xml` (SHA-256: `f7df2831284576399f583ee75c7b1651f1de77ca2e7d6b5ede6fb78492d0387d`)

The target article is an ambidirectional cohort study of 1,733 adult patients discharged from Jin Yin-tan Hospital in Wuhan, China, between January 7 and May 29, 2020, evaluated at approximately 6 months after symptom onset. Patients were grouped by peak inpatient seven-category severity scale into scale 3 (no supplemental oxygen, n=439), scale 4 (supplemental oxygen, n=1,172), and scale 5-6 (high-flow nasal cannula, non-invasive ventilation, or invasive mechanical ventilation, n=122). The audit examined the canonical JATS full-text XML (`pmc_pmc10258565`), which contains three tables (Tables 1 to 3) and three figures. Supplementary appendix files and figure images were not read, and no claim in this report relies on external appendix tables.

## Audited Claims & Verbatim Quotes

Five claims from Tables 1, 2, and 3 were selected for deterministic verification: (1) baseline sex counts and percentages across severity categories in Table 1; (2) follow-up fatigue or muscle weakness counts and percentages across severity categories in Table 2; (3) the multivariable adjusted odds ratio for presenting any symptom in scale 5-6 versus scale 3 (`OR 2.74, 95% CI 1.42 to 5.30`); (4) the adjusted odds ratio for fatigue or muscle weakness in scale 5-6 versus scale 3 (`OR 2.75, 1.61 to 4.69`); and (5) the adjusted odds ratio for pulmonary diffusion impairment (`DLCO <80%` predicted) in scale 5-6 versus scale 3 (`OR 4.60, 1.85 to 11.48`). Note that The Lancet prints decimal points with middle dots (for example `2·74`); all verbatim anchors preserve the exact printed typography from the JATS XML.

## Deterministic Forensic Verification

1. `chk-t1-sex-by-severity` (`contingency`): Sex counts across scale 3 (`214` male, `225` female), scale 4 (`605`, `567`), and scale 5-6 (`78`, `44`) sum to `439`, `1,172`, and `122`, matching the printed group denominators, and sum across columns to `897` males and `836` females (`N=1,733`). All six printed percentages (`49%`, `51%`, `52%`, `48%`, `64%`, `36%`) match exact rounding at zero decimals. Result: `REPRODUCED_CLEAN`.
2. `chk-t2-fatigue-by-severity` (`contingency`): Fatigue counts across scale 3 (`218/419`), scale 4 (`547/1,115`), and scale 5-6 (`90/120`) sum to `855/1,654`. All four printed percentages (`52%`, `49%`, `75%`, `52%`) match exact rounding at zero decimals. Result: `REPRODUCED_CLEAN`.
3. `chk-t2-or-any-symptom-56` (`table_ratio_and_subgroup`): For `OR 2.74 (1.42 to 5.30)`, the derived geometric midpoint is `2.7434`, falling within the 2-decimal rounding interval `[2.735, 2.745]`. Result: `REPRODUCED_CLEAN`.
4. `chk-t2-or-fatigue-56` (`table_ratio_and_subgroup`): For `OR 2.75 (1.61 to 4.69)`, the derived geometric midpoint is `2.7479`, falling within `[2.745, 2.755]`. Result: `REPRODUCED_CLEAN`.
5. `chk-t3-or-dlco-56` (`table_ratio_and_subgroup`): For `OR 4.60 (1.85 to 11.48)`, the derived geometric midpoint is `4.6085`, and bound-rounding propagates to `[4.597, 4.620]`, overlapping the printed rounding interval `[4.595, 4.605]`. Result: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each contingency check tests additive conservation of row and column margins and exact decimal rounding of integer ratios. Each odds-ratio check tests whether a single log-scale point estimate and symmetric normal-approximation Wald interval could produce the printed three-significant-digit point estimate and bounds under standard rounding. Across Tables 2 and 3, an automated scan of all printed multivariable odds ratios and linear beta coefficients found no log-midpoint discrepancy exceeding bound-rounding tolerance (including small-cell estimates such as Table 3 `FVC <80%` `OR 0.11 [0.01 to 1.59]`, where `0.01` spans `[0.005, 0.015]` on the log scale and overlaps `0.11`). Sensitivity to missing data in Table 2 (`1,654` analyzed of `1,733` enrolled, `79` missing) is explicitly disclosed in table denominators and explained by complete-case analysis without imputation.

## Falsification Checks & Alternative Explanations

Alternative explanations for apparent subgroup denominator shifts were tested against the Methods and Table 1-3 footnotes. In Table 1, education (`1,558`), smoking (`1,731`), cardiovascular and cerebrovascular disease (`1,732`), and blood pressure (`1,724`) carry explicit `n/N` denominators reflecting missing clinical records. In Table 2, `1,650` to `1,689` patients completed individual symptom and walking-test assessments; in Table 3, `349` completed pulmonary function testing (`89`, `172`, `88` across severity groups) and `353` completed chest HRCT (`95`, `163`, `95`), with smaller denominators for `TLC`, `FRC`, `RV`, and `DLCO` (`83`, `165`, `86`). Because these denominators are consistently labeled and row totals sum cleanly across severity groups (`439 + 1,172 + 122 = 1,733`; `419 + 1,115 + 120 = 1,654`), no unexplained exclusion or denominator mismatch is present.

## Limitations & Scope of Verdict

This verification covers baseline and outcome count conservation and log-scale odds-ratio interval symmetry for the selected primary outcomes in Tables 1 to 3. It does not re-estimate multivariable regression models from individual participant data, evaluate proportional or linear model diagnostics, audit the 94-patient LOTUS antibody subset (`paired t tests` and `McNemar tests` in Figure 3), or inspect supplementary appendix tables (`pp 1-28`), which were outside the canonical XML snapshot.
