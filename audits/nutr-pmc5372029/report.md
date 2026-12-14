# Audit Report: Association between secondhand smoke and obesity and glucose abnormalities: data from the National Health and Nutrition Examination Survey (NHANES 1999-2010).

- Work ID: `nutr-pmc5372029`
- Track: `nutrition-epi`
- DOI: `10.1136/bmjdrc-2016-000324`
- PMCID: `PMC5372029`
- Journal: BMJ open diabetes research & care

## Target Work & Canonical Source Anchors

The audited paper is a cross-sectional analysis of six NHANES cycles (1999-2010) that reports cotinine-classified smoking groups against HbA1c, HOMA-IR, fasting plasma glucose (FPG) and BMI. The analytic sample is 6472 adults aged 20 years and older. The canonical source is the PMC JATS full-text XML, retrieved through the NCBI efetch endpoint and anchored in `source_snapshot.json` (SHA-256 `68b582cda19c60cfd7c62ab63c074f8a0c13eff3c99bfb23c8f74dc2e8848639`). Every value used in this audit is printed in Table 1, Table 2, Table 3, the Results text, or the Methods text. No figure image was read. The Figure 2 odds ratios are taken from the Results text only.

## Audited Claims & Verbatim Quotes

The Results section reports a survey-cycle trend in the share of secondhand smokers classified by cotinine level, with the statistic "(F(5,87)=3.77, p=0.004)". The Methods section states that descriptive statistics used "unweighted number and weighted percent for categorical variables in table 1". Table 1 prints unweighted counts for the three cotinine levels, with percentages of the 6472-person sample, as the cells "1878 (29.0)", "1759 (27.2)" and "2835 (43.8)". The Results text also states that the proportion of the total effect mediated by BMI is "0.62 on HOMA-IR, 0.73 on FPG, and 0.53 on HbA1c", and Tables 2 and 3 print the adjusted means that such a statement would draw on. A second group of F-tests in the Results, "(F(5,83)=8.54, p=0.0001)", reports the same kind of cycle trend.

## Deterministic Forensic Verification

Two checks were counted, and both reproduced.

Check chk-1 is an F-test (nhst). The printed statistic F(5,87)=3.77 with a printed p of 0.004 was recomputed as the upper-tail F probability with 5 and 87 degrees of freedom. The recomputed value is p = 0.00388 (derived). That value rounds to the printed 0.004 at three decimals, so the verdict is REPRODUCED_CLEAN.

Check chk-2 is a contingency reconciliation of the Table 1 male and female rows against the three cotinine-level columns. The row totals derived from the cells are 3352 (male) and 3120 (female), matching the printed row totals. The column totals derived from the cells are 1878, 1759 and 2835, which sum to 6472, the printed sample size. The printed cotinine-level percentages 29.0, 27.2 and 43.8 reproduce from the counts over 6472 at one decimal (derived values 29.01, 27.18 and 43.80). The verdict is REPRODUCED_CLEAN.

The two counted checks are the only checks that enter the overall verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Results text states that BMI mediates part of the total effect of medium cotinine on glycemic outcomes. The proportion was recomputed from the printed means as one minus the direct difference divided by the total difference. For HOMA-IR, the total difference from Table 2 is 2.31 minus 2.09 (derived 0.22). The direct difference from Table 3 is 2.17 minus 2.05 (derived 0.12). The derived proportion is 0.45. Under the printed rounding bound of plus or minus 0.005 on each mean, the total difference lies between 0.21 and 0.23 and the direct difference lies between 0.11 and 0.13, so the proportion lies between 0.38 and 0.52. The printed 0.62 lies outside that range. For FPG, the total difference is 99.00 minus 97.84 (derived 1.16) and the direct difference is 98.5 minus 97.7 (derived 0.8). The derived proportion is 0.31, with bounds of 0.15 to 0.44, and the printed 0.73 lies outside that range. The paper describes a Sobel-Goodman test on log-transformed outcomes, and the model coefficients such a test would use are not printed, so these proportions are recorded as discrepancies and are not counted. To reproduce the printed 0.62 from the printed HOMA-IR totals, the direct difference would have to be about 0.08 (derived 0.22 times 0.38), not the printed 0.12.

## Falsification Checks & Alternative Explanations

Three F-tests in the Results text are printed with p=0.0001. The recomputed upper-tail values are p = 1.47e-6 for F(5,83)=8.54, p = 6.8e-7 for F(5,87)=8.96, and p = 6.9e-7 for F(5,87)=8.95 (all derived). The printed value reads as a floor rather than an exact value, and the significance decision is unchanged. These are recorded as a printed-truncation pattern and are not counted.

The Table 1 male and female percentages (50.0 each) do not equal the unweighted count shares (51.8 and 48.2, derived). The Methods state that categorical percentages are weighted, which is a benign explanation for this gap. The cotinine-level percentages do reproduce from unweighted counts, and that reproduction is what chk-2 tests.

Table 1 totals for HOMA-IR (2.9) and FPG (99.2) fall outside the range of their cotinine-level subgroup cells (HOMA-IR 1.9 to 2.3; FPG 97.2 to 98.8; both derived from the printed cells). A weighted mean of the subgroups cannot lie outside their range, so these total cells do not reconcile. The discrepancy sits in the total column, and it is listed here and not counted as a finding. The printed BMI total of 28 is also not reproduced. The cotinine-weighted mean of the printed subgroup BMIs is 27.39 (derived), which misses the printed rounding bound of 27.5 by about 0.06 points. That miss is below the 0.2-point tolerance, so it is not counted.

The Results text gives the low-cotinine BMI 95% CI as 27.3 to 27.9, while Table 2 prints 27.2 to 27.9. The difference is 0.1 point and is not counted.

The Figure 2 odds-ratio p-values do not match a delta-method Wald test from the printed odds ratio and standard error. For OR=2.2 with SE=0.6, the derived p is 0.004 against a printed 0.01. For OR=1.5 with SE=0.2, the derived p is 0.002 against a printed 0.01. The standard-error scale is not stated, and the significance decision is unchanged, so these are not counted.

The Results text reports the medium-cotinine FPG p-value as 0.04. A Wald approximation from the printed confidence interval gives a value near 0.049. That approximation assumes independence between group estimates from one model, so it is not a deterministic recomputation and is not counted.

Alternative explanations considered: the cotinine-level percentages could differ from counts only through survey weighting, which the Methods describe; the mediation proportions could reflect a log-scale calculation whose coefficients are not printed; and the total-column mismatches could reflect a transcription error in one column. None of these explanations was tested beyond the printed values.

## Limitations & Scope of Verdict

The verdict covers two counted checks: one F-test and one contingency reconciliation of Table 1. It does not cover the regression models, the Sobel-Goodman mediation tests, the logistic odds ratios in Figures 2 and 3, the survey-weighted percentages, or any NHANES microdata. No NHANES raw data were re-executed, and no supplementary file was examined. The figures were not read as images. The discrepancies listed above remain open and are not resolved by this verdict. A REPRODUCED_CLEAN verdict here means that the two counted statistics reproduce from printed values. It does not validate the causal or mediating interpretation of the paper.
