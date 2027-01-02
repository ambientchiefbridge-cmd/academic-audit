# Audit Report: Bureaucratic incentives shaped effectiveness of the one-child policy in China.

- Work ID: `appl-pmc13830130`
- Track: `applied-econ`
- DOI: `10.1038/s41586-026-11232-w`
- PMCID: `PMC13830130`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc13830130` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13830130&retmode=xml` (SHA-256: `249c8339e5164ecd9ff4eb6db4b70641624dfeb652481b7c5cdbe0323d6f55c8`)

The target is an applied-economics article on the one-child policy in China and the one-vote-veto (OVV) cadre evaluation rule that strengthened local enforcement from the early 1990s. The design is a staggered difference-in-differences event study using provincial OVV adoption dates, estimated on the 2001 National Family Planning and Reproductive Health Survey. The survey interviewed roughly 45,000 women aged 15 to 49. The event-study sample contains 1,906,333 stacked woman-year observations from 36,375 unique women. The retrospective pregnancy and birth histories yield more than 63,000 pregnancies and more than 44,000 live births between 1980 and 2001.

The canonical source is the JATS XML listed above. The main text prints no tables (precheck counted zero), so the audited statistics are the values printed in Results paragraphs, figure captions and the Extended Data figure captions. The supplementary notes and supplementary tables (Supplementary Tables 1 to 8 and Supplementary Figures 1 to 18) were not retrieved. The Extended Data figure images and the main figure images were not read for numbers. Any value that depends on those materials is not recomputed here and is listed as unavailable or untested in `examination_inventory`.

## Audited Claims & Verbatim Quotes

Two joint F tests are printed in the text and were tested with the nhst kernel:

- The pre-period joint test, `F (7,161) = 1.19, P = 0.313`, in the Results paragraph on pre-existing trends (check `chk-1`).
- The heterogeneity test by pre-OVV fertility, `F (8, 116) = 4.39, P < 0.001`, in the Results paragraph on Extended Data Fig. 3 (check `chk-2`).

The headline event-study estimate is the reduction of 2.5 percentage points in the annual probability of birth by event year 8, with a 95% confidence interval from -0.038 to -0.013 and two-sided P < 0.001. The article reports a decline of about 24% relative to the pre-policy mean of 0.106. The parity, abortion, pregnancy, IUD, total fertility rate and robustness statistics are also listed in `examination_inventory` with their status.

## Deterministic Forensic Verification

Kernel rows run: 2. Kernel rows passed: 2. Kernel rows sealed: 2 (`chk-1` and `chk-2`, both `REPRODUCED_CLEAN`).

- `chk-1`: the printed F of 1.19 with 7 and 161 degrees of freedom gives an exact p of 0.3113. Allowing the printed statistic its rounding half-unit (0.005) gives a range of 0.3085 to 0.3142, which contains the printed 0.313. The values are printed, and the degrees of freedom are printed in the same expression, so no degrees of freedom were derived.
- `chk-2`: the printed F of 4.39 with 8 and 116 degrees of freedom gives an exact p of 0.000117, with a rounding range of 0.000115 to 0.000118. The printed P < 0.001 holds.

Hand recomputations that were not sealed, with the reason for each:

- Event year 8 estimate. The printed 2.5 percentage points lies within the CI midpoint range of -0.0260 to -0.0250 (midpoint of -0.038 and -0.013). The symmetric-normal two-sided p implied by the interval is about 0.0001. No standard error is printed, so a regression_consistency or nhst check is not substantive.
- Percentage of the pre-policy mean. 0.025 divided by 0.106 is 23.6% (rounding range 23.5% to 23.6%), consistent with the printed "about 24%". This is a passing percentage, not a finding.
- Total fertility rate attribution. 0.48 divided by 0.98 is 49.0%. Rounding both printed values to their last digit gives a range of 48.2% to 49.7%. The printed "about 48%" falls inside the range of the unrounded inputs, so it is consistent within rounding and is not sealed.
- Pre-trend power. 0.146 percentage points per year times 7 periods (event years -1 to 6) is 1.02 percentage points, matching the printed figure. The ratio 2.88 / 1.02 is 2.82, consistent with the printed "nearly three times".
- Parity decomposition. The printed parity effects 1.4, 0.9 and 0.24 percentage points sum to 2.54, against a pooled 2.5. The gap of 0.04 is inside the rounding of the four numbers and would be the first-birth effect, which the article describes as small and not significant but does not print.
- CI-implied p values. For abortion (printed P = 0.008), pregnancy (P = 0.002), IUD use (P = 0.033), recommended IUD use at event year 1 (P = 0.046), voluntary IUD use at event year 6 (P = 0.004), and fourth-or-higher-parity births (P = 0.004), the p implied by the printed interval under a symmetric normal approximation differs from the printed p. Each printed p lies inside the range obtained by rounding the interval and point estimate to their printed decimals. No standard error is printed, and the estimates use clustered standard errors, so none of these is a finding.

