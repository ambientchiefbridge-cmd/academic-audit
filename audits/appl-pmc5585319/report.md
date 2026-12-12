# Audit Report: Linc-ing Circulating Long Non-coding RNAs to the Diagnosis and Malignant Prediction of Intraductal Papillary Mucinous Neoplasms of the Pancreas.

- Work ID: `appl-pmc5585319`
- Track: `applied-econ`
- DOI: `10.1038/s41598-017-09754-5`
- PMCID: `PMC5585319`
- Journal: Scientific reports
- Verdict status: REPRODUCED_CLEAN

## Target Work & Canonical Source Anchors

The target work is a case-control study that measured 28 candidate circulating long non-coding RNAs in pre-operative plasma from patients with intraductal papillary mucinous neoplasms (IPMNs) and from non-diseased controls, using NanoString nCounter technology. The canonical source is the PubMed Central JATS XML record `pmc_pmc5585319`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5585319&retmode=xml` with SHA-256 `0966fd8c461fec2390abebd68567a98a740b253b395723ade931b01e93c713a7`. After exclusions, the analysis includes 73 participants: 51 IPMN cases and 22 controls (Results). Among the cases, 21 are benign (6 low-grade and 15 moderate-grade) and 30 are malignant (12 high-grade and 18 invasive), as stated in the Table 2 footnotes. The article's Table 1 to Table 4 were parsed from the JATS source. The supplementary Table S1 and the miRNA and radiomic data were not used. No figure image was read, so no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

Seven statements are counted. Table 2 prints the male to female split as 8 (38) : 13 (62) for 21 benign and 19 (63) : 11 (37) for 30 malignant cases, with p = 0.075. Table 3 prints overall, benign and malignant mean expression for GLIS3-AS1 (11.7, 10.6, 12.4), ANRIL (11.7, 10.7, 12.3), PANDA (8.4, 7.0, 9.3) and MEG3 (10.3, 9.4, 10.9). The text prints the signature odds ratio as 1.56 (1.11-2.21), p = 0.011, and the 2-lncRNA sensitivity, specificity, positive predictive value and negative predictive value as 82%, 59%, 82% and 59%. Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

The sex row was checked with the `contingency` kernel: the counts give 38.1, 61.9, 63.3 and 36.7 percent (derived), and the uncorrected Pearson chi-square gives p = 0.0755 (derived), matching the printed 0.075; the Yates and Fisher variants (0.136 and 0.094) do not, and the article does not name its test. The four Table 3 rows were checked with `table_ratio_and_subgroup` in mode `subgroup_weighted_mean_conservation`, weighting by 21 and 30: the weighted means are 11.66, 11.64, 8.35 and 10.28 (derived), each within the rounding band of the printed overall mean. The odds ratio was checked in mode `log_ratio_ci_midpoint`: the midpoint is 1.566 and the implied Wald p is 0.0114 (derived), consistent with the printed 1.56 and 0.011. For the classification figures, 82 percent of 51 cases is reproduced only by 42 and 59 percent of 22 controls only by 13 (derived), and that unique table also reproduces the printed predictive values.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No counted check needs a counterfactual. The ANRIL row is the closest to its bound: the weighted mean 11.64 is reconciled with the printed 11.7 only after allowing half-unit rounding on each subgroup mean.

## Falsification Checks & Alternative Explanations

Table 2 prints main-duct or mixed communication in the malignant group as 10 (30). With 30 malignant cases, 10 is 33.3 percent (derived), and the row totals suggest item-level missing data (10 main-duct and 4 branch-duct cases account for 14 of 30). A count of 10 gives 30 percent only with a denominator of 33, larger than the group, so the cell is internally inconsistent, but a single descriptive cell with a likely transcription cause and no effect on the tested estimates is noted and not counted.

## Limitations & Scope of Verdict

The verdict covers the seven counted statements in the cached JATS record. The confusion-matrix counts are inferred from printed percentages, not printed. The audit does not re-run the expression analyses or the signature model, which need individual-level data, and it does not test the supplementary tables. A clean result means the checked printed values are internally consistent within rounding.
