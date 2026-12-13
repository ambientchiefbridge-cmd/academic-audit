# Audit Report: Anterior insular cortex plays a critical role in interoceptive attention.

- Work ID: `psyc-pmc6488299`
- Track: `psych-behavior`
- DOI: `10.7554/elife.42265`
- PMCID: `PMC6488299`
- Journal: eLife

## Target Work & Canonical Source Anchors

The audited work is the 2019 eLife article "Anterior insular cortex plays a critical role in interoceptive attention" (DOI 10.7554/elife.42265; PMCID PMC6488299). The canonical source is the PMC JATS XML anchor listed in the scaffold metadata, with SHA-256 `299ad5af51fecc6e4280802210945b15133e2f4d12c491b6f9283940befb9954`. The cached article contains 9 tables and 20 figures. It also carries the eLife decision letter and author-response material, which were excluded from the audited claims where a Results or Methods passage was available.

The automated precheck scanned 43 reported test statistics in the article text and flagged 17 for p-value drift. It found no retracted references, no trial registry numbers, no correlation matrices, and no reuse signals in the figure portfolio. This audit covers four printed statistics from the second-sample ROI analysis. The second sample is described in the text as the confirmatory sample, and the printed degrees of freedom of 27 are consistent with N = 28 (a derived value, N = df + 1 for a within-subject design). The first sample and the lesion study were not recomputed in full; the reasons are given in the Falsification section.

Every p-value that does not appear in the text was derived in this session with the scipy.stats distributions. No figure image was read. Each number in this report is one of three kinds: printed in the article text, derived from printed values by computation, or a rounding interval derived from the printed precision.

## Audited Claims & Verbatim Quotes

The Results state that, in the second sample, the interaction effect was significant in both hemispheres: "and feedback (with and without delay) was significant in both left and right AICs (left: F (1, 27)=6.12, p=0.020; right: F (1,27) = 5.88, p=0.022". A later revised paragraph reports a second pair of ANOVA results for the same analysis, "right: F (1,27) = 5.73, p = 0.024". The same revised paragraph states that the correlation between the right AIC interaction effect and relative interoceptive accuracy was "Pearson r = 0.36, p = 0.03, one-tailed".

The Methods describe the second-sample analysis as follows: parameter estimates "were extracted from each ROI in the second sample under the four experimental conditions of each participant, and then entered into a two-way repeated-measures ANOVA." The Methods also state, "We also examined correlations between the interaction effect of each ROI and behavior measures (i.e., relative interoceptive accuracy) across participants."

The lesion-study Methods describe a different procedure. They state that when the interaction was significant, "we used the non-parametric bootstrapping method to test the simple between group effects for each task separately," with 10,000 iterations and a one-tailed 5% criterion. The t statistics reported for the lesion comparisons therefore do not come from a parametric test whose p-value can be recomputed from t and df alone.

## Deterministic Forensic Verification

Three F statistics were recomputed as the survival function of the F distribution with (1, 27) degrees of freedom, and one correlation was recomputed from r and n as a t statistic with n - 2 degrees of freedom. The printed statistics and printed p-values are printed values. The derived p-values, the rounding intervals, and the sample size N = 28 are derived values.

| Check | Printed | Derived p (point) | Rounding interval | Result |
|---|---|---|---|---|
| chk-1, F(1,27)=6.12 | p = 0.020 | 0.01995 | 0.0199 to 0.0200 | Consistent |
| chk-2, F(1,27)=5.88 | p = 0.022 | 0.02228 | 0.02223 to 0.02233 | Consistent |
| chk-3, F(1,27)=5.73 | p = 0.024 | 0.02389 | 0.02384 to 0.02395 | Consistent |
| chk-4, r=0.36, n=28, one-tailed | p = 0.03 | 0.02994 | 0.02808 to 0.03189 | Consistent |

The rounding intervals were computed by evaluating each statistic at the ends of its printed precision: F from 6.115 to 6.125, 5.875 to 5.885, and 5.725 to 5.735, and r from 0.355 to 0.365. Each printed p-value lies inside its interval. The one-tailed reading of the correlation is the one the Results declare; the two-tailed derived p at n = 28 is 0.05987 (interval 0.05616 to 0.06378), which does not round to the printed 0.03.

Four further printed values were compared and not counted, as described below. One of them, F(1,27)=5.77 with printed p = 0.024, has a derived p of 0.02345 (interval 0.02339 to 0.02350). That is about 0.0005 above the printed value's rounding bound and does not change the significance decision at alpha = 0.05.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from a printed statistic and its degrees of freedom to a derived p-value, and then to a comparison with the printed p-value under the tailedness the text declares. The path is deterministic for the three F tests and for the correlation.

