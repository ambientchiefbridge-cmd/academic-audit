# Audit Report: Associations between teacher-parent relationships and preschool children's social behavior problems-the chain mediating roles of work-family conflict and parenting self-efficacy

- Work ID: `educ-pmc11275560`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1349652`
- PMCID: `PMC11275560`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, source id `pmc_pmc11275560` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11275560&retmode=xml` with SHA-256 `6de9014805db07d03f077a0ea6392212d790540e96a983eeee406404c6a597c1`. The study is a single cross-sectional questionnaire of parents of preschool children in Chinese kindergartens. The text reports 1,784 questionnaires collected, 61 discarded, and 1,723 valid responses, of which 1,404 are mothers and 319 are fathers. The analysis is a chained mediation model estimated in Mplus with a bias-corrected percentile bootstrap of 5,000 resamples. The JATS record gives a received date of 2023-12-05, an acceptance date of 2024-07-02, and a publication date of 2024-07-12. The paper has six tables and two figures. Figure 2 is the path diagram; its figure image was not used for any value in this report. The precheck run found no retraction notices, no NCT identifiers, no supplements, and no data deposit URLs.

The mechanism diagram for this audit is `diagrams/mechanism.svg`, shown below. It summarizes the three tests that were sealed and the one matched-claim mismatch.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four claims were audited. Each quote below was extracted with `desk.py quote` from the JATS record.

1. Sample composition (Methods). The paper states: "1,404 were females (mothers, accounting for 81.5% of the sample) and 319 were males (fathers, making up 18.5%)." Table 1 prints the same split as "Father ( N = 319;18.5%) Mother ( N = 1,404;81.5%) Total ( N = 1723;100%)."
2. Regression coefficients (Table 5). The printed total-effect row reads "(total effect) -0.244 *** 0.021 -11.687 0.073 *** 136.589." The X to work-family conflict row reads "-0.417 *** 0.033 -12.737 0.086 *** 162.137", and the X to self-efficacy row reads "1.378 *** 0.077 17.997 0.191 *** 203.047." The Figure 2 note states that "The β value represents the unstandardized raw regression coefficient."
3. Total effect in the Results text. The text states the total effect is "an effect size of -0.043 ( p < 0.001) and a bias-corrected confidence interval ranging from -0.057 to -0.030."
4. Total effect in Table 6. The printed row reads "Total effect -0.078 [-0.125,-0.040]", and the direct effect row reads "-0.035 [-0.055,-0.020] 44.87%."

The paper's claim that the total effect is significantly negative (Hypothesis 1) and the claims about the three indirect paths are consistent in sign and in CI exclusion of zero across the text and Table 6. The mismatch concerns only the size of the total effect, which is the subject of check four below.

## Deterministic Forensic Verification

Sealed checks: five. Four are substantive and reproduce; one is a matched-claim mismatch that is provisional.

- `chk-table1-father-mother-denominator` (supplement_conservation, denominator_conservation). Father N = 319 and mother N = 1,404 sum to the printed total of 1,723. The printed percentages reproduce: 319/1723 = 18.5% and 1404/1723 = 81.5%. Verdict: REPRODUCED_CLEAN.
- `chk-table5-total-effect-regression` (regression_consistency). Printed unstandardized b = -0.244 with SE 0.021 gives an implied |t| between 11.33 and 11.93 across rounding bounds. The printed t of -11.687 lies inside that range. The printed F of 136.589 agrees with t squared (136.586). The printed R-squared of 0.073 agrees with r = -0.271 from Table 4. Verdict: REPRODUCED_CLEAN.
- `chk-table5-xm1-regression` (regression_consistency). Printed b = -0.417 with SE 0.033 gives an implied |t| between 12.43 and 12.85 across rounding bounds. The printed t of -12.737 lies inside that range. The printed R-squared of 0.086 agrees with r = -0.293 from the text. Verdict: REPRODUCED_CLEAN.
- `chk-table5-xm2-regression` (regression_consistency). Printed b = 1.378 with SE 0.077 gives an implied |t| between 17.77 and 18.02 across rounding bounds. The printed t of 17.997 lies inside that range. Verdict: REPRODUCED_CLEAN.
- `chk-text-total-effect-vs-table6-total` (claim_consistency, matched). The Results text gives the total effect as -0.043 with a CI of -0.057 to -0.030. Table 6 gives the same total effect as -0.078 with a CI of -0.125 to -0.040. The two values differ by 0.035, against a matched-claim tolerance of 0.001 implied by the 3-decimal printing. Verdict: CLAIM_CONSISTENCY_MISMATCH.

