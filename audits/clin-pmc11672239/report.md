# Audit Report: Safety and immunogenicity of an inactivated recombinant Newcastle disease virus vaccine expressing SARS-CoV-2 spike: A randomised, comparator-controlled, phase 2 trial.

- Work ID: `clin-pmc11672239`
- Track: `clinical-trials`
- DOI: `10.1016/j.vaccine.2024.126542`
- PMCID: `PMC11672239`
- Journal: Vaccine

## Target Work & Canonical Source Anchors

- `pmc_pmc11672239` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11672239&retmode=xml` (SHA-256: `59fb51c5947387d6be2f95d6097eb5d52541c9721d33a8c0b78c840a26c0855d`)
- `ctgov_nct05940194` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05940194`
- `ctgov_nct04830800` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04830800`

The target is a randomised, observer-blind, comparator-controlled phase 2 trial of the COVIVAC inactivated Newcastle disease virus vaccine expressing a stabilised SARS-CoV-2 spike, compared with VAXZEVRIA. The paper reports 374 randomised participants in three arms: COVIVAC 3 micrograms with 124, COVIVAC 6 micrograms with 125, and VAXZEVRIA with 125. The Table 1 arm sizes and the Table 2 denominators sum to 374. The registry record NCT05940194 lists an actual enrollment of 374 and a completed status. The trial is reported with three tables and three figures. Figures were not read, so no value in this audit was taken from a figure image. The supplement was not reviewed.

## Audited Claims & Verbatim Quotes

The audit checked four groups of printed values. Table 1 reports baseline sex counts with percentages for each arm. Table 2 reports solicited adverse event counts with percentages and Clopper-Pearson confidence intervals for each arm. Table 3 reports geometric mean fold rises (GMFR) of NT50 titers with 95 percent confidence intervals by age group and time point. The Methods state the registry and outcome definitions. The quoted fragments below are short numeric strings taken with the locator tool. Table 1 male count in the COVIVAC 3 micrograms arm: "64 (51·6 %)". Table 2 dose 1 pain or tenderness in the VAXZEVRIA arm: "90 (72·0 %)". Table 2 dose 1 fever of 38 degrees or higher in the VAXZEVRIA arm: "28 (22·4 %)". Table 3, 18 to 59 years at day 43, COVIVAC 3 micrograms: "31.20 (25·14, 38·74)". Table 3, 60 years and older at day 197, VAXZEVRIA: "13·36 (5·61, 31·82)". The Methods sentence on the outcome definitions is quoted as "The primary outcomes were safety and induction of neutralising antibodies by COVIVAC". The Methods sentence on the percentage intervals is quoted as "All treatment group percentages were supplemented with two-sided 95 % confidence intervals".

## Deterministic Forensic Verification

Six checks were run and all returned REPRODUCED_CLEAN. Three contingency checks recomputed the printed percentages from the printed counts and the arm denominators. The 90 of 125 (72.0 percent), 28 of 125 (22.4 percent) and 64 of 124 (51.6 percent) cells each reproduce at the printed one-decimal precision. Two table_ratio_and_subgroup checks tested whether the 95 percent log-scale intervals were centred on the printed GMFR. For 31.20 with interval 25.14 to 38.74, the geometric midpoint is 31.21. For 13.36 with interval 5.61 to 31.82, the geometric midpoint is 13.36 (derived). A registry_diff check compared the six primary outcome statements in the Methods with the primary outcomes registered for NCT05940194, and compared the analysed enrollment of 374 with the registered actual enrollment of 374. No divergence was found.

Derived values, computed in this audit and not printed in the paper, are as follows. Exact two-sided 95 percent Clopper-Pearson intervals were recomputed for the 11 Table 2 cells that use the header denominator, which are ten dose 1 cells and the dose 2 COVIVAC 3 micrograms cell. All 11 reproduce the printed interval bounds to one decimal place. The Table 3 interval midpoints on the log scale were recomputed for all 12 GMFR rows. For each row, the range of geometric midpoints implied by plus or minus 0.005 on each printed endpoint overlaps the rounding interval of the printed GMFR, and no midpoint differs from its printed GMFR by more than 0.011. The 18 to 59 year seroresponse percentages of 89.0, 92.8 and 85.4 correspond to 73 of 82, 77 of 83 and 70 of 82 (derived counts), and their Clopper-Pearson intervals reproduce the printed bounds. The baseline sex percentages sum to the arm sizes, and the 49.5 percent male figure in the Results text equals 185 of 374 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two printed sets of values did not reproduce exactly under the header denominators. The Table 2 dose 2 cells for the VAXZEVRIA arm (29.8 percent, 12.9 percent) and the COVIVAC 6 micrograms arm (39.0 percent) reproduce exactly, including their printed intervals, if the denominators are 124 and 123 rather than the header N of 125 for VAXZEVRIA and 125 for COVIVAC 6 micrograms. Under those denominators, 37 of 124 gives 29.8 percent with interval 22.0 to 38.7, 16 of 124 gives 12.9 percent with interval 7.6 to 20.1, and 48 of 123 gives 39.0 percent with interval 30.4 to 48.2. Under the header N the same counts give 29.6, 12.8 and 38.4 percent. The difference is therefore a denominator choice, which would change the printed percentages but not the counts.

The two COVIVAC 6 micrograms geometric mean titers in the Results text do not match their printed intervals. The 18 to 59 year value of 176.2 with interval 141.45 to 220.27 has a geometric midpoint of 176.51, and the 60 years and older value of 257.87 with interval 181.6 to 367.18 has a geometric midpoint of 258.22. The other four GMT values in the same paragraph reproduce their intervals to within 0.03 titer units. The mismatch in these two cells is 0.31 and 0.35 titer units, which would be reproduced by a different printed GMT or a different interval endpoint. The pattern affects one arm only.

## Falsification Checks & Alternative Explanations

The falsification check for each contingency, table_ratio_and_subgroup and registry_diff check is the methods quote listed in the proof bundle. For the percentage checks, the alternative explanation is a different denominator. The Table 2 dose 2 discrepancy above is explained by a denominator other than the header N, and this explanation is not stated in the table. Because the printed dose 1 cells reproduce with the header N, the dose 1 checks used the header N, and the dose 2 cells were not counted.

For the GMFR interval checks, the alternative explanation is that the interval was computed on a different scale or with a different point estimate. The Methods state a log-difference calculation with t-distribution intervals and antilog transformation, which implies a symmetric interval on the log scale. Under that stated method, the midpoint should equal the printed GMFR, and it does for all twelve rows.

For the GMT values in the 6 micrograms arm, the alternative explanations are a different GMT calculation population or an interval printed with a different endpoint. The Methods state that the GMT analysis excluded baseline-seropositive subjects, while the interval statement does not identify a different population. The audit could not determine from the printed text which value differs, so these two cells are reported here as discrepancies and are not counted as checks.

The power calculation sentence states 375 participants randomised. The Results state that 374 subjects were randomised and that the protocol-authorised sample size was reached. The registry records an actual enrollment of 374. This one-participant difference reads as the planned figure versus the achieved figure and was not counted.

Registration timing was also compared. The registry record NCT05940194 was first submitted on 2023-07-08 and first posted on 2023-07-11, while its recorded start date is 2021-08-11 and its primary completion date is 2021-10-18. The record was therefore created about 696 days after the trial started, and the article cites it without stating that the registration was retrospective. The earlier record NCT04830800 was submitted on 2021-03-12, two days after its own start, and its official title describes a phase 1/2 trial of the same vaccine. The phase 2 stage may have been covered by that prospectively registered phase 1/2 protocol before it was split into its own record, and the article calls this study the phase 2 stage of a phase 1/2 trial. Because that explanation cannot be ruled out from the cached sources, the registration timing is reported here and not counted as a finding.

## Limitations & Scope of Verdict

The verdict covers six checks on printed percentages, printed geometric mean fold rises, the printed analysed enrollment and the registered primary outcomes. The individual-level trial data, the statistical analysis plan and the supplement were not available to this audit. The Mann-Whitney and T cell frequency results, and the GMT ratios in the supplement, were not recomputed. The reference list was not checked, because the citation integrity check returned an HTTP 429 response during precheck. Figure values were not used. The REPRODUCED_CLEAN verdict reflects only the checks listed in the proof bundle. The discrepancies described above are reported for transparency and do not change the verdict under the audit rules, and this report does not state a view on the vaccine's safety or efficacy, the trial design, or the interpretation of the immunogenicity results.
