# Audit Report: HDAC2 negatively regulates memory formation and synaptic plasticity

- Work ID: `alzh-pmc3498958`
- Track: `alzheimers-neuro`
- DOI: `10.1038/nature07925`
- PMCID: `PMC3498958`
- Journal: Nature (2009)

## Target Work & Canonical Source Anchors

This computational audit examines the open-access PubMed Central JATS XML manuscript of Guan et al. (2009), "HDAC2 negatively regulates memory formation and synaptic plasticity," published in Nature (`10.1038/nature07925`, `PMC3498958`). The paper investigates mouse models overexpressing histone deacetylase 1 (`HDAC1OE`) or histone deacetylase 2 (`HDAC2OE`) relative to wild-type (`WT`) littermates using Pavlovian fear conditioning, a nine-day hidden-platform Morris water maze paradigm, synaptic density quantification, and chromatin immunoprecipitation (ChIP) assays.

- `pmc_pmc3498958` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3498958&retmode=xml` (SHA-256: `42a3803805eb391d81cd53ac2071f606a5796e7ea339bc23d108a7520f4210f7`)

In addition to full-text statistical screening, all five journal figures hosted in the PMC Open Data S3 bucket (`nihms409622f1.jpg` through `nihms409622f5.jpg`) were screened with our D4 dihedral, contrast-inversion, multi-scale RootSIFT, and plot curve-ink pipeline.

## Audited Claims & Verbatim Quotes

In the main Results section (`.//sec[@id='S2']`), the manuscript summarizes the nine-day Morris water maze hidden-platform escape latency analysis as a two-way ANOVA:

> "The escape latency of the HDAC1OE mice closely paralleled the control mice during a 9-day training period for the hidden platform paradigm ( p =0.7784, 2-way ANOVA). In contrast, the HDAC2OE mice showed significantly increased escape latency throughout the training process ( p =0.0010, 2-way ANOVA, Fig. 1f )."

In the Figure 1f caption, the paper prints six explicit F-statistic tuples comparing wild-type mice against `HDAC2OE` and `HDAC1OE` mice:

> "Escape latencies of WT mice improved significantly faster than HDAC2OE mice (Genotype x Day F(1,8)=3.401, p=0.0010; genotype F(1,8)=52.32, p<0.0001; Day F(1,8)=7.372, p<0.0001), but not HDAC1OE mice(Genotype x Day F(1,8)=0.5989, p=0.7784; Day F(1,8)=12.14, p<0.0001; Genotype F(1,8)=0.2672, p=0.6057)"

## Deterministic Forensic Verification

All six reported F-statistics in Figure 1f were recomputed exactly with `scipy.stats.f.sf(F, df1, df2)` under the published degrees of freedom `F(1, 8)`:

