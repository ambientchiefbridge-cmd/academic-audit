# Audit Report: Pembrolizumab and chemotherapy in high-risk, early-stage, ER + /HER2 - breast cancer: a randomized phase 3 trial.

- Work ID: `clin-pmc11835712`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03415-7`
- PMCID: `PMC11835712`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11835712` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11835712&retmode=xml` (SHA-256: `3c85212fa93ccc5ab6323b00caa2b0e0af63483a185fdb273271cf9104615bbc`)
- `ctgov_nct03725059` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03725059` (SHA-256: `3e2d2adcba8661b9ed30ed71c527c1bae0162809cbe821088e25ed91ce651f41`)

The target is KEYNOTE-756, a double-blind, randomized phase 3 trial of neoadjuvant pembrolizumab plus paclitaxel and anthracycline chemotherapy versus placebo with the same chemotherapy, in patients with previously untreated, high-risk, early-stage ER-positive/HER2-negative breast cancer. The analysed intention-to-treat population is 635 patients on pembrolizumab and 643 on placebo. The pathological complete response (pCR, ypT0/Tis ypN0) analysis reported here is the prespecified first interim analysis. Precheck found 4 tables and 5 figures. The tables hold printed counts and percentages, so the paper was audited rather than released. The registry record was read from the cached ClinicalTrials.gov JSON only.

## Audited Claims & Verbatim Quotes

The abstract states that pCR was "24.3% (95% confidence interval (CI), 21.0-27.8%)" with the pembrolizumab arm and "15.6% (95% CI, 12.8-18.6%)" with the placebo arm, an estimated difference of 8.5 percentage points (95% CI 4.2-12.8). The abstract also gives treatment-related grade 3 or higher AEs of 52.5% and 46.4%. The Results text gives the ER-positivity subgroups as "55.9% (19 of 34 patients)" versus "30.2% (13 of 43 patients)" for ER below 10%, and "22.5% (135 of 601 patients)" versus "14.5% (87 of 600 patients)" for ER at or above 10%. Table 1 reports the arm sizes as "(n = 635)" and "(n = 643)" and Table 3 reports "(n = 634)" and "(n = 642)" as safety denominators.

## Deterministic Forensic Verification

Rows run: all printed count rows of Table 1 (28 count rows, each with two arms, including the age, PD-L1 and tumor grade blocks), all six pCR cells of Table 2, all 25 AE rows and totals of Table 3 across four columns (any grade and grade 3 or higher for each arm), the four ER-subgroup cells in the Results text, and the abstract pCR figures against Table 2 as a matched comparison. Rows sealed: 15 checks in total (11 Table 1 checks, the Table 2 check, the Table 3 check, the ER text check, and one matched abstract-to-table check). These 15 checks contain 151 printed percentages and 637 input bindings. Every sealed check is REPRODUCED_CLEAN. No sealed check failed. Every printed count-sum in the 10 partition blocks (the nine Table 1 partitions and the tumor grade block) equals the printed arm size (635 and 643). Every sealed printed percentage reproduces when the exact quotient is rounded half-up to one decimal. The 90 printed percentages in Table 3 were all reproduced, as were the 4 Results-text percentages and the 6 Table 2 percentages.

Rows that were checked but not sealed, with reasons:
- Stratified overall pCR difference (8.5 points, CI 4.2-12.8, P = 0.00005). The Methods state a stratified Miettinen-Nurminen estimate. The stratum counts are not printed. The crude difference from the printed counts is 8.70 points, and the printed 8.5 is 0.2 points lower. No kernel mode can test this, so it is unsealed.
- ER below 10% difference (25.6 points, printed CI 3.3-45.8). The point estimate reproduces from the printed counts (crude 25.65). Using an unstratified Miettinen-Nurminen interval, which the Extended Data Fig. 1 caption states for this analysis, I computed 3.6 to 45.6. The printed lower bound of 3.3 is about 0.3 points below this and the upper bound of 45.8 is about 0.25 points above it, both far outside the 0.05-point half-unit rounding bound. The same method reproduces the ER at or above 10% interval (printed 3.6-12.3, computed 3.59-12.35). No kernel mode tests a difference interval, so this is unsealed.
- Exploratory ER below 10% with PD-L1 CPS at or above 1 (24.2 points, printed CI 1.0-45.1). The counts 19 of 33 and 13 of 39 are derived from the Extended Data Fig. 1 footnote and Table 1. The point estimate reproduces (24.24). The unstratified Miettinen-Nurminen interval from these derived counts is 1.4 to 44.8. This is unsealed for the same reason, and the derived counts are not printed.
- PD-L1 CPS subgroup differences (4.5, 9.8, 13.2 and 17.4 points). These are stratified. The subgroup sizes 307, 971, 512 and 254 reproduce from Table 1.
- Residual cancer burden percentages in the text and Fig. 3. The percentages reproduce with denominators 635 and 643 and printed missing counts of 24 and 14, using derived counts of 222, 259 and 130 in the pembrolizumab arm and 152, 291 and 186 in the placebo arm. The placebo-arm percentages fail with denominator 629, so 643 is the consistent denominator. The counts are not printed, so this is unsealed.
- Single-proportion pCR intervals in Table 2. All six printed intervals match exact Clopper-Pearson limits to one decimal place (for example 21.0-27.8 against computed 20.97-27.78). Wilson limits do not match (21.1-27.7). No kernel mode checks a single-rate interval, so these are unsealed.
- Serious treatment-related AEs (18.5% and 10.3%) and the grade-3 composition behind them. The counts are not printed. Discontinuations of 121 (19.1%) and 65 (10.1%) reproduce with the safety denominators 634 and 642.
- Registry record. The cached ClinicalTrials.gov record lists the same two primary outcomes as the paper. Its enrollment is an estimate of 1,240, against 1,278 randomized in the paper. No dated pre-completion snapshot was available, so registry_diff was not run.

