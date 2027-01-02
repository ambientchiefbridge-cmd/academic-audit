# Audit Report: When does risk perception predict protection motivation for health threats? A person-by-situation analysis.

- Work ID: `nutr-pmc5832213`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0191994`
- PMCID: `PMC5832213`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The paper reports a cross-sectional within-subjects study in which 94 participants rated 32 health threats on deliberative, affective and experiential risk perception, physical and psychosocial severity, and protection motivation. Multilevel random-effects regressions (SAS 9.3, maximum likelihood) were fitted to 2968 analysed observations. The text states that these are listwise-deleted observations from a design it describes as 94 participants by 32 threats. All models control for gender, age, education, subjective socioeconomic status, household income and race/ethnicity.

Canonical source: `pmc_pmc5832213` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5832213&retmode=xml` (SHA-256: `8c019031279a150909bcc8d2b7a805452b25133fbb1ed884ec763e1e03359720`). The supplementary files named in the paper (the test-retest pilot in Supplementary Materials I and the data files) were not retrieved and are not examined here. Every value below is either printed in the source or derived from printed values, and the derivation is stated where it is used.

## Audited Claims & Verbatim Quotes

Five claim pairs were compared as matched values. Each pair has one side in the text and one side in a table.

1. Deliberative x experiential interaction. Text: "The interaction between deliberative and experiential risk perceptions was also significant ( B = -0.04, p < .001, d = 0.10)." Table 3, Experiential Risk Perceptions row, interaction column: "-0.04 -0.07, -0.01 .006 -0.10" (p printed as .006).
2. Test-retest reliability of deliberative risk perception. Text: "the mean test-retest reliabilities for deliberative, affective, and experiential risk perceptions over two weeks were r = .71, .66, and .63, respectively". Table 2 footnote row: "Test-retest * .74 .92 .85", with the footnote "Test-retest data are drawn from a separate pilot study reported in the supplementary materials I." The deliberative values are .71 (text) and .74 (table).
3. Test-retest reliability of affective risk perception: .66 (text) and .92 (table).
4. Test-retest reliability of experiential risk perception: .63 (text) and .85 (table).
5. Effect size of the deliberative x experiential interaction: d = 0.10 (text) and d = -0.10 (Table 3), both beside B = -0.04.

Two further sets of printed values were tested against arithmetic limits. Table 2 prints 78 correlations among 13 variables. The sample description reads "Participants were 94 individuals (51.1% female" and then gives four race and four education percentages.

Other printed statements checked: the Table 3 and Table 4 coefficients, intervals and p values; the Table 2 correlations and their p values; the Fisher-z comparisons in the two correlation paragraphs; the simple-slope values in the moderation paragraph; and the participant percentages in the sample description.

## Deterministic Forensic Verification

Eleven checks are sealed: five matched-value comparisons, one correlation-matrix check and five percentage checks.

Matched-value comparisons (claim_consistency, mode matched): 5 run, 5 mismatched, 5 sealed. The tolerance for two-decimal values is 0.01 and for three-decimal p values is 0.001, the sum of the two half-units.

Coefficient intervals in Tables 3 and 4: 16 coefficient rows were run. For each, the midpoint of the printed interval was compared with B, and the printed p was compared with the p implied by B and the interval over the rounding corners (printed values, derived standard error, two-sided normal reference). Fifteen of 16 printed p values fall inside the reachable range. The exception is the Table 4 experiential main effect (B = 0.09, interval 0.03 to 0.16, printed p = .001; reachable range 0.0019 to 0.0173). Fifteen of 16 midpoints equal B within rounding. The exception is the Table 4 cognitive reflection main effect (B = 0.07, interval -0.14 to 0.33, printed p = .562), whose midpoint is 0.095. The printed p for that row is consistent with the interval half-width (range 0.52 to 0.60). Neither exception can be sealed with the regression kernel, because it needs a printed standard error, t statistic or F statistic and none is printed. Both are recorded as untested.

