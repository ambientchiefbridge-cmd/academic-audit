# Audit Report: Interpretable deep learning translation of GWAS and multi-omics findings to identify pathobiology and drug repurposing in Alzheimer's disease.

- Work ID: `clin-pmc9837836`
- Track: `clinical-trials`
- DOI: `10.1016/j.celrep.2022.111717`
- PMCID: `PMC9837836`
- Journal: Cell reports

## Target Work & Canonical Source Anchors

The audited work is a computational study published in Cell reports in 2022 (DOI `10.1016/j.celrep.2022.111717`, PMCID PMC9837836). It combines GWAS and multi-omics data to rank Alzheimer's disease risk genes and reports observational drug associations from electronic patient cohorts for four candidate drugs. The canonical source for this audit is the JATS XML of the article, anchored as `pmc_pmc9837836` with SHA-256 `1086147967b7654bdd93b65af8793f1a92a94cdc8b7d51ca7fae3dac422d844f` (see `source_snapshot.json`). The snapshot also lists four ClinicalTrials.gov records cited in the text. Those records were not used for any recomputation in this bundle.

The main text reports eight overall odds ratios (labelled OR) with 95% confidence intervals: four comparisons against propensity-score-matched non-users and four active-comparator comparisons. The precheck found seven supplement files, including the Table S6 series that holds the detailed counts. The supplements were not used for any recomputation here, so every value in this bundle comes from the main text or the figure legend. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Eight overall ratios were sealed as checks `chk-1` through `chk-8`, each with a verified `source_locator` produced by `desk.py quote`. The printed values are: chk-1 ibuprofen versus matched non-ibuprofen users, 0.80 (0.74 to 0.87); chk-2 gemfibrozil versus matched non-gemfibrozil users, 0.76 (0.70 to 0.84); chk-3 cholecalciferol versus matched non-cholecalciferol users, 0.87 (0.82 to 0.91); chk-4 ceftriaxone versus matched non-ceftriaxone users, 0.86 (0.78 to 0.95); chk-5 gemfibrozil versus simvastatin, 0.57 (0.51 to 0.63); chk-6 ibuprofen versus aspirin, 0.78 (0.66 to 0.91); chk-7 cholecalciferol versus ergocalciferol, 0.85 (0.73 to 0.99); and chk-8 ceftriaxone versus ciprofloxacin, 1.08 (0.94 to 1.25).

The Methods sentence that governs how these ratios were produced is recorded in each check's `methods_quote` field. It states that propensity-score-stratified Cox proportional hazards models were used for inference, and it adds, in parentheses, that Fisher's exact test was used for the odds ratios. The Results label the same quantities as odds ratios. The audit kept the printed label (`ratio_kind` set to OR) and did not assume either model.

## Deterministic Forensic Verification