Two observations pass arithmetic checks and are not findings. In Table 1, the pembrolizumab arm reports 570 (89.8%) for ECOG 0 and 570 (89.8%) for nodal positivity, and 65 (10.2%) in both of the matching lower rows. The two blocks are separate partitions that each sum to 635 and reproduce, so the identical values are noted without a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed check failed, so no counterfactual value is required. For the one unsealed estimator with a material gap, the mechanism is the stratification. The crude difference from the printed counts is exactly 8.70 points. The two printed percentages, each carrying 0.05 points of rounding, bound the crude difference to 8.6 to 8.8 points, and the printed 8.5 lies outside that range. The gap is therefore attributed to the stratified weights and not to a rounding slip, and stratum counts would be needed to test it. The ER-subgroup interval gaps are about 0.3 and 0.25 points at the lower and upper bounds for an unstratified interval, which exceed the 0.05-point rounding bound of the printed endpoints. Printed values, derived values and figure-read values are separated here. Printed: all counts, percentages, subgroup intervals and P values. Derived: the subgroup counts 19/33 and 13/39, the RCB counts and the crude differences. Read from a figure image: none. The figure-only disposition counts (1,275, 1,210, 1,245 and 1,002) were not read.

## Falsification Checks & Alternative Explanations

Benign explanations for the unsealed gaps are stated, not ruled out. For the overall difference, a stratified estimator with the randomization strata described in the Methods would produce a different point estimate from the crude one, and this is the most likely explanation. For the ER-subgroup intervals, a different Miettinen-Nurminen implementation or a small-sample adjustment would produce slightly wider limits. Neither can be distinguished from the printed data, so neither is treated as a finding.

Falsification tests run on sealed checks: the Table 2 nesting (135 ypT0 ypN0 patients, at most 154 ypT0/Tis ypN0, and 187 ypT0/Tis, consistent with the footnote definitions) holds. The Table 3 safety denominators (634 and 642) differ from the randomized arm sizes (635 and 643) by one patient per arm, and the Table 3 footnote defines that population. The subgroup counts ER below 10% with CPS below 1 (1 and 4 patients with no pCR, Extended Data Fig. 1) add to the ER below 10% totals of 34 and 43 once the CPS at or above 1 counts of 33 and 39 are added. The exploratory difference of 24.2 points reproduces from these derived counts, which supports the derivation.

Items checked by hand and confirmed against the printed values include the Results text figures for safety (624 of 634 and 633 of 642 treatment-related AEs, 98.4% and 98.6%), immune-mediated AEs (208 of 634, 32.8%, and 45 of 642, 7.0%), hypothyroidism (17.5% and 1.7%), and the death attributed to treatment (1 patient, 0.2%).

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Results text figures and the abstract comparison in the cached JATS full text, together with the cached ClinicalTrials.gov JSON for the outcome list. It does not cover the figures as images, Extended Data Table 1 (its body is absent from the cached XML), the supplementary information, the individual-level trial records, or the EFS analysis, which is not yet mature. The stratified estimates and the single-rate subgroup intervals are outside what the kernel can test, so they are listed as unsealed and are not counted toward the verdict. The verdict is REPRODUCED_CLEAN: the sealed checks reproduce the printed numbers they cover, and the unsealed items carry no verdict. No claim is made about the trial's conclusions.
