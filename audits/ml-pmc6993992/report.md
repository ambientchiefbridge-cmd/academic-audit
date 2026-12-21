# Audit Report: Developing a scalable FHIR-based clinical data normalization pipeline for standardizing and integrating unstructured and structured electronic health record data

- Work ID: `ml-pmc6993992`
- Track: `ml-compbio`
- DOI: `10.1093/jamiaopen/ooz056`
- PMCID: `PMC6993992`
- Journal: JAMIA Open (2019)

## Target Work & Canonical Source Anchors

The target describes an NLP2FHIR pipeline that maps outputs of clinical NLP tools to HL7 FHIR elements and normalizes their values. The printed material used here is Table 4 (normalization rule counts: 25, 10, 13 and 14 for four pipelines), Table 5 (precision, recall and F score for 19 FHIR element results, with baseline F-score ranges from the original tools), and the Results and Abstract statements of F-score ranges. Tables 1, 2 and 3 describe mapping examples, proposed extensions and structured data elements, and contain no numeric results to test. The canonical source is the JATS XML anchor for PMC6993992. The three figure images were not read, and the Supplementary Material S2 was not available in the cached source, so nothing here comes from a figure or from the supplement. Derived values below were computed by the auditor from printed cells, and printed values are labelled as printed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed F score for each element in Table 5, the F-score ranges stated in the Abstract and Results, and the statement that the pipeline does not decrease performance relative to the baseline tools. Each sealed check carries a `desk.py quote` source locator for the printed Table 5 row (three numeric cells). The methods anchor for those checks is the Methods clause that standard precision, recall and F score measures were used. The baseline claim is recorded as inconclusive, because no deterministic check tests it.

## Deterministic Forensic Verification

Table 5, F score algebra. For each of the 19 printed element rows, the F score was recomputed as 2PR/(P+R) from the printed precision (P) and recall (R). Rounding bounds were derived by treating each printed P and R as lying within plus or minus 0.0005 and each printed F within plus or minus 0.0005. Seventeen rows have overlapping bounds and were sealed as classification metric algebra checks, each with REPRODUCED_CLEAN. Two rows do not overlap and were not counted. For Dosage.route, printed F 0.878 against derived 0.8809 (bounds 0.8804 to 0.8814) misses by 0.19 point. For the numerator quantity unit row, printed F 0.911 against derived 0.9123 (bounds 0.9118 to 0.9128) misses by 0.03 point. Both misses are under the 0.2 point threshold, so they are recorded here and not counted.

The sealed kernel check uses a tolerance of 0.008 on F, which is much wider than the printed rounding. The rounding-bound analysis above is therefore the tighter test, and it is the basis for the two uncounted rows. The printed precision and recall are used only for F. The table prints no counts, so no confusion-matrix or accuracy check was possible.

Abstract and Results ranges. The derived ranges from Table 5 are 0.690 to 0.995 across all 19 rows, 0.746 to 0.844 for Procedure, 0.712 to 0.988 for MedicationStatement, and 0.747 to 0.952 for FamilyMemberHistory. The Abstract prints 0.69 to 0.99 overall, 0.69 to 0.99 for Condition, 0.75 to 0.84 for Procedure, 0.71 to 0.99 for MedicationStatement and 0.75 to 0.95 for FamilyMemberHistory. These agree after rounding, except that the maximum of 0.995 is printed as 0.99. That is a truncation pattern and is not counted.

Counts. The normalization rule counts in Table 4 (25, 10, 13 and 14) sum to 62, which matches the Results count of 62 normalization rules. The count of 11 extension rows in Table 2 matches the 11 extensions stated in the text. The Table 4 sum was reconciled by hand, because the flow mode of the kernel does not accept the unit rules.

Baseline comparison. The text states the pipeline does not cause a decrease in performance. In Table 5, three elements have F scores below the printed cTAKES range of 0.768 to 0.954 for their resource: Condition.bodySite (0.718), Condition.severity (0.690) and Procedure.code (0.746). Condition.code (0.771) is inside that range. The printed baseline is one merged cell per resource, so it is unclear whether the range applies to each element. This is recorded as inconclusive and not as a finding. No deterministic kernel tests the claim.

Totals. Substantive checks sealed: 17. Rows run: 19 Table 5 rows. Rows not counted: 2. Count sums checked by hand: 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The derived F values, computed from the printed precision and recall, are 0.8809 for Dosage.route and 0.9123 for the numerator quantity unit row. Neither value depends on a rounding convention for the printed inputs. Closing the Dosage.route gap of about 0.0019 in F would require precision about 0.0056 lower, or recall about 0.0041 lower, than printed. Closing the numerator quantity unit gap of about 0.0003 would require a shift of about 0.0016 in either input. Both shifts are larger than the 0.0005 rounding bound on the inputs, so the two rows are recorded as near-misses under the 0.2 point threshold rather than as findings.

If the baseline comparison were read per resource range instead of per element, the three elements below 0.768 would still fall outside that range. Under that reading the claim of no decrease is not supported for those three elements, and the claim is recorded as inconclusive.

## Falsification Checks & Alternative Explanations

The principal alternative is that the printed F was computed from unrounded precision and recall. The rounding bounds used above already cover that case, because they span every value of the inputs consistent with their printed three-decimal form. The two near-misses therefore cannot be explained by input rounding, and they remain uncounted only because each misses by less than 0.2 point.

A second alternative is that the baseline column was taken from a different evaluation set. The printed baseline is not tied to a source in the paper, so it cannot be checked, and the baseline claim is recorded as inconclusive.

## Limitations & Scope of Verdict

The verdict covers the printed Table 5 values, the Table 4 count sum, the Table 2 extension count, and the Abstract and Results F-score ranges. It does not cover the figures, the Supplementary Material S2, the code repository mentioned in the paper, the underlying annotation corpus, or the model training. The sealed checks test only the arithmetic relation between printed precision, recall and F score. They do not test whether the pipeline is correct, whether the gold standard is sound, or whether the element-level evaluation is representative. The verdict is REPRODUCED_CLEAN for the sealed checks, and it makes no finding about the baseline comparison, which is recorded as inconclusive.
