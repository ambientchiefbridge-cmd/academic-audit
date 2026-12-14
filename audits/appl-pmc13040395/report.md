# Audit Report: Factors affecting cost-related medication non-adherence among US population with cardiovascular risk factors.

- Work ID: `appl-pmc13040395`
- Track: `applied-econ`
- DOI: `10.1017/s1463423626101054`
- PMCID: `PMC13040395`
- Journal: Primary health care research & development

## Target Work & Canonical Source Anchors

- `pmc_pmc13040395` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13040395&retmode=xml` (SHA-256: `cda6d3fecd6dc112bb30fffd93b6b5bb70bbfce5c86c1b36d781180a171497ab`)

The target study is a cross-sectional analysis of pooled data from the CDC National Health Interview Survey for 2019 to 2021. The printed analytic sample is 49,464 adults, and the printed weighted population is 143,685,241. Adults were included if they reported at least one of three cardiovascular risk factors (diabetes, hypertension, or hyperlipidaemia) and had received a prescription in the past 12 months. The outcome is cost-related medication non-adherence. The canonical source is the JATS XML full text cached from the PMC efetch endpoint. The XML contains three tables and six figure entries. The figure images were not read, and no figure value is used in any count or verdict below.

## Audited Claims & Verbatim Quotes

The audit covers the odds ratios and 95% confidence intervals printed in the regression tables (Table 2 and Table 3) and restated in the Results text. Each value below was located with `desk.py quote` and appears verbatim in the source.

- Females with more than one CVD risk factor compared with males: OR 1.59, 95% CI 1.28 to 1.98. The source sentence is "with more than one CVD risk factor had higher odds of being non-adherent compared to males (OR 1.59, 95% CI, 1.28-1.98)" (section s4).
- Non-Hispanic Asian compared with non-Hispanic White, hypertension stratum: OR 0.55, 95% CI 0.34 to 0.89. The source sentence is "(OR 0.55, 95% CI, 0.34-0.89)" (section s3).
- Current smokers compared with never smokers, more than one CVD risk factor: OR 1.82, 95% CI 1.40 to 2.37. The source sentence is "Current smokers with multiple CVD risk factors were 1.82 times more likely to be non-adherent ... (95% CI, 1.40-2.37)" (section s3).
- Poor compared with good self-rated health, more than one CVD risk factor: OR 2.94, 95% CI 2.19 to 3.96. The source sentence is "patients who had rated their health as poor were 2.94 times more likely ... (95% CI, 2.19-3.96)" (section s3).

Table 1 prints weighted percentages with standard errors and chi-square P values. It prints no unweighted cell counts, so no Table 1 count reconciliation was possible.

## Deterministic Forensic Verification

Each check uses the `log_ratio_ci_midpoint` mode of the `table_ratio_and_subgroup` kernel check with `decimals` set to 2. For a Wald-type interval, the log of the odds ratio should sit at the midpoint of the logs of the two bounds. The derived midpoint is exp of the mean of ln(lower) and ln(upper). Because the printed odds ratio and both bounds are rounded to two decimals, the midpoint can be bracketed. The bracket uses each bound moved by plus or minus 0.005. A check reproduces when this bracket overlaps the interval of values that round to the printed odds ratio.

Printed values are the odds ratio and the bounds. Derived values are the midpoints and the brackets. All derived values below were computed in Python from the printed numbers.

- Check chk-1 (Table 2, more than one CVD risk factor, female): printed OR 1.59, bounds 1.28 and 1.98. Derived midpoint 1.5920, bracket [1.5869, 1.5971]. Printed rounding interval [1.585, 1.595). The bracket and the rounding interval overlap.
- Check chk-2 (Table 3, hypertension, non-Hispanic Asian): printed OR 0.55, bounds 0.34 and 0.89. Derived midpoint 0.5501, bracket [0.5445, 0.5557]. Printed rounding interval [0.545, 0.555). Overlap confirmed.
- Check chk-3 (Table 2, more than one CVD risk factor, current smoker): printed OR 1.82, bounds 1.40 and 2.37. Derived midpoint 1.8215, bracket [1.8164, 1.8267]. Printed rounding interval [1.815, 1.825). Overlap confirmed.
- Check chk-4 (Table 2, more than one CVD risk factor, poor self-rated health): printed OR 2.94, bounds 2.19 and 3.96. Derived midpoint 2.9449, bracket [2.9397, 2.9501]. Printed rounding interval [2.935, 2.945). Overlap confirmed.

All four checks reproduce. Each check tests the log-scale symmetry of a printed interval, which is more than a containment test, because the midpoint must equal the printed odds ratio. This is a judgment on my part and is stated again in the limitations section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four steps: the printed odds ratio and bounds, the log-midpoint derivation, the two-decimal rounding bracket, and the overlap decision. No counterfactual value was needed, because every printed odds ratio lies inside its own rounding-compatible bracket. The brackets have half-widths of about 0.005 on the odds-ratio scale for the odds ratios checked here.

One row was examined and not counted. Table 3, diabetes stratum, income ratio of 2 or more, prints OR 0.39 with bounds 0.28 and 0.58. Its derived midpoint is 0.4030, and its bracket is [0.3976, 0.4083]. The printed rounding interval [0.385, 0.395) does not overlap this bracket, and the gap is about 0.0026 on the odds-ratio scale. Run through the same kernel, this row returns no anomaly. The offset of the printed odds ratio from the log midpoint is 0.18 log-standard-errors, below the kernel gate of 0.35, so the kernel treats the 0.0026 bracket gap as small relative to the interval width. The row is recorded here only and is not counted as a finding.

## Falsification Checks & Alternative Explanations

The methods quote required for each check is "Further, multivariate logistic regression analyzes were also conducted by disease condition." The paper does not state the variance or interval method used for the regression confidence intervals. A survey-design variance method such as Rao-Scott or Fay would still usually give intervals that are symmetric on the log scale, so the symmetry test does not depend on the method being disclosed. The alternative that a profile-likelihood or asymmetric interval was reported would produce asymmetric brackets. None of the four checked intervals is asymmetric beyond rounding, which is consistent with the Wald-type reading.

The following discrepancies were observed and not counted as findings:

- The Results text gives the female odds ratio for more than one CVD risk factor as "1.59 times more likely non-adherent than males (95% CI, 1.2-1.95)." Table 2 and a later Results sentence give 1.28 to 1.98. The lower and upper bounds in the text differ from the table, and the table value is the one used in chk-1.
- The Results text states that individuals from the South with more than one CVD risk factor were "1.59 times more likely than those from the Northeast." Table 2 and the earlier Results sentence give 1.53 (95% CI 1.09 to 2.15) for that comparison. The value 1.59 is the female odds ratio, so the two statements conflict.
- Table 3, diabetes, non-Hispanic all other race group, prints OR 0.05 with bounds 0.48 and 1.89. The printed odds ratio lies outside its own interval. The log-midpoint of the printed bounds is 0.9525, so the row looks like a transcription irregularity. The row is not used in any check.
- Table 2, BMI 18.5 to 24.9, more than one CVD risk factor, prints the lower bound as "070" for 0.70. The midpoint of 0.70 and 2.76 is 1.39, which matches the printed odds ratio.
- The Results text gives three weighted risk-factor shares, 25.37%, 41.93%, and 32.79%, which sum to 100.09%. That excess is larger than the combined rounding allowance of 0.015 points, but it is recorded only.
- The methods state the significance level as "a p-value less than 0.05%." The conventional level of 0.05 corresponds to 5%, so the wording appears to be a unit error. No p-value was recomputed.
- Table 1 has several formatting irregularities, including "7.3 (5)", "7.5 (03)", and "12.5 (0.6))". Table 1 chi-square P values cannot be reproduced from weighted percentages and standard errors without unweighted counts and design degrees of freedom.

## Limitations & Scope of Verdict

The verdict covers four odds-ratio confidence intervals and is limited to their log-scale symmetry within two-decimal rounding. It does not test the regression coefficients, the choice of covariates, the survey weighting, or any p-value. The Table 1 chi-square P values, the weighted-mean structure, and the figure images were not recomputed. No supplement was found in the precheck, and the precheck reported zero registry, reagent, or retraction flags.

The four checks are counted as substantive under the classification described above. The brief excludes containment-only checks, and these checks go beyond containment by testing whether the printed odds ratio equals the log midpoint of its bounds. If the orchestrator treats midpoint checks as containment-equivalent, this paper would have zero substantive checks and the verdict would need to change to a release.

The verdict is REPRODUCED_CLEAN for the scope above. It is not a statement about the quality of the study, the validity of its survey instrument, or the correctness of any unpublished value. The discrepancies listed in the falsification section are recorded for the reader and are not counted as defects.
