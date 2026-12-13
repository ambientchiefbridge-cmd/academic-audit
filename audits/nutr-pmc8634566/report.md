# Audit Report: Abdominal adipose tissue radiodensity is associated with survival after colorectal cancer.

- Work ID: `nutr-pmc8634566`
- Track: `nutrition-epi`
- DOI: `10.1093/ajcn/nqab285`
- PMCID: `PMC8634566`
- Journal: The American Journal of Clinical Nutrition (2021)

## Target Work & Canonical Source Anchors

The target is a retrospective cohort analysis from the Colorectal Cancer Sarcopenia and Near-Term Survival (C-SCANS) cohort, drawn from Kaiser Permanente Northern California. It includes patients diagnosed with stage I to III colorectal cancer between 2006 and 2011 who had a surgical resection. The authors measured visceral adipose tissue (VAT) and subcutaneous adipose tissue (SAT) radiodensity in Hounsfield units (HU) on a single CT slice at the third lumbar vertebra, related baseline radiodensity to all-cause and colorectal cancer-specific mortality, and examined changes in radiodensity between diagnostic and follow-up CT images in a subset of 1,775 patients.

The canonical source is the PubMed Central JATS XML for PMC8634566, held in the repository cache as `PMC8634566_fullText.xml`. The XML carries three tables and two figures. Table 1 gives baseline characteristics by VAT radiodensity category (n = 3,023). Table 2 gives hazard ratios (HRs) for baseline radiodensity. Table 3 gives HRs for changes in radiodensity in the follow-up subset (n = 1,775). The figures are restricted cubic spline plots and were not used for any number. The supplementary tables, the analysis code and the patient-level data were not available, so every check uses printed values only.

The cohort flow in the Methods begins with 4,465 resected patients and ends with 3,262 patients with an abdominal or pelvic CT, a valid weight and readable images, and then 3,023 after 239 patients with unassessable radiodensity are removed. The metadata bundle records no received, accepted or published dates for this article, so no timeline check was run.

## Audited Claims & Verbatim Quotes

Six checks were run. Each quote below was extracted and verified with the repository quote tool.

- Table 1 BMI and visceral adipose area rows: "kg/m 2 , mean (SD) 27.6 (5.3) 30.5 (4.6) 28.2 (5.0) 22.6 (3.8)" and "VAT area, cm 2 , mean (SD) 152.4 (107.4) 269.0 (103.9) 156.0 (91.5) 40.0 (45.7)". These supply the group means and SDs for the two subgroup checks.
- Table 1 stage row: "Stage, n (%) I 917 (30.3%) 159 (39.4%) 626 (29.4%) 132 (27.1%) II 945 (31.3%) 119 (29.5%) 666 (31.2%) 160 (32.9%)", with stage III completing the 3 by 3 table.
- Table 2 VAT row: "VAT radiodensity, per SD (8 HU) 1.21 (1.11-1.32) <0.0001".
- Table 3 SAT row: "Increase > 1 SD 165/93 1.88 (1.48-2.40) <0.0001".
- Methods, verified: "The C-SCANS study excluded patients who did not have an abdominal or pelvic CT image" and "resulting in a sample of 3262 patients".

Text values were also tested: the 428, 395 and 952 patients with weight change categories, the 1,775 subset size, and the event counts in Table 3.

## Deterministic Forensic Verification

Subgroup mean and SD checks. Using the three VAT radiodensity groups as subgroups (n = 404, 2,132 and 487), the n-weighted mean of the printed BMI group means is 27.605 (rounding corners 27.555 to 27.655), matching the printed overall 27.6. The pooled sample SD implied by the group means and SDs lies between 5.248 and 5.369 across rounding corners, which contains the printed 5.3. For VAT area, the weighted mean is 152.414 (corners 152.364 to 152.464), matching 152.4, and the implied pooled SD range of 107.377 to 107.490 contains the printed 107.4.

Hazard ratio CI-midpoint checks. For the overall-mortality HR per SD of VAT radiodensity (1.21, CI 1.11 to 1.32), the geometric midpoint is 1.2105 and the rounding corners give a log-scale offset between -0.0087 and +0.0079, which contains zero. For the SAT increase versus no change (1.88, CI 1.48 to 2.40), the midpoint is 1.8847 and the corners give -0.0079 to +0.0029, which also contains zero. The Wald z values derived from the printed intervals are 4.31 and 5.12, consistent with the printed P values.

