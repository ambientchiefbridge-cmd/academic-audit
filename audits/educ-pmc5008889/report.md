# Audit Report: Science That Matters: The Importance of a Cultural Connection in Underrepresented Students' Science Pursuit

- Work ID: `educ-pmc5008889`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-01-0067`
- PMCID: `PMC5008889`
- Journal: CBE life sciences education (2016)

## Target Work & Canonical Source Anchors

- `pmc_pmc5008889` (`jats_xml`): JATS full-text XML from PubMed Central, cached as `PMC5008889_fullText.xml`. Body text is located with the `.//body` xpath used by the quote locators.

The target paper is a 2016 mixed-methods study of 249 first-semester freshmen at a large public university. A longitudinal survey measured perceptions that a science career would fulfil prosocial goals at the start of the semester, science identity and career interest at the end. Eleven focus groups with 67 students followed. The paper reports four tables: Table 1 (means and SEs for four generation-by-ethnicity groups at two times), Table 2 (bootstrap indirect-effect intervals), Table 3 (focus-group coding counts) and Table 4 (quoted excerpts). The XML has no printed page numbers, so locators are given by text.

## Audited Claims & Verbatim Quotes

Three printed numeric claims were sealed as checks. Each quote is a short verbatim anchor from the body text.

1. Generation main effect on prosocial beliefs, F(1, 231) = 4.45, p = 0.036 (`chk-1`).
2. Focus-group composition: 31 Latino (46%), 23 Asian (34%) and 13 white (19%) of 67 participants (`chk-2`).
3. Latino focus-group students reporting broader prosocial goals: 17 of 21 FG (81%) and 10 of 10 CG (100%) (`chk-3`).

The methods anchors are the focus-group sample sentence, the sentence that introduces the generation main-effect test, and the content-analysis procedure sentence. Table 1 caption and the partial-correlation statements are discussed below and were not sealed.

## Deterministic Forensic Verification

Rows run: 3 kernel checks sealed (one `nhst`, two `contingency`), plus four partial-correlation p values run through the `nhst` kernel as `r` tests. Rows sealed: 3. Rows clean: 3. The four partial-correlation rows returned MINOR_NHST_DRIFT and are not sealed.

`chk-1` (F test). The kernel recomputes p = 0.03598 for F(1, 231) = 4.45, which lies inside the interval implied by a printed 0.036. The printed p-decision holds. The F value is printed to two decimals; the recomputed p is within rounding of the printed value.

`chk-2` (composition). The three printed counts sum to 67, the stated total. Recomputed shares are 46.3, 34.3 and 19.4 percent, which round to the printed 46, 34 and 19 percent. The printed total of 67 matches the Table 3 total. The check reconciles counts with printed shares.

`chk-3` (Latino FG and CG). The FG shares are 17 of 21 (80.95 percent, printed 81) and the CG shares are 10 of 10 (100 percent). The table row totals 21 and 10 reconcile with the text sentence and with the Latino counts in the focus-group methods (21 FG and 10 CG Latino participants). The zero cell (CG non-endorsement) is derived as 10 minus 10. Chi-square is not claimed for this check; the kernel reports p-values only for information.

Partial correlations (not sealed). Each printed p was compared with the p recomputed from the printed r and df. FG-URM: r = 0.31, df 75, printed p = 0.016, recomputed p = 0.0061. CG-URM: r = 0.18, df 34, printed p = 0.350, recomputed p = 0.293. FG-WR: r = -0.15, df 35, printed p = 0.438, recomputed p = 0.376. CG-WR: r = -0.11, df 89, printed p = 0.390, recomputed p = 0.299. All four significance decisions are unchanged. Under the audit rules these are p mismatches that do not change the decision and are listed here, not counted.

Table 1 sums. Group Ns are 92, 38, 37 and 78, which sum to 245. The Participants paragraph states 249. The four-person difference is not declared as missing or excluded.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarises the three sealed checks and the items left unsealed. The rounding sensitivity of each sealed check is small. For `chk-1` the printed p of 0.036 lies in the interval 0.03587 to 0.03608 for an F of 4.45, so a different p rounding would not change the check. For `chk-2` and `chk-3` the printed shares are integers, so each count bounds its share to within half a percentage point; all printed shares sit inside those bounds.

Three values are derived rather than printed, and each is labelled in the bindings: the CG non-endorsement cell of `chk-3` is 10 minus 10, the FG non-endorsement cell is 21 minus 17, and the Table 1 group total of 245 is a sum. No value was read off a figure image.

Discrepancies not counted. Each item below was computed in this audit and was not sealed.

- Model R-squared and F. The science-identity model reports R2 = 0.46 with F(7, 185) = 26.65. For seven predictors and df 185, the implied F is 22.06 to 22.97 across the rounding interval of R2, and the printed F implies R2 = 0.502. The career-interest model (R2 = 0.61, F(4, 188) = 73.81) is consistent (implied F 71.99 to 75.08). The kernel has no multi-predictor R2-F check. The paper does not state the standard-error type used in its regression-based mediation models; a heteroscedasticity-consistent F would not follow the R2-F identity. The mismatch is therefore not deterministic and is not counted.
- Sample sizes across analyses. The science-identity and career-interest models both imply N = 193. The partial correlations imply N = 78, 37, 38 and 92 (sum 245). The text reports 207 completing the time-2 survey, 90 of them URM. The partial-correlation df imply 115 URM participants (78 FG-URM and 37 CG-URM), which exceeds the 90 URM time-2 respondents. The paper does not state the analysed N for any of these models.
- Table 1 caption. The caption reads that none of the differences are statistically significant, while the text reports a significant generation main effect at p = 0.036. The caption's scope is not defined.
- Table 2 intervals. The bootstrap intervals contain their point estimates, which is consistent with the text. Containment alone is not substantive, so the intervals were not counted.

## Falsification Checks & Alternative Explanations

For `chk-1`, the printed F test was checked against the kernel p. A different denominator or correction is not implied by the paper, and none was needed to reproduce the printed p. For `chk-2` and `chk-3`, the alternative of a different denominator would change the printed percentages, and the printed denominators (67, 21 and 10) match the paper's own totals, so no alternative denominator was needed. Yates and Fisher variants are not relevant because no chi-square test is claimed for these count checks.

The discrepancies listed above have benign alternatives the paper does not rule out. The sample-size mismatch could reflect analysis on a different subsample, undeclared listwise deletion, or a different reporting convention for time-2 completers; the paper does not say which applies. The R-squared mismatch could reflect a model with additional terms, an adjusted R-squared, or a different F. The partial-correlation p mismatches could reflect a different df convention or a different test. Each alternative is unstated in the paper, so none is treated as resolving the mismatch, and none of these items is deterministic enough to count.

The Table 1 "none significant" caption is best read as a statement about time-1 comparisons, but the text's main effect at p = 0.036 is not reconciled with it in the paper, and the audit does not resolve it.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three sealed checks: one F p-value and two composition counts. It does not extend to the Table 1 means and SEs, which were not recomputed because the number of scale items is not stated and GRIM feasibility cannot be tested without it. It does not extend to the partial correlations, which returned p mismatches that do not change the significance decision, or to the bootstrap intervals in Table 2, which were checked only for containment.

Several printed quantities are flagged rather than counted: the R-squared to F mismatch for the science-identity model, the sample sizes that do not line up across analyses, and the Table 1 caption. None of them is counted, and none bears on the three sealed checks. The verdict assumes the printed counts in the text and Table 3 describe the same focus-group sample. The paper has no supplement, and none was examined.
