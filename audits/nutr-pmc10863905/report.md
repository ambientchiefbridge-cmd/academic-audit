# Audit Report: Association between structural brain MRI abnormalities and epilepsy in older adults

- Work ID: `nutr-pmc10863905`
- Track: `nutrition-epi`
- PMCID: `PMC10863905`
- Journal: see `proof.json` work_meta

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC10863905, cached by the desk tool (SHA-256 recorded in `source_snapshot.json`). The study is a longitudinal cohort analysis within the Atherosclerosis Risk in Communities (ARIC) Study. Visit 5 brain MRI was performed in 2011 to 2013, and incident late-onset epilepsy (LOE) was identified from Medicare and hospital claims through 2018. The analytic cohort is 1251 participants, of whom 27 developed LOE after MRI (median follow-up 6.4 years). Table 1 gives demographics for the LOE and no-LOE groups (n = 1224 and 27). Table 2 gives outlier counts and cerebrovascular lesions. Table 3 gives adjusted hazard ratios with 95 per cent confidence intervals for gray matter, white matter fractional anisotropy (FA) and white matter mean diffusivity (MD) outlier counts. The precheck found three tables, five figures and one supplement file. The supplement (Tables S1 to S7) was listed but not retrieved, so no supplement value is used here.

## Audited Claims & Verbatim Quotes

The Table 1 neurocognitive row for dementia is printed as "Dementia 63 (5.1) 4 (14.8) 0.05", with a p-value of 0.05. The Table 1 field-center rows are printed with p-value 0.5. In Table 2, the small cortical stroke row is printed with p-value 0.04 (88 of 1224 versus 5 of 27), and the lobar cerebral microbleed row with p-value 0.04 (113 versus 6). In Table 3, the Model 4 gray matter row is printed as "Model 4 Yes 2.3 (1.0-4.9) 0.04", and the Model 4 white matter MD row as "Model 4 Yes 3.0 (1.2-7.3) 0.02". The Methods state that group comparisons used Wilcoxon, chi-squared or Fisher's exact tests, and that the hazard ratios come from a Cox proportional hazards model.

The Results text states that the analytic cohort consisted of 1251 individuals, and the Methods state that MRI was of sufficient quality in 1960 participants for structural MRI and 1940 for diffusion MRI, with 640 participants excluded for insufficient follow-up and 24 for missing variables. The Discussion describes the Table 2 difference as a greater proportion of small subcortical stroke lesions, and states that the gray matter Model 5 association "remained significant".

## Deterministic Forensic Verification

Four contingency checks recompute printed p-values from printed counts. Dementia (3 by 2 table, Pearson chi-square without correction) gives 0.0455, which rounds to the printed 0.05 (REPRODUCED_CLEAN). Small cortical stroke gives a two-sided Fisher exact p of 0.0444, which rounds to the printed 0.04; the uncorrected chi-square of 0.0264 does not, so the printed test appears to be Fisher's exact test (REPRODUCED_CLEAN). Lobar microbleeds give a Fisher exact p of 0.0365, which rounds to 0.04 (REPRODUCED_CLEAN). The field-center comparison (4 by 2) gives a chi-square p of 0.508, which rounds to 0.5 (REPRODUCED_CLEAN).

Two log-scale checks test the Table 3 hazard ratios. For the gray matter Model 4 row (HR 2.3, CI 1.0 to 4.9, p 0.04) and the white matter MD Model 4 row (HR 3.0, CI 1.2 to 7.3, p 0.02), the log-scale midpoint of the printed interval is consistent with the printed HR, and the Wald p implied by the interval matches the printed p at two decimals (both REPRODUCED_CLEAN). The kernel was also run on all fifteen Table 3 rows and returned REPRODUCED_CLEAN for each.

Derived arithmetic, computed by hand. Table 1 cell totals are 1224 (no LOE) and 27 (LOE), giving 1251. The 27 cases are 2.16 per cent of 1251, which rounds to the printed 2.2. The text's sensitivity sample of 1145 (Table S7, not retrieved) implies 1124 without LOE and 21 with LOE; the exclusions are 100 and 6, totalling 106 (computed). Table 1 prevalent stroke (41 without LOE, 2 with) and dementia (63 and 4) give exclusion sets that are arithmetically feasible at that size: the non-LOE group needs 4 overlapping participants and the LOE group needs none. The sum of MCI and dementia among no-LOE participants is 414 + 63 = 477, which is 38.97 per cent of 1224, consistent with the text's "almost 40%".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed values feed each check. Because every printed p-value tested here reproduces within rounding, the counterfactual for each check is the printed value itself, and no alternative value is needed. The sensitivity question is how much the Model 4 and Model 5 gray matter conclusions depend on rounding. Using the printed HR (2.3) and interval (1.0 to 4.9), and allowing each printed value to vary by its rounding half-unit (0.05 on the HR and on each interval limit), the implied two-sided p ranges from 0.029 to 0.054 for Model 4 (derived). For Model 5 (HR 2.2, CI 1.0 to 4.9, printed p 0.05), the same bounds give 0.038 to 0.069 (derived). The Model 5 range therefore straddles 0.05, so the printed values alone cannot confirm the text's statement that the association "remained significant" in Model 5. The printed p of 0.05 is at the decision boundary.

## Falsification Checks & Alternative Explanations

The Methods define a two-sided alpha of 0.05 and name the tests used. Each p-value check was run with the test family named in the Methods, and the match of the Fisher exact p-values in Table 2 supports that the printed p-values come from the tests stated. The Table 3 checks depend only on printed HRs and intervals, so they cannot detect errors that were introduced before printing. The sensitivity analysis claims (single-code LOE definition and exclusion of prevalent stroke or dementia) rely on Tables S6 and S7, which were not retrieved; the derived arithmetic above only shows that the stated counts are feasible.

Discrepancies noted but not counted. (1) The Discussion says participants with LOE had a greater proportion of "small subcortical stroke lesions", but the Table 2 row is "Small cortical stroke". (2) The Results report 1960 participants with sufficient structural MRI, subtract 640 for follow-up and 24 for missing variables (1296), yet the analytic cohort is 1251. The 45-person difference is not explained in the text; the flow chart (Figure 2) was not read because the figure images were not retrieved. (3) The Results say 7 LOE participants had normal cognition and no stroke by end of follow-up, while Table 1 reports 12 LOE participants with normal status at Visit 5; these refer to different time points and are not treated as a conflict. (4) The Model 5 significance statement is discussed above.

## Limitations & Scope of Verdict

The verdict covers the printed contingency p-values in Tables 1 and 2 and the printed hazard ratios and intervals in Table 3. The raw ARIC and Medicare data were not available, so the Cox models, the Wilcoxon comparisons of outlier counts in Table 2, and the normative z-score pipeline could not be recomputed. The supplement tables, which contain the regional proportions and the sensitivity analyses, were not retrieved. The flow chart and Table S-series were not used. Derived p-value ranges come from rounding half-units applied to printed values and are not printed values. The REPRODUCED_CLEAN verdict is therefore limited to the checks listed above, and it does not assess causal interpretation or confounding control.
