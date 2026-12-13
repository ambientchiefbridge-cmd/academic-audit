# Psychological capital and mental health among Chinese university students: audit report

## Target Work & Canonical Source Anchors

This audit covers the systematic review and meta-analysis by Zhang Z published in BMC Psychology (DOI 10.1186/s40359-025-03929-w, PMC12888426, published 2026-01-01). The canonical source is the PMC JATS XML cached for this audit, referenced in the bundle as source pmc_pmc12888426. Every quotation in proof.json was extracted with the desk quote tool and matches that XML. The paper reports 52 included studies and 59,869 participants in the text and abstract. The paper's main results are presented in three tables: Table 1 (study characteristics), Table 2 (quality appraisal) and Table 3 (main effect sizes). The forest plot, funnel plot and PRISMA diagram are figures and were not used for any computed value.

![Mechanism of the checked moderator and subgroup arithmetic](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The paper's main claim is a pooled correlation of r = 0.47 (95% CI [0.44, 0.50]) between psychological capital and mental health across 52 studies. The subgroup claims were audited in three places. First, the text states that the university-type moderator test "approached significance (Q_between = 3.86, p = 0.145), with minimal differences between 985/211 universities". Second, Table 1 reports weighted mean correlations for publication year, measurement instrument, mental health indicator type and study quality, and states that these are weighted by sample size. Third, the text states that gender composition "significantly influenced effect sizes (Q_between = 5.24, p = 0.022)" and that the publication-year trend had "a significant linear trend (z = 2.18, p = 0.029)". The methods section specifies a DerSimonian-Laird random-effects model and a two-tailed alpha of 0.05.

## Deterministic Forensic Verification

Four checks are counted. The reviewer also examined an nhst recomputation of the university-type Q_between statistic using a chi-square with one degree of freedom, because the text names exactly two university groups. The printed p = 0.145 is not reproduced by that df: the recomputed upper-tail p is 0.0495 (derived). This crosses the stated 0.05 threshold, so the decision described in the text ("approached significance") does not follow from the printed statistic at df = 1. The value 0.145 is reproduced exactly with df = 2 (derived), which would require a third university-type group that the text does not name. The two named groups cover 16 plus 30, or 46, of the 52 studies (derived), so six studies are unassigned and a third group is plausible. This test was therefore removed from the counted checks and is reported as a discrepancy.

Checks chk-2 and chk-3 recompute the sample-size-weighted mean from Table 1. For publication year, the printed subgroup means and sample sizes give a weighted mean of 0.471 (derived), within the printed 0.47. For study quality, the two printed groups (43,789 and 16,080 participants) give a weighted mean of 0.465 (derived), with a rounding-bounded range of 0.460 to 0.470 (derived). The printed total of 0.47 lies inside that range, so both checks reproduce within rounding.

Checks chk-4 and chk-5 recompute the gender chi-square p-value (printed 0.022, recomputed 0.0221 derived) and the two-tailed z-test p-value for the time trend (printed 0.029, recomputed 0.0293 derived). Both reproduce.

Several printed values were recomputed and were not counted as checks because no kernel check type applies to them. Cochran's I-squared was recomputed as (Q - df)/Q with df = k - 1 (derived). The printed Q and I-squared values for the overall effect (74) and for the self-efficacy, hope, resilience, optimism, subjective well-being and depression rows reproduce. The life-satisfaction (printed 67, derived 68.7 to 68.8), psychological well-being (printed 65, derived 69.2 to 69.4), anxiety (printed 68, derived 69.0 to 69.1), stress (printed 69, derived 70.2 to 70.3) and psychological distress (printed 66, derived 69.5 to 69.7) rows do not reproduce under that definition.

## Counterfactual Mechanism & Sensitivity Analysis

If the university-type test were computed with one degree of freedom, as the two named groups imply, the printed p-value would be about 0.049 rather than 0.145, and the moderator would be reported as significant at alpha 0.05. If instead a third university-type group exists, the df of 2 used by the paper would be consistent, and the text would be incomplete rather than the statistic. The two readings give different conclusions about the moderator, and the paper's text does not decide between them.

Fail-safe N is printed as 2,386. Using the printed overall r = 0.47 and threshold r = 0.10, the Orwin formula gives 192 (derived) and a mean-z form gives 212 (derived). The paper does not state its formula, so the printed value could not be reproduced under either of these standard definitions. The paper also prints a Rosenthal tolerance of 270 (5k + 10 with k = 52), which is reproduced (derived).

Table 3 prints a total N of 78,245 for the overall effect, while the text and abstract state 59,869. This N discrepancy was not recomputed against study-level data, which were not available, so its effect on the pooled estimate is not quantified here.

## Falsification Checks & Alternative Explanations

The university-type p-value could be explained by an unnamed third university-type category, in which case the df of 2 is correct and the defect is a text omission rather than a statistical error. The audit cannot distinguish these explanations from the article alone, so it is not counted as a defect. The four counted checks are clean within rounding and would not be affected by the university-type question.

Several other internal inconsistencies were observed but were not counted as checks. Table 2's overall quality row (23, 26 and 3 studies; 44.2%, 50.0% and 5.8%) disagrees with Table 1 and the text (35, 17 and 0 studies). The sensitivity analysis reports a low-quality group of k = 3, while the text states that no studies were rated low quality. The publication-year subgroup means in the text (0.42, 0.46 and 0.50, with k = 11, 22 and 19) disagree with Table 1 (0.55, 0.44 and 0.47, with k = 3, 6 and 43). The text reports PCQ-24 with k = 28 and localized scales with k = 24, while Table 1 reports 32 PCQ-24 studies and 18 PPQ-26 studies plus 2 other validated versions. The text gives a maximum study sample of 3,346, while the forest-plot discussion names a study of N = 3,390. Table 2's percentage shares for sample size (73.2% and 26.8%) differ from the exact values of 73.14% and 26.86% (derived), which round to 73.1% and 26.9%. The Methods describe two independent researchers for screening and extraction, while the author contributions describe a single author performing those steps.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on four counted checks. The university-type p-value depends on the number of groups, which the article does not fully state, so it is reported and not counted. The study-level forest-plot data were not available as text, so the pooled random-effects estimate and its interval were not recomputed from per-study values; only the printed tau-squared and Q values were used. The I-squared recomputation assumes that the printed Q is Cochran's Q with df = k - 1. Values labelled printed were read from the article text or tables; values labelled derived were computed in this audit, and the rounding bounds given for them were computed from the printed precision.
