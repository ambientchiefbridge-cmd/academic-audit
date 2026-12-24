# Audit Report: Gut microbiome alterations in Alzheimer's disease.

- Work ID: `psyc-pmc5648830`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-017-13601-y`
- PMCID: `PMC5648830`
- Journal: Scientific reports

Correction (2026-12-23): this audit was first published as reproducing cleanly; it now records one confirmed discrepancy. The p-value printed for sex in Table 1 (0.785) does not follow from the counts printed in the same row. The first version noted the mismatch in its text but did not seal it, because the paper does not name the test. That was a mistake: the verification kernel tries all three standard tests for a two-by-two table, and none gives the printed value. Four Table 1 rows that were run but left unsealed are now sealed as well. The four diversity t-tests are unchanged.

## Target Work & Canonical Source Anchors

The source is the PMC JATS XML for PMC5648830, a 2017 Scientific Reports article (DOI 10.1038/s41598-017-13601-y) whose SHA-256 is recorded in `source_snapshot.json`. The study reports fecal gut microbiome composition, measured by 16S rRNA V4 sequencing, in 25 participants with dementia due to Alzheimer's disease and 25 control participants described in the Results as age- and sex-matched. The JATS metadata gives received 2017-06-21, accepted 2017-09-27, and published 2017-10-19. The article contains one table (Table 1, participant characteristics) and three figures. All values in this report are printed values taken from the JATS text or Table 1, derived values computed by the audit kernel or by hand from printed values, or none. No value was read from a figure image. The Methods describe a separate recruitment of 94 non-demented participants that is not the control group used in the diversity tests; the CSF subsection uses 40 participants, and nothing in this report depends on those groups.

## Audited Claims & Verbatim Quotes

The paper states that the Alzheimer's group had reduced microbiome richness and diversity compared with controls. Four printed t-test results support that statement in the Results section: ACE richness, Chao1 richness, the Shannon index, and Faith's phylogenetic diversity. Each is reported with 48 degrees of freedom, which is consistent with two groups of 25. The source locators for these four checks in `proof.json` carry the shortest verbatim phrase that the locator tool matched for each statistic (for example, the phrase reporting ACE, with DF = 48, t = 3.05 and p = 0.004). The Methods state that independent two-sample t-tests were used for normally distributed measures; that sentence is the methods quote for those four checks.

Table 1 compares the two groups on participant characteristics. The sex row prints 72% (18/25) female in the Control group, 68% (17/25) in the AD group, and p = 0.785. The Results state that the groups "did not differ with respect to age, sex, ethnicity, BMI, or diabetes status". Five categorical rows of this table are sealed: sex, ethnicity, APOE genotype, diabetes and clinical dementia rating.

## Deterministic Forensic Verification

Nine checks were run and all nine are sealed: eight reproduce and one does not.

Confirmed discrepancy (`contingency`):

- Table 1 sex: 18 of 25 and 17 of 25 are female, so 7 and 8 are male. Both percentages reproduce. The printed p is 0.785. Uncorrected chi-square gives 0.75762, Yates-corrected chi-square gives 1.0 and two-sided Fisher exact gives 1.0. None rounds to 0.785, and the kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY whether it is given the uncorrected chi-square or no named test. Impact: does not affect the headline. Severity: tier 2, table arithmetic.

Clean checks (`nhst`, t distribution, df = 48, two-sided, printed p to three decimals):

- ACE: printed t = 3.05, printed p = 0.004. Recomputed two-sided p = 0.00372 (kernel interval 0.00367 to 0.00377). Verdict REPRODUCED_CLEAN.
- Chao1: printed t = 2.98, printed p = 0.004. Recomputed two-sided p = 0.00451 (interval 0.00445 to 0.00458). Verdict REPRODUCED_CLEAN.
- Shannon index: printed t = 2.44, printed p = 0.019. Recomputed two-sided p = 0.01843 (interval 0.01821 to 0.01866). Verdict REPRODUCED_CLEAN.
- Faith's PD: printed t = 2.59, printed p = 0.013. Recomputed two-sided p = 0.01267 (interval 0.01251 to 0.01283). Verdict REPRODUCED_CLEAN.

Clean checks (`contingency`, Table 1):

- Ethnicity: 24/25 and 23/25, printed p = 0.552. Uncorrected chi-square gives 0.55152, which matches. Yates and Fisher both give 1.0.
- APOE epsilon-4 genotype: 5/25 (20%) and 18/25 (72%), printed p below 0.001. Uncorrected chi-square gives 0.00023 and Fisher exact gives 0.00052.
- Diabetes diagnosis: 2/25 in both groups, printed p = 1.000. All three tests give 1.0.
- AD clinical dementia rating: 10, 9 and 6 sum to 25, and the percentages 40%, 36% and 24% reproduce.

Results without a sealed check were compared by hand where the printed numbers allow it. The Mann-Whitney result U = 227.0 gives p = 0.0971 by the normal approximation, matching the printed 0.097. Pooled t-tests from the printed means and SDs give 0.344 for age (printed 0.346), 0.158 for the MIND diet score (printed 0.160) and 0.474 for the Bristol stool score (printed 0.561). Each printed value lies inside the range that rounding of the means and SDs allows; for the Bristol score that range is wide, 0.325 to 0.644. BMI is printed as medians, and the PERMANOVA F values come without a distance matrix, degrees of freedom or a permutation count, so neither was recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two recomputation paths: printed t and degrees of freedom to a two-sided p for the diversity tests, and printed counts to a p-value for the sex row. Each result is compared with the printed p at its rounding interval. Rounding bounds are derived, not assumed. For each statistic the kernel computes the p-value interval implied by the printed rounding of the t value (half a unit in the second decimal place of t), and the printed p is consistent when that interval overlaps the interval implied by the printed p (half a unit in the third decimal place).

Sensitivity to the tail assumption: the Results do not state whether the tests were one- or two-sided. The two-sided reading is the one that reproduces. Halving each recomputed two-sided p gives 0.00186 for ACE, 0.00226 for Chao1, 0.00922 for Shannon, and 0.00634 for PD. Those would print as 0.002, 0.002, 0.009 and 0.006, none of which matches the printed values. The one-sided alternative is therefore not the reading the printed numbers support.

Sensitivity to rounding: the Shannon and Chao1 checks sit close to the edge of their printed rounding bins. The Shannon recomputed p (0.01843) lies just below the printed bin boundary of 0.0185; the overlap is narrow and the check is consistent only because the t-value rounding interval reaches that boundary. The Chao1 recomputed p (0.00451) lies just above the upper edge of its printed bin, 0.0045, and the kernel finds consistency only because the t-value rounding interval (2.975 to 2.985) reaches below that edge. Both are near the threshold and are listed for that reason. The PD recomputed p (0.01267) lies inside its printed bin of 0.0125 to 0.0135 without a close boundary.

Counterfactual for the sex row: the printed 0.785 and the recomputed 0.758 contain the same digits with the last two exchanged. A transposition is therefore the likely explanation, although the paper alone cannot confirm it. Replacing 0.785 with 0.758 makes the row reproduce with no other change. The difference has no effect on the reading of the row, since every candidate p-value is far above 0.05.

## Falsification Checks & Alternative Explanations

Alternative explanations for the sex row: the paper does not name the test used for categorical rows, so a different test was considered. The ethnicity row in the same column matches only the uncorrected chi-square, which points to that test for the table. Other tests were also computed by hand from the sex counts: the likelihood-ratio chi-square gives 0.758, a t-test on the 0/1 values gives 0.763, Barnard's test gives 0.855, Boschloo's test gives 0.888 and the mid-p Fisher test gives 0.885. The groups were matched one to one, so McNemar's test was considered too. The counts fix the difference between discordant pairs at one, and no possible number of such pairs gives 0.785 (13 pairs give 0.782 and 15 give 0.796); the exact version gives 1.0. Missing data do not explain the value, because the row prints 25 as the denominator for both groups.

Alternative explanations for the four t-tests: the tests may have been run on transformed or normalized values. The Methods name normalization only for the abundance comparisons (Metastats); whether the alpha-diversity values entering these t-tests were rarefied or transformed is not stated in the text read for this audit. The printed t and p values are internally consistent with a two-sided t-test on 48 degrees of freedom, but the paper does not state the normality assessment that led to choosing t-tests over Mann-Whitney tests; no normality test statistic is printed. A different degrees-of-freedom convention (Welch) would change the df, and no Welch df is printed, so the printed df of 48 is taken as stated.

No whole-row duplication or cloned value tuples were observed among the Table 1 rows run. No retraction, expression of concern or correction flags for this article were raised by precheck. The lookup for retracted works in its reference list did not complete, so the references were not checked.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, and it rests on one p-value in a table of participant characteristics. The four t-tests that support the paper's diversity claim reproduce, and the statement that the groups did not differ by sex still holds. The use of the uncorrected chi-square is inferred from the ethnicity row, not stated by the authors, but the mismatch does not depend on that choice. It is not a verdict about the study design, the sequencing pipeline, the PERMANOVA results, the Metastats differential-abundance results, the correlation analysis with CSF biomarkers, or the supplementary tables and figures (Supplementary Table S1 through S4 and Supplementary Figures S1 through S5 were not examined; the audit read the article text and Table 1 only). No raw OTU table, participant-level data or distance matrix was available, so no statistic that depends on them was recomputed. The original records behind Table 1 were not available, so the source of the printed 0.785 cannot be established. Nothing in this report asserts the cause of any difference or the intent of any author. The statements are limited to printed values and deterministic recomputations from them.
