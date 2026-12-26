# Audit Report: Serum Vitamin D Concentration ≥75 nmol/L Is Related to Decreased Cardiometabolic and Inflammatory Biomarkers, Metabolic Syndrome, and Diabetes; and Increased Cardiorespiratory Fitness in US Adults.

- Work ID: `nutr-pmc7146199`
- Track: `nutrition-epi`
- DOI: `10.3390/nu12030730`
- PMCID: `PMC7146199`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a 2020 article in Nutrients (DOI 10.3390/nu12030730; PMCID PMC7146199). It reports cross-sectional associations between serum 25-hydroxyvitamin D [25(OH)D] and metabolic syndrome (MetS), diabetes, cardiometabolic biomarkers and cardiorespiratory fitness, using NHANES 2001 to 2006 data for US adults and four clinical cut-points (<30, 30 to <50, 50 to <75 and ≥75 nmol/L).

The canonical source is the JATS XML full text, `pmc_pmc7146199`, retrieved from the NCBI E-utilities efetch endpoint. Its SHA-256 is `31af8dc270f6d4721e4ff2df725aa935bc4fe952eb029c1757b0a1583a8efef4`, as recorded in the source snapshot. The XML contains four tables: Table 1 (population characteristics by sex), Table 2 (MetS odds by 25(OH)D category), Table 3 (diabetes odds by 25(OH)D category) and Table 4 (adjusted cardiometabolic biomarker means by category). No supplementary files were identified in the precheck, and none were retrieved. Figure images were not read. Every number in this report is printed in the article text or tables, or derived from printed numbers as described below.

## Audited Claims & Verbatim Quotes

The audit covers the odds ratios in Tables 2 and 3, the adjusted odds ratios quoted in the Results text, and the prevalence and sample-size statements in the abstract and Results.

The Results text (section 3.2) reads: "the odds of having MetS in subjects with serum 25(OH)D concentration <30 nmol/L is approximately 3 times higher (OR: 2.98; 95% CI: 2.98, 2.65; p for trend < 0.0001)". The printed Table 2 multivariable adjusted row for the same comparison reads "2.98 (2.14, 4.16)". The text interval therefore differs from the table interval in both limits.

The Results text for diabetes reads "(OR: 1.7; 95% CI: 1.19, 2.43; p -trend <0.008)". The printed Table 3 multivariable adjusted row reads "1.70 (1.19, 2.43)" for the same comparison, so these agree.

The abstract gives MetS prevalences of 21.6% (≥75 nmol/L) and 45.5% (<30 nmol/L), and diabetes prevalences of 4.1% and 11.6%. These match the printed prevalence rows of Tables 2 and 3. Those prevalences are survey-weighted, as described under the verification results.

## Deterministic Forensic Verification

Rows run: fifteen. Twelve odds ratios from Tables 2 and 3 (three non-referent categories, unadjusted and multivariable adjusted, in each table) were tested with the `log_ratio_ci_midpoint` mode, at two decimals, 95% level, with the symmetric log-scale method. Each printed OR should equal the square root of the product of its two printed limits, within the rounding bounds. All twelve pass. Derived log-scale midpoints: Table 2 unadjusted 3.0295, 2.5891 and 1.9155; Table 2 adjusted 2.9837, 2.8427 and 1.7854; Table 3 unadjusted 2.8741, 2.2836 and 1.4728; Table 3 adjusted 1.7005, 1.6285 and 1.3342. For each row, the midpoint range over the half-unit bounds of the three printed values overlaps the half-unit interval of the printed OR.

Three text-against-table pairs were tested with `claim_consistency` in matched mode. The diabetes pair (text 1.7, CI 1.19 to 2.43; Table 3 1.70, CI 1.19 to 2.43) passes with zero difference. The MetS pair (text 2.98, CI 2.98 to 2.65; Table 2 2.98, CI 2.14 to 4.16) fails on both limits. The text lower limit differs from the table lower limit by 0.84, and the text upper limit differs from the table upper limit by 1.51 (both derived). The tolerance for each limit is 0.01, from the two half units. The text interval is also not a valid interval, because its upper limit (2.65) is below its lower limit (2.98). This is recorded as a finding, FINDING_CONFIRMED, with headline impact stated as not affecting the headline.

The third pair is the weighted population of the MetS sample. The Methods state that "the final analytic sample was 8241, yielding the weighted population size of 1,214,884,618", and the Table 2 footnote prints "Weighted n = 124,884,618". The two differ by 1,090,000,000 (derived), and one extra digit in the text accounts for the whole difference. This is sealed as a second finding. The matching pair for diabetes, 182,793,002, is the same in the Methods and in Table 3.

Sample-size sums were recomputed by hand. The participant exclusions listed in the Methods also add up: 13,642 less 5,401 is 8241, and 13,642 less 1,448 is 12,194 (derived). The Table 2 sample sizes sum to 8241 (1311 + 2570 + 3068 + 1292), which matches the n printed in the caption and in Table 1. The Table 3 sample sizes sum to 12194 (1970 + 3816 + 4591 + 1817), which matches the caption. The MetS case counts sum to 3226 and the diabetes case counts sum to 1220; neither sum has a printed total to compare against, so these are not substantive checks.

