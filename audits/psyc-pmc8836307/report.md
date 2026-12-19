# Audit Report: Examining emotional functioning in misophonia: The role of affective instability and difficulties with emotion regulation.

- Work ID: `psyc-pmc8836307`
- Track: `psychology`
- DOI: `10.1371/journal.pone.0263230`
- PMCID: `PMC8836307`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The target is a PLOS ONE article on misophonia, emotion regulation, affective lability, COVID-19 exposure, anxiety and depression. The canonical text and tables come from the JATS XML record for PMC8836307, cached in the desk and anchored in the proof. The Methods describe a nonclinical sample of 297 adults recruited through Amazon Mechanical Turk. The Participants section states that 384 people completed the study and that the analysis used the 297 who answered all three attention checks correctly.

The cached record contains three table-wrap elements, all with cell bodies. Table 1 gives demographics and sample characteristics. Table 2 gives bivariate correlations with a note stating N = 265. Table 3 gives three multiple linear regressions with unstandardized B, standard error, standardized beta, p, and R-squared values. The record has no supplementary files, and the precheck found no trial registration to compare.

## Audited Claims & Verbatim Quotes

The Methods state: "A sample of 297 participants completed questionnaires assessing misophonia, emotional functioning, depression, anxiety." The Participants section adds: "Of the 384 participants who completed the study, we utilized data from the 297 participants who responded correctly to all three attention checks. Demographic information for the final sample is displayed in Table 1."

Table 1 has no n in its header. The sentence above links it to the 297 analysed participants, and its categories sum to 297 in every block that I tested. The Table 2 note reads "p < .01, N = 265, Correlations used logarithmically transformed variables as indicated in text." The text does not state an exclusion that would reduce 297 to 265.

The Table 1 sex, ethnicity, education and income blocks print counts and one-decimal percentages. The Table 3 DERS-SF row for the MQ composite severity outcome prints B = 3.96, SE = 1.07, beta = .26, and p "< .0001".

## Deterministic Forensic Verification

I ran five partition rows through the `supplement_conservation` kernel in `denominator_conservation` mode: Table 1 sex (156 + 141), ethnicity (19 + 278), education (nine categories), household income (six categories), and race (nine categories). All five returned a raw discrepancy of 0 and the verdict REPRODUCED_CLEAN.

I sealed four rows as substantive checks: sex, ethnicity, education and household income. Each sums exactly to 297 and each has printed percentages that reproduce at one decimal. Those four splits contain 19 printed percentages, and all 19 match. The race block is not counted. It sums to 297 and its percentages reproduce, but the paper does not say whether race was single-select, and the rule for unstated mutually exclusive categories applies. The education and income categories are ordered bins that a respondent occupies one of, and the paper does not state this either. Their sums reproduce exactly, so I sealed them and note the assumption here.

In total I recalculated 28 printed percentages in the five Table 1 blocks, and all 28 reproduce at one decimal place. The closest value to a rounding boundary was 8.8% for household income of 0 to 10,000 (exact 8.754), which reproduces.

For Table 3 I checked the R-squared increments. Step 2 minus step 1 gives .28 - .24 = .04 for the MQ composite model and .51 - .44 = .07 for the DERS-SF total model. Both match the printed increments. I did not seal the regression coefficients. Each t is B divided by SE. The regression N is not printed, so I recomputed two-sided p values at df = 255 as an assumed residual degrees of freedom; the DERS-SF result gives the same conclusion at df = 257 and 295. For the CEFIS row, B = .13 and SE = .05 give t = 2.60 and p of about .010 at df = 255. The printed p is .005. The rounding bounds of B and SE, .125 to .135 and .045 to .055, give t between 2.27 and 3.00 and p between about .003 and .024. The printed .005 lies inside that range, so I did not treat it as a discrepancy.

Discrepancies I saw but did not count: (1) The DERS-SF row in the MQ composite model prints p as "< .0001". Its printed B and SE give t between 3.68 and 3.72, and the two-sided p is about .0003 at df = 255. The significance decision is unchanged, so under the rule for p mismatches that do not change the decision, this is recorded here only. (2) The Table 2 note gives N = 265, while the Methods describe 297 analysed participants. The text does not explain the difference, so I did not count it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the sealed rows is counting. Each split is a partition of the same total of 297, so the kernel tests whether the printed subgroup counts sum to that total. Every sealed split sums exactly, so no counterfactual total is needed to reproduce a printed value.

Sensitivity follows the kernel tolerance. A subgroup count one lower or higher than printed would change the sum by one and be flagged with a raw discrepancy of plus or minus one. A percentage would be flagged only when the derived value and the printed value differ by more than two half-units at the printed precision, which is 0.1 percentage point at one decimal. Under that rule none of the 28 recalculated percentages is flagged.

The R-squared and t-value checks above are not sealed and therefore carry no flag. For the DERS-SF row, a two-sided p of about .0003 matches the printed B and SE, while a p below .0001 at these degrees of freedom would require a t value of about 4.0 or higher. The printed B and SE give t between 3.68 and 3.72, so no rounding of them reaches that level.

## Falsification Checks & Alternative Explanations

The methods quote required by the verdict is the Participants passage quoted above, describing 384 completers and 297 retained after attention checks. Under the alternative that the 297 retained participants are the denominator for every Table 1 split, the sums reproduce exactly, so no split requires a different denominator.

The alternative that Table 2 uses a smaller analysed sample of 265 cannot be checked from the paper, because the text states no exclusion and the table prints only the MQ Total Score row. I left this uncounted rather than assert a cause. No Table 2 value is sealed.

The DERS-SF p mismatch has two benign explanations that the paper does not rule out: a different residual degrees of freedom, or a bound reported from a different model specification. Neither changes the significance decision, so neither is counted.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in Table 1 of the psychology article, which sum to 297, plus the R-squared increments in Table 3. It does not cover the regression coefficients, the correlations in Table 2, or the Table 3 p values, because the regression N is not printed. The record has no supplementary files and no registry entry to compare. The verdict makes no statement about the validity of the measures, the sample, or the authors' conclusions about emotional functioning.