Category sum, not sealed. At event year 8 the printed estimates for voluntary IUD use (0.0072) and recommended IUD use (0.0051) sum to 0.0123, or 1.23 percentage points. The printed total IUD estimate at the final event year is 0.81 percentage points. The gap of 0.42 percentage points is far larger than rounding. The article does not state that voluntary and recommended use together cover all IUD use, and it mentions a degree-of-consent variable in the Methods without listing the categories. Because the exhaustiveness of the categories is not stated, the gap cannot be recorded as a deterministic conservation failure. It is listed as inconclusive, with both values printed. The implied pre-OVV baselines show the same gap: 0.0072 divided by 0.67 gives 1.07%, and 0.0051 divided by 1.50 gives 0.34%, which sum to 1.41%, while 0.81 divided by 0.523 gives 1.55%. These baselines depend on the same unstated partition and on the rounded relative-increase percentages.

Sample counts. The figure in the text and in the figure captions, n = 1,906,333 woman-years and 36,375 unique women, is the same in every quoted estimate. The article states roughly 45,000 women interviewed and more than 44,000 live births, but it does not state the rule that reduces the interviewed sample to the 36,375 women in the event-study sample, so the difference is listed as inconclusive and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The article's counterfactual total fertility rate removes the policy-driven change implied by the event-study estimates. It reports a TFR decline of 0.98 births per woman between 1987 and 1999, of which 0.48 births (about 48%) is attributed to OVV. The recalculated share is 49.0% from the printed values, with a rounding range of 48.2% to 49.7%, so the attribution is consistent with the printed numbers within rounding. The counterfactual itself depends on regression predictions and on Supplementary Table 7, which was not retrieved, so the counterfactual TFR path was not recomputed.

For the pre-trend sensitivity, the article reports a 0.146 percentage point per year slope that would accumulate to 1.02 percentage points by event year 6. Subtracting that bias from the peak event-year estimate of 2.88 percentage points leaves 1.86 percentage points, derived here from printed values and not from a re-estimated model. The value that would reproduce the IUD totals is not determined by the printed numbers: if the voluntary and recommended categories covered all IUD use, their event-year-8 estimates would need to sum to 0.81 percentage points, not 1.23. Which of these holds is not stated in the article.

## Falsification Checks & Alternative Explanations

The two F tests use only printed statistics, printed degrees of freedom and printed p values. The Methods state the inference approach: "We cluster our standard errors at the provincial level, or at the treatment cohort × province level" when the Cengiz and colleagues procedure is used. The joint test itself is not named in the text. The kernel result therefore depends only on the printed triple (statistic, degrees of freedom, p) and not on how the test was constructed. A different test construction with different degrees of freedom would give a different p, and the printed triples are internally consistent, which is what was tested.

The article reports six estimators for the annual probability of birth (Figure 2), and it reports robustness to alternative controls, sample restrictions, uniform bands and a randomization exercise (Supplementary Figures 6 to 15). None of those supplementary results was retrieved, so none was reproduced. The randomization estimate of -0.015 is listed as unavailable. Alternative explanations for the event-study pattern that the article itself discusses, including secular trends, heterogeneous treatment timing and reporting manipulation, are not adjudicated by the printed numbers checked here.

## Limitations & Scope of Verdict

The verdict covers two joint F tests from the text, checked against their printed statistics, degrees of freedom and p values. The verdict does not assess the design, the identifying assumptions, the choice of estimator, the survey measurement, or the conclusions about population policy and bureaucratic incentives.

Not retrieved: the supplementary notes, supplementary tables and supplementary figures, the Extended Data and main figure images, and the Nature Portfolio reporting summary. Parity-specific, abortion, pregnancy, IUD and total fertility percentages depend on unconditional pre-OVV means printed in those materials, so they are listed as unavailable or untested and are not counted toward the verdict.

One category comparison is listed as inconclusive and not sealed: the voluntary and recommended IUD estimates do not sum to the total IUD estimate, and the article does not state that the two categories are exhaustive. If the article confirms that they are exhaustive, that comparison would be a deterministic discrepancy and would need to be sealed as a finding. The verdict is limited to the two checks sealed here.
