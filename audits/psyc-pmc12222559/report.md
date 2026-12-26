# Audit Report: Impact of AI-Assisted Diagnosis on American Patients' Trust in and Intention to Seek Help From Health Care Professionals: Randomized, Web-Based Survey Experiment.

- Work ID: `psyc-pmc12222559`
- Track: `psych-behavior`
- DOI: `10.2196/66083`
- PMCID: `PMC12222559`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The target is a 2025 randomized, web-based survey experiment with a stated sample of 1762 US participants. The Methods state that 1762 participants were recruited via Prolific from June 17 to 20, 2024. The printed group sizes are 421 (no AI mentioned), 435 (explicit nonuse), 481 (moderate AI use) and 425 (extensive AI use), which sum to 1762. The canonical source is the PMC JATS full text, `pmc_pmc12222559`, retrieved from the NCBI efetch endpoint and hashed in `source_snapshot.json`. The full text contains one numbered table, Table 1 (summary statistics of outcome variables and covariates), six figures, and regression and mediation statistics printed in the Abstract and Results text. The precheck scanned no NHST statistics, so the regression statistics are checked from the printed text. Supplementary files and the Open Science Framework repository named in the Methods were not retrieved for this audit, so every statement that depends on them is marked unavailable in `proof.json`.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition in Table 1, the trust and intention regression statistics in the Abstract and Results, and the stated sample size in the Methods. The Methods sentence reads: "From June 17 to 20, 2024, we recruited 1762 participants via Prolific". The Results report the trust-as-a-professional estimate as "as a professional: β=-0.40, 95% CI -0.37 to -0.28, t 1735 =-18.54, P <.001". The Abstract gives the same estimate, beta -0.40, t 1735 =-18.54, with the interval -0.45 to -0.36. The Results give the intention-to-seek-help estimate as "β=-0.45, 95% CI -0.45 to -0.36, t 1740 =-20.81", while the Abstract gives beta -.45 with the interval -0.49 to -0.40 and the same t. Table 1 prints counts with one-decimal percentages for each block, and each block's counts are compared with the printed sample size of 1762.

## Deterministic Forensic Verification

This audit ran 16 checks. Eleven checks reproduced the printed values and five recorded discrepancies. All percentage checks used the printed sample size of 1762 as the denominator, or the printed block counts where they were the only denominator available. A printed percentage is treated as reproduced when the exact value, rounded to one decimal, falls within the half-unit tolerance of 0.05 points of the printed value. Of the 45 count and percentage pairs in Table 1, 41 were sealed: 35 in the group, age, race, income, education, partisanship and self-identity blocks (two of them, 214 and 251, are discrepancies), two in the AI use experience block (211 and 85, which pass), and four in the knowledge block (49, 358 and 138, which pass, and 476, which is a discrepancy). Four pairs (578, 555, 330 and 739) are not sealed; see the limitations section for the reason. The five discrepancies are: Independent 214 (12.2), Strong Republican 251 (14.3), A little 476 (27.1), the trust-as-a-professional interval in the Results, and the intention-to-seek-help interval in the Results. The AI use experience counts sum to 1759 and the self-reported knowledge counts sum to 1760 (derived), against 1762. These gaps are consistent with unanswered items and were not sealed.

Printed values are the counts, percentages, sample sizes, betas, interval limits, t values and degrees of freedom taken from the text. Derived values are the recomputed fractions, sums, midpoints and standard errors listed in each check's counterfactual summary. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the partisanship row Independent 214 (12.2), the exact value on 1762 is 12.145 (derived), which rounds to 12.1. For Strong Republican 251 (14.3), the value on 1762 is 14.245 (derived), which rounds to 14.2. For A little 476 (27.1), the value on 1762 is 27.015 (derived), which rounds to 27.0, and on the printed knowledge block sum of 1760 (derived) it is 27.045, which rounds to 27.0. Each gap is 0.055 to 0.085 points, above the 0.05 half-unit tolerance.

