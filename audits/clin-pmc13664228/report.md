# Audit Report: Quality-of-Life and Weight Loss Outcomes Following an Individualized Nutrition and Physical Activity Counseling Program in Breast Cancer Survivors: A Prospective Single-Arm Pilot Study.

- Work ID: `clin-pmc13664228`
- Track: `clinical-trials`
- DOI: `10.3390/cancers18193198`
- PMCID: `PMC13664228`
- Journal: Cancers

## Target Work & Canonical Source Anchors

- `pmc_pmc13664228` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13664228&retmode=xml` (SHA-256: `033c3a31ddeacb2209dadc7a179cabd80a5abb81616c135a02f666a2c5cd84a9`)
- `ctgov_nct04365569` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04365569` (SHA-256: `8c623edd31a5a7758565ebc51c63adbe228a5fe685259306cdd0c9a38b43d647`)

This bundle audits a prospective, single-arm pilot of an individualized nutrition and physical-activity counseling program in breast cancer survivors, run at Cleveland Clinic Florida from October 2021 to November 2023 and registered as NCT04365569. The printed text reports 78 participants enrolled, 59 reaching month 3, and 54 six-month completers. The checked sources are the PubMed Central full-text XML and the ClinicalTrials.gov record cached for this audit. The checks depend only on printed table cells, printed text and the printed caption of the participant-flow figure. The figure image itself was not read, so the flow counts come from the caption text.

## Audited Claims & Verbatim Quotes

The audit covers three groups of printed claims.

1. Table 3, the univariate logistic regression for greater than 10 percent weight loss. Three rows with numeric confidence intervals were checked for consistency between the printed odds ratio, its interval and its p-value: BMI difference, body-fat difference and FACT-B total (baseline-adjusted row). Verbatim anchors: "BMI 0.06 (0.01" and "Body Fat Composition 0.57 (0.37" and "FACT-B TOI 1.07 (0.98" (printed table cells, with the en dash normalized in the extracted text).
2. Section 3.3, the six-month weight-loss categories. The printed counts are 6, 10, 18, 5 and 15, with printed percentages 11.1, 18.5, 33.3, 9.2 and 27.8. The stated group is "among the 54 six-month completers" (printed). Verbatim anchor: "At 6 months, 6 participants (11.1%) achieved a weight loss greater than 10%".
3. Section 3.4 and Figure 2 caption, the 16 participants with greater than 5 percent weight loss (printed as 29.6 percent), and the reason counts before month 3 (n = 19) and between months 3 and 6 (n = 5). Verbatim anchors: "16 participants (29.6%) achieved", "before Month 3 (n = 19)", "between Month 3 and Month 6 (n = 5)", and "Enrollment and follow-up counts" (caption text).

The methods statement that the regression reports odds ratios with 95 percent confidence intervals is quoted as "odds ratios [ORs] with 95% confidence intervals [CIs]" and is used as the method anchor for the three odds-ratio checks. The methods do not state whether the intervals and p-values are Wald or likelihood-ratio based, and this ambiguity is carried into the Limitations.

## Deterministic Forensic Verification

Seven checks were run with the repository verifier. All seven returned REPRODUCED_CLEAN.

- chk-1, BMI difference row (printed OR 0.06, interval 0.01 to 0.53, p = 0.0107). The printed interval excludes 1 and the printed p is below 0.05, so the decision is consistent. The log-scale midpoint of the printed interval is 0.073 (derived). The verifier's asymmetry test did not flag the row. The Wald p implied by the printed central value and interval is 0.0055 (derived). Across the printed rounding bounds of the odds ratio and the two interval limits (each to two decimals), the implied Wald p ranges from 0.0014 to 0.0219 (derived), which includes the printed 0.0107.
- chk-2, body-fat difference row (printed OR 0.57, interval 0.37 to 0.86, p = 0.0082). Log-scale midpoint 0.564 (derived). Implied Wald p 0.0090 (derived); across rounding bounds 0.0066 to 0.0119 (derived), which includes the printed 0.0082.
- chk-3, FACT-B total row (printed OR 1.07, interval 0.98 to 1.16, p = 0.1181). The interval includes 1 and the printed p is above 0.05. Log-scale midpoint 1.066 (derived). Implied Wald p 0.1158 (derived); across rounding bounds 0.0750 to 0.1656 (derived), which includes the printed 0.1181.
- chk-4, six-month categories. The five printed counts 6, 10, 18, 5 and 15 sum to 54 (derived), which matches the printed completer count of 54.
- chk-5, six-month percentages over 54. Printed 11.1 (6/54 = 11.11, derived), 18.5 (10/54 = 18.52), 33.3 (18/54 = 33.33), 27.8 (15/54 = 27.78) and 29.6 (16/54 = 29.63) all agree at one decimal under half-up rounding.
- chk-6, reasons before month 3. The eight printed reason counts (4, 2, 2, 2, 2, 1, 1, 5) sum to the printed 19. Derived: 6 + 10 + 18 = 34 participants with at least 1 percent loss, which with 5 and 15 gives 54 again.
- chk-7, reasons between months 3 and 6. The printed counts 3 and 2 sum to the printed 5, and 59 minus 5 equals the printed 54 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the logic of the three odds-ratio checks. A printed central value and interval imply a Wald p-value on the log scale. The printed p-value is compatible with that implied value only when the rounding of the three printed numbers is allowed to move. For the BMI row, the central value alone implies p = 0.0055 (derived), while the printed value is 0.0107 (printed). The rounding-bound range from 0.0014 to 0.0219 contains the printed value, so the pair is compatible, but the central value alone is not the printed value. For the body-fat row the central Wald value is 0.0090 (derived) against the printed 0.0082. The reader should treat these p-values as compatible with the printed intervals under rounding and not as independently reproduced, because the methods do not state the p-value method.

