# Audit Report: Negative affect mediates the association between negative news exposure and eye-tracking measures of attentional bias to food and alcohol cues among college students.

- Work ID: `psyc-pmc13132201`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0342572`
- PMCID: `PMC13132201`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13132201` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13132201&retmode=xml` (SHA-256: `0a52a3095fa91e8e0d1adeb2b8b8c72756c58afdf471ceb15e78b8cca5a6d2d9`)

The article reports a within-subjects crossover study. Forty-two undergraduate students made two laboratory visits about one week apart and viewed negative or control news clips while eye movements were recorded. The tested outcomes are first fixation bias and cumulative fixation bias to food and alcohol cues, and negative affect measured with the Maastricht Momentary Mood Questionnaire. The only table in the article is Table 1, which gives bivariate associations of attentional bias with age, sex, race and the IOS and AUDIT screeners. The Data Availability statement says individual-level data are not public, so the participant-level data were not retrieved. All checks below use only the printed JATS text and table.

## Audited Claims & Verbatim Quotes

The Results section opens with the sample description: "Most participants were male (57.14%), white, non-Hispanic (88%), and the average participant age was 20.48 (SD = 1.80; range = 18-26)." Table 1 prints the following rows for the sex and race blocks: Male, N = 18; Female, N = 24; White non-Hispanic, N = 37; Other non-Hispanic, N = 5; Overall, N = 42. The Methods section states that "Forty-two undergraduate college students aged 18-27 years were recruited through flyers posted on-campus."

Two claims were tested against these printed counts. The first is the male percentage in the Results sentence (57.14%), which is tested against the Male row. The second is the white, non-Hispanic percentage (88%), which is tested against the White row. The Results sentence is the primary source for both percentages, and the Table 1 rows are the primary source for the counts.

## Deterministic Forensic Verification

Two contingency rows were run and both were sealed. The sex row (Male 18, Female 24, printed percentage 57.14% for the male group, denominator 42) fails. The kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY because 18/42 = 42.86%, and no whole-number denominator gives 57.14% from a count of 18. The race row (White 37, Other 5, printed 88% at zero decimals, denominator 42) passes with REPRODUCED_CLEAN because 37/42 = 88.10%, which rounds to 88%. The Overall N of 42 is the sum of the sex row and the race row, and it is bound to the Overall row of Table 1.

Rows run: 2 contingency rows. Rows sealed: 2. Rows that miss: 1 (sex). No other kernel check was sealed, for the reasons listed below.

Hand recomputations that were not sealed are reported in the falsification section. These recomputations use the printed means, standard deviations and group sizes in Table 1, because the printed t statistics are absent and the nhst kernel needs a statistic.

One further mismatch is unsealed. In the last column of Table 1, the sex rows (18 at 170.5 and 24 at −25.86) give an average of about 58 over 42 people, while the race rows (37 at 370.51 and 5 at 224.46) give about 353 (derived). Both blocks cover the same 42 people, so the two averages should agree. The weighted-mean kernel needs a printed overall mean to test against, and the table does not print one for this column.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: male N = 18, female N = 24, total N = 42, white non-Hispanic N = 37, other non-Hispanic N = 5, male share 57.14%, white share 88%.

Derived values (computed from the printed counts): male share 18/42 = 42.86%; female share 24/42 = 57.14%; white share 37/42 = 88.10%; sex row sum 18 + 24 = 42; race row sum 37 + 5 = 42.

The printed sentence reproduces only for the female count. Taking the rounding interval of the printed 57.14% (57.135 to 57.145), a count of 18 would need a denominator between about 31.499 and 31.504, which contains no whole number. The kernel's alternative-denominator check (check_any_integer_denominator) returns impossible for every whole number. The counterfactual is that the table's male count would need to be 24 for the printed sentence to agree with the table. The paper does not say which of the two readings is correct, so the correct value cannot be determined from the article.

## Falsification Checks & Alternative Explanations

Alternative denominators. The two sex cells sum to the printed N of 42, so no part of the sample is absent from the sex row. No whole-number denominator gives 57.14% from a count of 18. Denominator 42 gives 57.14% only for the female count.

Alternative label reading. Swapping the Male and Female labels makes the printed sentence and the printed counts agree. This is a possible explanation for the mismatch, but it is not stated anywhere in the article, so the finding stays sealed as printed.

Missing-data footnote. Footnote 2 of Table 1 reads "P-value calculated using independent samples t-test." No missing-data statement applies to the sex row.

Race and sex claims in the text. The Results state that "Participant age, sex, and ethnicity were not statistically associated" with either fixation measure. Footnote 3 states that P-values for race were "not calculated because of sample size differences." The text therefore makes a no-association claim for race that has no printed test. This is reported here and not sealed.

Sex t-tests (hand recomputation, not sealed). Footnote 2 names an independent samples t-test but not whether the pooled (Student) or unequal-variance (Welch) form was used. Using the printed means, standard deviations and group sizes (male n = 18, female n = 24), with rounding bounds from varying each printed mean and SD by 0.005:
- First fixation bias. Student t(40) = 0.359, p = 0.7217 (bounds 0.7216 to 0.7218), which matches the printed 0.722. Welch p = 0.7254 does not.
- Cumulative fixation bias. Student t(40) = 1.303, p = 0.2000 (bounds 0.20001 to 0.20006), which does not match the printed 0.201. Welch p = 0.2008 matches the printed 0.201.
The two printed values reproduce under different variants of the same named test. The variant is not stated, so the result depends on a choice the paper does not state, and it is not sealed as a finding.

Age block shortfall (not sealed). The age rows 18-19 (12), 20 (2), 21 (14) and >22 (9) sum to 37, against an Overall N of 42. The shortfall is 5 participants (11.90%). The article prints no missing count for age and no total for the block, and it does not state that the data are complete. The printed mean age of 20.48 with N = 42 implies a sum of 860, which the printed category counts can accommodate, so it does not resolve the shortfall. Under the rule for unanswered demographic items, the block, its sum and N are listed here as unsealed.

Age range (not sealed). The Methods state recruitment ages of 18-27, the Table 1 footnote prints "Age range = 18-27", and the Results give the observed range as 18-26. The kernel's matched-claim tolerance for whole-number values allows a one-year gap, so the difference is listed here and not sealed.

Age cumulative p-value. The age trend p-value appears in the first-fixation column (0.347). The cumulative-fixation cell for age is empty. The age trend test's coding is not stated, so the 0.347 value cannot be recomputed.

Screener regressions. The IOS (P = 0.651 and 0.934) and AUDIT (P = 0.129 and 0.271) p-values come from linear regressions. The article prints no coefficients, standard errors, or degrees of freedom for these models, so no kernel check can bind them.

Results-section statistics. The regression coefficients (for example beta = 0.72, P < 0.001), the Cohen's d of 0.57, the standardized indirect effects and the bootstrap p-values are not testable from the printed values, because the article prints neither the standard errors nor the change-score means and standard deviations needed to recompute them.

## Limitations & Scope of Verdict

The verdict rests on one sealed contingency finding in the sex row of Table 1 and one passing contingency check in the race row. The finding concerns the descriptive sample composition and is marked as not affecting the headline claim, because the sex composition does not enter the news-condition, negative-affect or mediation analyses. Individual-level data were not retrieved, so the regression and mediation results were not recomputed. The t-test rows, the age block and the age range are reported as unsealed because each depends on a method or count the article does not state. The verdict covers only what the printed JATS text and table allow to be recomputed.
