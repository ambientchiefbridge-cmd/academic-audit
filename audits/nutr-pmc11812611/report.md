# Audit Report: Anthropometric Measures and Fuchs' Endothelial Corneal Dystrophy: The Women's Health Initiative Observational Study.

- Work ID: `nutr-pmc11812611`
- Track: `nutrition-epi`
- DOI: `10.1167/iovs.66.2.26`
- PMCID: `PMC11812611`
- Journal: Investigative ophthalmology & visual science

## Target Work & Canonical Source Anchors

- `pmc_pmc11812611` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11812611&retmode=xml` (SHA-256: `075a3748170e8fe61b5fcef1b97d3dd2e8b56085f53fa6679c6011e659185226`)

The paper is a prospective cohort analysis of postmenopausal women in the Women's Health Initiative Observational Study. It reports 1,399 incident FECD cases identified from Medicare claims over 276,443 person-years (annualized incidence 5.06 per 1,000 person-years). Exposures are height, baseline BMI, waist circumference (WC), waist-hip ratio (WHR), historic BMI at ages 18, 35 and 50, and time-varying BMI, WC and WHR. Estimates are Cox hazard ratios from two adjusted models. The cached source is the PMC JATS XML with four tables (Tables 1 to 4). Precheck returned `nhst_scanned=0`, so the tables were opened and read before any check was drafted. They hold counts, person-years, rates, hazard ratios and confidence intervals, so the paper was not released. The supplement (Table S1) was not cached and is not audited. No figure images are present, so no value was read off a figure.

## Audited Claims & Verbatim Quotes

The claims audited are the abstract hazard ratios (baseline BMI of 35 or more, HR 0.68 with interval 0.53 to 0.88; WC, HR 0.97 per 5 cm; WHR, HR 0.92 per 0.1 unit), the case count and rate, the Results statements for age 50 and obesity level I, and the Table 1 descriptive counts. The verified source quotes used by the sealed checks are the Table 3 row `0.82 (0.54, 4.25)` (the discrepancy), `0.68 (0.53, 0.88)`, `0.74 (0.57, 0.95)`, `0.97 (0.95, 0.99)`, `0.92 (0.86, 0.99)`, the Table 2 row `0.75 (0.56, 0.99)`, the Table 4 row `0.76 (0.57, 1.02)`, and the Methods sentence stating that Cox proportional hazard models were used. Text claims are paraphrased below.

## Deterministic Forensic Verification

Seven checks are sealed. One is `FINDING_CONFIRMED`: the log-scale midpoint check on the Table 3 obesity level III, Model 1 row (HR 0.82, interval 0.54 to 4.25). The printed ratio is 0.82, but the geometric midpoint of the printed interval is 1.515 (rounding band 1.507 to 1.523). Six checks are sealed as passing, each a log-scale midpoint check on a wide interval: the Table 3 baseline BMI rows for obesity levels II and III (Models 1 and 2), the Table 3 WC per 5 cm and WHR per 0.1 unit rows (Model 2), the Table 2 age-50 obesity level I row (Model 2), and the Table 4 time-varying obesity levels II and III row (Model 2).

Rows run. I ran the log-scale midpoint rule on 78 printed hazard ratios with intervals in Tables 2, 3 and 4 (both models, every category, continuous and per-unit terms). Seventy-seven pass within rounding and one fails (sealed). The passes that sit close to the rounding limit are: Table 2, age 18, obesity level II, Model 2 (printed 0.46, midpoint 0.442, overlap of rounding bands 0.455 to 0.460); Table 2, age 35, obesity levels II and III, Model 1 (printed 0.30, midpoint 0.287, overlap 0.295 to 0.298); Table 3, WHR 0.81 to 0.84, Model 1 (printed 0.96, midpoint 0.967, overlap 0.962 to 0.965); and Table 3, WC 81 to 88, Model 2 (printed 0.93, midpoint 0.937, overlap 0.932 to 0.935). Each passes, but the margin is narrow.

Table 1 weighted means (computed, not sealed). For each of nine splits (age, race, ethnicity, education, smoking, pack-years, recreational activity, HEI-2015, hormone therapy) I computed the n-weighted mean of height, BMI, WC and WHR from the printed subgroup means and n, and compared it with the printed overall mean. All 36 gaps are at most 0.06, inside the two-half-unit allowance of 0.10 for one-decimal means. Race contains two suppressed cells (American Indian or Alaska Native, printed as more than 49; Native Hawaiian or Pacific Islander, printed as fewer than 11). Their combined n is 60 in every measure, consistent with the printed totals. Assigning any admissible counts (50 to 60 and 0 to 10) moves the race-weighted mean by no more than about 0.02 for BMI and 0.05 for WC, so the race split also passes. Standard deviations were not tested.

Table 1 percentages and counts. All 35 printed percentages reproduce at the printed precision under half-up rounding. The age, race, ethnicity, education, smoking, pack-year, recreational activity, HEI and hormone-therapy blocks each sum to 22,983 (WC and WHR blocks to 22,921 and 22,900 as printed), except the race block, which is 60 short for the suppressed cells as described above.

Case counts. Printed rates multiplied by printed person-years give integer case counts that reconcile to 1,399. Baseline BMI categories give 621 + 493 + 217 + 68 = 1,399, where the underweight/normal count of 621 lies inside its rounding interval. Height tertiles give 453 + 485 + 461 = 1,399. Their person-years (90.47 + 90.47 + 95.51 thousand) and those of the BMI categories both sum to 276.45 thousand, which agrees with the printed 276.443 thousand within rounding. Time-varying BMI categories give 664 + 499 + 185 + 51 = 1,399. The 1,399 rate (1,399 / 276.443 = 5.06) and its interval (log-normal approximation, 4.80 to 5.33) reproduce from the printed numbers.

Discrepancies seen and not sealed:

1. Results describes the WHR hazard ratio as per 1 unit. Table 3, Table 4 and the Abstract give it per 0.1 unit. The two scales are different quantities. Under a log-linear model the per-1-unit ratio would be about 0.43 (0.22 to 0.90), but the paper prints no per-1-unit estimate. Reason not sealed: the claim-consistency mode requires identical scale and unit.
2. The Discussion states that women with BMI of 35 or more at age 50 had a statistically significant lower risk. Table 2 does not show this: the age-50 rows for that category are 0.95 (0.60, 1.52) in Model 1 and 0.87 (0.55, 1.39) in Model 2, both with intervals that include 1. The only significant age-50 row is obesity level I (0.75, 0.56 to 0.99), which the Results describe correctly. Reason not sealed: the statement contains no printed number that a kernel mode can bind.
3. The Methods define obesity level II as 35 to 35.9 kg/m2, but Tables 2 to 4 use 35 to below 40. Reason not sealed: definitional text.
4. Table 3's Model 2 column is headed "Model 3", while its footnote defines Model 2. Reason not sealed: labelling.
5. Table 4 prints no time-varying total. Its person-years sum to 281.09 thousand, and the implied rate is 4.98 per 1,000 person-years, against 276.443 thousand and 5.06 in the baseline analysis. The paper does not state the time-varying denominator, so the gap cannot be attributed. Reason not sealed: denominator undefined in the paper.
6. The Table 4 WC analysis (n = 22,965) has case counts summing to 1,397 rather than 1,399. Its population is smaller, so the difference is not a discrepancy.
7. The Methods state that women with missing pack-years or activity data were assigned median values, and the flow from 28,442 to 24,355 to 22,983 is not itemized. These cannot be recomputed from the printed text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed discrepancy is a single upper confidence limit. Using the printed hazard ratio and lower limit, the midpoint rule implies an upper limit of about 1.22 to 1.27 (printed values 0.82 and 0.54, each with half a unit of rounding). The printed upper limit of 4.25 is therefore inconsistent with the other values in that row, while 1.25 is consistent with them. Replacing the leading digit 4 with 1 reproduces the row. This is an inference from the arithmetic, not a value the paper prints, and it is labelled as such. The printed interval contains 1 in either case, so the row's significance decision does not change. The midpoint rule uses only the printed ratio and bounds, so no choice of denominator, degrees of freedom or multiplicity correction alters the result.

Derived values in this report are the geometric midpoints, the implied upper limits, the rounding bands, the person-year and case-count sums, the weighted means and the 0.43 per-unit equivalent. Printed values are the hazard ratios, intervals, counts, person-years, rates and percentages in the XML tables. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Asymmetric interval method. The Methods name Cox proportional hazard models fitted in SAS 9.4 and do not name an asymmetric interval method. The 77 other ratio rows in Tables 2 to 4 are symmetric on the log scale within rounding, consistent with Wald intervals from the same model. An asymmetric method is therefore not a benign alternative that the paper leaves open for this row, and it was not used to clear the check.

Rounding. The rounding bands of the printed values do not overlap. The printed bounds, each within half a unit, give a midpoint between 1.507 and 1.523, while the printed ratio lies between 0.815 and 0.825. Rounding therefore cannot account for the row.

Model and category. The row is Model 1, which adjusts for age group and race only. The Model 2 row for the same category passes, and the obesity level II row in Model 1 passes, so the problem is confined to the upper limit printed for this one cell.

Significance and headline. The headline estimate for obesity levels II and III in Model 2 (HR 0.68, 0.53 to 0.88, trend p 0.0373) reproduces. The disputed row is exploratory and its interval contains 1 under either upper limit.

Text-level alternatives. The items numbered 1 to 7 in the verification section rest on wording, labels, a population difference or a denominator the paper does not state. Each is listed with its reason. None is sealed, and none is described as a kernel result.

## Limitations & Scope of Verdict

This verdict covers the printed tables, abstract and text in the cached JATS XML. The supplement (Table S1) was not retrieved, so its figures were not checked. Tests of p values were not run: the trend p values and the Table 2 to 4 p values need test statistics that the paper does not print. Standard deviations in Table 1 were not tested. The flow of participants, the imputation procedure, and the claims-based outcome definition cannot be recomputed from the printed text. The verdict is limited to arithmetic and internal consistency of the printed material. It does not judge the causal interpretation of the associations, the validity of the claims data, or the choice of covariates.
