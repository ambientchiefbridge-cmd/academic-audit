# Audit Report: Efficient design for Mendelian randomization studies: subsample and 2-sample instrumental variable estimators.

- Work ID: `appl-pmc3783091`
- Track: `applied-econ`
- DOI: `10.1093/aje/kwt084`
- PMCID: `PMC3783091`
- Journal: American Journal of Epidemiology (2013)

## Target Work & Canonical Source Anchors

- `pmc_pmc3783091` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3783091&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The article is a simulation study of Mendelian randomization (MR) with an instrumental variable (IV) estimated by the Wald ratio. Exposure data are generated for a subsample of participants (n_X) while the outcome is observed for all n_Y = 10,000 participants, or for two independent samples. The simulations draw 10,000 data sets per scenario. The main text prints one data table, Table 1, which compares four confidence-interval methods (delta method, sequential regression, Fieller's theorem, bootstrap and a Bayesian method) for three randomly chosen data sets per design: a strong instrument (R^2 = 0.025), a moderate instrument (R^2 = 0.005) and a weak instrument (R^2 = 0.002). The table has three printed columns per instrument: point estimate (beta), standard error (SE) and 95% confidence interval (CI). Some rows omit one or more of these values, as described below.

The canonical source is the JATS XML listed above. Precheck found one table and no nhst-style statistics in the text. The figure images (Figures 1 to 4) and the Web Appendix, Web Tables and Web Figures were not retrieved or read for numbers. Any value that depends on them is listed as unavailable or untested in `examination_inventory`.

## Audited Claims & Verbatim Quotes

Table 1 supplies the printed values for the audit. The six delta-method rows print a point estimate, an SE and a CI for each of the six design and instrument combinations. They were tested with the regression_consistency kernel:

- Subsample design, strong instrument: "Delta method 0.148 0.057 0.037, 0.259" (check `chk-1`).
- Subsample design, moderate instrument: "0.152 0.132 -0.108, 0.411" (check `chk-2`).
- Subsample design, weak instrument: "0.081 0.161 -0.234, 0.397" (check `chk-3`).
- Two-sample design, strong instrument: "Delta method 0.117 0.068 -0.015, 0.250" (check `chk-4`).
- Two-sample design, moderate instrument: "0.051 0.119 -0.182, 0.284" (check `chk-5`).
- Two-sample design, weak instrument: "-0.086 0.163 -0.405, 0.232" (check `chk-6`).

The remaining rows are described in the Deterministic Forensic Verification section with the reason each was not sealed. The text states that the delta-method and sequential-regression intervals are similar for the strong instrument and that the Fieller, bootstrap and Bayesian intervals become wider and often asymmetrical for the weaker instruments. Those statements agree with the printed widths, as recomputed below.

## Deterministic Forensic Verification

Kernel rows run: 6. Kernel rows passed: 6. Kernel rows sealed: 6 (`chk-1` to `chk-6`), each `REPRODUCED_CLEAN`. Each row uses the printed beta, SE and both CI limits, with the normal reference, 95% level and three-decimal rounding tolerance.

Hand tests that were not sealed, with the reason for each:

- Sequential regression (six cells; SE and limits, no printed point estimate). A symmetric normal interval has width 2 x 1.96 x SE. Five cells agree with their printed widths within rounding: subsample strong 0.217 against 0.216, subsample moderate 0.502 against 0.502, subsample weak 0.625 against 0.623, two-sample strong 0.256 against 0.255, and two-sample moderate 0.463 against 0.463. The two-sample weak cell does not agree. Its printed limits are -0.440 and 0.227, a width of 0.667, while its printed SE of 0.160 implies 0.627. The printed midpoint is -0.107 and the delta-method estimate for the same design and instrument is -0.086. If the lower limit were -0.400, the width (0.627) and midpoint (-0.087) would both match the printed SE and the delta-method estimate. The article does not say which value is correct, and this cannot be determined from the article. This row is not sealed because the regression kernel needs a printed point estimate to test it and none is printed for this cell. It is reported here as a discrepancy that was seen but not sealed.
- Bayesian intervals (six cells). The kernel's symmetric-normal tolerance flags the moderate and weak instrument cells in both designs (for example, the moderate subsample cell implies -0.392 to 0.740 against the printed -0.161 to 0.778). The article states that Bayesian intervals are often asymmetrical with a weak instrument, so a symmetric test is not deterministic for these cells and they are not sealed. The strong-instrument Bayesian cells fall inside the kernel tolerance.
- Fieller's theorem (six cells; limits only). Fieller intervals are asymmetric by construction and print no SE or point estimate, so they cannot be tested with the available kernels.
- Bootstrap (six cells; SE and limits, no printed point estimate). The hand width test agrees for all six cells within rounding: for example, the two-sample weak cell has a printed width of 3.909 against 3.908 implied by its SE of 0.997. No kernel check can test these cells without a printed point estimate.
- Theoretical F (footnote b). The footnote formula F = R^2 (n_X - 1) / (1 - R^2) with n_X = 2,000 gives 51.3 for R^2 = 0.025. Rounding R^2 to 0.0245 through 0.0255 gives 50.2 to 52.3, which does not include the printed 50. The moderate value, 10.0 against a printed 10, agrees. The weak value, 4.0 (range 3.0 to 5.0), is consistent with the printed 5. No kernel check covers theoretical F, and the article does not say that the printed values are rounded to the nearest 5, so this is listed as inconclusive and not sealed.
- Percentages in the text. The subsample sizes of 2,000, 3,500, 5,000 and 7,500 are 20%, 35%, 50% and 75% of n_Y = 10,000, which is arithmetically correct. The thresholds that produce them are read from Figure 2 and were not checked against the figure.

Counts: the bundle's six kernel rows are the only sealed checks. The hand-tested rows above were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The article's sensitivity analysis varies the subsample fraction (n_X : n_Y) and the first-stage R^2, and it reports how far each CI method's width moves as the instrument weakens. The printed widths in Table 1 support the article's qualitative statement. For the weak subsample instrument the delta-method width is 0.63, the sequential-regression width 0.63 and the bootstrap width 2.16, and for the weak two-sample instrument the widths are 0.64, 0.67 and 3.91, respectively. These widths are the printed values recomputed from the limits and do not depend on any re-simulation.

For the two-sample weak cell, the only printed value that would reproduce the row's width is an SE of 0.170 (width 0.666) or a lower limit near -0.400 (width 0.627). Either change would move that cell into agreement with the delta-method estimate. The article does not state which is printed correctly, so no counterfactual value is assigned to the sealed checks.

## Falsification Checks & Alternative Explanations

The six sealed checks use the normal reference with a 95% level. The methods text states that the delta method is applied through the nlcom command: "The nlcom command computes standard errors and confidence intervals for nonlinear combinations of parameter estimates using the delta method." This is the procedure that produces the sealed rows. Alternative explanations for any disagreement among the CI methods are stated by the article itself: the Fieller, bootstrap and Bayesian intervals are wider and asymmetric for weak instruments, and the sequential-regression interval does not correct for the uncertainty in the predicted exposure. The article attributes the pattern to the true sampling distribution of the weak-instrument estimator. The printed values cannot distinguish that explanation from a transcription error in the one two-sample sequential cell, which is why that cell is not sealed.

The theoretical F values depend on the formula in footnote b and on the assumed R^2. If the printed values were rounded to the nearest five, the strong-instrument value 50 would be consistent with the formula, but the article does not say so.

## Limitations & Scope of Verdict

The verdict covers the six delta-method rows of Table 1, each checked against its own printed estimate, SE and limits. It does not cover the simulation design, the choice of estimators, the figures, the supplementary material, the bootstrap or Bayesian procedures, or the article's conclusions about power and bias.

Not retrieved or read: Figures 1 to 4 (values read from the figures are listed as unavailable), the Web Appendix, Web Tables and Web Figures, and the Stata code. The simulation results cannot be re-executed from the article alone.

Two discrepancies were seen and not sealed. The two-sample sequential weak cell fails the width test by hand, but no kernel check can bind it without a printed point estimate. The strong-instrument theoretical F of 50 does not match the footnote formula (51.3). Both are reported above with the values printed in the article. Neither changes the verdict on the six sealed delta-method rows, but each should be read against the article before the paper is cited for those cells.
