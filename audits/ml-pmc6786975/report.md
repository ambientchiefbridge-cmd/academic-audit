# Audit Report: The UK Biobank resource with deep phenotyping and genomic data.

- Work ID: `ml-pmc6786975`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-018-0579-z`
- PMCID: `PMC6786975`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc6786975` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6786975&retmode=xml` (SHA-256: `93b98ddd27deddcff7c82ea081478269bf186f63ef1c666d45228fd61c26e6f2`)

The target is the UK Biobank resource article (Nature, 2018). Precheck found six table records and ten figure records in the cached JATS. The five Extended Data tables are supplied only as image graphics in the JATS, so their printed numbers are not present as text. The only table with printed numbers in the text is Table 1, which lists odds ratios (OR), 95% confidence intervals (CI) and P values for HLA allele associations in UK Biobank and in the International Multiple Sclerosis Genetics Consortium (IMSGC) cohort. The precheck also reports 13 supplement references and 4 S3 figure hits; these were not opened.

## Audited Claims & Verbatim Quotes

Table 1 (`Tab1`) was quoted row by row with `desk.py quote`. Each of the 28 odds-ratio cells (14 allele tests in two cohorts) has a verified source locator. The methods sentence used for the Wald P values reads: "Reported P values were calculated using the Wald test." The article also states that the UK Biobank estimates are closer to 1 than the IMSGC estimates in "11 out of 14 cases". The article's wording is a claim about the table and was checked against the table.

## Deterministic Forensic Verification

Rows run: 28. Rows sealed: 28. Each row was run as a `table_ratio_and_subgroup` check in `log_ratio_ci_midpoint` mode, with `decimals` 2, `ratio_kind` OR, and `ci_level` 0.95. Every row returned REPRODUCED_CLEAN with zero anomalies. The kernel tests whether the printed OR equals the geometric midpoint of the printed CI within rounding. The CIs are wide (for example 0.13 to 0.65 for B*38:01 in UK Biobank), so the check is not containment-only.

Printed values are the 28 ORs and CIs, the 14-row count of "closer to 1" in the text, and the 2-decimal precision. Derived values are the geometric midpoint of each CI, the log-scale standard error from each CI, and the Wald z and P values implied by each row. The 11-of-14 count is derived by comparing the absolute log odds ratios of the two cohorts for each row. Derived values were computed in Python for this report. None were read from a figure image.

Off-kernel side check, not sealed. For each of the 28 cells I computed a Wald P value from the printed CI and compared it with the printed P value using the rounding range of the printed OR and CI bounds. All 28 printed P values fall inside their derived rounding ranges. The P value for the single cell with a printed P of "<1 × 10 −600" (IMSGC, additive DRB1*15:01) can only be bounded from below, so it was not tested as a number.

Discrepancies seen but not counted. None of the 28 cells misses its rounding range. The closest cell to its upper bound is the UK Biobank homozygote correction for HLA-A*02:01. Its printed P value is 2.41 × 10 −1 (0.241). The derived Wald P value is 0.233, with a rounding range of 0.216 to 0.250. Both values are above 0.05, so the decision is unchanged. Two other cells sit inside their ranges with less margin: UK Biobank B*44:02 (printed 0.0294, derived 0.0353, range 0.0225 to 0.0522) and UK Biobank DQB1*03:02 (printed 0.371, derived 0.387, range 0.340 to 0.435).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the logic of the sealed check. A printed OR and its printed CI are converted to logs. The midpoint of the two log bounds is exponentiated and compared with the printed OR, allowing half a unit in the last printed digit on each value. Under the rounding tolerances used by the kernel, every printed OR is consistent with its CI. A value that would have failed would need to sit outside the derived range. No such value was found, so no counterfactual value is proposed for any cell.

Sensitivity to the rounding assumption is small. Using only the printed OR and CI, the largest absolute gap between the printed OR and the geometric midpoint is 0.0084, for UK Biobank B*44:02 (printed 0.86, midpoint 0.8516). For that row the midpoint range is 0.8465 to 0.8566, and the printed value's half-unit window is 0.855 to 0.865, so the two ranges overlap.

## Falsification Checks & Alternative Explanations

The methods sentence in the article states that P values use the Wald test, which is the test that the midpoint check assumes. The article also states that effects were estimated with a logistic regression model, which supports a log-odds symmetry of the interval. The check would not be expected to match if the CIs were built on another scale, such as likelihood-ratio intervals. The kernel's asymmetry test was not disabled, and no row was flagged.

Alternative explanations considered. A P value might differ from the Wald value because the article uses a different test; the methods sentence rules that out for this table. A CI might be asymmetric on the log scale for some rows; the midpoint test would catch that, and none was found. A printed OR might be a rounded version of a more precise value; the rounding tolerance covers this for all 28 cells.

The article's claim that 11 of 14 UK Biobank estimates are closer to 1 than the IMSGC estimates was recomputed. Eleven rows meet that condition. The three that do not are the additive DRB1*03:01 row (UK Biobank 1.21, IMSGC 1.16), the additive DRB1*08:01 row (UK Biobank 1.56, IMSGC 1.55), and the additive B*38:01 row (UK Biobank 0.29, IMSGC 0.48). The count matches the text. Direction was also checked: the two cohorts agree in direction for all 14 rows.

## Limitations & Scope of Verdict

This verdict covers only the one printed table (Table 1) in the cached JATS text. The five Extended Data tables are images, and their counts and proportions were not transcribed or checked. The supplementary tables and the genome-wide data were not available in the cache and were not audited. The verdict does not address any other result in the article, including results that are reported in text without a table.

The verdict is REPRODUCED_CLEAN because at least two substantive checks passed. The checks test internal consistency of printed values. They do not test whether the underlying data or analysis were correct. The UK Biobank and IMSGC cohorts differ in design and size, and the table does not contain the sample counts needed for a separate recount.
