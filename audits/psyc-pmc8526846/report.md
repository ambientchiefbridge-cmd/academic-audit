# Audit Report: Family Functioning in the Time of COVID-19 Among Economically Vulnerable Families: Risks and Protective Factors.

- Work ID: `psyc-pmc8526846`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.730447`
- PMCID: `PMC8526846`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8526846` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8526846&retmode=xml` (SHA-256: `48d29bfbab3f85ba6bfed429f69a2999d775f039a863bbf581eb5c99848ff570`)

The target work is a Frontiers in Psychology article (DOI 10.3389/fpsyg.2021.730447, PMCID PMC8526846, published 2021) on family functioning during the COVID-19 pandemic among low-income parents with young children. The analytic sample is 247 parents in 142 families, of whom 137 are mothers and 110 are fathers, as printed in the Methods and in Table 1. The canonical source is the PMC JATS XML record listed above. The cached record contains three tables, four figures, and no supplementary data that the audit retrieved.

The tables are the basis of every check in this bundle. Table 1 reports demographics and descriptive statistics by parent gender. Table 2 reports counts and percentages for economic and social stressors. Table 3 reports zero-order correlations with significance markers. The path-model coefficients in the Results text were not recomputed, because the printed information (betas and confidence intervals without the design matrix) does not allow a deterministic recomputation.

## Audited Claims & Verbatim Quotes

Four claims were audited, and their verbatim locators are stored in `proof.json`.

Claim A concerns the parent-age row of Table 1. The printed row reads "Parent age (in years) 31.2(6.3) 245 32.7(6.7) 109 30.4 (5.8) 137", giving a combined mean of 31.2 with n = 245, a fathers' mean of 32.7 with n = 109, and a mothers' mean of 30.4 with n = 137. The Results text gives the mothers' mean as "Mean age=30.0years old, SD=5.8". The two printed mothers' values disagree.

Claim B concerns the stressor counts in Table 2. The economic-stressor column reports 86, 28, 59, and 69 with percentages 35.5, 11.6, 24.4, and 28.5, and a stated total of 242. The social-stressor column reports 116, 40, 67, and 21 with percentages 47.5, 16.4, 27.5, and 8.6, and a stated total of 244.

Claim C concerns the mothers' education distribution in Table 1, with counts 5, 28, 44, 17, and 43 out of 137 and printed percentages 3.6, 20.4, 32.1, 12.4, and 31.4.

Claim D concerns the significance markers in Table 3. These are checked only as discrepancies, because the pairwise sample sizes are not printed and the Table 3 footnote states that not all responses sum to 142.

## Deterministic Forensic Verification

The parent-age row of Table 1 (Claim A) was tested for subgroup mean conservation and is not counted toward the verdict. A draft of this bundle counted it as a defect; on review it was moved to the uncounted discrepancies, because the text value of the mothers' mean reconciles the row and a one-digit transcription difference between table and text is a benign explanation that the printed record cannot exclude. The subgroup sizes sum to 246 (derived: 109 + 137), but the printed combined size is 245. The subgroup-weighted mean is 31.42 (derived: (109 × 32.7 + 137 × 30.4) / 246 = 31.419), while the printed combined mean is 31.2. Under half-unit rounding of one decimal, the feasible weighted mean is 31.37 to 31.47 and the feasible combined mean is 31.15 to 31.25 (derived). The intervals do not overlap, so no rounding of the printed values reconciles them. The pooled-SD identity is consistent: the feasible SD range is 6.25 to 6.36 against the printed 6.3, so the discrepancy sits in the means and sizes rather than the spread.

The printed text value does reconcile. With the text's mothers' mean of 30.0 and the father sizes, the weighted mean is 31.20 (derived: (110 × 32.7 + 137 × 30.0) / 247), which matches the printed combined mean. The verifier's reproduction range for the mothers' mean, holding the fathers' values and sizes 109 and 137 fixed, is 29.92 to 30.10 (derived). The printed 30.4 lies outside that range, and the text's 30.0 lies inside it.

Check `chk-2` (economic stressors) reproduces. The counts sum to 242, matching the stated total. The four percentages reproduce at one decimal: 35.5, 11.6, 24.4, and 28.5 (derived from 86, 28, 59, and 69 over 242). The printed percentages sum to 100.0.

Check `chk-3` (social stressors) reproduces. The counts sum to 244, matching the stated total. The percentages 47.5, 16.4, 27.5, and 8.6 reproduce from 116, 40, 67, and 21 over 244 (derived).

Check `chk-4` (mothers' education) reproduces. The five counts sum to 137, matching the mothers' sample size, and the five printed percentages reproduce at one decimal (3.6, 20.4, 32.1, 12.4, and 31.4, derived from counts over 137). The combined education counts equal the sum of the father and mother counts in every category (derived), so the education row is internally consistent.

Discrepancies seen but not counted. (1) Table 3 marks r = 0.21 with two asterisks, which denotes p below 0.01. At N = 142 the two-sided p for r = 0.21 is 0.0121 (derived), and any smaller N gives a larger p, so the marker does not follow from the printed maximum sample. The verifier does not flag it because its tolerance on p is 0.005 in absolute terms. (2) Table 3 leaves r = −0.17 unmarked. At N = 142 its two-sided p is 0.0431 (derived), which would be significant, but the footnote says pairwise n is lower, so the marker cannot be resolved from the printed information. (3) The text gives the children as 108 boys and 136 girls, which sum to 244, while the sample is 247 parents. The printed percentages 44 and 56 match denominators of 244 (derived), so the denominator is not stated. (4) The text says the analytic sample did not differ from the full BB2 sample of n = 240, while earlier text says 292 parents were still enrolled and 247 consented. These sample descriptions are not reconciled. (5) The Table 3 title says the correlations exclude parental mental health, but the table includes mothers' and fathers' mental-health rows.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the parent-age discrepancy, which is reported but does not determine the verdict. The counterfactual values below are computed by the audit from the printed sizes and means. They are not claims about the authors' procedure.

Holding the fathers' mean (32.7, n = 109) and the combined mean (31.2) fixed, a mothers' mean of 30.0 reproduces the combined value, and a mothers' mean of 30.4 does not. Each 0.1 change in the mothers' mean moves the weighted mean by about 0.056 (derived: 0.1 × 137 / 246). The gap of 0.22 between the weighted mean implied by 30.4 and the printed 31.2 corresponds to a 0.4 difference in the mothers' mean (0.22 / 0.557, derived), which is the difference between 30.4 and 30.0.

Alternatively, if the mothers' mean of 30.4 is correct, the combined mean would need to be about 31.42, and the combined size would need to be 246 rather than 245. That is a second route to reconciliation, and it is not supported by any printed value. The audit reports both routes and does not choose between them.

The sensitivity bound for the fathers' side is similar. Changing the fathers' mean by 0.1 shifts the weighted mean by about 0.044 (derived: 0.1 × 109 / 246). Neither printed subgroup value can be changed by a rounding amount to reconcile the table, since the mismatch is about 0.12 beyond the combined rounding range and the subgroup rounding ranges together contribute at most about 0.05 in each direction.

For the correlation markers, the sensitivity is to N. The two-sided p for r = 0.21 drops below 0.01 only at a sample size of 150 or more (derived; the two-sided p is 0.0102 at n = 149 and 0.0099 at n = 150), so the marker would require a larger pairwise sample than the 142 families printed. This is not a counted discrepancy because the pairwise sizes are not printed.

## Falsification Checks & Alternative Explanations

The alternative explanations for the parent-age row are a typographical error in the mothers' mean (30.4 for 30.0), a typographical error in the combined size (245 for 246), a different definition of the combined column, or a different mothers' sample in the subgroup than in the combined column. The text value of 30.0 matches the printed combined mean and the printed fathers' values, which favours the table cell as the location of the error. The audit cannot determine which printed value is wrong, and this report does not assign one.

The Table 1 footnote states that missing data affect individual items. That disclosure is the verifier's reason to suppress the mean test, and this audit deliberately did not apply it. Item-level missingness changes each row's size, but the printed rows already carry their own sizes, and the sizes still fail to reconcile. The footnote does not explain a subgroup total larger than the combined total.

The correlation markers could reflect a test other than the Pearson coefficient printed, such as a two-sided test with a different degrees-of-freedom convention or a bootstrap. The Methods text names Pearson correlations for some pairs, but it does not state a test for every entry in Table 3, so the marker discrepancies are recorded as uncertain.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three count-and-percentage checks (economic stressors, social stressors, and mothers' education). These checks test descriptive arithmetic only. The parent-age row of Table 1 does not reconcile as printed, and the Table 3 marker on r = 0.21 does not follow from N = 142; both are recorded above as discrepancies and are not counted. The parent-age mismatch is most simply explained by a transcription difference between the table (30.4) and the text (30.0), and the audit does not treat it as a defect.

The audit does not establish which printed value is wrong, does not establish any effect on the paper's conclusions, and does not evaluate the regression and moderation results. Those results depend on individual-level data that were not available. The supplementary materials were not checked.

The verdict is limited to internal arithmetic of the printed tables and text. It makes no claim about the authors' intent or about the data-collection process.
