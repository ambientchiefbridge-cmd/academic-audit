# Audit Report: The School Absenteeism among High School Students: Contributing Factors

- Work ID: `educ-ej1130748`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Educational Sciences: Theory and Practice

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1130748` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1130748.pdf` (SHA-256: `eb49f166aa0433a72d51c014beefbfb3fb9fe1c653b437e24209515ba8990eb6`)

The target is a cross-sectional study by Balkıs, Arslan and Duru (2016) of 423 high school students in grades 9 to 12 in two public schools in one Turkish city. The article reports a structural equation model linking school absenteeism to academic self-perception, attitudes toward teachers and school, goal valuation, motivation and self-regulation, parental education and income, and academic achievement. The cached source is the 13-page article PDF. No supplementary file was retrieved, and no figure was read; Figure 2 path values are not part of this audit.

Printed values are those in the article text and Table 1. Derived values were recomputed from printed values with standard distributions (t, F, chi-square, normal). No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the 28 Pearson correlations in Table 1 (N = 344, printed p-levels as stars), the five ANOVA results in the Results text (F tests with printed degrees of freedom and p levels), the participant age range, mean and SD in the Method, the structural model chi-square and its ratio to degrees of freedom, and the gender percentages (58.4% and 41.6% of 423).

Verbatim quotes used by the sealed checks come from three passages: the Table 1 correlation block ("Range (N = 344) 1 2 3 4 5 6 7 8 1.PSA - .317** ..."), the Table 1 footnote ("*p < .05, **p < .001. Note. PSA = Previous Student Absenteeism"), and the Results ANOVA paragraph ("[F (3, 340) = 2.526, p < .05]", "[F (2, 341) = 3.681, p < .05]", and the three other education F tests). The Method passages used are "participants' age ranged from 15 to 18 years with a mean of 15.76 (SD = 1.79)", "a total of 423 high school students", and "Pearson correlation coefficient was utilized, and one-way ANOVA were also exerted".

## Deterministic Forensic Verification

Rows run: 28 correlation values in Table 1, 5 F tests, 1 age range (sprite feasibility), and the structural model statistics and gender percentages recomputed by hand.

Sealed: 33 checks. Of these, 27 are correlations (25 reproduce, 2 mismatch), 5 are F tests (4 reproduce, 1 mismatch), and 1 is the age range (infeasible).

Mismatches:

- Table 1, PSA with GV, r = -0.164, printed ** (p < .001). Two-tailed p = 0.00228 and one-tailed p = 0.00114 (both derived, df = 342). Recorded as MINOR_NHST_DRIFT. The significance decision at 0.05 is unchanged.
- Table 1, PSA with MTSRG, r = -0.156, printed ** (p < .001). Two-tailed p = 0.00372 and one-tailed p = 0.00186 (both derived). At df = 421 (N = 423) the two-tailed p would still be 0.00129. Recorded as MINOR_NHST_DRIFT.
- Results, T2 absenteeism by family income, F(3, 340) = 2.526, printed p < .05. Recomputed p = 0.05741 (derived). Across denominator df from 340 to 344 the p stays between 0.05739 and 0.05741, and the F needed for p = .05 is 2.631 (derived). Recorded as DECISION_P_MISMATCH. The abstract states that absenteeism differs by income.
- Method, participant age, range 15 to 18 with mean 15.76 and SD 1.79. For a mean in the rounding interval 15.755 to 15.765, the largest possible sample SD is 1.3091 at n = 423 and 1.3095 at n = 344 (derived; Bhatia-Davis bound, sprite feasibility). The printed SD exceeds both by about 0.48. Recorded as BOUNDED_DISTRIBUTION_INFEASIBLE.

Passing sealed checks: 25 correlations and four education F tests. Their recomputed p-values match the printed stars or p levels. The four passing F tests are F(2, 341) = 3.681 (derived p = 0.0262), 5.971 (p = 0.0028), 15.731 and 20.267 (both p below 10^-6).

