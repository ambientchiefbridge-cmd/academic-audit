# Audit Report: A model of ganglion axon pathways accounts for percepts elicited by retinal implants.

- Work ID: `ml-pmc6591412`
- Track: `ml-compbio`
- DOI: `10.1038/s41598-019-45416-4`
- PMCID: `PMC6591412`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc6591412` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6591412&retmode=xml` (SHA-256: `802c644580e7bf352bdb24bd811d53b8570f36323f954deee6425ef67b383465`)
- `ctgov_nct00279500` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00279500` (SHA-256: `cbbd755991661915f06924fa4020b624ea2157b4cbf75b86a72c9e501e1c6765`)
- `ctgov_nct00407602` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00407602` (SHA-256: `1a9ecff0c3548b2e6708ec342d8b281a667855c21151a52bccf88aaa78dd1b10`)

The paper is a computational modelling study of phosphene shape in four people with the Argus epiretinal prosthesis: Subject 1 received an Argus I array and Subjects 2 to 4 received Argus II arrays. The printed material checked here consists of the JATS full text above, three tables (Table 1 subject details, Table 2 cross-validated model parameters, Table 3 implant and optic disc locations), one figure caption that prints drawing counts (Figure 3), and statements in the Results, Methods and figure captions. The two ClinicalTrials.gov records cited in the Methods were retrieved as listed. The per-drawing data (Open Science Framework, 10.17605/osf.io/dw9nz), the supplementary figures S1 to S4 and the analysis code on GitHub were not retrieved and were not run. The canonical source is the PMC JATS full text; the verdict applies to that text.

Printed sample sizes: 60, 110, 90 and 140 drawings for Subjects 1 to 4 (Figure 3 caption), and 12, 22, 18 and 28 electrodes for the same subjects (Figure 7 caption). The Introduction states five repetitions per electrode, so the drawing counts equal five times the electrode counts for every subject.

## Audited Claims & Verbatim Quotes

Four per-subject correlations in the Results were audited, each sealed as a separate check (chk-1 to chk-4). The verbatim source passage for the correlations reads, in part:

> "This observation also held for each Subject 1 ( r = -0.362, p < 0.01), Subject 2 ( r = -0.344, p < 0.001), and Subject 4 ( r = -0.293, p < 0.001), but not for Subject 3, for whom phosphene elongation was strongly positively correlated with area ( r = 0.573, p < 0.001; also see Discussion)."

The drawing counts used as the sample size come from the Figure 3 caption: "(Subject 1: 60 drawings, Subject 2: 110 drawings, Subject 3: 90 drawings, Subject 4: 140 drawings)."

The pooled correlation, "phosphene elongation was negatively correlated with phosphene area across subjects ( r = -0.411, p < 0.001; see Figure S4 )", is quoted in the Results and was checked by hand only (see below). Its sample size is not printed.

## Deterministic Forensic Verification

Rows run: 4. Rows passed: 4. Rows sealed: 4. These counts were taken from the sealed proof.json.

The kernel was `nhst` with `test_type` r, two-tailed, with the degrees of freedom set to the printed drawing count minus 2 (58, 108, 88 and 138). Printed values are the r, the p bound and the count; the t statistic and p values are derived by the kernel. The p bound is printed as p < 0.01 for Subject 1 and p < 0.001 for Subjects 2 to 4.

| Check | Printed r | Count used as N (printed) | Derived t (df = N - 2) | Two-tailed p | One-tailed p | Printed bound | Result |
|---|---|---|---|---|---|---|---|
| chk-1 | -0.362 | 60 | -2.96 | 0.0045 | 0.0022 | p < 0.01 | consistent |
| chk-2 | -0.344 | 110 | -3.81 | 0.00023 | 0.00012 | p < 0.001 | consistent |
| chk-3 | 0.573 | 90 | 6.56 | 3.6e-09 | 1.8e-09 | p < 0.001 | consistent |
| chk-4 | -0.293 | 140 | -3.60 | 0.00044 | 0.00022 | p < 0.001 | consistent |

