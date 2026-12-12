# Audit Report: A Phase II Study of Fornix Deep Brain Stimulation in Mild Alzheimer's Disease.

- Work ID: `clin-pmc5026133`
- Track: `clinical-trials`
- DOI: `10.3233/jad-160017`
- PMCID: `PMC5026133`
- Journal: Journal of Alzheimer's disease : JAD

## Target Work & Canonical Source Anchors

The target is a 2016 report in the Journal of Alzheimer's disease describing a randomized, double-blind trial of bilateral fornix deep brain stimulation in patients with mild Alzheimer disease. The trial is registered as NCT01608061. Two canonical sources were cached at retrieval and hashed: the PMC JATS XML (`pmc_pmc5026133`, SHA-256 `eb572b529a22893f70413f31e629ad448d695ba0c3a6527270208bcfced0d315`) and the ClinicalTrials.gov v2 record (`ctgov_nct01608061`, SHA-256 `7ce976af813db8be8120af139025af905baf3b516a279bdd32a83b5b4d07c790`).

The paper prints 21 participants per arm in Table 1, and the age-band rows of Table 4 sum to 21 per arm at baseline. The abstract prints 42 patients in total, which matches 21 plus 21. Precheck found no supplement files, no retracted references, and no linked code repositories. Precheck counted two figures; no value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The audit tested only numbers printed in the tables and one methods sentence. Each quote below was extracted with the verified quote tool.

- Table 4 (`jad-54-jad160017-t004`), Pre-Central Gyrus, baseline: "6.57 ± 1.55" (age under 65, n 6, off stimulation), "6.61 ± 0.76" (age under 65, n 6, on stimulation), "6.11 ± 2.50" (age 65 or older, n 15, off), "5.36 ± 2.17" (age 65 or older, n 15, on).
- Table 3 (`jad-54-jad160017-t003`), Pre-Central Gyrus, baseline: "6.2 ± 2.2" (off) and "5.7 ± 1.9" (on).
- Table 4, Hippocampus, baseline: "4.66 ± 0.74" (under 65, n 6, off), "4.85 ± 0.45" (under 65, n 6, on), "3.94 ± 1.49" (65 or older, n 15, off), "3.67 ± 1.50" (65 or older, n 15, on).
- Table 3, Hippocampus, baseline: "4.1 ± 1.3" (off) and "4.0 ± 1.4" (on).
- Table 1 (`jad-54-jad160017-t001`), CDR total score: "71% (15/21)" and "62% (13/21)" at CDR 0.5; "29% (6/21)" and "38% (8/21)" at CDR 1.
- Methods (`sec0010`): "Between-group comparisons for change from baseline were made using t -tests and 2-sided p -values at each time point."

The printed values are the only inputs. Table 3 prints no sample size, so the whole-cohort checks assume the 21 per arm stated in Table 1. The subgroup sizes in Table 4 sum to 21 per arm, which supports that assumption.

## Deterministic Forensic Verification

Five checks were run. Each returned REPRODUCED_CLEAN with no anomalies.

Checks 1 to 4 use the `table_ratio_and_subgroup` check in its subgroup mode. Each asks whether the two age-band rows in Table 4 reproduce the whole-cohort mean and SD printed in Table 3 for the same region at baseline. The verifier computes a sample-size-weighted mean of the subgroup means and an ANOVA-form pooled SD from the subgroup SDs. The tool uses a half-width of 0.05 for one-decimal totals.

Check 5 uses the `contingency` check on the 2 by 2 CDR table. Rows are CDR 0.5 and CDR 1; columns are off and on stimulation, with counts 15 and 13 for CDR 0.5 and 6 and 8 for CDR 1. Column totals are 21 and 21 as printed. The four printed percentages were tested at zero decimals against their stated denominators.

Derived results, computed by the verifier and by a separate script from the printed values:

