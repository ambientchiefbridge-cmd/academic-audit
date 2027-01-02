# Audit Report: Relationship Between Parental Marital Conflict and Social Anxiety Symptoms of Chinese College Students: Mediation Effect of Attachment

- Work ID: `educ-pmc8450334`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.640770`
- PMCID: `PMC8450334`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8450334` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8450334&retmode=xml` (SHA-256: `41fa60ac72bc532120e8eaf207ed40676208984ce1cb88012931718cc698f2e1`)

The study is a cross-sectional survey of 707 undergraduate students in Xi'an, China (mean age 19.27, SD 0.97). It reports zero-order Pearson correlations among perceived parental marital conflict, parental attachment, peer attachment and social anxiety symptoms (Table 1), and a serial mediation model estimated in AMOS with 5,000 bias-corrected bootstrap resamples (Table 2). The cached JATS record contains two tables and one figure (Figure 2, path coefficients), which was not retrieved.

## Audited Claims & Verbatim Quotes

The abstract and results make claims about three things: the sign and size of the correlations in Table 1, the significance of the serial mediation pathways in Table 2, and the sample description in the Participants section. The abstract's sample size (N = 707) and age (mean 19.27, SD 0.97) agree with the Table 1 caption and the Participants section.

Verbatim quotes were taken with the desk quote tool from the cached JATS record. The correlation quotes include the printed stars, for example "-0.53 *** - 5. Peer attachment 48.53 13.19 0.16 *** -0.00 -0.21 ***". The table footnote reads "* p < 0.05 , *** p < 0.001, two-tailed ." The Data Analysis section reads "First, Pearson's correlation analysis was conducted to examine zero-order associations between all the study variables."

## Deterministic Forensic Verification

Eight correlations carry a star in Table 1. For each, the two-tailed p-value was recomputed from the printed r and the printed N of 707 (df = 705), using the t transformation of r. The recomputed p-values are: r = -0.09, p = 0.0167 (one star, p < 0.05 is consistent); r = 0.16, p = 1.9 x 10^-5; r = -0.53, p = 1.9 x 10^-52; r = -0.21, p = 1.7 x 10^-8; r = 0.42, p = 1.4 x 10^-31; r = 0.26, p = 2.2 x 10^-12; r = -0.38, p = 1.0 x 10^-25; and r = -0.34, p = 1.4 x 10^-20. The three-star values are consistent with p < 0.001. Each is sealed as a passing nhst check (`chk-r-*`), with the 707 and the constant 2 bound as a difference operation for df. Each check is sealed as REPRODUCED_CLEAN; the kernel's own recomputation is in the verify output.

The seven unstarred correlations (0.06, 0.03, -0.00, -0.01, -0.00, -0.02, -0.01) were also run by hand. Their two-tailed p-values are 0.11, 0.43, 1.00, 0.79, 1.00, 0.60 and 0.79, all above 0.05 as printed. They are not sealed: the paper prints no p-value for them, only the absence of a star, so an nhst check would bind a threshold rather than a printed statistic.

Table 2 indirect effects were compared with their printed intervals. Each printed estimate lies inside its 95% interval: 0.56 in (0.35, 0.81), -0.03 in (-0.13, 0.07), and 0.21 in (0.13, 0.30). The SE implied by each interval width (width divided by 3.92) is 0.117, 0.051 and 0.043, against printed SEs of 0.12, 0.05 and 0.05. Each is consistent with its printed SE once the two-decimal rounding of the bounds is allowed for; for the third row the allowed range is 0.041 to 0.046, which overlaps the printed SE's range of 0.045 to 0.055. The intervals are bias-corrected bootstrap intervals, so their asymmetry (for example the midpoint 0.58 for the estimate 0.56) is not a deterministic defect and no check is sealed on Table 2.

The demographic percentages were tested against the printed N of 707. Fourteen printed percentages were run (50.4, 28, 21.6, 18.8, 44.6, 28.7, 7.9, 33.9, 66.1, 83.7, 64.1, 34.4, 71.1 and 28.1). Each is reachable as an integer count out of 707 at its printed precision (for example 356 gives 50.4; 133 gives 18.8; 453 gives 64.1). The residence shares (50.4 + 28 + 21.6), grade shares (18.8 + 44.6 + 28.7 + 7.9) and field shares (33.9 + 66.1) each total 100.0. The procedure counts (225 returned plus 482 online responses) total 707, as stated.

The SEM fit values were checked against the RMSEA formula with N = 707. Model 1 (chi-square/df = 4.90) gives 0.0743 against a printed 0.074; Model 2 (4.27) gives 0.0681 against a printed 0.068. The SIAS scale (4.33) gives 0.0687 against a printed 0.069. These three agree.

Sealed checks: 8 in total, all passing. The verify output is reported in the final reply.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No kernel failure was found, so no counterfactual is needed for a finding. The sensitivity that matters is the degrees of freedom of the correlation tests. Using N = 707 gives df = 705. The weakest starred correlation is the Age by Gender value (t = -2.40). Its two-tailed p is 0.0167 at df = 705, 0.0263 at df = 20, 0.0374 at df = 10 and 0.0475 at df = 7; it crosses 0.05 only at about df = 6 or below. Only a sample far smaller than the printed 707 could change its one-star status, and the paper prints N = 707 throughout.

For the scale-level RMSEA values, the formula RMSEA = sqrt((chi2/df - 1)/(N - 1)) gives 0.0765 for the CPIC scale (chi2/df = 5.13) against a printed 0.074, and 0.0696 for the peer-attachment scale (chi2/df = 4.42) against a printed 0.069. If the scale-level fits were computed on a different sample, these values would be consistent with that sample, and the paper does not state which sample was used. The discrepancy is therefore recorded here and not sealed.

For the mediation results, the bootstrap intervals cannot be recomputed from the printed estimates. Any counterfactual about the indirect effects would need the bootstrap draws, which are not printed.

## Falsification Checks & Alternative Explanations

The methods quote required for each passing check is the Data Analysis sentence above. No covariates are named for Table 1, so the correlations are zero-order. The footnote states two-tailed tests. The kernel's df binding uses N = 707 from the Table 1 footnote and the constant 2 from the Table 1 column header, which is the standard df = N - 2 for a Pearson r.

Text against table: the Results state that the path from perceived parental marital conflict to peer attachment was not significant and was deleted in Model 2. Table 2 nevertheless reports the indirect effect "Perceived parental marital conflict -> Peer attachment -> Social anxiety symptoms" (estimate -0.03, SE 0.05, CI -0.13 to 0.07) for the final model. That row describes a path the text says was removed. This is a text-against-table mismatch about model structure. No kernel mode tests path-model structure, so it is recorded here and not sealed.

Unsealed items, each with the printed values:
1. Scale-level RMSEA for CPIC: printed 0.074, implied 0.0765 at N = 707 (chi2/df 5.13). Sample for scale-level CFA not stated.
2. Scale-level RMSEA for IPPA peer attachment: printed 0.069, implied 0.0696 at N = 707 (chi2/df 4.42). Sample not stated; the gap is at the rounding edge.
3. Scale-level RMSEA for IPPA parental attachment: printed 0.077, implied 0.0765 at N = 707 (chi2/df 5.13). This is at the rounding boundary and is consistent within rounding.
4. Father's education shares: high school or less 64.1% and bachelor's or above 34.4%, sum 98.5%. No missing count is printed and the paper does not state that the education item was complete for all 707 students. The shortfall of about 1.5% (about 11 students) is not sealed.
5. Mother's education shares: 71.1% and 28.1%, sum 99.2%. Same reason as item 4, with a shortfall of about 0.8% (about 6 students).
6. Parental attachment mean 55.12 (SD 14.79) and peer attachment mean 48.53 (SD 13.19). The Measures section describes sums of 50 items (parental) and 25 items (peer), each item on a 1 to 5 scale. Those scoring rules imply average item ratings near 1.1 and 1.9. Both means lie above the scale minima, so no bound is violated. The distribution is not a deterministic check, and the scoring is not explained further.
7. Table 2 is titled "Total and specific indirect effects" but prints no total indirect effect row.
8. Table 2 bootstrap intervals are asymmetric about their estimates (for example 0.56 with an interval midpoint of 0.58). This is consistent with bias-corrected bootstrap intervals and is not a defect.
9. The text-against-table conflict about the deleted peer-attachment path (described above).

Seven unstarred correlations and eight starred correlations were run. Of these, 15 correlations total were run; 8 were sealed as passing checks. Table 2: 3 intervals run, 3 contain their estimates, 0 sealed. Percentages: 14 run, 14 feasible at N = 707, 0 sealed. Sums: 5 sums run (residence, grades, fields, father's education, mother's education), 3 equal 100.0, 2 fall short and are unsealed. RMSEA: 6 values run, 3 agree with N = 707 formula (Model 1, Model 2, SIAS), 3 not sealed.

## Limitations & Scope of Verdict

The audit covers the JATS full-text record of PMC8450334 and the cached source snapshot as retrieved. Figure 2 (path coefficients) and any supplementary material were not retrieved, so they are not downloaded and were not checked. Raw data are not printed, so no regression or bootstrap result could be recomputed from data. The verdict REPRODUCED_CLEAN means that the eight sealed correlation checks reproduce from printed values; it does not mean that every number in the paper was verified. The unsealed items listed above remain open. The verdict does not address the interpretation of the mediation model or its causal reading, which is outside a deterministic check.