The t and p values were computed with the two-tailed Student t distribution at df = N - 2 and the one-tailed values are half the two-tailed values. Both tailednesses pass every bound, and the paper does not state which it used. All four statistics are printed to three decimals; the rounding bounds on r (plus or minus 0.0005) move the two-tailed p for chk-1 only within 0.00442 to 0.00454, which is below 0.01.

Pooled correlation (not sealed): r = -0.411 with N = 400 (the sum of the four printed drawing counts) gives a two-tailed p of about 1e-17, consistent with p < 0.001. The kernel binding takes two operands, so this row was not sealed; the sample size of the pooled correlation is not printed.

Figure 7 Wilcoxon p values (N = 12, 22, 18, 28, all printed as p < 0.001): not recomputed, because the per-electrode prediction errors are not printed. The smallest exact two-tailed Wilcoxon p at N = 12 is 2/2^12 = 0.000488, so the printed bound is not contradicted at any of the four sizes. This is a feasibility statement only.

Optic disc location (Table 3, Methods): the paper states that for all four subjects the estimated optic disc centre lies within two standard deviations of 15.5 +/- 1.1 degrees nasal and 1.5 +/- 0.9 degrees superior. Computed z values, nasal then superior: Subject 1 (14.0, 2.40) gives 1.36 and 1.00; Subject 2 (16.2, 1.38) gives 0.64 and 0.13; Subject 3 (17.7, 1.45) gives 2.00 and 0.06; Subject 4 (16.3, 2.37) gives 0.73 and 0.97. All values are at or below 2.00. Subject 3 sits exactly on the boundary (17.7 - 15.5 = 2.2 = 2 x 1.1), so the statement holds only with inclusive limits. No kernel applies to this location claim.

Drawing counts: 60 = 5 x 12, 110 = 5 x 22, 90 = 5 x 18, 140 = 5 x 28. These agree exactly with five repetitions per electrode and are listed as explained by the repetition design, not sealed.

Table 2 against the text: the Results give rho = 437 micrometres and lambda = 1,420 micrometres, which match the Subject 4 row of Table 2 (437 +/- 6 and 1420 +/- 42) exactly. The Discussion ranges lambda 500 to 1,420 micrometres and rho 144 to 437 micrometres match the minimum and maximum of the Table 2 axon-map column (lambda minimum 500 for Subject 2, maximum 1,420; rho minimum 144 for Subject 3, maximum 437). These are agreements between printed values, not tests of the model.

Display geometry (derived): the three Argus II screen distances (33, 30.0 and 30.5 inches) with their printed visual-angle widths (60, 65 and 64 degrees) imply display widths of 96.8, 97.1 and 96.8 cm. These agree to within 0.3 cm.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is a schematic of the model as the paper describes it and is not a simulation output. It marks the one relationship that was checked, the per-subject correlation between elongation and area.

Sensitivity: for each check, the smallest absolute r that would give the printed bound at the printed count (two-tailed, alpha as printed) is: chk-1, |r| of at least 0.330 for p < 0.01 at N = 60; chk-2, 0.310 for p < 0.001 at N = 110; chk-3, 0.341 at N = 90; chk-4, 0.275 at N = 140. The printed absolute values (0.362, 0.344, 0.573 and 0.293) lie above these thresholds. Changing the count changes the outcome: with electrode counts (12, 22, 18 or 28) none of the four correlations would meet its printed bound (two-tailed p values range from 0.0014 to 0.36).

Counterfactual value: if the printed r for Subject 4 were -0.275 or smaller in magnitude, the printed bound would not hold at N = 140; the printed -0.293 is above that threshold. No figure was read from an image.

## Falsification Checks & Alternative Explanations

