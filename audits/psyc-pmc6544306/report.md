# Audit Report: Perceptions of Tennessee cattle producers regarding the Veterinary Feed Directive.

- Work ID: `psyc-pmc6544306`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0217773`
- PMCID: `PMC6544306`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6544306` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6544306&retmode=xml` (SHA-256: `d81d0dd2bf67064977c41f19c2bbcd7382de51c7aa8771d50cd6abe33f02aa08`)

The target article reports a mixed-methods study of Tennessee cattle producers and the United States Veterinary Feed Directive (VFD), published in PLoS One in 2019. The design combined seven focus groups (62 participants, 39 beef and 23 dairy) with a self-administered survey. The beef survey reached 231 respondents against a stated required sample of 377. The dairy survey reached 45 respondents out of an estimated 300 dairy producers, an estimated response rate of 15 percent. The quantitative analysis used frequencies, proportions, and multivariable ordinal logistic regression fitted in SAS 9.4.

The canonical source is the PMC JATS XML cached for this audit. The supplementary raw data files (S5 and S6) and the interview guides were not downloaded and were not analyzed.

## Audited Claims & Verbatim Quotes

Four claims were recomputed. Each is a printed statistic whose components are printed in the same paragraph, so each can be recomputed without the raw data.

1. Beef multivariable model, gender: "Odds Ratio for male vs female, 2.47; 95% CI, 1.13 to 5.41; P = 0.02".
2. Dairy multivariable model, herd size: "Odds Ratio for herd size ≥ 150 vs < 150, 24.14; 95% CI, 3.36 to 173.22; P = 0.002".
3. Beef proportional-odds score test: "χ 2 (4), DF = 2; P = 0.14".
4. Dairy proportional-odds score test: "χ 2 (0.399), DF = 2; P = 0.82".

The sample-size statement was also recomputed as a derived value: "the sample size required for this survey was determined to be 377 participants at 95% confidence level, a margin of error of 5%, 50% response distribution, and an assumed TN beef producer population size of 20,000". The printed Table 1 and Table 2 counts and the printed percentages in the text were recomputed in full.

## Deterministic Forensic Verification

Four substantive checks were run. Each uses printed values only.

- chk-1 (`table_ratio_and_subgroup`, log-ratio midpoint): OR 2.47, CI 1.13 to 5.41, printed P 0.02. The log-scale CI midpoint is 0.9052 against ln(2.47) = 0.9042, a difference of -0.0010. The standard error derived from the CI is 0.3995 and the Wald z is 2.263, giving a two-sided P of 0.0236 (derived), which rounds to the printed 0.02. Result: consistent.
- chk-2 (`table_ratio_and_subgroup`, log-ratio midpoint): OR 24.14, CI 3.36 to 173.22, printed P 0.002. The midpoint is 3.1833 against ln(24.14) = 3.1839, a difference of 0.0006. The standard error derived from the CI is 1.0058 and the Wald z is 3.166, giving P = 0.00155 (derived), which rounds to the printed 0.002. Result: consistent.
- chk-3 (`nhst`, chi-square): statistic 4 with DF 2 gives P = exp(-2) = 0.1353 (derived), which rounds to the printed 0.14. Result: consistent.
- chk-4 (`nhst`, chi-square): statistic 0.399 with DF 2 gives P = 0.8191 (derived), which rounds to the printed 0.82. Result: consistent.

Table arithmetic was recomputed for 84 printed percentages in Tables 1 and 2 and the text. Denominators were taken from the printed category counts. Of the 84 comparisons, 79 reproduce at one decimal. The remaining five differ by 0.1 percentage point: beef operation type cow-calf 171/230 (derived 74.3, printed 74.4); dairy female 7/39 (derived 17.9, printed 18.0); dairy education college 18/37 (derived 48.6, printed 48.7); dairy "not useful" 9/44 (derived 20.5, printed 20.4); and dairy "more often" 13/42 (derived 31.0, printed 30.9). These are one-decimal rounding differences and were not counted as findings. The same count of 9 of 44 is printed as 20.5 percent for dairy "very familiar" and as 20.4 percent for dairy "not useful"; this presentation inconsistency is not counted.

The sample-size statement reproduces: with z = 1.96, p = 0.5, and a margin of 0.05, the unadjusted n is 384.16 (derived). Applying the finite-population correction for N = 20,000 gives 376.94, which rounds up to the printed 377.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds were computed for the printed odds ratios and P-values. Printed OR 2.47 spans 2.465 to 2.475; the Wald P then spans 0.0233 to 0.0239 (derived), and all values round to 0.02. Printed OR 24.14 spans 24.135 to 24.145; the Wald P is 0.00155 across that span (derived), which rounds to 0.002. The printed CI limits carry rounding bounds of plus or minus 0.005: the beef lower limit lies in [1.125, 1.135) and the upper in [5.405, 5.415); the dairy lower limit lies in [3.355, 3.365) and the upper in [173.215, 173.225). None of these bounds changes the conclusion that each CI contains its point estimate and is consistent with its P-value.

The chi-square reading matters. The printed label "χ 2 (4), DF = 2" is read here as statistic 4 with DF 2, which gives P = 0.1353 and matches the printed 0.14. Reading the parenthetical as DF 4 with statistic 4 would give P = 0.406 (derived), which does not match. The dairy label "χ 2 (0.399), DF = 2" uses the same statistic-first convention and matches. The printed label is therefore internally inconsistent in notation, but the reported P-value reproduces under one reading only.

No counterfactual value was needed for this verdict. No figure image was used for any number. Figures 1 to 3 were not read.

## Falsification Checks & Alternative Explanations

The verdict REPRODUCED_CLEAN was tested against the alternatives that could make a printed statistic look consistent when it is not. The regression intervals are symmetric on the log scale, as expected for Wald intervals, and the check confirms symmetry to within 0.001. A non-Wald (profile-likelihood) interval would not necessarily be symmetric, so the statement that the intervals are Wald-type is an inference from symmetry, not a disclosed method. The article does not name the interval method, and this is recorded as a scope limit.

The proportional-odds check is a test of the model assumption, not of the coefficients. The paper reports it as met for both models. Reproducing the printed P-value confirms the arithmetic of that test but not whether the assumption holds.

Denominator changes were tested. The beef denominators differ across variables (200, 202, 223 to 230), and each was taken from the row sums printed in the same table. The dairy denominators differ across variables (37, 38, 39, 42, 44). Using the printed category totals gives every printed frequency and percentage, aside from the five rounding differences noted above.

Missing data are stated in the article ("Complete responses were provided for most questions"). Because the item-level denominators are printed, the arithmetic does not depend on an imputation rule. No imputation is described.

## Limitations & Scope of Verdict

The verdict covers only the printed statistics listed above: four regression and score-test values, the sample-size arithmetic, and the printed frequency tables. It does not cover the qualitative thematic analysis, the Jaccard similarity values, the bivariate association P-values (gender, herd size, and others in the simple-association section), or the focus group coding agreement. Those values depend on the unpublished cross-tabulations or on the supplementary raw data, which were not analyzed.

The dairy sample is small (n of 37 to 44 per item, with a 15 percent estimated response rate), and the dairy odds ratio has a CI spanning a factor of about 50 (3.36 to 173.22). The verdict reports that the printed interval and P-value agree with one another; it makes no claim about the precision or generalizability of the estimate.

The article's own limitations section notes possible socially desirable responding and self-selection. Those statements are the authors' and are reported here without assessment.

Five one-decimal rounding differences and one missing digit in Table 2 ("18.") were recorded and not counted as findings. The Table 2 years-of-experience rows omit the 11 to 15 year category that appears in Table 1, although the printed rows still sum to 38.
