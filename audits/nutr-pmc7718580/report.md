# Audit Report: Effectiveness of seasonal malaria chemoprevention at scale in west and central Africa: an observational study

- Work ID: `nutr-pmc7718580`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)32227-3`
- PMCID: `PMC7718580`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the observational evaluation of the Achieving Catalytic Expansion of SMC in the Sahel (ACCESS-SMC) programme across seven countries in west and central Africa, published in The Lancet (DOI 10.1016/s0140-6736(20)32227-3). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc7718580`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov trial registration number is associated with this observational study.

Values cited here come from the printed tables and Results prose, where The Lancet formats decimals with middle dots (`0·83`) and thousands with thin spaces (`10 445`). Table 1 reports 12,467,933 monthly treatments delivered to 3,650,455 target children in 2015 and 25,117,480 treatments delivered to 7,551,491 target children in 2016, with 9,376 and 13,063 eligible children surveyed at the end of each respective transmission season. The JATS XML contains two tables (Table 1 and Table 2) and three figure entries. No figure image or supplementary PDF appendix was inspected for numeric extraction, so every verified calculation rests on printed text and table cells.

## Audited Claims & Verbatim Quotes

Four quantitative claims from the safety-monitoring cohort and molecular drug-resistance analysis were tested deterministically, and country-sum totals in Table 1 and incidence-rate reductions in Table 2 were checked in parallel. In the Nigeria active symptom cohort, the Results state that "In the cohort of children in Nigeria, the most commonly reported symptoms in 10 445 children seen after the first treatment cycle were fever (549 [5·3%] children), vomiting (333 [3·2%]), and diarrhoea (233 [2·2%])." For the third cycle, the text states that "In 6457 children seen after the third treatment cycle, again fever (178 [2·8%] children), vomiting (128 [2·0%]), and diarrhoea (70 [1·1%]) were the most common symptoms."

For molecular resistance markers in untreated individuals aged 10–30 years between 2016 and 2018, the Results report that the amodiaquine-resistance combination (`pfcrt`-CVIET, `pfmdr1`-86Tyr, and `pfmdr1`-184Tyr) had "(prevalence ratio 0·5 [0·2–1·2])" and the quintuple sulfadoxine–pyrimethamine mutation had "(prevalence ratio 4·8 [1·7–13·7])".

## Deterministic Forensic Verification

1. `chk-nigeria-cohort-fever` (contingency). Treating cycle 1 (`n = 10,445`) and cycle 3 (`n = 6,457`) symptom counts as rows `[549, 9896]` and `[178, 6279]`, both row sums match the printed denominators and the computed proportions (`5.256%` and `2.757%`) match the printed `5.3%` and `2.8%` at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-nigeria-cohort-vomiting` (contingency). Using vomiting counts `[333, 10112]` and `[128, 6329]`, both row sums match `10,445` and `6,457`, and the computed percentages (`3.188%` and `1.982%`) match the printed `3.2%` and `2.0%` at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-pr-sp-quintuple-adult` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of the printed 95% confidence bounds `1.7` and `13.7` is `4.826`, matching the printed prevalence ratio `4.8` at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
4. `chk-pr-aq-adult` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of the printed 95% confidence bounds `0.2` and `1.2` is `0.4899`, matching the printed prevalence ratio `0.5` at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four audited checks rely on direct arithmetic identities: integer count division for symptom proportions and log-scale symmetry of Poisson regression confidence bounds. Under 1-decimal rounding of the printed bounds `[1.7, 13.7]`, feasible geometric midpoints span `4.739` to `4.913`, enclosing the printed `4.8` rounding interval `[4.75, 4.85)`. Under `[0.2, 1.2]`, feasible geometric midpoints span `0.415` to `0.559`, enclosing `[0.45, 0.55)`. Beyond the four counted checks, Table 1 country totals also sum exactly across all seven countries (`3,650,455` and `7,551,491` target populations; `12,467,933` and `25,117,480` treatments; `9,376` and `13,063` surveyed), and converting Table 2 percentage reductions `r` to incidence rate ratios (`1 - r/100`) yields log-scale midpoints matching every country estimate within `0.1` percentage points.

## Falsification Checks & Alternative Explanations

Before finalizing the clean verdict, alternative explanations were checked across the Nigeria symptom counts and Poisson regression outputs. Diarrhoea proportions in the same cohort (`233/10,445 = 2.231%` -> `2.2%`; `70/6,457 = 1.084%` -> `1.1%`) likewise match at 1 decimal place. One minor narrative difference appears in the Discussion, which summarizes outpatient malaria reductions in The Gambia and Burkina Faso as `53%` and `45%`; Table 2 lists `53.0%` for The Gambia in 2015 and `55.2% (42.0 to 65.3)` overall across 2014–16, while Burkina Faso is `45.0%` overall. Because Table 2 reports both the 2015 figure (`53.0%`) and the multi-year pooled figure (`55.2%`), the Discussion phrasing reflects the 2015 single-year value rather than an arithmetic contradiction.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four deterministic checks anchored in `proof.json` and the table-sum cross-checks described above. Survey-weighted coverage percentages, case-control pooled protective effectiveness (`88.2%`), difference-in-differences Poisson models on DHIS2 and clinic data, and modelled economic cost-savings estimates rely on individual-level datasets and the external appendix (`mmc1.pdf`), which were not re-executed here.
