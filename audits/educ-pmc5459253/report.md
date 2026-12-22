# Audit Report: Development and Validation of the Homeostasis Concept Inventory

- Work ID: `educ-pmc5459253`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-10-0305`
- PMCID: `PMC5459253`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The audited article is the 2017 CBE Life Sciences Education report that develops and validates the Homeostasis Concept Inventory (HCI), a 20-item multiple-choice instrument for undergraduate physiology. The canonical source is the PubMed Central JATS XML record, `pmc_pmc5459253` (`jats_xml`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5459253&retmode=xml`, SHA-256 `7eb3e830536a32334f4ee2627142641a78d8b91d30851badb02892cf0615f9b5`). Every quotation and table cell in this bundle was extracted from that cached record with `desk.py quote`.

The paper reports several samples. The main validation sample is 669 students, which the text states is the undergraduate group in the graduate comparison. The remaining groups are a 10-person graduate comparison group, a 16-student pretest and posttest group, a 45-student comparison group that had not been taught homeostasis, and a separate 45-student test-retest sample. Precheck found five tables, seven figures, one supplement file and one linked code repository. It found no retraction, Expression of Concern, or PubPeer entry in the metadata it could read. Its Crossref reference lookup returned HTTP 400, so reference-level retraction screening did not complete.

## Audited Claims & Verbatim Quotes

Three groups of printed claims were checked. The first is the pretest and posttest result, in which the authors report a mean improvement of 2.31 points with an SD of 3.16 for 16 undergraduates. The second is the comparison of that improvement against a group of 45 students, which reports a mean change of 0.82 with an SD of 2.22. The third is the demographic table (Table 3), which lists counts and percentages for seven variables. The text states that the mixed-effects models were built with the main sample of 669 students, and Table 3 is captioned with the same 669.

The verbatim passages are stored in each check's `source_locator` inside `proof.json`. The table locator is the full Table 3 block. Each check's methods quotation is also stored in `proof.json` and was confirmed with `desk.py quote`.

## Deterministic Forensic Verification

Nine kernel checks were run and all nine were sealed. Two are GRIMMER checks and seven are denominator-conservation checks.

GRIMMER on the pretest and posttest group (n = 16, mean 2.31, SD 3.16, integer item totals) is feasible. The kernel witness is an integer sum of 37 and a sum of squares of 235, which gives an exact sample SD of 3.1563, rounding to the printed 3.16. This row sits near a rounding edge, because 3.1563 is only 0.0013 above the 3.155 boundary.

GRIMMER on the 45-student group (n = 45, mean 0.82, SD 2.22) is feasible. The witness is an integer sum of 37 and a sum of squares of 247, which gives an exact SD of 2.2186, rounding to 2.22. The margin above the 2.215 boundary is 0.0036.

Denominator conservation was run on all seven Table 3 variables, including every sibling variable of the table, so that no split was counted on its own. Each set of counts sums to 669 and each printed percentage reproduces when the count is divided by 669 and rounded to the nearest integer. The largest absolute deviation between a derived percentage and its printed integer is 0.49 points, in the race and ethnicity row for Asian students (117 of 669 is 17.49 percent, printed as 17). Other large deviations were 0.48 points for sophomores (137 of 669 is 20.48 percent) and 0.46 points for female students (405 of 669 is 60.54 percent, printed as 61).

The paired t result was not sealed as a check. The paper prints no t statistic, only a mean difference, an SD, a sample size and p = 0.010. A t value derived from those three numbers is 2.924 with 15 degrees of freedom, giving a two-sided p of 0.0105. Over the rounding range of the inputs, the derived p runs from 0.0102 to 0.0107, so the printed 0.010 sits close to the 0.0105 boundary. The nhst kernel requires a printed statistic, so this row is recorded in the examination inventory with status explained and is not one of the nine sealed checks.

Rows run: 9 kernel checks. Rows sealed: 9. Rows not sealed: 2 two-sample p-values, 1 derived paired t, and the remaining inventory items listed in the examination inventory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain from printed numbers to the sealed checks. Printed values are the means, SDs, sample sizes and percentages in the paper. Derived values are the sums, percentages, t statistics and p values computed in this audit. No values were read off a figure image in this bundle.

