# Audit Report: The role of social norms on adolescent family planning in rural Kilifi county, Kenya

- Work ID: `psyc-pmc9894424`
- Track: see `proof.json`
- PMCID: `PMC9894424`

## Target Work & Canonical Source Anchors

The target is a cross-sectional study of 763 respondents aged 15 to 24 in two villages in rural Kilifi county, Kenya. Enumerators used a sociocentric design: each resident nominated one to five referents with whom they spent free time, and enumerators matched egos to alters by photograph. The outcome is current individual modern contraceptive (MC) use. The focal variables are perceived descriptive and injunctive norms (each a two-item average on a five-point scale) and network MC use (the average MC use of nominated referents). The regressions are logistic. The main analysis sample is 727 (Table 4 header). Table 5 stratifies that sample by sex and marital status.

The canonical source is the PMC JATS XML for PMC9894424, anchored in `source_snapshot.json`. The XML prints five tables: Table 1 (descriptive statistics by village, with counts, percentages and p-values), Table 2 (contraceptive method use by marital status), Table 3 (referent categories by sex of participant), Table 4 (bivariate and multivariable odds ratios, N = 727) and Table 5 (stratified odds ratios). The XML also contains the editorial and review exchange, which the audit read only to identify stated denominators and exclusions. The S1 File supplements were not examined. No value was read off a figure, because the paper prints no figures in the XML.

## Audited Claims & Verbatim Quotes

The Methods state: "As a result, 32 individuals were dropped from the regression analyses, as they did not nominate any referents." The Methods also state: "We computed odds ratios and centered continuous variables at their grand mean in regression models with interaction variables." The referent definition reads: "The referents comprised one to five people whom the individual nominated in response to the question." Table 1 footnotes give "Pearson's Chi-squared test; Welch Two Sample t-test" for the p-values.

The Results make these claims that the audit tested or set aside. First, network MC use is associated with individual MC use in the bivariate model (OR 2.57, p < 0.001) and in the female-stratified model (OR 2.90, CI 1.31 to 6.42), but not after adjustment for perceived norms (Table 4 model 2, OR 1.67, CI 0.98 to 2.87). Second, among non-MC users, "the vast majority were not using traditional contraceptive methods either (86% of non-MC users)." Third, "Hormonal methods of MC, comprising oral contraceptive pills, emergency contraceptive pills, and injectables were used by 15.1% of the total sample."

## Deterministic Forensic Verification

Rows run: Table 1 (counts, percentages and the education and marital-status p-values), Table 2 (row and column totals and the pill and implant p-values), Table 3 (category totals and percentages), Table 4 (the network-MC odds ratio in models 1 and 2) and Table 5 (the network-MC odds ratios in the female and unmarried-female columns). Rows sealed: five checks, all listed in the bundle. Four sealed checks reproduce (checks 2 to 5). One sealed check is a finding (check 1).

Check 1, referent nominations (supplement_conservation, denominator mode): Table 1 counts for 0, 1, 2, 3, 4 and 5 referents (32, 104, 216, 207, 139, 65) sum to 763 and imply 2038 nominations. Table 3 prints 1222 nominations for female participants and 821 for male participants, a total of 2043 (derived). The gap is 5 nominations. The verdict is SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY, recorded as a tier 2 table-arithmetic discrepancy that does not affect the headline models.

Check 2, Table 4 model (2) network MC use: the odds ratio 1.67 is consistent with its CI 0.98 to 2.87. The geometric midpoint is 1.677 (derived), and the feasible midpoint range over the rounding box is 1.671 to 1.683 (derived). The check reproduces but sits near the edge of the box. The Wald p is 0.061 (derived), consistent with the unstarred print.

Check 3, Table 4 model (1) network MC use: OR 2.57, CI 1.60 to 4.12. The midpoint is 2.567 (derived). The Wald z is 3.91, p = 0.00009 (derived), consistent with the triple asterisk.

Check 4, Table 5 female network MC use: OR 2.90, CI 1.31 to 6.42. The midpoint is 2.900 (derived). The Wald z is 2.63, p = 0.009 (derived), consistent with the double asterisk.

Check 5, Table 5 unmarried-female network MC use: OR 5.26, CI 1.34 to 20.69. The midpoint is 5.265 (derived). The Wald z is 2.38, p = 0.017 (derived), consistent with the single asterisk.

Contingency tests on Table 1 reproduce as well. The education p printed as 0.3 corresponds to an uncorrected chi-square p of 0.276 (derived). The marital-status p printed as 0.10 corresponds to 0.104 (derived). These two rows were recomputed but not sealed as separate checks.

