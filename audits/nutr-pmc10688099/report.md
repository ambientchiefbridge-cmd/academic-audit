# Audit Report: Identification of high likelihood of dementia in population-based surveys using unsupervised clustering: a longitudinal analysis.

- Work ID: `nutr-pmc10688099`
- Track: `nutrition-epi`
- DOI: `10.1186/s13195-023-01357-9`
- Journal: Alzheimer's research & therapy (2023)

## Target Work & Canonical Source Anchors

- `pmc_pmc10688099` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10688099&retmode=xml` (SHA-256: `ee9661c60bcf74d41ad670f5c7586c2edf9e6050368204d1af66a2f85de7a767`)

The study applies multiple factor analysis and hierarchical clustering to longitudinal function and cognition data from 15,278 baseline participants aged 50 and over in the Survey of Health, Ageing and Retirement in Europe (SHARE), waves 1, 2 and 4 to 7. The algorithm assigns each participant at each wave to one of three clusters, and cluster 3 is labelled "Likely Dementia". The paper compares that cluster with self-reported dementia (area under the curve, sensitivity and specificity), describes its prevalence by sex and age, and estimates hazard ratios for nine modifiable risk factors using multistate models. A replication uses the English Longitudinal Study of Ageing (ELSA). The source is the PMC JATS XML. The supplement (Supplementary Tables 1 to 6 and the supplementary figures) was not retrieved, so the ELSA results and the variable lists could not be checked.

## Audited Claims & Verbatim Quotes

Six claims were sealed as checks against printed tables.

1. Results, Table 3 Model 1 hypertension, transition 1 to 3: "Hypertension 1.35 (1.14-1.16)". The point estimate lies outside its printed 95% interval (chk-1).
2. Results, Discrimination power: "The AUC metric ranged from 0.754 (0.722-0.787) to 0.830 (0.800-0.861)". Table 2 prints a largest AUC of 0.825 (0.794-0.855) at wave 4 and a smallest of 0.745 (0.712-0.777) at wave 7 (chk-2 and chk-3). The same range appears in the Abstract.
3. Results, Discrimination power: "Sensitivity peaked at wave 4 reaching 0.714 (0.659-0.770)". Table 2 prints 0.702 (0.646-0.759) for wave 4 (chk-4).
4. Results, first sensitivity analysis and second sensitivity analysis: "excessive alcohol drinking became a significant risk factor (1.34 [1.17 - 1.53])". Table 3 prints 1.37 (1.09-1.73) for drinking in Model 3 (chk-5).
5. Results, Cluster 3 at baseline: "often female ( n = 368 [68.6%])". Table 1 prints 368 (68.8%) out of 535 (chk-6).

## Deterministic Forensic Verification

Rows run: 66 hazard-ratio cells of Table 3 through the log-scale interval kernel, 17 count-and-percentage rows of Tables 1 and 2 through the contingency kernel, and six text-to-table comparisons. Rows sealed: seven. Rows that fail: two in Table 3 (hypertension and depression, both Model 1 1-to-3), and five text-to-table comparisons.

Sealed:

- chk-1 (Table 3 hypertension): the kernel returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. Point 1.35 lies above the upper limit 1.16. The log-scale midpoint of the printed interval is 1.15, and the asymmetry z is 36.1. Two decimals are printed throughout.
- chk-2 (AUC maximum): text 0.830, Table 2 0.825. Difference 0.005; tolerance 0.001. Fails.
- chk-3 (AUC minimum): text 0.754, Table 2 0.745. Difference 0.009; tolerance 0.001. Fails.
- chk-4 (wave 4 sensitivity): text 0.714, Table 2 0.702. Difference 0.012; tolerance 0.001. Fails. The printed interval midpoint of 0.702 is 0.7025, which agrees with the table.
- chk-5 (Model 3 drinking): text 1.34, Table 3 1.37. Difference 0.03; tolerance 0.01. Fails. The text pair equals the printed Model 3 hypertension entry.
- chk-6 (Cluster 3 female share): text 68.6, Table 1 68.8. Difference 0.2; tolerance 0.1. Fails. 368 divided by 535 is 68.79 percent.
- chk-7 (Table 3 Model 1 depression): 2.51 (1.06-3.07). The point is inside its interval, but the log midpoint of the limits is 1.80 and the asymmetry z is 1.22. Fails. The paper names no asymmetric interval method, and the other 64 intervals in the table are centred on their estimates. A lower limit of about 2.05 would centre the interval (derived).

Not sealed, with reasons:

- The 64 remaining Table 3 hazard-ratio cells pass the log-scale kernel. Near the threshold: Model 2 low education, 1.32 (0.91-1.9), midpoint 1.315. Passing rows are not sealed.
- The 17 count-and-percentage rows of Tables 1 and 2 reproduce on the contingency kernel. Table 2 cluster totals match the stated participant numbers in every wave, and Table 3 sample sizes are consistent (15,278 minus 105 gives 15,173; 15,173 minus 983 gives 14,190).
- Abstract: "associated with nine factors" followed by ten named factors, one of which (drinking) is not significant in Model 1 (0.79, 0.55-1.14). The Results and Discussion list nine factors without drinking. This is a text-level inconsistency with no kernel mode, so it is reported and not sealed.
- Results, first sensitivity analysis: "All of the above-described associations ... remained significant ... except for hypertension." Table 3 Model 2, 1 to 3, prints hypertension 1.36 (1.20-1.55), an interval that excludes 1. The statement of lost significance is not supported by the printed interval. No p-value is printed, so no kernel mode applies; not sealed.
- Results, second sensitivity analysis: "HRs of transition from cluster 1 ... did not change". Model 3 differs from Model 1 for hearing loss (1.74 to 1.20), physical inactivity (3.66 to 2.09), depression (2.51 to 1.78) and low education (1.92 to 1.77). Qualitative, not sealed.
- Sensitivity CI in the text, 0.659-0.770, differs from Table 2 at wave 4, 0.646-0.759. It is part of chk-4 and is not counted separately.
- The AUC lower limit in the text, 0.722, differs from the wave 7 lower limit, 0.712, by 0.010. It is part of chk-3 and is not counted separately.

Checks sealed: 7 (chk-1 to chk-7). Checks in the examination inventory marked untested were recomputed by hand or by kernel and reproduce; none is sealed.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism is a comparison of one printed value with a second printed value for the same quantity. For the Table 3 hypertension row, the point estimate is printed outside its own interval. The kernel finds no interval construction that produces this. The printed upper limit would need to be 1.60 for the point to sit at the log midpoint of the interval (1.35 squared, divided by 1.14). The check does not depend on the interval method: the point lies outside any interval that the paper could have computed, so the printed upper limit is not consistent with the printed point under any construction, including an asymmetric one.

For the text-to-table checks, the counterfactual is a tolerance comparison. The tolerance is the sum of the two half-units of the printed values. The AUC maximum and minimum, the sensitivity at wave 4, and the drinking hazard ratio all fail by more than their tolerance: by 0.004, 0.008, 0.011 and 0.02 respectively, against tolerances of 0.001, 0.001, 0.001 and 0.01. The female percentage gap is 0.2 against a tolerance of 0.1. Rounding cannot explain the first four, because each gap is several times the half-unit. The female percentage is at the boundary: 368 of 535 is 68.79 percent, so the printed 68.8 is correct and the text's 68.6 is the outlier.

Sensitivity of the headline. The abstract's AUC range and the Results sentence on wave 4 sensitivity move by 0.005 to 0.012. The conclusion of good discrimination (AUC between about 0.75 and 0.83, specificity above 0.93) is unchanged by any of the sealed values. The drinking and hypertension entries bear on the list of risk factors, which is the abstract's main finding. The hypertension interval is marked unclear for headline impact because the true upper limit is not printed; a corrected limit could leave the lower bound (1.14) above 1, in which case the factor remains associated, or it could change the reading. The sealed drinking mismatch does not change the significance decision for drinking in Model 3, where both intervals exclude 1. The Model 1 drinking estimate is 0.79 (0.55-1.14), so the abstract's inclusion of drinking among the nine risk factors is not supported by the main analysis; that statement is reported above and is not sealed.

## Falsification Checks & Alternative Explanations

For chk-1, the kernel was rerun with the asymmetric-method flag set to true. The point remains outside the interval and the result is unchanged. The printed decimals were varied (one, two and three decimals); the verdict does not change.

For chk-2 to chk-5, the two sides were matched on endpoint, arm, time, population, adjustment, scale and unit, and differ only in location and value. The alternatives considered were a different wave set, a different model or population (the Model 3 population is named in both places), a different transition, and the ELSA replication. None reproduces the text values with their printed intervals.

For chk-6, the alternatives were a different denominator and a different count. A denominator of 536 gives 68.7 percent, 537 gives 68.5, and no integer denominator gives 68.6 for a count of 368. A count of 367 over 535 gives 68.6 exactly, but the text prints 368.

Truncation was also tested for chk-6: truncating 68.79 to one decimal gives 68.7, not 68.6, so the female-percentage mismatch does not depend on the rounding convention. For chk-7, an asymmetric interval method (bootstrap or profile likelihood) would clear the check. The paper names no such method, and every other interval in the table apart from hypertension is symmetric on the log scale, so the check is sealed with that alternative stated. Depression remains associated under either reading, because both intervals exclude 1.

## Limitations & Scope of Verdict

The verdict covers the text and printed tables of the PMC JATS XML. The supplement, including the ELSA replication tables, the variable lists and the country-level results, was not retrieved. The multistate models, the imputation and the inverse-probability weighting were not recomputed, and the paper's data were not available. The sealed findings concern printed values that disagree between the text and the tables, one printed interval that does not contain its point estimate, and one that is not centred on it. They do not show which printed value is correct, and they do not test the clustering method, the cluster validity, or the dementia classification itself. The clinical interpretation of the cluster and of the risk-factor associations is outside this audit.