Table 2 correlation matrix (correlation_matrix_forensics): a set of correlations computed on one set of observations cannot have a negative eigenvalue. The printed matrix has a smallest eigenvalue of -0.141. Letting every entry move by 0.005 for rounding leaves it at about -0.117. The smallest uniform change that makes the matrix possible is about 0.058 per entry. The check fails and is sealed.

Table 2 correlation p values: 78 printed pairs in the lower triangle were run against n = 2968, the analysed observation count, using the two-sided t test on r. 76 fall inside the rounding-aware range. Two do not: row 8 by psychosocial severity (r = .01, p = .827) and row 13 by reappraisal (r = .01, p = .838). Both p values lie above the largest value possible for r = .01 at n = 2968 (0.785) and fit only a smaller unstated N of about 477. Table 2 prints no N, so these two are recorded as unsealed.

Fisher-z comparisons in the correlation paragraphs: 11 printed z values were recomputed from the Table 2 correlations with the independent-sample formula and n = 2968. Nine reproduce. Two do not: the deliberative-versus-experiential comparison with cognitive reflection (printed z = 6.57; recomputed about 1.54) and the deliberative-versus-affective comparison with faith in intuition (printed z = 2.71; recomputed about 4.64). The same formula reproduces the other nine values, so the paper's method is identified. No kernel mode accepts Fisher-transformed correlations with derived standard errors, so these two are recorded as untested.

Demographic percentages in the sample description (grim, n = 94 as stated): 8 race and education values were run. Five cannot be produced by any whole count out of 94: White 86.3, Asian 4.2, college 45.3, some college 34.7 and high school 19.7. Each is sealed as its own check. The other three (7.4, 2.1 and 2.1) and the gender value of 51.1 (48 of 94) fit 94. All four race values fit a base of 95 (82, 7, 4 and 2 people), as do three of the education values (43, 33 and 2). High school 19.7 fits neither 94 nor 95, and no base up to 300 fits all four education values. The education values sum to 101.8 percent. Education is not stated as mutually exclusive, so the sum is not treated as a partition.

Arithmetic in the sample statement: the text says the 2968 analysed observations come from "the total 3040 observations possible in the design (94 participants by 32 threats)". 94 times 32 is 3008, and 3040 is 95 times 32. No kernel mode tests a product of printed counts, so this is recorded as untested.

Simple slopes for physical severity: the text gives 0.56 (less severe) and 0.44 (more severe), and the printed interaction is B = -0.03. The difference between simple slopes at plus and minus one SD equals 2 x B x SD. Using the Table 2 SD of physical severity, 3.24, the implied difference is 0.16 to 0.23, against 0.12 in the text. No kernel mode computes simple slopes, so this is recorded as untested.

Counts for this report: 5 matched comparisons run and sealed; 1 correlation matrix run and sealed; 8 race and education percentages run, 5 sealed; 16 coefficient rows, 78 correlation p values and 11 Fisher-z values run by hand. Each sealed check is recorded in proof.json with its printed bindings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the correlation matrix, each entry's sign was reversed in turn. Three single reversals make the matrix possible: need for affect avoidance with approach (printed -.48), avoidance with suppression (.52), and approach with suppression (.50). No other single reversal does. A sign misprint in one of these three trait correlations would therefore account for the failure, but the paper does not show which entry it would be. None of the three involves risk perception or protection motivation.

For the percentages, a base of 95 in place of 94 would account for four of the five failures. The stated total of 3040 observations also equals 95 times 32. The paper states 94 participants in the abstract, the sample description and the analysis section.

For the deliberative-by-experiential interaction, the table value (p = .006) is the centre of what the printed interval supports: with B = -0.04 and the interval -0.07 to -0.01, the central p is about .009, and the rounding corners reach as low as 0.0004. A text bound of p below .001 is therefore reachable only at an extreme corner of the rounding ranges. If the table value is correct, only the text sentence differs, and the significance decision (p below .05) is unchanged. If the text value is correct, the table cell is the one that differs.

