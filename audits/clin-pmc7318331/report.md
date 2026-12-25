# Audit report: clin-pmc7318331

## Target Work & Canonical Source Anchors

The target is a 12-week, phase 2, randomized, double-blind, placebo-controlled study of tirzepatide, a once-weekly dual GIP and GLP-1 receptor agonist, in adults with type 2 diabetes (Diabetes, Obesity & Metabolism, 2020; DOI 10.1111/dom.13979; PMCID PMC7318331). The canonical source is the PMC JATS full text cached for this audit. Its three tables (Table 1, baseline characteristics; Table 2, treatment-emergent adverse events; Table 3, by-week nausea, vomiting and diarrhoea incidence) and its Results text were used. The registry record NCT03311724 was read by hand for enrollment and for the primary outcome name and time frame. It was not run through a registry kernel. The three figure images and the supplementary DOCX were not downloaded. Table 3 has no cell values in the JATS text, so its by-week values are not checked. The diagram at ![Discontinuation count mismatch](diagrams/mechanism.svg) shows the unsealed study-discontinuation disagreement described below.

## Audited Claims & Verbatim Quotes

The claims below were each tested against the printed numbers that support them.

1. Table 1, male and metformin rows: the arm percentages 46.2, 51.7, 57.1 and 82.1 (male), and 88.5, 86.2, 89.3 and 82.1 (metformin), reproduce over the arm N of 26, 29, 28 and 28.
2. Results, demographics: "The average age, HbA1c, BMI and duration of diagnosed type 2 diabetes were 57.4 years", with 8.4%, 31.9 kg/m2 and 9.1 years. Each overall value reproduces as the arm-N-weighted mean of the Table 1 arm means.
3. Table 2, adverse-event rows: counts and printed percentages over arm N, including the TEAE severity rows, which sum by arm to the printed TEAE counts.
4. Results, study-drug discontinuations: "Sixteen patients (14.4%) discontinued study drug treatment", with per-arm counts 6, 2, 6 and 2 and printed percentages 23.1, 6.9, 21.4 and 7.1. These reproduce.
5. Results, discontinuations because of adverse events: "Three patients discontinued the study because of AEs (placebo, n = 1; tirzepatide 12 mg, n = 1; tirzepatide 15 mg‐1, n = 1)." Table 2 prints the row "Discontinuations from study because of AEs" as 0 in all four arms. This pair is reported as an unsealed disagreement. The Abstract words the same count differently: "Three patients discontinued the treatment because of adverse events".
6. Efficacy estimates and confidence intervals in the Results text. These were checked by hand only, as described below.

## Deterministic Forensic Verification

Eleven checks are sealed, and all eleven reproduce. They cover 26 printed rows, each run in full. Twenty-two rows are contingency rows: two Table 1 rows, nineteen Table 2 rows, and one text row of study-drug discontinuations. Four rows are weighted-mean conservation checks on the Table 1 variables that have a printed overall value (age, HbA1c, BMI and diabetes duration). Sixty-seven printed percentages were tested. All of them equal the count over the arm N, rounded half-up to the printed decimal. The largest absolute gap between an exact value and its printed value is 0.048 percentage points, inside the half-unit of 0.05.

The four weighted means were also recomputed by hand. The arm-N-weighted age is 57.38, printed 57.4. The weighted HbA1c is 8.38, printed 8.4. The weighted BMI is 31.89, printed 31.9. The weighted diabetes duration is 9.12, printed 9.1. All four are raw baseline means with no covariate adjustment, and the paper discloses no missing data. The other Table 1 variables (weight, fasting glucose in both units, waist, and HbA1c in mmol/mol) have no overall value printed in the text, so conservation was not run on them.

Unsealed disagreement 1, study discontinuations. The Results sentence gives three patients who discontinued the study because of adverse events, one each in placebo, 12 mg and 15 mg-1. The Table 2 row with the same label gives 0 in every arm. The total of three is printed only as a word, so it cannot be bound as a numeric input. A gap of one patient in a single arm is inside the integer tolerance of the comparison. The definitions of the discontinuation terms are in an appendix that was not retrieved. No check is sealed for this pair.

Unsealed disagreement 2, fasting serum glucose in two units. Table 1 prints the placebo mean as 168.5 mg/dL and 9.7 mmol/L. At 18.02 mg/dL per mmol/L, 168.5 converts to 9.4. The other three arms convert to 9.9, 10.4 and 10.8, against printed values of 9.8, 10.4 and 10.7. The printed SDs agree across the two units. The input bindings do not convert units, so this was computed by hand and no check is sealed.

