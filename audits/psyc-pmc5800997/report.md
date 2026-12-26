# Audit Report: Dentate network activity is necessary for spatial working memory by supporting CA3 sharp-wave ripple generation and prospective firing of CA3 neurons.

- Work ID: `psyc-pmc5800997`
- Track: `psych-behavior`
- DOI: `10.1038/s41593-017-0061-5`
- PMCID: `PMC5800997`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

The paper reports dentate gyrus lesion experiments in rats performing an 8-arm radial-maze working-memory task, together with recordings of CA3 sharp-wave ripples (SWRs) and CA3 place-cell firing. The statistics checked here are the printed t and F tests in the Results and the figure legends (Figures 1, 3 to 7). The audited source is the JATS XML of the article:

- `pmc_pmc5800997` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5800997&retmode=xml` (SHA-256: `69d4777be1ad2133ca976cc19d4b5797010c00f2da3dede10acc8ee180fc4833`)

The supplementary information (Supplementary Figures 1 to 10 and Supplementary Table 1) was not retrieved, so no value that appears only there is tested. The figures were not read for counts, and only one of the Mann-Whitney U and Z triples in the text was sealed (see the falsification section).

## Audited Claims & Verbatim Quotes

The central behavioral claim is quoted as: "F(1,70) = 16.07, P = 1.3 x 10-3" for the percentage of correct arm choices in the lesioned and control rats (Fig. 1b). The same statistic appears in the Figure 1 legend with "P = 0.0013". The reward-related SWR claim is quoted as "reward vs immobility before: t(16) = 4.00, P = 0.0020; reward vs immobility after: t(16) = 5.10, P = 2.2 x 10-4, paired t tests". The lMF ripple-rate claim is quoted as "F(2,57) = 0.42, P = 0.42, ANOVA". The 20-50 Hz power claim is quoted as "control vs hMF, U = 288, Z = 2.49, P = 0.26". The figure-legend claims are quoted for Figure 7d, 7e and 7g, with "F(1,228) = 6.04, P = 0.016, repeated-measures ANOVA", "F(1,228) = 4.64, P = 0.034, repeated-measures ANOVA" and "control, t(38) = 2.15, P = 0.0077, two-sided paired t test".

The Methods state the tests: "Two-sample comparisons were performed by two-sided t test or, if the data did not meet the assumptions of the t test, were analyzed with the nonparametric two-sided Mann-Whitney U-test. Multiple group comparisons of normalized ripple rates were assessed using a repeated-measures ANOVA, followed by Scheffe test when necessary." The quoted claims in the bundle are the same numbers as printed in the source. Where a range or sign contains an en dash, the quote tool prints a hyphen; no bound value depends on that.

## Deterministic Forensic Verification

Statistics were recomputed from the printed statistic and degrees of freedom with two-sided tails for t tests (as the Methods state), the omnibus F distribution for F tests, and the rounding of each printed value taken into account. Duplicate sentences in the Results and legends were counted once. Seven mismatches are sealed: one as DECISION_P_MISMATCH and six as MINOR_NHST_DRIFT. The decision mismatch is the Mann-Whitney comparison of control and hMF sites for 20-50 Hz power: Z = 2.49 gives a two-sided P of 0.0128, or 0.0255 after Bonferroni correction for the two printed comparisons, against the printed 0.26. The six others keep their side of 0.05. The Figure 1 legend gives the F(1,70) = 16.07 statistic with P = 0.0013, a non-exponent form of the value printed in the Results as 1.3 x 10-3. The six are: F(1,70) = 16.07 (printed P 0.0013, recomputed 0.00015); F(1,70) = 6.55 (printed 0.023, recomputed 0.0127); F(2,57) = 0.42 (printed 0.42, recomputed 0.659); F(1,228) = 6.04 (printed 0.016, recomputed 0.0147); F(1,228) = 4.64 (printed 0.034, recomputed 0.0323); and the Figure 7g legend t(38) = 2.15 (printed 0.0077, recomputed 0.0380, the same as the Results value for the same statistic).

Four clean statistics were sealed as REPRODUCED_CLEAN: t(20) = 2.80 (printed 0.011, lMF sites on correct trials), t(21) = 0.97 (0.34), t(59) = 2.60 (0.012) and t(38) = 2.15 (0.038, Results). All other printed t and F statistics with a P value were recomputed by hand and reproduce within rounding, including t(16) = 2.13 (0.049), t(16) = 0.92 (0.37), t(38) = 3.57 (9.8 x 10-4), t(16) = 4.99 (1.3 x 10-4), t(20) = 0.31 (0.76), F(2,48) = 13.07 (2.9 x 10-5), F(2,57) = 0.67 (0.52), t(38) = 5.09 (1.0 x 10-5) and t(21) = 0.57 (0.57). Repeats of the same statistic in the Results and legends were counted once.

Counts: the text and legends contain 51 printed t and F entries with P values. Ten print "P < 10" and cannot be tested. The remaining 41 entries are 35 distinct statistic-and-P pairs, because six repeat a pair already listed. Ten distinct pairs were sealed (six mismatches and four clean statistics), and the Mann-Whitney row makes eleven checks. Three further pairs that differ from the unadjusted P, t(16) = 4.00, t(16) = 5.10 and t(16) = 8.91, are listed as unsealed. The other 22 were recomputed by hand and reproduce within rounding. The Mann-Whitney rows are listed in the falsification section.

Benign alternatives were rerun before sealing each FINDING, as required. For F(1,70), 14 error degrees of freedom (16 rats minus 2) reproduces both printed P values (0.0013 and 0.0227). For F(1,228) rows, 76 degrees of freedom (2 x 38, from 39 cells) reproduces both printed P values (0.0163 and 0.0344). Neither alternative clears the rows at the printed df, so they are sealed. For t(16) = 4.00 and t(16) = 5.10, the two comparisons of reward with immobility, doubling the P gives 0.00204 to 0.00209 and 2.12e-4 to 2.16e-4. Both ranges overlap the rounding windows of the printed values (0.00195 to 0.00205 and 2.15e-4 to 2.25e-4). A two-comparison correction that the paper does not state would therefore reproduce both rows, so neither is sealed. For F(2,57) = 0.42, no error df can give P = 0.42, because the P for an F of 0.42 with 2 numerator df is at least 0.657.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single change that reconciles the two F(1,70) rows: replacing the printed error degrees of freedom (70) with 14 reproduces both printed P values. The same mechanism applied to the F(1,228) rows requires 76 degrees of freedom. For the Figure 7g legend row, the Results text prints P = 0.038 for the same t and df, which reproduces. The sensitivity to the degrees of freedom is shown in the counterfactual summary of each sealed check.

For the Mann-Whitney row, a printed P of 0.026 would match Z = 2.49 with correction for two comparisons. The printed U of 288 is consistent with that Z: read as a rank sum for 17 and 10 tetrodes, it has an expected value of 238 and a standard deviation of 19.9, which gives Z = 2.49 with a continuity correction. At 0.026 the hMF sites would differ from control sites at the paper's 0.05 level. The paper's stated result concerns the lMF sites, and that comparison stays below 0.05.

## Falsification Checks & Alternative Explanations

The Methods state two-sided t tests, a repeated-measures ANOVA with Scheffe post hoc tests, and Mann-Whitney tests with posthoc Bonferroni corrections for group comparisons of firing properties. The model adjustment for each sealed row was checked against these statements: the t tests are unadjusted, the omnibus F tests are unadjusted, and no correction is stated for the paired t tests. For the Mann-Whitney row, three groups allow at most three pairs, and a factor of three gives 0.038, so no possible Bonferroni factor gives 0.26. Alternative explanations for the mismatches are therefore a different error df (for the F rows, 14 and 76 df reproduce the printed values), a correction that the paper does not describe (for the unsealed t(16) = 4.00 and 5.10 rows), or a transcription error in the printed P or statistic. The printed sample sizes give 14 error df (16 rats minus 2) and 76 error df (2 x (39 cells minus 1)), which are the values that reproduce the printed P values.

Inconclusive items, not sealed:

- Mann-Whitney U, Z and P triples other than the sealed row. U = 443.5, Z = 3.70, P = 4.2 x 10-4 and U = 250.5, Z = 0.61, P > 0.99 are close to the normal approximation with a factor of two, and the SWR-rate rows (Z = 3.71 and Z = 1.18) are close to it without a factor. U = 431, Z = 3.28 gives 0.00104, or 0.0021 with a factor of two, against the printed 2.0 x 10-4. No factor of one or more reproduces that value, but it is printed in scientific notation and cannot be bound. It stays below 0.05.
- t(16) = 8.91, P = 5.8 x 10-8 (recomputed 1.33 x 10-7). The kernel cannot bind a scientific-notation P to a printed token, so the row is listed here and not sealed. It keeps its side of 0.05.
- t(16) = 4.00, P = 0.0020 (unadjusted 0.00103) and t(16) = 5.10, P = 2.2 x 10-4 (unadjusted 1.07 x 10-4). Both are reproduced by an unstated two-comparison correction, as shown above.
- F(4,136), F(4,28), F(4,64) and F(4,76) rows printed as "P < 10" have a missing exponent, so their P values cannot be tested. Two rows with printed P values (F(4,28) = 1.1, P = 0.38; F(4,64) = 2.4, P = 0.062) reproduce within rounding.
- Inequality claims ("P < 0.01") for reward vs all other behavior and for LFP coherence have no printed statistic and cannot be recomputed.
- The supplementary figures and table are cited for several claims and were not retrieved.

## Limitations & Scope of Verdict

The verdict covers the printed t and F statistics in the Results text and figure legends of the JATS XML version of the article. It does not cover the supplementary information, the figure images, the raw recordings or the behavioral data, none of which was available for this audit. The findings concern printed P values and their degrees of freedom. They do not state which value the authors intended, and they do not establish any effect on the biological conclusions. The other Mann-Whitney rows are not sealed for the reasons given above. The FINDING_CONFIRMED verdict rests on one sealed DECISION_P_MISMATCH and six sealed MINOR_NHST_DRIFT checks. The decision mismatch concerns a secondary comparison, so the headline impact is recorded as not affecting the headline results.
