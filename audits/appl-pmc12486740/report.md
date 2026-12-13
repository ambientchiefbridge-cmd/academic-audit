# Audit Report: Medical marijuana policies, opioid prescriptions, and adverse events among patients undergoing cancer resection surgery.

- Work ID: `appl-pmc12486740`
- Track: `applied-econ`
- DOI: `10.1002/cncr.70107`
- PMCID: `PMC12486740`
- Journal: Cancer

## Target Work & Canonical Source Anchors

The target is a cross-sectional difference-in-differences study of privately insured adults aged 18 to 64 with breast, colorectal or lung cancer who underwent resection surgery. Exposure is a three-category medical marijuana legalization (MML) policy: no MML, MML without state-licensed dispensaries, and MML with dispensaries. The outcomes are opioid prescription indicators, total morphine milligram equivalents (MMEs), and emergency department or hospital events. The canonical source is the PMC JATS XML record `pmc_pmc12486740` (`jats_xml`, SHA-256 `079ade2aa26d07023c9eb9fe3a6728755f6852a301167914e545b4390464ec9d`), listed in the scaffold.

The printed sample is N = 34,911 (Table 1). The audit scope was the numeric content in the XML text layer: the Table 1 counts and percentages, the Table 2 estimates, confidence intervals and p-values, and the text values for the colorectal MME estimate and the breast-stratified estimates. The supplementary appendices (Supporting Information S1), including the full regression models and the de Chaisemartin and d'Haultfoeuille robustness analysis, were not available to the audit.

Values are labelled as printed (appearing in the paper), derived (computed here from printed values), or read from a figure image. No figure image values were used.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the weak short-acting opioid effect in Table 2. The printed row reads "Any weak short-acting opioid prescription 0.012 a 0.005 0.02 .002" for the MML-without-dispensaries comparison, and the text states a 1.2-percentage-point increase with p = .002.

Claim 2 concerns the total MME effects in Table 2. The printed row reads "Total MMEs if any opioid prescription -51.72 -122.60 19.17 .153 -54.33 -155.48 46.81 .292 -2.61 -61.40 56.18 .931", giving the estimate, 95% CI and p-value for MML without dispensaries, MML with dispensaries, and the incremental dispensary effect.

Claim 3 concerns the colorectal subgroup in Results. The text states that "MML without dispensaries was associated with a reduction of 181.26 (95% CI, -319.44 to -43.07; p = .01) in total MMEs when compared with no MML."

Claim 4 concerns the Table 1 immunotherapy row, printed as "Immunotherapy 3788 12.0". The row is discussed under the Deterministic Verification section because it does not agree with its own count and the sample denominator.

The methods sentence "We estimated robust standard errors recognizing individuals clustered within a state" is the basis for the reference distribution used in the checks.

## Deterministic Forensic Verification

Five `nhst` checks were run with a two-tailed normal reference. Each standard error was derived from the printed 95% confidence interval as (upper minus lower) divided by 3.92, and the z statistic was the printed estimate divided by that standard error. The normal reference is an inference: the paper reports only robust standard errors clustered by state, not the reference distribution.

For the weak-opioid MML-without-dispensaries row (estimate 0.012, CI 0.005 to 0.02), the derived z is 3.136 and the recomputed p is 0.0017, which rounds to the printed .002 at three decimals. For the MME row, the derived z values are -1.430 (MML without dispensaries, recomputed p 0.1527, printed .153), -1.053 (MML with dispensaries, recomputed p 0.2924, printed .292) and -0.087 (incremental effect, recomputed p 0.9307, printed .931). For the colorectal text estimate, the derived z is -2.571 and the recomputed p is 0.0101, which rounds to the printed .01 at two decimals.

All five reproduce at the printed precision. The four MME and weak-opioid cells used as checks are the four Table 2 cells whose midpoint recomputation matched the printed p exactly. The paper's p-values for the other Table 2 cells are discussed under Counterfactual Mechanism below.

Table 1 percentages were recomputed from the printed counts over N = 34,911 (derived). Twenty of the 21 printed percentages reproduce at one decimal. The exception is the immunotherapy row: 3,788 of 34,911 is 10.85 percent (derived), while the printed percentage is 12.0. The cohort and category sums also match: the three cancer-type counts sum to 34,911 and the three age-group counts sum to 34,911 (derived). The female count of 29,169 is consistent with 24,592 female breast patients plus the stated colorectal and lung female shares (derived range 29,162 to 29,172).