Efficacy items not sealed, with the reason for each:

- Waist circumference, TZP 15 mg-2: the printed estimate is -2.4 cm and the printed 95% CI is (-4.9, -0.2), with P = 0.065. The CI midpoint is -2.55. Each printed limit is rounded to 0.1, so the midpoint lies in [-2.60, -2.50] and the estimate in [-2.45, -2.35]; the ranges do not overlap. The printed CI also excludes zero while the printed P is 0.065. No kernel mode tests a difference CI midpoint, or a CI against P, without a standard error or t statistic, and neither is printed.
- The other efficacy estimates (HbA1c, body weight, fasting glucose, and the waist rows for the 12 mg and 15 mg-1 arms) agree with their CI midpoints within printed rounding. The kernel tests only CI containment for them, so they are not scored.
- The HbA1c arm differences implied by the printed absolute changes (-1.7, -2.0 and -1.8 against +0.2 for placebo) give -1.9, -2.2 and -2.0. These match the printed LS differences. They are hand-computed, not sealed.
- Combined nausea, vomiting or diarrhoea percentages of 57.1, 48.3, 46.4 and 11.5 match the counts 16/28, 14/29, 13/28 and 3/26. Those counts are not printed in any retrieved table, so the percentages are unverified.
- The overall TEAE percentages in the text (diarrhoea 27.0, nausea 27.0, decreased appetite 16.2, vomiting 14.4, headache 13.5) match 30, 30, 18, 16 and 15 of 111, computed by summing arm counts. These sums are derived, not printed.

Checks in the bundle: 11, all REPRODUCED_CLEAN. Three disagreements are reported without a sealed check: the study-discontinuation count, the placebo glucose mean, and the efficacy row for waist circumference, TZP 15 mg-2.

## Counterfactual Mechanism & Sensitivity Analysis

The printed text and the printed table can be reconciled in two ways. If the Results sentence means discontinuation of the study, then the labelled row would have to read 1, 1, 1 and 0. If the sentence instead means discontinuation of study drug, its per-arm counts (1, 1, 1 and 0) equal the printed row "Discontinuation of study treatment drug because of AEs", which is a derived match on printed values. The main text defines neither term. The definitions are said to be in the Supplementary Appendix, which was not retrieved. Under the second reading, the text and the row labelled as study discontinuation still disagree, so the disagreement does not depend on which reading is intended. The Abstract wording ("discontinued the treatment") supports the second reading.

For the placebo glucose mean, 9.4 mmol/L would agree with 168.5 mg/dL. The paper does not show which of the two placebo values would need to change.

The two disagreements concern a safety count and a baseline mean. The primary HbA1c analysis does not use either. No sensitivity threshold is asserted in this report.

## Falsification Checks & Alternative Explanations

For the study-discontinuation count, the most direct alternative is a labelling difference between "discontinued the study" and "discontinued study drug", discussed above. A second alternative is a rounding artefact. It does not account for the disagreement, because the largest gap between any printed percentage and its exact value is 0.048 points, and the study-discontinuation disagreement is a count difference of three against zero. A third alternative is a denominator difference. All printed arm percentages reproduce over the printed arm N. The overall percentages in the text (59.5% male and 86.5% on metformin) equal 66 and 96 of 111 when summed from the arm counts. No denominator other than the arm N is needed for the checked rows. For the glucose rows, a different conversion factor was considered. The placebo pair needs a factor between 17.3 and 17.5, and the other three arms need factors near 18.1, so no single factor fits all four arms. The table notes do not describe a different sample for either row.

The efficacy confidence intervals were tested for containment by the kernel, and for midpoint and P-value agreement by hand. One row (waist circumference, TZP 15 mg-2) disagrees with its midpoint and with its printed P. It is reported above and is not sealed. Table 3 is not checked, because its cell values are not in the cached text.

## Limitations & Scope of Verdict

The verdict covers the eleven sealed checks only. It is REPRODUCED_CLEAN because every sealed check reproduces. It does not clear the study-discontinuation count, the placebo glucose mean or the waist row, which are reported above with the printed values and the reason each was not sealed. The verdict is limited to the JATS full text in the cache, the printed tables, and the registry record read by hand. The figure images, the supplementary DOCX, the Supplementary Appendix, and the Table 3 cell values were not downloaded, so any claim resting on them is unchecked. The efficacy confidence intervals were tested only for containment by the kernel. Their midpoint and P-value agreement was checked by hand, and one disagreement is reported without a sealed check.
