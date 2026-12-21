# Audit Report: Monopolizing force? Police legitimacy and public attitudes toward the acceptability of violence.

- Work ID: `lawr-tyler-2013-486401`
- Track: `law-reviews`
- DOI: `10.1037/a0033852`
- PMCID: ``
- Journal: Psychology, Public Policy, and Law

## Target Work & Canonical Source Anchors

- `pdf_lawr-tyler-2013-486401` (`oa_pdf`): `https://researchonline.lse.ac.uk/id/eprint/50262/1/Jackson_Monopolizing_force_2013.pdf` (SHA-256: `92f01d0c85b2e57734a730593986f48d2efbd55427df0b12a3b47c008ec18128`)

The anchor is the accepted-manuscript PDF from LSE Research Online. The precheck counted 32 pages and about 17,670 words in the text layer. The article reports survey regressions from a sample of young men from ethnic minority communities in London. Three outcome scales are analysed, covering attitudes toward violence for self-protection, for resolving disputes, and for political goals. The stated analytic sample is 1,017 before listwise deletion, and the regression samples are 836, 842 and 868 depending on the outcome. The catalog track label is `law-reviews`, but the journal is a psychology journal; the bundle keeps the scaffolded track and this mismatch is noted here for the orchestrator.

## Audited Claims & Verbatim Quotes

The audited object is the set of unstandardized coefficients printed in Table 2, the protect-oneself outcome, Models I to III. The methods statement that defines the layout is quoted from page 12: "Tables 2-4 report the results of the fitted linear models, with protect, dispute, and political violence (respectively) as outcome variables." The sample-size statement from the same page is also used as the N for each check. Each coefficient row used in a check is quoted from its table page in `proof.json` with its `source_locator`, and every number used in a check appears inside that quote.

## Deterministic Forensic Verification

Four `regression_consistency` rows were run, and four were sealed. Each uses a printed point estimate, a printed standard error and a printed 95 percent interval, so each is substantive rather than containment-only. The rows are: trust in police procedural justice in Model II (-0.10, se 0.02, [-0.14, -0.06]); perceived police legitimacy in Model III (-0.10, se 0.03, [-0.15, -0.05]); being stopped without procedural justice in Model I (0.52, se 0.14, [0.24, 0.79]); and unemployed but not registered in Model I (-1.08, se 0.44, [-1.95, -0.21]). All four returned REPRODUCED_CLEAN.

Values printed in the table were used directly. Values derived by the audit are the interval midpoints, half-widths, implied standard errors, and t-statistics; these are stated as derived in each check's `counterfactual_summary`. No value was read off a figure image. The PDF was read through its text layer; the page images were not inspected.

Rows not sealed. Table 2 Model IV columns were not sealed because the text layer interleaves the Model IV coefficients, standard errors and intervals across lines, so the column assignment for several rows could not be confirmed. Tables 3 and 4 were not sealed for the same reason, and in Table 3 several standard errors are printed with a leading minus sign, for example (-0.08) and (-0.13). That pattern may be a text-layer artifact; it was not counted and needs a check against the page image. Table 1 (zero-order correlations) carries stars only and no exact p-values, so no nhst check was run on it.

Rows near a threshold. The perceived-legitimacy row in Model III carries three stars (p < 0.001). The point estimate and standard error are printed only to two decimals, so |t| over the rounding bounds runs from 2.71 to 4.20; the three-star mark is therefore not fixed by the rounding alone. The unemployed-but-not-registered row in Model I has an implied standard error that overlaps the printed rounding range only over [0.441, 0.445). The Model I stopped-by-police row is inside its rounding bounds with room to spare.

Discrepancies seen but not counted. The Table 2 Age row prints a standard error as "(0.01_" in the text layer, which is a typesetting artifact, not a value. The sample-size drop from 1,017 to 836, 842 and 868 is stated in the text and was not reconciled to the missing-value counts, because the missingness categories overlap and do not form a partition.

Substantive checks: four rows run, four sealed. REPRODUCED_CLEAN requires at least two; the four stand as separate coefficients, not as restatements of one printed statistic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows only the printed values that the checks use: the Model II procedural-justice coefficient, the Model III legitimacy coefficient, and the Table 1 correlation between trust in procedural fairness and perceived legitimacy (r = .68). It does not represent a causal path, and the paper itself says that regression on observational survey data does not permit causal inference.

Rounding bounds were computed for each check. The printed coefficients and standard errors are rounded to two decimals, so each lies within half a unit of 0.01 for coefficients and 0.005 for interval bounds. For the Model II procedural-justice row, the half-width lies in [0.035, 0.045], which implies a standard error in [0.018, 0.023] under a critical value of 1.96; this overlaps the printed rounding range [0.015, 0.025). For the Model III legitimacy row the implied standard error lies in [0.023, 0.028], overlapping the printed [0.025, 0.035). For the Model I stopped-by-police row the implied standard error lies in [0.138, 0.143], inside the printed [0.135, 0.145). For the Model I unemployed-but-not-registered row the implied standard error lies in [0.441, 0.446], overlapping the printed [0.435, 0.445) only over [0.441, 0.445).

Sensitivity thresholds. Under the kernel's tolerance, a row is flagged only when a derived and a printed value differ by more than twice the half-unit of the printed precision. For a two-decimal coefficient that is more than 0.01. No row differed by that much in any check sealed here.

What value would have reproduced a different figure? None was needed for the four sealed rows. The coefficients reproduce as printed.

## Falsification Checks & Alternative Explanations

The paper does not print residual degrees of freedom for the models. The audit therefore used a normal critical value of 1.96. With N between 836 and 868 and a few dozen parameters, the residual degrees of freedom are large, and a t critical value would differ from 1.96 by well under one percent, so the conclusion does not depend on this choice.

The paper also reports listwise-deleted samples. The regression N of 836 was used for every sealed row, as stated on page 12. A different N would change the derived standard errors only slightly, and the printed intervals are internally consistent with 836.

An alternative explanation for a mismatch would be a different standard-error convention, such as a robust or clustered estimator. The paper's methods statement does not rule this out, so the check was recorded as consistent under the conventional model-based interval. Any difference would appear as a larger gap between the derived and printed intervals, and none exceeded the rounding bounds.

The printed stars are not exact p-values. Stars were compared only against the derived t-statistics, and the three-star mark on the Model III legitimacy row was recorded as near a threshold rather than as confirmed.

## Limitations & Scope of Verdict

The verdict covers four coefficients from Table 2, Models I to III, read from the PDF text layer. It does not cover Table 2 Model IV, Tables 3 and 4, the Table 1 correlations beyond their printed stars, or any figure. Page images were not inspected. The verdict is a reproducibility statement about internal arithmetic in the printed tables. It is not a judgment on the paper's conclusions, its measurement choices, or its causal interpretation, all of which are outside a deterministic recomputation.

The text extracted from the PDF does not describe a public deposit of the raw survey data; it directs readers to the first author for further variable information. Without the data, the audit cannot test the regressions themselves, only whether the printed coefficients, standard errors and intervals agree with one another.
