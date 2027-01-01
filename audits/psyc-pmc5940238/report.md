# Audit Report: Altered distribution of ATG9A and accumulation of axonal aggregates in neurons from a mouse model of AP-4 deficiency syndrome.

- Work ID: `psyc-pmc5940238`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pgen.1007363`
- PMCID: `PMC5940238`
- Journal: PLoS genetics
## Target Work & Canonical Source Anchors

The audited article is the 2018 PLoS Genetics report on ATG9A distribution and axonal aggregates in a mouse model of AP-4 deficiency (DOI 10.1371/journal.pgen.1007363; PMCID PMC5940238). The canonical source is the cached PMC full-text XML for this PMCID. The statistics in scope are printed in the Results paragraphs on motor and behavioral phenotypes and in the Quantification and statistics section of the Methods. The article has no numbered data tables, so table-based kernels were not applicable. Mechanistic claims about ATG9A trafficking and autophagy were outside what the statistical kernels can recompute.

## Audited Claims & Verbatim Quotes

Four printed comparisons were audited. Each is quoted from the Results section.

- Rotarod: "KO: 15.7 ± 1.0 RPM, n = 19; WT: 26.9 ± 1.0 RPM, n = 22; t(39) = 7.335, P<0.0005".
- Grip strength: "KO: 0.84 ± 0.03 N, n = 25; WT: 1.27 ± 0.05 N, n = 27; t(50) = 8.004, P<0.0005".
- Open-field distance: "KO: 72.1 ± 4.6 m, n = 12; WT: 60.2 ± 3.3 m, n = 12; t(22) = 2.105, P = 0.047".
- Startle response: "(KO: n = 22; WT n = 22; F(1,504) = 61.32, P<0.0005)".

The Methods state the test and the summary statistic: "unpaired two-tailed student t test or two-way ANOVA for repeated measures" and "Data were represented as the mean ± SEM." Degrees of freedom match the stated group sizes in all three t tests (n1 + n2 - 2 = 39, 50 and 22).

## Deterministic Forensic Verification

Each printed t statistic was converted to a two-tailed p-value at its stated degrees of freedom. The p-values were 7.46e-09 for t(39) = 7.335, 1.64e-10 for t(50) = 8.004 and 0.0469 for t(22) = 2.105. The first two agree with the printed P<0.0005. The third rounds to the printed P = 0.047. The startle F(1,504) = 61.32 gives p = 2.9e-14, which agrees with the printed P<0.0005. All four nhst checks returned REPRODUCED_CLEAN.

The open-field F(1,22) = 4.43 is the same test as t(22) = 2.105. Squaring 2.105 gives 4.431, which agrees with 4.43 at printed precision, so it adds no independent check.

As a secondary test, the t statistics were recomputed from the printed means and SEM, allowing for rounding of each value to its printed precision. The pooled-variance bounds were 7.434 to 8.365 for the rotarod comparison, with a central value of 7.876. The printed t of 7.335 lies below that range by 0.10. The Welch bounds (7.475 to 8.411) also exclude it. For grip strength the pooled bounds were 6.329 to 8.363, with a central value of 7.231, which includes the printed 8.004. For open-field distance the pooled bounds were 2.059 to 2.146, with a central value of 2.102, which includes the printed 2.105.

Run totals: 4 checks run, 4 passed, 4 sealed. The rotarod recomputation is a real mismatch between printed numbers, and it is unsealed because no kernel check can test it: the available checks convert a printed t to a p value, or compare a printed estimate with its own standard error, and none takes two group means with their SEMs and sizes.

## Counterfactual Mechanism & Sensitivity Analysis

The rotarod discrepancy does not change the conclusion. Using the recomputed central t of 7.876 at 39 degrees of freedom gives a two-tailed p of 1.39e-09, and using the lower bound of 7.434 gives 5.47e-09. Both remain far below the printed P<0.0005, so the claimed direction and significance of the rotarod difference are unchanged. The grip and open-field results are unaffected because their recomputed ranges include the printed values.

The mechanism diagram at diagrams/mechanism.svg shows the three-stage flow used for this audit: the printed statistics, the recomputed p-values and bounds, and the final comparison.

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

Rounding was tested as the first explanation for the rotarod t value, and it does not account for it. The lower bound of 7.434 already uses the smallest mean difference (11.1) and the largest SEMs (1.05) that print as shown. To give 7.335, both SEMs would need to be about 1.07 (derived), which would print as 1.1. Two other explanations remain open. The t test may have been run on a slightly different data set from the one summarized, or one printed value may be a typing error. Three trials per mouse are described in the Methods, but a test on single trials would have more than 39 degrees of freedom, so the printed df speaks against it. The article text does not settle which applies.

The startle F test has 504 denominator degrees of freedom from 44 mice. The Methods describe noise bursts "of various intensities (65 to 120 dB; 10 trials per intensity)". If the steps were 5 dB, there would be 12 intensities, 44 x 12 = 528 mouse-by-intensity values and 528 - 24 = 504 residual degrees of freedom (derived). That is the count for a two-way ANOVA that treats each value as independent. A repeated-measures test of genotype on 44 mice, the design the Methods name, would have 42. The step size is not printed and the model terms are not listed, so this is an unstated-df matter and not a finding.

## Limitations & Scope of Verdict

The verdict covers only the p values of the three printed t tests and the startle F test. It does not extend to the rotarod t value itself, which the printed summary statistics do not reproduce. It does not cover the supplementary figure comparisons reported only as P>0.05, the neuron-count and immunofluorescence comparisons, or the immunoblot quantifications, because those results print no test statistic that can be recomputed. Raw per-mouse data, figure images and the supplementary files were not examined. The verdict makes no judgement about the biological interpretation of ATG9A mislocalization or autophagy.
