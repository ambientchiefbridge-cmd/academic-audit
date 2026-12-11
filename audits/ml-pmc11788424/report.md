# Audit Report: Functional feature extraction and validation from twelve-lead electrocardiograms to identify atrial fibrillation.

- Work ID: `ml-pmc11788424`
- Track: `ml-compbio`
- DOI: `10.1038/s43856-025-00749-2`
- PMCID: `PMC11788424`
- Journal: Communications medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11788424` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11788424&retmode=xml` (SHA-256: `861e705106df9a4b29062fd061fc3a1941ee5a63c8f8502eb7468a06b10693bf`)

The paper applies functional principal component analysis (fPCA) to raw 12-lead ECG tracings from the Chronic Renal Insufficiency Cohort (CRIC). Phase I recruited 3939 individuals, and 2623 with no cardiovascular disease at recruitment formed the study population (printed). Feature selection used 1627 participants: 294 who developed AF and 1333 who did not (printed). The derived sum 294 + 1333 equals the printed 1627. Phase III recruited 1686 individuals, with a study population of 1116, 1077 with ECGs, and 909 with at least two ECGs within three years (printed). The derived candidate count, 12 leads times 8 components, is 96, which matches the printed total. No values in this audit were read from figure images.

## Audited Claims & Verbatim Quotes

Claim A, Table 1 (cross-sectional odds ratios in Phase I). The verbatim table text includes the rows "P wave amplitude (II.5) 1.72 1.51, 1.97", "QRS complex (aVF.2) 1.59 1.38, 1.85", "ST segment (V2.6) 1.39 1.21, 1.60", and "ST segment (aVL.6) 1.87 1.61, 2.17". Each row gives an odds ratio and a 95% interval.

Claim B, Table 2 and the abstract (prospective hazard ratios in Phase I). The abstract states "HR: 1.29, 95% CI: [1.16, 1.43]" for the 3-year change in P-wave amplitude. Table 2 carries the same row, "Change of P wave amplitude (II.5) 1.29 1.16, 1.43". The abstract phrase "29% increased risk" is the printed hazard ratio restated as a percentage, derived as 1.29 minus 1.

Claim C, Table 2 Phase III column. The Results text states "HR for baseline P-wave feature: 1.74 95% CI: [1.42, 2.13]", and the Table 2 Phase III row reads "1.74 1.42, 2.13".

Claim D, mediation. The Results report that ECG features explained 12.8% (95% CI 10.1% to 16.0%) of the association between clinical risk factors and AF in Phase I, and 14.5% (95% CI 7.9% to 22.0%) in Phase III. These values depend on the mediation model and individual-level data, and they were not recomputed.

## Deterministic Forensic Verification

Six rows were checked with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode at two decimals. The four Table 1 odds ratios and two Table 2 hazard ratios (Phase I change in P-wave amplitude, Phase III baseline P-wave amplitude) were tested. For each row the kernel compares the printed ratio with the geometric mean of the printed bounds, which is the log-scale midpoint of a symmetric interval. The inputs were the printed ratio, lower bound, and upper bound, with no adjustments. The geometric midpoints derived for the six rows are 1.7247, 1.5978, 1.3914, 1.8691, 1.2879 and 1.7391. Each printed ratio lies inside its interval in all six rows. The kernel outcome and its falsification fields are recorded in the bundle proof.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The schematic in the figure above follows the pipeline described in the Methods: lead-wise fPCA, selection of four features, a Cox model for incident AF, and an external Phase III check. Its counts are the printed values.

Rounding bounds. Each printed bound is rounded to two decimals, so a bound may lie up to 0.005 from its printed value. Propagating that tolerance through the geometric mean gives a derived interval for each row. For the QRS odds ratio, the printed 1.59 requires a true value in [1.585, 1.595). The derived midpoint interval is [1.5928, 1.6029]. The two intervals overlap on [1.5928, 1.595), so the printed values are consistent with one another under rounding.

Edge cases. Two rows are consistent only at the edge of the bounds. For the Table 2 Phase I row "Change of ST segment (aVL.6) 1.16 1.03, 1.29", the derived midpoint interval is [1.1477, 1.1577], and the printed 1.16 requires [1.155, 1.165), so the overlap is [1.155, 1.1577]. The Phase III row "Change of QRS complex (aVF.2) 1.04 0.81, 1.32" overlaps on [1.035, 1.0392]. Both rows are reported and not counted as discrepancies.

Counterfactual. The printed hazard ratio 1.29 would be reproduced by any midpoint in [1.285, 1.295). The derived midpoint of its interval is 1.2879, which lies in that range. A midpoint of 1.30, for example, would differ from 1.2879 by a derived 0.94 percent and would have been flagged.

## Falsification Checks & Alternative Explanations

Asymmetric intervals. The midpoint test assumes a symmetric log-scale interval. The Methods do not name the interval method in the text extracted here. All six rows remained inside the tolerance, which argues against large asymmetry, but the method remains unstated.

Sign of the change variable. The abstract describes "one standard deviation in the 3-year decline of the P-wave amplitude," while the Methods say the hazard ratio is reported "per one standard deviation change in the respective covariate." The extracted text does not state whether the change variable is defined as follow-up minus baseline or the reverse. The printed direction was not verified and is not counted as a discrepancy.

Covariate sets. The Table 2 hazard ratios come from models that include all selected features together. The table does not state whether the Phase I and Phase III models share an identical covariate set, so the comparison across phases is reported as printed.

Data-driven selection. Four features were chosen from 96 candidates by univariate screening and stepwise regression. Selection from many candidates can inflate printed associations. The Phase III ST-segment row (1.01, 0.79 to 1.28) is near the null and is reported as printed.

## Limitations & Scope of Verdict

This audit covers the internal arithmetic consistency of six printed ratio and interval pairs. It does not re-estimate the fPCA features, the Cox models, or the mediation analysis. The CRIC data are available only by request, so no microdata were examined. Supplementary Tables 1, 2, and 4 were not in the cached source, and the supplementary R code was not run. The REPRODUCED_CLEAN verdict describes only the six checked rows. It does not establish that the selected features are valid predictors, and it does not evaluate the external cohort design. Results from the kernel are reported in the bundle proof.