1. `chk-1` (`HDAC2OE` Genotype x Day): reported `F(1, 8) = 3.401, p = 0.0010`. Exact analytical recomputation yields `p = 0.102387` (`abs_p_delta = 0.101387`). Because the exact p-value exceeds the conventional `alpha = 0.05` significance threshold while the reported p-value is `0.0010`, the kernel confirms `DECISION_P_MISMATCH`.
2. `chk-2` (`HDAC2OE` Day): reported `F(1, 8) = 7.372, p < 0.0001`. Exact analytical recomputation yields `p = 0.026447`, exceeding the reported bound by more than 260-fold (`MINOR_NHST_DRIFT`).
3. `chk-3` (`HDAC1OE` Genotype x Day): reported `F(1, 8) = 0.5989, p = 0.7784`. Exact analytical recomputation yields `p = 0.461253`, a deviation of `0.3171` (`MINOR_NHST_DRIFT`).
4. `chk-4` (`HDAC1OE` Day): reported `F(1, 8) = 12.14, p < 0.0001`. Exact analytical recomputation yields `p = 0.008268`, exceeding `< 0.0001` by more than 80-fold (`MINOR_NHST_DRIFT`).
5. `chk-5` (`HDAC1OE` Genotype): reported `F(1, 8) = 0.2672, p = 0.6057`. Exact analytical recomputation yields `p = 0.619199`, a deviation of `0.0135` (`MINOR_NHST_DRIFT`).
6. `chk-6` (`HDAC2OE` Genotype): reported `F(1, 8) = 52.32, p < 0.0001`. Exact analytical recomputation yields `p = 0.0000895 < 0.0001`, which reproduces cleanly (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Solving the inverse F-distribution across denominator degrees of freedom reveals the exact algebraic origin of all five mismatches simultaneously. The Morris water maze design compares two genotypes (`df_genotype = 1`) across nine training days (`df_day = 8`). Printing `F(1, 8)` on every term substituted the two factor numerator degrees of freedom `(1, 8)` in place of `(df_effect, df_residual)`.

Evaluating the reported F-ratios with `df1 = 8` for Day and Genotype x Day terms and `df1 = 1` for Genotype main effects reproduces the published p-values to four decimal places at residual degrees of freedom `df2` between 238 and 248:

- `F(8, 248) = 3.401` yields `p = 0.001000` (matching published `p = 0.0010`).
- `F(8, 238) = 0.5989` yields `p = 0.778399` (matching published `p = 0.7784`).
- `F(1, 238) = 0.2672` yields `p = 0.605696` (matching published `p = 0.6057`).
- `F(8, 248) = 7.372` yields `p = 9.0e-9 < 0.0001`, and `F(8, 238) = 12.14` yields `p = 3.9e-15 < 0.0001`.

This counterfactual fit also exposes a structural modeling detail. For roughly 28 to 30 mice measured across 9 repeated daily sessions (252 to 270 total observations across 18 genotype-by-day cells), a residual denominator of 238 to 248 corresponds to an ordinary non-repeated-measures two-way ANOVA that pools repeated measurements of the same animal into a single residual term (`N * 9 - 18`) instead of testing the between-subject Genotype main effect against the between-animal error term (`N - 2`, roughly 26 to 31 degrees of freedom). Even under the smaller between-subject denominator `F(1, 31)`, the `HDAC2OE` Genotype main effect (`F = 52.32`) remains highly significant (`p < 0.0001`), whereas exact evaluation of the Interaction and Day terms requires the true subject-blocked repeated-measures F-ratios and sphericity-adjusted degrees of freedom.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the canonical manuscript text and figures:

1. One-tailed testing or non-parametric substitution: F-tests are inherently right-tailed variance ratios, and the text explicitly states `"2-way ANOVA"` without Greenhouse-Geisser, Huynh-Feldt, or Bonferroni p-value adjustments that could lower a p-value from `0.1024` to `0.0010`.
2. Typographical inversion of numerator and denominator: swapping `(1, 8)` to `(8, 1)` yields `p = 0.397` for `F = 3.401`, which moves further away from `0.0010`. Only restoring `df2` to approximately 238 to 248 matches all three exact four-decimal p-values simultaneously.
3. Intra-paper figure screening: the automated S3 figure scanner checked all five figures (`72` segmented sub-panels) and flagged one candidate pair in Figure 4c (`nihms409622f4.jpg`). Direct visual inspection confirmed that the flagged boxes corresponded to adjacent `CoREST` and `mSin3A` column header/lane strips with visually distinct immunoblot bands, so no figure-duplication finding is claimed.

## Limitations & Scope of Verdict

This audit verified the exact analytical consistency of the six Morris water maze ANOVA tuples in Figure 1f and screened the five PMC Open Data S3 figures in the author manuscript (`PMC3498958`). Raw animal-level escape latency files, ChIP densitometry spreadsheets, and external laboratory notebooks were not deposited in the PMC XML record and were not re-executed. The `FINDING_CONFIRMED` verdict records the verified arithmetic incompatibility between the published `F(1, 8)` degrees of freedom and five of the six printed p-values, including the threshold-crossing mismatch on the headline `HDAC2OE` Genotype x Day interaction, without making any claim about the underlying biological validity of HDAC2 synaptic mechanisms or author intent.
