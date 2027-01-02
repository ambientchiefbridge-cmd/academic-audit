# Audit Report: Comparative safety and effectiveness of apixaban and rivaroxaban for treatment of cancer-associated venous thromboembolism: A retrospective cohort study.

- Work ID: `clin-pmc12494242`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004754`
- PMCID: `PMC12494242`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC12494242. The article is a retrospective new-user cohort study of adults with cancer-associated venous thromboembolism who started apixaban or rivaroxaban, drawn from two US claims databases, MarketScan and Medicare. Before weighting, the paper prints 6,097 MarketScan individuals and 4,492 Medicare individuals, which gives 10,589 in total and 6,329 apixaban and 4,260 rivaroxaban users across both databases. Outcomes are recurrent venous thromboembolism, major bleeding and clinically relevant non-major bleeding. Effects were estimated with inverse-probability-weighted Cox models and pooled across databases with a fixed-effects meta-analysis.

No trial registration is reported for this cohort, so the registry check does not apply. The supplementary file S1 was not retrieved, so the database-specific estimates and sensitivity analyses in it could not be checked. The figure images were not read. The inverse-probability weights and the microdata are not published, so the weighted columns and the weighted hazard ratios cannot be recomputed. Everything checked here is printed in the article itself.

## Audited Claims & Verbatim Quotes

The audited claims are the before-weighting counts and percentages in Table 1, the cohort totals in the Abstract and Results, the age and diagnosis blocks, the standardized mean differences, and the six-month hazard ratios with their confidence intervals and p-values. The verbatim quotes used by the deterministic checks are the printed Table 1 cells (for example 1,359 (37.7) for MarketScan apixaban aged 18 to 54), the printed cohort headers (for example Apixaban (N = 3,608) and Medicare rivaroxaban N = 1,771), the footnote stating that after-weighting sample sizes are sums of stabilized weights, and the Methods sentence identifying index events by ICD-10-CM codes for pulmonary embolism or deep vein thrombosis.

Five contingency checks were sealed as reproduced clean. Each covers one Table 1 block in one database-arm column: MarketScan apixaban age groups, MarketScan rivaroxaban age groups, Medicare apixaban age groups, Medicare rivaroxaban age groups, and the Medicare apixaban VTE diagnosis rows. Each binds every printed count and percentage to its own printed denominator.

## Deterministic Forensic Verification

Every percentage in the four before-weighting columns of Table 1 was recomputed from its printed count and printed denominator. 172 count and percentage cells were run. All 172 reproduce at one decimal, with no half-unit slack used.

The unweighted counts sum exactly to the printed N in the region, setting, VTE risk-scale and cancer-type blocks, which is sixteen block-by-column sums. The age groups also sum exactly in all four columns. The Medicare VTE diagnosis rows sum exactly to N in both Medicare columns.

The MarketScan VTE diagnosis rows do not close. Apixaban has 1,604 plus 2,089, which is 3,693 against N = 3,608, an excess of 85. Rivaroxaban has 939 plus 1,597, which is 2,536 against N = 2,489, an excess of 47. The percentages printed beside these rows reproduce on the printed N, so the counts carry the excess. These two blocks are listed as unsealed. The paper does not say that the PE-with-or-without-DVT row and the DVT-only row are mutually exclusive, and the audit rule does not allow a sum to be treated as a partition on that basis alone.

The standardized mean differences were recomputed for all 92 printed values from the printed counts or the printed means and standard deviations. All agree within rounding. The Medicare falls row (0.02) reproduces from its exact counts, and the Medicare VTE bleed score row (0.22) agrees within the rounding of its printed mean and standard deviation.

The six-month hazard ratios, confidence intervals and p-values in the Abstract and Results were checked by hand. Seven triples were tested, including 0.84 (0.74 to 0.96) with p = 0.009 and 0.66 (0.40 to 1.11) with p = 0.11. For each, the printed p-value lies within the range implied by the confidence interval under one-decimal rounding of its bounds, and each hazard ratio lies within the geometric midpoint range of its interval. The pooled estimates themselves were not refit because they depend on the unpublished weights.

The Discussion figure of one non-major bleeding event prevented for every 17 individuals reproduces from the printed rates, but only if the rates are read as per 100 person-years, which the text does not state. The phrase approximately 58 per 1,000 individuals is one unit below the range implied by the printed rate difference under that reading, and it is stated as approximate, so it is not sealed.

Rows run: 172 Table 1 count and percentage cells, 92 ASMD values, 7 hazard ratio triples, and the count-sum blocks in all four columns. Rows sealed: 5 contingency checks covering 14 cells. Rows listed as unsealed: 2 VTE diagnosis blocks and the weighted columns.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (diagrams/mechanism.svg) shows the two MarketScan diagnosis rows against their totals. If the rows were allowed to overlap, at least 85 apixaban patients and 47 rivaroxaban patients would have to appear in both rows for the printed counts to be consistent with the printed totals, since each patient still has to appear somewhere. The label DVT only suggests the rows are meant to be exclusive, but that is an inference from the label, not a statement in the paper.

The excess cannot be explained by a one-digit transcription error. A change to a single digit alters a printed count by a multiple of a power of ten, and neither 85 nor 47 is such a multiple, so no single-digit change in either row closes the gap. The Medicare columns, in which the same two rows sum exactly to N, point the other way: the rows behave as a partition in that database, which makes a MarketScan-specific coding or extraction difference the more likely explanation.

If the rows were exclusive and the excess were a counting error, the error would sit in the diagnosis covariate that enters the propensity model. The article's weights and analysis code are not published, so the effect of any such error on the weighted hazard ratios cannot be estimated from the printed material. The audit therefore makes no claim about the direction or size of any effect on the reported hazard ratios.

## Falsification Checks & Alternative Explanations

Three alternatives were considered for the MarketScan excess. First, a transcription error in one printed count. This is unlikely for the reason above: no single-digit change closes either gap. Second, a rule that excludes some patients from the diagnosis column but not from the cohort total. The article states no such rule, and the Medicare columns show no gap, so a general exclusion rule would have to apply only to MarketScan. Third, non-exclusive diagnosis labels, with patients counted in both rows. This is consistent with the numbers and with the label set, but the paper does not state it, so it remains an open question for the authors.

The before-weighting percentages all reproduce, which rules out a systematic rounding or denominator error across Table 1. The after-weighting columns are sums of stabilized weights and cannot be checked from printed values. The large shift in the Medicare cancer-type row, from 16.6% hematological before weighting to 86.9% after weighting with an ASMD of 0.00, is recorded here as an observation. It is not a finding, because the weights that produce it are not published.

Checks that were run and passed: the five sealed contingency checks, the 92 standardized mean difference recomputations, and the seven hazard ratio, interval and p-value triples. Checks that could not be run: the pooled and database-specific hazard ratios, the supplementary tables, the figures and the weighted analyses.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the deterministic content that could be checked from the published article. It is not a judgment of the clinical conclusions, the study design or the quality of the weighting. The unweighted Table 1 counts and percentages reproduce, and the text's hazard ratios are internally consistent with their intervals and p-values. Two MarketScan diagnosis blocks do not sum to the cohort size, and because the paper does not state that their rows are exclusive, that mismatch is unresolved rather than a sealed finding. The after-weighting columns, the pooled hazard ratios and the supplementary analyses were not verified, and none of them can be rerun without the weights and microdata. Figures were not read. The verdict covers only the printed numbers checked here.
