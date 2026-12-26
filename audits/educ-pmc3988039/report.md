# Audit Report: Targeted prevention of common mental health disorders in university students: randomised controlled trial of a transdiagnostic trait-focused web-based intervention

- Work ID: `educ-pmc3988039`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0093621`
- PMCID: `PMC3988039`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC full-text JATS XML, `pmc_pmc3988039` (`jats_xml`), with the SHA-256 recorded in the source snapshot. The article is a parallel-group, placebo-controlled randomised trial of a web-based, self-help programme for university students (trait-focused intervention, n = 519, against an active control, n = 528, according to the abstract). It was registered as ISRCTN14342225 and published in 2014. Recruitment ran from October 2011 to January 2012, and the 6- and 12-week follow-ups took place between January and May 2012.

The printed quantities used in the audit are the abstract's group sizes, the 1,047 randomised participants stated in the Results text, the attrition counts (520 at 6 weeks and 401 at 12 weeks), the sex and demographic blocks of Table 2, the high- and low-risk group sizes in Table 3, the estimated marginal means in Table 4, and the contrasts in Table 5. The participant flow figure, the trial protocol and the CONSORT checklist were not retrieved, and the Table 4 degrees of freedom are not printed.

## Audited Claims & Verbatim Quotes

Table 2 (sex rows) prints, for the entire sample, the trait-focused group and the active control group: "Female 804 (70.5) 372 (71.7) 358 (69.6) Male 337 (29.5) 147 (28.3) 156 (30.4)". The ethnicity block prints seven categories for each column, for example "British Asian 87 (8.4) 44 (8.5) 43 (8.4)". The Methods state that participants "had to provide a valid email address, information about their age, course, university, ethnicity, height and weight."

The abstract gives the arm sizes as "a cognitive-behavioural trait-focused ( n = 519) or a control intervention ( n = 528)". The Results text states that "Of those students, 1047 completed all baseline measures and were randomised to an intervention", and that "17.4% of students who completed the baseline assessment were classified as high risk". Table 3 prints "Low ( N = 859)" and "High ( N = 181)". The Discussion states that "the proportion of female students in this study was considerably higher (71%)", after "A total of 1141 students created an online profile" in the Results.

## Deterministic Forensic Verification

Rows run: 6 Table 2 sex cells (three checks), the 48 Table 2 percentages in the ethnicity, marital status and housing blocks (16 categories in each of 3 columns), the 11 Table 3 mean differences, the 32 Table 5 contrasts against the Table 4 means, the 32 Table 5 p-values against their CIs, the 17.4% and 71% claims in the text, the two text group sizes, and the attrition percentages. Rows sealed: 7 checks in total. Three are REPRODUCED_CLEAN checks (sex block, entire sample, trait-focused and active control columns). Four are findings: two count shortfalls, one share against a stated denominator, and one p value that differs between the abstract and Table 5.

Values were recomputed in code. Printed values are the counts, means, percentages and CIs as they appear in the JATS text. Derived values are each count divided by its stated denominator, rounded half-up to the printed decimals, or the difference of two printed means.

Table 2 percentages: every percentage in all four blocks reproduces on the block's own column sum, with denominators 1141 (entire sex), 519 (trait-focused) and 514 (active control), and 1033, 519 and 514 for the ethnicity, marital status and housing blocks. These are the same sums that the printed counts produce. The sex block for the entire sample sums to 1141, which differs from the 1033 of the other entire-sample blocks; this is recorded as unsealed below.

Count shortfalls: the active-control ethnicity column sums to 514 (43 + 77 + 7 + 0 + 41 + 246 + 100), while the abstract gives the control n as 528. The arms in Table 2 together sum to 1033 (519 + 514), while the text gives 1047. The Table 3 group sizes sum to 1040 (859 + 181), against 1047 completers. The gaps are 14 for the control arm, 14 for the arms in total, and 7 for Table 3.

Abstract against Table 5: the abstract gives the anxiety reduction as "2.87 (p = .018, 95%CI [1.31, 4.43])". Table 5 prints the same estimate and CI with p < .001. The CI implies a standard error of about 0.80 and p of about .0003, which agrees with Table 5. The value .018 is printed in Table 4 for the three-way interaction, which is a different test.

Percentage discrepancy: 181 / 1047 = 17.29%, which rounds to 17.3, but the text prints 17.4%. The printed value is reproduced by 181 / 1040 = 17.40%. Recorded without a sealed row: the Discussion's 71% does not reproduce from 804 / 1141 = 70.46%, which rounds to 70, but it does reproduce on the randomised columns, 730 / 1033 = 70.67%. The paper does not say which population the figure describes, so it is not a deterministic mismatch.

Near thresholds: 358 / 514 = 69.6498% and 156 / 514 = 30.3502% each lie within 0.0002 of a half-unit boundary. Both reproduce only on the table's own sum of 514. 372 / 519 = 71.68% and 147 / 519 = 28.32% reproduce on 519 with clear margin. Table 3 Mdiff values for alcohol use (-0.94 against printed -0.93) and personal standards (-1.45 against printed -1.44) are the only differences in the last digit; both lie within the 0.01 tolerance of two 2-decimal means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the control arm, the abstract's 528 gives 358 / 528 = 67.8% and 156 / 528 = 29.5% for the sex rows, while the printed values are 69.6% and 30.4%. Both printed values are reproduced exactly by the table's own sum of 514. The table's own sums and its printed percentages agree on 514, not on 528.

For the 17.4% high-risk share, the printed value is reproduced only by a denominator of 1040, which is the sum of the two Table 3 group sizes. The text describes the denominator as the 1047 students who completed baseline. Under 1047, the share is 17.29% and does not round to 17.4.

For the Discussion's 71%, the printed value is reproduced by the randomised arms (730 of 1033) and not by the entire-sample column (804 of 1141). The paper does not state which population the Discussion describes.

## Falsification Checks & Alternative Explanations

For each finding, the benign alternatives were rerun. The 528 denominator is contradicted by the table's own percentages, which reproduce on 514. The 1040 denominator for the 17.4% share is the sum of the two printed Table 3 group sizes and reproduces 17.4, so the rerun shows that the text's denominator of 1047 is the one in conflict. The 71% figure reproduces on the randomised arms, a population the paper does not rule out, so it is unsealed. No footnote explains any of the gaps. Table 3 footnote a concerns only the Bonferroni correction. The Methods state that participants had to provide ethnicity, and the Results state that 1047 "completed all baseline measures", so unanswered items are not the explanation the paper gives. For these reasons the gaps are recorded as findings and not as unanswered items.

The three REPRODUCED_CLEAN checks test the sex block with denominators taken from the entire-sample total (1141), the trait-focused n (519) and the active-control block sum (514). The table's own sums reproduce every printed percentage.

Table 5 p-values were recorded as unsealed. Footnote a says that a Bonferroni correction was applied, but it does not say which quantities it adjusts, and the test and df are not stated. When each printed CI is converted to a normal-approximation p, the printed p is larger than the CI-implied p for some rows and smaller for others. Examples are concern over mistakes in high-risk trait-focused students (printed .005; CI-implied about .009) and doubts about actions in low-risk trait-focused students (printed .392; CI-implied about .22). These do not reproduce under any single stated rule, so they are recorded as unsealed and not as findings.

For the abstract's p = .018, a Bonferroni correction does not explain the gap: footnote a says Table 5 is already corrected, and an uncorrected p would be smaller. The abstract also prints the depression CI in reversed order ("[5.19, 1.98]"), which does not change any value.

Table 4 F values were not tested. Their degrees of freedom are not printed and do not follow from the printed counts.

The threshold printed as ".0045%" in the Results equals 0.05 / 11 = 0.0045 as a proportion, or 0.45%. This looks like a unit error and is recorded as unsealed.

## Limitations & Scope of Verdict

The verdict covers the printed values in the PMC full-text XML. The participant flow figure was not read, so the 1047, 1040 and 1033 counts were compared using text and tables only. The trial protocol and the CONSORT checklist were not retrieved. The underlying data were not available, so no table value was checked against individual records. The headline claim, that the intervention reduced depression and anxiety in high-risk students, depends on mixed-model results whose degrees of freedom are not printed. The sealed findings concern counts and one percentage in the descriptive tables, and one p value in the abstract. The contrasts in Table 5 equal the differences of the Table 4 means, and both printed p values for anxiety are below .05, so the findings are rated as not affecting the headline.
