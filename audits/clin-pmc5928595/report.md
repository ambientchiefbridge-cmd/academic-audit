# Audit Report: Cardiovascular disease risk factor responses to a type 2 diabetes care model including nutritional ketosis induced by sustained carbohydrate restriction at 1 year: an open label, non-randomized, controlled study.

- Work ID: `clin-pmc5928595`
- Track: `clinical-trials`
- DOI: `10.1186/s12933-018-0698-8`
- PMCID: `PMC5928595`
- Journal: Cardiovascular diabetology

## Target Work & Canonical Source Anchors

- `pmc_pmc5928595` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5928595&retmode=xml` (SHA-256: `f0c23d52d0e01d27b4a94cfe5cafc1812ac08799d9323e3ca0ea7a14c82b49b3`)
- `ctgov_nct02519309` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02519309` (SHA-256: `7a9697bbf6b64e001dc448a7c2b153773e2113854c035f9ab83156dbf9f25598`)

The target is an open-label, non-randomized, before-and-after study with a usual-care comparison group, registered as NCT02519309. The paper reports 262 adults with type 2 diabetes who began the continuous care intervention (CCI) and 87 participants in an independently recruited usual-care (UC) group. The text states that 218 CCI participants remained enrolled at 1 year, which the audit uses as the completer count. The cached source set contains the full text with two tables (Table 1, baseline characteristics; Table 2, 1-year changes) and two figures. The three supplement files that the paper references are not in the cached source set, so Tables S1 and S2 were not examined.

## Audited Claims & Verbatim Quotes

The audit tested whether the Table 1 percentages can be reconciled with the printed denominators as whole-number counts. The cells used are the CCI all-starter female percentage (66.8 ± 2.9, n = 262), the CCI completer female percentage (65.1 ± 3.2, n = 218), the UC all-starter female percentage (58.6 ± 5.3, n = 87), the UC completer female percentage (60.3 ± 5.5, n = 78), the CCI all-starter statin percentage (50.0 ± 3.1, n = 262), the CCI completer statin percentage (51.8 ± 3.4, n = 218), the UC all-starter statin percentage (58.6 ± 5.3, n = 87), and the UC completer statin percentage (54.8 ± 5.8, n = 73). Each cell was located with the quote tool and is recorded in the proof file. The denominators are stated in the text as "Two-hundred eighteen (83%) participants remained enrolled in the CCI group at 1 year" and "An independently recruited UC group of 87 T2D participants." The analysis convention is stated in the Methods as "Unless otherwise noted, results presented are intention-to-treat analyses (all starters) with missing values estimated by imputation."

## Deterministic Forensic Verification

Printed values are the Table 1 percentages and sample sizes, the Table 2 means, standard deviations, differences and p-values, and the stated 262 and 218 counts. Derived values are the integer counts, the dropout counts (262 minus 218 gives 44 for CCI; 87 minus 78 gives 9 for UC female; 87 minus 73 gives 14 for UC statin), and the p-values recomputed from printed standard deviations and sample sizes. No value was read from a figure image.

Four contingency checks (chk-1 to chk-4) were run. For each printed percentage, exactly one integer count out of its printed denominator rounds to the printed value. The derived two-by-two decompositions reconcile to the printed totals of 262 and 87 and to the completer counts of 218, 78 and 73. All four checks returned a clean result from the kernel.

Recomputed unadjusted two-sample tests for completers (Welch method, from printed SDs and sample sizes) differ from several printed p-values: rows HbA1c (printed 4.4e-16, recomputed 4.8e-13), LDL-C (printed 0.0003, recomputed 0.0005), DBP (printed 0.01, recomputed 0.0048), large VLDL-P (printed 0.001, recomputed 0.0004), and HDL-C (printed 1.7e-10, recomputed 3.1e-10 at the derived difference of 10 against a printed 9). In each row the significance decision is the same at 0.05 and at the paper's Bonferroni threshold of 0.0019. These are recorded and not counted.

The unadjusted completer comparison of the triglyceride to HDL-C ratio (printed difference -2.8 ± 2.2, printed p 3.1e-10) was recomputed on the untransformed scale as a difference of -2.7 with p 0.22. The table footnote and the Methods state that this ratio's p-values come from log-transformed data, so the printed p is not recomputable from printed values. Triglycerides and hsCRP are handled the same way and were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A percentage would fail the count test if no integer count at its printed denominator rounded to it. The eight percentages above each have exactly one such count. One printed value has none: the CCI completer antihypertensive percentage of 68.4 at n = 218. The nearest counts give 149/218 = 68.35 percent (which rounds to 68.3) and 150/218 = 68.81 percent. The gap to the rounding interval is 0.0014 point, below the 0.2-point threshold, so this is recorded and not counted.

The UC completer cIMT change is internally inconsistent. The printed change is 0.004 mm (SD 0.041, n = 68). The printed completer baseline (0.680 mm, n = 68) and 1-year mean (0.680 mm, n = 68) imply a change of 0.000 mm, with rounding bounds of plus or minus 0.001 mm. The contradiction is one cell against two others, so it is recorded and not counted.

Table 1 all-starter means were not used for consistency checks, because they summarize observed values for subsets that differ from the imputed analysis set.

## Falsification Checks & Alternative Explanations

The dropout splits are inferred. The checks test only whether a consistent whole-number split exists, not what the actual split was. Each printed percentage has one matching count, so a different count would have to break the printed rounding.

The value 58.6 ± 5.3 appears in both the UC female row and the UC statin row, with n = 87 in each. The rows differ in every other cell, so this is not a copied row. The count 51 of 87 reproduces both percentages, so the repeated value is arithmetically consistent rather than contradictory.

The completer denominators vary by row (78 for the female row and 73 for the statin row in the UC group). Each check uses the denominator printed for its own row.

## Limitations & Scope of Verdict

The clean verdict covers four Table 1 count-sum reconciliations. It does not validate the paper's test statistics, its adjusted (ANCOVA) estimates, its multiply imputed all-starter tests, its McNemar tests for medication proportions, or its log-transformed tests, none of which can be recomputed from printed values. The unadjusted completer p-values were recomputed only to find decision changes, and none was found. The supplement tables were not available. The audit makes no statement about study design, the choice of comparison group, or the effects of the intervention.
