# Audit Report: Association of clinical factors and recent anticancer therapy with COVID-19 severity among patients with cancer: a report from the COVID-19 and Cancer Consortium.

- Work ID: `clin-pmc7972830`
- Track: `clinical-trials`
- DOI: `10.1016/j.annonc.2021.02.024`
- PMCID: `PMC7972830`
- Journal: Annals of oncology : official journal of the European Society for Medical Oncology
- Registration: `NCT04354701`

## Target Work & Canonical Source Anchors

- `pmc_pmc7972830` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7972830&retmode=xml` (SHA-256: `67723b414727593aa5bdf6a8863cee6a081a30ae4f4065b6f7bf16bcceb24c98`)
- `ctgov_nct04354701` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04354701` (SHA-256: `0090cef11b09132ea441628baa19e6935921553db02257473c76c38ae84a2e36`)

The target is a registry-based cohort study from the COVID-19 and Cancer Consortium (CCC19) registry. Reports of laboratory-confirmed SARS-CoV-2 infection in patients with active or historical cancer were accrued from 17 March to 18 November 2020. The Results text prints 4966 patients included after exclusions, out of 6968 evaluable reports. The primary outcome is a five-level ordinal severity scale: uncomplicated, admitted to hospital, admitted to intensive care, mechanically ventilated, or died within 30 days. The secondary outcome is 30-day all-cause mortality. The paper prints four tables and two figures. This audit used the four tables and the Results text. Table 1 gives the all-patient and hospitalized-patient columns (n = 4966 and n = 2872). Table 2 gives counts stratified by the five severity levels, with column totals printed in the header (n = 2072, 1675, 232, 292, 695). Supplementary Tables S1 to S5 and Supplementary Figures S1 and S2 are cited but were not retrieved. No figure image was read, and no value was taken from a figure. The CCC19 registry entry (NCT04354701) was read from the cache. Its registered primary outcome is a web-based survey instrument, which does not map onto the ordinal severity scale analysed here, so no registry comparison was run.

## Audited Claims & Verbatim Quotes

Ten reconciliations were run. Each compares printed subgroup counts with a printed group total, and each also recomputes the printed percentages. The printed values quoted for the checks are:

1. Table 1 sex, all patients: "Female 2527 (51)", "Male 2436 (49)", "Missing/unknown 3 (<1)", total n = 4966.
2. Table 1 race and ethnicity, all patients: "Non-Hispanic white 2485 (50)" through "Missing/unknown 113 (2)".
3. Table 1 sex, hospitalized patients: "Female 1323 (46)", "Male 1546 (54)", "Missing/unknown 3 (<1)", total n = 2872.
4. Table 1 race and ethnicity, hospitalized patients: "Non-Hispanic white 1371 (48)" through "Missing/unknown 55 (2)".
5. Table 2 column headers: "(n = 2072, 42%)", "(n = 1675, 34%)", "(n = 232, 5%)", "(n = 292, 6%)", "(n = 695, 14%)".
6. to 10. Table 2 sex rows in each severity column, for example "Female 1193 (58)" and "Male 879 (42)" in the no-complications column, with "Missing/unknown 0 (0)".

The falsification anchor is the Methods sentence: "Standard descriptive statistics were used to summarize baseline prognostic factors overall and stratified by levels of the ordinal COVID-19 severity outcome."

## Deterministic Forensic Verification

Each reconciliation used the `supplement_conservation` check in `denominator_conservation` mode with zero declared exclusions. Printed counts and percentages are taken from the quoted tables. Sums, differences, and recomputed percentages are derived by the audit.

