# Audit Report: Reactogenicity and immunogenicity after a late second dose or a third dose of ChAdOx1 nCoV-19 in the UK (COV001 and COV002 substudy)

- Work ID: `clin-pmc8409975`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01699-8`
- PMCID: `PMC8409975`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports reactogenicity and immunogenicity following an extended interval between first and second doses (up to 44-45 weeks) or a third booster dose (28-38 weeks after the second dose) of ChAdOx1 nCoV-19 in participants aged 18-55 years from the UK COV001 and COV002 trials. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML (`pmc_pmc8409975`) and the COV001 ClinicalTrials.gov record NCT04324606 (`ctgov_nct04324606`).

In the printed text, 480 single-dose recipients were assessed for antibody persistence up to 320 days (44 for T-cell persistence), 321 two-dose recipients had reactogenicity data (261 for immunogenicity), and 90 participants were enrolled in the third-dose boost substudy (80 assessable for reactogenicity, 75 for antibodies, and 15 for T-cell responses). The JATS XML contains zero inline tables, with primary data reported in prose and six figures. Figure plots were not digitized.

## Audited Claims & Verbatim Quotes

Six deterministic checks evaluate local and systemic reactogenicity counts across the three prime-boost interval groups, three geometric mean ratio (GMR) persistence estimates with 95% confidence intervals, and NCT04324606 registry alignment. Verbatim locators in `proof.json` anchor local symptoms ("201 (75%) of 267 participants in the 8-12 week interval group, 15 (63%)"), systemic reactions ("190 (71%) of 267 participants in the 8-12 week interval group, 18 (75%) of 24 participants"), single-dose antibody decay GMRs ("GMR 0·51 [95% CI 0·45-0·57]" at day 180 and "GMR 0·27 [0·22-0·34" at day 320), the T-cell GMR ("GMR 0·50 [95% CI 0·41-0·60]"), and trial registration ("NCT04324606").

## Deterministic Forensic Verification

1. `chk-reacto-local-by-interval` (contingency). Post-second-dose local symptom counts across the 8-12 week (201/267 = 75.28%), 15-25 week (15/24 = 62.50%), and 44-45 week (23/30 = 76.67%) groups sum to 321 participants, and all three printed percentages (75%, 63%, 77%) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-reacto-systemic-by-interval` (contingency). Post-second-dose systemic reaction counts across the same groups (190/267 = 71.16%, 18/24 = 75.00%, 26/30 = 86.67%) sum to 321 participants, and all three percentages (71%, 75%, 87%) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-gmr-d180` (table_ratio_and_subgroup). The derived geometric midpoint of the day-180 antibody GMR confidence bounds (0.45 and 0.57) is 0.506, matching the printed GMR of 0.51 within two-decimal rounding. Verdict: REPRODUCED_CLEAN.
4. `chk-gmr-d320` (table_ratio_and_subgroup). The derived geometric midpoint of the day-320 antibody GMR confidence bounds (0.22 and 0.34) is 0.273, matching the printed GMR of 0.27 within two-decimal rounding. Verdict: REPRODUCED_CLEAN.
5. `chk-gmr-tcell-d180` (table_ratio_and_subgroup). The derived geometric midpoint of the day-180 T-cell GMR confidence bounds (0.41 and 0.60) is 0.496, matching the printed GMR of 0.50 within two-decimal rounding. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct04324606` (registry_diff). NCT04324606 was submitted on 2020-03-20, 34 days before the 2020-04-23 start date. Because this paper explicitly reports an exploratory substudy of COV001 and COV002 rather than parent-trial efficacy, the subset sample size (480 vs 1077 in COV001) and immunogenicity endpoints are disclosed as a substudy (and delayed three-dose immunogenicity appears in NCT04324606 otherOutcomes). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the three mixed-effects GMR estimates, the log-scale midpoint test shows small asymmetry z-scores (0.1156, 0.1158, and 0.0830), confirming standard log-normal Wald interval construction on the SAS proc mixed log-transformed antibody and ELISpot outcomes. In addition, checking every printed cohort proportion in the Results prose (including third-dose cohort attrition: 80/90 = 89%, 75/90 = 83%, 15/90 = 17%, and two-dose immunogenicity interval shares: 115/261 = 44%, 116/261 = 44%, 30/261 = 11%) confirms zero rounding inconsistencies across the prose counts.

## Falsification Checks & Alternative Explanations

Before finalizing the registry verdict, parent-trial primary outcomes in NCT04324606 (PCR-confirmed symptomatic COVID-19 and SAEs across 1077 participants) were compared against the paper's reactogenicity and immunogenicity endpoints. Because the Title, Abstract, and Methods explicitly define the work as a substudy examining late second doses and a March 1, 2021 third-dose amendment, and NCT04324606 lists delayed three-dose ChAdOx1 nCoV-19 immunogenicity under otherOutcomes, the scope difference is explicitly disclosed rather than an undisclosed endpoint switch.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the six checks on prose reactogenicity counts, single-dose persistence GMRs, and disclosed COV001 registry alignment. Non-parametric Wilcoxon and Kruskal-Wallis tests, appendix tables, and figures were not recomputed from individual-level data.
