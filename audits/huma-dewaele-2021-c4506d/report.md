# Audit Report: Teacher enthusiasm and students’ social-behavioral learning engagement: The mediating role of student enjoyment and boredom in Chinese EFL classes

- Work ID: `huma-dewaele-2021-c4506d`
- Track: `humanities`
- DOI: `10.1177/13621688211014538`
- PMCID: ``
- Journal: Language Teaching Research

## Target Work & Canonical Source Anchors

- `pdf_huma-dewaele-2021-c4506d` (`oa_pdf`): `https://eprints.bbk.ac.uk/id/eprint/44296/3/44296.pdf` (SHA-256: `4afb97f1715d4c576b8a08760430f45c26935d676c2804980c9a9e07b56eea69`)

The target is a 2021 article by Dewaele and Li in Language Teaching Research. It reports a mixed-method study of 2,002 English-as-a-foreign-language learners from 11 Chinese universities. The quantitative part rests on three printed tables: a correlation and descriptive table (Table 3, N = 2002), a table of regression equations (Table 4), and a table of indirect effects from a parallel mediation model with bootstrap confidence intervals (Table 5, PROCESS Model 4). The qualitative interview coding (Table 2) and the nine interview excerpts contain no recomputable numbers and are outside the scope of this audit.

The source PDF has 25 pages; the quantitative results appear on PDF pages 11 to 15. The canonical source is the open-access eprint copy named above, and the snapshot hash identifies the exact file that was read. All printed statistics are reported to two or three decimals. Table 3 gives N = 2002 for every correlation, so no pairwise deletion changes the denominator. No supplement, registration record, or raw dataset was available, so every check below uses only printed values.

## Audited Claims & Verbatim Quotes

Three groups of printed claims were audited.

First, Table 4, row 4, reports a three-predictor regression of engagement on teacher enthusiasm, enjoyment, and boredom: standardized coefficients .224, .489 and -.097, R-squared .485, and tolerances .623, .538 and .809. Verbatim source for these values (page 13): "22.3*** .538 1.860 boredom -.097 -.227" together with "4. Teacher enthusiasm engagement .696 .485 626.8*** .224 .399 11.0***" in the same printed block.

Second, Table 4, rows 1 to 3, report three bivariate regressions with R, R-squared, F, standardized beta, unstandardized B and t. Verbatim source (page 13): "2. Teacher enthusiasm enjoyment .613 .376 1206.7*** .613 1.501 34.7***" and "3. Teacher enthusiasm boredom .247 .061 130.1*** -.247 -.188 -11.4***".

Third, the correlations used as inputs come from Table 3 (page 11): "2. Enjoyment .613** - [7-77] 54.50 12.02" and "3. Boredom -.247** -.436** - [3-21] 8.51 3.74" and "4. Engagement .548** .668** -.366**". The methods sentence that introduces the regressions reads: "The results of the multiple regressions are displayed in Table 4." (page 12).

Table 5 (page 15) reports the total indirect effect .324, the enjoyment path .300, the boredom path .024, and the shares 59.12%, 54.73% and 4.39%. These values are treated as printed and are recomputed in the deterministic section.

## Deterministic Forensic Verification

Four kernel rows were run and all four were sealed as REPRODUCED_CLEAN. Each sealed row is listed below with the kernel's output.

Row A reconstructs the Table 4 row 4 coefficients from the Table 3 correlation matrix with the closed-form OLS identity at three-decimal rounding. The feasible intervals are 0.2234 to 0.2268 for enthusiasm (printed .224), 0.4854 to 0.4892 for enjoyment (printed .489), and -0.0993 to -0.0965 for boredom (printed -.097). The feasible R-squared interval is 0.4837 to 0.4857 (printed .485). The printed correlation matrix is positive semi-definite, with a smallest eigenvalue of 0.309.

Row B covers Table 4 row 1 (engagement on enthusiasm, beta .548, t 29.2, F 857.3, R-squared .300, N = 2002). The kernel accepted the printed t value within its tolerance. The implied t from beta and R-squared is 29.28, which sits 0.08 above the printed value; this is discussed under falsification.

Row C covers Table 4 row 2 (enjoyment on enthusiasm, beta .613, t 34.7, F 1206.7, R-squared .376). The kernel's implied t from beta and R-squared is 34.715 and the implied R-squared from the printed t is 0.3758.

Row D covers Table 4 row 3 (boredom on enthusiasm, beta -.247, t -11.4, F 130.1, R-squared .061). The kernel's implied t from beta and R-squared is -11.3985.

