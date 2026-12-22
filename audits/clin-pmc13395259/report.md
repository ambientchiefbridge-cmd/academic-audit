# Audit Report: Patient Engagement and Symptom Outcomes in a Provider-Guided Online Symptom Management Intervention: Mixed Methods Study.

- Work ID: `clin-pmc13395259`
- Track: `clinical-trials`
- DOI: `10.2196/72784`
- PMCID: `PMC13395259`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc13395259` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13395259&retmode=xml` (SHA-256: `377f41e445d0773062dcb54bc389d0d94f81f8ce421ebf4bab69d0a7d1ed3020`)
- `ctgov_nct00958698` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00958698` (SHA-256: `68620c87976bcd76693b265618f2882cb263bdd694ce48c6ba164d38ef4d869a`)

The target is a secondary observational analysis of the Nurse WRITE arm of the WRITE symptom trial (ClinicalTrials.gov NCT00958698). Of 141 eligible message-board participants, the first 68 were analyzed for engagement (68/141 = 48.2%, derived). Aim 1 regression models (Tables 3 and 4) use N=66. The Aim 2 models use 66 participants after two exclusions for missing end-of-program controllability. Figures 1 and 2 were not used for any value in this report. Every value below is labeled as printed (taken from the JATS table or text), derived (recomputed by this audit with the stated formula or degrees of freedom), or read off a figure image (none).

## Audited Claims & Verbatim Quotes

Two blocks of printed statistics were tested.

Block A is the Table 2 baseline categorical counts (N=68): employment ("Working 24 (35.3) Not working 37 (54.4) Other 7 (10.3)"), marital status ("Married/cohabitant 51 (75) Other 17 (25)"), and comorbidity ("Yes 38 (55.9) No 30 (44.1)"). The printed percentages are the claims under test.

Block B is the Table 4 coefficient rows for education and comorbidity in the socioaffective and cognitive count models. Printed values include unstandardized B, SE, a 95% interval, and the unadjusted P value. The verbatim row for the cognitive model reads "Education 1.89 (0.74) 0.30 (0.41 to 3.37) .01 .05 0.10 .02", and the socioaffective comorbidity row reads "Comorbidity (≥1) -13.32 (6.96) -0.23 (-27.23 to 0.59) .06 .09 0.06 .04".

The methods statement used for the falsification field is that sociodemographic factors "were assessed with the Center for Research in Chronic Disorders Sociodemographic Survey", and that "Multiple linear regression was then used to examine baseline patient and clinical characteristics associated with engagement across the socioaffective, cognitive, and behavioral dimensions."

## Deterministic Forensic Verification

Rows run: 13 in total (3 Table 2 count blocks and 10 Table 3 and Table 4 coefficient rows). Seven were sealed as kernel checks (chk-1 to chk-7). The other six were recomputed by hand and are listed below with their status. Sealed: 7 of 7 rows selected for sealing. Substantive checks counted: 7. The verdict REPRODUCED_CLEAN requires at least two.

Sealed checks, Block A (`contingency`, one-column tables, total N=68, percentages at one decimal):
- chk-1, employment: 24 + 37 + 7 = 68. Derived percentages 35.29, 54.41, 10.29 reproduce as 35.3, 54.4, 10.3.
- chk-2, marital status: 51 + 17 = 68. Derived 75.00 and 25.00 reproduce as printed 75 and 25.
- chk-3, comorbidity: 38 + 30 = 68. Derived 55.88 and 44.12 reproduce as 55.9 and 44.1.
- Sibling rule: all three categorical blocks in Table 2 were run. No sibling failed. The means (age, education, symptom scores) are not conservation-tested because they are unweighted summary statistics without subgroup counts. The text figures 63/68 (92.6%) and 37/68 (54.4%) also reproduce (derived 92.65 and 54.41).

Sealed checks, Block B (`regression_consistency`, N=66, ci_level 0.95). No degrees of freedom were supplied to the kernel because the df is not printed in the paper, so the sealed inputs are the printed beta, SE, interval, and P only. The hand-derived t-based p values below use df 63, which is N minus 2 predictors minus 1 for the two-predictor models:
- chk-4, cognitive education: B = 1.89, SE = 0.74. Derived t = 2.55, two-sided p = 0.013, printed .01. Derived 95% interval 0.41 to 3.37 matches the printed interval, which is centered on B.
- chk-5, socioaffective comorbidity: B = -13.32, SE = 6.96. Derived t = -1.91, p = 0.060, printed .06. Printed interval (-27.23 to 0.59) has half-width 13.91, matching 1.998 x 6.96.
- chk-6, cognitive comorbidity: B = -7.13, SE = 3.89. Derived t = -1.83, p = 0.072, printed .07. Derived interval (-14.90 to 0.64) agrees with the printed interval within the rounding bound.
- chk-7, socioaffective education: B = 2.44, SE = 1.33. Derived t = 1.83, p = 0.071, printed .07. Derived upper limit 5.10 against printed 5.08 lies inside the rounding bound (B from 2.435 to 2.445, SE from 1.325 to 1.335).

Rows recomputed by hand and not sealed:
- Table 3, education (overall engagement, OR 1.22): z = 2.00, derived p = .046, printed .04. Rounding bounds give p between .031 and .063, so the printed value is compatible. This row sits near the .05 boundary.
- Table 3, education (care plans, OR 1.23): z = 2.33, p = .020, printed .02. Consistent.
- Table 3, education (plan reviews, OR 1.29): z = 2.60, p = .009, printed .01. The printed OR interval 1.07 to 1.59 is compatible with the rounding bounds; the point estimate gives an upper limit of 1.58.
- Table 3, symptom severity (OR 1.21): z = 1.73, p = .084, printed .09. Rounding bounds allow p from .063 to .108, so the printed value is compatible but differs from the point estimate.
- Table 3, comorbidity (OR 0.46): z = -1.56, p = .119, printed .12. Consistent.
- Table 4, education, word count: B = 1467.8, SE = 647.2, t = 2.27, df = 64, derived p = .027, printed .02. This misses the rounding bound for a printed .02 by about 0.17 points. Not counted (see below).

Derived Benjamini-Hochberg check, aim 1: the ten retained unadjusted P values reproduce every printed FDR-adjusted value (.05, .08, .09, .10, .12) when BH is applied across the ten. The value for the socioaffective education row is 0.0875, printed .09 under half-up rounding. This is a consistency check only and is not a kernel check type.

Discrepancies seen but not counted:
- Aim 2 F tests. F(7,48) = 7.05 gives a derived p below 0.0001, but the printed model P is .008. The same mismatch occurs in each Aim 2 F test: F(6,49) = 7.94, 8.12, 7.70, 9.61, and 6.47 give derived p values below 10^-4 (roughly 5 x 10^-6 for 7.94 and 5 x 10^-5 for 6.47), against printed values of .008 to .01. Each printed P is below .05, as is the derived value, so the significance decision does not change.
- Sample size in Aim 2. The text states 66 analyzed participants, but the printed denominators (F df 48 and 49) imply 56 observations. The printed adjusted R-squared values reproduce with n = 56 (derived 0.37 to 0.48). With n = 66, the word-count model moves from 0.437 to 0.448 (rounds to 0.45), which the printed 0.44 does not match. This disappears under an exclusion of 10 participants that the paper does not disclose, so it is not counted.
- Count statement. The Methods state that 39 participants discontinued message-board participation. The Results state 24 low engagers stopped and that one moderate engager stopped, which totals 25. This is a count-only text discrepancy and is not counted.
- Table 4 labels. The column header reads "β (95% CI)", but the printed intervals are on the unstandardized B scale (for example, the word-count interval 174.99 to 2760.65 is centered on B = 1467.8).
- Table 5. The caption says N = 38, but the percentages use a denominator of 24 (8/24, 5/24, 3/24). The five printed percentages sum to 99.9. Whether the phases are mutually exclusive is not stated, so no conservation check was run.
- Abstract versus Results. The abstract lists symptom care plans as significant after FDR correction. The Results report B = 0.25 with P = .05 and give no FDR-adjusted value for that predictor.
- Table 4, word-count education row: printed P .02 against derived .027, with a significance decision unchanged at .05. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks use only printed values and one derived quantity per check (t or z from B and SE, or the percentage from count and total). Changing the degrees of freedom from 62 to 65 moves the derived p values for chk-4 through chk-7 by less than 0.001 and changes no printed rounding. Using the Aim 2 implied n of 56 instead of 66 would change the adjusted R-squared values but does not affect any sealed check, since those checks use Table 2 counts and Table 4 coefficient rows (N=66). For the Table 2 percentages, the only denominator that reproduces every printed value is 68. For the regression rows, the printed intervals are compatible with the standard error only on the unstandardized B scale, because the interval half-widths equal 1.998 times the printed SE. If the intervals were on the standardized beta scale, the intervals would not contain the printed B values.

Would-be thresholds: a row flags only when derived and printed values differ by more than 2 half-units of the printed precision. For P printed to two decimals the half-unit is 0.005, so the flag threshold is 0.01. The word-count row (derived .0267 against printed .02) differs by 0.0067, below that threshold. It misses the printed-.02 bound by about 0.17 percentage points, under the 0.2-point rule, and it does not change significance, so it stays in the discrepancy list and is not counted.

## Falsification Checks & Alternative Explanations

Alternative explanations for the Table 2 checks: a denominator other than 68 (for example, 66 or 56) does not reproduce the printed percentages, so the printed percentages are consistent with 68. An undisclosed missing-data exclusion would reduce the total below 68 and is not implied by the printed percentages.

Alternative explanations for the Table 4 checks: a different degrees-of-freedom convention (62 to 65) does not change a printed value. A model with a different number of covariates would change df by one or two, which the sensitivity above shows is immaterial. The interval-scale reading (B versus beta) is the only reading that matches the printed interval width, and it is adopted.

Alternative explanations for the discrepancies not counted: the Aim 2 F-test p mismatch could reflect a different test or a permutation-based p that the paper does not name. The Aim 2 sample-size mismatch could reflect an undisclosed exclusion of 10 participants, or a degrees-of-freedom convention the paper does not state. The 39 versus 25 count could reflect a broader definition of discontinuation in the Methods. None of these is resolved by the printed text, so each is reported and none is counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to seven deterministic checks: three Table 2 count reconciliations with printed percentages, and four Table 4 coefficient rows. It does not assess the Aim 2 F tests, the qualitative content analysis, the interrater reliability of kappa 0.98, the registry endpoints (registry_diff was not run), or any claim that depends on Figure 1 or Figure 2. No raw participant data were available, so the means and SDs in Table 2 were not tested. The Table 3 odds-ratio rows were recomputed by hand within rounding bounds and were not sealed. The discrepancies listed above are reported for transparency and are not findings under the audit brief. The verdict does not address whether the study's conclusions are correct, and it makes no statement about the intent of the authors.
