# Audit Report: Clinical impact of COVID-19 on patients with cancer (CCC19): a cohort study

- Work ID: `nutr-pmc7255743`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31187-9`
- PMCID: `PMC7255743`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the COVID-19 and Cancer Consortium (CCC19) cohort study published in The Lancet (DOI `10.1016/s0140-6736(20)31187-9`, PMCID `PMC7255743`), analyzing 928 patients with active or previous malignancy and confirmed SARS-CoV-2 infection accrued between March 17 and April 16, 2020. The canonical source anchors are the PubMed Central JATS full-text XML (`pmc_pmc7255743`) and the ClinicalTrials.gov observational registry record NCT04354701 (`ctgov_nct04354701`), both hashed in `source_snapshot.json`.

The JATS document contains three tables (`tbl1`, `tbl2`, `tbl3`) and two figures. No figure image was digitized; all audited numbers were taken directly from the JATS XML tables, text, and ClinicalTrials.gov JSON. The Lancet formats decimals with middle dots (`1·84`) and reports integer-rounded percentages across Table 1 and Table 2.

## Audited Claims & Verbatim Quotes

Four claims were extracted and verified against the canonical anchors:

1. Registry linkage (`sec[@id='cesec20']`): `This study is registered on ClinicalTrials.gov , NCT04354701 , and is ongoing.`
2. Table 2 (`tbl2`) 30-day all-cause mortality by sex: `Female (n=459) 43 (9%)`, `Male (n=468) 78 (17%)` (`*Data not shown for one patient, with sex not specified`).
3. Table 3 (`tbl3`) multivariable partially adjusted odds ratio for age per 10 years: `1·84 (1·53-2·21)`.
4. Table 3 (`tbl3`) multivariable partially adjusted odds ratio for azithromycin plus hydroxychloroquine versus neither: `2·93 (1·79-4·79)`.

## Deterministic Forensic Verification

Four deterministic checks were executed using the repository kernel:

1. `chk-registry-nct04354701` (`registry_diff`): Compares NCT04354701 against the published cohort report. NCT04354701 is registered as an observational prospective patient registry (`studyType: OBSERVATIONAL`, `patientRegistry: true`) with `19 275` actual enrollment and estimated completion in December 2029, while the paper reports the initial `928` analysable patients accrued through April 16, 2020 under an explicitly disclosed ongoing registry. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-died-by-sex` (`contingency`): Verifies `43` of `459` females (`9.37%` -> `9%`) and `78` of `468` males (`16.67%` -> `17%`), summing to `121` total deaths and `927` patients with specified sex (`1` not specified in Table 1). Verdict: `REPRODUCED_CLEAN`.
3. `chk-or-age-1-84` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `1.53` and `2.21` as `1.839`, matching `1.84`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-hcq-azith-2-93` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `1.79` and `4.79` as `2.928`, matching `2.93`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All printed Table 1 and Table 2 percentages were checked programmatically against their denominators (`n=928` in Table 1 and subgroup `n` in Table 2), and all Table 3 bivariable and multivariable odds ratios were checked for log-scale CI symmetry. Zero percentage-to-count discrepancies and zero log-scale midpoint violations were detected. For `chk-or-age-1-84` and `chk-or-hcq-azith-2-93`, the rounding-induced uncertainty on the geometric midpoint is under `0.01`, well inside the 2-decimal precision of the printed odds ratios.

## Falsification Checks & Alternative Explanations

Three potential registry-alignment flags were evaluated and ruled out by study design and explicit disclosure. First, NCT04354701 lists `studyFirstSubmitDate` as `2020-04-16`, `30` days after the `2020-03-17` start date; this is within the 90-day window and applies to an observational patient registry rather than an interventional clinical trial. Second, the registry `primaryOutcomes` field describes the five-part REDCap data-collection survey rather than the 30-day mortality endpoint analyzed in this cohort report. Third, the registry enrollment (`19 275`) reflects cumulative ongoing multi-year accrual whereas the paper explicitly restricts its cohort to baseline forms entered between March 17 and April 16, 2020 (`1035` records, `928` analysable).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited registry linkage, Table 2 sex-stratified mortality counts and percentages, and Table 3 odds-ratio confidence interval consistency, supported by an automated scan of all Table 1–3 counts and ratios. Online appendix tables (pp 22–31), multiple-imputation sensitivity models, and figure panels were outside the JATS XML snapshot and were not re-executed from patient-level data.
