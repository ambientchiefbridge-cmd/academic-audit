# Audit Report: Delayed microglial depletion after spinal cord injury reduces chronic inflammation and neurodegeneration in the brain and improves neurological recovery in male mice.

- Work ID: `psyc-pmc7545988`
- Track: `psych-behavior`
- DOI: `10.7150/thno.49199`
- PMCID: `PMC7545988`
- Journal: Theranostics

## Target Work & Canonical Source Anchors

- `pmc_pmc7545988` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7545988&retmode=xml` (SHA-256: `c1d55c02cece9ae485e4ba647a9ad1cf9d7815d328eea2851b119f613a7281b9`)

The target is a 2020 Theranostics article on delayed microglial depletion after thoracic spinal cord contusion in male C57BL/6 mice. Microglia were depleted with the CSF1R antagonist PLX5622, given either from three weeks before injury or from one day after injury, continuing through six weeks after injury, according to the Abstract. The paper reports flow cytometry of spinal cord immune cells, NanoString gene-expression profiling, locomotor scoring, cognitive and depression-like behavioral tests, and stereological counts of lesion volume and neuronal density. The only canonical source is the PMC JATS XML listed above, pinned by the SHA-256 digest in `source_snapshot.json`.

The precheck step found no JATS table elements, 12 figures, and nine candidate test expressions in the running text. It also recorded one supplementary file, which was not retrieved for this audit. Figure images were not used as a source for any value.

The Statistical analysis paragraph of the Methods names GraphPad Prism, two-way ANOVA with repeated measures followed by Sidak's post hoc test for BMS scores, one-way or two-way ANOVA followed by Tukey's post hoc test for other parametric data, and a Student t test for lesion volume. It states that p < 0.05 was treated as significant. The Results report F statistics with numerator and denominator degrees of freedom, together with p-values, for behavioral and cognitive outcomes.

## Audited Claims & Verbatim Quotes

Each statistic below was located with `desk.py quote` and stored as a `source_locator` in `proof.json`. The claim in each case is the statement in the Results that the reported test supports.

- Step sequencing in SCI mice after PLX treatment, Results with Figure 3 D-E: "F(1,30)=8.903, p= 0.0056".
- Hindpaw placement in SCI mice after PLX treatment, Figure 3 F-G: "F(1,29)=6.523, p= 0.0162".
- Novel object time at 24 h, SCI/Veh mice, Figure 4 B: "F(1,41)=8.929, p= 0.0047".
- Spontaneous alternation, sham groups and SCI/Veh mice, Figure 4 C: "F(1,40)=11.63, p= 0.0015".
- Sucrose consumption, SCI mice, Figure 4 E: "F(1,40)=7.795, p= 0.0080".
- Tail-suspension immobility, SCI mice, Figure 4 F: "F(1,41)=17.27, p= 0.0002".
- Tail-suspension immobility, SCI/PLX versus SCI/Veh, Figure 4 F: "F(1,41)=10.77, p= 0.0021".
- Forced-swim immobility, SCI/PLX versus SCI/Veh, Figure 4 G: "F(1,39)=4.606, p= 0.0381".

The Methods phrase used as the falsification anchor is "one-way or two-way ANOVA were performed followed by Tukey", located in the Statistical analysis paragraph. Two further Results statistics were not included as checks. The forced-swim statistic "F(1,39) = 115.6, p < 0.0001" carries an inequality rather than a point p-value, and the sucrose post-hoc value "F(1,40)=3.489, Tukey's multiple comparisons test, p= 0.0788" is a post-hoc comparison whose p-value is not the F-test p-value.

## Deterministic Forensic Verification

All eight checks use the kernel check type `nhst`. Each check takes the printed F statistic, numerator df1 = 1, the printed denominator df2, and the printed p-value, and recomputes the upper-tail probability of the F distribution. The comparison is made at the printed precision of four decimal places, with tails set to 2, the default used for this check. The Methods do not state a tail specification for these F tests.

The recomputed values below were calculated before the kernel run. The printed p-value is shown with the four-decimal interval that would round to it:

- F(1,30) = 8.903: recomputed p = 0.005614; printed 0.0056, admissible interval [0.00555, 0.00565]; consistent.
- F(1,29) = 6.523: recomputed p = 0.016165; printed 0.0162, interval [0.01615, 0.01625]; consistent.
- F(1,41) = 8.929: recomputed p = 0.004725; printed 0.0047, interval [0.00465, 0.00475]; consistent.
- F(1,40) = 11.63: recomputed p = 0.001495; printed 0.0015, interval [0.00145, 0.00155]; consistent.
- F(1,40) = 7.795: recomputed p = 0.007995; printed 0.0080, interval [0.00795, 0.00805]; consistent.
- F(1,41) = 17.27: recomputed p = 0.000161; printed 0.0002, interval [0.00015, 0.00025]; consistent. This printed value has one significant figure, so the interval is wide relative to the recomputed value.
- F(1,41) = 10.77: recomputed p = 0.002112; printed 0.0021, interval [0.00205, 0.00215]; consistent.
- F(1,39) = 4.606: recomputed p = 0.038140; printed 0.0381, interval [0.03805, 0.03815]; consistent.

No check returned a p-value outside its interval, and no printed significance decision changes under the recomputed values, since every printed p-value falls below 0.05 and every recomputed value does as well.

The printed F statistics carry three to four significant digits. Rounding each F statistic by half of its last printed unit changes the recomputed p-value by at most about 0.00001 in any row, with the largest change for F(1,39) = 4.606. For example, F(1,30) = 8.903 gives p between 0.005613 and 0.005615 across that rounding interval. The F-rounding effect is therefore far smaller than the four-decimal rounding of the printed p-value.

Values used in the checks were read from the running text of the Results. No value was read off a figure image, and no table value was used, since the JATS source contains no table elements.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check failed, so no counterfactual value is needed to reconcile a printed figure. The sensitivity question is how far a printed F statistic could move, within its rounding, before its recomputed p-value would leave the interval implied by the printed p-value. For the eight checks, the F-rounding effect is at most about 0.00001 in any row, which is far inside each p-value interval. The check is therefore insensitive to the last printed digit of the F statistics.

The sensitivity is larger for the one-significant-figure p-value in the F(1,41) = 17.27 row. There the printed p-value 0.0002 admits any recomputed value from 0.00015 to 0.00025, and the recomputed value of 0.000161 sits near the lower edge of that interval. The row therefore confirms only the order of magnitude of that p-value.

The checks depend on the degrees of freedom printed beside each F statistic. A different denominator df would change the recomputed p-value, so the check confirms the internal match between the printed F, df, and p, and does not confirm the df against the group sizes. That point is discussed under the falsification section.

## Falsification Checks & Alternative Explanations

The falsification anchor for each REPRODUCED_CLEAN check is the Methods phrase "one-way or two-way ANOVA were performed followed by Tukey". The F tests in the Results are consistent with that description. An alternative explanation is that some F tests came from a repeated-measures model with a different error term. Under that model the printed df would still be the basis of the p-value, so the match between printed F, df, and p would hold whenever the reported df is the one used. The check therefore confirms the arithmetic of the printed triple and does not identify which model generated it.

A second alternative concerns the degrees of freedom. The Methods list two behavioral cohorts, one for each contusion severity (60 and 70 kdyn), each with n = 10 (Sham/Veh), 15 (SCI/Veh), 10 (Sham/PLX), and 15 (SCI/PLX), a total of 50 animals per cohort. If all 50 animals in a cohort entered a two-way between-subjects ANOVA, the error df would be 46. The printed denominator df values for several behavioral tests are 39 to 41, which is smaller. This difference is recorded as a discrepancy that was not counted. The Results do not state the analysed N for each behavioral test, and an undisclosed exclusion or a different model could account for it. Because the brief excludes mismatches that disappear under an exclusion the paper does not disclose, it was not treated as a finding.

The checks do not test the group means, the standard errors, the post-hoc comparisons, the Tukey adjustments, or the Sidak adjustments. The Tukey-adjusted p-value of 0.0788 is listed in the Results and was excluded as described above.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to eight F-test p-values in the Results text. It does not mean that the group means, the sample sizes, the flow cytometry values, the NanoString expression values, the stereological counts, or the figure-based statistics were reproduced. Those values are in figures or in data that are not printed in the JATS source.

The supplementary file recorded by precheck was not retrieved. The figure legends were searched for test names only; the legends were not used to verify the exact model for each F test beyond the Methods description. The inequality statistic F(1,39) = 115.6 with p < 0.0001 was not checked. The Tukey post-hoc p-value of 0.0788 was not checked.

The degrees-of-freedom discrepancy noted above is not counted. This audit does not assess whether the animal numbers, the exclusions, or the statistical models are appropriate for the experimental questions, and it does not evaluate the biological interpretation of the results.
