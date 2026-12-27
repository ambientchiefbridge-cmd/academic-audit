# Audit Report: Hyperconnectivity during screen-based stories listening is associated with lower narrative comprehension in preschool children exposed to screens vs dialogic reading: An EEG study

- Work ID: `educ-pmc6874384`
- Track: `education`
- DOI: `10.1371/journal.pone.0225445`
- PMCID: `PMC6874384`
- Journal: PLoS ONE (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6874384` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6874384&retmode=xml`

The study compares two groups of 4 to 6 year old children: a dialogic reading group (DRG, n = 16) and a screen story group (SSG, n = 16). The Methods state that 32 children took part. Baseline comparisons (Table 1) use independent-samples t tests. Behavioral outcomes (Table 2) use 2x2 repeated measures ANOVAs, with paired and between-group follow-up tests. EEG network outcomes (Table 3) use independent-samples t tests, and correlations pool the two groups. The source audited is the JATS XML of the article. The published PDF, the three figures and the supplementary file were not retrieved, so figure images were not examined and no layout check against the typeset page was possible.

Scope of the run: 27 printed statistics were run through the kernel or recomputed at printed precision: 26 t, F and r tests with their p values, and one text-against-table comparison of baseline mean age. Seven baseline and EEG t values were also recomputed from printed means and SDs; no kernel check type accepts summary statistics, so they are reported only.

## Audited Claims & Verbatim Quotes

The Methods state the baseline comparison in words: "The two groups did not significantly differ in age (DRG: mean age = 64.35 months, standard deviation = 3.99 and SSG: mean age = 58 months, standard deviation = 6, t(31) = 2.246, n.s.)." Table 1 prints the same comparison as "Age 63.35 (3.99) 58 (6) 2.246 P = 0.23". The Methods therefore give the DRG mean as 64.35 and Table 1 as 63.35, and give the baseline t as 2.246 with 31 degrees of freedom, while the table prints P = 0.23.

The behavioral Results state "Repeated measures ANOVAs demonstrated a main effect of Test for the verbal vocabulary measure (F(1,31) = 7.547, P = 0.009, ή 2 = 0.177)", and report further F tests with denominator degrees of freedom of 31 and, for one test, 35. The Methods describe the design as "2x2 [Group (DRG, SSG) x Test (before, after intervention)] Repeated measures ANOVAs". The Participants paragraph states "thirty-two native-Hebrew speaking 4-6 year-old children".

The EEG Results state "Significant lesser network strength was observed in the DRG compared to the SSG [t(30) = -4.41, P = 0.001]", and give efficiency and transitivity as t(30) = -2.227 and -2.234, both with P = 0.03. The correlation paragraph states "r = -0.4, P <0.05", "r = -0.34, P <0.05" and "r = -0.29, P = 0.122".

## Deterministic Forensic Verification

Nine checks were sealed as FINDING_CONFIRMED: one decision mismatch, one text-against-table mismatch, six degrees-of-freedom mismatches in the behavioral F tests and one in the baseline attention t test. Across the 27 rows run, 9 are sealed, 9 printed statistics were consistent with their printed p values at the printed precision and were not sealed, and 9 are unsealed for the reasons below. No passing row was sealed, so the ten-per-table limit did not apply.

Check chk-01 (decision mismatch). The printed statistic t = 2.246 at the 31 degrees of freedom stated in the Methods gives two-sided P = 0.032, against the printed P = 0.23 and the n.s. label. The decision flips under the 30 degrees of freedom expected for 32 independent participants (P = 0.032) and under a one-tailed test (P = 0.016). The printed P is therefore not a value that the printed statistic can produce.

Check chk-02 (text against table). The DRG mean age is 64.35 months in the Methods and 63.35 in Table 1, with the same SD of 3.99 in both places. The gap of 1.00 exceeds the tolerance of 0.01 for two printed decimals. A single-digit change (4 to 3) reconciles the two values. The table prints no unit for Age, and the unit is taken from the Methods paragraph, which states months for the same group.

Checks chk-03 to chk-08 (degrees of freedom). The study design is a 2x2 mixed ANOVA over 32 children, with two groups of 16. Its error degrees of freedom are therefore 30 for every effect. The printed tests carry 31 degrees of freedom (chk-03, chk-04, chk-05, chk-07 and chk-08) and 35 (chk-06). For chk-06, no within-subject term can exceed 31 with 32 children, so 35 is not reachable under this design. Three of the six printed P values also differ from their recomputed values at the printed degrees of freedom: 0.0099 against 0.009 (chk-03), 0.370 against 0.369 (chk-05) and 0.554 against 0.553 (chk-08). The others are consistent at their printed df, so for them only the degrees of freedom are at issue.

Check chk-09 (degrees of freedom). The Methods print the baseline attention comparison as t(31) = 1.749. An independent-samples t test on two groups of 16 has 30 degrees of freedom. The P value itself is consistent (recomputed 0.090 at 30 and 31 df, against the printed 0.1 at one decimal), so only the degrees of freedom are at issue.

The printed partial eta squared values give a further cross-check. The six printed values (0.177, 0.005, 0.023, 0.058, 0.003 and 0.010) equal F divided by (F + 35) to three decimals. With 31 degrees of freedom the vocabulary Test effect would give 0.196 (derived), not 0.177. The printed P values 0.009, 0.369 and 0.553 also reproduce at 35 degrees of freedom. The effect sizes therefore match an error df of 35 for all six tests, which 32 children in two groups cannot supply. No kernel tests partial eta squared, so this is supporting context and is not sealed.

Passing rows, not sealed. Baseline nonverbal ability (t = 0.135, P = 0.893; recomputed 0.894), verbal ability (t = 0.000, P = 1), the Table 2 Test 1 comparisons for vocabulary (P = 1) and naming (t = -0.147, P = 0.884; recomputed 0.8841), the naming Test 2 comparison (t = 0.522, P = 0.605; recomputed 0.6055), efficiency and transitivity at two decimals (recomputed 0.034 and 0.033, both rounding to 0.03), accuracy (t = -0.283, P = 0.78; recomputed 0.779), and the correlation r = -0.4 at N = 32 (recomputed 0.023, consistent with P < 0.05).

Unsealed, with the reason. (a) Table 1 vocabulary, Table 2 paired and between-group tests, and the correlation r = -0.29 with P = 0.122. Each recomputed P differs from the printed P at the printed precision: 0.542 against 0.514 (vocabulary baseline), 0.025 against 0.023 (DRG vocabulary, paired), 0.191 against 0.189 (SSG vocabulary, paired), 0.355 against 0.354 (Test 2 between groups), 0.098 against 0.095 (DRG naming, paired), 0.594 against 0.593 (SSG naming, paired) and 0.107 against 0.122 (correlation at N = 32). The degrees of freedom for these tests are not printed. They follow from the group sizes (15 for paired tests and 30 for independent tests) or from N (30 for the correlation), but none of these values appears as a printed token, so the kernel binding cannot be made. Each of these mismatches also holds under a one-tailed test, and no integer N from 20 to 40 reproduces the printed correlation P of 0.122. (b) DRG network strength, t(30) = -4.41, P = 0.001. The recomputed two-sided P is 0.00012. The Statistical analyses paragraph states that data were corrected by the Bonferroni method for multiple comparisons, without naming the tests to which the correction applied. A correction factor between about 4 and 12 would turn 0.00012 into 0.001, so the result depends on an unstated choice. (c) Correlation r = -0.34 with P < 0.05 at N = 32. The two-sided P is 0.057 (interval 0.053 to 0.061) and the one-tailed P is 0.028. The paper does not state the tails, so the significance claim depends on an unstated choice. Two-sided significance would need N of 34 or more. (d) Summary-statistic t values. Recomputed from the printed means and SDs with 16 per group, the t values are 2.97 for age (printed 2.246), 1.57 for attention (printed 1.749), 0.58 for vocabulary (printed 0.617), 0.13 for nonverbal ability (printed 0.135), -4.60 for network strength (printed -4.41) and 0.28 for accuracy (printed -0.283). For network efficiency the printed means and SDs, 0.86 (0.38) and 0.13 (0.07), give a t of about 7.6 in size, against the printed -2.227. No kernel check type takes two-group summary statistics. The age value remains significant under the recomputed statistic, so the decision in chk-01 does not depend on which value is used.

The Methods name the test used for each comparison (2x2 repeated measures ANOVA, paired t test for simple effects, independent-samples t test for between-group comparisons), so the test choice is stated for each row above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the baseline age decision, the printed P of 0.23 would need a t of about 1.2 at 30 degrees of freedom (derived). The printed t of 2.246 would need a two-sided P of about 0.23 only if the statistic were about 1.23. The Methods state the statistic, so the printed value is internally inconsistent by this measure.

For the degrees of freedom, a 2x2 mixed design with 32 children yields error df of 30 for every effect. Each printed df of 31 is one more than that, and the df of 35 test implies 37 children. Recomputed at 30 df, the three P values that differ at the printed precision become 0.0101 for the vocabulary Test effect (printed 0.009), 0.3704 for the vocabulary interaction (printed 0.369) and 0.5541 for the linguistic interaction (printed 0.553). The Group effects with printed P 0.663 and 0.769 move by less than 0.001 between 31 and 30 degrees of freedom.

For the text and table mismatch, a single-digit change (64.35 to 63.35, or the reverse) reconciles the two DRG mean ages.

## Falsification Checks & Alternative Explanations

Alternative one: the text's mean of 64.35 is correct and Table 1 is wrong. The baseline decision does not depend on which mean is right, because the printed t of 2.246 and its printed P of 0.23 are inconsistent with each other whatever the mean.

Alternative two: the behavioral F tests use an error term with 31 degrees of freedom, for example a one-way repeated measures ANOVA on the Test factor alone, whose error df is N minus 1. That would explain the vocabulary Test effect at 31 df. The paper states the 2x2 design with Group, so this alternative is excluded by the stated method. The linguistic Test df of 35 is excluded under every reading.

Alternative three: the t tests were corrected for multiple comparisons, so the printed P values are adjusted upward. Correction can only raise a p value. Each unsealed mismatch in the vocabulary and naming rows has a printed P below its recomputed P, so correction cannot explain it. The network strength result is the one case where correction could raise a recomputed P to the printed value, and it is left unsealed for that reason.

Alternative four: a one-tailed test was used. The unsealed drifts still mismatch under a one-tailed test (for example, the DRG vocabulary paired test gives one-tailed P = 0.013 against the printed 0.023). The decision in chk-01 holds under both tails.

Alternative five: the correlations pool a different sample size. The paper reports N = 32 and no exclusions. No integer N from 20 to 40 reproduces the printed r = -0.29 with P = 0.122.

## Limitations & Scope of Verdict

The verdict rests on printed statistics checked against their own p values and degrees of freedom, and on one text-against-table comparison of baseline age. It does not assess the EEG preprocessing, the connectivity measures, the figures or the supplementary data, none of which were examined or retrieved. The published PDF was not retrieved, so the typeset layout of Tables 1 to 3 was read from the XML.

The verdict is FINDING_CONFIRMED, with headline impact recorded as unclear. The baseline age decision and the degrees of freedom bear on whether the groups were comparable and on the reported ANOVA results. The vocabulary and EEG decisions in the Results do not change when the recomputed P values are used: the DRG vocabulary paired test remains below 0.05 at either value. Nine rows and the summary-statistic t values are unsealed; each is described above with its recomputed and printed values.
