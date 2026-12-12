# Audit Report: Eliminating unpredictable variation through iterated learning

- Work ID: `huma-smith-2010-20379e`
- Track: `humanities`
- DOI: `10.1016/j.cognition.2010.06.004`
- PMCID: ``
- Journal: Cognition

## Target Work & Canonical Source Anchors

The target is Smith and Wonnacott (2010), "Eliminating unpredictable variation through iterated learning," Cognition 116(3), pp. 444-449. The canonical source is the author manuscript in the University of Warwick WRAP archive, cached as `pdf_huma-smith-2010-20379e` (`oa_pdf`, SHA-256 `0daacb65329bee7a037f234191e5c044dae82a695c5ae158c01edadadb0238c2`). The cached PDF has 13 pages, and the body text was extracted page by page for this audit.

The study is an iterated artificial-language experiment. The methods section (page 4) reports 65 monolingual English-speaking undergraduates, of whom 50 were arranged into ten diffusion chains of five people and 15 were isolates. Each participant was tested on eight scenes presented four times, which gives 32 test trials per participant. The printed figure of 2080 test sentences (footnote 3, page 6) equals 65 multiplied by 32, which is a derived agreement and not a separate measurement. The two-animal analyses use 16 scenes per participant (figure 1 caption, page 7).

The precheck reported no tables and no figure images for this PDF. The results are reported in running text and in two figures. This audit reads only the printed text. The figures were not read as images.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The first audited statement is the one-sample test of the 25 isolates and chain-initial participants combined, against the 12 uses of the majority marker (page 7): "one-sample t-test against the 12 uses of the majority marker, mean difference = 0.84 fewer uses of that marker, SD=2.46, t(24)=-1.707, p=0.101". The printed sample is 25 people and the test has 24 degrees of freedom, so n = 25 is derived.

The second audited statement is the reduction in conditional entropy for the chain-initial participants (page 9): "While the reduction in conditional entropy effected by the chain -initial participants is significant (mean difference from input language = -0.418, SD=0.17, t(9)=7.795, p<0.001)". The printed sample is 10 chain-initial participants, which matches df = 9 plus one, so n = 10 is derived.

The third and fourth audited statements are the footnote 6 bounds on the null effect of input language (page 6): "chains: F(1,8)≤1.705, p≥0.228", and "isolates only: t(13)≤0.656, p≥0.523", and "t(23)≤0.989, p≥0.333". Footnote 6 reports these as upper bounds on the statistic with lower bounds on p, so the audit recomputes the p-value at each printed bound.

The fifth statement is Page's trend test on conditional entropy across chain positions (page 8): "L=870.5, m=10, n=6, p<0.001". It is quoted here for completeness and was not recomputed, for the reason given in the verification section.

## Deterministic Forensic Verification

All five `nhst` checks in `proof.json` returned REPRODUCED_CLEAN. Each recomputes a two-tailed analytical p-value from the printed statistic and degrees of freedom, then compares it with the printed p-value at the printed precision.

Check 1 uses t(24) = 1.707 (absolute value of the printed -1.707). Recomputed p is 0.1007 at the printed mean and SD. Over the rounding ranges of mean difference (0.835 to 0.845) and SD (2.455 to 2.465), t spans -1.721 to -1.6937 and p spans 0.0981 to 0.1033. The printed p = 0.101 lies inside that span.

Check 2 uses t(9) = 7.795 with a printed p < 0.001. The recomputed t from the printed mean difference and SD is 7.7755, which differs from the printed 7.795. The difference is inside the rounding range of the printed SD (0.165 to 0.175), over which t spans 7.544 to 8.021. Across that range p lies between 2.2e-05 and 3.5e-05, so p < 0.001 holds throughout.

Check 3 uses F(1,8) = 1.705 with a printed bound p >= 0.228. The exact p is 0.2279, and over the 3-decimal rounding of F it lies between 0.2279 and 0.228. The printed bound agrees at three decimals. The unrounded value sits 0.0001 below 0.228, which is a rounding-level difference and was not counted as a discrepancy.

