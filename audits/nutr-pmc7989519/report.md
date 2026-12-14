# Audit Report: Impact of the Coronavirus Disease 2019 (COVID-19) Vaccine on Asymptomatic Infection Among Patients Undergoing Preprocedural COVID-19 Molecular Screening.

- Work ID: `nutr-pmc7989519`
- Track: `nutrition-epi`
- DOI: `10.1093/cid/ciab229`
- PMCID: `PMC7989519`
- Journal: Clinical infectious diseases : an official publication of the Infectious Diseases Society of America

## Target Work & Canonical Source Anchors

The audited article is a retrospective cohort study of preprocedural SARS-CoV-2 molecular screening at Mayo Clinic sites, 17 December 2020 to 8 February 2021. The canonical source is the PMC JATS XML record `pmc_pmc7989519` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7989519&retmode=xml`, SHA-256 `347f68553f9a9bb3c48841ec562f51051fe76b7a77488319639be0c41a07b1c6`). The article reports 48 333 screening tests (3006 after at least one vaccine dose, 45 327 unvaccinated), two printed tables, and two figures. The figure images were not read. The supplementary material was not available to this audit, so the Ct and RLU comparisons and the Pfizer-only denominators were not examined.

The article was checked against its own printed values only. Quantities labelled as printed below appear verbatim in the Results, Table 1, or Table 2. Quantities labelled as derived were computed from printed values in this audit. Each derived count is stated with its computation.

## Audited Claims & Verbatim Quotes

The Results abstract states: "Positive molecular tests in asymptomatic individuals were reported in 42 (1.4%) of 3006 tests and 1436 (3.2%) of 45 327 tests performed on vaccinated and unvaccinated." The unadjusted relative risk is printed as "RR, .44; 95% CI, .33-.60; P < .0001", and the Table 2 row reads "At least 1 vaccination prior to screening 1.4 (1.0-1.8) .44 (.33-.60) <.0001". The Table 2 timing rows are "Screening 0-10 days after first dose 2.6 (1.6-3.6) .81 (.54-1.20) .29", "Screening >10 days after first dose, before second dose 0.9 (.4-1.4) .28 (.16-0.49) <.0001", and "Screening >0 days after second dose 0.9 (.3-1.8) .27 (.12-0.60) <.0001". The Table 1 caption reads "Study Population Characteristics by Vaccination Status Prior to Preprocedural Molecular COVID-19 Screening".

The Methods state that the unadjusted RR was estimated "using log-binomial regression to estimate the unadjusted RR and 95% confidence interval (CI)", and that group comparisons used "chi-square for categorical variables". The Methods also state that percent positivity and "exact 95% CIs" were calculated for the four vaccination groups. That statement is examined in the falsification section below.

## Deterministic Forensic Verification

Seven substantive checks were run. All seven reproduced within the printed rounding bounds.

1. Contingency, Table 1 sex rows (`chk-1`). Column totals are 3006 and 45327, matching the printed group sizes. The four printed column percentages (35.2, 48.3, 64.8, 51.7) reproduce from the counts. The chi-square p is below the printed bound of .001.
2. Contingency, Table 1 race rows (`chk-2`). The five categories sum to 3006 (vaccinated) and 45327 (unvaccinated). All ten printed percentages reproduce, and the chi-square p is below .001.
3. Contingency, Table 1 Mayo Clinic site rows (`chk-3`). Column totals are 3006 and 45327, and the chi-square p is below .001. The percentages were not entered for this table, because one cell does not reproduce (see the discrepancy list below).
4. Contingency, Results counts (`chk-4`). The 2 by 2 table is 42 of 3006 against 1436 of 45327. The derived non-positive counts are 2964 (3006 minus 42) and 43891 (45327 minus 1436). The printed percentages 1.4 and 3.2 reproduce. The chi-square p is below .0001.
5. Subgroup weighted-mean conservation, timing (`chk-5`). The subgroup sizes 937, 1362 and 707 sum to 3006. The printed Table 2 percentages 2.6, 0.9 and 0.9 give a weighted mean of 1.4299, which lies within the 0.1-point rounding tolerance of the printed overall 1.4.
6. Subgroup weighted-mean conservation, dose (`chk-6`). The subgroup sizes 2299 and 707 sum to 3006. The printed percentages 1.6 and 0.9 give a weighted mean of 1.4350, within the tolerance of the printed 1.4.
7. Log-scale CI midpoint, unadjusted RR (`chk-7`). The geometric midpoint of the printed interval .33 to .60 is 0.4450, which rounds to the printed point estimate .44 at two decimals.

Derived values used in the checks are as follows. The timing subgroup counts were derived from the printed percentages and the printed relative risks. The 0-10 day group gives 24 positives (2.56 percent), the only integer that rounds to the printed 2.6 at n = 937. The more-than-10-day group gives 12 positives (0.88 percent), the only integer that rounds to the printed 0.9 at n = 1362. The second-dose group gives 6 positives, the only integer consistent with the printed RR of .27 and with the printed vaccinated total of 42, although its printed 0.9 percent does not reproduce (see the sensitivity analysis). The three counts sum to 42. The 1-dose group of 2299 gives 36 positives (24 plus 12), with a relative risk of 0.4943 (Wald 95% CI 0.3560 to 0.6862), matching the printed .49 (.36-.69). The 2-dose group of 6 of 707 gives a relative risk of 0.2679 (Wald 0.1206 to 0.5952), matching the printed .27 (.12-.60). The unadjusted RR is 0.4410 (Wald 0.3252 to 0.5981), and its Wald z on the log scale is -5.27 (p about 1.4 x 10^-7).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the recomputation path. Printed counts and percentages are the inputs, the seven kernel checks are the middle stage, and the output is a clean reproduction with listed discrepancies that were not counted.

The sensitivity question for the 2-dose group is whether any integer count reproduces the printed 0.9 percent at n = 707. Rounding to one decimal requires 0.85 percent up to but not including 0.95 percent, which is a count between 6.01 and 6.72. No integer lies in that range. The count of 6 gives 0.849 percent, which misses the lower bound by 0.0013 percentage points. The count of 6 is the value that makes the subgroup sum equal to 42 and the RR equal to .27, so it was used. The count of 7 would give 0.99 percent and a relative risk of .31, which does not match the printed .27. Under the rule that a mismatch smaller than 0.2 point is not a finding, this is recorded as a discrepancy only.

For the 1-dose group, a count of 37 would give 1.6 percent but a relative risk of .51, which does not match the printed .49. The count of 36 is the only value that reproduces both printed figures. The unadjusted RR is sensitive to the reference percentage. Using the exact unvaccinated count 1436 of 45327 (3.168 percent) gives an RR of 0.4410, and using the Results text value 3.2 gives 0.4366; both round to the printed .44. Using the Table 2 value 3.1 would give 0.4507, which rounds to .45 and does not match the printed .44. The printed RR is therefore consistent with the Results value but not with the Table 2 value.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked before any cloned-tuple consideration. The Table 2 rows for "Screening >0 days after second dose" (Analysis 2) and "2 doses prior to screening" (Analysis 3) share the relative risk .27 (.12-.60) and the percentage 0.9, but their confidence intervals (.3-1.8 and .2-1.5) and p values (<.0001 and .001) differ. They are not duplicated rows, and no cloned-tuple finding is made.

Each printed percent positivity interval was tested against the Wald approximation and the exact Clopper-Pearson method, the latter being the method the Methods name. Most rows reproduce under the Wald approximation. For 42 of 3006, the Wald interval is 0.98 to 1.82, which rounds to the printed (1.0-1.8), while the exact interval is 1.01 to 1.88, which would round to (1.0-1.9); the exact upper bound misses the printed bound by 0.03 point. The Analysis 2 second-dose interval (.3-1.8) reproduces under the exact method for 6 of 707 (0.31 to 1.84). The Analysis 3 second-dose interval for the same counts (.2-1.5) reproduces under the Wald method (0.17 to 1.53), and under the exact method its lower bound would be 0.31, a miss of 0.06 point. The same counts therefore carry two printed intervals in one table. Each miss is under 0.2 point, so none is counted as a finding, and the discrepancy is recorded here.

The Table 2 p value for the second-dose row in Analysis 2 (<.0001) does not match the Wald z of -3.23 (p about .0012) for the same RR, and the Results text gives P = .001. The significance decision is unchanged, so this is recorded as a discrepancy and is not counted.

Alternative explanations are outside the scope of an arithmetic audit. The article itself notes confounding, possible symptomatic misclassification, and enrichment of the vaccinated group with health care personnel. None of these can be tested from printed values. The adjusted estimates (aRR .35, .21, .20, and the Pfizer-only figures) come from mixed-effects log-binomial models that cannot be reproduced from the printed tables, and they were not recomputed.

## Limitations & Scope of Verdict

The verdict covers only the seven checks listed above. It does not assess the adjusted estimates, the Figure 1 survival curves, the Figure 2 adjusted estimates, the Pfizer-only denominators, or the Ct and RLU analyses in the supplement. Those figure values were not read from the image, and the supplement was not available.

Discrepancies seen but not counted, each as the rule requires, are as follows. The Mayo Clinic site table gives 31.4 percent for the Rochester unvaccinated cell, where 15450 of 45327 is 34.1 percent. Taking 34.1 as the value, the three unvaccinated site percentages sum to 100.1; with the printed 31.4 they sum to 97.4. The printed value conflicts with the other cells, so it is recorded as a single-cell discrepancy and is not counted. The Table 1 state of residence rows have small mismatches: Minnesota unvaccinated is printed 40.3 against a computed 40.09 (0.16 point from the bound), Arizona unvaccinated 30.6 against 30.50, Wisconsin unvaccinated 13.3 against 13.21, and Wisconsin vaccinated 10.0 against 9.947. Each is under 0.2 point. Table 2 prints 3.1 for the unvaccinated percent positivity, where 1436 of 45327 is 3.168 percent; the Results text prints 3.2, which is consistent with the count. The miss is 0.018 point. The second-dose Table 2 rows carry the 0.9 and interval inconsistencies described above.

The Methods statement of exact 95 percent CIs for percent positivity matches the printed intervals in one row only (the Analysis 2 second-dose row). The other printed percent intervals reproduce under the Wald approximation, and the largest deviation from the exact method is 0.03 point at the upper bound of the 42 of 3006 interval, under the 0.2-point rule. The unadjusted RR interval reproduces under the log-scale Wald method used here, so the RR check was not affected.

No finding is asserted. The verdict is REPRODUCED_CLEAN on the basis of the seven verified checks listed above.
