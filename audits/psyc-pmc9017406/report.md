# Audit Report: Ethical decision-making climate, moral distress, and intention to leave among ICU professionals in a tertiary academic hospital center.

- Work ID: `psyc-pmc9017406`
- Track: `psych-behavior`
- DOI: `10.1186/s12910-022-00775-y`
- PMCID: `PMC9017406`
- Journal: BMC medical ethics

## Target Work & Canonical Source Anchors

- `pmc_pmc9017406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9017406&retmode=xml` (SHA-256: `69d81ba4da44fbf1b19cb4a24935cda3d9e58c0b285907ad9e3899f11d83b8d7`)

The target is a cross-sectional questionnaire study of 206 ICU staff (151 nurses and 55 physicians; 88 medical, 83 surgical and 35 neonatal/pediatric ICU participants) fielded between May and August 2021. The paper reports five tables, two figures and seven supplementary files. Only the JATS full text was used as the canonical source. The supplementary files were not retrieved, and the figures were not read as images. Every number in this report is either printed in Tables 2, 4 and 5 or derived from those printed values by the stated arithmetic.

## Audited Claims & Verbatim Quotes

The central claim concerns the nurse-physician comparison. The paper states: "Nurses had significantly higher overall moral distress scores than physicians (4.67 ± 2.9 vs. 4.27 ± 2.95, respectively, p = 0.04)." The Methods name the comparison method: "To compare moral distress scores between professional staff and ICU types, we used Analysis of Variance (ANOVA) with the Games-Howell post-hoc test to correct multiple testing." The climate comparisons use the same post-hoc procedure: "At the same time, significant differences were identified through Games-Howell post-hoc analysis (p-value ≤ 0.05)."

Table 4 prints the overall row as "Overall moral distress 4.27 (3.0) 4.67 (2.9) 0.04" for role and "Overall moral distress 4.57 (2.7) 4.05 (2.8) 4.54 (2.9)" for ICU type. Table 2 prints the climate factors in the same two-way layout. Table 5 prints "Intention to leave 2.85 (1.3) 3.24 (1.3) 0.04*".

## Deterministic Forensic Verification

Rows run: 14 weighted-mean conservation rows (Table 2 overall and seven factors; Table 4 overall and four factors; Table 5 intention to leave) and 4 nurse-physician p-value rows (Table 2 factor 1, Table 4 overall and factor 3, and Table 5). Checks sealed: 10, all as FINDING_CONFIRMED: 9 subgroup-conservation checks and 1 contingency check on the Table 1 ICU-type percentages. The three nurse-physician p-value mismatches below were recomputed but are not sealed: the NHST kernel needs each t statistic printed in the source, and this paper prints none, so the derived values cannot be bound to a printed cell. They are reported as recomputed observations.

Recomputed p-value observations. The paper does not print t statistics, so each t was derived from the printed means, SDs and group sizes (physician n = 55, nurse n = 151) using the Welch form. The Games-Howell procedure named in the Methods is equivalent to the Welch two-group test, so this is the named test. Derived values: Table 4 overall |t| = 0.854, df = 93.1, two-sided p = 0.395 (printed 0.04); Table 4 factor 3 |t| = 0.871, p = 0.386 (printed 0.03); Table 2 factor 1 |t| = 1.293, df = 105.8, p = 0.199 (printed p < 0.05). A pooled-variance t gives p = 0.387, 0.373 and 0.220 for the same three rows. Across the printed rounding bounds of each mean and SD, the recomputed p ranges were 0.383 to 0.408 (Table 4 overall), 0.370 to 0.402 (Table 4 factor 3) and 0.171 to 0.229 (Table 2 factor 1). None reaches the printed value, and each decision (significant or not at 0.05) changes.

