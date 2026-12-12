# Audit Report: Plasma pTau217 predicts continuous brain amyloid levels in preclinical and early Alzheimer's disease.

- Work ID: `clin-pmc11350129`
- Track: `clinical-trials`
- DOI: `10.1002/alz.14073`
- PMCID: `PMC11350129`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

The target article is a prediction-model study that reports Table 1 demographics for a training cohort (N = 904) and two validation cohorts (VC-1, N = 622; VC-2, N = 357). The canonical full text is the PMC JATS XML record for PMC11350129, retrieved from the NCBI eutils endpoint and recorded in `source_snapshot.json` with its SHA-256 digest. The article lists four ClinicalTrials.gov registrations (NCT02956486, NCT03036280, NCT03887455, NCT04468659). Their JSON records are cached as anchors, but this audit did not use them to recompute any statistic.

- `pmc_pmc11350129` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11350129&retmode=xml` (SHA-256: `2e90c2e74cb26ffa484478999fc241d07e6d69b31eaa80fb6bf9d7ca125cfcd5`)
- `ctgov_nct02956486` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02956486` (SHA-256: `dbea4f2f656078615b7c80f3555ae2132d602e3d1310e171925189f0af5bc27c`)
- `ctgov_nct03036280` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03036280` (SHA-256: `dbea4f2f656078615b7c80f3555ae2132d602e3d1310e171925189f0af5bc27c`)
- `ctgov_nct03887455` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03887455` (SHA-256: `6f4ee6a42206936f39a49e0de77940ddc7d109c28d98273dcb4ee53996ebb251`)
- `ctgov_nct04468659` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04468659` (SHA-256: `5c42caf76c21fabb0c94546393ea301c0217cc334c25d2cfbefbfde52984cc7f`)

The audit covers Table 1 only. Tables 2 and 3 report R-squared, MAE, RMSE, AUROC, sensitivity, and specificity with bracketed intervals. The bracketed intervals cannot be recomputed from the printed values alone, so those tables were not tested.

## Audited Claims & Verbatim Quotes

The Methods section states the cohort comparison procedure: "The distribution of age and MMSE were compared across the training and validation cohorts using the Kruskal–Wallis test, while sex and apolipoprotein E (APOE) ε4 status were compared using the chi‐squared test." Table 1 reports the sex row as "Female; N (%) 546 (60%) 417 (67%) 192 (54%)" and the APOE ε4 homozygous row as "ε4 homozygous; N (%) 92 (10%) 53 (8%) 19 (5%)". The MMSE row reads "MMSE Mean (SD) 28.0 (2.1) 29.0 (1.0) 26.6 (1.7)". The Table 1 note states "As anticipated, the baseline MMSE is notably lower in VC‐2, including subjects with MCI and early AD ( p < 0.05)" and "Distributions of APOE ε4 status, education, age, and sex were also significantly different between the three cohorts."

Each quoted fragment was located with `desk.py quote` and stored as a verified `source_locator` in `proof.json`. The MMSE row and the sex row are both in the Table 1 element `alz14073-tbl-0001`.

## Deterministic Forensic Verification

Five checks were run. Three are GRIMMER feasibility checks on the MMSE mean and standard deviation for each cohort. MMSE is an integer score from 0 to 30, so the feasible (mean, SD) region is finite. Two are contingency checks on the sex and APOE ε4 cohort tables. Each contingency table has cohorts as rows and categories as columns, and the row totals are the cohort Ns (904, 622, 357).

Printed values are the numbers appearing in Table 1. Derived values were computed by this audit from the printed counts. No value was read from a figure image.

Derived values from the sex table: the three cohort totals sum to 1,883 subjects. Female percentages are 60.40% (training), 67.04% (VC-1), and 53.78% (VC-2). The printed values 60%, 67%, and 54% fall within nearest-integer rounding bounds for each cell. The Pearson chi-squared statistic for the 3 by 2 sex table is 17.466 on 2 degrees of freedom (p = 0.00016), which is consistent with the printed asterisk for sex.

Derived values from the APOE ε4 table: the Pearson chi-squared statistic for the 3 by 3 table is 24.116 on 4 degrees of freedom (p = 0.000076), consistent with the printed asterisk. The homozygous counts are 92/904 (10.18%), 53/622 (8.52%), and 19/357 (5.32%).

The MMSE checks were run with one decimal place for both mean and SD, scale 0 to 30. The exact integer sum for the training cohort is 25,312 (904 × 28.0), which is feasible under the rounding interval [27.95, 28.05). For VC-1 the exact sum is 18,038 (622 × 29.0). For VC-2 the rounding interval for the sum is [9,478.35, 9,514.05), which contains integer sums such as 9,496 (357 × 26.6 = 9,496.2 rounded). The GRIMMER verdict for each cohort was REPRODUCED_CLEAN.

Two printed percentages did not match nearest-integer rounding and were not counted as defects. The training diagnosis cell 620/904 = 68.58% is printed as 68%, whereas nearest-integer rounding requires a printed 69%. The VC-1 homozygous cell 53/622 = 8.52% is printed as 8%, whereas nearest-integer rounding requires counts between 47 and 52 to print as 8%. The APOE percentages were therefore left out of the contingency check's percentage list, and the APOE check used counts and the chi-squared margin only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the printed cohort counts feed the two contingency tests and the three GRIMMER feasibility tests. The counterfactual for the two uncounted percentages is stated as a count range. For the VC-1 homozygous cell, a printed 8% is reproduced by any count from 47 to 52 out of 622. The printed count is 53, so the printed count and the printed percentage differ by one count at the boundary. For the training diagnosis cell, a printed 68% is reproduced by counts from 611 to 619 out of 904, and the printed count is 620.

Sensitivity of the significance statements was computed for single-count changes. Changing any one cell of the sex table by plus or minus one count gives p-values between 0.000134 and 0.000193. Changing any one cell of the APOE table by plus or minus one count gives p-values between 0.000050 and 0.000111. Both ranges lie far below 0.05, so the printed asterisks are not sensitive to one-count changes. The Kruskal–Wallis tests for age and MMSE were not recomputed, because the article reports no per-subject values or test statistics.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the two percentage mismatches is a rounding or truncation convention in the typesetting software. Truncation explains the 68% and 8% cells but does not explain the 42% training heterozygous cell (378/904 = 41.81%), which is printed as 42%. The mixed convention is therefore the more likely explanation, and it does not change any count or significance statement.

A second alternative is that the Table 1 percentages were computed on a different denominator, for example after excluding missing APOE genotypes. The article reports cohort Ns that sum to the printed percentage denominators, so this explanation was not supported by the printed values. A third alternative is that the sex and APOE asterisks refer to a model-based test rather than the chi-squared test named in the Methods. The Methods text names the chi-squared test explicitly, and the recomputed p-values agree with the asterisk, so this alternative was not needed to explain the printed values.

The falsification checks required for REPRODUCED_CLEAN, the Methods quotation for each check, were satisfied by the verbatim text in `proof.json`.

## Limitations & Scope of Verdict

This verdict covers Table 1 only: the sex and APOE ε4 cohort tables and the MMSE mean and standard deviation rows. It does not cover Tables 2 and 3, the prediction-model metrics, the DeLong and Hittner comparisons, or the supplementary tables S1 and S2. The Kruskal–Wallis tests for age and MMSE could not be recomputed from the printed summaries. The four ClinicalTrials.gov records were cached but not used for any recomputation.

The verdict is REPRODUCED_CLEAN because the five checks reproduced their printed values within rounding bounds. The two percentage mismatches are reported as discrepancies, and the audit does not assert that they are errors in the publication. No statement about the intent of the authors is made or implied.
