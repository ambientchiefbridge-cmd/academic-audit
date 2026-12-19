# Audit Report: Awareness of action: Inference and prediction

- Work ID: `huma-moore-2007-fece20`
- Track: `humanities`
- DOI: `10.1016/j.concog.2006.12.004`
- PMCID: ``
- Journal: Consciousness and Cognition

## Target Work & Canonical Source Anchors

The audited article is a single-experiment report by Moore and Haggard on intentional binding, the shift in perceived time of a voluntary key press toward a tone that follows it. The study tested 10 right-handed adults (9 female, 1 male) in two sessions. The scaffold metadata lists publication year 2007, and the article text is the open-access PDF hosted by the Goldsmiths research repository. The canonical source is `pdf_huma-moore-2007-fece20` (`oa_pdf`), SHA-256 `1ba00c8b136c44bb55f57c46339495f84ef1b2f3425d7b95bd6085256db3d42d`, 27 pages. Every number in this report comes from the article text, with the one table (Table 1) read as printed text. No supplementary material was available.

## Audited Claims & Verbatim Quotes

The article claims that binding of action toward a tone is present for action-only trials at 75% tone probability and for action-plus-tone trials, that binding for action-only trials depends on whether a tone is predicted, and that recent experience of the action-effect pairing shifts binding on action-only trials. The quotes below were located with `desk.py quote` and were verified against the PDF text.

- Binding tests (p. 10): "t(9) = 4.81, p=.0005, one-tailed" and "t(9) = 2.99, p=.008"; "t(9) 2.42, p=0.019"; "t(9) = .861, p = 0.206".
- Correction for four tests (p. 10): "Bonferroni-corrected to 0.0125".
- Simple effects (p. 11): "t(9) = -2.33, SD = 14.89, p = .045"; "t(9) = 2.70, SD = 9.47, p= .024"; "t(9) -.792, SD = 10.24, p = .449" and "t(9) = -.049, SD = 14.62, p = .962".
- 2x2 ANOVA (p. 11): "F(1,9) = 1.84, MSE = 170.17, p= .208"; "F(1,9) = 1.38, MSE = 53.51, p = .271"; "F(1,9) = 6.06, MSE = 47.60, p=.036".
- Recent experience (pp. 12 to 13): "F(1, 9) = 3.72, MSE = 339.39, p = .086"; "F(2, 18) = .85, MSE = 193.68 , p = .443"; "F(2, 19) = 3.56, MSE = 492.83, p = .05"; "t(9) = - 2.64, SD = 24.95, p =  .027"; "t(9) = 2.01, SD = 22.32, p= .075"; "t(9) = - 1.81, SD = 35.25 , p = .104"; "t(9) = 1.28, SD = 21.50, p = .232".
- Table 1 caption (p. 23): "Mean judgment errors in ms (SD across subjects) and shifts relative to baseline conditions in ms." The shift column reads 5 (85), 13 (90), 16 (84), 13 (80) for the four operant cells, and the baseline action error is -73 (95).

## Deterministic Forensic Verification

Rows run: 18 nhst recomputations, one per printed t or F statistic that has a reported p value. Rows sealed: 18. Each row recomputes the two-tailed or one-tailed p from the printed statistic and the degrees of freedom. The binding tests are described in the text as one-tailed, and they reproduce one-tailed (for example, t(9) = 4.81 gives one-tailed p = 0.0005). The simple-effects tests are not described as one-tailed, and they reproduce two-tailed (for example, t(9) = -2.33 gives two-tailed p = 0.045). The F tests reproduce with their printed numerator and denominator degrees of freedom.

Sign note: the printed minus sign of t(9) = - 2.64 and t(9) = - 1.81 is separated from the number in the PDF text layer. The two-tailed p does not depend on the sign, so those two rows use the absolute value.

Result: all 18 rows reproduce at the printed precision. No row misses its rounding bound.

Derived consistency check on the cell means in Table 1 (not counted as a substantive check). Each shift equals the operant mean minus the baseline mean of -73 ms, and all four printed shifts reproduce exactly: -68 - (-73) = 5, -60 - (-73) = 13, -57 - (-73) = 16, -60 - (-73) = 13. Using the printed simple-effects statistics, the paired mean difference equals t times SD divided by the square root of 10. For the 50% versus 75% action-only comparison this gives -2.33 x 14.89 / 3.162 = -10.97 ms, against the table difference of 5 - 16 = -11 ms; the rounding bounds on two integer means put the table difference in the interval (-12, -10), which contains -10.97. The same derivation gives -2.565 ms for the 75% action-plus-tone versus action-only comparison, against the table difference of -3 (bounds -4 to -2), and 8.09 ms for the planned 50% comparison, against the table difference of 8 (bounds 7 to 9). These derived values are computed from printed numbers and are not read from a figure.