Sample-size assumption. The paper prints no sample size beside the four per-subject correlations. The check uses the drawing count printed for the same subject in the Figure 3 caption. The Results say the shape descriptors were calculated "for each collected drawing", and the Figure 3 counts describe the same area and elongation values. This assumption is stated because the correlations could have been computed on another unit (for example electrodes, or per-electrode means). Electrode counts were tested and fail the printed bounds for every subject: for Subject 1 the two-tailed p values at N = 12, 22, 18 and 28 are 0.25, 0.098, 0.14 and 0.058; for Subject 3 at N = 12 the p is 0.051 and at N = 22 it is 0.0053, both above 0.001. Of the printed counts, the drawing counts reproduce the printed bounds and the electrode counts do not, and each check uses the drawing count of its own subject.

Correlation type. The paper does not name the correlation coefficient. The check assumes Pearson's r, which is the kernel's form. A rank-based coefficient would give different p values; this was not tested.

Multiple comparisons. The paper states no correction for the four per-subject correlations and the pooled correlation. The printed bounds are reproduced without correction. Under a Bonferroni correction across five correlations, the Subject 1 two-tailed p of 0.0045 would become about 0.022, which would not meet the printed p < 0.01. The uncorrected reading is the one consistent with the printed values.

Text conflict in the elongation scale (not sealed). The Methods state: "An elongation of E = 1 represents a circle, and E = 0 represents an infinitesimally thin line." The Results state: "with 0 representing a circle, and 1 representing an infinitesimally thin line." Equation 4, E = sqrt(1 - lambda2/lambda1), gives E = 0 when the two eigenvalues are equal, which is a circle. The Methods sentence therefore conflicts with Equation 4 and with the Results. The sentence is reported here as an unresolved text conflict. It is unsealed because 1 and 0 are printed without decimals, and the matched comparison allows a gap of 1 at that precision.

Visual-angle conversion (not sealed, no kernel applies). The Methods state that for the Argus I grid screen, "4 gridlines = 70.0 cm corresponded to 73.8 degrees visual angle" at a distance of 40.6 cm. A 70.0 cm span at 40.6 cm subtends 81.5 degrees. The Methods also print the grid spacing: "a grid screen (containing 6 inch horizontal and vertical grid lines)". Four spacings of 6 inches are 24 inches, or 60.96 cm, and that span at 40.6 cm subtends 73.8 degrees, the printed angle. The printed 70.0 cm therefore conflicts with the printed spacing and the printed angle, which agree with each other. The comparison needs a unit conversion and a tangent, which no kernel check or binding performs, so it is unsealed. The angle, which is the value used for the coordinate system, is the one that reproduces. The Argus II display conversions in the same Methods are internally consistent (see above).

Figure 8 elongation values (not recomputed). The caption prints elongation values of 0.977, 0.957, 0.867 and 0.643 for four simulated parameter sets. The printed equations do not fully specify the simulated axon geometry, so these values cannot be reproduced from the text. The caption's parameter sets include one with rho equal to lambda (500 micrometres each, panel B), which the text does not describe separately.

Claims not tested. The headline claim that the axon-map model predicts phosphene shape better than the scoreboard model depends on cross-validated prediction errors (Figure 7). Those errors, the fitted parameter standard errors in Table 2 and the orientation R-squared values (0.463, 0.567, 0.024, 0.394) depend on the per-drawing data and the fitting code, which were not retrieved, so they are untested. The resampling p values (Figures 3 and 5) also need the raw drawings.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the four per-subject correlations between phosphene elongation and phosphene area, as printed in the Results, under the stated sample-size assumption. The sealed checks are chk-1 to chk-4. The pooled correlation, the Figure 7 Wilcoxon bounds, the model fits and the cross-validated errors, the resampling p values, the Figure 8 values and the supplementary data are outside the verdict and are listed above with their reasons. The verdict does not assess whether the model is biologically correct, whether the electrode-retina geometry is accurate, or whether the cohort is representative. It also does not cover the Table 1 demographics or the abstract's patient count. Three internal statements (the elongation scale in the Methods, the 70.0 cm grid width and the boundary case for Subject 3 in Table 3) are reported for the reader to check against the paper's own geometry. No figure was read from an image, and every number above was either printed in the paper or computed from printed values in this audit.

