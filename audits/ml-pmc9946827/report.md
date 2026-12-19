# Audit Report: Newly identified sex chromosomes in the Sphagnum (peat moss) genome alter carbon sequestration and ecosystem dynamics.

- Work ID: `ml-pmc9946827`
- Track: `ml-compbio`
- DOI: `10.1038/s41477-022-01333-5`
- PMCID: `PMC9946827`
- Journal: Nature plants

## Target Work & Canonical Source Anchors

The target is the Nature Plants article on newly identified sex chromosomes in the Sphagnum genome, published 2023-02-06 (received 2022-03-28, accepted 2022-12-13). The only canonical source used is the PMC JATS XML, `pmc_pmc9946827`, with SHA-256 `1888489d13d843a02ec786c0ce99eab8402b1cb22bce56b0a04e1e896f272dac`, as recorded in `source_snapshot.json`. Precheck found zero printed tables, eight figures, zero retracted references, zero NCT identifiers, and no prior-scrutiny notice. Precheck also listed supplementary material, but no supplementary table was opened or used in any check.

The statistics audited come from the results text on sex-by-environment effects in the QTL analysis of relative growth under control, acidic, and alkaline conditions. Sample counts (16 females, 12 males, n = 28) are also printed in the text and were used only in an arithmetic reconciliation.

## Audited Claims & Verbatim Quotes

Six printed inferential statistics were audited. Each quote below was extracted with `desk.py quote` and is the `verbatim_quote` of the matching check in `proof.json`.

1. chr. 10 male model: "model test of fit F (1,155) = 23.885, P < 0.001"
2. chr. 7 male model: "model test of fit F (1,155) = 13.21, P < 0.001"
3. Female model at chr. 10: "chr. 10 F (2,110) = 14.71, P < 0.001"
4. Sex-by-genotype-by-environment interaction at chr. 10: "t = 2.462, d.f. = 131.55, P < 0.05"
5. Sex-by-genotype-by-environment interaction at chr. 7: "t = 2.095, d.f. = 131.75, P < 0.05"
6. Sex difference in growth: "Kruskal-Wallis test; chi-square value 0.80; d.f. = 1, P > 0.05"

The text prints the statistic F (2,110) = 14.71 with P < 0.001 twice, once for chr. 10 and once for chr. 7. Both occurrences carry the same df and the same value. The statistic is audited once (check 3), and the repeated occurrence is discussed under falsification below.

## Deterministic Forensic Verification

Rows run: six `nhst` rows, one per distinct printed statistic. Rows sealed: six, subject to the final `routine.py verify` result reported with this bundle. Every printed value (statistic, df, and printed P bound) was read from the text. Every recomputed p value below is derived with SciPy 1.18.1 from the printed statistic and df. No values were read from a figure image.

- Check 1, F(1,155) = 23.885: recomputed p = 2.530e-06 (rounding bound for the printed statistic to 3 decimals: 2.529e-06 to 2.531e-06). Printed P < 0.001 is consistent.
- Check 2, F(1,155) = 13.21: recomputed p = 3.783e-04 (bound for +/- 0.005 on the printed statistic: 3.773e-04 to 3.792e-04). Printed P < 0.001 is consistent.
- Check 3, F(2,110) = 14.71: recomputed p = 2.181e-06 (bound: 2.173e-06 to 2.190e-06). Printed P < 0.001 is consistent.
- Check 4, t = 2.462, df = 131.55: recomputed two-tailed p = 0.01511 (bound: 0.01509 to 0.01513). Printed P < 0.05 is consistent.
- Check 5, t = 2.095, df = 131.75: recomputed two-tailed p = 0.03809 (bound: 0.03804 to 0.03813). Printed P < 0.05 is consistent.
- Check 6, chi-square = 0.80, df = 1: recomputed p = 0.3711 (bound: 0.3696 to 0.3726). Printed P > 0.05 is consistent.

Sample-count reconciliation, recomputed and not counted as a check: 16 females plus 12 males equals the printed n = 28. No row missed its rounding bound, and none sits near the 0.05 or 0.001 threshold. The nearest value to a threshold is check 5, whose p = 0.038 is about 0.012 below 0.05 at the printed statistic. These checks confirm the printed inequality on each p value; no exact printed p value was available to compare.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the QTL scan through the interaction tests and the sex-specific model fits to the printed P thresholds. The sensitivity values below are derived from the same kernel quantities. For the two-tailed t tests with the printed df, a p value reaches 0.05 at |t| = 1.978, so checks 4 and 5 would change decision only if the printed statistic fell below 1.978. Both printed statistics are above that value by more than 0.08. For the male F tests, p reaches 0.001 at F = 11.252 on (1,155) df, so check 2 would have needed F below 11.252 to fail its printed P < 0.001 bound, and its printed value is 13.21. The printed F = 23.885 in check 1 is well above that value. For check 3, p reaches 0.001 at F = 7.360 on (2,110) df, and the printed value is 14.71. For the chi-square in check 6, p reaches 0.05 at chi-square = 3.841 on 1 df, so the printed 0.80 would have needed to exceed 3.841 to change the printed P > 0.05 decision. No counterfactual summary is claimed beyond these derived thresholds.

## Falsification Checks & Alternative Explanations

Benign alternatives were rerun before sealing. For checks 4 and 5, a one-tailed reading halves each p value to 0.00756 and 0.01904, which still satisfies the printed P < 0.05 bound. The paper does not state whether the tests are one- or two-tailed, so the two-tailed reading is used in the proof. Using integer df of 131 or 132 in place of the printed non-integer df changes the check 5 p value only in the fourth decimal (0.03810 and 0.03808), and the decision is unchanged. The printed non-integer df (131.55, 131.75) is retained in the proof.

The statistic F(2,110) = 14.71 is printed for chr. 10 and for chr. 7 with identical df, value, and P bound. This is a repeated value tuple in the text. It is not a duplicated table row, and it is not counted as a second check or a finding. It is listed here as a discrepancy only, and the paper does not say whether the two female models share a fit.

Checks 1 and 2 cannot be tested for a sample-size mismatch because the number of males entering the sex-specific model is not printed in the text, so the df2 = 155 value could not be reconciled against an n. The Wilcoxon rank-sum tests in the same paragraph are reported only as P > 0.05 with no statistic printed, so they cannot be recomputed and are not counted. The chi-square test for sex is labelled Kruskal-Wallis, and the recomputed value uses the chi-square reference distribution with df = 1 as printed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the six printed inferential statistics in the results text. It does not assess the genome assemblies, the synteny and BUSCO figures, the phylogenetic and divergence-time analyses, the gene-expression and co-expression analyses, the PCR sex assay, or the selection tests, because those sections report no printed statistic that the kernel could recompute from text. Figures were not read, and no supplementary table was used. The QTL permutation thresholds and the mixed linear model random-effect structure are described in the methods but were not re-fitted. Each nhst check tests a printed inequality (P < 0.001, P < 0.05, or P > 0.05) rather than an exact printed p value, so each check establishes only the side of the stated threshold on which the recomputed p value falls.
