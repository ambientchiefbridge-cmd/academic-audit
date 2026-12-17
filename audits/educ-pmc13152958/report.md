# Student engagement profiles in a mobile app: Links to self-regulated learning and performance

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13152958/) in Educational technology research and development : ETR & D (2026, [DOI 10.1007/s11423-026-10586-2](https://doi.org/10.1007/s11423-026-10586-2)) with the authors’ [public deposit](https://osf.io/qe7p5/). The files used here are `final_analysis_v1.8.qmd`, `surveyRAW.csv`, `examRAW.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Which students contributed to the analysis of exam grades and self-regulation? The paper describes listwise deletion. The archived analysis also names individual records to remove after dropping incomplete rows. I traced this decision through the survey, exam file and model script.

## Audited Claims & Verbatim Quotes

The selected passages include “After removing cases with missing data using listwise deletion, the final analysis consisted of 266 observations.” and “Of these, 303 (males, n = 95;”. The methods anchor reads “After removing cases with missing data using listwise deletion, the final analysis consisted of 266 observations.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Model sample. Printed 266. Linked cases before the ID filter gives 279. Applying the archived filter gives 266.
- Survey participants. The paper gives 303. The calculation gives 303.
- Grades linked to survey. The paper gives 279. The calculation gives 279.
- Mastery goal responses. The paper gives 251. The calculation gives 251.
- Learning strategies responses. The paper gives 223. The calculation gives 223.
- AMG reliability. The paper gives .82. The calculation gives 0.8160295.
- APG reliability. The paper gives .84. The calculation gives 0.8410118.
- CMG reliability. The paper gives .86. The calculation gives 0.8582141.
- CPG reliability. The paper gives .90. The calculation gives 0.9012385.
- Self-efficacy reliability. The paper gives 0.89. The calculation gives 0.8929138.
- Time management reliability. The paper gives .76. The calculation gives 0.7634229.
- General strategies reliability. The paper gives .61. The calculation gives 0.6111025.
- Clarification reliability. The paper gives .50. The calculation gives 0.5040306.
- Short self-evaluation reliability. The paper gives .70. The calculation gives 0.6998152.

## Deterministic Forensic Verification

I translated the R notebook’s cleaning rules, reversed the three specified items, and calculated reliability from the ratio of item variances to total score variance in R and Python. The notebook estimates latent scores with full information methods. Table 3 gives 303 observations for each of the three score variables used in the regression. All 279 linked grade records have gender and enrollment status. Reading the final filter directly from the model block removes exactly thirteen.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For a sensitivity analysis I regressed grade on the three observed scale means among complete respondents. With 207 university students in the initial comparison, the coefficients for efficacy, time management and self-evaluation are 4.11, 3.09 and −3.00. Applying the same exclusions leaves 197 and changes these estimates to 3.38, 3.90 and −3.68. The direction persists for each variable. Mean grade among all linked records moves from 60.48 to 60.26.

## Falsification Checks & Alternative Explanations

I checked the original duplicate-removal block separately from the final regression filter. Several filters concern the same identifiers, but the latter acts on records still present after deduplication. Ten of the thirteen have complete raw predictor sets, so missing items alone do not explain that restriction. Six-item self-evaluation reliability gives 0.68839 against 0.68, consistent with truncation. Removing the indicated item gives 0.69982 against 0.70.

## Limitations & Scope of Verdict

This comparison cannot recover the exact engagement profiles or the latent score by profile interactions. The sensitivity fit uses complete item records and pooled slopes. The exclusion list is observable. Its rationale and whether all thirteen would have usable derived values in every software version are uncertain.

The sample description needs qualification. The sensitivity fit retains the signs of all three associations. It does not test the exact interaction estimates in the final model.
