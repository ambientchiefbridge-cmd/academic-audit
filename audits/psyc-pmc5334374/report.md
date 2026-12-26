# Psychology audit: psyc-pmc5334374

## Target Work & Canonical Source Anchors

- Article: Smith, Poehlmann, Li, Ratnaseelan and Veenema, "Age and sex differences in oxytocin and vasopressin V1a receptor binding densities in the rat brain: focus on the social decision-making network", Brain Structure and Function (2017), DOI 10.1007/s00429-016-1260-7, PMC5334374.
- Source used for every quotation and table value: `pmc_pmc5334374` (`jats_xml`), the full-text XML retrieved from PubMed Central. Table 1 is the flattened text table in that XML.
- Supplementary material: the electronic supplementary material (Supplementary Fig. 1, PPTX) was not retrieved. Its contents are not assessed in this audit.
- Values in this report are one of three kinds: printed (taken from Table 1 as printed), derived (computed from printed values with the stated formula), or read from a figure image (none were used). Each recomputed value below is labelled derived.

![Audit mechanism for the Table 1 F and p recomputation](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The statistical content audited is Table 1, which reports a two-way ANOVA (age by sex) for OTR and V1aR binding density in 64 brain regions. Each region has three cells, one per effect (age, sex and interaction), and each cell prints an F statistic with its degrees of freedom and a p value. The Statistics section states the test and the correction: "Two-way ANOVAs were used to test for age and sex differences in OTR and V1aR binding density in each brain region." It also states the correction: "The false discovery rate (FDR) procedure was used to correct for multiple comparisons." The Table 1 footnote states that significant effects are bolded under FDR thresholds of alpha below 0.020 for OTR and below 0.015 for V1aR.

The Results text makes three checkable statements. It states that age differences in OTR binding density were found in 25 of the 35 brain regions analyzed (verbatim: "Age differences in OTR binding density were found in 25 of the 35 brain regions analyzed"). It states that the effect-size difference between the sexes for OTR age effects is t (48) = -0.51; p = 0.61. It states the group sizes in the Coronal sectioning subsection (juvenile males n = 13, juvenile females n = 13, adult males n = 12, adult females n = 12). Each is assessed in the Deterministic Forensic Verification section.

The sixteen discrepancy quotations are the Table 1 row strings that carry the failing cells, for example the aAIP OTR row, which prints "F (1,41) = 7.80; p < 0.005" in the sex column. Each sealed check holds the full row quotation as its source locator, with the failing cell bound as the statistic and p value.

## Deterministic Forensic Verification

Every F cell in Table 1 was recomputed as the upper tail of the F distribution at the printed numerator and denominator degrees of freedom, using the same kernel (`nhst`, test type `f`) that the audit toolchain applies. The kernel compares the recomputed p with the printed p at the printed decimals, including the printed inequality. The statistic was also tested against its own rounding interval of half a unit in the last printed decimal. The Table 1 scan covered 64 rows by 3 effects, which is 192 F cells (derived from the printed row count). Of these, 176 reproduce at the printed decimals. Sixteen cells do not and are sealed as separate `nhst` checks, each marked `MINOR_NHST_DRIFT`, with no decision flip at the 0.05 level.

The sixteen sealed cells are listed below. Printed values come from Table 1. Recomputed values and rounding intervals are derived.

| Cell (region, receptor, effect) | Printed F (df) | Printed p | Recomputed p (derived) | Rounding interval of p (derived) | Severity tier |
|---|---|---|---|---|---|
| Sex effect, aAIP (OTR, Higher in adults and females) | 7.8 (1,41) | < 0.005 | 0.00790 | [0.00789, 0.00792] | Tier 2 |
| Age effect, Il (OTR, Higher in adults) | 7.54 (1,46) | < 0.001 | 0.00858 | [0.00856, 0.00860] | Tier 2 |
| Sex effect, Il (OTR, Higher in adults) | 0.01 (1,46) | = 0.99 | 0.92078 | [0.90306, 0.94393] | Tier 2 |
| Age effect, Pir (V1aR, Higher in adults) | 11.7 (1,44) | < 0.001 | 0.00136 | [0.00133, 0.00139] | Tier 3 |
| Sex effect, PRh (OTR, Higher in adults and females) | 7.8 (1,44) | < 0.001 | 0.00770 | [0.00769, 0.00772] | Tier 2 |
| Interaction effect, PRL (OTR, Higher in adults) | 0.01 (1,46) | = 0.99 | 0.92078 | [0.90306, 0.94393] | Tier 2 |
| Age effect, aAcbSh (V1aR, direction not printed) | 0.01 (1,39) | = 0.97 | 0.92086 | [0.90315, 0.94399] | Tier 2 |
| Sex effect, pAcbSh (OTR, direction not printed) | 0.01 (1,46) | = 0.99 | 0.92078 | [0.90306, 0.94393] | Tier 2 |
| Age effect, LSI (OTR, Higher in females) | 4.0 (1,46) | = 0.5 | 0.05142 | [0.05005, 0.05284] | Tier 2 |
| Sex effect, BNSTlp (V1aR, direction not printed) | 5.42 (1,43) | = 0.03 | 0.02468 | [0.02462, 0.02474] | Tier 3 |
| Age effect, BNSTmp (V1aR, direction not printed) | 0.55 (1,43) | = 0.47 | 0.46235 | [0.46033, 0.46438] | Tier 3 |
| Sex effect, BNSTmp (V1aR, direction not printed) | 0.01 (1,43) | = 0.98 | 0.92081 | [0.90309, 0.94396] | Tier 2 |
| Age effect, BLA (OTR, Higher in juveniles) | 7.99 (1,45) | < 0.005 | 0.00699 | [0.00698, 0.00701] | Tier 3 |
| Age effect, CeA (OTR, direction not printed) | 0.01 (1,46) | = 0.96 | 0.92078 | [0.90306, 0.94393] | Tier 2 |
| Interaction effect, LH (OTR, direction not printed) | 0.01 (1,41) | = 0.99 | 0.92083 | [0.90312, 0.94397] | Tier 2 |
| Interaction effect, VMH (OTR, Higher in adult males) | 12.2 (1,46) | < 0.001 | 0.00107 | [0.00105, 0.00109] | Tier 3 |

For each failing cell the printed p is either a bound (p < 0.001 or p < 0.005) that the recomputed value exceeds, or a point value that lies outside the rounding interval of its F. In the bound cells, the recomputed p is above the printed bound in every case, and the rounding interval of the statistic does not reach the bound. In the point cells, the printed value and the recomputed value fall on the same side of 0.05 in every case, so no significance decision changes.

The Results sentence t (48) = -0.51; p = 0.61 reproduces: the recomputed two-sided p is 0.6124 (derived), which rounds to the printed 0.61. The group-size sentence reproduces: 13 + 13 + 12 + 12 = 50 (derived), and 50 minus 4 gives the error degrees of freedom of 46 printed for the full-sample rows, such as F (1,46). Lower printed denominator degrees of freedom in other rows are consistent with region-level missing data, which the article does not state, so those rows are not treated as discrepancies.

The Results claim of 25 of 35 regions with OTR age differences reproduces. The Table 1 footnote prints the thresholds that the FDR procedure produced: alpha below 0.020 for OTR and below 0.015 for V1aR. Counting the OTR rows whose recomputed age-effect p is below 0.020 gives exactly 25 of 35 (derived). This is a hand count and is not sealed, because no kernel mode tests a count of significant rows. How the two thresholds were derived cannot be checked: the article cites Hochberg and Benjamini (1990) without stating the variant.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the chain used for each cell: printed F and df, then the recomputed upper-tail p, then the rounding interval of the statistic, then the comparison with the printed p. No step uses a figure image.

Sensitivity to the denominator degrees of freedom was tested for the six bound cells. For F = 7.80 (aAIP sex, p < 0.005; PRh sex, p < 0.001) and for F = 7.54 (Il age, p < 0.001), the upper tail at infinite denominator degrees of freedom is 0.0052 to 0.0060 (derived, evaluated at the upper rounding limit of F), which is above the printed bound at every finite df2. These three bounds cannot be reconciled by any denominator degrees of freedom. For the other three bounds the denominator df2 needed to reach the bound is larger than the df2 the design allows. The article's sample is 50 rats in four groups (derived from the printed group sizes), so the error degrees of freedom cannot exceed 46 (derived). The Pir age cell (F = 11.7, p < 0.001) would need df2 of at least 74, the VMH interaction cell (F = 12.2, p < 0.001) would need at least 50, and the BLA age cell (F = 7.99, p < 0.005) would need at least 306 (each derived at the upper rounding limit of F). Printed df2 values are 44, 46 and 45 respectively.

Sensitivity to the correction was tested. A multiple-testing correction raises a p-value and cannot lower it, so no correction can reconcile a printed upper bound below the unadjusted p. For the point-value cells, where the printed p is higher than the unadjusted p, an FDR adjustment could in principle raise the printed value. The column-wide count argues against that reading: 176 of 192 printed cells equal the unadjusted p at the printed decimals, so the column as a whole is unadjusted, and the 16 exceptions are not explained by a column-wide correction.

Sensitivity to the statistic was tested with the printed rounding. Across the rounding interval of each F, every printed p lies outside the recomputed interval in all 16 cells, so no rounding of the statistic reconciles any of them. Sensitivity to the test type was also considered. Type I and Type III sums of squares can change an F value in unbalanced designs, but both the F and the p are printed in the same cell, so a choice of sums of squares cannot make a printed F and its printed p disagree with each other.

Sensitivity to the paper's own significance thresholds was tested. Each of the 16 cells was compared with 0.020 (OTR) or 0.015 (V1aR), using both the printed and the recomputed p. Every cell stays on the same side. The aAIP sex, Il age, PRh sex, BLA age and VMH interaction cells are below 0.020 either way, the Pir age cell is below 0.015 either way, and the BNSTlp sex cell (0.02468 against the printed 0.03) is above 0.015 either way. The remaining nine cells are above their thresholds either way.

## Falsification Checks & Alternative Explanations

Each sealed check was run under the benign alternatives the article does not rule out. The alternatives tested were: a different denominator degrees of freedom (the printed value is used; the bound cells cannot be reconciled with a df2 that the design allows, as shown above); an FDR correction (which can only raise p, so it cannot explain the bound cells, and the column-wide count shows the printed column is unadjusted); a one-sided test (F tests from a two-way ANOVA are upper-tailed, so no tail convention applies); a different sum-of-squares type (both F and p are printed in the same cell, so the internal disagreement is not affected); a floor on very small statistics (seven cells print F = 0.01 with p from 0.96 to 0.99, which would fit F values below 0.005 shown as 0.01, but the article states no such rule, and an F below 0.005 rounds to 0.00); and a transcription error in the statistic rather than the p value (either way the cell is internally inconsistent, and each is reported as a discrepancy).

The sealed `nhst` checks carry the methods quotation from the Statistics section as the required falsification field. Neither the model-adjustment nor the tail alternatives rescue any sealed cell, so no cell was cleared.

No rerun was performed under an alternative that changes the printed statistic itself, such as a different outcome transformation, because the article does not describe one. The region-level df2 values are consistent with missing data, and the article does not state how missing regions were handled, so the df2 values are used as printed.

## Limitations & Scope of Verdict

This verdict covers the internal consistency of printed F statistics, df and p values in Table 1, and the three Results statements named above. It does not assess the biological interpretation, the choice of brain regions, the tracer or autoradiography method, or the animal-handling procedures. No raw autoradiography densities were available, so the group means and standard errors in the figures were not tested. The supplementary PPTX (Supplementary Fig. 1) was not retrieved and is not assessed.

Sixteen discrepancies are sealed as `nhst` checks. None changes a decision at the 0.05 level or at the thresholds the paper prints for OTR and V1aR, and the count of 25 regions stated in the Results is unchanged. The headline impact is therefore recorded as absent for every cell and overall.

The derivation of the FDR thresholds is outside what a deterministic check can settle, because the variant is not stated. The report records the printed values, the recomputed values and the difference between them.