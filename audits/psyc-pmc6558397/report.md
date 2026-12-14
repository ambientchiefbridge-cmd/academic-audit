# Audit Report: Associations Between Environmental Conditions and Executive Cognitive Functioning and Behavior During Late Childhood: A Pilot Study.

- Work ID: `psyc-pmc6558397`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2019.01263`
- PMCID: `PMC6558397`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is one JATS XML record for PMC6558397, retrieved from the NCBI E-utilities endpoint. The source snapshot records SHA-256 `9dc629c044d668a098531e831f8f0223ac0a5d597a0f043b31c9ddbfe853aebb` for that file. The article reports a pilot study of children aged 8 to 11 years, recruited through telephone screening and a home visit. It fits three-step hierarchical regressions (age, sex and income; then the HOME score; then neighborhood condition) to six executive-function measures (Table 5) and to Child Behavior Checklist scales (Table 6). Table 4 gives summary statistics for the cognitive and behavioral variables. The precheck counted six tables, one figure, no supplementary files, no trial registration numbers and no retracted references. The reference-integrity lookups returned HTTP 429 and were not completed, so the reference list was not checked against external records.

The sample size of 66 is a printed value from the sentence that begins "The final sample included 66 children". Values labelled as derived were computed in this audit from printed values. No value was read from a figure image. Figure 1 was not used.

## Audited Claims & Verbatim Quotes

Three descriptive means in Table 4 were tested as claims about the analysed sample. The printed rows read "Aggressive behavior 4.52 4.47 3.00 0.00 18.00 0-18" (mean 4.52, SD 4.47), "Total behavior score 23.23 17.00 21.00 3.00 72.00 0-103" (mean 23.23) and "Attention 3.55 3.55 3.00 0.00 15.00 0-15" (mean 3.55). The CBCL subscale and total scores are sums of integer item scores, so each printed mean should equal an integer sum divided by the number of children.

The methods section states that "Descriptive statistical analyses were initially conducted to reveal missing data and extreme outliers" and that no changes were made to the dataset. The footnote to Table 5 reads "∗p < 0.05; ∗∗p < 0.01" and states that "Standardized betas are provided for full models." These statements define the significance marks and the sample used for the descriptive rows.

## Deterministic Forensic Verification

Three GRIM checks were run with a sample size of 66, two printed decimals and one item per score. Each check asks whether some integer sum divided by 66 rounds to the printed mean.

- Aggressive behavior, mean 4.52. The rounding window is 4.515 to 4.525. The only integer sum in that window is 298, and 298/66 = 4.5152, which rounds to 4.52. This check reproduces.
- Total behavior score, mean 23.23. The window is 23.225 to 23.235. The only integer sum is 1533, and 1533/66 = 23.2273, which rounds to 23.23. This check reproduces.
- Attention, mean 3.55. The window is 3.545 to 3.555. The only integer sum is 234, and 234/66 = 3.5455, which rounds to 3.55. This check reproduces.

The same three means are also arithmetically possible at n = 60 (sums 271, 1394 and 213). The verdict therefore does not depend on which sample size the descriptive rows used.

Regression consistency was recomputed from the printed R-squared and F values but is not counted as a check. For the step-one models (three predictors), the printed F values for the SWM between-search-errors model (5.297) and the RVP model (5.263) match a sample of 60 (recomputed 5.296 and 5.265). At n = 66 they give 5.863 and 5.829. The step-three change for rule breaking (printed 13.557) matches n = 60 (13.564) and not n = 66 (15.072). The text does not disclose an exclusion that would reduce the sample from 66 to 60, so this denominator difference is recorded below and not counted as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the link between a printed two-decimal mean and a whole-number sum. At n = 66 the attainable means are the integer sums divided by 66, which are spaced about 0.0152 apart. Derived from that spacing, about 66 of every 100 two-decimal values fall inside some attainable window, so an arbitrary printed mean would have roughly a one-in-three chance of being impossible. All three printed means fall on attainable values.

The sensitivity bound is one unit in the sum. Changing the Aggressive behavior sum from 298 to 297 gives 4.5000, which would print as 4.50, and to 299 gives 4.5303, which would print as 4.53. Only 298 reproduces the printed 4.52. The same one-unit test gives a unique sum for each of the other two means (1533 and 234). Under n = 60 the unique sums are 271, 1394 and 213.

For the regression rows, the sensitivity question is the denominator. The printed step-one F values reproduce to three decimals at n = 60, which means the regression models appear to have been fitted to 60 children while the text describes 66. At n = 66 the printed F of 5.297 would imply an R-squared of about 0.204 (derived), whereas the table prints 0.221 for that model.

## Falsification Checks & Alternative Explanations

Each GRIM check was a falsification attempt. A non-integer scoring scheme, a different denominator, or a transcription error in the printed mean could each have made a window empty. None did.

Alternative explanations were considered. First, the descriptive rows may use a subset of the 66 children. The three checks remain possible at n = 60, so this explanation is not contradicted by them. Second, the CBCL subscales may have been scaled or weighted. The methods describe the standard Achenbach scoring, which produces integer subscale sums, and no weighting is described. The item-per-score assumption is therefore stated as an assumption.

Discrepancies seen but not counted, under the audit rules:

- Denominator. The printed F values and F-changes in Tables 5 and 6 recompute at n = 60, not at the stated n = 66, and no exclusion is disclosed.
- Table 6, total behavior, neighborhood. The printed B of 26.30 with CI 0.199 to 52.404 implies t of about 2.02 at 60 degrees of freedom and p of about 0.048, but the row carries no significance mark. The p is derived from the interval and an assumed test, not printed, so it is not counted.
- Table 6, aggression, neighborhood. The interval 0.008 below zero to 14.484 implies p of about 0.050 with no mark. Same reason as above.
- Table 5, IQ, step two. The printed R-squared is 0.137, while the Results text gives R-squared = 0.16 for the same association.
- Results text. The age contribution is given as 17.7 to 23.0 percent. The printed step-one R-squared values for SWM and RVP are 0.221 and 0.220, which are 22.1 and 22.0 percent.
- Table 2 income range is printed as $5,000 to $276,000, while the Results text gives $5000 to $176,000.
- One Results sentence is cut off mid-clause ("(p, with reports"). This is a printed truncation and is not counted.
- Table 5, IQ, step two carries a single significance mark, while the text describes p < 0.001 for the same association.

## Limitations & Scope of Verdict

The verdict rests on three GRIM checks. These test whether the printed means are arithmetically possible for a stated sample size and integer scoring. They do not test whether the reported regression effects, the sample description or the conclusions are correct. The regression recomputation, which points to a 60-child denominator, is reported but not counted, so the verdict neither confirms nor rejects that denominator.

No raw data, analysis code or supplementary material was available. The article's one figure was not analysed. Reference-integrity lookups returned HTTP 429 and were not completed. The verdict describes only the checks listed in the proof bundle and does not assert that any other value in the article is correct or incorrect.