Other discrepancies and their status. (a) Table 2, traditional contraception among non-MC users. The two printed counts (190 and 31) sum to 221, while Table 2 prints 541 non-MC users (derived gap of 320). The printed 86 percent is 190 of 221 (derived), and 190 of 763 would give 24.9 percent (derived). The printed percentages reproduce only if the row was answered by 221 respondents. The paper does not describe that subset, so the denominator is unresolved and no check was sealed on this row, and the text's phrase "86% of non-MC users" implies the 541 reading. The XML also contains an author response stating the row was removed, yet the table still prints it. (b) Table 4 and Table 5 use N = 727, which equals the sum of the Table 5 strata (421 and 306, derived). Subtracting the 32 non-nominators from 763 gives 731 (derived). The four-person difference is attributed to no stated exclusion, and no check was sealed on it. (c) The Results say hormonal methods (pill, emergency contraception and injectables) were used by 15.1 percent of the sample. The union of those methods is not printed. The Table 2 rows give 66 people (8.7 percent, derived) for the three methods, or 117 (15.3 percent, derived) with implants added. Neither equals 15.1 percent. (d) Table 2 pill p is printed as 0.15. The uncorrected Pearson chi-square gives 0.068, the Yates-corrected value 0.146 and the Fisher exact value 0.133 (derived). Only the Yates variant reproduces the printed value at two decimals. No significance decision changes, because all three values exceed 0.05. The row is recorded with the variant stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two nomination totals and the four odds-ratio checks that make up the sealed evidence. The counterfactual for the nomination discrepancy is simple. If Table 3 totalled 2038 nominations, the female and male totals would have to fall by 5 in combination. The printed tables do not indicate which category would change, so no single cell is named. For the nomination check, the Table 3 category percentages reproduce on the printed totals (for example 432 of 1222 is 35.35 percent, derived, and 213 of 821 is 25.94 percent, derived).

The odds-ratio counterfactuals are the midpoints computed above. Each midpoint reproduces the printed point estimate at the printed precision. None of the four sealed odds-ratio checks is sensitive to a change of denominator, because the check uses only the printed point and bounds.

Sensitivity of the headline. The headline association between network MC use and individual use rests on Table 4 model (1) and on the female stratum in Table 5. Both reproduce. The attenuation after adjustment for perceived norms (Table 4 model 2, OR 1.67, p = 0.061 derived) is consistent with the printed values. The audit did not recompute any model from individual data, so the sensitivity of the headline to the exclusions in discrepancy (b) cannot be assessed.

## Falsification Checks & Alternative Explanations

The nomination discrepancy was rerun under the denominators the paper states. None of the Table 1 denominators (763 participants, 438 females, 325 males, 32 non-nominators) removes the gap, because the gap lies between two sums of nominations and not between a count and its denominator. Treating the Table 3 total itself as the denominator reproduces only because it is the quantity being tested, so that rerun is circular and cannot rescue the check. The supplement footnotes were checked: Table 3 has no footnote about totals, and the Table 1 footnote defines only the summary statistics. The missing-data rule was checked against the Methods, which state the 32 exclusions for non-nomination and do not mention any other exclusion from the nomination counts.

For the four odds-ratio checks, the benign alternatives are the rounding box and the Wald reconstruction. Both are satisfied. The contingency p-values that differ from the printed values (the pill row) were rerun under the three variants (uncorrected, Yates and Fisher). The printed value matches only the Yates variant, and the decision does not change, so the row is recorded with that variant stated.

Three benign alternatives remain open for the discrepancies in the deterministic section. First, the traditional-contraception row may have been asked only of a subset of non-users, which would reconcile 221 with the 86 percent, but the paper does not say so. Second, the four-person difference in the N = 727 analysis may reflect missing covariates, which the paper does not report. Third, the hormonal-method percentage may use a definition of hormonal method that is not stated, for example counting users of more than one method once. None of these can be tested from the printed tables.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the printed odds-ratio bounds in the JATS XML. Individual-level data, the S1 File supplements (including Supplementary Tables S2 and S3 on sensitivity analyses) and the regression models themselves were not available, so no model was re-estimated. Only one nomination total could be tested against another printed total. The finding is limited to a five-nomination gap, classified as a tier 2 table-arithmetic discrepancy that does not affect the headline models. It is provisional under the audit's own rule. The audit makes no claim about the authors' intent. The other discrepancies listed under the deterministic verification section are recorded with their assumptions, and the audit does not treat them as established.
