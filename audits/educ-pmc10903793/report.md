# Audit Report: The impact of environmental education at Chinese Universities on college students' environmental attitudes

- Work ID: `educ-pmc10903793`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0299231`
- PMCID: `PMC10903793`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc10903793` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10903793&retmode=xml` (cached JATS full text, sealed as the canonical source)

The paper is a cross-sectional online survey of 398 valid responses from Chinese college students (400 responses received). It measures environmental attitudes (EA), subjective norms (SN), perceived behavioral control (PBC) and school curriculum education (SCE) with four-item Likert scales, then reports Table 1 (sample composition), Table 2 (scale reliability), Table 3 (item distributions), Table 4 (one-way comparisons by demographic group), Table 5 (scale means), Table 6 (correlations) and Table 7 (a linear regression of EA on SN, PBC and SCE). Two supplementary items are listed for the article; neither was retrieved (not downloaded). Precheck found no retraction, no trial registration and no data-availability conflict in the cached record.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition, the subgroup means in Table 4, the regression coefficients and R-squared in Table 7, and the t statistics in Table 4. Verbatim anchors used: "A total of 398 valid replies were kept for analysis after incorrect data was removed" (Methods); "Male 214 53.8 Female 184 46.2" (Table 1); "EA 4.45 4.35" and "Std. Deviation 0.58 0.53" (Table 4); "SN 0.367 0.047 0.377" and "R 2 0.621" (Table 7); "The regression model with an R 2 value of 0.621" (Results); "One-way ANOVA was used to examine the effects of demographic variables" (Results).

## Deterministic Forensic Verification

Rows run and sealed: eleven checks were sealed, all reproducing (REPRODUCED_CLEAN). Four are contingency checks on the four Table 1 count blocks, each summing to the printed total of 398 with all printed percentages reproducing at one decimal. Four are subgroup-mean conservation checks on the raw Table 4 means (sex, educational level, hometown, monthly expenses); each reproduces the printed total mean of 4.40 with the n-weighted mean (derived). One is an OLS reconstruction from the Table 6 correlation matrix, which reproduces the Table 7 betas and R-squared within rounding. Two are t-test checks (sex, hometown) with df = 398 - 2 = 396 derived from the printed N; each recomputed p rounds to the printed value.

Run but not sealed: the two ANOVA F tests (education and expenses). Their printed p values reproduce from the printed F (derived 0.3114 and 0.1913), but the df are group-count based and are not printed. Recomputing F from the printed group means and SDs gives 1.06 (education) and 1.56 (expenses) against the printed 1.17 and 1.59; both printed values lie within the rounding envelope of the summary statistics (education 0.91 to 1.25; expenses 1.33 to 1.81; derived), so no discrepancy is claimed.

Eighteen nonzero Table 3 cells were run through GRIM at n = 398 on the percentage scale; none is infeasible. These are not substantive at this sample size and are not sealed. Table 3 row sums are 100.1, 100.0, 100.0 and 100.1 (derived), inside rounding of five printed values each.

Discrepancy seen and not sealed: the Table 7 PBC coefficient prints p = 0.002 with a single asterisk, while the footnote defines two asterisks for P < 0.01. The recomputed two-tailed p from t = 3.116 at df 394 is 0.00197 (derived). No kernel mode tests printed star levels, so this is listed, not sealed.

Verdict: REPRODUCED_CLEAN. Eleven substantive checks reproduce and none fails a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed check fails, so no counterfactual value is required. For the sensitivity of the Table 4 F tests, the rounding envelope of the printed group means and SDs (±0.005 on each) is wide: the education F ranges from 0.91 to 1.25 and the expense F from 1.33 to 1.81 (derived). Both printed F values sit inside these envelopes, so the summary statistics cannot distinguish them. The regression check is most sensitive to the R-squared: the feasible interval from the printed correlations is 0.6209 to 0.6231 (derived), which contains 0.621. The reconstructed F of 216.14 at R-squared 0.622 (derived) and the printed 215.486 differ by rounding of R-squared; at R-squared 0.6212 the F is 215.4 (derived). Printed values: all table cells, the text values and the N of 398. Derived values: the recomputed p values, the subgroup weighted means, the feasible intervals and the GRIM outcomes.

## Falsification Checks & Alternative Explanations

For the Table 1 blocks the alternative considered was a different denominator. The Methods state that 398 valid replies were kept, and every block sums to exactly 398 with percentages that reproduce on that denominator, so no alternative denominator is needed.

For the subgroup means the alternative considered was an unweighted average or a different total. The Results give the total as 4.40 for each column of Table 4, and the n-weighted average of the printed subgroup means reproduces it. The t tests were checked against a pooled-variance Student test at df 396; the Methods do not name the test variant, so a Welch test with a non-integer df would give a different p, and is not claimed here.

For the regression the alternative considered was that the betas come from raw rather than standardized data. The Table 7 columns labelled as standardized betas reproduce from the correlation matrix; the unstandardized B values are not checked, because the standard deviations of the items are not printed. The text's ranking of predictors (SN, then SCE, then PBC) matches the printed betas.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached full text. Supplementary data were not retrieved (not downloaded), so no item-level data were recomputed. Two ANOVA F tests and one star level are listed and not sealed for the reasons above. The unadjusted correlations in Table 6 were checked only through the regression reconstruction, not individually against item data. The verdict is limited to the internal arithmetic consistency of the printed numbers and does not assess the substantive conclusions of the study.
