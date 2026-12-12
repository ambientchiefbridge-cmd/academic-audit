# Audit Report: Distinct cortical-amygdala projections drive reward value encoding and retrieval.

- Work ID: `psyc-pmc6486448`
- Track: `psych-behavior`
- Journal: Nature Neuroscience (2019)
- DOI: `10.1038/s41593-019-0374-7`
- PMCID: `PMC6486448`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC6486448, cached as `PMC6486448_fullText.xml` from the NCBI eUtils endpoint. The paper is a mouse experimental study. It uses optogenetic, chemogenetic, and pharmacological manipulations (including NMDA and AMPA receptor blockade) of projections from the medial and lateral orbitofrontal cortex (mOFC and lOFC) to the basolateral amygdala (BLA) and reports behavioural measures of reward-seeking, food-port checking, and sucrose palatability across hunger and sated states, with and without re-exposure to a previously paired outcome. Reported results are primarily repeated-measures ANOVA statistics. The record reports five figures and two supplementary files; the supplementary figures (cited as Figs. S1 to S14) were not accessed.

The precheck found no HTML or JATS table elements (`tables=0`) and reports no clinical trial registrations. The statistical content of the running text is the only checkable material in this bundle. The audit makes no assessment of the experimental design, the viral or pharmacological methods, the animal numbers, or the validity of the behavioural measures. Those questions are outside what a deterministic recomputation can establish and would need a domain reviewer.

Values in this report are labelled as printed (typed in the running text), derived (computed by the audit from printed values using the F distribution), or figure-derived (none). No figure image was read.

## Audited Claims & Verbatim Quotes

The Results section prints twenty F statistics with numerator and denominator degrees of freedom and a p-value, in the form "F 2,20 =5.04, P =0.02". Each was located with `python tools/desk.py quote`. Nine of these were recorded as checks in `proof.json`, chosen to cover the range of degrees of freedom and p-value magnitudes reported. Examples of located quotes are "F 2,20 =5.04, P =0.02" (the time effect in Figs 1d-e) and "F 2,25 =9.81, P =0.0007" (Fig 3h). The methods section states the analysis family, in the verified sentence "one- or two-way repeated-measures analysis of variance (ANOVA), as appropriate." That sentence is the methods quote for every check.

## Deterministic Forensic Verification

The check used is `nhst` with test type F. For each statistic the audit computed the upper-tail probability of the F distribution with the printed degrees of freedom, using the SciPy survival function. A check is consistent when that computed value agrees with the printed p-value to the printed number of decimal places, using a half-unit tolerance on the last printed decimal. The audit also computed the rounding bounds on the printed F statistic (half a unit of its last printed decimal) to see whether the printed p-value could be reproduced within the statistic's own rounding.

The printed F statistics, degrees of freedom, and p-values are printed values. The computed p-values are derived. No value was read from a figure.

| Printed test | Printed F and df | Printed p | Computed upper-tail p | Result at printed decimals |
|---|---|---|---|---|
| Figs 1d-e, time | F(2,20) = 5.04 | 0.02 | 0.0169 | Consistent |
| Figs 1d-e, deprivation | F(1,10) = 6.67 | 0.03 | 0.0273 | Consistent |
| Figs 1f-g, deprivation | F(1,10) = 3.9 | 0.08 | 0.0765 | Consistent |
| Fig 2g | F(2,19) = 7.22 | 0.005 | 0.0047 | Consistent |
| Fig 3d | F(2,26) = 0.54 | 0.59 | 0.5891 | Consistent |
| Fig 3f | F(2,26) = 5.06 | 0.014 | 0.0139 | Consistent |
| Fig 3h | F(2,25) = 9.81 | 0.0007 | 0.0007 | Consistent |
| Fig 4f | F(2,24) = 9.25 | 0.001 | 0.0011 | Consistent |
| Treatment main effect (F 1,4) | F(1,4) = 8.78 | 0.04 | 0.0414 | Consistent |

