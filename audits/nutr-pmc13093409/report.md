# Audit Report: Long-term adherence and changes in the Mediterranean and MIND diets in relation to dementia risk and cognitive function.

- Work ID: `nutr-pmc13093409`
- Track: `nutrition-epi`
- DOI: `10.1002/alz.71324`
- PMCID: `PMC13093409`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

- `pmc_pmc13093409` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13093409&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The target is a pooled prospective analysis of two cohorts, the Nurses' Health Study (NHS, 1980 to 2023) and the Health Professionals Follow-Up Study (HPFS, 1986 to 2023), relating long-term adherence to and four-year changes in the alternate Mediterranean (aMED) and MIND diet scores to dementia risk, objective cognitive function, and subjective cognitive decline. The canonical source is the cached PMC JATS XML. Precheck counted five tables, no figures, and two supplement references. The supplement tables (for example Tables S7 to S9) were not retrieved, so no value in this report is taken from them.

## Audited Claims & Verbatim Quotes

The Abstract states that the highest versus lowest MedDiet category had a hazard ratio of 0.79 (95% CI 0.73 to 0.84) for dementia, and that the MIND category had 0.86 (95% CI 0.81 to 0.91). The Abstract also states "0.75 to 1.59 fewer years of cognitive aging" and "40% to 42% lower risk of SCD". The Table 2 pooled row for aMED, Model 2, highest quintile reads "0.79 (0.73, 0.84)". The Table 3 aMED global cognition row, Model 2, reads "−0.35 (−0.49, −0.21)" per unit. The Table 2 footnote states "Fixed‐effect meta‐analysis of the results from NHS and HPFS." The Statistical analysis section states that hazard ratios "were estimated using Cox proportional hazards (PH) models".

## Deterministic Forensic Verification

Four checks were run, and all four returned REPRODUCED_CLEAN.

1. aMED pooled dementia hazard ratio, Model 2, highest quintile (Table 2, `table_ratio_and_subgroup`, point 0.79, interval 0.73 to 0.84). The geometric midpoint of the printed bounds is 0.783 (derived), with a rounding range of 0.778 to 0.788 (derived). The printed point is consistent only where the rounding ranges overlap, at about 0.785 to 0.788 (derived).
2. MIND pooled dementia hazard ratio, Model 2, highest quintile (Table 2, point 0.86, interval 0.81 to 0.91). The geometric midpoint is 0.859 (derived), with a rounding range of 0.854 to 0.864 (derived), which contains the printed 0.86.
3. aMED fixed-effect pooling (Table 2, `clinical_psych_algebra`, `meta_analysis_recalculation`). Inverse-variance pooling of the printed NHS (0.77, 0.70 to 0.83) and HPFS (0.84, 0.74 to 0.96) estimates gives 0.790 (0.736 to 0.849) (derived). The printed pooled 0.79 (0.73 to 0.84) differs from this face-value pooling at the interval bounds. Enumerating the plus or minus 0.005 rounding of all six printed inputs (729 combinations, derived), 76 combinations reproduce the printed pooled point and both bounds at their printed rounding. The printed pooled values are therefore reachable within input rounding.
4. aMED global cognition mean difference, Model 2 (Table 3, `regression_consistency`, point −0.35, interval −0.49 to −0.21). The point lies inside the interval, and the midpoint is −0.35 (derived).

A scan of all 230 printed estimate-and-interval triples in the five tables was also run. Each was checked on the log scale for ratios and on the linear scale for mean differences. One apparent exception was a linear row (0.70, 0.01 to 1.39) that the scan classified as a ratio. On the linear scale it is consistent, since the midpoint is 0.70 (derived). No other triple failed. These scan results are not counted as separate checks.

The Abstract values were also recomputed from the tables. The 0.75 to 1.59 fewer years of cognitive aging correspond to the Model 2 highest-quintile mean differences, with the smallest magnitude at −0.75 (MIND, TICS score) and the largest at −1.59 (MIND, verbal memory) (derived from Table 3). The 40 and 42 percent reductions in subjective cognitive decline correspond to pooled Model 2 highest-quintile relative risks of 0.60 (aMED) and 0.58 (MIND) (derived from Table 4). The 7 percent per-unit reduction in the aMED four-year change corresponds to the printed 0.93 in Table 5 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity of the aMED pooled estimate to rounding is the main point of interest. The printed point 0.79 sits outside the geometric midpoint of its printed interval (0.783, derived) by 0.007. The two are consistent only at the upper edge of the rounding range, so the printed values are at the boundary of what rounding can explain. The MIND row is not sensitive to rounding in this way.

The fixed-effect recomputation from the cohort-level estimates changes the pooled interval by about 0.006 at the lower bound and 0.009 at the upper bound (derived). These differences are of the size expected from rounding the six cohort inputs, and 76 of 729 rounding combinations reproduce the printed pooled values. The recomputation therefore does not establish that the printed pooled interval is wrong.

## Falsification Checks & Alternative Explanations

The methods quotes for the ratio and meta-analysis checks confirm the Cox model family and the fixed-effect pooling. The regression check quotes the statement that objective cognitive function and subjective cognitive decline were analyzed with the stated models. The pooled values were not recomputed from the cohort-level person-year counts, and the pooling may have used unrounded estimates or a different weighting, which the printed page cannot distinguish.

Discrepancies were recorded and not counted. They are listed here with derived values. The HPFS aMED dementia case counts in Table 2 sum to 2,939 (derived), while the Results text and the HPFS MIND row sum to 2,938. The total person-years in the Results text is 4,282,833, while the Table 2 rows sum to 4,282,831 for aMED and 4,282,832 for MIND (derived). The Abstract gives 86,740 women and 43,500 men, Table 1 gives 77,183 and 36,947 for its 2002 baseline, and the Methods give 121,700 and 51,529 enrolled. The analysis N for Table 2 is not printed, so the cohort used in each table cannot be fixed. The NHS MIND lowest-quintile (Q1) row in Table 2 reports 527,266 person-years. Table 1 gives a lowest-quintile MIND N of 11,447, and 43 years of follow-up at that N would allow 492,221 person-years (derived). The Table 1 categories are described as 2002 scores, which may differ from the categories used in Table 2, so this is recorded without a conclusion. The Table 4 column header reads "per unit increment" while its footnote describes a 3-unit increment, and the two descriptions were not reconciled.

## Limitations & Scope of Verdict

This audit covers the printed tables and text in the cached JATS XML. It does not cover the supplementary tables, the cohort-level person-year and event data, the spline and subgroup analyses described in the Methods, or the causal interpretation. The Wald-scale values named as derived were computed from printed intervals under a symmetric log-scale assumption that the paper does not state. The verdict of REPRODUCED_CLEAN applies to the four checks listed and does not assess the diet scores, the cohort design, or the causal claims.
