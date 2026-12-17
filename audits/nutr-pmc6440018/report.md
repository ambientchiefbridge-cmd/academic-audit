# Audit Report: Complex inter-relationship of body mass index, gender and serum creatinine on survival: exploring the obesity paradox in melanoma patients treated with checkpoint inhibition.

- Work ID: `nutr-pmc6440018`
- Track: `nutrition-epi`
- DOI: `10.1186/s40425-019-0512-5`
- PMCID: `PMC6440018`
- Journal: Journal for immunotherapy of cancer


## Target Work & Canonical Source Anchors

The target is a retrospective cohort of 139 melanoma patients treated with anti-PD-1 based checkpoint inhibition, analysed with random survival forests and multivariable Cox proportional-hazards models for overall survival (OS) and progression-free survival (PFS), with a durable clinical benefit (DCB) outcome analysed by logistic regression. The printed analysis populations are Outcome (N = 136) for OS and PFS in Table 2 and Durable Clinical Benefit (N = 132) for DCB. The audited source is the PMC JATS XML record for this article, anchored as follows.

- `pmc_pmc6440018` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6440018&retmode=xml` (SHA-256: `e8fc338a90e5528d11eb7e45b66e5e3e90e7582e55e3485ec0faf25d61eeaace`)

Table 1 (baseline characteristics by BMI class, N = 38, 86 and 15), Table 2 (hazard ratios and odds ratios with interaction models), and Table 3 (effect estimates by anti-PD-1 monotherapy and ipilimumab plus nivolumab) are the printed tables used. Figures were not read quantitatively.

## Audited Claims & Verbatim Quotes

The audited claims are the printed denominators of the Table 1 KPS and eGFR splits, the Table 3 treatment-type splits for OS, PFS and DCB, and the unadjusted hazard ratios for overweight/Class-I obesity versus normal weight in Table 2 for OS and PFS. Each sealed check carries its own verbatim source locator produced by `desk.py quote`. The Table 3 locator used for the OS split contains the printed stratum "Ipilimumab plus Nivolumab ( N = 59)"; the Table 1 locator contains "N = 85/86" next to the KPS row; the Table 2 locators contain the unadjusted overweight rows "0.41 (0.24-0.72) 0.002" and "0.5 (0.31-0.81) 0.005". The statement that no imputation was used (complete case analysis) is quoted from the analysis description and is cited as the methods quote in each check.

## Deterministic Forensic Verification

Rows run: 18 Table 2 hazard-ratio rows (OS and PFS, unadjusted, adjusted and interaction models) were recomputed in scratch with a Wald approximation on the log scale; 6 Table 1 count-sum columns (KPS and eGFR, three columns each) and 2 Table 3 count-sum splits (OS and DCB) were reconciled. Rows sealed: 5. Of the sealed rows, 3 are count-sum checks (supplement_conservation, denominator mode) and 2 are log-ratio CI midpoint checks (table_ratio_and_subgroup, log_ratio_ci_midpoint, with reported p).

Printed values, derived values and figure-read values are kept apart. All counts and hazard-ratio values are printed. The log-scale midpoints, Wald p values and rounding envelopes are derived by the audit code. No value was read off a figure image.

Sealed results: the Table 3 OS split 77 + 59 = 136 matches the Table 2 OS N; the Table 3 DCB split 75 + 57 = 132 matches the Table 2 DCB N; the Table 1 KPS middle column 2 + 83 = 85 with one declared exclusion matches N = 86. The unadjusted overweight OS hazard ratio 0.41 (0.24 to 0.72) has a derived log-scale midpoint of 0.4157 and a Wald p of 0.00147, within the rounding envelope of the printed 0.002. The unadjusted overweight PFS hazard ratio 0.5 (0.31 to 0.81) has a derived midpoint of 0.5011 and a Wald p of 0.00467, within the rounding envelope of the printed 0.005.

Sibling splits were run as required. Table 1 eGFR columns reconcile (36 + 2 = 38; 77 + 9 = 86; 13 + 2 = 15), as do KPS columns 1 and 3. No sibling split failed.

Near-threshold rows, listed for transparency: the OS interaction for sex (printed p 0.044; derived Wald p 0.0399, rounding envelope 0.0298 to 0.0526) sits close to 0.05 and is not treated as a decision change; the adjusted overweight PFS row (printed 0.038; derived 0.0398) is likewise close to 0.05 but both sides agree on significance. The adjusted PFS class II/III row (HR 1, CI 0.34 to 2.94, printed p 0.991; derived p 1.000) does not reproduce within rounding but does not change any significance decision and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the sealed checks is simple: for a count split, the printed stratum counts must sum to the printed analysis N, and any declared exclusion accounts for the remainder. For a hazard ratio, the printed point estimate should sit at the geometric midpoint of its confidence interval, and the Wald p recomputed from the interval should agree with the printed p within rounding.

Rounding sensitivity was computed rather than asserted. For the OS overweight row, varying the printed HR over 0.405 to 0.415 and the CI ends over their two-decimal rounding intervals gives a midpoint envelope of 0.4099 to 0.4215 and a p envelope of 0.00094 to 0.00221. For the PFS overweight row, the midpoint envelope is 0.4955 to 0.5067 and the p envelope is 0.00331 to 0.00644. Both printed p values fall inside these envelopes.

Both printed p values sit inside their envelopes, so no single-cell change is needed to reproduce either row, and none is asserted.

## Falsification Checks & Alternative Explanations

Alternative explanations were considered. Wald p values from an interval can differ from printed Cox p values when the printed test is a score or likelihood-ratio test, so small p differences are not treated as findings. The analysis description states complete case analysis for the multivariable models; the two sealed hazard-ratio rows are unadjusted and do not depend on that choice.

Discrepancies seen but not counted: (1) Table 1, statins row, column 1: "11 (2.9)" for N = 38, where 11/38 = 28.9 percent; a single-cell typo contradicted by its own count and column N. (2) Table 1, ACE or ARB row, column 3: "4 (2.7)" for N = 15, where 4/15 = 26.7 percent; same class of single-cell typo. (3) Table 2, OS interaction model 2, HR in patients with serum creatinine at or above 0.9 mg/dL: printed "0.045 (0.08-0.262)", so the printed point estimate lies outside its own interval, whose geometric midpoint is 0.1448. This is not counted under the single-cell typo rule because the audit cannot tell whether the point estimate or an interval end is the transcription problem; it is listed as unresolved in the limitations. (4) Table 2, PFS class II/III row, printed p 0.991 against derived p 1.000 for HR 1; decision unchanged, not counted.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and the abstract. The supplementary tables and figures (including Table S1 and the sensitivity analyses in the additional files) were not used, and no patient-level data were available, so no model was refitted. The Table 2 interaction-model row flagged in item (3) above is unresolved: if it is a containment failure rather than a transcription slip, the verdict would need to be revisited under the uniform finding threshold, and the orchestrator should decide that. The verdict is REPRODUCED_CLEAN for the five sealed checks only. It does not assess causal interpretation, the choice of model, or the obesity-paradox framing, which are outside a deterministic recomputation.
