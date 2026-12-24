# Audit Report: Gut microbiome alterations in Alzheimer's disease.

- Work ID: `psyc-pmc5648830`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-017-13601-y`
- PMCID: `PMC5648830`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The source is the PMC JATS XML for PMC5648830, a 2017 Scientific Reports article (DOI 10.1038/s41598-017-13601-y) whose SHA-256 is recorded in `source_snapshot.json`. The study reports fecal gut microbiome composition, measured by 16S rRNA V4 sequencing, in 25 participants with dementia due to Alzheimer's disease and 25 control participants described in the Results as age- and sex-matched. The JATS metadata gives received 2017-06-21, accepted 2017-09-27, and published 2017-10-19. The article contains one table (Table 1, participant characteristics) and three figures. All values in this report are printed values taken from the JATS text or Table 1, derived values computed by the audit kernel or by hand from printed values, or none. No value was read from a figure image. The Methods describe a separate recruitment of 94 non-demented participants that is not the control group used in the diversity tests; the CSF subsection uses 40 participants, and nothing in this report depends on those groups.

## Audited Claims & Verbatim Quotes

The paper states that the Alzheimer's group had reduced microbiome richness and diversity compared with controls. Four printed t-test results support that statement in the Results section: ACE richness, Chao1 richness, the Shannon index, and Faith's phylogenetic diversity. Each is reported with 48 degrees of freedom, which is consistent with two groups of 25. The four source locators in `proof.json` carry the shortest verbatim phrase that the locator tool matched for each statistic (for example, the phrase reporting ACE, with DF = 48, t = 3.05 and p = 0.004). The Methods state that independent two-sample t-tests were used for normally distributed measures; that sentence is the methods quote for all four checks.

## Deterministic Forensic Verification

Rows run: 8. Rows sealed as checks: 4. Rows run and not sealed: 4.

Sealed checks (`nhst`, t distribution, df = 48, two-sided, printed p to three decimals):

- ACE: printed t = 3.05, printed p = 0.004. Recomputed two-sided p = 0.00372 (kernel interval 0.00367 to 0.00377). Verdict REPRODUCED_CLEAN.
- Chao1: printed t = 2.98, printed p = 0.004. Recomputed two-sided p = 0.00451 (interval 0.00445 to 0.00458). Verdict REPRODUCED_CLEAN.
- Shannon index: printed t = 2.44, printed p = 0.019. Recomputed two-sided p = 0.01843 (interval 0.01821 to 0.01866). Verdict REPRODUCED_CLEAN.
- Faith's PD: printed t = 2.59, printed p = 0.013. Recomputed two-sided p = 0.01267 (interval 0.01251 to 0.01283). Verdict REPRODUCED_CLEAN.

Rows run and not sealed:

- Table 1 sex (% female): printed counts 18/25 and 17/25, printed percentages 72% and 68%, which reproduce exactly from the counts (derived female-male splits are 18/7 and 17/8). The printed p of 0.785 did not reproduce. Fisher exact (two-sided) gives 1.0, uncorrected chi-square gives 0.758, and Yates-corrected chi-square gives 1.0. The paper does not name the categorical test, so this p-value mismatch is recorded here and was not sealed as a finding.
- Table 1 APOE epsilon-4 genotype: printed 5/25 (20%) and 18/25 (72%), both percentages reproduce. Fisher exact (two-sided) gives p = 0.00052, consistent with the printed p below 0.001. Not sealed because the paper does not name the categorical test, so no methods quote supports the check.
- Table 1 ethnicity: printed 24/25 and 23/25, p = 0.552. Uncorrected chi-square gives 0.55152, which matches the printed value. Fisher exact gives 1.0. Not sealed for the same reason; the match holds only under the uncorrected chi-square.
- Table 1 AD clinical dementia rating: printed categories 10, 9 and 6 sum to 25, equal to the AD group size, and the printed percentages 40%, 36% and 24% reproduce exactly from those counts. This is a count-sum reconciliation; it was run and not sealed to keep the sealed set to the four t-test checks.

Rows not run: the Table 1 age row (printed means and SDs, p = 0.346) because no t statistic is printed and the kernel test requires one; the Mann-Whitney result U = 227.0, p = 0.097 for the inverse Simpson index, because the nhst kernel does not take a U statistic; and the PERMANOVA F values, because no distance matrix, degrees of freedom or permutation count is printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for the four sealed checks: printed t and degrees of freedom, a recomputed two-sided p, and a comparison with the printed p at its rounding interval. Rounding bounds are derived, not assumed. For each statistic the kernel computes the p-value interval implied by the printed rounding of the t value (half a unit in the second decimal place of t), and the printed p is consistent when that interval overlaps the interval implied by the printed p (half a unit in the third decimal place).

Sensitivity to the tail assumption: the Results do not state whether the tests were one- or two-sided. The two-sided reading is the one that reproduces. Halving each recomputed two-sided p gives 0.00186 for ACE, 0.00226 for Chao1, 0.00922 for Shannon, and 0.00634 for PD. Those would print as 0.002, 0.002, 0.009 and 0.006, none of which matches the printed values. The one-sided alternative is therefore not the reading the printed numbers support.

Sensitivity to rounding: the Shannon and Chao1 checks sit close to the edge of their printed rounding bins. The Shannon recomputed p (0.01843) lies just below the printed bin boundary of 0.0185; the overlap is narrow and the check is consistent only because the t-value rounding interval reaches that boundary. The Chao1 recomputed p (0.00451) lies just above the upper edge of its printed bin, 0.0045, and the kernel finds consistency only because the t-value rounding interval (2.975 to 2.985) reaches below that edge. Both are near the threshold and are listed for that reason. The PD recomputed p (0.01267) lies inside its printed bin of 0.0125 to 0.0135 without a close boundary.

Counterfactual for the sex row: no tested test variant reproduces the printed p of 0.785, so this row is the only printed statistic in the Table 1 set that does not reproduce from the printed counts under the tests tried. The paper does not state which test was used, so the mismatch is recorded as a discrepancy, not a finding.

## Falsification Checks & Alternative Explanations

Alternative explanations for the four sealed checks: the tests may have been run on transformed or normalized values. The Methods name normalization only for the abundance comparisons (Metastats); whether the alpha-diversity values entering these t-tests were rarefied or transformed is not stated in the text read for this audit. The printed t and p values are internally consistent with a two-sided t-test on 48 degrees of freedom, but the paper does not state the normality assessment that led to choosing t-tests over Mann-Whitney tests; no normality test statistic is printed. A different degrees-of-freedom convention (Welch) would change the df, and no Welch df is printed, so the printed df of 48 is taken as stated.

Discrepancies not sealed as findings: the Table 1 sex p-value of 0.785 described above. The Table 1 APOE and ethnicity p-values reproduce under the tests tried, but their test is unnamed, so they were not sealed. No whole-row duplication or cloned value tuples were observed among the Table 1 rows run. No retraction, expression of concern or correction flags were raised by precheck (retracted_refs 0, external_checks 0).

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the four t-test statistics only. It is not a verdict about the study design, the sequencing pipeline, the PERMANOVA results, the Mann-Whitney result, the Metastats differential-abundance results, the correlation analysis with CSF biomarkers, or the supplementary tables and figures (Supplementary Table S1 through S4 and Supplementary Figures S1 through S5 were not examined; the audit read the article text and Table 1 only). No raw OTU table, participant-level data or distance matrix was available, so no statistic that depends on them was recomputed. Four of the eight rows run were sealed; the remaining four are reported above but not sealed. Nothing in this report asserts the cause of any difference or the intent of any author. The statements are limited to printed values and deterministic recomputations from them.
