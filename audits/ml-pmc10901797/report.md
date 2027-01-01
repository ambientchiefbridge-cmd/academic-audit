# Matching single-split and repeated-split results in connectome prediction

## Target Work & Canonical Source Anchors

Rosenblatt et al., Nature Communications (2024), DOI 10.1038/s41467-024-46150-w, PMC10901797. This audit compares the functional-connectome ridge regression results with the publisher's Source Data workbook. The workbook matches the author repository copy byte for byte. The snapshot identifies both versions. Each numerical extract records a worksheet and Excel row. The relevant sections are the opening Results, the individual leakage analyses, the comparison across cohorts, the effect of sample size and the Philadelphia cohort measures.

## Audited Claims & Verbatim Quotes

The sample-size example distinguishes a “single seed” from the “median across 10 iterations”. Both descriptions concern matrix reasoning in ABCD with 400 participants. In the first description, site correction outside the training folds changes Pearson correlation by −0.11 to 0.03 per iteration. In the next comparison those endpoints appear under the multiple-iteration label, while −0.06 to 0.01 appears under the single-iteration label.

## Deterministic Forensic Verification

In figure_9, select ABCD, matrix reasoning, 400 and leak_site. Subtract the gold standard correlation from the leaky correlation on each row. Ten subsamples crossed with ten split seeds yield 100 differences spanning −0.108141 to 0.027185. Within each subsample, subtract the median baseline correlation from the median leaky correlation. The ten results span −0.064051 to 0.007184, matching figure_s9. The later paragraph transposes the two ranges. The earlier single-iteration description agrees with the observations.

The Philadelphia sample range also has two lower limits. The opening Results list 1,119, while the sample-size section lists 1,104. Methods give 1,104 available attention measures and 1,119 matrix reasoning observations. The smaller number fits the full three-outcome range. The other three cohort minima agree between sections.

For the main comparison, figure_7 contains 10,500 unique combinations of cohort, phenotype, seed and pipeline. Within each cohort, phenotype and seed there is one baseline per metric. Subtraction reproduces both stored changes to within 0.000000000000001. No reported cross-validated squared score exceeds the squared correlation by more than 0.000000001. The comparisons in Figures 3 and 5 reproduce all twelve selected HCPD changes after rounding. For attention, feature selection before splitting raises median correlation from 0.014263 to 0.484012.

![Single-seed and repeated-seed changes in the ABCD example](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For each of twelve cohort and outcome combinations, subtract the baseline median from the leaky median. With feature leakage, correlation increases range from 0.02151 to 0.52258 and changes in the cross-validated squared score from 0.02142 to 0.47229. The respective published lower limits are 0.03 and 0.01. With 20% subject duplication the minimum correlation increase is 0.03935 for HCPD age. This agrees with the local 0.04 example but falls below the pooled 0.06 lower limit. All 24 correlation contrasts remain positive.

The sample standard deviation of single-iteration changes is greater at 100 than at 400 in all 51 applicable cohort, phenotype and leakage combinations. The comparisons use descriptive spread. Repeated splits share observations and cannot serve as independent clinical replicates.

## Falsification Checks & Alternative Explanations

Taking medians of paired differences yields −0.05944 to 0.00471 for the ABCD site example, still narrower than the individual range. Using means or paired medians also leaves the full-sample minima outside the reported rounding intervals. Two smaller discrepancies concern single-iteration minima. For family leakage at 100 the observed −0.34994 rounds to −0.35 against −0.34 in prose. For feature leakage at 400 the observed 0.09393 rounds to 0.09 against 0.10. Approximation or intermediate rounding could explain these differences.

## Limitations & Scope of Verdict

The workbook supports the reported direction of the principal effects. It cannot authenticate the original scans, subject identities or fold construction. This audit did not reconstruct controlled-access participant data, retrain the pipelines or assess every sensitivity model. The discrepancies affect the reporting of ranges and cohort sizes.