Sensitivity of the six-month percentages to rounding is small. The one-decimal values all sit inside the half-up rounding interval of their exact fractions. For example 27.78 rounds to 27.8, and 29.63 rounds to 29.6 (both derived). No printed value in the checked set moves its verdict under a different rounding convention.

## Falsification Checks & Alternative Explanations

Required falsification fields for REPRODUCED_CLEAN were recorded for each check (the methods quote). No defect verdict was reached, so the defect-only falsification fields were not needed.

The following printed values were compared with their exact fractions and were not counted, because the gaps are about one tenth of a percentage point and the pattern looks like truncation rather than a count mismatch. The printed 62.9 percent of the 34 participants with at least 1 percent loss is derived as 34/54 = 62.96, which rounds to 63.0. The printed 9.2 percent for the 5 participants with less than 1 percent loss is derived as 5/54 = 9.26, which rounds to 9.3. Other printed values in the same paragraph (for example 27.8 for 15/54) match half-up rounding, so the convention is not uniform across the paper.

An alternative explanation for the terminal-digit screening lead is formatting rather than data generation. The precheck reports that 116 of 144 summary values end in the digit 0 against an expected 14.4 per digit. Many of the flagged values are medians and interquartile ranges with one significant decimal that are padded to two places, for example -1.40, 4.00 and 2.50 in Table 4. A screen that counts padding zeros as terminal digits would flag such values regardless of how the data were produced. This explanation is derived from reading Table 4 and was not verified against the underlying data, so the lead is recorded as unresolved and was not counted.

Other possible explanations for the odds-ratio checks are a likelihood-ratio p-value method, which would differ from the Wald value computed here, and a small-sample correction. The methods do not identify either. The checks therefore establish only arithmetic compatibility under the rounding bounds, not the method used.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the seven arithmetic checks listed above. It is not a verdict that the study's analysis is correct. The analysis was not re-run, no patient-level data were available, and the outcome of more than 10 percent weight loss has only 6 events among 54 completers, a sample the paper itself describes as small.

The following were not checked and are outside the verdict. The Kruskal-Wallis p-value of 0.0594 in Section 3.1 and the Wilcoxon p-values in Table 4 cannot be recomputed without patient-level data. The median and interquartile values in Tables 1, 2 and 4 cannot be recomputed from summaries. Table 3 bounds printed as less than 0.001 or greater than 999.99 (weight, HbA1c) are not numeric and were not checked. The greater-than-5-percent odds ratios quoted in Section 3.4 (for example the PHQ-9 difference, 0.78 with interval 0.63 to 0.97, p = 0.0219) do not appear in any printed table and were not checked. The Figure 2 caption reports a baseline-observation-carried-forward population of 76, which has no printed denominator to check against and was not checked. The figure images were not read.

Discrepancy seen but not counted: the Section 3.3 percentages discussed above. Consistent values that were checked by reading and are not counted as findings include the Table 4 change in weight at 6 months (-2.71 kg in both the table and the text) and the 34 participants with at least 1 percent loss, which equals the sum of the 6, 10 and 18 categories.

The scope of the verdict is the checks listed in the deterministic section, on the printed content of the cached source. It does not extend to the ClinicalTrials.gov record, the supplementary tables, or the figure images, and it does not resolve the open terminal-digit lead.