- Pre-central gyrus, off: weighted mean 6.2414 against printed 6.2 (gap 0.0414); pooled SD 2.2408 against printed 2.2.
- Pre-central gyrus, on: weighted mean 5.7171 against printed 5.7 (gap 0.0171); pooled SD 1.9431 against printed 1.9.
- Hippocampus, off: weighted mean 4.1457 against printed 4.1 (gap 0.0457); pooled SD 1.3424 against printed 1.3.
- Hippocampus, on: weighted mean 4.0071 against printed 4.0 (gap 0.0071); pooled SD 1.3871 against printed 1.4.

For check 5, the percentages are 15/21 = 71.43, 13/21 = 61.90, 6/21 = 28.57 and 8/21 = 38.10 (derived). Each lies inside the window implied by its printed value at zero decimals. The verifier also computed uncorrected chi-square, Yates-corrected chi-square and Fisher exact p-values for the 2 by 2 table: 0.5127, 0.7434 and 0.7442 (derived). The paper prints no p-value for this comparison, so no p-value decision was compared.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation path for checks 1 to 4. For a mean row to be flagged, the printed whole-cohort mean would need to differ from the weighted subgroup mean by more than 0.10, which is twice the 0.05 half-width (derived threshold). None of the four gaps reached that threshold; the largest was 0.0457 (hippocampus, off).

A tighter bound was also computed. The Table 4 subgroup means are printed to two decimals, so their weighted average can move by at most 0.005 (derived). Intersecting that band with each printed total's one-decimal window gives non-empty ranges: [6.2364, 6.2464] for pre-central off, [5.7121, 5.7221] for pre-central on, [4.1407, 4.1500) for hippocampus off, and [4.0021, 4.0121] for hippocampus on (derived). The hippocampus off range is the narrowest, and its upper edge sits at the printed window's exclusive limit of 4.15, so that row is consistent but has almost no margin.

The SD check flags only when the printed total SD falls outside the feasible range from the ANOVA identity. The verifier's feasible ranges were [2.188, 2.293] (pre-central off), [1.884, 2.001] (pre-central on), [1.284, 1.400] (hippocampus off) and [1.326, 1.448] (hippocampus on). All four printed SDs fall inside their ranges (tool output, derived).

For check 5, the printed 71% is reproduced by 15 of 21 and the printed 29% by 6 of 21, so no alternative count is needed to explain the printed figures.

## Falsification Checks & Alternative Explanations

Each clean check carries the methods quote, which is the only field required for a REPRODUCED_CLEAN verdict. The quoted sentence states that between-group change comparisons used t-tests. The arithmetic checks do not depend on that choice, because they use only printed means, SDs and sample sizes.

Alternative explanations considered:

1. Rounding of the whole-cohort values. The checks used the coarser one-decimal half-width for totals, which is looser than the two-decimal precision of the subgroup rows. A real inconsistency would therefore have had to exceed the looser bound, which makes the clean result conservative.
2. Different denominators for Table 3. Table 3 prints no sample size. The subgroup sizes sum to 21 per arm, matching Table 1. The missing-data flag was left false, so any sample-size mismatch would have been reported; none was.
3. Month 6 attrition. Table 4 prints n = 14 (off) and n = 13 (on) for the age 65 or older change rows, against n = 15 at baseline. The baseline checks here do not use those rows, so this attrition does not affect them. The printed change rows were not checked.
4. Table 2 totals. The adverse event table was not recomputed in this audit.

## Limitations & Scope of Verdict

The verdict covers five arithmetic checks on printed values: four baseline reconciliations between Table 3 and Table 4 for two regions, and one percentage check on the Table 1 CDR distribution. It does not verify the between-group p-values in Table 3 or Table 4 at months 6 and 12, because those tests depend on per-group sample sizes and standard errors that the table footnotes do not fully print. The verdict also does not assess the primary analysis, the adverse event totals in Table 2, the registry record against the paper's outcomes, or whether the chosen statistical methods are appropriate. No supplementary data were available, so no supplement-based check was run.

The verdict describes internal arithmetic consistency of the printed numbers. It does not establish whether the trial's results are correct, and it does not extend to unprinted data.