For the three test-retest values, the two printed sets cannot both report the same reliabilities. The gap for deliberative risk perception is 0.03 against a combined rounding tolerance of 0.01. The gaps for affective (0.26) and experiential (0.22) risk perception are far larger. Under either reading, the text's conclusion that the single-item measures show satisfactory reliability is not changed, because the text's values and the table's values are both at or above 0.63.

The unsealed Fisher-z results would change a different statement: the claim that deliberative and experiential risk perception differ in their correlation with cognitive reflection. On the printed correlations (-.03 and -.07) the difference is not large at n = 2968, while the text reports z = 6.57 with p below .001. This is recorded as a discrepancy in the paper's reported test, not as a sealed finding.

## Falsification Checks & Alternative Explanations

Deliberative x experiential interaction. One alternative is that the text refers to a different model step. The paper states that Table 3 interaction terms come from the comprehensive models of Step 3, and the sentence sits in the same interaction discussion, so the two sides describe the same coefficient as printed. A second alternative is rounding. The text value of .001 and the table value of .006 differ by 0.005, which is five times the combined rounding tolerance for three-decimal p values. The significance decision is unchanged under either value, so the finding is classed as not affecting the headline.

Test-retest values. The table footnote says its values come from a separate pilot reported in the supplementary materials, and the text describes its reliabilities as coming from a separate study reported in the same supplementary materials. The reading that these are the same pilot is the paper's own cross-reference. The text's figures are means across six threats over two weeks, and the table prints neither the threat count nor the interval. The supplement was not retrieved, so if it reports a different pilot, or values for a multi-item scale in place of the single items, the three checks would not stand. Without it, the checks rely on the footnote.

Correlation matrix. Correlations computed on different subsets of observations can give a slightly impossible matrix. The paper states 2968 of 3040 observations were kept, so at most about 2.4 percent are missing, and it states listwise deletion for the final models. Table 2 itself states no deletion rule. The change needed is more than ten times the rounding half-unit, so rounding does not explain the failure.

Effect size sign. The text could give the size of d without its sign. The same section prints negative d values for the other negative interactions (-0.11, -0.17 and -0.10), so that reading does not match the paper's own practice. The Table 4 reappraisal main effect also pairs a negative B (-0.21) with a positive d (0.39), but it has no second printed value to compare.

Demographic percentages. Missing answers would lower the base, and no base below 94 fits the four race values. A base of 95 fits them, but it is larger than the stated sample. The paper mentions no 95th participant and no weighting, so the five checks stand against the stated sample of 94.

Fisher-z comparisons. The reproduction of nine printed z values with n = 2968 supports the formula, but the paper does not state its formula or its n for these comparisons. The two values that fail to reproduce may reflect a different test (for example a dependent-correlation test), which would change the recomputed value, but the printed z of 6.57 is identical to the physical-severity value printed in the same paragraph.

Table 2 p values with unstated N. The two rows that fit only a smaller N are explained by a subset sample or missing data, which the paper does not state. They are recorded as unsealed rather than as findings.

## Limitations & Scope of Verdict

The verdict is limited to the printed text, the cached JATS XML, and the deterministic kernels listed above. The supplementary files, the data files and the test-retest pilot were not retrieved. The mixed-model standard errors and degrees of freedom are not printed, which prevents testing of most coefficient-level p values beyond the interval-based range. The d values are not reproducible from the printed quantities because their computation is not stated, so they are not tested. The simple-slope and Fisher-z discrepancies are recorded but not sealed because no kernel mode accepts their inputs. The correlation-matrix check shows that the printed table is not possible as a whole; it does not identify the entry at fault. The findings concern reporting consistency. They do not evaluate the theory, the measurement model or the conclusions of the paper beyond the specific printed statements listed here.
