# Audit Report: Ambient fine particulate matter air pollution and the risk of hospitalization among COVID-19 positive individuals: Cohort study.

- Work ID: `nutr-pmc8040542`
- Track: `nutrition-epi`
- DOI: `10.1016/j.envint.2021.106564`
- PMCID: `PMC8040542`
- Journal: Environment international

## Target Work & Canonical Source Anchors

- `pmc_pmc8040542` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8040542&retmode=xml` (SHA-256: `4b79c17d24fc86682057c95bf8704b65f283c037998ca75f37e3a87864c3bb0b`)

The target is a cohort study of 169,102 US Veterans with a positive SARS-CoV-2 test between March 2, 2020 and January 31, 2021. The exposure is 2018 satellite-derived ambient PM2.5, assigned from the residential address in the year before the positive test. The outcome is hospitalization in a window from 7 days before to 15 days after the first positive test. The analysis is an adjusted Poisson regression that reports a relative risk per one interquartile range (1.9 ug/m3) of PM2.5.

The analyzed source is the PMC JATS full text. The methods text gives the cohort flow as 174,661 positive tests, 172,981 with a linkable residence, 172,786 with covariates, and 169,102 after excluding the 1% tails of the PM2.5 distribution. The flow counts were taken from that text. The appendix figures (flowchart, covariate balance, normality plots, maps) were not read as images.

## Audited Claims & Verbatim Quotes

The abstract and results make four checkable statements. First, the cohort has 169,102 participants, split into PM2.5 quartiles in Table 1. Second, there are 25,422 hospitalizations, with unadjusted rates of 11.9, 13.0, 16.1 and 19.4 percent by quartile. Third, the adjusted relative risk per IQR is 1.10 with a 95% CI of 1.08 to 1.12, and the pooled adjusted relative risk is 1.12 with a 95% CI of 1.09 to 1.15. Fourth, the cohort was formed by the 1% tail exclusion described in the methods.

Verbatim table extract for the cohort counts: "Number of participants 169,102 45,798 (27.08) 38,943 (23.03) 44,399 (26.26) 39,962 (23.63)".

Verbatim table extract for the outcome: "Hospitalization 25,422 (15.03) 5448 (11.90) 5056 (12.98) 7159 (16.12) 7759 (19.42)".

Verbatim table extract for the model estimates: "Adjusted 1.10 (1.08, 1.12)" in the Poisson block and "Adjusted 1.12 (1.09, 1.15)" in the pooled Poisson block of Table 2.

Verbatim methods extract: "resulting in a final analytic cohort of 169,102" and "Standard errors were generated using a robust sandwich variance estimator".

## Deterministic Forensic Verification

Four substantive checks were run and sealed in proof.json. All four reproduce.

Check chk-1 (supplement_conservation, denominator_conservation) takes the four quartile sample sizes from Table 1 as a partition of the cohort. The printed values 45,798, 38,943, 44,399 and 39,962 sum to 169,102, which equals the printed cohort total with zero declared missing or excluded. Each printed quartile share (27.08, 23.03, 26.26, 23.63 percent) was recomputed from these counts and reproduces at two decimals. The race, sex and smoking-status counts within each quartile also sum to that quartile's n in all four quartiles (derived; not a sealed check).

Check chk-2 (supplement_conservation, denominator_conservation) takes the four quartile hospitalization counts as a partition of the 25,422 hospitalizations. The printed values 5,448, 5,056, 7,159 and 7,759 sum to 25,422. Recomputed rates are 11.90, 12.98, 16.12 and 19.42 percent, each matching the printed value at two decimals. The overall rate, 25,422 divided by 169,102, is 15.03 percent, matching Table 1 and the text figure of 15.0 percent. These are event-count reconciliations, so the parameter main_text_n holds the event total rather than a sample size.

Check chk-3 (table_ratio_and_subgroup, log_ratio_ci_midpoint) tests the adjusted Poisson estimate 1.10 (1.08, 1.12). On the log scale the interval midpoint is exp((ln 1.08 + ln 1.12) / 2), which equals 1.0998 (derived). Allowing each printed value its half-unit rounding interval, the midpoint lies between 1.0948 and 1.1048, and the printed estimate lies between 1.0950 and 1.1050 (derived). The two bands overlap. The implied log-scale standard error is 0.0093 (derived from the CI width and 1.96).

Check chk-4 applies the same test to the pooled adjusted estimate 1.12 (1.09, 1.15). The midpoint is 1.1196 (derived), the midpoint band is 1.1146 to 1.1246, the printed-estimate band is 1.1150 to 1.1250, and the bands overlap. The implied log-scale standard error is 0.0137 (derived).

The text figures for the abstract (10 percent increase, 95% CI 8 to 12 percent) follow from the adjusted row. The interaction p-values (0.045 for race, below 0.001 for neighborhood disadvantage) cannot be recomputed because no test statistic or degrees of freedom are printed. The non-linear exposure-response curve in Figure 1 was not digitized, and no value from it is used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lays out the cohort flow and the four checks. Under the stated flow, each exclusion step is positive: 1,680 people lacked a linkable residence, 195 lacked covariates, and 3,684 were removed by the PM2.5 tail trim (all derived by subtraction from printed counts).

Table 3 reports the number excluded for each of four regions in the regional sensitivity analysis: Northeast 20,255, Midwest 42,853, South 77,658 and West 28,366. These sum to 169,132 (derived), which is 30 more than the analytic cohort of 169,102. If these four exclusions are subsets of one denominator, that denominator must be at least 169,132. The methods do not state the denominator for the regional analyses. The pre-trim cohort of 172,786 would contain these counts, so the discrepancy is consistent with a different denominator. It was not counted as a finding.

For the Wave 1 row, the printed 1.06 (1.01, 1.13) has a midpoint of 1.0683 (derived) and a midpoint band of 1.0633 to 1.0733. The printed-estimate band is 1.0550 to 1.0650. The overlap is only 1.0633 to 1.0650, so the row is consistent with the printed rounding only at the edge of the feasible range. It was not counted.

Converting the IQR estimate to a per-unit scale under a log-linear assumption gives 1.10 raised to the power 1/1.9, or about 1.051 per 1 ug/m3 (derived). The paper's own spline model was not recomputed, so this is an illustration of the printed estimate and not a result of the audit.

## Falsification Checks & Alternative Explanations

Denominator alternatives. The Table 3 regional sum exceeds the cohort total by 30. A larger regional denominator would remove that conflict, and the paper does not disclose one. The conflict is therefore recorded here and not counted.

Table 1 election-margin row, quartile 4. The printed median is -18.26 and the printed IQR bracket is (-38.12, -23.50). The median lies above the upper bound of the bracket, which is not possible for an ordered median and interquartile range. The printed bracket may contain a transcription error in one cell. The intended value cannot be determined from the paper, so this is recorded and not counted.

Table 2 Wave 3 row. The value 1.12 (1.09, 1.15) is identical to the pooled adjusted row. The two rows have different labels and come from separate models, and no whole row is duplicated including test statistics, so this is not treated as a cloned tuple. It is recorded and not counted.

Negative controls. The sodium control reports 1.00 (0.99, 1.00) and the accidental injury control reports 1.01 (0.92, 1.10). Both are consistent with their printed intervals. Neither was used as a check.

Alternative explanations for the reproduced numbers. The arithmetic reproduces under the stated denominators. It does not establish that the exposure contrast is free of confounding or misclassification. Those questions are outside the scope of this recomputation.

## Limitations & Scope of Verdict

The verdict covers arithmetic reproducibility only. The audit recomputed the printed quartile counts, hospitalization counts, percentages and the log-scale interval midpoints of two adjusted relative risks. It also checked the arithmetic of the cohort text and the abstract figures that derive from Table 2.

Not audited: the individual-level data (access is restricted), the SAS code, the appendix tables and figures, the non-linear exposure-response fit, the interaction test statistics (none printed), the negative-exposure model sample of 91,262, and the regional denominators in Table 3. The Table 1 and Table 2 values were taken from the JATS table rendering, and two cells in Table 1 show formatting artifacts (missing closing parentheses) that did not affect any counted check.

A REPRODUCED_CLEAN verdict here means that four substantive checks reproduced within rounding. It is not a judgment on the validity of the design, the adjustment set, or the causal reading of the estimates.
