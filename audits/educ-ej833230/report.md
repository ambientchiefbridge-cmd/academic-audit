# Audit Report: College Students' Judgment of Others Based on Described Eating Pattern

- Work ID: `educ-ej833230`
- Track: `education-policy`
- DOI: not printed in the cached source
- PMCID: not printed in the cached source
- Journal: American Journal of Health Education (2008, volume 39, issue 4)

## Target Work & Canonical Source Anchors

- `pdf_educ-ej833230` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ833230.pdf` (SHA-256: `b062e2515e25d155e044fca34016249c664af8d8f65373c0f6f70cb9b60b7892`)

The source is an eight-page open-access PDF of a quantitative study. The first page names the authors (Rebecca Pearson and Michael Young), the title, and the journal, which match the cached work record. The study used a convenience sample of 307 undergraduates; after excluding seven surveys with no model gender or eating pattern printed, the effective sample was 300. The MANOVA and ANOVA analyses used 296 participants who rated the models on complete scales. The eight cell sizes printed in the Results (30, 39, 35, 38, 40, 40, 38, 36) sum to 296. Table 1 prints demographic counts and percentages for the sample. Tables 3 to 5 print MANOVA, ANOVA and Tukey results. The supplementary material was not downloaded and was not checked.

## Audited Claims & Verbatim Quotes

The checked claims are the demographic percentages in Table 1 and the Results text that describes the same sample. The verbatim quotations below were taken from the cached PDF text.

- Table 1, Primary Identified Ethnicity: "African American or Black 16 (5.7)"; Results text: "African American (16, 5.4%)".
- Table 1: "American Indian 3 (1.7)" and "Hispanic 5 (1.0)"; Results text: "Hispanic (5, 1.7%)", "American Indian (3, 1.0 %)".
- Table 1: "Caucasian or White 257 (86.7)"; Results text: "White (257, 86.8%)".
- Table 1, Age: "18-22 255 (86.3)", "23-27 25 (8.3)", "28-32 3 (1.0)"; Results text: "(255, 86.1%)", "the 28-32 range (4, 1.4%)".
- Table 1, Class Rank: "Graduate student 1 (0.03)".
- Table 1 footnote: "In all cases, however, missing data were less than 2% of the total sample."

The analysis denominators are stated in the paper: "sample size for these analyses was 296" and "effective sample size of 300". The Table 1 footnote states that missing data were less than 2% of the total sample.

## Deterministic Forensic Verification

Percentage rows were recomputed as count divided by denominator, rounded to the printed decimals. Denominators of 296 and 300 were tested, because the paper prints both. For the gender rows, the printed percentages reproduce only on the block sum of 294 (189 and 105), so that block was treated as having a denominator of 294. Eighteen percentage rows in Table 1 were run (two gender, five class rank, six ethnicity, five age). Seven passed at the denominator they reproduce. Six failed at both 296 and 300 and were sealed as `contingency` checks. Five failed at one denominator and passed at the other, and were left unsealed (see the Falsification section). Five `claim_consistency` matched checks were sealed where a Results-text value and its Table 1 value for the same group differ by more than the matched tolerance. In total, 11 checks were sealed, computed by script from proof.json after the final seal.

Sealed checks, in proof.json order: six `contingency` checks on single Table 1 rows (African American 5.7, American Indian 1.7, Hispanic 1.0, Caucasian 86.7, age 18-22 86.3, graduate student 0.03) and five `claim_consistency` matched checks comparing a Results-text value with the Table 1 value for the same group (African American 5.4 vs 5.7; American Indian 1.0 vs 1.7; Hispanic 1.7 vs 1.0; age 18-22 86.1 vs 86.3; age 28-32 1.4 vs 1.0). The contingency checks are the rows that fail the exact rounding test at both 296 and 300. For the Caucasian and age 18-22 rows, no integer denominator produces the printed percentage, so those failures do not depend on the choice of denominator.

Table 1 count agreement: the Results text gives four participants aged 28-32 and Table 1 gives three, and the two percentages (1.4 and 1.0) differ accordingly. The text values reproduce at 296 (4 gives 1.35%, printed 1.4%), and so do the table values (3 gives 1.01%, printed 1.0%). The disagreement is therefore between the two locations, not between a value and its denominator.

Results and Tables 3 to 5 were recomputed by hand. The F statistic for the gender effect, F(2, 287) = 1.67, gives p = 0.190, which prints as .19. The F statistic for the gender by eating-pattern interaction, F(6, 574) = 1.45, gives p = 0.193, which prints as .19. The Table 4 F values reproduce from the printed mean squares within the rounding of those mean squares: male PSO 378.01 / 8.91 gives a value between 42.40 and 42.45, which includes the printed 42.41; female PSO 256.74 / 9.63 gives a value between 26.64 and 26.67, which includes the printed 26.65; male likeability 26.79 / 4.60 gives 5.82; female likeability 11.95 / 5.25 gives 2.28. The Table 4 eta-squared values (0.48, 0.11, 0.35, 0.04) reproduce from the printed sums of squares derived from each mean square and degree of freedom. The Table 3 mean squares are consistent with the Table 4 error terms, and the overall F of 38.48 in Table 3 and the abstract is within two half units of the 38.49 printed in the Results.

The Table 5 Tukey differences, other than one, lie at the midpoint of their printed confidence intervals to the printed precision. The exception is noted below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each sealed row is the value the printed count and the stated denominator produce. At 296, the African American percentage is 5.41 (printed 5.4 in the text), the American Indian percentage is 1.01 (printed 1.0 in the text), the Hispanic percentage is 1.69 (printed 1.7 in the text), and the White percentage is 86.82 (printed 86.8 in the text). For the Caucasian and age 18-22 rows, no integer denominator reproduces the printed value. At 300 the same counts give 5.33, 1.00, 1.67 and 85.67, so the Table 1 percentages fail at both denominators.

For the American Indian and Hispanic rows, the Table 1 percentages exchange the values that the Results text gives for the two groups. For the age 28-32 row, the count printed in the text (4) reproduces the printed 1.4 percent at 296, and the count printed in Table 1 (3) reproduces its printed 1.0 percent at 296. The two locations therefore disagree on the count.

The rounding tolerance at one decimal is 0.05 in each direction, and the matched checks allow two half units (0.10) before flagging. The sealed matched gaps are 0.3 (African American), 0.7 (American Indian and Hispanic), 0.2 (age 18-22) and 0.4 (age 28-32). The Caucasian gap between text and table is 0.1, which is at the matched tolerance and is not sealed as a matched check; the Caucasian finding rests on the contingency check, which fails at every integer denominator.

Sensitivity to the choice of denominator: the sealed rows fail at 296 and at 300 (six contingency rows, and the text-against-table matched checks, which do not use a denominator), so the sealed findings do not depend on which of the two printed denominators applies. The five rows that fail at only one denominator are the only rows where the denominator choice changes the result, and they are left unsealed.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the Table 1 percentages use a different denominator per block. This was tested. The ethnicity block reproduces the Results text only at 296, while the class-rank block reproduces three of its four printed values only at 300. Because the paper prints 296 and 300 for different analyses, the class-rank and age 23-27 rows are not sealed (see below). The ethnicity and age 18-22 rows fail at both 296 and 300, so the sealed ethnicity and age rows do not depend on which denominator the paper intended.

Alternative explanation 2: the missing-data footnote explains the shortfall. The footnote states that missing data were less than 2% of the total sample. The ethnicity categories sum to 291 of 296, a shortfall of five (1.7%), so the footnote does not explain the changed percentages. Each printed percentage fails at its own printed count, independent of the block total.

Unsealed rows, with the reason each was not sealed. Class rank, Freshman 68 (23.0): reproduces at 296 (22.97) but not at 300 (22.67, printed 22.7). Class rank, Sophomore 80 (26.7), Junior 70 (23.3) and Senior 73 (24.3): reproduce at 300 but not at 296 (27.0, 23.6 and 24.7). Age 23-27, 25 (8.3): reproduces at 300 (8.33) but not at 296 (8.45, printed 8.4 in the text). These rows are the result of the two denominators the paper prints, and no stated denominator selects one reading for the whole block, so they are not deterministic findings.

Unsealed text-against-table items. Table 5, likeability, high-fat versus good-fat: the printed difference 1.72 lies 0.04 above the midpoint of its printed confidence interval (0.3, 3.06), whose midpoint is 1.68. The interval is symmetric about the difference in a Tukey procedure, so the two printed numbers disagree by more than rounding. No kernel mode tests a difference against its interval midpoint, so this is reported but not sealed. Table 4, male likeability: F(3, 139) = 5.82 gives p of about 0.0009, but the table marks it with the dagger symbol, which the footnote defines as p below .05. The footnote would give a double asterisk for p below .01. The kernel tests printed p values and does not test significance markers, so this is reported but not sealed. Table 3, Cohen's f values (0.33, 0.44, 0.14): the formula and the partial or pooled error term are not stated, and the values cannot be reproduced from the printed sums of squares with a stated formula. Chi-square results for gender, age and ethnicity (p = .19, .83, .86) and the participant-gender MANOVA p of .40: the cross-tabulation of the eight scenario groups by these variables is not printed, so no test statistic can be recomputed.

Not downloaded: supplementary material and the original questionnaire were not downloaded and were not checked.

## Limitations & Scope of Verdict

The verdict covers the eleven sealed checks. These are descriptive percentages in Table 1 and their Results-text counterparts. The inferential results (MANOVA, ANOVA and Tukey values in Tables 3 to 5) were recomputed by hand from the printed statistics and are consistent with the printed values except for the Table 5 midpoint and Table 4 marker noted above, which are not sealed. The paper's main claims about the direction of ratings by eating pattern are not tested by any sealed check, and the headline impact of each sealed check is set to does_not_affect_headline because the checks concern sample descriptors rather than the reported effects. The class-rank, age 23-27 and Freshman rows depend on which of two printed denominators applies and are reported but not sealed. Quotations were taken from the cached PDF text by the verified quotation step and were not retyped.
