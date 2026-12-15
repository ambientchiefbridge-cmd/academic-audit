# Audit Report: Healthcare providers' beliefs about the health effects of nicotine and electronic cigarettes.

- Work ID: `psyc-pmc13229302`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0330962`
- PMCID: `PMC13229302`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13229302` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13229302&retmode=xml` (SHA-256: `b9597be6e26b091ba4a632c9e9277f7ace43de69db97a0f232f8a60c732c7283`)

The target is a questionnaire study published in 2026. It reports responses from 598 healthcare providers and medical trainees at one academic medical center, collected by email and printed flyer. Participants rated beliefs about the harms of nicotine on three statements and rated e-cigarettes against combustible cigarettes. The main text carries one table (Table 1, baseline characteristics) and four odds ratios with 95% confidence intervals, printed in the abstract and repeated in the Results. The Methods state that a logistic regression was fit, but no coefficient table or p-value is printed. The PMC record lists no supplement. The two figures were not used, and no value in this report was read from a figure image. The authors state that the data are deposited on Scholarsphere; that repository was not accessed.

## Audited Claims & Verbatim Quotes

The following passages were located with `desk.py quote` and anchor the checks below.

- Table 1, provider type: "Physicians/NPs/PAs 232 (38.7) Students 165 (27.6) Registered nurses 146 (24.4) Respiratory therapists 55 (9.2)".
- Table 1, smoking status: "Current smokers 15 (2.6) Former smokers 84 (14.0) Never smokers 499 (83.4)".
- Results, sex and age denominators: "75.8% (n = 447/590) were female", with the same paragraph opening "Of 598 respondents".
- Abstract, odds ratios: "OR=2.11, 95% CI 1.32-3.37", "OR=1.88, 95% CI 1.20-2.94", "OR=1.39, 95% CI 1.03-1.88", "OR=1.62, 95% CI 1.23-2.13".
- Methods: "Means and frequencies were tabulated, and logistic regression identified variables associated with believing e-cigarettes to be less harmful than combustible cigarettes."

The audited claims are that the Table 1 counts reconcile to the stated sample of 598 with their printed percentages, and that each printed odds ratio sits at the midpoint of its confidence interval on the log scale.

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. The six rows are two count-sum reconciliations on Table 1 and four log-scale midpoint checks on the printed odds ratios.

Printed values are the counts, percentages, odds ratios, and interval bounds quoted above. Derived values are the sums, the percentages recomputed as 100 x n / 598, the log-scale midpoints computed as the square root of the lower bound times the upper bound, and the rounding bounds. A one-decimal percentage carries a bound of plus or minus 0.05 point, and a two-decimal odds ratio carries a bound of plus or minus 0.005.

Check 1, provider type. The counts 232 + 165 + 146 + 55 sum to 598, which equals the stated N. The derived percentages are 38.796, 27.592, 24.415, and 9.197, against printed values of 38.7, 27.6, 24.4, and 9.2. The printed minus derived gaps are -0.096, +0.008, -0.015, and +0.003. The physicians figure falls outside its rounding bound of [38.65, 38.75] by 0.046 point and inside the 0.2-point tolerance, so it is not counted as a finding. Verdict: REPRODUCED_CLEAN.

Check 2, smoking status. The counts 15 + 84 + 499 sum to 598. The derived percentages are 2.508, 14.047, and 83.445, against printed values of 2.6, 14.0, and 83.4. The printed minus derived gaps are +0.092, -0.047, and -0.045. The current-smoker figure falls outside its bound of [2.55, 2.65] by 0.042 point. The gap of 0.092 sits below the kernel's flag tolerance of 0.10, which is twice the half-unit, and is listed under near-threshold rows. Verdict: REPRODUCED_CLEAN.

Checks 3 to 6, odds ratios. Each printed odds ratio lies at the log-scale midpoint of its interval within rounding. The computed midpoints are 2.109 for male sex (printed 2.11, bound [2.105, 2.115]), 1.878 for student status (printed 1.88, bound [1.875, 1.885]), 1.392 for disagreement that nicotine causes cancer (printed 1.39, bound [1.385, 1.395]), and 1.619 for disagreement that nicotine causes cardiovascular disease (printed 1.62, bound [1.615, 1.625]). The log-scale asymmetry values are 0.0017, 0.0040, 0.0072, and 0.0061. The kernel flags only when that value reaches 0.35 and the intervals fail to overlap, so none approaches the flag. No p-value is printed, so no interval-versus-p decision check was run. Verdict for each: REPRODUCED_CLEAN.

Not counted. The Results percentages of 91.5, 25.9, 42.8, and 21.4 for the belief items reproduce as computed counts of 547, 155, 256, and 128 out of 598, each within 0.05 point. No counts are printed for those items, so they were not used as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sex row was not counted. Table 1 prints "Female 447 (75.8)" under a header of n=598. At 598, 447 / 598 = 74.749 percent, which differs from the printed 75.8 by 1.051 points. That gap is larger than the kernel flag tolerance of 0.10 point. The Results paragraph, however, states "75.8% (n = 447/590) were female," and 447 / 590 = 75.763 percent, inside the printed bound of [75.75, 75.85]. The denominator of 590 therefore appears in the text but not in the table. Because the denominator is stated by the paper, the mismatch disappears under a disclosed alternative and is recorded here rather than counted. The text also gives n = 589 for the mean age, which is not in the table; no age statistic was checked.

Near-threshold rows. The physicians gap of 0.096 and the current-smoker gap of 0.092 each lie below the 0.10 tolerance, by 0.004 and 0.008 respectively. Neither would flag under the kernel tolerance, but both are close. The physicians figure of 38.7 is also consistent with truncation of 38.796 rather than rounding, a printed-truncation pattern that is not counted.

Sensitivity of the odds-ratio checks. Each midpoint check is insensitive to the denominator, since it operates only on the printed odds ratio and interval. The check therefore tests arithmetic consistency of the printed triple, not the regression model.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked. Table 1 has no duplicated value tuple: each row differs in count and percentage, so no cloned-tuple finding is raised.

For the sex row, the stated alternative is a denominator of 590 with eight respondents excluded from the sex count. The paper does not state why those respondents lack a sex entry, and that reason was not determined. The 590 figure does reproduce the printed percentage.

For the provider-type and smoking-status counts, no exclusion is needed. Both sum to 598 exactly, so the denominator needs no alternative explanation.

For the odds ratios, the midpoint relation is the expected form of a Wald interval on the log scale. A match therefore confirms internal arithmetic only. It does not establish that the covariates or the model specification were those stated, because the Methods name the predictors (gender, age, previous smoking cessation training, and tobacco use) without printing the model output.

## Limitations & Scope of Verdict

The audit covers the arithmetic of the Table 1 counts and percentages, and the four odds ratios with their 95% intervals printed in the abstract. It does not test the logistic regression itself, since no coefficient table or p-value is printed. It does not test the questionnaire instrument, the belief-item distributions beyond the four percentages noted above, or the deposited dataset, which was not accessed. The figures were not used.

The verdict REPRODUCED_CLEAN means that six checks reconcile with the printed values under the tolerances named above. It does not assess the study design, the sampling frame, or the conclusions. The sex-row mismatch at a denominator of 598 is disclosed by the Results denominator of 590 and is listed here, not counted. Derived values in this report were computed from the printed values listed in the quotes section.
