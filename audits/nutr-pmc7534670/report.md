# Audit Report: Serum acylcarnitines and amino acids and risk of type 2 diabetes in a multiethnic Asian population.

- Work ID: `nutr-pmc7534670`
- Track: `nutrition-epi`
- DOI: `10.1136/bmjdrc-2020-001315`
- PMCID: `PMC7534670`
- Journal: BMJ open diabetes research & care

## Target Work & Canonical Source Anchors

- `pmc_pmc7534670` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7534670&retmode=xml` (SHA-256: `8d4993d886866d0605f89cf71e8c8c78293603ba0880a0bb94c88b8cf85e9714`)

The paper reports a Singapore Prospective Study Program cohort of 3,313 participants who were diabetes-free at baseline. It records 314 incident diabetes cases over a mean follow-up of 8.4 years. Associations are modelled with Cox proportional hazards regression, adjusted for age, sex, ethnicity, height and parental history of diabetes. The audited source is the PMC JATS XML, and the four printed tables and the abstract were read in full. The one figure was not used for recomputation. Table 4 (AUC, AIC and NRI) depends on individual-level event data that the paper does not provide, so it was not recomputed.

## Audited Claims & Verbatim Quotes

The audit covers the Table 1 baseline descriptives, the Table 2 hazard ratios with CIs and p values, the Table 3 Model 1 column, and the two abstract values that repeat Table 2. The Table 1 overall column is stated as N=3313 with case and non-case groups of 314 and 2,999.

The overall parental history row reads: "930 (27.0) 106 (33.8) 824 (27.5)". The overall age row reads: "Age (years), mean (SD) 48.0 (11.9) 53.5 (11.2) 47.0 (11.6)". The overall systolic blood pressure row reads: "Systolic blood pressure (mm Hg), mean (SD) 130.5 (19.8) 141.9 (21.0) 128.9 (19.2)". Table 2 prints the C4 hazard ratio as "1.146 (1.037 to 1.265)" with p 0.007, and the glycine hazard ratio as "0.710 (0.621 to 0.810)" with p below 0.001. The abstract gives the branched-chain amino acid hazard ratio as "HR: 1.477 per SD; 95% CI 1.325 to 1.647", which matches Table 2.

## Deterministic Forensic Verification

Seven checks were sealed. Three are confirmed arithmetic defects in Table 1 and four are clean CI and p checks on Table 2.

Check t1-parental-history-overall-pct uses the contingency kernel. The printed overall percentage is 27.0. The row count of 930 over the printed denominator of 3313 gives 28.07 percent, so the percentage does not reproduce. The case and non-case percentages (33.8 from 106/314 and 27.5 from 824/2999) do reproduce, and the row totals sum to 930 and 2,383 to 3,313.

Check t1-age-overall-mean uses the subgroup weighted-mean kernel. The case and non-case means, weighted by 314 and 2,999, give 47.62. The printed overall mean is 48.0. The printed value's rounding interval (47.95 to 48.05) lies 0.28 years above the largest value the rounded inputs permit.

Check t1-sbp-overall-mean uses the same kernel. The weighted systolic blood pressure mean is 130.13 against a printed 130.5. The printed value's rounding interval (130.45 to 130.55) lies 0.27 mm Hg above the largest permitted value of 130.18.

Checks t2-c4-hr-ci-p, t2-glycine-hr-ci-p, t2-bcaa-hr-ci-p and t2-alagly-hr-ci-p use the log-ratio CI midpoint kernel with the printed p values. All four return REPRODUCED_CLEAN. The implied log-scale Wald p for C4 is 0.0072 against a printed 0.007, and each of the other three is below 0.001.

Sibling variables were run under the same rules. For the 17 continuous rows of Table 1, the subgroup kernel flagged six overall means at a gap larger than twice the half-unit rounding tolerance. Two of these exceed the 0.2 tolerance and are counted (age and systolic blood pressure). Four are recorded here and not counted: waist circumference (82.56 weighted against a printed 82.7, a miss of 0.04 cm beyond the bound), total fat (30.91 against 30.8, 0.01 beyond), fasting insulin (7.38 against 7.42, 0.03 beyond) and serum creatinine (9.34 against 9.35, under 0.01 beyond). The pooled SD check passed for all 17 rows. For the 18 categorical percentages in Table 1, 17 reproduce, and the overall parental history percentage is the only failure.

For Table 2, all 58 rows were run through the log-ratio kernel with the printed p values, and none was flagged. The printed p values were also compared with the Wald p range implied by the rounding of each hazard ratio and CI bound, and 57 of 58 fall within that range. The exception is histidine, with a printed p of 0.142 and an implied range of 0.257 to 0.269. Both values are above 0.05, so the significance decision does not change. It is recorded here and not counted. The Model 1 column of Table 3 matches Table 2 for all 16 metabolites.

Counting: 58 Table 2 rows were run and 4 were sealed as clean checks. Three Table 1 checks were sealed as confirmed findings. The Table 1 sibling sweep covered 17 continuous rows and 18 percentages.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a weighted average. Each Table 1 overall mean should equal the group means weighted by group size, and each overall percentage should equal the count divided by 3,313. The diagram shows the two inputs for the age and parental-history checks.

Printed inputs are the group means, standard deviations, counts and percentages. Derived values are the weighted means (47.62 and 130.13), the percentage (28.07 percent) and the rounding intervals. No value was read from a figure image. Rounding bounds were derived from the printed decimal places: half a unit on each input for the means, and half a unit of the printed percentage for the percentage.

Sensitivity to alternatives was tested. For the parental history percentage, a printed 27.0 needs a denominator between 3,439 and 3,450. The paper has 3,313, so no denominator in range reproduces the printed value. A printed 27.0 percent of 3,313 corresponds to a count of 893 to 896, which conflicts with 930 and with the case and non-case percentages. For the two means, the group counts sum to N, and the paper states no missing data. An unweighted average of the two group means gives 50.25 for age and 135.4 for systolic blood pressure, and neither reproduces the printed overall value. The overall age value would be consistent at 47.6 and the overall systolic blood pressure value at 130.1, computed from the printed inputs.

## Falsification Checks & Alternative Explanations

The three confirmed checks were each rerun under the benign alternatives the paper does not rule out: another denominator, a missing-data subset, and an unweighted average. None of these reproduces the printed overall value. The denominator alternative for the percentage is outside the range that the row totals permit. The missing-data alternative cannot be tested because the paper does not state any excluded or missing participants, and the kernel refuses to compare without a disclosed missingness rule.

The four clean Table 2 checks confirm that the printed hazard ratios, CIs and p values agree with each other. They do not test the adjusted models, the proportional hazards assumption or the multiple-testing correction, because those inputs are not in the paper.

Alternative explanations for the Table 1 defects include a typesetting error in one printed cell or a row copied from a different version of the table. The paper gives no evidence that favours either account, and the verdict does not depend on which applies.

## Limitations & Scope of Verdict

This audit recomputes only from the printed values in the JATS XML. Individual participant data, the analysis code and the supplementary material were not available, so the adjusted hazard ratios and the ARIC comparison in Table 4 were not reproduced. The four clean checks cover only the rows named above, not all 58 Table 2 rows. The verdict is confined to arithmetic in Table 1 and to internal consistency between the printed tables and the abstract. It does not address the causal interpretation, the choice of metabolites or the study design.
