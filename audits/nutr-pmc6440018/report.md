# Audit Report: Complex inter-relationship of body mass index, gender and serum creatinine on survival: exploring the obesity paradox in melanoma patients treated with checkpoint inhibition.

- Work ID: `nutr-pmc6440018`
- Track: `nutrition-epi`
- DOI: `10.1186/s40425-019-0512-5`
- PMCID: `PMC6440018`
- Journal: Journal for immunotherapy of cancer

Correction (2026-12-23): this audit was first published as reproducing cleanly; it now records three confirmed discrepancies. The first version noticed all three, but set aside two Table 1 percentages as typing slips and left open a Table 2 hazard ratio that lies outside its own confidence interval. All three fail a direct recomputation and are now sealed. The five checks sealed earlier are unchanged.

## Target Work & Canonical Source Anchors

The target is a retrospective cohort of 139 melanoma patients treated with anti-PD-1 based checkpoint inhibition, analysed with random survival forests and multivariable Cox proportional-hazards models for overall survival (OS) and progression-free survival (PFS), with a durable clinical benefit (DCB) outcome analysed by logistic regression. The printed analysis populations are Outcome (N = 136) for OS and PFS in Table 2 and Durable Clinical Benefit (N = 132) for DCB. The audited source is the PMC JATS XML record for this article, anchored as follows.

