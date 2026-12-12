# Audit Report: Urban ambient air pollution and blood pressure in schoolchildren in Accra, Ghana.

- Work ID: `nutr-pmc13473532`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-026-54135-6`
- PMCID: `PMC13473532`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13473532` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13473532&retmode=xml` (SHA-256: `595dfa0291ee0da4de803842f5e652f7c28209f9fc925c813a80d08f9189f279`)

The target is a 2026 cross-sectional study of schoolchildren in Accra, Ghana, which relates annual predicted ambient PM2.5, black carbon (BC) and NO2 at home and at school to systolic and diastolic blood pressure and to elevated blood pressure. The canonical source is the PMC JATS XML anchored above. Table 1 prints an analysed sample of N = 919. The source contains three tables and one figure. No value in this report was read from the figure image; every value below is either printed in a table (labelled printed) or computed by this audit from printed values (labelled derived).

## Audited Claims & Verbatim Quotes

Six statements are counted. Three are Table 1 category blocks for the analysed sample of 919 children: physical exercise (361, 338 and 220, printed 39.3%, 36.8% and 23.9%), body mass index category (30, 611, 174 and 104, printed 3.3%, 66.5%, 18.9% and 11.3%), and maternal education (365, 378 and 176, printed 39.7%, 41.1% and 19.2%). Three are Table 3 odds ratios for elevated blood pressure: PM2.5 at school, 0.90 (0.41, 2.01); black carbon at school, 0.18 (0.04, 0.84); and black carbon at home and school, 0.13 (0.02, 0.72). Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

The `contingency` kernel divided each printed count by 919. Each block sums to 919, and the derived percentages (39.28, 36.78, 23.94; 3.26, 66.49, 18.93, 11.32; 39.72, 41.13, 19.15) round to the printed values at one decimal. The odds ratios were checked with `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`. The geometric midpoints of the printed limits are 0.9078, 0.1833 and 0.1200 (derived). Because the limits are printed to two decimals and are small, the rounding grid is wide: the midpoint ranges are 0.9011 to 0.9145, 0.1710 to 0.1950 and 0.1036 to 0.1346 (derived), each overlapping the rounding interval of its printed ratio.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No counted check needs a counterfactual. The third odds ratio is the most sensitive to rounding: its exact midpoint of 0.1200 is below the printed 0.13, and it is reconciled only because the lower limit 0.02 can lie anywhere from 0.015 to 0.025. The audit records it as consistent within the stated rounding rule.

## Falsification Checks & Alternative Explanations

Three Table 1 cells do not round conventionally from their counts: pre-hypertension 140 of 919 is 15.23% (printed 15.3), male 369 of 919 is 40.15% (printed 40.1) and fruit intake 257 of 919 is 27.97% (printed 27.9). The gaps are 0.07, 0.05 and 0.07 percentage points. The blood pressure block printed as 67.0, 15.3 and 17.7 sums to 100.0, whereas conventional rounding gives 99.9, so a sum-to-100 adjustment or truncation in the reporting software is a plausible benign explanation. These cells are noted and not counted.

## Limitations & Scope of Verdict

The verdict covers the six counted statements in the cached JATS record. It does not re-estimate the exposure models, which need individual-level data, and it does not test the continuous Table 1 summaries or the other Table 3 coefficients. A clean result means the checked printed values are internally consistent within rounding.
