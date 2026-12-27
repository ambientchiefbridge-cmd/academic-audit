# Audit Report: An open source automated tumor infiltrating lymphocyte algorithm for prognosis in melanoma.

- Work ID: `ml-pmc6884485`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-019-13043-2`
- PMCID: `PMC6884485`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

This audit covers the Nature Communications 2019 report of an open-source automated tumor-infiltrating lymphocyte (TIL) algorithm, called eTIL%, applied to melanoma tissue. The source is the PubMed Central full-text XML record for PMC6884485. The study uses four patient cohorts: cohort #1 (227 patients, tissue microarrays, median follow-up 44 months), cohort #2 (137 patients, whole-slide and microarray analyses, 59.9 months), cohort #3 (201 patients, 79 months) and cohort #4 (76 patients, whole-slide, 61.5 months). The cohort sizes sum to 641, and the Table 2 legend states the same total.

- `pmc_pmc6884485` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6884485&retmode=xml` (SHA-256: `3f35d394085b77c324f05a45b8d4839e95df677b8160a63d52cb6a9dfe0e2b63`)

The supplementary information and the peer review file were not retrieved, so the supplementary tables and figures cited in the Results and Methods are outside the scope of this audit.

## Audited Claims & Verbatim Quotes

The audited claims come from three places: the clinicopathological table (Table 2), the multivariable Cox table (Table 1) and the univariate hazard ratios quoted in the Results text. The Table 2 legend reads "Clinicopathological data of the patients. Total n = 641", and each cohort column carries its own count. The Results text reports a univariate hazard ratio of 0.420 (0.220-0.802) for cohort #1 high versus low eTIL%, 0.119 (0.057-0.245) and 0.391 (0.157-0.974) for whole-slide eTIL% in cohorts #2 and #4, and 0.397 (0.242-0.651) and 0.409 (0.226-0.741) for the microarray analyses in cohorts #2 and #3. Table 1 reports adjusted Cox estimates for the automated TIL score and for stage in cohorts #2 (n = 120) and #4 (n = 76). The Methods state that "multivariate Cox-regression analysis was applied" to test independent prognostic potential.

## Deterministic Forensic Verification

Twenty-two checks were run. The six passing contingency checks cover the sex row, the tumor-depth unknown and 2 mm or more rows, the Clarke level rows, the ulceration unknown and no rows, the stage unknown and II rows, and the location unknown and trunk rows. Each count was divided by its cohort denominator (227, 137, 201 or 76) and compared with the printed percentage at the printed decimals. Every cell in these six checks reproduces, and each column of counts sums to its cohort size.

Six contingency checks flagged eight cells, each printed about 0.1 percentage point from the value its count gives. Tumor depth under 2 mm: cohort #2 gives 37.956% (52/137) against printed 37.9%, and cohort #3 gives 64.677% (130/201) against printed 64.6%. Ulceration yes, cohort #2: 51/137 = 37.226%, printed 37.3%. Stage I, cohort #1: 85/227 = 37.445%, printed 37.5%. Stage III, cohort #4: 15/76 = 19.737%, printed 19.8%. Stage IV, cohort #1: 2/227 = 0.881%, printed 0.8%, and cohort #2: 3/137 = 2.190%, printed 2.1%. Location extremity, cohort #4: 33/76 = 43.421%, printed 43.5%. For all eight cells, no integer count at the stated cohort denominator reproduces the printed value.

The ten ratio checks cover the Table 1 adjusted estimates and the six univariate hazard ratios quoted in the text. For each, the geometric midpoint of the interval is compared with the printed ratio at three decimals, and the Wald p-value is derived from the log-scale standard error. The geometric midpoints are 0.1433 (cohort #2 TIL), 1.3887 (cohort #2 stage), 4.4642 (cohort #4 stage), 0.3265 (cohort #4 TIL), 0.4200 (cohort #1 eTIL%), 0.1182 (cohort #2 whole-slide), 0.3910 (cohort #4 whole-slide), 0.3969 (cohort #2 microarray), 0.4092 (cohort #3 microarray) and 0.8711 (cohort #1 pathologist grade). The derived Wald p-values for the Table 1 rows, which have printed p-values, are 3.5e-06 (printed below 0.001), 0.057 (printed 0.057), 0.013 (printed 0.013) and 0.026 (printed 0.026), and each agrees with its printed value at the printed precision. Every ratio check reproduces. The other ten covariate rows of Table 1 were recomputed by hand: each interval midpoint matches its hazard ratio within rounding, and the derived p-values agree with the printed ones within the rounding range of the ratio and its limits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how a printed percentage is produced from a count and a denominator, and where the eight mismatched cells fall. A printed value is accepted when the count divided by the denominator, rounded to the printed decimals, equals the printed value. Each of the eight exact values lies outside the window of values that would round to its printed figure, by between 0.005 and 0.040 percentage points. Because no integer count at the stated denominator falls inside any of those windows, no single-count correction in these cells closes the gap. For the Stage IV cell in cohort #1, the printed 0.8% is reproduced only by a denominator between 236 and 266, not by the cohort size of 227. The Table 1 and text hazard ratios were checked separately and are not derived from these cells, so the mismatches do not feed into any hazard ratio, confidence interval or p-value reported in the paper.

## Falsification Checks & Alternative Explanations

The first alternative is a different denominator. For each mismatched cell, the integer denominators that would reproduce the printed value were counted, and the cohort total the paper states was used as the base. The second alternative is a missing-data exclusion. Table 2 carries no footnote, and its missing values appear as explicit "Unknown" rows that sit inside each column total, so an unstated exclusion does not explain a mismatch that is visible in the printed counts. The third alternative is a model difference. The Table 1 estimates come from a multivariable model on whole-slide cohorts with n = 120 in cohort #2, while Table 2 describes all 137 patients. That difference in n is reported as unexplained in the source and is not treated as an arithmetic finding, because the hazard ratios are not themselves recomputed from Table 2 counts.

The most direct benign alternative is a truncation convention instead of rounding. Truncating to one decimal reproduces four of the eight printed values (37.9, 64.6, 0.8 and 2.1). The other four (37.3, 37.5, 19.8 and 43.5) match neither rounding nor truncation, and the mismatches run in both directions, which argues against a single systematic convention. Another alternative is that single cells were adjusted by 0.1 so that a column block sums to exactly 100%. The affected blocks in cohorts #2 and #3 do sum to 100.0 as printed (for example 4.4 + 57.7 + 37.9), so this is possible, but the paper states no such adjustment and the printed cells still differ from their counts. Under a denominator alternative, the printed values would need a base other than the stated cohort size. The cohort sizes appear in the Table 2 legend and the Results text, and the column counts sum to them, so the stated sizes are the base used here.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the Results text of PMC6884485 as retrieved, together with the cohort totals stated in the paper. It does not test the algorithm, the pathologist scoring, the tissue-microarray method or the survival data, and it does not assess whether the cutpoint of 16.6% was chosen appropriately. The supplementary information was not retrieved, so statements that depend on Supplementary Tables 1 and 2 were not checked. The Table 1 n = 120 versus Table 2 n = 137 difference for cohort #2 is recorded as inconclusive. The eight Table 2 mismatches are small and do not change direction or significance, so the headline conclusion about the prognostic value of eTIL% is unaffected.
