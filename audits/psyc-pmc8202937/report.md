# Audit Report: Intrinsic connectivity reveals functionally distinct cortico-hippocampal networks in the human brain.

- Work ID: `psyc-pmc8202937`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pbio.3001275`
- PMCID: `PMC8202937`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

The target is a 2021 PLoS Biology research article on resting-state functional connectivity of the hippocampus and cortical networks. The canonical source is the JATS XML record retrieved from the NCBI efetch endpoint, recorded as `pmc_pmc8202937` (`jats_xml`) with SHA-256 `b6525bc1ecf10f2f513467331a0dad00b6dc90116142e72bf8472309a71cc1b6`.

The Results section states that the primary resting-state analysis used data "acquired from 40 participants". The Methods section states that 45 healthy young adults were recruited for the primary dataset and that five outlier subjects were excluded from further analyses. The arithmetic 45 minus 5 gives 40, which matches the stated Results count and the degrees of freedom of 39 used by the paired and one-sample tests reported in the path-length analysis.

The precheck parsed zero tables and eight figures. No printed table was available for recomputation. The printed quantities used in this audit are the t statistics, degrees of freedom, and p-values in the path-length paragraphs of the Results. Data deposits listed in the metadata (a GitHub repository and two Neurosynth repositories) were not fetched, and the 12 supplementary files were not opened.

## Audited Claims & Verbatim Quotes

Four printed path-length comparisons were selected for recomputation. Each is quoted by its statistical string only, with the full locator stored in `proof.json`.

- Removal of random nodes, DMN and visual network: `t (39) = 9.4`, `p < 0.001` (check `chk-1`).
- Removal of random nodes, hippocampus and visual network: `t (39) = 3.15`, `p = 0.003` (check `chk-2`).
- Removal of spatially matched control nodes, hippocampus and visual network: `t (39) = 7`, `p < 0.001` (check `chk-3`).
- Removal of matched control regions, DMN and visual network: `t (39) = 5.5`, `p < 0.001` (check `chk-4`).

The degrees-of-freedom value of 39 is tied to the Results sentence reporting 40 participants. The statistical method for the random-node comparisons is given in the Methods as a one-sample t test on z-scores. The method for the control-region comparisons is given as paired t tests. The Methods do not state whether the tests are one- or two-tailed, so the reproduction below assumes two-tailed tests.

## Deterministic Forensic Verification

Each printed p-value was recomputed as a two-tailed p from the t distribution with 39 degrees of freedom, using the scipy t-distribution in a standalone Python process. The table below lists printed values, derived values, and rounding bounds. Bounds were computed by evaluating the two-tailed p at the endpoints of the interval implied by the printed t precision.

- `chk-1`: printed t = 9.4, printed p < 0.001. Derived two-tailed p is about 1.2e-11 to 1.7e-11 across the t bounds [9.35, 9.45]. The printed inequality holds, so the check is REPRODUCED_CLEAN.
- `chk-2`: printed t = 3.15, printed p = 0.003. Derived two-tailed p is 0.00313 at the printed value and 0.00309 to 0.00317 across the bounds [3.145, 3.155]. The printed p rounds to 0.003 at three decimals, so the check is REPRODUCED_CLEAN.
- `chk-3`: printed t = 7, printed p < 0.001. Derived two-tailed p is 2.0e-8 at the printed value and 1.8e-8 to 2.5e-8 across the bounds [6.95, 7.05]. The printed inequality holds, so the check is REPRODUCED_CLEAN.
- `chk-4`: printed t = 5.5, printed p < 0.001. Derived two-tailed p is 2.56e-6 at the printed value and 2.2e-6 to 3.0e-6 across the bounds [5.45, 5.55]. The printed inequality holds, so the check is REPRODUCED_CLEAN.

All four values were read from the JATS text, not from a figure image. No value in this report was read off a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism check compares the printed statistic with the degrees of freedom implied by the stated sample. For the path-length comparisons, 39 degrees of freedom corresponds to 40 participants. The sensitivity question is whether an alternative tail convention would have produced the printed p-value. For `chk-2`, a one-tailed p from the same t and df is 0.00157, which rounds to 0.002 at three decimals. The printed 0.003 therefore agrees with the two-tailed convention and not the one-tailed convention. The other three checks have printed p-values in inequality form, so the tail convention changes their p-values by a factor of two without changing the printed inequality.

No counterfactual was needed to establish any finding. The four checks reproduce under the stated assumptions, and the sensitivity result above concerns only which tail convention matches the printed value.

## Falsification Checks & Alternative Explanations

The df of 39 could also arise from a different analysis unit. The four checks were examined against the sample description and both stated test types (one-sample on z-scores, and paired) produce 39 degrees of freedom for 40 subjects, so the df alone does not distinguish between them. The p-values reproduce under the t distribution with df 39 in every case, which is the reported quantity.

Discrepancies seen but not counted:

- `t (39) = 0.7, p = 0.5` (frontal parietal comparison). Derived two-tailed p is 0.488. The printed value 0.5 is consistent with one-decimal rounding of p. The t bounds [0.65, 0.75] give p between 0.458 and 0.520, which contains 0.5. This is a rounding-level difference and does not change the significance decision.
- `t (38)` in the one-sample tests for the DMN and MTN ranges, and `t (37)` in the hippocampal laterality and subnetwork tests. These df imply samples of 39 and 38, while the Results state 40 for the primary dataset. The text does not state a per-analysis N, so these may reflect exclusions that are not described. They were not recomputed beyond noting the df.
- `t (21) = 18.5`, described in the text as a repeated measures ANOVA. A t statistic is printed. For a one-df contrast, an F statistic equals the square of t, which would give 342.25. The label does not change the printed p-value.
- `t (43) = 3`, `t (32) = 2.7`, `t (28) = 2.7`, `t (35) = 3.7`. These come from analyses whose sample sizes are not stated in the paragraphs reviewed, so they were not checked.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to four printed t statistics with df 39 from the path-length analysis. These four checks are from one analysis family and one sample, and they are not independent of each other. No tables were parsed. The Neurosynth correlations, the representational similarity t statistics with df 21, the secondary dataset analyses, and the supplementary files were not recomputed. The GitHub data repository was not fetched, so no value was checked against raw data. Tail convention is not stated in the paper, and the reproduction assumes two-tailed tests. The verdict does not address the scientific interpretation of the network findings.
