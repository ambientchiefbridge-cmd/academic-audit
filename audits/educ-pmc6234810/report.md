# Audit Report: Faculty Beliefs about Intelligence Are Related to the Adoption of Active-Learning Practices

- Work ID: `educ-pmc6234810`
- Track: `education-policy`
- Journal: CBE Life Sciences Education (2018), as recorded in the cached source's metadata

## Target Work & Canonical Source Anchors

- `pmc_pmc6234810` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6234810&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The paper reports a survey of 620 college science instructors who attended a national Summer Institute on scientific teaching between 2004 and 2014. Instructors rated seven active-learning practices at five adoption stages (exposure, persuasion, identification, commitment, implementation) and completed a three-item implicit-theories-of-intelligence measure. The analysis is a structural equation model with chi-square fit tests reported for three model versions. The cached source is the JATS XML, read in full, including its one table and the prose. One supplement is listed and was not in the cache.

## Audited Claims & Verbatim Quotes

1. Participant flow: 750 opened the link, 661 completed, 41 were not teaching, and 620 were analysed ("Therefore, 620 respondents were in our final sample"). Reproduced by subtraction.
2. Current academic positions (241, 140, 171, 27, 28 and 13) with printed percentages. Sealed as `chk-positions-block-sum-620` and passing.
3. Final model fit: "χ 2 ( df = 12) = 12.3, p = 0.42". Sealed as `chk-chi2-final-model-p` and passing.
4. Single-path model fit: "χ 2 ( df = 16) = 158.28, p < 0.0001". Sealed as `chk-chi2-initial-model-p` and passing.
5. Persuasion-added model: "χ 2 ( df = 15) = 43.7, p < 0.0001". Not sealed; see the falsification section.
6. Robust RMSEA values of 0.142, 0.063 and 0.008. Not sealed; see the falsification section.

## Deterministic Forensic Verification

Rows checked: 3 substantive rows (one contingency row-total check and two chi-square p values). Passed: 3. Failed: 0.

- Position block: the six printed counts sum to 620, which is the printed final sample (kernel row-total check, passing). The five answered categories also reproduce their printed percentages on 607 (620 less the 13 non-respondents), a derived observation that is not a kernel check. The precheck lead marked this block as using its own denominators; all six rows reproduce on the block's own base, so no row was flagged.
- Chi-square p values: the upper tail of chi-square on 12 df at 12.3 is 0.4219 (derived), which rounds to the printed 0.42. On 16 df at 158.28, the upper tail is about 1.8e-25, below 0.0001.
- Participant flow: 661 less 41 is 620 (derived). 620 divided by 750 is 82.7%, which rounds to the printed 83%. 620 divided by 1,179 is 52.6%, which rounds to the printed 53%.
- Fixed-mindset percentages: 35.5% and 64.5% sum to 100%.
- Explained-variance statement: R-squared of 0.528 rounds to the 53% in the text.
- Ethnicity percentages: the six printed values sum to 102.5%. The categories are not stated as mutually exclusive, so this sum is not treated as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the position block, the printed percentages fit a base of 607 answered respondents, not 620. On 620, the largest category would be 38.9% (derived), not the printed 39.7%. The base of 607 is the sum of the five answered categories; the paper prints the 13 non-respondents but does not state that the percentages exclude them.

For the chi-square on 15 df (printed 43.7), the ordinary upper tail is 0.00012 (derived). The printed p below 0.0001 would hold only for a statistic of about 44.3 or higher on 15 df (derived), so a statistic of 43.7 falls short of it. The robust RMSEA of 0.063 implies a scaled statistic near 51.9 if the scaling is the source. The paper does not state which statistic its p values and RMSEA use, so this is not sealed.

For the robust RMSEA values, the ordinary formula with N near 620 gives 0.120, 0.056 and 0.006 (derived), against the printed 0.142, 0.063 and 0.008. The gap is consistent with a scaled statistic that the paper does not print.

Values printed: counts, percentages, chi-square values, p values and RMSEA values quoted above. Values derived: subtractions, base-specific percentages, upper-tail p values and ordinary RMSEA values. Values read off a figure image: none. The figure files were not examined.

## Falsification Checks & Alternative Explanations

- Position-block base: 607 (the answered total) was tested against 620. The 620 base gives 38.87% for 241, which does not match the printed 39.7%. The 607 base reproduces all six printed percentages, so 607 is the only base that fits.
- Chi-square on 15 df: the paper says it uses robust estimation, and its robust fit indices are labelled as robust. The chi-square itself is not labelled as scaled. If the printed value is the unscaled statistic and the p is from the scaled one, the printed p is consistent; if both are unscaled, it is not. The Methods say "Models were estimated using maximum-likelihood estimation with robust SEs" in lavaan, which can report both an ordinary and a scaled statistic. The paper does not state which one the p value uses. The result depends on that unstated choice, so the check is not sealed.
- Robust RMSEA: the ordinary formula and the robust formula differ when the statistic is scaled. The printed values are larger than the ordinary ones in all three models, which is the pattern a scaled statistic would produce. Not recomputable without the scaled statistic.
- Exposure distribution: the printed remainder percentages (15, 7, 4, under 1, 2, 2 and 1) sum to 31 plus a part under 1, while the printed 71% leaves 29. Rounding can reconcile this only at the lower edges of the remainder intervals. The base (620, 661 or 750) is not printed. Reported, not sealed.
- Exposure mean 6.37: consistent with the rounding bounds of the exposure distribution. Individual counts are not printed, so the mean is not recomputed.
- Year-of-attendance correlation (r = -0.03, p = 0.51): for N = 620, a correlation between -0.035 and -0.025 gives p between 0.38 and 0.53. The printed p is inside that range. N is not printed for this correlation, so no kernel check was run.
- Ethnicity sum of 102.5%: not a finding, because the categories may allow more than one answer, and the paper does not say they are exclusive.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML, its one table and the prose. It does not cover the supplemental material, the figure images (Figures 1 to 3, including the path diagram), or the survey instrument, none of which are in the cache. No value in this bundle was read from a figure. The survey's raw responses are not available, so the correlation matrix, the means and the SEM estimates could not be recomputed. The claims about causal direction and mindset effects are not testable with these data, and the paper itself states that causal assertions are not possible from its design.

The verdict is REPRODUCED_CLEAN. Three substantive rows pass at printed precision, which meets the two-check minimum. No kernel check fails. Two items are left unsealed because the paper does not state the statistic behind its p value and RMSEA: the 43.7 chi-square on 15 df, and the robust RMSEA values.
