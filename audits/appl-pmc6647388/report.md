# Audit Report: Changing Social Norms: the Importance of "Organized Diffusion" for Scaling Up Community Health Promotion and Women Empowerment Interventions.

- Work ID: `appl-pmc6647388`
- Track: `applied-econ`
- DOI: `10.1007/s11121-019-00998-3`
- PMCID: `PMC6647388`
- Journal: Prevention Science (2019)

## Target Work & Canonical Source Anchors

This paper reports three case studies of organized diffusion in community health and empowerment programs in Mali, Nepal, and Nigeria. Case study 1 (the CEP program in Mali) reports anticipated family reactions to female genital cutting at baseline, midline, and endline in Table 2. Case study 2 (the change study in Nepal) reports odds ratios from a generalized estimating equation model in Table 3. Case study 3 (the V4C program in Nigeria) reports regression coefficients and standard errors in Tables 4 and 5.

The canonical source is the PMC JATS record in the source snapshot, retrieved from the efetch endpoint with the SHA-256 hash recorded there. The bundle audits only the printed values in Tables 2 and 3, together with the text sentences that restate them.

## Audited Claims & Verbatim Quotes

Table 2 prints the anticipated family reactions as percentages with counts in parentheses. The verified table text is: "Anticipated family reaction Baseline Midline Endline Positive 84.06 (269) 35.11 (178) 25.31 (245) Negative 14.69 (47) 60.75 (308) 62.71 (607) Indifferent 1.25 (4) 4.14 (21) 11.98 (116)". The Analysis section states: "For each of these questions, we calculated response option frequencies stratified by time period (Table 2 )".

Table 3 prints the odds ratios with 95 percent confidence limits. The verified table text includes "Direct exposure to message 2.36*** 1.43 3.90" and "Direct exposure to message × live in high diffusion community 0.18*** 0.06 0.50". The Analysis section states: "The analysis strategy included the use of generalized estimating equations with a logit link".

The claims checked are that each printed percentage in Table 2 equals its count divided by a column total, and that each printed odds ratio is consistent with its printed confidence limits on the log scale under the printed rounding.

## Deterministic Forensic Verification

Five checks were run. Three contingency checks test the Table 2 columns. The column totals are derived by adding the three printed counts in each column: 269 + 47 + 4 = 320 at baseline, 178 + 308 + 21 = 507 at midline, and 245 + 607 + 116 = 968 at endline. These totals are derived, not printed. With these denominators, every printed percentage reproduces to within 0.0035 percentage points, which is within the printed rounding at two decimals. The baseline positive percentage reproduces only with a denominator of 320, the midline one only with 507, and the endline one only with 968 among denominators from 269 to 1199.

Two log-scale checks test Table 3. For the interaction term, the printed odds ratio is 0.18 with limits 0.06 and 0.50. The geometric midpoint of the limits is 0.173 at the printed values. Allowing the printed rounding of each value, the geometric midpoint ranges from about 0.165 to 0.181, and the printed point estimate ranges from 0.175 to 0.185. The two ranges overlap, so the check is consistent. For the main effect of direct exposure, the printed odds ratio is 2.36 with limits 1.43 and 3.90, and the geometric midpoint is 2.362. Allowing rounding, the two ranges also overlap.

Three text sentences restate printed or derived values and were checked as well. The text gives 67.01 percent (717) of 1070 respondents who heard a message directly; 717 divided by 1070 is 67.01 percent. The text gives 76.57 percent (549) of those 717, which is 549 divided by 717, or 76.57 percent. The text gives 18.41 percent (197) of 1070, which is 18.41 percent. The text gives the stratified odds ratios of 5.24 (1.93, 14.19) and 0.90 (0.61, 1.34), which match Table 3 exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the Table 2 percentages and the Table 3 limits feed the five checks. Under the printed rounding, the Table 2 percentages fix the denominators to 320, 507, and 968, and no other integer denominator in the range tested reproduces them. The Table 3 log-scale midpoint has a sensitivity of about 0.02 odds ratio units at the printed precision, which is inside the overlap described above. The interaction model and the stratified model are mutually consistent under rounding: 5.10 multiplied by 0.18 gives 0.89 to 0.94, and the stratified estimate of 0.90 falls inside that range.

All values in this section are printed values, derived column totals, or arithmetic computed from them. No value was read from a figure image. Figure 1 was not used.

## Falsification Checks & Alternative Explanations

The following items were noticed and are reported without being counted as findings.

The Table 3 main-effects entry for listening and discussion group membership is printed as 1.35 with limits 0.94 and 1.94 and one asterisk, which denotes p below 0.10. From the printed limits, the two-sided p-value is about 0.10. Allowing the printed rounding of the limits gives a range of about 0.096 to 0.113, so the single asterisk is marginal and was not counted.

The Table 3 footnote defines the star levels as "* p < .10 **; p < .05; *** p < .01", which is garbled, since the first symbol is printed with a stray separator. The intended levels are assumed, and the omission was not counted.

Tables 4 and 5 print standard errors in parentheses and star levels, but no exact p-values or residual degrees of freedom. A spot check of starred coefficients in these tables, using the printed coefficient divided by the printed standard error with a large-sample normal approximation, found no star-level inconsistency. This spot check is not a counted check, because the printed information does not allow an exact recomputation.

The principal alternative explanations for any residual discrepancy are the generalized estimating equation working correlation and the clustering by enumeration area, which affect the model-based standard errors. Neither can be recomputed from printed summaries.

## Limitations & Scope of Verdict

The verdict covers five arithmetic checks: three on Table 2 percentages and two on Table 3 odds ratio limits, together with the text restatements listed above. The raw survey data are not in the source snapshot, so the generalized estimating equation models could not be refitted and no p-value from Table 3 was recomputed. Table 1, a methods overview, and Tables 4 and 5 were read for consistency but were not formally checked. Figure 1 and the supplementary materials were not used. The verdict does not assess the causal interpretation of the case studies or the choice of model. It is a statement that the printed percentages and odds ratio limits are arithmetically consistent under the printed rounding.
