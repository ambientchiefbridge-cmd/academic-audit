# Retrenchment under climate-driven risks in subsistence farming communities.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12092560/) in Population and environment (2025, [DOI 10.1007/s11111-025-00493-8](https://doi.org/10.1007/s11111-025-00493-8)) with the authors’ [public deposit](https://github.com/nchoquettelevy/Nepal_Climate_Survey). The files used here are `Nepal_ClimateSurvey_Analysis.ipynb`, `AnnualExposure.csv`, `ClimateChangeData_public.csv`, `Information.csv`, `SocialNetworks.csv`, `ClimateRiskPerceptions.csv`, `ClimateRiskPerceptions.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Can the data and analysis notebook reconstruct the climate risk measure used to study livelihood decisions in Nepal? The comparison focuses on how many survey responses support Table 3 and whether the reported distributions follow from the published scoring rules. Table 2 provides a separate check of hazard exposure and access to information.

## Audited Claims & Verbatim Quotes

The selected passages include “\usepackage{amssymb} \usepackage{amsbsy} \usepackage{mathrsfs} \usepackage{upgreek} \setlength{\oddsidemargin}{-69pt} \begin{document}$$-$$\end{document} - 0.797,0.915] 0.268 0.270 [0.105, 0.455] Statistics are reported for \documentclass[12pt]{minimal} \usepackage{amsmath} \usepackage{wasysym} \usepackage{amsfonts} \usepackage{amssymb} \usepackage{amsbsy} \usepackage{mathrsfs} \usepackage{upgreek} \setlength{\oddsidemargin}{-69pt} \begin{document}$$N = 500$$\end{document} N = 500 observations” and “survey of 500 farming households”. The methods anchor reads “we combine information on the salience of climate factors and the perception of future climate risks”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Complete composite scores. Printed 500. Requiring all six direction responses gives 499. Counting all questionnaire rows gives 500.
- Households surveyed. The paper gives 500. The calculation gives 500.
- Hazards Mean. The paper gives 3.09. The calculation gives 3.094.
- Hazards SD. The paper gives 1.32. The calculation gives 1.323884.
- Hazards Low. The paper gives 2.00. The calculation gives 2.
- Hazards High. The paper gives 4.00. The calculation gives 4.
- Information sources Mean. The paper gives 3.93. The calculation gives 3.93.
- Information sources SD. The paper gives 2.17. The calculation gives 2.171297.
- Information sources Low. The paper gives 2.00. The calculation gives 2.
- Information sources High. The paper gives 5.00. The calculation gives 5.
- Groups Mean. The paper gives 1.36. The calculation gives 1.356.
- Groups SD. The paper gives 1.06. The calculation gives 1.059958.
- Groups Low. The paper gives 1.00. The calculation gives 1.
- Groups High. The paper gives 2.00. The calculation gives 2.
- Risk direction Mean. The paper gives 0.407. The calculation gives 0.4071476.
- Risk direction SD. The paper gives 0.395. The calculation gives 0.3945695.
- Risk direction Low. The paper gives 0.167. The calculation gives 0.1666667.
- Risk direction High. The paper gives 0.667. The calculation gives 0.6666667.
- Salience Min. The paper reports 0.169. The script returns 0.09615385. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Salience Mean. The paper reports 0.655. The script returns 0.6159615. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Salience SD. The paper reports 0.138. The script returns 0.1463168. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Salience Low. The paper reports 0.610. The script returns 0.5576923. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Salience High. The paper reports 0.746. The script returns 0.7115385. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Composite Min. The paper reports -0.797. The script returns -0.7692308. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Composite Max. The paper reports 0.915. The script returns 0.9038462. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Composite Mean. The paper reports 0.268. The script returns 0.2515801. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Composite SD. The paper reports 0.270. The script returns 0.2559053. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Composite Low. The paper reports 0.105. The script returns 0.09294872. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.
- Composite High. The paper reports 0.455. The script returns 0.4342949. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside Complete composite scores.

## Deterministic Forensic Verification

I reran the score construction from the authors’ Analysis notebook with the public questionnaire. I used the current NumPy spelling for missing values and skipped graphics and file exports. The independent script counts distinct hazards across seven annual records per household. It centers six expectations on the response for no change and uses the observed maximum for scaling. Salience compares long term weather with the fourteen other factors. The composite is the product. Low and high in the comparisons denote the first and third quartiles. Min and max denote observed extremes.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The published count is recovered by including every household in the file. This is appropriate for describing enrollment. Calculating the direction measure requires six responses, and one household has a missing input. Giving this household a neutral score would lower the reconstructed composite mean slightly. Even awarding the largest possible score of one could only raise the mean to about 0.253. The gap to 0.268 therefore involves more than the count.

## Falsification Checks & Alternative Explanations

Both versions of ClimateRiskPerceptions.csv have 499 nonmissing composite entries. Their means differ from one another and from the notebook calculation, so I used the questionnaire and code for the primary comparison. The direction scores reproduce including their spread. The difference enters through the weather importance measure. Each of the additional distribution discrepancies is recorded in the proof and asserted in the script alongside the count check. The alternate count does not imply any household was removed from the original survey.

## Limitations & Scope of Verdict

I checked data preparation and descriptive statistics. The income regressions and ranking models are outside the signed comparisons. A positive mean score does not establish which occupations households see as risky, and the release does not identify which score version entered each fitted model.

The composite is a predictor in the livelihood analysis. Its published distribution differs from the reconstruction. The effect on the fitted associations cannot be determined from the summaries.