Values printed, derived, or figure-read. Printed: all t, F, p, MSE, SD and table values. Derived: the mean differences above and the p-values recomputed by the kernel. Read from a figure image: none. The attempt to render Figure 2 failed because no PDF rasteriser is installed in this environment, so no error-bar values were read.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the cell means in Table 1 feed the simple-effects tests. The mechanism is internally consistent: the planned comparisons, the 2x2 interaction and the simple-effects tests all use the same four operant cells and the same baseline. No counterfactual value was needed to reproduce a printed statistic.

Sensitivity. For the interaction F(1,9) = 6.06, the printed MSE of 47.60 implies an interaction sum of squares of about 288.5. The four rounded cell means place the interaction contrast between 9 and 13 ms, which gives a sum of squares between 202.5 and 422.5, so the printed F sits inside the rounding range. The same reasoning places the printed main-effect F values inside their rounding ranges. These bounds were computed by hand from the rounded table, and they are wide, so they do not support a finding either way.

Discrepancies seen but not counted:

1. Degrees of freedom in the recent-experience interaction. The text reports F(2, 19) = 3.56. For a fully within-subject 2 x 3 design with 10 participants the error degrees of freedom are 2 x 9 = 18, which is the value the paper uses for the triplet main effect, F(2, 18) = .85. Using df = 18, the printed p = .05 reproduces (computed p = .0498). Using df = 19 the computed p is .0486, which also rounds to .05 at two decimals. The check uses the printed df = 19, which reproduces at the two decimals the paper prints. The design-consistent df = 18 also reproduces (p = .0498). This is a reporting inconsistency and does not change the decision.
2. Table 1 SD column. The caption says the parenthesised values are SD across subjects. For the 75% action-only cell (mean shift 16 ms) the printed t(9) = 4.81 implies an across-subject SD of about 10.5 ms, while the table prints 84 ms. Under the printed SD the same cell gives t of about 0.60 (one-tailed p near 0.28). The other binding cells show the same pattern: implied SDs of about 13 to 18 ms against printed SDs of 80 to 90 ms. The table SDs may be trial-level rather than across-subject values. The paper does not print the per-condition SD used in the binding t-tests, and the figure error bars that could settle the question were not read. This is not counted, and it is flagged for review.
3. Tailedness of the simple-effects tests. The binding tests are stated as one-tailed, and the simple-effects tests reproduce only as two-tailed. The paper does not state tailedness for the simple-effects tests. The check uses two-tailed, and the decision is unchanged.
4. Recent-experience cell means are not printed. The t statistics for the triplet comparisons cannot be checked against means.

## Falsification Checks & Alternative Explanations

Alternative explanations for the reproduced values were tested by changing the assumed tailedness and the degrees of freedom. For the binding tests, the one-tailed reading is the one the paper states, and it reproduces. For the simple-effects tests, the two-tailed reading reproduces and the one-tailed reading does not. For the recent-experience interaction, both df = 19 (as printed) and df = 18 (design-consistent) reproduce the printed p at two decimals. No benign alternative was needed to pass any row that is counted in this report.

The Table 1 SD discrepancy is the one item for which no benign alternative could be run to a pass, because the per-condition across-subject SD needed to test it is not printed. It is listed above without being counted.

No prior retraction, expression of concern, or published correction was surfaced by the precheck for this work.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in the article text only: 18 t and F tests and the arithmetic of Table 1. The supplementary material was not available, and the raw trial data were not available. The figure values (Figures 2 and 3) were not read, because no PDF rasteriser is installed in this environment. The verdict therefore does not address the magnitude of the binding effects beyond the printed means and tests. The Table 1 SD discrepancy is open and should be resolved against the figures before this bundle is treated as final.

The verdict is REPRODUCED_CLEAN for the 18 counted nhst rows. The scope is limited to the printed p-value recomputations and to the Table 1 cell-mean arithmetic. It makes no claim about the validity of the experimental design, the interpretation of the binding effect, or the predictive and inferential accounts discussed by the authors.
