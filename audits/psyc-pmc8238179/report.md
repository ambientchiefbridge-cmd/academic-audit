# Audit Report: College from home during COVID-19: A mixed-methods study of heterogeneous experiences.

- Work ID: `psyc-pmc8238179`
- Track: `psychology`
- DOI: `10.1371/journal.pone.0251580`
- PMCID: `PMC8238179`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The target is a PLOS ONE mixed-methods study of undergraduate engineering and computer science students during the spring 2020 remote term at a large public university in the Pacific Northwest. The canonical source is the JATS full text cached as `PMC8238179_fullText.xml` (`jats_xml`). The article has two printed tables and four figures, and 13 supplement files are listed (S1 to S11 tables and related material). The supplements were not in the cache and were not used.

The study combines a 2019 cohort (253 participants, printed) and a 2020 cohort (147 participants, printed), with 90 participants in both cohorts (printed). Repeated surveys and experience-sampling data were analysed with linear regression and hierarchical linear models (printed, Methods). The Methods also report a Benjamini-Hochberg false discovery rate of 5% across 185 examined effects (printed).

The precheck found no fabricated-data or terminal-digit leads, no retracted references, and a linked GitHub data repository (`kskuehn/UWEXP_COVID`). The repository was not used in this audit.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four F and t tests in the 2019 and 2020 comparison and the within-person analysis are recomputed. The Results state, for example, "participants did not report significant linear within-person changes over the course of the term in measures of depressive symptoms ( F [df = 1, 141] = 3.81, p = .053)", and "within-person changes in anxiety ( F [df = 1, 89] = 6.29, p = .01)".

The coping analysis (Table 2) reports, for between-person problem-focused coping and depressive symptoms, "-0.47 -0.85 --0.09 -2.44 (144) .02*", and, for the same coping variable and depressed affect, "-0.10 -0.20 --0.10 -2.05 (144) .04". For the Stress column (between-person coping row), Table 2 prints "-0.58 -0.98-0.58 -2.84 (143) < .01*". The Results text states the between-person coping result as "greater use of problem-focused coping was associated with fewer depressive symptoms over time (b = -0.47, t [df = 144] = -2.44, p = .02)".

## Deterministic Forensic Verification

The verification has three parts. The first is four recomputed `nhst` checks, all REPRODUCED_CLEAN. Each takes a printed F or t statistic with its degrees of freedom and recomputes an analytical two-tailed p-value. For F(1,398) = 0.05 the recomputed p is 0.8232, which rounds to the printed .82. For F(1,89) = 6.29 the recomputed p is 0.014, which rounds to the printed .01. For F(1,141) = 3.81 the recomputed p is 0.0529, which rounds to the printed .053. For t(144) = 2.44 (the absolute value of the printed -2.44) the recomputed two-tailed p is 0.0159, which rounds to the printed .02.

The second part is two Table 2 rows for between-person coping that were examined but not counted as checks. They were sealed as defects in an earlier draft of this bundle and were removed on review, because the Methods do not state how intervals were computed and each pattern has a plausible typesetting explanation. For depressed affect, the printed estimate is -0.10, the printed 95% interval is -0.20 to -0.10, and the printed t is -2.05 with 144 degrees of freedom. A symmetric t-based interval centres on the estimate, so the printed interval centres on -0.15 rather than -0.10. The printed t and p are consistent with each other (recomputed two-tailed p = 0.0422), so the disagreement lies between the estimate and the interval. For the between-person row of the Stress column, the printed estimate is -0.58 and the printed interval is -0.98 to 0.58. That interval centres on -0.2, not -0.58, and it contains zero, while the printed t of -2.84 implies a much narrower interval. The printed interval as typeset may contain a sign or transcription error; this audit does not determine that.

The third part is a symmetric-interval feasibility sweep over all 24 coefficient rows of Table 2, computed in this audit. For each row the sweep asks whether any true estimate and t value, each rounding to its printed two-decimal value, produce a symmetric interval whose endpoints round to the printed endpoints, with the critical value taken at the printed degrees of freedom. Twenty rows are feasible under this rule. Four are not: between-person coping for depressed affect, the Stress column between-person row, the depressed-affect within-person row (estimate 0.00, interval -0.03 to 0.00), and the anxious-affect linear-growth row (estimate 0.01, interval 0.01 to 0.02, t = 2.29). None of the four was counted, for the reasons given in the falsification section.

The derived values in this section are the critical values at 144 and 143 degrees of freedom (about 1.9766 and 1.9767), the implied interval half-widths, and the recomputed p-values. These are derived, not printed. The sweep results are derived. No value was read off a figure image.