Subgroup conservation checks. Each row was tested as two partitions of the same 206 respondents: the ICU split (88, 35, 83) and the role split (55, 151). The role-derived overall mean was used as the total, because no total row is printed. The tolerance is 0.01, equal to two half-units of 2-decimal rounding. Failing rows: Table 2 factor 3 (gap 0.062), factor 5 (0.100), factor 6 (0.299) and factor 7 (0.186); Table 4 overall (0.094), factor 1 (0.235), factor 2 (0.446), factor 3 (0.419) and factor 4 (0.072). Passing rows: Table 2 overall (gap 0.008), factor 1 (0.007), factor 2 (0.002) and factor 4 (0.006); Table 5 (0.008). The Table 5 row is within tolerance and was not sealed. The Table 1 counts were checked for sums only: 151 + 52 + 3, 151 + 55 and 88 + 83 + 35 each equal 206.

Every failing sibling row in the conservation family is sealed, not only the rows that fail for the overall total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the overall moral distress comparison, a two-sided p of 0.04 at df = 93 would require a nurse-physician mean difference of roughly 0.98 points at the printed SE of about 0.47, against the printed difference of 0.40. The conservation failure for the same row is a separate result: the ICU-split weighted mean is 4.470 while the role-split weighted mean is 4.563. The two partitions cannot both hold for the same 206 respondents at 2-decimal precision.

The sensitivity analysis is a rounding-bound analysis on the printed means and SDs. It shifts each printed value by its half-unit and recomputes the Welch p. It does not move any row across the 0.05 line under the printed rounding, except for Table 5 (below).

## Falsification Checks & Alternative Explanations

Alternative denominators and methods were tested. The pooled-variance t gives the same non-significant result for the moral distress rows, so the choice between Welch and pooled variance does not rescue the printed p-values. The paper reports a Levene's test with p < 0.001, which argues against pooled variances. The paper discloses no missing-data exclusions for the factor rows, so no exclusion was applied to the conservation checks. The conservation failures were not resolved by any alternative denominator the paper rules out or leaves open.

Table 5 was not sealed. The printed p = 0.04* for intention to leave gives a Welch p of 0.060 (pooled 0.058). Under the full rounding bounds the p ranges from 0.045 to 0.077, so 0.04 is reachable only at the extreme corner of the bounds. That borderline result is a discrepancy; like the other p-value rows it cannot be sealed, because no t statistic is printed to bind the NHST kernel to.

Further discrepancies. (1) Table 1 ICU percentages: 83 of 206 is 40.29 percent (printed 40.2) and 35 of 206 is 16.99 percent (printed 17.1); both miss by less than 0.2 point and are sealed as a contingency finding (tier 3, no effect on any comparison). Items (2) to (4) are p-value rows that cannot be bound to the NHST kernel because no t statistic is printed; they are stated here with their recomputed values. (2) Table 2 factor 5 prints p = 0.2 where Welch gives 0.54; the significance decision does not change. (3) Table 2 factors 6 and 7 print p = 0.03 where Welch gives p below 0.001; both are significant, so the decision does not change. (4) Table 4 factor 2 prints p = 0.14 against Welch 0.28, and factor 4 prints 0.82 against 0.78; neither changes a decision. (5) Table 3 total row sums to 99.9 percent; the exact percentages of 206 sum to 100.0 within rounding. (6) Printed typographic defects (for example "3.7 0(0.75)", "2.9 0(0.82)", "3.54 0.68)") were read as 3.70 (0.75), 2.90 (0.82) and 3.54 (0.68); the means were used unchanged. (7) The text gives physician SD 2.95 where Table 4 prints 3.0.

## Limitations & Scope of Verdict

The verdict covers the printed JATS text only: Tables 1 to 5 and the Methods paragraphs. The seven supplementary files, including the per-item and cluster analyses, were not retrieved, so any row that a supplement might explain is not resolved here. Only the two-group nurse-physician comparisons were recomputed from summary statistics. The three-group ICU post-hoc p-values were not recomputed, because Games-Howell with three groups needs the studentized-range form and the printed p values do not identify which pairs they describe. The weighted-mean checks assume that the printed means are raw, unadjusted means over the printed group sizes. The verdict is limited to these printed numbers and to the stated arithmetic.
