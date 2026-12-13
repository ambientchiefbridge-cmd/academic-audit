# Audit Report: Depressed Myocardial Energetic Efficiency Increases Risk of Incident Heart Failure: The Strong Heart Study.

- Work ID: `nutr-pmc6678469`
- Track: `nutrition-epi`
- DOI: `10.3390/jcm8071044`
- PMCID: `PMC6678469`
- Journal: Journal of Clinical Medicine

## Target Work & Canonical Source Anchors

The target is a population-based cohort analysis by Losi, Izzo, Mancusi, Wang, Roman, Lee, Howard, Devereux and de Simone, published in the Journal of Clinical Medicine in July 2019 (DOI 10.3390/jcm8071044). It uses the second examination of the Strong Heart Study, a cohort of American Indian adults, and includes 1912 participants with preserved ejection fraction and no prevalent cardiovascular disease. Myocardial mechano-energetic efficiency per unit of left ventricular mass (MEEi) is estimated as stroke work divided by a double-product proxy for oxygen consumption, and it is analyzed in quartiles. Heart failure (HF) occurred in 126 participants over a follow-up described in the Results.

The canonical source is the PMC JATS XML record `pmc_pmc6678469`, retrieved from the NCBI E-utilities efetch endpoint, with the SHA-256 digest recorded in `source_snapshot.json`. Every quotation in this report was extracted from that record with `desk.py quote`. The record contains two tables and one figure. Table 1 gives the population and quartile characteristics, Table 2 gives three sequential Cox models, and Figure 1 is the cumulative hazard plot. Figure 1 was not used for any value.

## Audited Claims & Verbatim Quotes

The audit covers the age row of Table 1, the participant flow described in the Methods, and four hazard ratios from Table 2. The Table 1 age row reads "Age (years) 59 ± 8 59 ± 8 60 ± 8 59 ± 8 60 ± 8", with the whole population (n = 1912) listed first and the four MEEi quartiles (n = 478, 477, 479 and 478) listed after it. The Methods state the flow as follows: "From the population of 2794 participants available for the analysis, we excluded 441 participants with prevalent CV (220 with a history of myocardial infarction or cardiac ischemic disease, 44 with a history".

The Table 2 rows used were the low MEEi row, which reads "Low MEEi 0.005 1.83 1.21-2.79 0.026 1.61 1.06-2.44", the diabetes row "Diabetes <0.0001 3.11 2.01-4.80", and the current smoker row "Current Smoker 0.003 2.38 1.35-4.17". Table 2 has three model columns. The Methods state that the first Cox model contains LVH and E/A pattern, adjusted for age and sex, and that MEEi is first added in the second model. The two MEEi entries are therefore assigned to Models 2 and 3, and the diabetes and smoking entries to Model 3, which the Methods describe as the model that adds obesity and diabetes. This mapping is inferred from the Methods and was not printed as column labels in the cached record.

## Deterministic Forensic Verification

Six checks were run. Chk-1 and chk-2 used the `table_ratio_and_subgroup` log-ratio verifier on the low MEEi hazard ratios, 1.61 (Model 3) and 1.83 (Model 2). Chk-3 and chk-4 used the same verifier on the diabetes hazard ratio, 3.11, and the current-smoker hazard ratio, 2.38, both from Model 3. For each, the verifier tested whether the printed hazard ratio lies inside its printed interval, whether the interval midpoint on the log scale matches the hazard ratio within the rounding bound, and whether the printed p value agrees with the printed interval in its significance decision. All four passed. For example, the geometric midpoint of the low MEEi interval in Model 2 is 1.8374, against a printed ratio of 1.83, and the Model 3 midpoint is 1.6082, against a printed 1.61.

Chk-5 used the `subgroup_weighted_mean_conservation` mode on the Table 1 age row. The four quartile subgroups, with the printed sizes 478, 477, 479 and 478 and printed means 59, 60, 59 and 60, give a weighted mean of 59.499. The printed whole-population mean is 59 with a rounding bound of plus or minus 0.5, and the verifier found the quartile sizes sum to 1912 and the weighted mean is consistent with the printed whole-population value. Chk-6 used the `consort_and_km_conservation` mode on the Methods flow: 2794 available, minus 882 excluded, gives 1912 analyzed, and 882 is the sum of the printed exclusions 441, 94, 14 and 333. The arithmetic is exact. The flow check does not involve arms, so only the screening arithmetic was passed to the verifier.

