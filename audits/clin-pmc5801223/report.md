# Audit Report: Ertugliflozin in Patients with Stage 3 Chronic Kidney Disease and Type 2 Diabetes Mellitus: The VERTIS RENAL Randomized Study.

- Work ID: `clin-pmc5801223`
- Track: `clinical-trials`
- DOI: `10.1007/s13300-017-0337-5`
- PMCID: `PMC5801223`
- Journal: Diabetes therapy : research, treatment and education of diabetes and related disorders

## Target Work & Canonical Source Anchors

The target is the VERTIS RENAL randomized, double-blind, placebo-controlled phase 3 trial (NCT01986855) of ertugliflozin 5 mg and 15 mg once daily in adults with type 2 diabetes and stage 3 chronic kidney disease. The primary endpoint was change in glycated hemoglobin (A1C) at week 26. Two canonical sources were retrieved and hashed for this bundle:

- `pmc_pmc5801223` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5801223&retmode=xml` (SHA-256: `670897491f08fc790ebea8fffa089520cc778f485bfaab56cb7f0abcfe424a6b`)
- `ctgov_nct01986855` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01986855` (SHA-256: `c58e823a211004f874a86e98a9711921ad51bfdae59d7e6850fda192049fa0d3`)

The printed sample is 468 randomized patients and 467 treated patients, split 154 placebo, 158 ertugliflozin 5 mg, and 155 ertugliflozin 15 mg in the overall cohort (Table 1). The editorial record gives a received date of 2017-10-06 and a published date of 2017-11-20. No accepted date is printed. The post-hoc analysis reported in the paper found that about 17 percent of patients in each arm had metformin in retained samples, which the audit treats as context only.

## Audited Claims & Verbatim Quotes

The audit targets the count and percentage rows of Tables 1 and 4, the three adverse-event P values given in the Table 4 footnotes, and the week-52 fasting plasma glucose rows of Table 3. Quotes were extracted with `desk.py quote` and are stored verbatim in `proof.json`.

1. Table 1, male sex by arm: "Male, n (%) 72 (46.8) 84 (53.2) 75 (48.4) 231 (49.5)".
2. Table 4, any adverse event at week 26: "Any AEs (IR) 106 (68.8) 113 (71.5) 93 (60.0)".
3. Table 4 footnote, urinary tract infection at week 52, 5 mg versus placebo: "0.011 versus placebo".
4. Table 4 footnote, hypovolemia at week 26, 5 mg versus placebo: "0.008 versus placebo".
5. Table 4 footnote, hypovolemia at week 52, 5 mg versus placebo: "0.035 versus placebo".
6. Table 3, fasting plasma glucose at week 52, least squares (LS) mean row: "- 6.5 (- 17.3, - 4.4)" for the 5 mg arm (noted, not counted).
7. Table 3, fasting plasma glucose at week 52, difference from placebo for the 5 mg arm, printed in the table cell as "7.1 (- 8.0, 22.2)" (context only).

The Methods state that a longitudinal data analysis model "was used to evaluate continuous endpoints", and that P values and 95% confidence intervals for between-group differences in pre-specified endpoints were computed with the Miettinen and Nurminen method. The Methods do not name the test behind the adverse-event P values in Table 4.

## Deterministic Forensic Verification

Five checks were run and all five returned `REPRODUCED_CLEAN`.

- Checks 1 and 2 (`contingency`, percentage feasibility): the male counts and the any-adverse-event counts for the three arms were entered as 2x2 tables built from printed counts, using the printed group sizes as row totals. Recomputed percentages were 46.75, 53.16, and 48.39 for male sex (printed 46.8, 53.2, and 48.4), and 68.83, 71.52, and 60.00 for any adverse event (printed 68.8, 71.5, and 60.0). Each rounds to its printed value.
- Checks 3 to 5 (`contingency`, P value reproduction): each footnoted P value was compared with the chi-square, Yates-corrected chi-square, and Fisher exact P values for the corresponding 2x2 table, using the Table 4 counts (urinary tract infection at week 52, 22 of 154 placebo and 9 of 158 for 5 mg; hypovolemia at week 26, 0 of 154 and 7 of 158; hypovolemia at week 52, 1 of 154 and 7 of 158). The uncorrected Pearson chi-square reproduced all three printed values at three decimals: 0.01122 (printed 0.011), 0.00825 (printed 0.008), and 0.03464 (printed 0.035). The Yates and Fisher values did not match at three decimals.

Table 3 intervals were also inspected for whether each printed estimate sits at the centre of its printed interval. The week-52 5 mg fasting plasma glucose LS mean, printed as -6.5 (-17.3, -4.4), is not centred: the interval midpoint is -10.85 (derived). This row is not counted as a check, for the reasons below. The adjacent week-52 5 mg difference is printed in the table cell as 7.1 (-8.0, 22.2); its midpoint is 7.1 (derived), and the printed arm LS means give -6.5 minus -13.5 = +7.0 (derived), so that row is consistent. An earlier draft of this bundle read the placebo column's dash as a minus sign on that difference; the table cell itself carries no minus sign.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts and footnoted P values through the deterministic checks to the verdict. Printed values are numbers that appear in the paper. Derived values are arithmetic on printed values. No value was read from a figure image.

For the percentage checks, every recomputed value lies within the 0.05 half-step of one-decimal rounding of its printed value, so the result does not depend on the rounding convention. For the P value checks, the uncorrected chi-square values lie inside the rounding interval of each printed value, while the Yates and Fisher values fall outside, so the reproduction depends on the test variant; the Methods do not name the test, and the match is a computed observation only.

For the noted glucose row, a symmetric interval around -6.5 with the printed width would run from about -12.98 to -0.02 (derived). If the printed upper limit were +4.4 rather than -4.4, the interval midpoint would be -6.45, which is centred within rounding. A single dropped or added minus sign is therefore enough to explain the row.

## Falsification Checks & Alternative Explanations

The clean checks carry the required `methods_quote` field, which quotes the statements that 468 patients were randomized and 467 treated and that safety analyses included all randomized treated patients.

The week-52 glucose row was first recorded as an interval impossibility and was then reviewed against the alternatives. Rounding does not explain a 4.35-unit offset. An asymmetric interval method is not described for single-arm LS means. The simplest explanation is a typo-level sign slip on the printed upper bound, since changing one minus sign restores centring and every other Table 2 and Table 3 interval inspected is centred within rounding. Because that benign explanation cannot be excluded and the supplement was not retrieved, the row does not support a defect verdict and is reported only as a noted discrepancy.

The difference row that an earlier draft flagged is not discrepant: its printed value is +7.1, and it agrees with both its interval and the arm-level means.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on five checks: two count-and-percentage reconstructions and three P-value reconstructions from printed counts. The patient-level data are not part of this bundle, so no efficacy P value or interval from the Miettinen and Nurminen method or the longitudinal model was recomputed. Table 2 and Table 3 intervals were inspected only for centring and not for width or P value.

The electronic supplementary material was not retrieved, and no figure image was read. The precheck recorded that the trial registration date (2013-11-12) falls 20 days before the trial start date (2013-12-02); that is a date difference only and is not counted.

Two items were seen but not counted. The week-52 5 mg glucose LS mean interval is off-centre in a way a single sign slip explains. The week-26 body-weight difference for the 15 mg arm is printed as -1.8, while the difference of the printed arm values is -1.9; rounding bounds of -2.0 to -1.8 (derived) include the printed value. Other results-text values, including the stage 3B results, were not checked.