Several arithmetic checks on printed values in the text and Table 1 and 2 were also run. The printed odds ratio OR = 2.66 for b = 0.98 is consistent: exp(0.98) = 2.6645, and across the printed rounding of b (0.975 to 0.985) the odds ratio spans 2.6512 to 2.6778. The 2019 and 2020 percentages for white and women participants (31.2%, 49.8%, 28.6%, 55.1%) are each reproducible as integer counts out of 253 and 147 respectively.

A printed percentage in the Results does not reproduce. The text states that "the majority of 2020 participants (71.6%) participated in one or two previous years". Out of the printed 147 participants, the nearest integer proportions are 71.43% (105 of 147) and 72.11% (106 of 147); no integer count gives 71.6% at one decimal. The denominator may differ from the printed 147. This was seen but not counted, because no kernel check type takes a single percentage with its denominator in this form.

## Counterfactual Mechanism & Sensitivity Analysis

For the depressed-affect between-person row, the printed t and interval half-width together imply an estimate of -0.0519, and the printed estimate -0.10 together with the printed t implies an interval of roughly (-0.1964, -0.0036). Neither reading agrees with the printed interval (-0.20, -0.10). The printed interval midpoint is -0.15. Each of these values is derived from the printed table entries.

For the between-person row of the Stress column, the printed estimate and t give an expected interval of (-0.9837, -0.1763). If the printed upper bound were -0.18 instead of 0.58, the midpoint would equal the estimate -0.58. The implied t would then be -2.8662, against the printed -2.84. This is offered only as one possible reading; it is not a confirmed correction.

For the F and t checks, no counterfactual changes the printed significance decision. The recomputed p-values for the four clean checks lie on the same side of 0.05 as the printed values.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the two Table 2 findings is that the tables are typeset from a different model than the one described in the text. The degrees of freedom in Table 2 (144, 143, 1054, 2258, 2215, 2214) differ from those in the Results text for related outcomes (the text reports t with df = 2259 for ESM linear growth, for example). That difference is consistent with the tables and text drawing on different models, but the text does not say so explicitly. This is recorded, not resolved, and it is one reason the rows are not counted.

The second alternative is a symmetric-interval assumption that does not hold. The Methods do not say how confidence intervals were computed. A profile-likelihood or bootstrap interval would not be symmetric about the estimate, which would weaken the midpoint argument. This audit assumes Wald-type symmetric intervals, which is the usual convention for hierarchical linear model output. The assumption is stated because it is what makes the two counted rows incompatible.

The third alternative is an endpoint typesetting error, for example a dropped minus sign. The Stress column row has the appearance of such an error, and the depressed-affect row may also be one. The Table 2 note states only "☨ = Non-significant after applying Benjamini-Hochberg procedure." and gives no other convention for the intervals, so the footnote does not resolve either case. Because a dropped sign or a shifted endpoint is a typo-level explanation that the printed text cannot exclude, the two rows are reported as unresolved items and are not counted as defects.

The fourth alternative is that the one-tailed reading changes a p-value decision. This was checked for the anxious-affect linear-growth row (t = 2.29, df 2258, printed p < .01). Its recomputed two-tailed p is 0.0221, and its one-tailed p is 0.0111, so neither reading meets a strict p < .01. This row was not counted, because the verifier's two-decimal tolerance accepts the one-tailed reading and the tailing of the test is not stated. The text reports the same row as t = 2.40 with df 2259, which is a different statistic from the table's 2.29 with df 2258. Both values are reported without choosing between them.

The Levene's tests in the Results (for example F [df = 145] = 3.99 with p < .001) print one degrees-of-freedom value. Their numerator df is not given, so their p-values cannot be recomputed deterministically. They were not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on the four F and t tests from the Results text, each of which reproduces its printed p-value within two- or three-decimal rounding. The verdict does not cover Table 2. Two Table 2 rows for between-person coping (depressed affect, estimate -0.10 with interval -0.20 to -0.10, and the Stress column, estimate -0.58 with interval -0.98 to 0.58) print intervals that do not centre on the estimate. Under a symmetric Wald interval they are inconsistent with the printed t values, but the paper does not state the interval method, and a dropped minus sign or shifted endpoint would explain both. They remain unresolved items for the authors or a reader with the supplementary tables, which were not in the cache.

The Benjamini-Hochberg decisions, the 185-effect family, the hierarchical linear model outputs, the Levene's tests, the ESM linear-growth estimates in the text, and the supplementary tables were not recomputed, because the per-effect p-values and the model specifications are not fully printed. The 71.6% figure was seen but not counted. The audit reads only the JATS text and tables; the four figures were not read as images, and no value in this report was read off a figure. The audit makes no statement about the design, the sample, or the study's conclusions beyond the printed statistics.