Derived values from Table 6. Each printed effect was divided by the printed total (-0.078). The derived shares are direct 44.87% (bounds 43.95% to 45.81%), path 1 39.74% (38.85% to 40.65%), path 2 14.10% (13.38% to 14.84%), and path 3 1.28% (0.64% to 1.94%). All four printed shares fall inside their bounds. The printed shares sum to 100.00%. The printed percentage column matches these derived shares; the shares were computed by the auditor from the printed effect sizes.

Derived values from Table 5. The unstandardized path products give a mediation decomposition. The total effect implied by c' plus a1*b1 plus a2*b2 plus a1*d21*b2 is -0.2429, with a range of -0.2445 to -0.2414 across the rounding corners of the six printed coefficients. The printed total of -0.244 lies inside that range. This decomposition used an assumed mapping of the Table 5 rows onto the paths, described in the limitations section, and it is not sealed as a check.

Sibling Table 1 partitions. Because the father-mother split was sealed, every other partition of Table 1 was also run by script. Child gender (boy 159 plus girl 160 = 319; 713 plus 691 = 1,404; 872 plus 851 = 1,723) reproduces. Only child (184 plus 135; 847 plus 557; 1,031 plus 692) reproduces. Single-parent family (14 plus 305; 21 plus 1,383; 35 plus 1,688) reproduces. Educational level (father 319; mother 1,404; total 1,723) reproduces, and so do the printed percentages. Occupation (father 319; mother 1,404; total 1,723) reproduces, and so do the printed percentages. Child age (father 95 plus 98 plus 111 plus 15 = 319; total 527 plus 578 plus 473 plus 145 = 1,723) reproduces for the father and total columns. The child-age mother column fails: 432 plus 480 plus 263 plus 130 = 1,305, not 1,404, a gap of 99. This failure is listed here, and it is the reason the conservation result above is not presented as a full pass of every Table 1 split.

Rows run and sealed. Table 1: 24 partition rows across six partitions, each summed across its three columns and checked against the printed totals, with the father-mother split sealed as one check and the other partitions run by script and not sealed. Table 4: the correlation rows were used only as the r values for the R-squared comparisons. Table 5: seven printed rows; three were sealed (X to work-family conflict, X to self-efficacy, and the total effect), and four (work-family conflict to self-efficacy, work-family conflict to outcome, self-efficacy to outcome, and the direct effect) were not sealed. The path decomposition was run as arithmetic on the same rows. Table 6: four printed effect rows and one total; the sum and percentage arithmetic was run, and the total was sealed as a matched claim against the Results text. Sealed checks: five in total, four substantive and clean, and one mismatch. Rows that miss a kernel-style test: two, the Table 1 child-age mother column and the Results-text total effect against Table 6.

## Counterfactual Mechanism & Sensitivity Analysis

The text total effect of -0.043 equals the sum of the printed indirect effects in Table 6: path 1 -0.031, path 2 -0.011, and path 3 -0.001, which sum to -0.043. Adding the printed direct effect of -0.035 gives -0.078, the printed total in Table 6. The text value therefore reproduces only if the direct effect is excluded from the total. Under the printed Table 6 layout, the direct effect is a separate row whose CI of [-0.055, -0.020] excludes zero. The text also gives a CI for its total of -0.057 to -0.030. Its midpoint is -0.0435, which is consistent with -0.043, but it does not match the Table 6 total CI of -0.125 to -0.040, whose midpoint is -0.0825.

