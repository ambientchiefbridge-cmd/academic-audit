# Audit Report: Exploring the determinants on continuance participation of college students toward blended learning

- Work ID: `educ-pmc12021881`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1522810`
- PMCID: `PMC12021881`
- Journal: Frontiers in Psychology (2025)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc12021881` (`jats_xml`, eutils efetch for PMC 12021881). The SHA-256 recorded in the source snapshot is `f95ac206b88cf52038415b7d70579e5bffb3c02a0dc1b0048c0009d4959b2041`. The paper reports a survey of 466 college students who took blended-learning courses on a Chinese university MOOC platform. Its abstract states that structural equation modeling was used to test the hypotheses. Table 5 gives the respondent counts, Table 7 the factor loadings, Table 8 the discriminant validity matrix, Table 9 the fit indices, Table 10 the direct-path hypothesis tests, and Table 11 the bootstrap mediation results. The precheck found 11 tables, 2 figures, and no supplement files.

## Audited Claims & Verbatim Quotes

The audited claims are the printed direct-path statistics in Table 10. The verbatim source row for H1a reads: "H1a LM ← BCC 0.161 0.194 0.041 3.957 *** Support". Each check in `proof.json` uses a `desk.py quote` locator for its Table 10 row. The methods statement used as the falsification anchor reads: "the structural equation modeling (SEM) approach was used to test the proposed hypotheses." Table 10 footnote: "***indicates a significance level of 1%."

Values are labelled as follows. Printed values are the numbers in the paper. Derived values are computed here from printed values with Python. No value was read off a figure image; the two figures were not used for any check.

## Deterministic Forensic Verification

Rows run: 9 (one `regression_consistency` check per direct path H1a to H3c in Table 10). Rows sealed: 9. Each check passes its `beta`, `se`, and `t_stat` (printed as S.E. and C.R.) through the kernel. Where Table 10 gives a numeric p-value it is included as `reported_p`; the rows marked *** carry no numeric p and are checked on the critical ratio alone.

Derived values use b/SE, with rounding bounds from half a unit in the third decimal of b and SE. Derived p-values are two-sided normal approximations, because the degrees of freedom are not printed.

- H1a: printed C.R. 3.957; derived b/SE 3.927; bound [3.868, 3.988]; contains printed value.
- H1b: printed C.R. 1.157; derived 1.154; bound [1.133, 1.175]; printed p 0.247; derived p 0.247.
- H1c: printed C.R. 3.569; derived 3.539; bound [3.481, 3.597].
- H2a: printed C.R. 2.234; derived 2.250; bound [2.223, 2.277]; printed p 0.025; derived p range 0.0228 to 0.0262.
- H2b: printed C.R. 2.174; derived 2.182; bound [2.161, 2.203]; printed p 0.030; derived p range 0.0276 to 0.0307.
- H2c: printed C.R. 2.995; derived 2.983; bound [2.949, 3.017]; printed p 0.003; derived p range 0.0025 to 0.0032.
- H3a: printed C.R. 2.231; derived 2.233; bound [2.195, 2.271]; printed p 0.026; derived p range 0.0232 to 0.0281.
- H3b: printed C.R. 1.967; derived 1.939; bound [1.896, 1.985]; printed p 0.049; derived p range 0.0472 to 0.0580.
- H3c: printed C.R. 2.083; derived 2.087; bound [2.054, 2.121]; printed p 0.037; derived p range 0.0339 to 0.0400.

All nine rows reproduce their printed C.R. within the rounding bound, and every numeric p-value falls inside its derived range.

Hand-computed checks not sealed as rows. Table 5 counts reconcile to 466 in each block (279 + 187; 58 + 174 + 163 + 71; 262 + 204), and the printed percentages reproduce at two decimals (for example 279/466 = 59.87%). Grade percentages sum to 100.01, a rounding artifact. Table 7 composite reliability and AVE recompute from the loadings to the printed values (BCC CR 0.9586 against printed 0.959, AVE 0.7434 against 0.743; CBBL CR 0.8036 against 0.804, AVE 0.5058 against 0.506). Table 8 square-root-of-AVE diagonals match to three decimals. Table 6 Bartlett degrees of freedom 561 equal 34 x 33 / 2 for the 34 items. No kernel check type covers loading-based CR or AVE, so these were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the nine direct paths that the sealed checks cover. The indirect (mediated) paths in Table 11 were not sealed. Their bootstrap confidence intervals are asymmetric and the printed summaries do not give the resampling standard errors, so a deterministic recomputation was not possible; those rows were limited to confidence-interval containment, which is not a substantive check here.

Sensitivity to rounding is largest for H3b. Its printed C.R. of 1.967 is derived from a ratio whose bound runs from 1.896 to 1.985, and the corresponding two-sided p runs from 0.0472 to 0.0580. The printed p of 0.049 sits on the 0.05 threshold, so the "Support" label for H3b at the conventional 5% level is not fixed by the printed rounding alone. This is a sensitivity note only and is not counted as a discrepancy. H2a (p range 0.0228 to 0.0262) and H3a (0.0232 to 0.0281) are also significant across their whole bounds.

The bootstrap mediation rows in Table 11 and the fit indices in Table 9 were not recomputed. Table 9 reports a chi-square to degrees-of-freedom ratio of 1.075 and an RMSEA of 0.012, but the model chi-square and its degrees of freedom are not printed, so those values cannot be rebuilt from the paper.

## Falsification Checks & Alternative Explanations

The nine sealed checks test only the internal arithmetic between each printed weight, standard error, critical ratio, and p-value. A consistent row does not show that the survey responses, the measurement model, or the structural specification are correct. A second explanation for a matched critical ratio is that the three printed columns were computed by the same software from one estimation run. That explanation is consistent with the matches but is not tested here.

No discrepancy was found in the sealed rows that exceeded the rounding bound. The Table 8 LM diagonal prints 0.845, and the square root of the printed AVE 0.713 is 0.8445, which sits on the rounding boundary and is not counted. The Table 5 grade percentages sum to 100.01, which is a rounding artifact and is not counted. The rows H1a and H1c carry only the *** marker, which states p below 0.01 and gives no exact value, so those two rows were checked on the critical ratio alone.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the nine direct-path rows in Table 10. Those rows are 9 of 9 sealed. The verdict does not cover the mediation claims in Table 11, the factor-model fit in Table 9, the raw survey data, or the causal interpretation of the hypotheses. The p-values are normal approximations because the degrees of freedom are not printed. The data were not available to the audit, so no check reconstructs the sample. The audit is deterministic and limited to what the printed tables allow.
