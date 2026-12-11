# Audit Report: Flexible Reconfigurations of Brain Networks During Decisions With Predefined Versus Self-Generated Options

- Work ID: `psyc-pmc12432990`
- Track: `psych-behavior`
- DOI: `10.1002/hbm.70351`
- PMCID: `PMC12432990`
- Journal: Human brain mapping (2025)

## Target Work & Canonical Source Anchors

The target is a functional MRI study of whole-brain network partitions across four task states: rest, externally motivated choice (EMC), internally motivated choice (IMC), and a self-generated fixed (SF) condition. The canonical source is the PMC JATS XML record listed below. The record contains seven figures, two supplement references, and no main-text table, so the audit relied on the inline statistics printed in the Results section and the figure legends.

- `pmc_pmc12432990` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12432990&retmode=xml` (SHA-256: recorded in `source_snapshot.json`)

The within-subject t-tests reported in the Results carry 26 degrees of freedom, which corresponds to 27 participants under a paired or one-sample design. The one-way ANOVA reports F(3,254). The four module sizes printed in the text (n = 38, 59, 81, 80) sum to 258, and 258 minus four groups gives 254, which matches the printed second degree of freedom.

## Audited Claims & Verbatim Quotes

Four printed inferential statistics were selected because each one can be recomputed from its printed test statistic and degrees of freedom. The first quote reports two t-tests on between-module connectivity under the EMC condition:

> "significantly higher in EMC than in the IMC T 26 = 3.16 , p = 0.004 or SF conditions T 26 = 5.95 , p < 0.001"

The second quote reports the paired t-test on Mod 3 and Mod 4 connectivity, which the Figure 7 legend labels as a paired test:

> "(paired t ‐test, T 26 = - 2.94 , p = 0.007 )"

The third quote reports the one-way ANOVA on nodal flexibility across modules:

> "one‐way ANOVA: F 3,254 = 18.3 , p < 0.001 , η 2 = 0.217"

The source locators for each check are stored in `proof.json` and were produced with `desk.py quote`. The Figure 5 test type is not labeled in the text; the two-tailed setting used below is an assumption, and the printed p-values are consistent with it.

## Deterministic Forensic Verification

Each check was run through the `nhst` kernel, which recomputes an analytical p-value from the printed statistic and degrees of freedom. Results are reported in three categories: printed values (taken from the paper), derived values (computed in this audit with scipy 1.18.1 two-sided survival functions), and figure-read values (none were used).

Check 1, t(26) = 5.95, printed p < 0.001. The derived two-sided p-value is 2.80e-06, with bounds from the printed rounding of t (5.945 to 5.955) of 2.77e-06 to 2.84e-06. Every value in the bound is below 0.001, so the printed inequality is reproduced.

Check 2, t(26) = 3.16, printed p = 0.004. The derived two-sided p-value is 0.00398, with bounds from t in 3.155 to 3.165 of 0.00393 to 0.00403. All values in the bound round to 0.004 at three decimals, so the printed value is reproduced.

Check 3, t(26) = -2.94, printed p = 0.007. The derived two-sided p-value is 0.00680, with bounds from t in 2.935 to 2.945 of 0.00672 to 0.00689. All values in the bound round to 0.007, so the printed value is reproduced.

Check 4, F(3,254) = 18.3, printed p < 0.001. The derived upper-tail p-value is 8.8e-11, with bounds from F in 18.25 to 18.35 of 8.3e-11 to 9.4e-11. The printed inequality is reproduced.

Derived consistency values that were not counted as checks: the paper prints Cohen's d = 1.14 for t = 5.95, 0.609 for t = 3.16, and 0.647 for t = -2.94. Under the paired-design convention d = t / sqrt(27), the values are 1.145, 0.608, and 0.566. The first two agree with the printed values to rounding only at the edge of the rounding bounds, and the third does not agree. The paper does not state its effect-size formula, so these values were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for the four checks: printed statistic, analytical null distribution, recomputed p-value compared with the printed value. The sensitivity of each p-value to the printed rounding of its test statistic is reported above as bounds. Under these bounds, no printed p-value changes its rounded value, so the sensitivity analysis does not alter any verdict.

The ANOVA also prints a partial effect size, eta squared = 0.217. For a one-way ANOVA, eta squared equals 3F / (3F + df2). Using the printed F = 18.3 and df2 = 254, the derived value is 0.1777, with bounds from F in 18.25 to 18.35 of 0.1773 to 0.1781. The printed 0.217 is outside these bounds. The F value that would reproduce 0.217 under the same formula is 23.46, which is not the printed F. This discrepancy could arise if the effect size was computed on a different model, a different sample, or a different data version. The text does not state which, so the discrepancy is reported and was not counted toward the verdict, because the kernel has no effect-size mode.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the matching p-values is that the printed p-values were computed with a different tailedness. Two-tailed tests were used for all recomputations. A one-tailed reading would change the derived p-values, so the two-tailed reading was adopted. The printed values reproduce under the two-tailed reading, which is the reading consistent with the printed numbers.

A second alternative is that the t-tests for Figure 5 used a different design with a different degrees-of-freedom value. The printed df of 26 is consistent with n = 27 under a paired or one-sample design, and no other df value was found in the text for these comparisons. The Figure 7 legend explicitly labels a paired t-test with the same df.

A third alternative is that the ANOVA effect size and the F statistic come from different analyses. This would explain the discrepancy noted in the counterfactual section. It cannot be resolved from the printed text. The supplement tables (Table S1 and others) were not reviewed in this audit, so the discrepancy remains an open item rather than a confirmed defect.

## Limitations & Scope of Verdict

This verdict covers four printed inferential statistics: three t-tests and one one-way ANOVA. It does not cover the permutation-based comparisons (MRPP and normalized variation of information), the graph-theoretic partition results, or the supplement tables, which were not retrieved. The verdict is REPRODUCED_CLEAN for the four recomputed p-values. It is not a statement about the correctness of the network-partition methods, the choice of community-detection parameters, or the interpretation of the findings.

The discrepancy between the printed eta squared and the printed F is recorded above and is not part of the verdict. The effect-size formula used by the authors is not stated, so the Cohen's d values were also not counted. The two-tailed setting for the Figure 5 t-tests is an assumption that the printed values support but the text does not state.