Stage by radiodensity contingency. The 3 by 3 table of stage counts within VAT groups has row totals 404, 2,132 and 487 and column totals 917, 945 and 1,161, which sum to 3,023. All nine within-group percentages reproduce at one decimal: 39.4, 29.5 and 31.2 (low); 29.4, 31.2 and 39.4 (within); and 27.1, 32.9 and 40.0 (high).

Cohort flow. The counts 693, 411, 99, 239 and 3,023 sum exactly to 4,465. The arithmetic 4,465 minus 693, 411 and 99 leaves 3,262, and 3,262 minus 239 leaves 3,023, matching the Table 1 n.

Subset arithmetic, derived and not counted as checks. The Table 3 subset of 1,775 patients is consistent across exposures. Each VAT row set sums to 1,775 patients, and so does each SAT row set. Both exposure sets report 603 overall deaths and 370 colorectal deaths, which must be equal for the same patients. The text weight-change counts 428, 395 and 952 sum to 1,775, and their shares (24.1%, 22.3% and 53.6%) agree with the printed integer percentages 24, 22 and 54.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed quantities are reproducible within rounding, so no counterfactual value is needed to reproduce a checked number. The sensitivity to rounding is small: the largest log-scale deviation across the two HR checks is 0.0087, and the subgroup mean checks have margins of about 0.05 for BMI and VAT area.

Several reported P values were compared with Wald values from the printed intervals. None changes its significance decision, so none was counted. The VAT increase overall HR of 1.53 (CI 1.23 to 1.90) carries a printed P of 0.002, while the interval implies about 0.0001. The CRC-specific SAT decrease HR of 1.36 (CI 1.00 to 1.86) carries a printed P of 0.05 and a derived value of 0.052 at the printed interval. Across the rounding corners of that interval the derived value ranges from about 0.047 to 0.058, so the printed value is within rounding and the borderline significance is not a finding.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted, each with its reason:

1. Table 3, VAT increase, overall mortality: printed P 0.002 against about 0.0001 derived from the printed CI. Both values are below 0.05, so the decision is unchanged and the mismatch is not counted.
2. Table 3, SAT decrease, colorectal mortality: printed P 0.05 against about 0.052 derived, with rounding corners from about 0.047 to 0.058. The interval lower bound of 1.00 sits on the threshold, so the printed value is consistent with rounding and is recorded as borderline.
3. Table 3 formatting: the SAT no-change row is printed "1426/ 435" and "1.00- 1.86" has an irregular space. Typesetting only, not counted.
4. Table 3 exposure rows for the SAT no-change group are shown as REF, so no HR could be checked for that reference category.

Alternative explanations were considered. Rounding of printed means and SDs could hide small mismatches, so the checks used rounding bounds rather than point values. The paper does not describe survey or inverse-probability weights for Table 1, so the subgroup checks treat the printed n values as the basis for the means and SDs. The P value differences above are most plausibly due to a model-based (score or likelihood-ratio) test or a different variance estimator, which the paper does not specify; the audit cannot distinguish these.

## Limitations & Scope of Verdict

The verdict covers six deterministic checks: two subgroup mean and SD checks on Table 1, two hazard-ratio CI-midpoint checks on Table 2 and Table 3, one stage-by-radiodensity contingency check on Table 1, and one cohort-flow arithmetic check. It does not reproduce the survival model that produced the HRs (the paper does not name its estimator in the extracted text), the covariate adjustments, any proportional hazards assumption, the restricted cubic spline fits or the nonlinearity test, because no patient-level data or model output beyond the printed HRs was available. The printed P values were compared only with Wald values implied by the printed intervals.

The verdict does not evaluate the measurement of radiodensity, the inter-rater reliability (2.7% and 1.1% as printed), the contrast-enhanced CT subset, the exclusion of patients with high BMI from images, or the causal interpretation the authors draw. The statement that radiodensity change has prognostic importance independent of weight change is not tested here.

No figure values were read. Quotes were drawn from the JATS XML, which may differ in typesetting from the published PDF. The verdict is REPRODUCED_CLEAN only for the six checks listed in proof.json.