For the F tests, the derived p-value is sensitive to the denominator degrees of freedom only at the second decimal place of the printed value. Changing the denominator df from 27 to 26 or to 28 gives derived p-values of 0.02022 or 0.01970 for chk-1, 0.02256 or 0.02202 for chk-2, and 0.02418 or 0.02362 for chk-3. For chk-2, the df 26 case would round to 0.023 and so is not consistent with the printed 0.022. The other two statistics round to the printed values under either alternative, so they do not identify the sample size.

For the correlation, the derived one-tailed p-value at n = 28 is 0.02994. At n = 27 it is 0.03256, and at n = 29 it is 0.02754; both alternatives also round to 0.03. The two-tailed value at n = 28 is 0.05987, so the printed value is reproduced only by the one-tailed reading.

The sensitivity of these derived values to the printed rounding of the statistics is given by the intervals in the Deterministic Forensic Verification section. No counterfactual value was asserted without a computation.

## Falsification Checks & Alternative Explanations

The first alternative explanation considered was a different tailedness. The correlation printed p-value reproduces only under the one-tailed reading that the Results declare, and the revised text states that the correlations were one-tailed. The article's revised text also reports Bayesian analyses for the non-significant comparisons. This audit does not assess whether one-tailed tests were justified, and it does not count the correlation as a discrepancy because the tailedness is declared in the article.

The second alternative explanation considered was a different denominator. Section "Counterfactual Mechanism" shows that the F results at df 26 and 28 still round to the printed values for two of the three statistics, so the F checks support the sample size but do not uniquely identify it. The chk-2 result is the only statistic in the set that rules out df 26.

The following printed values were compared and not counted, under the rules for discrepancies that do not qualify as findings.

- F(1,27)=5.77, p = 0.024 (left AIC, same revised paragraph as chk-3). The derived p is 0.02345 (interval 0.02339 to 0.02350). The printed value is about 0.0005 above the bound. The significance decision is unchanged.
- F(2,21)=4.77, p = 0.023. The derived p is 0.01960 (interval 0.01953 to 0.01966), a difference of about 0.003. The significance decision is unchanged. This statistic belongs to a two-way analysis whose Methods describe an aligned rank procedure, so the parametric F distribution may not be the reference distribution.
- Lesion-study t(8) = -2.22, p = 0.013 (the precheck decision-flip flag). The parametric derived two-tailed p is 0.0572 and the one-tailed p is 0.0286. The Methods state a non-parametric bootstrap with 10,000 iterations for these simple effects, so the printed p-value is not recomputable from t and df. This is the only decision-flip flag in the precheck and it is not counted.
- Lesion-study t(10) = -1.80, p = 0.06, reported for a demographic comparison. The derived two-tailed p is 0.1021 and the one-tailed p is 0.051. The printed value is outside the rounding bound under either tailedness. The bootstrap procedure is described for the simple effects, and the text does not state whether it applies to demographic comparisons, so this value is not counted.
- Pearson r = 0.42, p = 0.014 (one-tailed). The derived p at n = 28 is 0.01304, with interval 0.01208 to 0.01405. The printed value lies inside the interval, so it is consistent with rounding.
- Pearson r = 0.32, p = 0.050 (one-tailed). The derived p at n = 28 is 0.04845, with interval 0.04575 to 0.05127. The printed value lies inside the interval.
- t(42) = 3.61, Bonferroni-corrected p = 0.01. The size of the correction family is not printed, so the corrected p-value was not recomputed.

## Limitations & Scope of Verdict

The verdict covers four printed statistics from the second-sample ROI analysis and one correlation. It records that the printed p-values match the printed statistics under the tailedness and sample size that the text declares. It does not assess the design, the choice of tests, the correction strategy, or the interpretation of the results.

The raw data are not part of this audit. The Crossref relations for the article list a supplementary deposit (Dryad, DOI 10.5061/dryad.5sj852c), which was not retrieved. Fitted fMRI model statistics and whole-brain statistics were not recomputed, and no figure was read. Corrected p-values were not recomputed because the correction families are not printed in full.

The lesion-study statistics rely on a non-parametric bootstrap described in the Methods, so their printed p-values were not recomputed, and the first-sample behavioral statistics with df 43 were not checked against a Methods sentence and were not used as checks. The report describes these items as disclosed and does not count them as discrepancies. The verdict is limited to the scope above.
