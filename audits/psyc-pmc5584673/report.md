# Audit Report: The Spatiotemporal Organization of the Striatum Encodes Action Space.

- Work ID: `psyc-pmc5584673`
- Track: `psych-behavior`
- DOI: `10.1016/j.neuron.2017.08.015`
- PMCID: `PMC5584673`
- Journal: Neuron

## Target Work & Canonical Source Anchors

The target is Klaus, Martins, Paixao, Zhou, Paninski and Costa, "The Spatiotemporal Organization of the Striatum Encodes Action Space" (Neuron, 2017). The canonical source is the PMC JATS XML, anchored as `pmc_pmc5584673` (SHA-256 `0bf489766ca475372f2750acb0874729c89b767cef3f4c9f7055b3455934cb81`). The editorial metadata in the cache give a received date of 2017-03-26, an accepted date of 2017-08-09 and a publication date of 2017-08-30.

The study design, as stated in the Results, uses microendoscopic calcium imaging of direct-pathway (D1-Cre) and indirect-pathway (D2/A2a-Cre) striatal projection neurons in mice during self-paced movement. Most group comparisons use n = 5 mice per pathway. The behavioral correlation paragraph uses n = 10 mice. The cached source also lists a published correction: a Crossref erratum (10.1016/j.neuron.2017.10.031) dated 2017-11-15. Its content was not examined in this audit. It is recorded in `prior_scrutiny`.

## Audited Claims & Verbatim Quotes

Six printed t tests with stated degrees of freedom were extracted with `desk.py quote` and checked:

1. Amplitude of transients, D1 versus D2/A2a: "two-sample t test, t(8) = -0.53, p = 0.61" (Results).
2. Rate of transients, D1 versus D2/A2a: "two-sample t test, t(8) = -1.38, p = 0.21" (Results).
3. Pairwise correlations, D1 versus D2/A2a: "two-sample t test, t(8) = 0.31, p = 0.77" (Results).
4. D1 correlations above zero: "one-tailed t test; D1, t(4) = 2.87, p = 0.023" (Results).
5. D2/A2a correlations above zero: "D2/A2a, t(4) = 5.26, p = 0.003" (Results, same sentence as row 4).
6. Background ratio, D1-Cre versus D2/A2a-Cre: "two-sample t test, t(13) = 0.1, p = 0.92" (STAR Methods).

Each sealed check carries a `source_locator` produced by `desk.py quote`. The `methods_quote` field uses the verbatim sentence describing the test. The cached STAR Methods text does not describe the two-sample t test itself, so the test label comes from the Results sentences. The one-tailed sentence "To determine whether average CCs were significantly larger than zero" is from STAR Methods.

## Deterministic Forensic Verification

Rows run: 6. Rows sealed as substantive checks: 4 (`chk-1` to `chk-4`). Verdict: REPRODUCED_CLEAN.

Computed with scipy (printed inputs: t, df, tails as stated in the text):

- Row 1, t(8) = -0.53, two-tailed: p = 0.6105. Printed 0.61. Reproduces. Interval from the t rounding half-unit (t +/- 0.005): p in [0.6072, 0.6138]. Sealed as `chk-1`.
- Row 6, t(13) = 0.1, two-tailed: p = 0.9219. Printed 0.92. Reproduces. Interval from t in [0.05, 0.15]: p in [0.8831, 0.9609]. Sealed as `chk-2`.
- Row 4, t(4) = 2.87, one-tailed (greater): p = 0.02273. Printed 0.023. Reproduces. Interval: [0.02262, 0.02285]. Sealed as `chk-3`. The two-tailed value would be 0.0455, which does not match; the text states one-tailed, so the one-tailed reading is the one tested.
- Row 5, t(4) = 5.26, one-tailed (greater): p = 0.00313. Printed 0.003. Reproduces. Interval: [0.00312, 0.00314]. Sealed as `chk-4`.

