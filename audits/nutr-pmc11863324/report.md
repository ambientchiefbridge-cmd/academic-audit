# Audit Report: Efficacy of a 24-month behavioral intervention focused on sugary beverage reduction for Latino mother-infant dyads: evidence from a randomized controlled trial.

- Work ID: `nutr-pmc11863324`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajcnut.2024.11.009`
- PMCID: `PMC11863324`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors

The target is a randomized trial of a 24-month home-visiting intervention to reduce sugary-beverage intake among Latino mothers and their infants, with three arms: control, intervention, and intervention with home water delivery. The canonical source is the PMC JATS full text (SHA-256 `c8b6fd5e0cf753a09593e8a6c82ef4b9bf22b7b22bdbee23fc553030bbe13fb3`). The cached ClinicalTrials.gov record NCT03141346 (SHA-256 `9f6ccb02f3735d68a5f81156d2c89edfd3085a5a3d8ffc509b93f5d889b715e5`) was read by hand. It was first submitted on 2017-05-01, before the 2017-09-21 start, and was last updated on 2026-03-13.

The paper reports 210 dyads recruited, with 70 in the intervention arm, 69 in control and 71 in water delivery. The registry lists 211 actual enrollment. The registry primary outcomes are anthropometric and body-composition measures, while the Methods name free, added and total sugars as the primary outcomes. The registry comparison is recorded below as an unsealed lead, because no archived pre-completion record is cached and the recruited and enrolled populations are not shown to match.

## Audited Claims & Verbatim Quotes

The paper claims that the water-delivery arm reduced mothers' free sugars from beverages more than control, that the difference was significant after correction for multiple comparisons, and that the infant total-sugar slope differed by arm. The tables that carry these claims are Table 1 (baseline means and SDs), Table 4 (mother main effects over 24 months), Table 5 (infant effects over 24 months), Table 6 (mother effects over the first 12 months) and Table 7 (infant effects over the first 12 months). Table 2 and Table 3 print means and SDs by time without group sizes.

The Methods sentence used as the model anchor reads: "Linear mixed-effects models were used to examine group-by-time interactions and the conditional main effect of group for all outcomes." The Table 1 overall header reads "Overall, n = 210", with arm sizes 69, 70 and 71.

## Deterministic Forensic Verification

Thirty-eight coefficient rows and four Table 1 rows were in scope. Thirty-six rows were sealed and all thirty-six reproduce. Four Table 1 rows ran as subgroup weighted-mean and pooled-SD conservation checks. Thirty-two of the thirty-eight coefficient rows ran as CI and SE consistency checks under a normal reference. Six coefficient rows did not reproduce under that reference and were not sealed; see the list below.

Table 1 results, all on raw unadjusted baseline means: mother age overall mean 29.40 (printed 29.4) and pooled SD 6.23 (printed 6.2); prepregnancy BMI mean 28.17 (printed 28.2) and pooled SD 5.60 (printed 5.6); SES mean 23.32 (printed 23) and pooled SD 11.43 (printed 12); infant weight mean 4.684 (printed 4.68) and pooled SD 0.564 (printed 0.56). The SES pooled SD is a sibling-row check under the same arm sizes. Under the printed arm means and SDs rounded to integers, the feasible pooled SD runs from 10.9 to 11.98, so the printed 12 falls inside the feasible range and reproduces within rounding.

Coefficient results: for every one of the thirty-eight rows, the CI midpoint equals the printed coefficient within three-decimal rounding. The half-width divided by the SE lies between 1.963 and 2.000 in all but one row, a Table 5 slope printed with an SE of 0.006, where three-decimal rounding gives 1.917. This is consistent with a t multiplier between about 1.96 and 2.00 that the paper does not state. The thirty-two sealed rows pass the kernel's CI and SE test at the 0.03 absolute tolerance. The six rows not sealed are the Table 4 total-sugar rows for the intervention arm and the water-delivery arm, the Table 5 added-sugar rows for the intervention arm and the water-delivery arm, and the Table 6 and Table 7 group-contrast rows for total and added sugars respectively. For each of these six rows the implied multiplier is 1.972 to 1.974. With a normal multiplier of 1.96 each CI endpoint moves by 0.03 to 0.04, because the standard errors are between 2.1 and 2.8 in these rows, and the shift exceeds the kernel's 0.03 absolute tolerance. The correct multiplier depends on model degrees of freedom the paper does not state.

Printed values were used for all inputs. Derived values are the means, pooled SDs and CI widths recomputed here. No value was read from a figure image. P values were not tested as checks, because the model degrees of freedom are not stated. Under a normal reference, the printed P values agree with the computed values to within 0.002 in most rows. Two Table 5 slope rows differ more. Time by intervention has a printed P of 0.051 against 0.046 computed, and time by Intervention + Water Delivery has 0.345 printed against 0.405 computed. Rounding of the printed B and SE allows P values from 0.023 to 0.077 for the first row and from 0.32 to 0.49 for the second, so both printed values lie inside their rounding ranges.

Rows examined and not sealed, with reasons: the Results text gives an adjusted P value of 0.248 for mothers' free sugars in the water-delivery arm, while Table 4 gives 0.249. A Benjamini-Hochberg recomputation of the Table 4 family from the printed raw P values gives 0.248, and the printed raw P of 0.062 allows either value, so the difference is inside rounding. Table 1 infant body mass at 1 month for the intervention arm reads 4.73 (0.66), while Table 3 reads 4.72 (0.66) for the same visit. Table 3 prints no group n, so the populations cannot be matched. Table 1 labels the mother age row as days, while the Methods give no unit for it. The printed values cannot settle the unit, so this is recorded as an unanswered labelling question and not as a numeric defect. The Table 1 counts 69, 70 and 71 sum to the printed overall 210.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed check fails, so no counterfactual value is asserted. The six unsealed rows are unresolved because the model degrees of freedom are not printed. Using the multiplier implied by each row's printed CI, which is 1.972 to 1.974, the CI endpoints reproduce to within the three-decimal rounding of the printed values. That multiplier is a back-solved value and is not a stated df, so it was not used as a sealed check. The adjusted-P rounding question is a rounding question on a derived quantity. Its feasible range is 0.2460 to 0.2500 for a raw P near 0.062, so neither printed value can be ruled out.

The Table 1 pooled-SD result for SES depends on rounding the printed integer SDs and means. Under half-unit rounding of every printed input the feasible pooled SD is 10.9 to 12.0, which contains the printed 12. A finer-precision report would be needed to test that value more tightly.

Sensitivity to the arm sizes was not needed, because the printed arm sizes sum exactly to the printed overall n of 210.

## Falsification Checks & Alternative Explanations

Alternative one for the six unsealed coefficient rows is a t reference with unstated df. Under that reading the printed CI widths reproduce and no defect remains. The paper's own text does not state the df, so this reading is not tested, and the rows are recorded as unresolved rather than as findings.

Alternative two for the adjusted-P difference is an unrounded raw P value. A raw P between 0.0615 and 0.0625 gives a Benjamini-Hochberg value between 0.246 and 0.250, which contains both printed values. The kernel's matched-value comparison treats 0.248 and 0.249 as equal within tolerance. The difference is therefore recorded as a rounding-level observation.

Alternative three for the Table 1 infant body-mass difference is that Table 3 uses a different analytic sample. Table 3 prints no n, so the two values could come from different samples. This is recorded as unresolved.

Alternative four for the registry comparison is that the record was updated after the study began. The record was last updated in 2026, and no archived pre-completion record is cached, so a registry endpoint divergence cannot be established. No registry_diff check was run.

## Limitations & Scope of Verdict

The verdict covers the Table 1 baseline conservation for four variables and thirty-two coefficient rows in Tables 4 to 7, under a normal reference and printed values only. It does not cover P values, which need the model degrees of freedom. Tables 2 and 3 were read but not sealed, because they print no group n. The abstract was read by hand: its mother free-sugar result matches Table 6 after rounding, and its prepregnancy BMI of 28.1 ± 5.6 differs from the 28.2 (5.6) in Table 1 by 0.1, which does not exceed the kernel's tolerance for two values printed to one decimal. The supplement, cited for macronutrient outcomes, was not retrieved. The figures were not examined. The paper's inferential conclusions were not tested, and this verdict makes no statement about whether the intervention is effective.
