# Audit Report: A pilot study of closed-loop neuromodulation for treatment-resistant post-traumatic stress disorder.

- Work ID: `clin-pmc10209131`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-023-38712-1`
- PMCID: `PMC10209131`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is a 2023 pilot study in Nature communications that reports amygdala intracranial EEG recordings during emotional image and script tasks in participants with treatment-resistant PTSD, followed by closed-loop stimulation. The canonical full-text source is `pmc_pmc10209131` (JATS XML). The registry record is `ctgov_nct04152993` (ClinicalTrials.gov NCT04152993). The source identifiers, URLs and SHA-256 digests are listed in `source_snapshot.json`.

The Methods state that 8 participants completed the study, all male, aged 28 to 68, of whom 2 had treatment-resistant PTSD and 6 had epilepsy (printed counts). The main text contains no tables. The precheck counted 3 figures and 5 supplementary items and found no retracted references. The statistics this audit covers are the printed t statistics with degrees of freedom and p-values in the Results, which come from linear mixed-effects models fitted in MATLAB.

## Audited Claims & Verbatim Quotes

Four printed t statistics were selected from the Results and verified with `desk.py quote`. Each check quotes its own sentence in `proof.json` through the generated `source_locator`. The statistics are:

1. t(391) = 5.02, printed p < 0.001 (amygdala theta, negative versus positive/neutral images, TR-PTSD participants).
2. t(30) = 2.57, printed p = 0.02 (traumatic versus pleasant script, TR-PTSD participants).
3. t(196) = 4.29, printed p < 0.001 (TR-PTSD 1, pre-stimulation images).
4. t(45) = 2.14, printed p = 0.04 (TR-PTSD 1, post-stimulation scripts).

A figure legend states that the permutation testing used "a two-sided linear mixed model", which supports the two-tailed recomputation used here.

## Deterministic Forensic Verification

Each p-value was recomputed as twice the upper tail of the t distribution at the printed degrees of freedom, using scipy. Values marked derived were computed in this audit. Values marked printed are copied from the paper.

- chk-1: printed t = 5.02, df = 391, printed p < 0.001. Recomputed p = 7.87e-07 (derived). Consistent.
- chk-2: printed t = 2.57, df = 30, printed p = 0.02. Recomputed p = 0.01538 (derived). Consistent at two decimals.
- chk-3: printed t = 4.29, df = 196, printed p < 0.001. Recomputed p = 2.80e-05 (derived). Consistent.
- chk-4: printed t = 2.14, df = 45, printed p = 0.04. Recomputed p = 0.03781 (derived). Consistent at two decimals.

Rounding bounds were computed, not asserted. For chk-2, a printed t anywhere from 2.565 to 2.575 gives p from 0.01520 to 0.01556 (derived), and both values round to 0.02. For chk-4, a printed t from 2.135 to 2.145 gives p from 0.03739 to 0.03824 (derived), and both round to 0.04. For chk-1, a printed t from 5.015 to 5.025 gives p from 7.68e-07 to 8.06e-07 (derived), well below the printed 0.001 threshold.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No discrepancy was found, so no counterfactual value is reported. For the decision at alpha = 0.05, the two-tailed critical values at the printed degrees of freedom are 2.042 for df = 30 (derived) and 2.014 for df = 45 (derived). The printed t values of 2.57 and 2.14 therefore lie above their critical values by 0.53 and 0.13 respectively (derived). The significance decisions for chk-2 and chk-4 would change only if the printed t fell below these thresholds, which is far outside the rounding bounds above. For chk-1 and chk-3 the critical values are about 1.97 for both (derived), and the printed statistics are well above them.

## Falsification Checks & Alternative Explanations

Each check required the methods quote for the REPRODUCED_CLEAN verdict. The Methods state that the restricted maximum likelihood method was used to fit the model, with participant and electrode contact as random effects. The check confirms only that each printed p-value is arithmetically consistent with its printed t and df. It does not test the model specification, the random-effects structure, or the degrees-of-freedom convention.

Alternative explanations were considered. The text does not state the degrees-of-freedom method. A different convention, such as a containment or Satterthwaite approximation, would change the recomputed p-value for the same t statistic. The consistency reported here therefore holds under the printed df, and the audit cannot rule out a different df convention from the text. Multiple-comparison handling across time and frequency windows was not recomputed; the text describes cluster-based permutation testing for the figure-level analyses. The statistics were not checked against the supplementary tables or the raw recordings.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that four printed t statistics are consistent with their printed degrees of freedom and p-values at the printed precision. The precheck scanned 15 significant tests for fragility leads, and the four checks cover the printed t tests in the Results with explicit df. It does not assess the validity of the mixed-effects models, the clinical claims, or the sample size of two treated participants. The cluster-based permutation results, the confidence intervals, and the Cohen's d values were not recomputed. No discrepancy appeared during the four checks, so no discrepancy was set aside under the non-counting rules. The audit ran without the raw iEEG data, which are not in the open-access package.
