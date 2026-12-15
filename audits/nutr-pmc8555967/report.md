# Audit Report: Effectiveness of a third dose of the BNT162b2 mRNA COVID-19 vaccine for preventing severe outcomes in Israel: an observational study

- Work ID: `nutr-pmc8555967`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02249-2`
- PMCID: `PMC8555967`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an observational target-trial emulation published in The Lancet in 2021 evaluating a third dose of the BNT162b2 mRNA COVID-19 vaccine using electronic health records from Clalit Health Services in Israel (DOI 10.1016/s0140-6736(21)02249-2, PMCID PMC8555967). The canonical anchor is the PubMed Central JATS full text (`pmc_pmc8555967`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier is listed because the study is an observational cohort study rather than a clinical trial.

The Results report 1 158 269 eligible individuals in the third-dose group and 728 321 matched individuals in each of the two-dose control and three-dose booster groups, with 198 476 individuals appearing in both groups sequentially as documented in the Table 1 footnote. The JATS file contains four tables (Tables 1 to 4) and two figures. No figure image was inspected numerically for this audit.

## Audited Claims & Verbatim Quotes

The audited claims cover the baseline counts and percentages in Table 1 (sex, population sector, and CDC risk-factor count bins across both matched groups) and the subgroup sample-size conservation in Table 3 across sex and coexisting-condition strata for hospital admission and severe disease. Each locator in `proof.json` carries a verbatim quote verified against the JATS XML.

Table 1 reports "Sex Female 371 435 (51·0%) 371 435 (51·0%) Male 356 886 (49·0%) 356 886 (49·0%)", followed by "Population sector Jewish 612 006 (84·0%) 602 402 (82·7%) Arab 92 656 (12·7%) 102 067 (14·0%)" and Ultra-Orthodox Jewish counts of 23 659 (3·2%) and 23 852 (3·3%), and "CDC risk factor count 0 340 607 (46·8%) 340 607 (46·8%) 1 175 738 (24·1%) 175 738 (24·1%) 2 90 704 (12·5%) 90 704". Table 3 reports day-7 at-risk sample sizes of 458 552 males and 483 548 females for hospital admissions alongside coexisting-condition strata of 462 690, 336 850, and 142 560, and 458 652 males and 483 614 females for severe disease alongside coexisting-condition strata of 462 706, 336 902, and 142 658.

## Deterministic Forensic Verification

Six deterministic checks were executed against the printed counts, percentages, and subgroup totals.

1. `chk-t1-sex-by-dose` (contingency). Sex counts sum to 371 435 + 356 886 = 728 321 in both the two-dose and three-dose columns (1 456 642 total records). All four printed percentages (51.0% female, 49.0% male) reproduce at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-population-sector` (contingency). Population-sector counts sum to 612 006 + 92 656 + 23 659 = 728 321 in the two-dose group and 602 402 + 102 067 + 23 852 = 728 321 in the three-dose group. All six printed percentages (84.0%, 12.7%, 3.2%, 82.7%, 14.0%, 3.3%) reproduce at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-cdc-risk-count` (contingency). CDC risk-factor count bins sum to 340 607 + 175 738 + 90 704 + 121 272 = 728 321 in both groups, matching exact matching across arms, and all printed percentages (46.8%, 24.1%, 12.5%, 16.7%) reproduce at one decimal place. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-admissions-sex-sum` (supplement_conservation). Hospital-admission subgroup totals by sex (458 552 + 483 548) equal 942 100. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-admissions-comorb-sum` (supplement_conservation). Hospital-admission coexisting-condition strata (462 690 + 336 850 + 142 560) equal 942 100, matching the sex-stratum sum. Verdict: REPRODUCED_CLEAN.
6. `chk-t3-severe-sex-sum` (supplement_conservation). Severe-disease subgroup totals by sex (458 652 + 483 614) equal 942 266, matching the severe-disease coexisting-condition sum (462 706 + 336 902 + 142 658 = 942 266). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes how each Table 1 contingency distribution and each Table 3 subgroup stratification maps deterministically to the cohort denominators. Because every Table 1 percentage is printed to one decimal place against a denominator of 728 321, rounding uncertainty is less than 0.0001 percentage points (less than one individual), leaving zero ambiguity in any reported cell.

In Table 3, the combined day-7 at-risk sample size for hospital admissions (942 100) is conserved exactly across both sex and comorbidity axes, as is the severe-disease sample (942 266). Events also reconcile across axes: 140 + 91 = 231 two-dose hospital admissions and 21 + 8 = 29 three-dose admissions match Table 2; 103 + 54 = 157 two-dose severe cases and 13 + 4 = 17 three-dose severe cases also match Table 2. Age-group sums in Table 3 are slightly smaller (899 396 for admissions and 899 550 for severe disease) because the printed age strata start at 16 years whereas recruitment from Aug 30, 2021 included individuals aged 12 to 15 years.

## Falsification Checks & Alternative Explanations

We checked whether any asymmetry in the 95% confidence intervals for 1 minus risk ratio in Tables 2, 3, and 4 indicated a computational error. The Statistical analysis section states that 95% CIs were computed using the nonparametric percentile bootstrap method with 1000 repetitions, which naturally produces asymmetric bounds around Kaplan-Meier risk ratios without implying log-scale symmetry errors.

We also noted a typographical date error in the Abstract and Methods text, which states the study period began on "July 30, 2020" rather than July 30, 2021, whereas the subsequent eligibility paragraph correctly specifies July 30, 2021 (and booster doses were only administered in 2021). This prose typo does not affect any counted numerical check.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the six verified Table 1 and Table 3 count, percentage, and subgroup-conservation checks. Individual-level electronic health records, bootstrap replicates, Kaplan-Meier survival curves, and the online appendix were not available in the canonical JATS source and were not re-executed.