- chk-1 (Table 1 sex, all): 2527 + 2436 + 3 = 4966. Difference 0. Recomputed percentages 50.9 (printed 51) and 49.1 (printed 49) round to the printed integers.
- chk-2 (Table 1 race, all): 2485 + 1068 + 722 + 578 + 113 = 4966. Difference 0. Recomputed percentages 50.0, 21.5, 14.5, 11.6, and 2.3 round to the printed 50, 22, 15, 12, and 2.
- chk-3 (Table 1 sex, hospitalized): 1323 + 1546 + 3 = 2872. Difference 0. Recomputed 46.1 and 53.8 round to the printed 46 and 54.
- chk-4 (Table 1 race, hospitalized): 1371 + 697 + 390 + 359 + 55 = 2872. Difference 0. Recomputed 47.7, 24.3, 13.6, 12.5, and 1.9 are compared with the printed 48, 24, 14, 12, and 2. The value 12.5 is discussed below.
- chk-5 (Table 2 severity columns): 2072 + 1675 + 232 + 292 + 695 = 4966. Difference 0. Recomputed column shares 41.7, 33.7, 4.7, 5.9, and 14.0 round to the printed 42, 34, 5, 6, and 14.
- chk-6 to chk-10 (Table 2 sex within each severity column): no-complications 1193 + 879 + 0 = 2072; admitted 832 + 841 + 2 = 1675; ICU 109 + 123 + 0 = 232; mechanical ventilation 111 + 180 + 1 = 292; died 282 + 413 + 0 = 695. Each difference is 0. Recomputed female and male shares round to the printed integers in all ten cells.

The printed Table 2 row for the no-complications column sums to the header total, and the sex rows in each severity column sum to the header counts. Excluding the one value discussed below, every recomputed integer percentage in these ten reconciliations rounds to its printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding was confirmed, so no counterfactual value is asserted. The kernel tolerance for an integer percentage flags a row only when the derived and printed values differ by more than 2 x 0.5 = 1.0 point. The largest recomputed residual in these checks is 0.5 points, for the hospitalized Other race cell (12.5 derived, 12 printed). That cell is the only one that sits on a rounding half-point. The residual is below the 1.0-point threshold and is not counted. The count sums have zero difference, so no sum-level row approaches a threshold.

## Falsification Checks & Alternative Explanations

The denominator checks assume that each printed total is the denominator of its percentages. A benign explanation for the one half-point cell is a round-half-to-even convention. Under that convention 12.5 prints as 12, and the paper's printed value matches. Under round-half-up it would print as 13. The audit does not assert which convention was used. The cell does not change any sum, so the count reconciliation is unaffected.

Table 1 and Table 2 both list missing or unknown categories, so the subgroup sums include these rows. The alternative that percentages use a non-missing denominator is not supported, because the printed percentages reproduce on the full group totals in every checked row. The Methods describe multiple imputation for the regression models, and the printed count tables are descriptive. The audit cannot confirm whether any count table used imputed data, and it does not assert either reading.

Several cross-table comparisons were noted and not counted. The hospitalized Table 1 column reports 796 hydroxychloroquine users, 634 corticosteroid users, and 1023 "other" anti-COVID users. The three complicated-outcome columns of Table 2 sum to 797, 635, and 1024 for the same three categories. These differences of one patient each depend on an unprinted mapping between the hospitalized column and the outcome categories, so they were not treated as discrepancies. The text also states that 214 of 483 patients receiving endocrine therapy (44 percent; derived 44.3 percent) were in remission, but remission counts by modality are not printed, so the cytotoxic, targeted, and immunotherapy percentages in the text could not be checked.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that ten count reconciliations from Table 1 and Table 2 hold. Printed subgroup counts sum to printed totals, and printed integer percentages reproduce, with one half-point cell printed one unit lower and not counted. It does not assess the adjusted odds ratios in Table 3, which were not recomputed because the multiple imputation and the model specification are not reproducible from the printed tables. The Table 4 cell counts were not tested beyond the printed percentages, and the median ages were not tested. The 6968 evaluable reports and the 2002 reports excluded from analysis (derived: 6968 - 4966) are explained in Supplementary Figure S2, which was not retrieved. The registry entry was used only to confirm the registration identifier. The audit makes no claim about the clinical conclusions, the choice of covariates, or the causal reading of the associations.
