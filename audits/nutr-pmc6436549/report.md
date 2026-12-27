# Audit Report: MIND Diet Associated with Reduced Incidence and Delayed Progression of ParkinsonismA in Old Age.

- Work ID: `nutr-pmc6436549`
- Track: `nutrition-epi`
- DOI: `10.1007/s12603-018-1094-5`
- PMCID: `PMC6436549`
- Journal: The journal of nutrition, health & aging

## Target Work & Canonical Source Anchors

- `pmc_pmc6436549` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6436549&retmode=xml` (SHA-256: `efa29383b3c1b1f049f0957dd3f277df14d6b03f77058a62e7a03b86ef8792f7`)

The target is an observational cohort analysis in the Rush Memory and Aging Project. The Methods describe 706 participants without dementia or Parkinson's disease at baseline, followed from 2004 to 2017. Incident parkinsonism was analysed with Cox proportional hazards models (Table 2), and the progression of the global parkinsonian score with linear mixed models (Table 3). The analysed source is the JATS XML record listed above. The supplement was not retrieved. No trial registration applies to this design.

## Audited Claims & Verbatim Quotes

The audited claims are the hazard ratios for the MIND, Mediterranean and DASH scores in Table 2 (basic model and the model with BMI and depressive symptoms), the statement that 302 of 706 participants (43%) developed parkinsonism, the baseline characteristics in Table 1, and the progression coefficients in Table 3. The verbatim source passages for each sealed check are stored in `proof.json` under each check's `source_locator`. The Methods sentence used as the falsification anchor states that Cox proportional hazards models were used to investigate the association of each dietary pattern with incident parkinsonism.

## Deterministic Forensic Verification

Five checks were sealed, and all five reproduced. Four are log-scale CI midpoint checks on printed hazard ratios (chk-1, chk-2, chk-3, chk-5). One is a percentage recomputed from printed counts (chk-4). All inputs are printed values. The derived values are the geometric midpoints of each printed CI and the quotient 302 / 706.

- MIND, basic model: printed HR 0.87, CI 0.81 to 0.93. Derived midpoint 0.8679, which rounds to 0.87 (chk-1).
- MIND, with BMI and depressive symptoms: printed HR 0.89, CI 0.83 to 0.96. Derived midpoint 0.8926, which rounds to 0.89 (chk-2).
- DASH, basic model: printed HR 0.92, CI 0.85 to 1.01. Derived midpoint 0.9266, which rounds to 0.93 from the printed bounds. Allowing half a unit of rounding on each printed bound gives a midpoint range of 0.9215 to 0.9316, which contains the printed 0.92. The kernel passed this row (chk-3).
- DASH, with BMI and depressive symptoms: printed HR 0.95, CI 0.87 to 1.04. Derived midpoint 0.9512, which rounds to 0.95 (chk-5).
- Percentage: 302 of 706 is 42.78%, which rounds to the printed 43% (chk-4).

Rows run and sealed: Table 2 has six hazard ratio cells. Four were sealed (chk-1, chk-2, chk-3, chk-5). The Mediterranean basic cell (0.97, CI 0.95 to 0.99; width 0.04) and the Mediterranean cell with BMI (0.98, CI 0.96 to 1.01; width 0.05) were run by hand only. Their CIs are narrow, so the midpoint check is containment-only without a printed p, and they are not counted. The Mediterranean basic cell gives a derived midpoint of 0.9698, which rounds to 0.97. The Mediterranean cell with BMI gives 0.9847, which rounds to 0.98.

Text estimates with no table row were recomputed by hand and not sealed. The education-adjusted HR of 0.90 (CI 0.84 to 0.97) gives a midpoint of 0.9027. The cognition-adjusted HR of 0.93 (CI 0.86 to 1.00) gives 0.9274. Both agree with the printed values.

Table 1 was not sealed. The tertile sample sizes are not printed, so the percentages (male 30, 24, 21; never-smoker 58, 60, 55) cannot be tested against counts. The unweighted mean of the three tertile ages (80.8, 80.8, 79.4) is 80.33, which agrees with the text value of 80.3. A weighted-mean check was not possible without tertile sizes, so the result is inconclusive. The tertile medians of the MIND score (8.0 and 10.0) match the text's "median scores of 8 and 10". The text's "means" of 8.0 for MIND is a different statistic and was not compared.

Table 3 was not sealed. It prints beta, SE and p, but no CI or t statistic, so no substantive check applies. By hand, the printed p values were compared with the normal-approximation p ranges across the rounding bounds of beta and SE. All six printed p values lie inside their rounding ranges, but the basic-model MIND row (beta -0.007, SE 0.0037, printed p 0.04) sits at the edge: the point estimate gives p 0.059, and the printed value is reached only at the end of the rounding range (0.040 to 0.083). Its printed p is therefore near the threshold and is not counted as a check.

Count sums: 1002 participants minus 286 with baseline parkinsonism and 10 with Parkinson's disease gives 706, which matches the analytic sample. This conservation holds. The Table 3 sample sizes (689 and 670) differ from 706, and the paper gives no missing-data statement for them. That gap was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The log-midpoint check tests whether each printed ratio sits at the geometric centre of its printed CI, as a symmetric Cox Wald interval would. For every sealed ratio the printed value is within half a unit of the derived midpoint, once the printed bounds are allowed their own half-unit rounding. The DASH basic-model row is the one nearest its boundary. Under the printed bounds alone the midpoint is 0.93. The printed 0.92 is reproduced when the bounds sit at the low end of their rounding intervals, for example 0.85 and 1.005, which give a midpoint of 0.9243. This row is inside the rounding tolerance and was not treated as a finding.

For the percentage, the printed 43% is reproduced by any count of 302 out of 706 (42.78%). No other count in the text was used.

## Falsification Checks & Alternative Explanations

- Model assumption: the log-midpoint test assumes a symmetric Wald-type CI on the log scale. The Methods state Cox proportional hazards models, which is the setting where that symmetry is expected.
- Rounding: every sealed ratio was tested with its printed bounds allowed half a unit of rounding. Each passed.
- Covariate sets: Table 2 lists the basic covariates (age, sex, smoking, total energy intake) and the BMI and depressive symptom adjustment. The sealed rows use the printed covariate sets only.
- Missing data: the Table 3 sample sizes (689 and 670) differ from 706 without a stated reason. This could arise from missing follow-up, but the paper does not say so. It is therefore not tested as a finding.
- Multiplicity: the paper states no correction for multiple comparisons. No adjusted-p check was run.
- Text claims with no printed statistic, not sealed: the second and highest tertiles are said to have 30% (p = 0.008) and 42% (p = 0.0003) lower risk. No table prints a tertile hazard ratio or a CI, so these cannot be tested.
- The text gives standardized coefficients of -2.16 (MIND) and -1.42 (Mediterranean) and a difference with p = 0.05. Table 3 prints unstandardized beta values (-0.007 and -0.003). The standardized values are not printed, so they cannot be tested.
- Significance wording: the text says the cognition-adjusted MIND association "remained statistically significant" (HR 0.93, CI 0.86 to 1.00). No p value is printed. The printed CI centre gives a two-sided normal-approximation p of about 0.06. Rounding of the printed bounds allows a value of about 0.035 to 0.06. Whether the association is significant depends on decimals the paper does not print, so this is not sealed.
- Caption conflict: the captions of Tables 2 and 3 read "Characteristics according to tea consumption habits (n = 4579 subjects)". The analytic sample is 706 and the caption does not describe the tables. This is a labelling discrepancy, not a numeric check, and is listed here rather than sealed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It covers five deterministic checks: four hazard ratio midpoints and one percentage from counts. It does not verify the cohort data, the model specification, the covariate coding, or the standardized coefficients. The supplement was not retrieved. Table 1 and Table 3 were not sealed for the reasons stated above. Text-only estimates were checked by hand and are not part of the sealed count. The verdict concerns internal arithmetic consistency of the printed values, not the validity of the association.