The two two-sample p-values were recomputed under several test variants, because the paper does not state whether pooled or Welch variance was used, or whether tests were one- or two-sided. For the change comparison (2.31, SD 3.16, n = 16 against 0.82, SD 2.22, n = 45), the printed p = 0.048 is reproduced only by a one-sided Welch test (0.048). The pooled two-sided test gives t = 2.054 on 59 degrees of freedom and p = 0.044. The Welch two-sided test gives t = 1.740 on 20.5 degrees of freedom and p = 0.097, so the significance conclusion at the 0.05 level depends on the variant.

For the graduate comparison (14.50, SD 3.27, n = 10 against 12.13, SD 3.65, n = 669), the printed p = 0.024 is reproduced only by a one-sided Welch test (0.024). The pooled two-sided p is 0.042 and the Welch two-sided p is 0.048. Every two-sided variant stays below 0.05.

For the denominator checks, a single-count change would break the sum to 669. A row would be flagged only if the derived percentage differed from the printed integer by more than 1.0 percentage point, which is twice the half-unit of an integer percentage. None of the 23 printed percentages in Table 3 comes close to that threshold.

## Falsification Checks & Alternative Explanations

The printed p-values for the two two-sample comparisons are recorded here as discrepancies with their reasons. They are not sealed as checks, because the paper does not state the test variant. The paper names the test family but not the variance assumption or the tails, the printed values match only a one-sided Welch test, and the significance decision is the same under the pooled two-sided version. Under Welch two-sided, the change comparison is not significant at 0.05. The authors' conclusion therefore depends on an unstated test specification, and this audit records that dependence rather than counting it.

Several other printed values were checked and reproduce, but they are not substantive checks under the bundle rules. The test-retest Pearson r of 0.77 with a 95 percent confidence interval of 0.62 to 0.87 (n = 45) reproduces by Fisher z as 0.616 to 0.867. The Cronbach alpha of 0.72 with a confidence interval of 0.69 to 0.75 (n = 669, k = 20) reproduces by the Feldt interval as 0.688 to 0.750. The alpha kernel bound needs a printed mean inter-item correlation, which the paper does not give, so the alpha check cannot run.

The Table 5 regression coefficients are printed with plus-or-minus values and significance stars. The text calls the postbaccalaureate coefficient (2.29 plus or minus 0.630) an SD, which is a label mismatch with the table, and the table does not name the value. Taken as standard errors, 2.29 over 0.630 gives t = 3.63, and 0.77 over 0.259 gives t = 2.97. Both are consistent with the printed significance statements, but no degrees of freedom are stated for the mixed-effects model, so these are recorded as unavailable in the examination inventory.

The Table 3 caption cites Table 2 for the main sample of 669, while the text cites Table 3 for the same sample. This is a cross-reference inconsistency and is recorded as a presentation issue only. The table cell content for Table 2 is absent from the cached XML, so the per-comparison sample sizes that Table 2 is said to hold could not be verified.

The abstract-versus-applied paired t test (p = 0.13, means 0.67 and 0.56) cannot be recomputed because neither the sample size nor the paired correlation is printed.

Alternative explanations for the GRIM-type results were considered. The checks assume that each item is scored right or wrong, so each total score and each change score is an integer. The paper states that items are scored as either right or wrong, and this matches the integer assumption. If scoring were partial credit, the feasibility result could change.

## Limitations & Scope of Verdict

This verdict covers only the printed text, the printed means and standard deviations, and the Table 3 block in the cached JATS record. Raw student data were not available. The data deposit linked to a public code repository and the supplementary files were not downloaded or examined, and the examination inventory lists them as unavailable.

REPRODUCED_CLEAN means that the nine sealed checks are arithmetically consistent with the printed numbers. It does not assess the validity of the instrument, the appropriateness of the statistical models, or the authors' interpretation of the results. The two-sample p-values and the paired t value are discussed above but are not sealed as checks, and their significance conclusions depend on test specifications the paper does not state.

Reference-level retraction screening did not complete because the Crossref lookup returned HTTP 400, so the bundle makes no statement about the status of the cited references.
