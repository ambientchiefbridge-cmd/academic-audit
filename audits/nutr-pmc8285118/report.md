# Audit Report: Characterisation of in-hospital complications associated with COVID-19 using the ISARIC WHO Clinical Characterisation Protocol UK: a prospective, multicentre cohort study

- Work ID: `nutr-pmc8285118`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00799-6`
- PMCID: `PMC8285118`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the ISARIC WHO Clinical Characterisation Protocol UK (CCP-UK) prospective cohort study of in-hospital complications among adults hospitalised with COVID-19 published in The Lancet (DOI `10.1016/s0140-6736(21)00799-6`, PMCID `PMC8285118`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8285118`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a prospective observational cohort study across 302 UK health-care facilities (`80 388` patients enrolled, `73 197` adults aged 19 years or older with complication outcomes).

The JATS XML contains two large cross-tabulated tables (`tbl1` and `tbl2`) and four figure captions. No figure bitmap was digitized; all audited counts and percentages come directly from `tbl1`, `tbl2`, the Abstract, and the Results prose.

## Audited Claims & Verbatim Quotes

Four contingency claims were anchored verbatim in the canonical JATS XML:

1. Abstract (`Findings`) gastrointestinal or liver complication incidence: `"and gastrointestinal or liver (0·8%, 7901 of 73 197) complications were also reported."`
2. Results (`cesec80`) acute kidney injury rate stratified by chronic kidney disease: `"Patients with chronic kidney disease were at the highest risk of acute kidney injury, with 39·8% (4785 of 12 182) developing acute kidney injury versus 21·6% (11 962 of 55 458) in patients without chronic kidney disease."`
3. Table 2 (`tbl2`) death and survival stratified by any in-hospital complication (`50 105` survivors, `23 092` deaths, `36 367` with any complication).
4. Table 1 (`tbl1`) diabetes status (`49 765` No, `15 855` Yes; `65 620` with recorded status) stratified by any complication.

## Deterministic Forensic Verification

Four contingency checks were run using the repository's forensic kernel:

1. `chk-abstract-gi-pct` (`contingency`). For `7901` gastrointestinal or liver complication cases out of `73 197` patients, the exact percentage is `10.794%` (`10.8%` at 1 decimal place, as printed in Table 1 and Table 2). The Abstract prints `0.8%`, a `9.99` percentage-point discrepancy. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-results-ckd-aki-pct` (`contingency`). In patients without chronic kidney disease, `11 962 / 55 458 = 21.570%` rounds cleanly to the printed `21.6%`. In patients with chronic kidney disease, `4785 / 12 182 = 39.279%` rounds to `39.3%`, whereas Results prints `39.8%` (a `0.52` percentage-point discrepancy). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t2-death-any-comp-clean` (`contingency`). Survival and death counts (`21 784` and `14 583` among `36 367` patients with complications; `50 105` and `23 092` overall) sum to `73 197`, and all four percentages (`59.9%`, `40.1%`, `68.5%`, and `31.5%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-diabetes-clean` (`contingency`). Diabetes counts (`49 765` No and `15 855` Yes) sum to `65 620`, and all four checked percentages (`75.8%`, `24.2%`, `73.6%`, and `26.4%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies occur in prose summaries while the underlying Table 1 and Table 2 cells hold exact counts and percentages. In the Abstract, `0·8%` omits the leading digit `1` from `10·8%` (`7901 / 73 197 = 10.794%`), which Table 1 and Table 2 both print accurately as `7901 (10·8%)`.

In Results, the chronic kidney disease numbers (`4785` and `12 182`) match Table 1 (`12 182` total with chronic kidney disease; `4785` with renal complications, where Table 1 reports column percentages `4785/17 752 = 27.0%`). Computing the row-wise acute kidney injury incidence gives `4785 / 12 182 = 39.279%` (`39.3%`), which differs from `39.8%` by `0.52` percentage points (outside `[39.75%, 39.85%]`).

## Falsification Checks & Alternative Explanations

Missing-data denominators and erratum status. Neither discrepancy can be explained by missing-data denominators because both prose statements supply the exact integer numerator and denominator alongside the percentage (`7901 of 73 197` and `4785 of 12 182`). CrossRef metadata records that The Lancet issued an erratum on July 31, 2021 (`10.1016/S0140-6736(21)01690-1`); however, the canonical PubMed Central JATS XML cached for this audit retains the uncorrected `0·8%` and `39·8%` strings.

One additional minor rounding discrepancy was noted in Results (`cesec80`) and not counted: `"51·3% (32 771 of 63 948) in those aged 50 years and older"`, where `32 771 / 63 948 = 51.2463%` rounds to `51.2%` (`0.054` percentage points below `51.3%`). Every percentage in Table 1 and Table 2 reproduced cleanly when verified against its corresponding block denominator.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the two verified prose percentage discrepancies (`0·8%` for `7901 of 73 197` in the Abstract and `39·8%` for `4785 of 12 182` in Results) present in the canonical PMC JATS XML. All checked Table 1 and Table 2 cells reproduced cleanly, and online appendix tables (pp 1-47), Cox/GAM regression outputs, and figures were not part of the JATS XML audit.