Each of the three percentage rows would reproduce on a denominator of 1759: 214 gives 12.166 (derived), 251 gives 14.269 (derived), and 476 gives 27.061 (derived). The number 1759 is not printed anywhere in the paper; it is the sum of the five AI use experience counts (derived). The check therefore records that the printed percentages are consistent with 1759 while the printed counts and the stated n are 1762. For the trust-as-a-professional interval, the printed limits -0.37 and -0.28 have midpoint -0.325 (derived), which excludes the printed estimate -0.40. The Abstract interval -0.45 to -0.36 has midpoint -0.405 (derived) and contains it. Under either interval the sign, the t value of -18.54 and the P value below .001 are unchanged, so the significance decision does not change. For the intention-to-seek-help estimate, the printed t of -20.81 implies a standard error of 0.0216 (derived) and a 95% half-width of about 0.042 (derived), which differs from the 0.045 half-width of the printed Results interval. The Abstract interval -0.49 to -0.40 has midpoint -0.445 (derived), consistent with the printed estimate.

## Falsification Checks & Alternative Explanations

The first alternative is missing data. The paper prints no missing-data note for Table 1, but the full-sample regressions print different residual degrees of freedom (1733, 1735 and 1740), which is consistent with some unanswered items. The 1759 and 1760 block totals fit that reading. They are therefore not deterministic errors, and they are listed in the inventory without a check.

The second alternative is a different denominator for the three percentage rows. The partisanship counts sum to exactly 1762, so no answer is missing from that block, and 214 and 251 do not reproduce the printed 12.2 and 14.3 on it. The knowledge counts sum to 1760, and 476 does not reproduce the printed 27.1 on 1760 or on 1762. All three rows would fit 1759, but neither block has that total, so this alternative does not clear them.

The third alternative is a different rounding convention. None of the sealed values lies on a rounding tie (12.145, 14.245, 27.015 and 41.941 are each clearly below the midpoint of their rounding interval), so half-up and half-even rounding give the same results and neither reproduces the printed values. The fourth alternative concerns the regression intervals. A regression with a different degrees of freedom would not change a printed interval that is inconsistent with its own midpoint, because the midpoint of a symmetric interval equals the point estimate in any model. The printed degrees of freedom were used in every regression check, and the interval containment test does not depend on them.

The row 739 (42.0) does not reproduce on 1762, since its exact value is 41.941 (derived). It does reproduce on the knowledge block sum of 1760 (derived), which is not printed. This is not sealed because the denominator cannot be bound to a printed token; it is listed as unsealed in the inventory.

The race rows (White 82.6 through Other 1.9) reproduce individually on 1762. The race categories are not stated as mutually exclusive and their counts sum to 1971 (derived), so no sum check was run on them.

## Limitations & Scope of Verdict

The verdict covers Table 1, the Methods sample statement, and the regression statistics printed in the Abstract and Results text. The six figures were not recomputed, and the regression tables and mediation estimates are not printed as tables, so they are untested. The mediation effects (ACME and ADE) have no printed standard errors and were not checked. The adjusted R2 values were compared by hand with the printed t values. For trust as a professional, t = -18.54 on 1735 degrees of freedom implies a partial R2 of 0.165 (derived), above the printed adjusted R2 of 0.11 for the whole model. For intention to seek help, t = -20.81 on 1740 implies 0.199 (derived), above the printed 0.17. The available R2 check assumes one predictor and an unadjusted R2, so these comparisons are reported and not sealed. The regression results for Republican respondents and the AI use and knowledge interaction terms were also recomputed by hand from their printed beta, interval and t values, and they agree within rounding. The Open Science Framework repository, the supplementary files and the preregistration were not retrieved, so no check depends on their contents. The means and standard deviations in Table 1 cannot be recomputed without the underlying data.

Four Table 1 percentages (578 at 32.9, 555 at 31.6, 330 at 18.8, and 739 at 42.0) reproduce on block sums of 1759 and 1760 (derived), which are not printed and cannot be bound to a source token, so they are not sealed. The verdict makes no statement about which denominator the authors used. It records only that three printed percentages do not follow from their printed counts.

The verdict is FINDING_CONFIRMED. All five discrepancies are recorded with headline impact does_not_affect_headline. None of them changes a printed sign, t value or significance decision, and the four group sizes reproduce exactly.
