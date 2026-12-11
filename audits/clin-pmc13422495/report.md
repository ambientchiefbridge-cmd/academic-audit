# Audit Report: Assessing the relationship between body mass index and influenza-like illness risk and symptom severity among military health system beneficiaries vaccinated against influenza: a pooled prospective cohort study from a randomized trial.

- Work ID: `clin-pmc13422495`
- Track: `clinical-trials`
- DOI: `10.3389/fpubh.2026.1874186`
- PMCID: `PMC13422495`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc13422495` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13422495&retmode=xml` (SHA-256: `9d3febe53ad74f31e5f41c98c421424e44bcf0fea581f55c71ded941f02c6a41`)
- `ctgov_nct03734237` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03734237` (SHA-256: `de010d33a4b66a9cf3a26a12bdcc66f26abc94aa9e02e587553f3462c4056b6c`)

The target is a pooled prospective cohort of 8,334 US military health system beneficiaries drawn from a randomized influenza vaccine trial (PAIVED), followed for influenza-like illness (ILI) through one season. Participants are grouped into normal or underweight (N = 2,852), overweight (N = 3,512) and obese (N = 1,970) body mass index strata. The cached JATS full text is the canonical source for every printed count in this audit. The ClinicalTrials.gov record is listed as a source anchor, but no registry-based check is counted here.

## Audited Claims & Verbatim Quotes

Table 1 reports the race distribution, with the White row printed as "Race White 2,190 (76.8%) 2,625 (74.7%) 1,374 (69.7%) 6,189 (74.3%)". The smoking status rows are printed as "Current smoker 113 (4.0%) 156 (4.4%) 93 (4.7%) 362 (4.3%)" and "Former smoker 201 (7.0%) 403 (11.5%) 380 (19.3%) 984 (11.8%)". Table 2 reports SARS-CoV-2 testing with footnote d: "Total N for SARS-CoV-2 testing was 1010 (322 for normal/underweight, 432 for overweight, and 256 for obese)." Table 3 reports the respiratory domain as "Respiratory 131 (19.6%) 186 (21.0%) 159 (28.3%) 476 (22.5%)".

The abstract reports adjusted incidence rate ratios as "adjusted incidence rate ratio (aIRR) 1.18 (95% confidence interval (CI): 1.05-1.33) and 1.59 (95% CI: 1.37-1.84)" for overweight and obese strata against normal or underweight. The statistical-analysis section states that "Participant characteristics and outcomes were compared across BMI strata using Chi-square tests or Fisher's exact tests, as appropriate, for categorical variables", and that ILI incidence was modeled "using negative binomial regression".

## Deterministic Forensic Verification

Six checks were run. All six reproduce.

1. Race distribution (chk-1). The 5 by 3 table has column totals 2,852, 3,512 and 1,970, which sum to the printed total of 8,334. All fifteen printed percentages reproduce to one decimal. The chi-square statistic is 264.26, far below the printed p < 0.001 threshold.
2. Smoking status (chk-2). The column totals again match 2,852, 3,512 and 1,970. All nine printed percentages reproduce to one decimal. The chi-square statistic is 173.66.
3. SARS-CoV-2 comparison (chk-3). Using the footnote d denominators of 322, 432 and 256, which sum to 1,010, the printed percentages 35.7, 38.0 and 30.9 reproduce. The uncorrected chi-square statistic is 3.56 with 2 degrees of freedom, giving p = 0.169, which rounds to the printed 0.17.
4. Respiratory domain (chk-4). The row counts 131, 186 and 159 against group denominators 670, 886 and 562 reproduce the printed percentages 19.6, 21.0 and 28.3. The chi-square statistic is 15.32 with p = 0.00047. The Table 3 p-value cell is printed as "< 0001", which is read here as p < 0.001 and is satisfied.
5. Overweight aIRR interval (chk-5). The geometric midpoint of 1.05 and 1.33 is 1.182, which rounds to the printed 1.18. The log-scale asymmetry is 0.024 standard errors.
6. Obese aIRR interval (chk-6). The geometric midpoint of 1.37 and 1.84 is 1.588, which rounds to the printed 1.59. The log-scale asymmetry is 0.019 standard errors.

Values in this section are of three kinds. Counts, denominators, printed percentages, the printed p-value cells and the abstract's ratios and intervals are printed in the paper. Column totals, chi-square statistics, recomputed p-values, geometric midpoints and asymmetry values are derived by the kernels from those printed values. No value in this audit was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the verdict. Each contingency check starts from printed counts and denominators, recomputes column or row totals and percentages, and then recomputes the chi-square p-value. Each ratio check takes the printed point estimate and interval and tests whether the geometric midpoint of the interval reproduces the point estimate.

The clean verdicts do not depend on a value that would have had to change. For the SARS-CoV-2 comparison the printed p of 0.17 would have been reproduced by any chi-square p in the range 0.165 to 0.175, and the recomputed p of 0.169 lies inside that range. For the respiratory domain the recomputed p of 0.00047 is below the printed threshold. For the two aIRR intervals the midpoints differ from the printed ratios by 0.002 and 0.002, which is below the one-hundredth rounding step.

Three printed values that do not reproduce are recorded as discrepancies below. Each would have needed a different printed value to reproduce, and none of them changes a reported decision at alpha = 0.05.

## Falsification Checks & Alternative Explanations

- Test variant. The footnotes name chi-square tests for the SARS-CoV-2 and respiratory comparisons. The chi-square values reproduce under that named test, so a different test is not needed to explain the printed p-values for those two rows.
- Denominators. The SARS-CoV-2 denominators come from footnote d, not from the table's own rows, so the check uses printed denominators rather than inferred ones.
- Rounding. The rounding tolerance for percentages is half a unit in the first decimal. All printed percentages that reproduce lie inside that tolerance.
- Symmetry test. The aIRR check tests only log-scale symmetry of the printed interval. It does not verify the regression estimate or its standard error, and a symmetric interval is compatible with many estimates.

Discrepancies recorded but not counted:

- Table 2, Any respiratory virus: printed p = 0.21, while the recomputed uncorrected chi-square p from the printed counts is 0.204 (chi-square 3.18, 2 degrees of freedom). The printed value cannot be produced by rounding 0.204. The decision at alpha = 0.05 is unchanged. A different variant of the test is not stated in the footnotes.
- Table 3, Eye domain: printed p = 0.002, while the recomputed chi-square p is 0.0057 (chi-square 10.32, 2 degrees of freedom). The decision is unchanged, and the text does not state the unit of analysis or test variant used for this row.
- Table 3, Sensed row: footnote d gives group denominators of 396, 522 and 291, which sum to 1,209, while its stated total is 1,029. The printed group percentages 12.2, 13.3 and 17.6 do not match those denominators, which give 10.1, 11.5 and 15.5. The printed total 14.1 percent matches 145 of 1,029. The printed group percentages imply denominators of 327 to 329, 450 to 452 and 255 to 256, which are not stated.
- Table 3 total N versus text: the table total is 2,118 episodes among participants who reported ILI, while the text reports 2,275 participants with at least one ILI. The 157-person difference is not explained in the text.

## Limitations & Scope of Verdict

This audit covers the printed table counts, the printed denominators in footnote d, the chi-square recomputation for four comparisons, and the log-scale symmetry of two adjusted rate-ratio intervals. The individual-level data, the negative binomial and Poisson models, the Table 2 duration and severity outcomes, and the supplementary directed acyclic graph were not available in the cached source, so the regression estimates were not recomputed. The verdict REPRODUCED_CLEAN is scoped to the arithmetic that could be checked from printed values. It does not assess confounding, model specification or the choice of covariates.

The discrepancies listed above are not findings. Each could result from a footnote typo, from an unstated analysis population, or from an unstated test variant, and the text does not resolve any of them. They are reported so that a reader can check them against the full article and the supplement.
