# Audit Report: Role of maternal preconception nutrition on offspring growth and risk of stunting across the first 1000 days in Vietnam: A prospective cohort study.

- Work ID: `nutr-pmc6117029`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0203201`
- PMCID: `PMC6117029`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6117029` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6117029&retmode=xml` (SHA-256: `d63a50d49f782df2974f22ae87c6cf58c9704720a085707c67384d63d8c1604e`)
- `ctgov_nct01665378` (`clinicaltrials_json`): the registry record for NCT01665378, used for the registered primary outcomes.

The article analyses 1,409 women and their offspring from the PRECONCEPT randomised trial of preconception micronutrient supplementation in Vietnam. The outcomes are stunting at 2 years (height-for-age Z below -2) and height-for-age Z at 2 years. Stunting risk is estimated with Poisson regression, giving incident risk ratios (IRR) with 95% confidence intervals, in five models that differ only in the cut-off used for low preconception BMI or weight. A path analysis links maternal size to fetal growth and size at birth.

The precheck found two tables. Table 1 gives maternal, fetal and child characteristics for n = 1,409 as percentages and means without counts. Table 2 gives the five IRR models. The registry record lists height-for-age Z at 2 years among the primary outcomes, which matches the outcome analysed. Figure 1 (participant flow) was not available as an image, so its counts were not read. The supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The checked claims are the prevalence of low preconception BMI, the prevalence of overweight and obesity, the preterm-birth prevalence, the participant flow counts, the IRRs in the abstract, and the significance stars in Table 2.

- Table 1: "BMI < 18.5 (%) 30.3" and "BMI > 23 (%) 5.9" and "Preterm birth (%) 9.4".
- Table 2 footnote: "is 30.9%, 20.8%, 12.4% and 6.7%, respectively" for the BMI cut-offs below 18.5, 18.0, 17.5 and 17.0.
- Discussion: "The low prevalence of maternal overweight/obesity (5%)".
- Results: "At birth, nearly 12% of children were SGA and 9.5% were preterm".
- Methods: "1,599 had live births (1579 singleton births, 10 twins)".
- Abstract: IRR 1.85 (95% CI 1.51 to 2.28) and IRR 1.35 (95% CI 1.10 to 1.65).

## Deterministic Forensic Verification

Three claim-consistency checks were sealed, using the matched mode for text-against-table and table-against-footnote pairs. Two fail and one passes. Both failures are tier 2 and do not affect the headline.

First, Table 1 prints 30.3% for pre-pregnancy BMI below 18.5, and the Table 2 footnote prints 30.9% for the same cut-off. The footnote's other three values (20.8%, 12.4% and 6.7%) match Table 1 exactly, so both describe the same 1,409 women. The gap is 0.6 points against a tolerance of 0.1. Second, the Discussion gives overweight/obesity as 5%, and Table 1 prints 5.9% for BMI above 23. The gap is 0.9 points against a tolerance of 0.55. Third, the Results give 9.5% preterm and Table 1 gives 9.4%. The gap of 0.1 equals the tolerance, so it passes.

Hand checks on Table 2 covered 70 printed IRR entries across the five models. All 70 estimates lie inside their 95% intervals. All 70 estimates agree with the geometric midpoint of their intervals within rounding. For 69 of the 70, the printed significance star agrees with a Wald test on the log scale. The exception is Model 1, primary school, with an IRR of 2.30 and an interval of 1.26 to 4.18. The Wald p is 0.0065, which would print as two stars, and the printed value is one star. Model 4 prints the same interval bounds for the same row and shows two stars. This entry is not sealed, because no kernel mode tests a printed star against a confidence interval.

Table 1 percentages without counts were checked by sums. The education categories sum to 100.1, within the four half-units of one decimal, and the gestational weight gain categories sum to 100.0. On n = 1,409 every one-decimal percentage is reachable by some whole count.

Counted after the final seal: 3 checks sealed (2 that fail, 1 that passes). Of the 70 IRR entries, 69 pass the star test and 1 is unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

BMI below 18.5. The two printed values, 30.3% and 30.9%, are integer-feasible on n = 1,409 (427/1,409 = 30.30%, 435/1,409 = 30.87%). Both are also feasible on 1,599 (484/1,599 = 30.27%, 494/1,599 = 30.89%). The denominator therefore does not decide between them. The three exact matches with Table 1 show that the footnote refers to the same women. The Table 1 value of 30.3% is the one that differs from the footnote, and no arithmetic in the paper explains the 0.6-point difference.

Overweight/obesity. The Table 1 count is 83/1,409 = 5.89%, which rounds to 5.9. A count that prints as 5% at zero decimals must lie between 64 and 77 (4.54% to 5.47%), so the two printed values differ by at least 6 women. The Methods define overweight as BMI of 23 or more, while the Table 1 row reads 'BMI > 23'. Changing to 'at or above' can only add women, so it cannot lower 5.9% to 5%.

Model 1 significance star. Using the printed interval and the Stata-style Wald test on the log scale, SE = (ln 4.18 - ln 1.26) / 3.92 = 0.3059, z = ln(2.30) / 0.3059 = 2.72, and the two-sided p is 0.0065 (rounding range 0.0061 to 0.0069). A test on the odds-ratio scale, z = (OR - 1) / (OR x SE), gives z = 1.85 and p = 0.065. Neither calculation gives the single star that is printed.

Participant flow. The text gives 1,579 singleton births and 10 twins, which sums to 1,589, not 1,599. The sum closes only if the 10 twins are 10 pairs. The paper does not say which, so this count is not sealed. The 190 women between 1,599 live births and 1,409 analysed are not split by criterion in the text.

## Falsification Checks & Alternative Explanations

For the BMI mismatch, a different sample would change the value, but the three exact matches indicate one sample. A transcription error in one table is possible. The paper does not state a correction, so the result is not explained by any stated method.

For the overweight mismatch, the only definitional difference is the treatment of BMI exactly 23.0, and it cannot move 5.9% to 5%. A different cut-off, such as 25, would be a different quantity, and the paper does not print one.

For the Model 1 star, rounding of the interval bounds cannot explain the gap: the bounds are printed to two decimals, and with those rounding limits the p-value stays between 0.006 and 0.007. The Model 4 row, with identical printed bounds, shows two stars. A typographical error in the star is one explanation; the paper does not discuss it.

For the preterm value, the 0.1 gap sits exactly on the tolerance of two half-units, so it is within rounding and is not a finding.

The abstract summarises IRRs of 1.33 and 1.39 as "1.3 times". This is wording, not a printed quantity, and it is not sealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two tier 2 text-and-table mismatches in prevalence values. Neither affects the headline risk ratios, and the main findings rest on Table 2. The audit covers the article text, the tables and the registry record. Figure 1 and the supplementary files were not available for reading, so the participant flow could not be checked against the diagram. The star test assumes a Wald test on the log scale, which is the usual Stata output for Poisson models with robust standard errors; the paper does not print the standard errors, so the test is a reconstruction from the printed intervals. The path-analysis totals were checked only for arithmetic from the printed values, not by refitting the model.
