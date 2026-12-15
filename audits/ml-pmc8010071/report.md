# Audit Report: Machine learning for patient risk stratification: standing on, or looking over, the shoulders of clinicians?

- Work ID: `ml-pmc8010071`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-021-00426-3`
- PMCID: `PMC8010071`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8010071` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8010071&retmode=xml` (SHA-256: `bcfd087a361b44f2ccabe034b6b31a1168f32a20b783ab0abe86e6f33eea92b1`)

The paper trains deep learning models on hospital charge details from the Premier Healthcare Database. The models use only clinician-initiated administrative data, and the authors compare their predictions of inpatient mortality, 30-day readmission, and prolonged length of stay with published EMR-based benchmarks. The analysis population is 42,896,026 multiday inpatient hospitalizations from 973 hospitals between 2013 and 2018, summarized in Table 2. The Methods describe a training period of 2013 to 2017 and a test period of 2018, and separately describe an 80:10:10 random partition of the data.

The Premier data are licensed and the Data availability statement offers de-identified record IDs only on request, so the model-level results cannot be recomputed from public data. This audit therefore works from the printed count and percentage cells of Table 2. Table 1 is a single-patient example of charge records and contains no counts to reconcile.

## Audited Claims & Verbatim Quotes

The audited claims are the internal count statements in Table 2: that the six yearly counts in each row add to the printed total, and that the printed percentages follow from the printed counts and their denominators. The Methods sentence used as the methods anchor for every check reads "a total of over 35 million admissions more than one day between 2013 and 2017". The Results sentence "Our analysis included 42,896,026 inpatient hospitalizations between 2013 and 2018 from 973 hospitals nationwide" matches the printed Multiday total.

The eight Table 2 rows checked, with the printed total cell for each, are: Inpatient admissions (51,074,888); Multiday inpatient admissions (42,896,026); Total population: mortality (746,690 (1.74%)); Total population: extended length of stay (8,871,192 (20.68%)); Total population: 30-day readmission (5,544,575 (12.93%)); All MI admissions (471,942 (0.92%)); MI Cohort: mortality (21,004 (5.57%)); and MI Cohort: extended length of stay (57,810 (15.33%)). Each source locator was extracted with `desk.py quote` and matches the cached JATS XML.

The Multiday MI admissions row prints a total of 319,539 (0.88%). That total is reported as a discrepancy below and is not counted as a check.

## Deterministic Forensic Verification

The kernel check used was `supplement_conservation` in `denominator_conservation` mode. For each of the eight rows, the six yearly values for 2013 through 2018 were entered as mutually exclusive subgroups and compared with the printed total, with zero declared missing or excluded records. All eight checks returned REPRODUCED_CLEAN:

- Inpatient admissions: yearly sum 51,074,888 (printed 51,074,888).
- Multiday inpatient admissions: yearly sum 42,896,026 (printed 42,896,026).
- Total population: mortality: yearly sum 746,690 (printed 746,690).
- Total population: extended length of stay: yearly sum 8,871,192 (printed 8,871,192).
- Total population: 30-day readmission: yearly sum 5,544,575 (printed 5,544,575).
- All MI admissions: yearly sum 471,942 (printed 471,942).
- MI Cohort: mortality: yearly sum 21,004 (printed 21,004).
- MI Cohort: extended length of stay: yearly sum 57,810 (printed 57,810).

Percentages were recomputed separately by me from the printed yearly counts and the denominators, then rounded to two decimals with half-up rounding. The six percentage rows among the eight checks print 42 percentages in total (seven per row). All 42 reproduce at the printed two decimals. Two of them, the MI Cohort total percentages (5.57 and 15.33), reproduce only against the yearly sum of the multiday MI counts (377,204, derived), not against the printed 319,539 in the Multiday MI row.

The two closest reproductions to a rounding boundary are both 2014 cells. Extended length of stay in 2014 is 1,492,958 of 7,338,193, which is 20.345036 percent (derived). It rounds to the printed 20.35 and sits 0.000036 points above the 20.345 boundary. MI Cohort extended length of stay in 2014 is 8,941 of 57,665, which is 15.505072 percent (derived). It rounds to the printed 15.51 and sits 0.000072 points above the 15.505 boundary. Both reproduce only under half-up rounding.

The text also reproduces against Table 2. The 2013 to 2017 multiday total is 36,175,077 (derived), consistent with "over 35 million". The 2018 multiday total is 6,720,949 (printed), consistent with "6.7 million".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy concerns the total cell of the Multiday MI admissions row. The six printed yearly values are 56,594; 57,665; 63,026; 65,925; 66,859; and 67,135. Their sum is 377,204 (derived). The printed total is 319,539, which is 57,665 less. That gap equals the 2014 value exactly, and 319,539 equals the sum of the other five years (derived). The text does not describe an exclusion of 2014.

Under the kernel tolerance, a two-decimal percentage is flagged only when the derived and printed values differ by more than 2 x 0.005, which is 0.01 percentage points. Measured against the printed total of 319,539, the derived share is 0.7449 percent (derived), which differs from the printed 0.88 by 0.1351 points and would be flagged. Measured against the yearly sum of 377,204, the derived share is 0.8793 percent (derived), which differs from 0.88 by 0.0007 points and would not be flagged. The two MI Cohort total percentages follow the same pattern. Against 319,539 they become 6.5732 percent and 18.0917 percent (derived). Against 377,204 they are 5.5683 percent and 15.3259 percent (derived), which match the printed 5.57 and 15.33.

As a further counterfactual, a count that reproduces the printed 0.88 percent at the denominator 42,896,026 must lie between 375,340.2 and 379,629.8 (derived from the bounds 0.875 and 0.885 percent). The yearly sum 377,204 falls inside that interval, and the printed 319,539 does not. No value in this audit was changed to achieve a reproduction. The discrepancy is recorded, and the verdict does not depend on it.

## Falsification Checks & Alternative Explanations

The first alternative is that 2014 was excluded from the printed total by design. The text describes no such exclusion, and the printed percentages in the same row are computed against the full yearly sum, not against the five-year sum. The printed total count and the printed percentages therefore disagree with each other. This is recorded as a discrepancy, not a finding.

The second alternative is a different denominator for readmission. The Methods state that hospitalizations ending in death were excluded from readmission cohorts. The printed 30-day readmission percentages in Table 2 reproduce against the full multiday total of 42,896,026, which includes deaths, and not against a total reduced by deaths. Table 2 does not state a separate readmission denominator, so this is recorded as an unanswered description question. It is not a numerical mismatch and is not counted.

The third alternative is that the two rounding-boundary cells in the 2014 column reflect a different rounding rule. They reproduce under half-up rounding. A truncation rule would give 20.34 and 15.50 for those cells. The paper does not state its rounding convention. These cells are recorded for transparency and are not counted.

The fourth observation is a description inconsistency. The Methods describe an 80:10:10 random partition, while the Results describe a training period of 2013 to 2017 and a test period of 2018. Neither statement can be recomputed from the printed tables, so both are recorded here and not counted.

The Results report AUC values of 0.89, 0.71, and 0.82 for the charge models and 0.95, 0.77, and 0.86 for the benchmarks. No confidence intervals or test statistics are printed for any of them, so these values were not recomputed and no check was built on them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the count and percentage content of Table 2 in eight denominator checks, excluding the Multiday MI total discrepancy. It does not assess model performance, the validity of the claim that the models learn clinician behavior, or data quality beyond these reconciliations.

Not examined: the model AUC values (no intervals or test statistics are printed, so no deterministic recomputation is possible); the GitHub source code and the Figshare archive (not executed); the supplementary tables and Supplementary Figure 1 (not examined); and the Premier data itself (licensed and not public). No number in this report was read off a figure image. Printed values are the Table 2 cells as extracted. Derived values are my recomputations from those cells and are labeled as derived where they appear.