Rows not counted (see the falsification section): row 2, t(8) = -1.38, recomputed two-tailed p = 0.2049 against printed 0.21; row 3, t(8) = 0.31, recomputed p = 0.7645 against printed 0.77. Both fall just outside the rounding interval of the printed p and change no significance decision.

Derived summary-level recomputation, not sealed: if the "+/-" values in the text are SEM, the pooled t implied by the rounded means and SEMs is -0.48 to -0.65 for row 1 (printed -0.53), -1.04 to -1.81 for row 2 (printed -1.38), and 0.00 to 0.92 for row 3 (printed 0.31). The printed values fall inside each range. This is consistent but is not a recomputation of the statistic from raw data, so it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from printed statistic to recomputed p-value. For the two rows not counted, the printed p value would have been reproduced by a slightly different statistic. Under df = 8 two-tailed, the |t| that gives p in [0.205, 0.215) is between 1.3466 and 1.3797; the printed |t| = 1.38 lies 0.0003 above that range. For p in [0.765, 0.775), the |t| range is 0.2957 to 0.3093; the printed t = 0.31 lies 0.0007 above that range. These bounds are derived, not printed.

Alternative denominator: at df = 7 (two-tailed), t = 1.38 gives p = 0.2100 and t = 0.31 gives p = 0.7656. Both printed values reproduce at df = 7. The stated group sizes (n = 5 per group) imply df = 8 for a pooled two-sample test, so df = 7 is not the design the text describes. The sensitivity result is recorded here as a benign explanation the paper does not rule out; no check was sealed on it.

## Falsification Checks & Alternative Explanations

Alternative 1, tailedness: rows 4 and 5 reproduce only as one-tailed tests. The text states "one-tailed t test", so the one-tailed reading is the stated design. Each sealed check records `tails` = 1 and `alternative` = "greater".

Alternative 2, degrees of freedom: rows 2 and 3 reproduce at df = 7, as shown above. This is not counted because the stated n implies df = 8 and the mismatch under df = 8 is below the rounding bound for the printed p. No significance decision changes.

Alternative 3, rounding: row 2 misses the printed rounding interval by 0.0001 in p and row 3 by 0.0005 in p. Neither is counted as a finding. Neither flips a decision at alpha = 0.05.

Not counted, Spearman correlations: the text reports rho = 0.57 +/- 0.03 with n = 10 mice and p < 0.001, and rho = 0.49 +/- 0.03 with n = 10 mice and p < 0.01. A correlation test at n = 10 gives two-tailed p = 0.085 and p = 0.151. The printed p values are reproduced only under a one-sample t test on per-mouse coefficients (t = 19.0 and 16.3, df = 9, p below 1e-7). The paper does not name that test, so the discrepancy is recorded here and not counted.

Not counted, unit of analysis for row 6: the text reads "2-3 recordings per subject analyzed", but df = 13 implies 15 units. The stated unit count is not reconciled with the df. The printed p does reproduce from the printed df, so the row was sealed as printed.

Prior scrutiny: a Crossref erratum dated 2017-11-15 is recorded in `prior_scrutiny`. Its content was not examined.

No discrepancy in this bundle is labeled as a finding. The falsification fields required for REPRODUCED_CLEAN are satisfied by `methods_quote`.

## Limitations & Scope of Verdict

The verdict covers only the six printed t tests in the cached JATS text, four of which were sealed as substantive checks. The verdict does not cover the bar charts, the correlation distributions or the supplementary figures (Figures S1 and S2). Figure values were read from legends only and no figure image was examined. Raw recordings and analysis code were not examined. The erratum content was not examined.

Derived values in this report were computed from printed t, df and p values. Summary-level recomputations assume that the "+/-" values in the text are standard errors, which the figure legends indicate but the text does not state. The verdict is therefore limited to the agreement between printed p values and printed t and df values. It does not assess the underlying data, the choice of statistics or the correlation-based claims beyond the unit questions listed above.