Values used in these checks are of three kinds. Printed values are the Table 1 and Table 2 entries, the sample sizes, and the exclusion counts in the Methods. Derived values are the log-scale midpoints, the weighted mean, and the sum of exclusions. No value came from a figure image.

Outside the checks, I recomputed every whole-population percentage in Table 1 as the quartile-weighted average of its printed quartile percentages. Each was consistent with the printed whole-population value within the rounding of the quartile percentages. For example, hypertension gives 27.50 against a printed 27, and obesity gives 51.50 against a printed 51. These are arithmetic results and are not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 1 and Table 2 values and the Methods flow to the six checks.

Rounding bounds were computed for each printed value. A two-decimal hazard ratio is consistent with an exact value within half a unit in the second decimal. For the low MEEi row the printed count of HF cases is not given, but the Results state that low MEEi was present in 47 percent of the HF subgroup of 126 participants. The only integer count of HF cases consistent with 47 percent under rounding is 59, since 59 divided by 126 is 46.83 percent, and the next integer counts give 46.03 and 47.62 percent. The Results also state that low MEEi was present in 24 percent of the participants without HF. The low MEEi quartile contains 478 participants, so the participants without HF who are in that quartile number 478 minus 59, which is 419, out of 1786 non-HF participants. That gives 23.46 percent, which lies 0.04 points below the rounding interval starting at 23.5 percent. This is below the 0.2-point threshold in the audit rules, so it is recorded here and not counted. Its size depends on the derived count of 59 and on the assumption that all 478 quartile members are in the analyzed set.

The continuous-MEEi result is reported as a hazard ratio of 0.02 per unit, with a 95 percent interval of 0.002 to 0.347. The log-scale midpoint of that interval is 0.0263, which is 0.006 above the printed ratio. The verifier's asymmetry statistic for that row is 0.21, below its threshold of 0.35, so the row was not flagged. The row is recorded here and not counted. The sensitivity of this row is large, since the interval spans more than two orders of magnitude on the ratio scale.

## Falsification Checks & Alternative Explanations

The six checks pass, which argues against undisclosed rounding, a mismatched interval, or an arithmetic error in the cohort flow for the rows checked. The alternative explanation for the 24 percent figure is that the authors used a slightly different non-HF denominator or a different low-MEEi count. This cannot be tested because the paper does not print the counts by outcome.

The Results describe the per-unit MEEi estimate as "a significant 2% reduction of hazard of incident-adverse CV events", while the same sentence gives a hazard ratio of 0.02. A hazard ratio of 0.02 corresponds to a 98 percent reduction, and the outcome named in that sentence is cardiovascular events rather than heart failure. These are narrative discrepancies and are not counted, because no check type tests the wording of a result.

The Abstract reports follow-up as 9.2 plus or minus 2.3 years, while the Results report a median of 9.9 years with an interquartile range of 9.3 to 10.4 years. A mean of 9.2 with that median and range requires a strongly skewed distribution with a long lower tail. This is possible but cannot be tested from the printed summaries, so it is recorded and not counted.

For the age row, the printed p value is 0.004 in Model 1 and 0.007 in Model 2, although the printed hazard ratio (1.04) and interval (1.01 to 1.06) are identical in both. Rounding of the printed values allows both p values, so the difference is not treated as an inconsistency, and both fall in the same significance decision in any case. Other printed p values differ from the value implied by the printed interval by small amounts that do not change the decision, and these are not counted under the audit rules.

## Limitations & Scope of Verdict

The verdict covers six checks: four hazard-ratio consistency checks on Table 2, one age-mean conservation check on Table 1, and one participant-flow arithmetic check. It does not cover the Kaplan-Meier comparison, the Kendall tests for trend, the variance-explained figures for MEEi, the variance-inflation statement, or the cumulative hazard plot in Figure 1, none of which are reproducible from the printed values. The raw cohort data and the echocardiographic definitions were not available, so the audit cannot test whether the HR estimates would change under other specifications.

The quartile counts of 478, 477, 479 and 478 are printed and are used only in aggregate. The assignment of the two MEEi entries in Table 2 to Models 2 and 3 is inferred from the Methods, since the cached record does not print column labels for the models. The verdict is limited to the printed values at their printed precision, with the rounding-threshold discrepancy and the narrative discrepancies recorded and not counted.