The check type was `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with two decimals and a 95% level. For each printed ratio, the kernel-style arithmetic computes the geometric midpoint of the printed interval, sqrt(lower times upper), and asks whether that midpoint can reproduce the printed ratio once every printed value is allowed its half-unit rounding of 0.005. Row counts: I ran 14 midpoint rows in total, eight overall (sealed as chk-1 to chk-8) and six subgroup rows (ibuprofen in White and Black participants; cholecalciferol in female, male, White and Black participants), which I computed but did not seal. Within the sealed rows, all eight overlap their printed rounding bins. The bundle therefore has eight sealed checks, all passing, and the verdict is REPRODUCED_CLEAN on those eight.

The eight sealed rows (derived values are the nominal midpoint and the midpoint range; printed values are the ratio and interval) are:

| Check | Comparison | Printed OR (CI) | Nominal midpoint | Midpoint range | Overlap with printed bin | Result |
| --- | --- | --- | --- | --- | --- | --- |
| chk-1 | Ibuprofen, matched | 0.80 (0.74 to 0.87) | 0.8024 | 0.7974 to 0.8074 | 0.7974 to 0.8050 | pass |
| chk-2 | Gemfibrozil, matched | 0.76 (0.70 to 0.84) | 0.7668 | 0.7618 to 0.7718 | 0.7618 to 0.7650 | pass, upper bin edge |
| chk-3 | Cholecalciferol, matched | 0.87 (0.82 to 0.91) | 0.8638 | 0.8588 to 0.8688 | 0.8650 to 0.8688 | pass, lower bin edge |
| chk-4 | Ceftriaxone, matched | 0.86 (0.78 to 0.95) | 0.8608 | 0.8558 to 0.8658 | 0.8558 to 0.8650 | pass |
| chk-5 | Gemfibrozil vs simvastatin | 0.57 (0.51 to 0.63) | 0.5668 | 0.5618 to 0.5719 | 0.5650 to 0.5719 | pass |
| chk-6 | Ibuprofen vs aspirin | 0.78 (0.66 to 0.91) | 0.7750 | 0.7699 to 0.7800 | 0.7750 to 0.7800 | pass, lower bin edge |
| chk-7 | Cholecalciferol vs ergocalciferol | 0.85 (0.73 to 0.99) | 0.8501 | 0.8451 to 0.8552 | 0.8451 to 0.8550 | pass |
| chk-8 | Ceftriaxone vs ciprofloxacin | 1.08 (0.94 to 1.25) | 1.0840 | 1.0789 to 1.0890 | 1.0789 to 1.0850 | pass |

The largest gap between a nominal midpoint and its printed ratio is 0.0068 (chk-2). The kernel flags a row for asymmetry only when the rounding ranges do not overlap, the gap exceeds the larger of 0.0125 and 3% of the ratio (0.0171 to 0.0324 across these rows), and the gap is at least 0.35 standard errors on the log scale. No sealed row meets any of the three conditions.

The six subgroup rows were computed the same way and also overlap their printed bins. They were not sealed because the subgroup analyses are not part of the eight overall comparisons that the verdict covers.

For the printed p-values I also recomputed a Wald p from each interval on the log scale, using z = 1.959964. The results are reported in the falsification section and were not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a symmetry test. A symmetric log-scale interval has its midpoint at the point estimate, so the geometric mean of the printed bounds should reproduce the printed ratio. The check tolerates the printed rounding of the ratio and of both bounds. The sensitivity bound is the range of midpoints produced by moving each printed value by plus or minus 0.005. For every sealed row that range meets the printed rounding bin, so no counterfactual value is needed to reproduce a printed ratio. The value that reproduces each printed ratio within rounding is the printed ratio itself.

Two derived values were checked against the text. The printed OR of 0.57 corresponds to a 43% reduction (1 minus 0.57), which matches the figure given in the summary paragraph. The protein count sentence gives 16,214 of annotated proteins with multiple GO terms; 16,214 divided by 16,736 is 96.9%, and 16,214 divided by 16,720 is 97.0%. Both round to the printed 97%. These percentages are derived from printed counts, not from figures.

## Falsification Checks & Alternative Explanations

The first alternative is that the ratios came from Fisher's exact (conditional) analysis rather than a Wald-type interval. That method does not guarantee a symmetric log-scale interval. The sealed check therefore tests symmetry only. A pass shows the printed intervals are arithmetically compatible with the printed ratios under symmetry. It does not validate the inference method, and the paper's Methods do not settle which method produced the intervals.

The second alternative is that the ratios are hazard ratios from the Cox model named in the Methods and labelled odds ratios in the Results. The midpoint arithmetic is identical for either label, so the label does not change any sealed result.

The observations below were recorded and not counted, following the routine's rules:

1. Three printed p-values differ from a Wald p computed at the nominal printed values, but each is reachable within rounding. Ceftriaxone versus ciprofloxacin prints p = 0.263; the nominal value is 0.290 and the rounding range is 0.247 to 0.298. Ibuprofen in Black participants prints p = 0.639; the nominal value is 0.657 and the range is 0.637 to 0.646. Cholecalciferol in males prints p = 0.636; the nominal value is 0.615 and the range is 0.600 to 0.645. Each range moves both bounds within their half-unit, takes the ratio as the geometric midpoint, and keeps only midpoints that round to the printed ratio. These are not discrepancies.
2. The Wald p-values for the other sealed rows fall inside the range implied by their intervals. Chk-1, chk-2, chk-3 and chk-5 print p < 0.001, and their derived values are below 0.0001. Chk-4 (printed 0.003, derived 0.0016 to 0.0047), chk-6 (printed 0.002, derived 0.0012 to 0.0026) and chk-7 (printed 0.039, derived 0.0306 to 0.0432) also agree with their printed values.
3. The gemfibrozil versus simvastatin comparison is reported as p < 0.0001 in the summary paragraph that precedes the graphical abstract and as p < 0.001 in the Results. Both report significance, so this is not counted.
4. The Results give 16,720 proteins in the human interactome, while the STAR Methods give a network of 17,706 proteins with 16,736 annotated. The populations are not clearly the same, so the difference is not counted.
5. Several quantities cannot be recomputed from the main text. The Spearman correlation of r = 0.44 with p = 1.86 × 10^-24 does not print its sample size. The enrichment p-values do not print their denominators. The AUC values and the stated percentage gains in AUC depend on values in the supplement or figures.

Whole-row duplication was checked by inspection. The sealed rows have distinct numeric tuples, and the only table in the main text is a resource list with no statistics, so no cloned tuple was found.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the eight sealed overall ratios, tested for symmetry on the log scale against their printed intervals and rounding. It does not cover the supplements, the subgroup ratios that were computed but not sealed, the p-values (which were compared but not counted), the AUC or enrichment results, the network model, or the training procedure. It also does not assess confounding control, the choice of comparators, or whether the drug associations are causal. The verdict describes arithmetic consistency of the printed numbers and makes no claim about the correctness of the underlying analyses or about the biological conclusions the paper draws.