All nine recorded checks are consistent at the printed decimals. The largest absolute difference between a computed and a printed p-value among them is 0.0035, for Figs 1f-g, deprivation with F(1,10) = 3.9.

Two other printed statistics were examined and not recorded as checks. The statistic F(2,23) = 4.48 with printed P = 0.03 yields a computed p of 0.0227, with F rounding bounds 0.0227 to 0.0228. The printed p-value rounds to 0.03 only if it lies in the interval 0.025 to 0.035, so the printed value is outside the range that rounding of F can explain. The nhst verifier treats differences up to 0.01 as within its drift tolerance, and would classify this statistic as clean, so it is not counted as a finding here. The statistic F(1,4) = 0.01 with printed P = 0.91 yields a computed p of 0.9252; rounding of F to 0.005 to 0.015 gives p between 0.9084 and 0.9470, which overlaps the printed rounding interval 0.905 to 0.915. The verifier would flag the difference from the point estimate (0.0152) as drift, but the rounding of the statistic accounts for it, so the audit does not assert drift.

The audit did not run the t-test statistics, which appear in the running text in a smaller number, or the Bonferroni-corrected comparisons. Their degrees of freedom and the multiple-comparison adjustment are not fully printed in the text, so no recomputation was attempted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the nine recorded checks, no counterfactual is needed, because each printed p-value agrees with the exact value at the printed decimals.

For the statistic F(2,23) = 4.48 with printed P = 0.03, the exact upper-tail p falls below the printed rounding interval. Holding the degrees of freedom fixed, a printed P of 0.03 would be reproduced by an F statistic between 3.892 and 4.349 (derived), so the printed F of 4.48, which lies above that range, is not consistent with the printed P at the printed decimals. This value is a sensitivity bound on the printed statistic, not a claim about which printed number is correct.

For the statistic F(1,4) = 0.01 with printed P = 0.91, a printed p in the interval 0.905 to 0.915 would correspond to an F statistic between 0.0129 and 0.0162 (derived). That range overlaps the rounding interval 0.005 to 0.015 of the printed F of 0.01, so the printed F and printed p are compatible, and no counterfactual is required for that statistic.

## Falsification Checks & Alternative Explanations

Three benign explanations were considered for the one statistic whose printed p-value lies outside its rounding bounds. First, the reported p-value could come from a different test, such as a Bonferroni-adjusted or a Greenhouse-Geisser-corrected value, where the reported F and degrees of freedom are uncorrected. The text states Bonferroni correction for some comparisons, and the methods quote does not specify which tests were corrected or whether degrees of freedom were adjusted. Second, the printed F or degrees of freedom could have been transcribed from a different model or a different figure panel. The audit cannot determine which. Third, the difference could be a typographical value in the printed paper. The audit does not assign a cause.

The falsification field `methods_quote` for each recorded check uses the verified sentence about repeated-measures ANOVA, which establishes the test family. It does not establish that every printed p-value was taken from the uncorrected F distribution, and it does not describe any adjustment applied to the reported statistics.

The recorded checks are not strong evidence that the experiments were run as described. They show only that the printed p-values agree with the printed F statistics and degrees of freedom. A consistent p-value does not establish the sample sizes, the number of animals per group, or the exclusion rules, none of which the audit could recompute from the running text.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the nine recorded F-test checks. It covers only the printed p-values of those statistics. It does not cover the figures, the twenty-statistic set in full, the t tests, the Bonferroni-corrected comparisons, the supplementary figures S1 to S14, the raw data, or the experimental methods. The audit did not access the supplementary files, the figure images, or any data deposit.

The one printed statistic that lies outside its rounding bounds, F(2,23) = 4.48 with printed P = 0.03, is not counted as a finding, because the verifier's tolerance does not classify it as drift and the audit does not assign a cause. A reader who applies the rounding interval strictly would count it as a discrepancy. The F(1,4) = 0.01 statistic is consistent with its own rounding and is not asserted.

The check does not address whether the behavioural measures, the manipulations, or the animal numbers support the paper's conclusions. Those questions require a domain reviewer for wet-lab neuroscience.