Derived values computed by hand and not sealed: for Table 4 row 4, t = beta times the square root of (df times tolerance divided by (1 minus R-squared)), with df = 1998. This gives 11.07 for enthusiasm (range 10.98 to 11.16 over the feasible intervals; printed 11.0), 22.26 for enjoyment (range 22.15 to 22.36; printed 22.3), and -5.49 for boredom (range -5.56 to -5.41; printed -5.4). F(3, 1998) from the reconstructed R-squared is 626.5 (range 624.0 to 629.0; printed 626.8 in the table and 626.9 in the text).

Mediation arithmetic (derived, not sealed): a1 times b1 is .613 times .489, which equals .2998 (printed .300). a2 times b2 is (-.247) times (-.097), which equals .0240 (printed .024). Their sum is .3237 (printed .324). The direct effect .224 plus the indirect .324 equals .548, the printed total effect. The share .324 divided by .548 is 59.12%, matching the printed value. The share a1b1 divided by c is 54.70%, with bounds 54.55% to 54.85%, against the printed 54.73%. The share a2b2 divided by c is 4.37%, with bounds 4.34% to 4.40%, against the printed 4.39%.

Not recomputed: the BCa bootstrap intervals in Table 5 and the C1 contrast (printed .491, interval .396 to .590). These require the PROCESS run on the raw data, which was not available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the parallel mediator model using printed standardized values from Table 4 and Table 5. The enjoyment path carries most of the indirect effect. Under the printed rounding, the enjoyment path ranges from .2992 to .3003, so the printed .300 is stable to rounding. The boredom path is small, and its printed share of 4.39% is stable within 4.34% to 4.40%.

For a counterfactual, suppose the printed enthusiasm-to-enjoyment coefficient had been .6125 or .6135, the edges of its rounding interval. The enjoyment path would then move only between .2992 and .3003, and the share would stay between 54.55% and 54.85%. No value inside the printed rounding bounds changes the reading of which path carries the indirect effect. The total effect c is printed as .548 in Table 4 row 1 and in Figure 1, and it equals the direct effect .224 plus the indirect effect .324 to within rounding, so the same identity holds for the printed values.

Sources for each value: the Table 3 correlations, Table 4 coefficients and R-squared values, and Table 5 indirect effects are printed. The F, t, tolerance, and product values above are derived by hand or by the kernel. The paper's Figure 1 was not read as an image; its values are the same as the printed Table 4 and Table 5 values.

## Falsification Checks & Alternative Explanations

The printed coefficients are cross-sectional correlations and regressions. They are compatible with the mediation reading in the paper, but the reconstruction shows only that the printed numbers agree with one another. It does not establish the direction of influence, and an alternative reading in which engagement affects enjoyment and enthusiasm is not ruled out by these numbers.

Minor differences inside the kernel tolerance, listed for transparency; all four sealed checks pass. First, Table 4 row 1 prints t = 29.2 while the R-squared and F values imply t = 29.28. The difference is 0.08, which the kernel accepts within its tolerance and which matches the pattern of a truncated printed value. Second, the text gives F(3, 1998) = 626.9 for the three-predictor model while Table 4 gives 626.8; both lie inside the feasible range 624.0 to 629.0. Third, the enjoyment share is printed as 54.73% and recomputed as 54.70%; the difference is within the bounds of the printed correlations.

Near-threshold rows: the boredom t value (printed -5.4, derived range -5.56 to -5.41) overlaps the printed rounding interval only at its edge, and the tolerance for enthusiasm (printed .623, feasible .6231 to .6244) sits at the lower edge of rounding. Both are consistent with the printed values. The boredom BCa interval (printed .0128 to .0374 around a point estimate of .024) is asymmetric, as bootstrap intervals are expected to be, so its midpoint of .0251 is not evidence of a mismatch with the point estimate of .024.

Table 3 descriptive means and standard deviations were not tested with GRIM or GRIMMER. At N = 2002 the two-decimal means are consistent with almost any integer sum, so the test is not informative for this table.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the four sealed checks: the Table 4 row 4 coefficients and R-squared reconstructed from the Table 3 correlations, and the three bivariate regressions in Table 4 rows 1 to 3. It does not cover the bootstrap confidence intervals in Table 5, the PROCESS output, the qualitative coding in Table 2, the sample description, or the theoretical interpretation of the mediation.

All checks rest on printed values at two or three decimals, so every conclusion is bounded by the rounding of the printed numbers, which the report states explicitly. No raw data were available, so no quantity that depends on the individual-level data was recomputed. The verdict is limited to internal numerical consistency of the printed statistics and does not evaluate whether the design supports the causal interpretation.

Counts: four kernel rows were run and four were sealed. Derived values listed above were computed by hand; they are not sealed checks.