If the Table 6 total were the value used in the text, the text's effect size and CI would both need to be replaced. Neither replacement changes the sign or the exclusion of zero for the total effect, because both the text and Table 6 intervals exclude zero. The magnitude changes by a factor of about 1.8 (0.078 divided by 0.043).

The path-level values in the text (path 1 -0.031 with CI -0.047 to -0.019; path 2 -0.011 with CI -0.021 to -0.001; path 3 -0.001 with CI -0.002 to 0.000) match Table 6 exactly. Their CI midpoints equal the printed point estimates within 0.001. The direct-effect CI midpoint is -0.0375 against a point estimate of -0.035, which lies inside the CI.

Path 3 sits near a boundary. Its printed upper CI bound is -0.000 in Table 6, and the text describes that interval as "including 0." This matches the printed value and is not counted as a discrepancy.

## Falsification Checks & Alternative Explanations

For the matched-claim mismatch, the alternatives considered were as follows. First, the text's -0.043 could be the indirect-only sum from Table 6, labelled as a total effect in error. This reading reproduces the number but contradicts the text's own label and the Table 6 total row, which includes the direct effect. It is recorded as the most likely explanation for the number, and it is not treated as a benign alternative that clears the check, because it changes the estimand rather than the denominator, degrees of freedom, correction, or averaging scheme. Second, a standardized scale could explain the difference. Table 4 gives r = -0.271 between X and Y, which would be the standardized total, and it matches neither -0.043 nor -0.078. The Figure 2 note confirms that the Table 5 coefficients are unstandardized. Table 6 does not declare its scale in the printed layout. Third, rounding cannot close the gap. The printed values have three decimals, so the tolerance is 0.001, and the gap is 0.035.

The finding is provisional. It is reported as a claim-level mismatch between two printed values of the same labelled quantity. It does not, by itself, establish which value the authors intended.

Discrepancies noted but not counted (report only). The first is the Table 1 child-age mother column described above. Its sum is 1,305 against a printed total of 1,404. A single digit transposition of the count 263 to 362 closes the column exactly (432 plus 480 plus 362 plus 130 = 1,404). The row total gives the same count (473 minus 111 = 362). The printed 28.5% does not match either count, but 362 of 1,404 is 25.8%, which is 28.5 with its digits exchanged, and 25.8 brings the printed column percentages to 100.1. Both the count and its percentage therefore appear to have transposed digits. The second is the Table 5 F statistic for the X to work-family conflict row. The printed F of 162.137 is 0.094 below t squared from the printed t of -12.737 (162.231). This is below 0.2 point and is not counted. The third is the layout of Table 5, whose printed column headers read "Standardized β, R², F, β, SE, t" but whose cell values do not align with those headers. The readings used here (unstandardized b, SE, t, R-squared, F) are inferred from the Figure 2 note and from the internal arithmetic, for example t equal to b divided by SE and F equal to t squared for single-predictor rows. The fourth is the text's characterization of the chain effect as a "serial complete mediation effect," while the printed direct-effect CI in Table 6 excludes zero. This is an interpretive statement and is not a numerical discrepancy.

## Limitations & Scope of Verdict

This verdict rests only on the printed values in the JATS record. No raw data, no analysis code, and no supplement were available, so no check re-estimates a model. The regression checks test internal algebra among printed b, SE, t, R-squared, and F, and they test the printed values against their rounding bounds. The mediation decomposition relies on an inferred column reading of Table 5, so if that reading is wrong, the Table 5 checks would not apply as described. The bootstrap intervals cannot be recomputed from printed values.

The overall verdict is FINDING_CONFIRMED on the basis of one matched-claim mismatch, and that finding is provisional. The mismatch concerns the printed size and interval of the total effect and does not concern its sign or its exclusion of zero. Under the paper's own labels, the text and Table 6 cannot both be the total effect. Whether the text value was intended as the indirect-only sum or as a total from a different model is not determinable from the paper.

The audit makes no statement about the authors' intent, competence, or conduct. It reports only printed numbers, verbatim quotes, and deterministic outputs.
