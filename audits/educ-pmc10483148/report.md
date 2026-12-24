# Audit Report: The effect of teacher self-efficacy, teacher resilience, and emotion regulation on teacher burnout: a mediation model

- Work ID: `educ-pmc10483148`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1185079`
- PMCID: `PMC10483148`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc10483148` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10483148&retmode=xml` (SHA-256: `120e1ba00f30b95b8083e60118044e8c21f1631b0c1dfc10612b79bbbffc8974`)

The paper reports a cross-sectional survey of 638 Chinese EFL teachers on four constructs: teacher self-efficacy, teacher resilience, emotion regulation and teacher burnout. It uses confirmatory factor analysis and then structural equation models (Amos 22.0) comparing a direct-effects model, a full-mediation model and a partial-mediation model. The audit used only the cached JATS full text. The paper has no supplement in the cache, and the audit did not use any figure image.

## Audited Claims & Verbatim Quotes

Quotations below were extracted with `desk.py quote` and are the only quoted material used in the checks.

- Sample: "The participants of this study were 638 Chinese EFL teachers who were chosen based on convenience sampling."
- Table 1, gender: "Female 450 70.5 Male 188 29.5"
- Table 5, discriminant validity: "Emotion regulation 0.44 0.71" and "Resilience 0.34 0.49 0.80"
- Table 2, correlations: "Emotion regulation 3.58 0.63 0.34* 0.49*"
- Table 6, partial mediation: "Partial mediation (3) 705.10** 531 85.57 0.87 0.97 0.03"
- Table 7, a path cell: "0.25 (3.08***)" with the footnote "*** p -value < 0.001."
- Methods: "The study’s hypothesis was tested using Structural Equation Modeling (SEM) in Amos program (version 22.0)."

## Deterministic Forensic Verification

Rows run: 23 kernel checks. Rows sealed: 23 of 23. Ten checks carry a non-clean verdict and thirteen reproduce.

The Table 1 percentages for gender (450 and 188 of 638) and education (413, 209 and 16 of 638) reproduce from the counts, and the counts sum to the printed N of 638. Table 2's correlation matrix is positive semi-definite on the printed values. The Table 1 mean age and teaching experience are means with SDs only and were not sealed.

Table 2 against Table 5 (matched correlations). Six pairs appear in both tables. Two agree: emotion regulation with resilience (0.49 in both) and burnout with self-efficacy (-0.38 in both). Four disagree beyond the two-decimal tolerance (combined 0.01): self-efficacy with emotion regulation (Table 2 0.34, Table 5 0.44); self-efficacy with resilience (Table 2 0.44, Table 5 0.34); burnout with resilience (Table 2 -0.56, Table 5 -0.36); and burnout with emotion regulation (Table 2 -0.36, Table 5 -0.56). Verdict CLAIM_CONSISTENCY_MISMATCH for each of the four, at tier 2.

Table 7 significance labels. Eight printed path cells reproduce: the printed star is consistent with a normal two-tailed p under the footnote thresholds. The cell for emotion regulation to resilience in the full mediation model, 0.25 (3.08***), is not. Its printed t of 3.08 carries three stars, which the footnote defines as p < 0.001. The normal two-tailed p is 0.0021 and the one-tailed p is 0.0010; the t reference at 30 and 600 df gives 0.0044 and 0.0022. Every reference gives a p above 0.001. The Results text prints p < 0.01 for this same coefficient, which agrees with the t value and not with the three-star label. The check is MINOR_NHST_DRIFT at tier 3.

Results text against tables. Five statements in the Results text do not match the tables they describe. Each is a CLAIM_CONSISTENCY_MISMATCH at tier 2.

- The text lists the square root of AVE as 0.79 for emotion regulation and 0.74 for resilience. The Table 5 diagonal prints 0.71 and 0.80. The text values agree with the AVE values in Table 4 (0.62 and 0.55).
- For the final partial mediation model, the text gives 0.32 for self-efficacy to resilience. The partial mediation column of Table 7 prints 0.28. The value 0.32 appears in the full mediation column.
- The text compares Model 3 with Model 1 as a chi-square difference of 259.33 on 5 df. The Table 6 values give 1050.00 - 705.10 = 344.90 on 542 - 531 = 11 df (derived). The printed 259.33 on 5 df is the difference between Model 1 and Model 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The four disagreeing correlations are all explained by a single label exchange. If the emotion regulation and resilience labels are exchanged in Table 5, the Table 5 values become 0.34 for self-efficacy with emotion regulation, 0.44 for self-efficacy with resilience, -0.36 for burnout with emotion regulation and -0.56 for burnout with resilience. Those are exactly the Table 2 values, and the two agreeing pairs are unaffected by the exchange. This is a derived statement from the printed values, not a finding about the data.

The same exchange does not settle the Table 5 diagonal: it would give 0.80 for emotion regulation and 0.71 for resilience, against 0.79 and 0.74 in the text. The model comparison keeps its direction, since 344.90 on 11 df is also far beyond the 0.001 threshold. The path from self-efficacy to resilience is positive and labelled significant at either 0.32 or 0.28.

For the star label, a two-tailed normal p below 0.001 requires a t value of at least 3.29 (derived from the normal quantile). The printed t of 3.08 is 0.21 below that value. A t of 3.08 is consistent with the printed double-star label of p < 0.01.

## Falsification Checks & Alternative Explanations

Benign alternative for the correlations: a transposition of labels in one table, as described above. The printed values cannot show which table carries the labels correctly, so the four pairs are recorded as printed. The Table 2 and Table 5 captions and sample sizes are the same, which supports reading them as the same sample.

Benign alternative for the text values: a value carried over from an adjacent column or model. This accounts for 0.32 (full mediation column) and for 259.33 on 5 df (Model 1 against Model 2), but the sentences name the partial mediation model and Model 3, so the mismatches stand as printed.

Benign alternative for the star label: a different residual degrees of freedom, a one-tailed reading or a different reference distribution. None of these brings the p value below 0.001. The check is therefore not cleared.

Not sealed, with reasons. The RMSEA values in Table 6 were recomputed from the printed chi-square, df and N = 638 using sqrt((chi2 - df) / (df x N)). The results are 0.038, 0.027 and 0.023, against printed values of 0.05, 0.04 and 0.03. N minus 1 gives the same rounded values. The kernel has an RMSEA mode, which flags a gap only above 0.015. The gaps here are 0.012, 0.013 and 0.007, so it returns no discrepancy. The paper names Amos 22.0 but not the estimator. The Table 6 chi-square differences (259.33 and 85.57) match exactly when computed by hand.

Not sealed, with reasons. The composite reliability and average variance extracted values in Table 4 do not follow from the standardized primary loadings in Table 3. Computed by hand, AVE is 0.71, 0.70, 0.75 and 0.74 against printed 0.63, 0.62, 0.55 and 0.53, and CR is 0.88, 0.87, 0.90 and 0.90 against printed 0.91, 0.89, 0.88 and 0.85 (self-efficacy, emotion regulation, resilience, burnout). Table 3 lists 12 items, while a model with 531 to 542 df needs many more indicators, so Table 3 may show only part of the item set behind Table 4. No kernel mode computes these quantities. This is recorded as inconclusive.

Observation, no kernel mode. The Results text says that all constructs have AVE values above 0.6. Table 4 prints 0.55 for resilience and 0.53 for burnout.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. The sealed findings concern four correlation values in Table 2 and Table 5, five statements in the Results text that differ from Tables 5, 6 and 7, and one significance label in Table 7. One of them, 0.32 against 0.28, is a path estimate of the final model. The effect on the headline is recorded as unclear, because the printed values cannot show which version was used in the analysis.

The audit cannot re-estimate the structural models, which need the raw survey data, and the cached text does not state the estimator, the standardization of the loadings or the residual degrees of freedom. Table S1 and the figures were not available or not used. The fit indices GFI, CFI, TLI and SRMR could not be recomputed, since the baseline model's chi-square is not printed. The verdict does not address the instrument's validity, the convenience sampling of the teachers or the choice of mediation model.
