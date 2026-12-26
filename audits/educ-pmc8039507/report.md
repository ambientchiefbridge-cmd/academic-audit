# Audit of PMC8039507: knowledge transfer, absorptive capacity and learning outcomes

## Target Work & Canonical Source Anchors

The target is Peng, Feng, Zhao and Chong, "Use of Knowledge Transfer Theory to Improve Learning Outcomes of Cognitive and Non-cognitive Skills of University Students: Evidence From Taiwan", Frontiers in Psychology (2021), DOI 10.3389/fpsyg.2021.583722, PMCID PMC8039507. The canonical source is the PMC full-text JATS record for PMC8039507. The audited material is Table 1 (measurement properties: correlations, means, standard deviations, Cronbach's alpha, AVE and composite reliability), Table 2 (structural path estimates for H1 to H6: standardized beta, standard error, t value, decision, VIF and f squared), and the Methodology, Measurement Model and Inner Model passages of the Results text. The precheck found no supplementary files. The respondent-level data are not retrieved; the paper's data statement says they will be made available by the authors, so no recomputation from raw responses was attempted. Figure 2 was not read off as an image; no value in this report comes from a figure.

![Mechanism of the sealed discrepancies](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four groups of printed claims were audited. First, the Inner Model passage states that the moderating effect of student PK is "β = 0.562, p < 0.001", while Table 2 prints 0.526 for H6. Second, the Measurement Model passage states that Cronbach's alpha ranges "from 0.83 to 0.96", that AVE "ranges between 0.539 and 0.729", and that composite reliability "ranges between 0.800 and 0.918". Third, each Table 2 row prints a standardized beta, a standard error and a t value, which must agree as beta divided by SE. Fourth, the Participants passage gives the social-science share as 56.2% and the natural-science share as 43.8%, each with its subgroup percentages. The verbatim source quotes, with their XPath locations, are stored in each check's source_locator and additional_locators fields in proof.json.

## Deterministic Forensic Verification

Thirteen checks were run and sealed. Six are regression_consistency checks, one per Table 2 row (H1 to H6), testing the printed t value against beta divided by SE. Seven are matched claim_consistency checks: one compares the text value for H6 with Table 2, and six compare the text reliability and validity ranges with the lowest and highest values printed in Table 1.

Table 2 t values. Values are printed (beta, SE, t). The beta-over-SE ratios and their rounding ranges are derived: the range widens each printed beta and SE by half a unit of its third decimal. H1: beta/SE 9.000, range 8.870 to 9.133, printed t 8.993. H2: 7.743, range 7.620 to 7.870, printed 7.705. H3: 7.528, range 7.411 to 7.648, printed 7.593. H4: 6.293, range 6.205 to 6.383, printed 6.323. H5: 1.923, range 1.886 to 1.961, printed 1.930. H6: 15.029, range 14.803 to 15.261, printed 14.892. All six printed t values lie inside their rounding ranges. The six rows are sealed as passing checks.

Subgroup shares (recomputed by hand, not sealed). Social sciences: 12.6 + 21.4 + 8.6 + 13.6 = 56.2, equal to the printed total. Natural sciences: 8.4 + 18.7 + 7.2 + 3.1 + 2.3 + 4.1 = 43.8, equal to the printed total. Both blocks reproduce exactly. The kernel's flow mode accepts only counts in named units (people, pairs, observations, person-time, clusters, events), and the paper prints shares and no counts, so neither block was sealed. The gender split (45.8% and 54.2%) also sums to 100.0 with no total or counts printed.

Discrepancies sealed as FINDING_CONFIRMED (provisional). Seven matched comparisons fail.

1. H6 moderating effect. Text beta 0.562 against Table 2 beta 0.526. The gap is 0.036 against a combined half-unit tolerance of 0.001. The printed SE (0.035) and t value (14.892) reproduce 0.526 (derived 15.03), not 0.562 (derived 16.06).
2. Cronbach's alpha lower bound. Text 0.83 against the lowest printed alpha, 0.818 (Assimilation). Gap 0.012, combined tolerance 0.0055.
3. Cronbach's alpha upper bound. Text 0.96 against the highest printed alpha, 0.946 (SO). Gap 0.014, tolerance 0.0055.
4. AVE lower bound. Text 0.539 against the lowest printed AVE, 0.595 (Cognition). Gap 0.056, tolerance 0.001.
5. AVE upper bound. Text 0.729 against the highest printed AVE, 0.790 (Application). Gap 0.061, tolerance 0.001.
6. Composite reliability lower bound. Text 0.800 against the lowest printed CR, 0.892 (Assimilation). Gap 0.092, tolerance 0.001.
7. Composite reliability upper bound. Text 0.918 against the highest printed CR, 0.956 (SO). Gap 0.038, tolerance 0.001.

Rows run: 13, all sealed (six Table 2 rows and seven matched comparisons). Rows that miss: H6 in the text, and the six range bounds. Row near a threshold: H5 (below).

## Counterfactual Mechanism & Sensitivity Analysis

For H6, the text value 0.562 would reproduce the printed t value of 14.892 only with an SE of about 0.0377, not the printed 0.035. The printed SE and t value reproduce 0.526 exactly within rounding, so the table is internally consistent and the text is the value that does not match it. The significance statement p < 0.001 holds under either value, so the disagreement concerns the magnitude of the moderating effect and not its direction or its reported significance. The abstract describes this moderating effect in words and gives no coefficient.

For the six range bounds, the text ranges would require Table 1 to contain no alpha, AVE or CR value outside 0.83 to 0.96, 0.539 to 0.729 and 0.800 to 0.918 respectively. Three printed extremes lie outside the text ranges: the lowest alpha (0.818), the highest AVE (0.790) and the highest CR (0.956). The other three text bounds are values that no Table 1 column reaches: the highest alpha is 0.946 and not 0.96, the lowest AVE is 0.595 and not 0.539, and the lowest CR is 0.892 and not 0.800. Sensitivity to the one unusual cell in the alpha row (printed 0/908 for Tacit) was checked: read as 0.908, or left as printed, the alpha extremes stay at 0.818 and 0.946. A rerun of each matched comparison at the printed decimals on both sides still exceeds the tolerance.

Benign alternative for the range checks: the text does not name a subset of scales, and the nine printed columns are the only candidates, so no subset reading clears any check. The text attributes its AVE and CR ranges to a confirmatory factor analysis run in AMOS 23.0, while the structural paths were estimated in SmartPLS, and Table 1 does not say which program produced its AVE and CR rows. The comparison therefore rests on both being printed in the same measurement-model section for the same scales. The alpha comparison does not depend on this, because the text cites Table 1 for scale reliability. No averaging, denominator or degrees-of-freedom alternative applies to these comparisons.

## Falsification Checks & Alternative Explanations

For the seven matched findings the alternative explanations are: (a) the text reports a different model, subset or version; (b) the table reports a different scale; (c) a rounding or transcription error. The paper names no alternative model, subset or version for either value, and the table's own SE and t value agree with the table's own beta for H6, which rules out a rounding explanation for H6. The range comparisons do not depend on rounding, because the gaps are far larger than the half-unit tolerance.

Not sealed, with reasons.

- Subgroup shares (social and natural sciences). Both reproduce by hand, as stated above, but the flow mode needs counts in a named unit, and the paper prints no counts for these shares.
- H5 (SO to absorptive capacity). Table 2 prints beta 0.075, SE 0.039, t 1.930 and CI (0.002 to 0.157), and the text states p < 0.05. The two-tailed p for t = 1.930 is 0.054 at df 870 and 0.054 at large df, while the one-tailed p is 0.027. The paper does not state whether its test is one- or two-tailed, and the CI is a bootstrap percentile interval, so the p value depends on an unstated test. The row is therefore not sealed. It sits near the 0.05 threshold.
- Discriminant validity. The text says correlations were "all less than the square root of the AVE within one dimension". The printed correlation between Cognition and Non-cognition is 0.802. The square root of the Cognition AVE (0.595) is 0.771, below 0.802; the square root of the Non-cognition AVE (0.646) is 0.804, above 0.802. Under the Fornell-Larcker reading that both dimensions must exceed the correlation, the statement fails for Cognition. The derived square roots are not printed, and no kernel mode tests this criterion, so the row is listed here only.
- Table 1, Tacit alpha. The printed value is "0/908", apparently a typographical error for 0.908. It does not change any sealed extreme.
- Table 2 bootstrap intervals. The printed intervals are not symmetric about the betas (H1 interval 0.274 to 0.425 around beta 0.342). This is consistent with percentile bootstrap intervals, which the paper's bootstrap method implies. They were not tested against normal intervals.
- Inner Model paragraph. The phrase "(p = 0.279)" follows a sentence about effect sizes and no printed statistic is attached to it, so it cannot be tested.
- Q2 (0.421 and 0.447), R squared and fit indices (SRMR 0.055, NFI 0.912). These are not printed in any table and cannot be recomputed from the printed values.
- Sample arithmetic. 532 + 341 = 873 and 873 / 1000 = 87.3%, both consistent. These are count sums, which are not substantive checks, so they were not sealed.
- VIF range. The text gives 1.413 to 1.930, matching the minimum and maximum in Table 2. Consistent; not sealed as a separate check.

## Limitations & Scope of Verdict

The verdict covers only what the paper prints in its text and tables. The respondent data, the questionnaire items, the loadings and the full correlation matrix beyond Table 1 are not available here, so the CFA and the composite reliability values cannot be recomputed from their inputs. The structural tests rely on bootstrap intervals whose resampling details are reported only as a count of 5,000 resamples. The H5 p value depends on an unstated test, so the paper's significance statement for that path is not verdict-bearing here.

The FINDING_CONFIRMED verdict is provisional. Its seven sealed findings are text-table mismatches: one moderating coefficient and six reliability and validity range bounds. None of them changes a path's direction, its p < 0.001 significance, or the model-fit statements, and the abstract contains none of the numbers involved, so the headline impact is recorded as does_not_affect_headline. The six Table 2 t values reproduce within rounding and were sealed as passing checks. The subgroup breakdowns reproduce by hand and were not sealed.