Check 4 uses t(13) = 0.656 with a printed bound p >= 0.523. The recomputed p is 0.5233, with range 0.523 to 0.5236. The printed bound is consistent.

Check 5 uses t(23) = 0.989 with a printed bound p >= 0.333. The recomputed p is 0.333, with range 0.3327 to 0.3332. The printed bound is consistent.

Values in this section are printed unless marked derived. The sample sizes 25 and 10 are derived from the degrees of freedom. The t values, p values and rounding ranges are derived by this audit with scipy's Student t and F survival functions. No value in this section was read off a figure.

The following were not recomputed. Page's trend statistic L = 870.5 (page 8) needs the per-chain, per-position entropy values, which the paper does not print. The Huynh-Feldt corrected F statistics (for example F(2.065,18.464) = 27.472, page 8) need the participant-level data. The Monte Carlo classification of which languages are significantly non-random (page 9) needs the generated languages and the participant outputs. The conditional-entropy equation on page 8 did not survive text extraction, so its logarithm base cannot be confirmed from the text.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram traces the checks: the printed statistic and degrees of freedom feed an exact p-value, which is then compared with the printed p-value over the rounding range. The sensitivity numbers below were computed in this audit.

For the one-sample test on 25 people, the two-tailed p-value reaches 0.05 only when the absolute mean difference is about 1.0154 (SD held at 2.46). The printed mean difference is 0.84. The one-tailed p-value at the printed statistic would be 0.0503, so the printed p = 0.101 corresponds to the two-tailed reading, not to a one-tailed one.

For the chain-initial test on 10 people, the mean difference needed to reach two-tailed p = 0.05 with SD = 0.17 is about 0.1216. The printed mean difference is 0.418, so the printed result is far from that threshold, and the p < 0.001 statement is not sensitive to the rounding of the printed values.

Each printed p-value falls inside the range computed over the rounding ranges of its printed inputs. No rounding-based counterfactual crosses the 0.05 threshold for the t(24) test, and none crosses 0.001 for the t(9) test.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a mismatch would be a one-tailed test reported as two-tailed, or a different degrees-of-freedom convention. Check 1 rules out the one-tailed reading, because the printed p = 0.101 equals the two-tailed value and the one-tailed value is 0.0503. Check 2 uses df = 9 for ten chain-initial participants, which matches the stated sample size, so a degrees-of-freedom mismatch is not indicated.

A second alternative is that the printed statistics were computed on a different sample than the one described. The sample sizes implied by the degrees of freedom are 25 for the combined test (10 chain-initial participants plus 15 isolates, as stated on page 6) and 10 for the chain-initial test. Both match the printed counts, so this alternative is not supported by the printed text.

A third alternative is that the reported t(9) reflects a different SD. The printed t = 7.795 falls within the rounding range of the printed SD, which is the only route by which the 0.02 gap from the center value of 7.7755 could arise from printed values. This was treated as rounding.

The footnote bounds are consistent with the reported null results. Footnote 6 reports no effect of input language, and each of the three bounds reproduces at its printed p.

## Limitations & Scope of Verdict

The verdict covers five recomputable statistics printed in the text of this paper: the t(24) and t(9) tests in the main results, and the F(1,8), t(13) and t(23) bounds in footnote 6. It does not cover Page's trend test, the Huynh-Feldt corrected F statistics, the Monte Carlo significance classifications, the conditional-entropy values, or any figure. The paper does not publish participant-level data, so those analyses cannot be reproduced from the cached material. The cached PDF is the open-access WRAP author manuscript, which the paper's own notice describes as possibly different from the published version of record. The audit therefore reproduces the statistics as printed in the manuscript and makes no claim about the version of record. No value was read off a figure image, and the verdict does not assess the experimental design, the choice of statistical model, or the interpretation of the results.