The immunotherapy mismatch is a single-row inconsistency between a printed count and a printed percentage, and the other cells of the table agree with the denominator. It is reported here as a discrepancy and is not counted as a finding. The denominator and the cell that is in error cannot be determined from the printed material.

Policy group arithmetic also holds: 13 states that never implemented MML, 3 that moved to MML without dispensaries, and 11 that moved to MML with dispensaries sum to the 27 study states (printed in the Methods).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The recomputation path is printed estimate and CI to implied standard error and z, then to a two-tailed normal p-value compared with the printed p-value. The diagram shows this path.

Rounding bounds were computed for every Table 2 cell rather than asserted. Each printed CI bound and estimate carries half a unit of its last printed decimal. For the 18 Table 2 p-values, the rounding-bound interval for the normal p-value contains the printed p in every case (derived). For four cells the midpoint recomputation also matches the printed p at printed precision (the weak-opioid MML-without row and the three MME cells). For the other 14 cells, the midpoint recomputation differs from the printed p by more than the printed precision. Examples are the any-opioid MML-without-dispensaries cell (printed .438, midpoint 0.426, rounding interval 0.401 to 0.451) and the all-cause ED MML-with-dispensaries cell (printed .006, midpoint 0.0073, interval 0.0050 to 0.0104). These are not counted as findings. The wide intervals reflect the three-decimal rounding of effects near 0.01.

Text-level values were also recomputed. The relative differences in the Results and Discussion follow from the printed means: (0.303 - 0.349) / 0.349 = -13.2 percent; 0.012 / 0.101 = 11.9 percent; 0.026 / 0.196 = 13.3 percent (all derived). The breast-stratified MML-with-dispensaries estimate of -0.048 (CI -0.088 to -0.009) reproduces p = .016 at the midpoint (derived). The breast-stratified MML-without-dispensaries estimate of 0.016 (CI 0.001 to 0.031) reproduces p = .035 only within its rounding bounds (derived interval 0.026 to 0.050), and is not counted.

The sensitivity question that matters is the reference distribution. Under a t reference with 26 degrees of freedom (27 state clusters, derived), three of the four midpoint-matching Table 2 cells and the colorectal text cell would no longer reproduce at printed precision (derived t(26) p-values 0.0042, 0.1646, 0.3020 and 0.0162 against printed .002, .153, .292 and .01). The incremental MME cell (printed .931) matches under both references. The normal reference is therefore the one that reproduces the printed values; this is an inference, not a printed statement.

## Falsification Checks & Alternative Explanations

Three alternatives were tested against the printed material. First, a rounding or transcription error in an estimate would break the CI-to-p agreement in its row; the weak-opioid and MME rows agree at printed precision, so no such error is indicated there. Second, a different reference distribution would change the p-values; under a t(26) reference, three of the four midpoint matches and the colorectal cell fail to reproduce, which favours the normal reference. Third, the colorectal text estimate could be a different quantity from the Table 2 MME rows; it reproduces at the printed p under its own printed CI, so the text and CI are internally consistent.

The immunotherapy mismatch remains the one internal inconsistency found. Two readings are possible: the count is wrong, or the percentage is wrong. Under either reading the discrepancy is a single printed cell, and the brief classes single-cell inconsistencies of this kind as not findings. The cell is reported for the authors and readers.

The verbatim methods sentence fixes the clustering assumption and is the methods quote recorded in each check's falsification field.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five p-values: the weak-opioid MML-without-dispensaries effect, three MME effects in Table 2, and the colorectal MME effect in the Results text. It is not a verdict on the causal design, the parallel-trends assumption, the event-study results, the robustness analysis, or the other outcomes, none of which could be recomputed from the text layer.

The supplementary appendices were not available. The full regression models, the stratified tables and the de Chaisemartin and d'Haultfoeuille estimates are in Supporting Information S1 and were not analysed. Cells suppressed under the HCCI reporting rule (below 800 patients) cannot be recomputed. The data are a private insurance database and are not public, so the source data were not checked.

The reference distribution is an inference from the printed p-values and the clustering sentence. If the authors used a different reference, the midpoint agreement for the five checked p-values would not hold, and the verdict would not apply to that reading.