Table 2 and Table 3 prevalences were tested against the printed unweighted counts and could not be reproduced. For example, 621 cases of 1311 gives 47.4%, but the printed prevalence is 45.5%. The table footnotes state that the n values are weighted to 124,884,618 (Table 2) and 182,793,002 (Table 3), so the printed prevalences are survey-weighted and are not reproducible from the printed counts. These rows were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The interval finding depends only on the printed numbers in the Results sentence and in Table 2. If the Results sentence repeated the Table 2 interval, the lower limit would be 2.14 and the upper limit 4.16, and the sentence would agree with the table within the rounding tolerance. Under the printed text values, the interval cannot be a valid 95% interval around 2.98, because its upper limit lies below the estimate.

Benign alternatives were re-run through the same matched comparison. The unadjusted Table 2 interval for this comparison is (2.39, 3.84), and it fails on both limits (lower differs by 0.59 and upper by 1.19, derived). The adjusted intervals for the other two cut-points, (2.22, 3.64) and (1.38, 2.31), also fail (lower differs by 0.76 and 1.60, upper by 1.00 and 0.34, derived). No printed interval in Tables 2 or 3 gives (2.98, 2.65) within rounding, so the difference is not explained by a second printed model.

The sensitivity of the odds-ratio midpoint rows to rounding is small: across the printed limit bounds, each midpoint moves by about 0.005 in either direction. No odds ratio row is flagged, so no sensitivity threshold is asserted.

## Falsification Checks & Alternative Explanations

For the twelve odds-ratio rows, the methods quote used is "Multivariable adjusted odds ratios (OR) and 95% confidence intervals (CI) were determined", which states that the intervals are the usual confidence intervals of the logistic model. The midpoint check assumes a symmetric interval on the log scale, which is the default for Wald intervals. The paper does not state an asymmetric method, so the assumption is not contradicted.

For the MetS finding, the alternatives considered were: a transcription error in one limit only; a different model; and a different comparison. A one-limit transcription error does not explain the result, because both limits differ. A different model is ruled out by the printed table, which lists only the unadjusted and the multivariable adjusted intervals. A different comparison is ruled out by the matched context, which names the same referent and cut-point. The matched context keys were set identically on both sides for endpoint, arm, time, population, adjustment, scale and unit.

For the weighted-population finding, a different sample was considered. The larger diabetes sample has a printed weighted size of 182,793,002, so a smaller sample cannot represent more than a billion people. The footnote value gives about 15,154 people per participant and the diabetes sample about 14,990 (derived), which agree closely.

Items not sealed, with the reason for each. The Discussion says that people at ≥75 nmol/L have "≈16.8% less C-reactive protein" than those at <30 nmol/L. Table 4 prints 190 and 222, which is 14.4% less, or 16.8% more when the higher vitamin D group is the base (derived). No check type tests a percent change between two table cells, so this is reported here only. The Table 2 and Table 3 prevalences are survey-weighted and cannot be reproduced from the printed unweighted counts. The Table 1 p values for sex comparisons use log-transformed geometric means whose log-scale standard errors and test degrees of freedom are not printed, so they cannot be recomputed. The precheck flagged a baseline Carlisle lead on Table 1: this lead is not applicable, because Table 1 compares men and women in an observational survey and does not describe randomized allocation, so the Carlisle distribution is not a valid baseline. The adjusted 50 to <75 nmol/L odds ratio in Table 2, 1.78 (1.38, 2.31), has a midpoint of 1.7854 with a rounding range of 1.7803 to 1.7906, and was sealed as a pass. The Table 3 adjusted odds ratio for 50 to <75 nmol/L is printed as 1.33 with a lower limit of 1.00; the printed lower limit sits within rounding of 1, and no per-category p value is printed, so the significance marker is not tested here. The abstract gives "p < 0.0002" for glycated hemoglobin, and Table 4 prints 0.0002. The abstract gives "p = 0.0001" for HOMA-IR, and Table 4 prints <0.0001. In both cases the numeric value is the same and only the sign differs, so the values agree to the printed precision and no check type tests the sign.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on two matched comparisons: the Results 3.2 sentence on the multivariable adjusted MetS odds ratio against Table 2, and the Methods weighted population against the Table 2 footnote. Its headline impact is recorded as not affecting the headline, because the table values are internally consistent and the headline prevalence results are not changed by either misprint.

The verdict does not test the survey-weighted prevalences, the Table 1 p values, the Table 4 means, or the cumulative logistic models behind the trend p values. It does not test the NHANES data themselves, which were not retrieved. The inventory records each of these as untested or unavailable, with the reason.

Counts reported: fifteen checks were run and sealed, twelve odds-ratio midpoint checks and three matched text-against-table checks. Two of the matched checks are discrepancies and are the basis of the verdict. Thirteen checks pass: the twelve odds-ratio midpoint rows and the diabetes text-against-table pair.
