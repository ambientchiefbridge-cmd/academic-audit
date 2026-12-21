# Audit Report: A standard procedure for creating a frailty index.

- Work ID: `nutr-pmc2573877`
- Track: `nutrition-epi`
- DOI: `10.1186/1471-2318-8-24`
- PMCID: `PMC2573877`
- Journal: BMC Geriatrics

## Target Work & Canonical Source Anchors

- `pmc_pmc2573877` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2573877&retmode=xml` (SHA-256: `7393b0366905bdfc6befe25c7cb61d2167f3b4bb6ba9c62566831aeb751fcce5`)

The target is a 2008 secondary analysis of the Yale Precipitating Events Project, a cohort of 754 non-disabled people aged 70 years or older in New Haven, Connecticut. The paper describes a step-by-step procedure for building a frailty index from 40 health deficits, and reports deficit-accumulation slopes, an upper limit to the index, and Cox regression hazard ratios for mortality at baseline and at an 18-month follow-up. The source is the PMC JATS full text. No supplement files were cached for this record, and no registry record applies.

## Audited Claims & Verbatim Quotes

Three claim groups were checked. Each quoted passage was extracted with `desk.py quote` and carries a verified source locator in `proof.json`.

1. Table 3, Cox regression for male sex, bivariate and multivariable analyses at baseline and follow-up. The printed hazard ratios with 95% confidence intervals are 1.46 (1.16 - 1.82) and 1.37 (1.07 - 1.74) in the bivariate rows, and 1.80 (1.42 - 2.27) and 1.71 (1.33 - 2.20) in the multivariable rows.
2. Results, baseline description: "At baseline, most participants (n = 487, 64.6%) were women, and most (n = 682, 90.5%) were white."
3. Methods, population: "Briefly, 754 community dwelling, English speaking, non-disabled persons with life expectancy and plans to stay in the area for more than 12 months were enrolled in the study."

The Methods state that survival analyses used bi-variate and multivariate Cox regression with the frailty index, age and sex as covariates. That sentence is the methods quote attached to the hazard-ratio checks.

## Deterministic Forensic Verification

Checks sealed: 6 (chk-1 to chk-6), all REPRODUCED_CLEAN.

- chk-1 (log-scale CI midpoint, bivariate male sex, baseline). Printed HR 1.46 with CI 1.16 to 1.82. The midpoint of the log-scale interval is 1.453. Allowing each printed CI bound its half-unit rounding, the feasible midpoint range is 1.448 to 1.458, which overlaps the printed HR's rounding interval (1.455 to 1.465).
- chk-2 (log-scale CI midpoint, bivariate male sex, follow-up). Printed HR 1.37 with CI 1.07 to 1.74. The midpoint is 1.364. The feasible midpoint range is 1.359 to 1.370, which overlaps the printed rounding interval (1.365 to 1.375). This is the narrowest of the four feasibility overlaps: the printed value sits near the lower end of the rounding interval.
- chk-3 (log-scale CI midpoint, multivariable male sex, baseline). Printed HR 1.80 with CI 1.42 to 2.27. The midpoint is 1.795. The feasible range is 1.790 to 1.801, overlapping the printed rounding interval (1.795 to 1.805).
- chk-4 (log-scale CI midpoint, multivariable male sex, follow-up). Printed HR 1.71 with CI 1.33 to 2.20. The midpoint is 1.711. The feasible range is 1.705 to 1.716, inside the printed rounding interval (1.705 to 1.715).
- chk-5 (contingency, women as a share of the cohort). Printed count 487 out of 754, reported as 64.6%. The recomputed share is 64.589%, which rounds to 64.6%. The men's count (267) is derived as 754 minus 487.
- chk-6 (contingency, white participants as a share of the cohort). Printed count 682 out of 754, reported as 90.5%. The recomputed share is 90.451%, which rounds to 90.5%. The non-white count (72) is derived as 754 minus 682.

Rows that were run and are not substantive. The age and frailty-index hazard ratios in Table 3 have CI widths of 0.05 or less on the log scale, so a midpoint check on them can only test whether the printed estimate lies inside its interval. These rows are containment-only and are not sealed. The slope and limit values in the Abstract and Results are printed with confidence intervals only, with no standard error, t statistic or p value, so a regression check on them tests containment only. These rows are recorded below.

Items recorded for review outside the sealed checks, with the reason each is not sealed:

1. Table 3 age and frailty-index rows. Log-scale CI widths are 0.04 or less, so midpoint checks are containment-only.
2. Deficit-accumulation slope 0.020 (95% CI 0.014 to 0.026) at baseline and 0.026 (0.020 to 0.032) at follow-up. No standard error or t statistic is printed, so no substantive check is possible.
3. Upper limit of the index, about 0.6 at baseline and 0.7 at follow-up (Results and Discussion). The text also gives 0.67 as a prior estimate, which is a comparison value rather than a result of this analysis. No recomputation is possible from the printed material.
4. MMSE coding. Table 1 assigns 0.25 to scores 20 to 24 and 0 to scores above 24. The Methods text assigns 0.25 to scores above 20 and below 24 and 0 to scores of 24 or more. The two versions disagree at a score of 24, and the Table 1 band 18 to 20 overlaps the band 20 to 24 at a score of 20. This is a non-numeric coding conflict.
5. Walk outside coding. Table 1 gives "<3 days = 1, <= 3 days = 0", so a value of exactly 3 days appears in both categories. This is a non-numeric coding ambiguity.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the log-scale symmetry of a Cox confidence interval. For a hazard ratio estimated on the log scale, the printed interval should sit symmetrically around the log of the estimate. The checks above test that relation for the four male-sex rows. Each printed hazard ratio is compared with the midpoint of its interval, after allowing each printed bound its half-unit rounding. A hazard ratio whose midpoint lies outside that feasible range would indicate an arithmetic conflict between the estimate and its interval.

Sensitivity. The narrowest margin is chk-2 (follow-up bivariate). Its printed bounds allow a midpoint between 1.359 and 1.370, so a printed HR of 1.36 or 1.37 is consistent with the printed interval, while 1.38 is not. For chk-1 a printed HR of 1.45 or 1.46 is consistent with the printed interval, while 1.44 and 1.47 are not. These are computed bounds from the printed rounding, not claims about the underlying data.

Printed, derived and figure-read values are kept separate. Printed values are the hazard ratios, confidence bounds, counts and percentages in Table 3 and the text. Derived values are the log-scale midpoints, the feasible ranges, the men's count (267), the non-white count (72) and the recomputed percentages. No value was read from a figure image; the Figure 1 to Figure 3 panels were not used.

## Falsification Checks & Alternative Explanations

The midpoint checks assume that the confidence intervals in Table 3 are symmetric on the log scale, which is the usual Wald construction for Cox hazard ratios. The paper does not state the interval method. If the intervals were built on the linear scale or by profile likelihood, the midpoint check would not apply in the same form. The four male-sex rows all pass under the symmetric assumption, which is the benign alternative the paper does not rule out, so the assumption is stated here rather than treated as established.

The two percentages assume that the denominator is the full enrolled cohort of 754. The paper's Methods give 754 enrolled, which supports that denominator. A denominator of 681 (the 18-month sample) cannot be the denominator for these figures, because the printed white count of 682 exceeds it. The baseline denominator of 754 is the one consistent with the printed counts and percentages.

The MMSE and walk coding items are not statistical. They are recorded because they change how deficit values are assigned for a small number of participants, but the paper does not give per-participant counts that would let the effect be measured.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the six sealed checks only. It says that four male-sex hazard ratios and two baseline percentages reproduce from their printed values. It does not assess the frailty-index construction, the choice of deficits or cut-points, the re-sampling procedure, the interpretation of the slopes, or the validity of the mortality associations.

Scope gaps. The central quantitative claims, the deficit-accumulation slopes, the upper limits and the gamma-distribution fit, are printed without standard errors or test statistics and could not be recomputed. The underlying Yale PEP dataset was not available, so no rerun of the cohort analysis was possible. No supplement was cached. The age and frailty-index hazard ratios are containment-only, as described above.

The bundle makes no allegation about intent or character. Each item is stated only as printed values and recomputed values.