- `pmc_pmc6440018` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6440018&retmode=xml` (SHA-256: `e8fc338a90e5528d11eb7e45b66e5e3e90e7582e55e3485ec0faf25d61eeaace`)

Table 1 (baseline characteristics by BMI class, N = 38, 86 and 15), Table 2 (hazard ratios and odds ratios with interaction models), and Table 3 (effect estimates by anti-PD-1 monotherapy and ipilimumab plus nivolumab) are the printed tables used. Figures were not read quantitatively.

## Audited Claims & Verbatim Quotes

The audited claims are the printed denominators of the Table 1 KPS and eGFR splits, the Table 3 treatment-type splits for OS, PFS and DCB, and the unadjusted hazard ratios for overweight/Class-I obesity versus normal weight in Table 2 for OS and PFS. Each sealed check carries its own verbatim source locator produced by `desk.py quote`. The Table 3 locator used for the OS split contains the printed stratum "Ipilimumab plus Nivolumab ( N = 59)"; the Table 1 locator contains "N = 85/86" next to the KPS row; the Table 2 locators contain the unadjusted overweight rows "0.41 (0.24-0.72) 0.002" and "0.5 (0.31-0.81) 0.005". The three rows with confirmed discrepancies read "0.045 (0.08-0.262) 0.001" in Table 2, and "Statins 11 (2.9) 20 (23.3) 4 (26.7)" and "ACE or ARB inhibitors 7 (18.4) 28 (32.6) 4 (2.7)" in Table 1. The statement that no imputation was used (complete case analysis) is quoted from the analysis description and is cited as the methods quote in the reproducing checks.

## Deterministic Forensic Verification

Eight checks are sealed: five reproduce and three are confirmed discrepancies. Every ratio row in Tables 2 and 3 was also run through the interval check in a scratch computation, and every Table 1 count with a percentage was recomputed against its column total.

Confirmed discrepancies:

1. Table 2, overall survival, interaction model 2, patients with serum creatinine at or above 0.9 mg/dL. The hazard ratio is printed as 0.045 with a 95% interval of 0.08 to 0.262. The estimate is below the lower limit. The log-scale midpoint of the printed limits is 0.145.
2. Table 1, statins, BMI below 25: 11 of 38 is printed as 2.9 percent. The count gives 28.9 percent.
3. Table 1, ACE or ARB inhibitors, Class II/III obesity: 4 of 15 is printed as 2.7 percent. The count gives 26.7 percent.

Printed values, derived values and figure-read values are kept apart. All counts and hazard-ratio values are printed. The log-scale midpoints, Wald p values and rounding envelopes are derived by the audit code. No value was read off a figure image.

Reproducing checks: the Table 3 OS split 77 + 59 = 136 matches the Table 2 OS N; the Table 3 DCB split 75 + 57 = 132 matches the Table 2 DCB N; the Table 1 KPS middle column 2 + 83 = 85 with one declared exclusion matches N = 86. The unadjusted overweight OS hazard ratio 0.41 (0.24 to 0.72) has a derived log-scale midpoint of 0.4157 and a Wald p of 0.00147, within the rounding envelope of the printed 0.002. The unadjusted overweight PFS hazard ratio 0.5 (0.31 to 0.81) has a derived midpoint of 0.5011 and a Wald p of 0.00467, within the rounding envelope of the printed 0.005.

Sibling splits were run as required. Table 1 eGFR columns reconcile (36 + 2 = 38; 77 + 9 = 86; 13 + 2 = 15), as do KPS columns 1 and 3. No sibling split failed.

The overall survival interaction for sex has a printed p of 0.044 and a derived Wald p of 0.0399, with a rounding range of 0.0298 to 0.0526, so it reproduces. The adjusted overweight row for progression (printed 0.038, derived 0.0398) also reproduces.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the sealed checks is simple: for a count split, the printed stratum counts must sum to the printed analysis N, and any declared exclusion accounts for the remainder. For a hazard ratio, the printed point estimate should sit at the geometric midpoint of its confidence interval, and the Wald p recomputed from the interval should agree with the printed p within rounding.

Rounding sensitivity was computed rather than asserted. For the OS overweight row, varying the printed HR over 0.405 to 0.415 and the CI ends over their two-decimal rounding intervals gives a midpoint envelope of 0.4099 to 0.4215 and a p envelope of 0.00094 to 0.00221. For the PFS overweight row, the midpoint envelope is 0.4955 to 0.5067 and the p envelope is 0.00331 to 0.00644. Both printed p values fall inside these envelopes.

For the creatinine row, a lower limit of 0.008 in place of 0.08 would make the row consistent: the midpoint of 0.008 and 0.262 is 0.0458, and the Wald p would be between 0.0004 and 0.0007, in line with the printed 0.001. This points to a dropped zero, but the paper does not say so, and the audit does not treat it as established. Under either lower limit the whole interval stays below 1. The two percentages would reproduce if a digit were restored (28.9 and 26.7).

## Falsification Checks & Alternative Explanations

Hazard ratio outside its interval. Rounding cannot explain it: the printed lower limit covers 0.075 to 0.085, and 0.045 is below that range. The paper describes no interval method that could exclude its own estimate. The matching row for progression-free survival, 0.12 (0.03 to 0.45), is consistent. The hazard ratio of 0.045 is also close to what the same model's other rows imply, since 0.43 multiplied by the interaction term 0.11 is 0.047. That supports the estimate and points to the interval.

Percentages. A different denominator was considered. The table header gives 38 and 15 patients, and other rows note a reduced n where values are missing (for example "N = 85/86" for performance status). The statins and ACE or ARB rows carry no such note. The three underweight patients mentioned in the footnote are already part of the 38. The remaining percentages in both rows reproduce.

Unresolved row. The adjusted progression row for Class II/III obesity is printed as 1 (0.34 to 2.94) with p = 0.991. If the estimate were 1.00 to two decimals, p would be at least 0.993. Because the estimate is printed only as "1", its precision is unknown, and an estimate of 0.99 or 1.01 would be compatible with the printed p. This row is described here and is not sealed.

P values derived from an interval can differ slightly from printed Cox p values when a score or likelihood-ratio test was used, so small differences of that kind are not evidence of an error. The analysis description states complete case analysis for the multivariable models; the two sealed overweight rows are unadjusted and do not depend on that choice.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the abstract. The supplementary tables and figures were not used, and no patient-level data were available, so no model was refitted. The audit can show that the creatinine row is inconsistent as printed. It cannot show which of the three numbers is wrong.

The discrepancies do not change the paper's main reported results. The abstract's adjusted hazard ratios, 0.26 (0.1 to 0.71) for mortality and 0.43 (0.19 to 0.95) for progression, are consistent with their printed p values. The two percentages are descriptive. The audit does not assess causal interpretation, the choice of model or the obesity-paradox framing.
