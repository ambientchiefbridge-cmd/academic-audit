# Audit Report: Machine learning for patient risk stratification for acute respiratory distress syndrome.

- Work ID: `nutr-pmc6438573`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0214465`
- PMCID: `PMC6438573`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6438573` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6438573&retmode=xml` (SHA-256: `6c2671529c6b10b9d62083ea783b1b57bf5a62f862d0bd92971157bb51f19341`)

The target is a 2019 PLoS ONE article that trains an L2-regularized logistic regression model to estimate the risk of acute respiratory distress syndrome (ARDS) from structured electronic health record data. The derivation cohort is 1,621 patients admitted between January and March 2016, of whom 51 developed ARDS. The temporally distinct test cohort is 1,122 patients admitted between January and March 2017, of whom 27 developed ARDS (stated as 2.4%). The printed Table 1 gives cohort characteristics for both cohorts, including race and admission-source percentages. Table 2 lists the top ten risk and protective coefficients. The checks in this bundle use only Table 1. The printed text statistics for the model (AUROC, sensitivity, specificity, positive predictive value) were compared against the derived cohort sizes but were not used as counted checks.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in the race and admission-source rows of Table 1. Each row was tested as a count-sum reconciliation: whole-number counts that sum to the printed cohort size should reproduce every printed percentage to one decimal. The source locators for the three checks come from the Table 1 table-wrap in the cached JATS XML. The sentence used as the methods anchor for the training cohort reads that the training data were increased to 1,621 patients and 51 cases. The sentence used as the methods anchor for the test cohort reads that the cohort included 1,122 patients admitted between January and March 2017 and had an overall ARDS incidence of 2.4% (27 patients).

## Deterministic Forensic Verification

Three `contingency` checks were run through the kernel (`verify_contingency`), each with a one-column table, a printed column total, and three printed percentages at one decimal.

- chk-1 (2016 training cohort, race): counts 1386, 147 and 88 sum to 1621. These reproduce 85.5, 9.1 and 5.4 percent. Verdict REPRODUCED_CLEAN.
- chk-2 (2017 test cohort, race): counts 835, 95 and 192 sum to 1122. These reproduce 74.4, 8.5 and 17.1 percent. Verdict REPRODUCED_CLEAN.
- chk-3 (2016 training cohort, admission source): counts 1075, 356 and 190 sum to 1621. These reproduce 66.3, 22.0 and 11.7 percent. Verdict REPRODUCED_CLEAN.

The integer counts are derived, not printed. They were found by searching for whole-number counts that reproduce each printed percentage under the printed cohort size. The kernel then verifies the chosen counts. The search found more than one solution for two columns. The 2016 race column admits 1386/147/88 and 1386/148/87. The 2016 admission-source column admits three solutions, one of which is used in chk-3. The 2017 race column has a unique solution. Each check therefore establishes that the printed percentages are arithmetically feasible for the printed cohort size. It does not establish the exact counts.

A discrepancy was seen but not counted. The 2017 admission-source column prints 54.1, 31.6 and 14.4 percent, which sum to 100.1. No whole-number split of 1,122 reproduces all three values. The closest split, 607, 354 and 161, reproduces 54.1 and 31.6 percent. Its third cell is 161/1122 = 14.349 percent, which prints as 14.3 rather than 14.4. The miss is 0.0006 percentage points, which is below the 0.2 point threshold, so it is recorded here and left out of the checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 2017 admission-source column, a one-cell change from 14.4 to 14.3 percent would make the whole column reproduce exactly with the split 607, 354 and 161 out of 1,122, and the column would then sum to 100.0. This is a derived counterfactual, and it does not indicate which value the authors intended.

For the 2017 test cohort, the 27 ARDS cases and the 1,095 non-cases were used as denominators, with 1,122 total. The printed sensitivity of 56 percent is reproduced by 15 of 27 cases (55.6 percent). Sixteen of 27 would give 59.3 percent and 14 would give 51.9 percent, so 15 is the only whole number that rounds to 56. Given 15 true positives, the printed specificity of 86 percent implies between 937 and 947 true negatives, which is 148 to 158 false positives. The printed PPV of 9 percent then constrains the flagged count to 163 to 173 patients. The 85th-percentile threshold implies about 168 flagged patients (0.15 times 1,122 = 168.3), which lies inside that range. At 168 flagged patients the PPV is 8.9 percent. Across the full flagged range of 163 to 173 the PPV runs from 8.7 to 9.2 percent, and every value rounds to 9 percent. The prevalence is 27/1122 = 2.41 percent, so the ratio of PPV to prevalence runs from 3.6 to 3.8 across the same range. The text describes this as four times the baseline risk, which is a rounded statement consistent with these bounds.

## Falsification Checks & Alternative Explanations

- Rounding: every percentage in the three checked columns reproduces at one decimal from integer counts. No checked percentage misses its bound by 0.2 points or more.
- Alternative denominators: the 2017 admission-source discrepancy could arise if some admission-source records were missing and the column used a smaller denominator. The paper does not report missing admission-source counts, so this explanation is not tested.
- Non-unique counts: the checks establish feasibility only. Other integer solutions exist for two columns, and none of them changes the verdict.
- Row duplication: the Table 1 rows are not duplicated. The race and admission rows have different values across the two cohorts, and no cloned value tuple was found.
- Confidence intervals: the printed sensitivity interval of 35 to 74 percent is close to the exact binomial interval for 15 of 27, which is 35.3 to 74.5 percent. The printed specificity interval of 85 to 87 percent is narrower than the exact binomial interval for 942 of 1,095, which is about 83.8 to 88.0 percent. The text says that the AUROC interval uses 1,000 bootstrap samples. The method for the sensitivity, specificity and PPV intervals is not stated in enough detail to reproduce them. The specificity discrepancy is recorded as an unresolved observation and is not counted as a finding.
- Model performance: the AUROC of 0.81 and the coefficient tables were not recomputed. The bootstrap procedure and the model code are not in the cached record, so no deterministic recomputation was possible for these values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and applies only to the three Table 1 count-sum reconciliations listed above. It is not a judgement of the model, its validity or its clinical usefulness. The paper's model code and anonymized data are linked from the article but were not executed, so the AUROC, sensitivity, specificity and coefficients were not recomputed. The Figure 4B confusion matrix was not read for printed counts. The supplementary appendices (S1 and S2 tables and the feature-weight files) were not reviewed. The 2017 admission-source discrepancy and the specificity interval width are recorded above as observations and are not findings. Counts used in the checks are derived from printed percentages and printed cohort sizes and are labelled as such throughout.