Near a threshold but reproducing: the correlation between CSA and ATT, r = -0.181, has a derived p of 0.00074, which meets the printed p < .001. The correlation between PSA and ASC, r = -0.173, is not sealed. Its two-tailed p is 0.00128 and its one-tailed p is 0.00064, so the printed ** depends on a tail convention the paper does not state.

Not sealed, with reasons. The structural model chi-square, X2(35, N = 344) = 102.412, reproduces as p = 1.6e-8 and X2/df = 2.926 (derived). The Results text says this ratio "was below the suggested 2:1 ratio", but 2.926 is above 2; the ratio itself is correct and no kernel mode tests a verbal threshold statement, so this is listed here for the reader. RMSEA recomputes to 0.0749 with 90% confidence limits 0.0583 and 0.0920 (derived), matching the printed .075 (.058-.092). The printed p sits across a page break from the chi-square value, so no single verbatim passage binds both, and the other fit indices need a baseline model that is not printed. The standardised betas have no standard errors or t values printed, so no regression check is substantive. Gender percentages reproduce from the Method's total of 423 (247/423 = 58.4%; 176/423 = 41.6%), but no counts are printed to bind.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Four results do not match their printed values. The two correlations are small in magnitude: at N = 344 their recomputed p-values (0.00228 and 0.00372) are above the printed threshold of 0.001, but both remain far below 0.05, so the significance decision is unchanged. The income F test is different. At the printed df (3, 340), its p is 0.0574, above the 0.05 threshold. Changing the denominator df within the range N = 344 allows does not move p below 0.05. The F needed for p = .05 at these df is 2.631. The paper names a one-way ANOVA, so no Welch or corrected form was assumed.

The age range is a separate issue. A printed SD of 1.79 requires an upper age bound of about 19.94 years or more (derived). The text states 18. The printed mean and SD are compatible with the Method's total of 423 and also with 344; the bound does not depend on the n.

The sample size is also not resolved by the paper. The Method says 423 students participated. Table 1, the SEM and every ANOVA degrees of freedom use N = 344. The paper does not say how the 79 were excluded, so this is reported as unsealed rather than as a sealed mismatch.

## Falsification Checks & Alternative Explanations

For the correlations, the alternative tests were a one-tailed p and a larger denominator. Under a one-tailed test, the MTSRG and GV values still fail (0.00186 and 0.00114). A denominator of 423 would make the GV star reproduce (two-tailed p = 0.00071), but Table 1's header states N = 344 for these correlations, so that denominator is not the one printed; the MTSRG star would still fail at 423. The PSA–ASC value is not sealed because its outcome depends on the tail convention.

For the income F test, no alternative df, correction or test form in the paper changes the decision. The paper does not state a correction for multiple comparisons, and the test is between-subject, so no sphericity correction applies.

For the age range, the only alternative is a range that extends to about 19.94 years or more. The Method states 15 to 18 years, so this alternative is not the paper's stated design. Ages recorded in whole years would still be bounded at 18 under that statement.

For the 423 versus 344 sample difference, the paper gives no exclusion rule. Alternatives such as attrition, listwise deletion or a subsample are possible and cannot be tested from the article.

## Limitations & Scope of Verdict

The verdict covers only the numbers printed in this article's text and Table 1. The article PDF is the only source, obtained from the cached open-access copy; the title and authors on its first page match the work record. No raw data, syntax, codebook, or supplementary files were available, so none of the statistics could be recomputed from the underlying responses.

Two findings are rounding-level differences in star labels (MINOR_NHST_DRIFT), and two are decision-relevant or structural (the income ANOVA and the age SD). The income result is the only finding bearing on a stated headline claim, and its impact has not been reviewed, so it is recorded as unclear. The sealed checks show that printed p-levels and an SD do not match their printed inputs. They do not establish why, and they do not establish any effect of the mismatches on the conclusions beyond what is stated above.
