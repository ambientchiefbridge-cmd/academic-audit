# Audit Report: Multiple blood feeding in mosquitoes shortens the Plasmodium falciparum incubation period and increases malaria transmission potential.

- Work ID: `nutr-pmc7774842`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.ppat.1009131`
- PMCID: `PMC7774842`
- Journal: PLoS pathogens

## Target Work & Canonical Source Anchors

- `pmc_pmc7774842` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7774842&retmode=xml` (SHA-256: `6ff6451cd6b4e8c84e3495cf32f50d54be80eb52a33ce23cb191479c77c82744`)

The target is a 2020 PLoS Pathogens research article (DOI 10.1371/journal.ppat.1009131) reporting experiments in Anopheles gambiae females infected with Plasmodium falciparum (NF54). Females were fed once or twice, with the second uninfected blood meal given at 3 days post infectious blood meal (pIBM). The study measures oocyst size at 7 days pIBM, sporozoite prevalence in salivary glands at 8, 10 and 14 days pIBM, and an EIP50 estimate from logistic curves fitted to the prevalence data. Groups include ds GFP controls and ds Lp-silenced females. The cached JATS XML for this source contains no tables and five figures. The precheck recorded 14 supplementary files and 16 figure blobs; none of them were opened in this audit. The data deposit link in the article points to a GitHub repository, which was not accessed.

The track field in the scaffold reads `nutrition-epi`, while the article's own subject metadata is Epidemiology and the content concerns vector biology. The track value was kept as assigned and is noted under limitations.

## Audited Claims & Verbatim Quotes

The abstract states that the additional blood feed shortens the extrinsic incubation period by a printed amount: "thereby shortening the EIP (reduction of 2.3 ± 0.4 days)." The results give the sporozoite prevalence comparisons that underlie the EIP50 estimate: "we detected sporozoites in 33% of control 2BF females compared to 3% in control 1BFs" at 8 days pIBM, and "with 84% of ds GFP 2BF mosquitoes harboring sporozoites compared to 40% of 1BF females" at 10 days pIBM. The chi-square statistics for these comparisons are printed as "8 d, χ 2 = 15, d.f. = 3, p = 0.0018" and "10 d, χ 2 = 43, d.f. = 3, p<0.0001". The EIP50 comparisons are printed as "(z test, Z = 5.7, p<0.0001)" for the ds GFP controls and "(z test, Z = 5.3, p<0.0001)" for the ds Lp-depleted females.

The statistical methods state: "Graphpad Prism 8.0 was used to calculate EIP (using logistic regression curves), Z tests, Fisher’s exact tests and χ 2 tests ( S3 and S4 Tables ). A significance value of 0.05 was used as a threshold in all tests." The methods do not state whether z tests are one-tailed or two-tailed.

The text also gives two fold values: "We calculated that females were 15-fold and 7.7-fold, respectively, more likely to have sporozoites in their salivary glands at these early time points." These are treated below as derived quantities, not as checks.

## Deterministic Forensic Verification

Four `nhst` checks were run. Each takes the printed test statistic and degrees of freedom, recomputes the p-value analytically with the repository verifier, and compares it with the printed p-value at the printed number of decimals.

- chk-1, chi-square, 8 days pIBM: statistic 15, df 3, printed p = 0.0018 (equality at 4 decimals). Recomputed p = 0.001817. Consistent.
- chk-2, chi-square, 10 days pIBM: statistic 43, df 3, printed p < 0.0001. Recomputed p = 2.46 × 10^-9. Consistent.
- chk-3, z test, ds GFP EIP50: Z = 5.7, two-tailed, printed p < 0.0001. Recomputed p = 1.20 × 10^-8. Consistent.
- chk-4, z test, ds Lp EIP50: Z = 5.3, two-tailed, printed p < 0.0001. Recomputed p = 1.16 × 10^-7. Consistent.

No decision flip at alpha 0.05 was found for any of the four checks. The chi-square checks were run as statistic-to-p mappings only. The group counts that would form the contingency tables are not printed in the cached text, so a table-level recomputation from counts was not possible. Degrees of freedom of 3 are consistent with a four-group comparison, but the number of groups is not stated in the text.

The following values are derived from printed numbers and are not checks. For the 8 days comparison, the risk ratio from the printed percentages is 33/3 = 11.0, with bounds 9.3 to 13.4 when each whole-number percentage is allowed ±0.5. The odds ratio from the same percentages is 15.9, with bounds 13.3 to 19.6. For the 10 days comparison, the risk ratio is 84/40 = 2.1 (bounds 2.06 to 2.14) and the odds ratio is 7.9 (bounds 7.4 to 8.4). These values come from printed percentages; no figure image was read to obtain them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four checks as a chain from printed statistic to recomputed p-value to comparison with the printed bound. The counterfactual question for each check is how far the printed statistic could move before the verdict changed. For the 8 days chi-square test, a statistic between 14.96 and 15.08 reproduces the printed 0.0018 at four decimals, so the printed 15 lies inside that window. For the 10 days chi-square test, any statistic above 21.11 satisfies the printed p < 0.0001 bound. For the two z tests, any absolute z above about 3.89 satisfies the printed p < 0.0001 bound under a two-tailed test, and the printed 5.7 and 5.3 are well above that.

The EIP reduction values were also checked for internal arithmetic. The text prints a 2.3 ± 0.4 day reduction with a 21% reduction, which implies a control EIP50 of about 10.95 days (bounds 10.47 to 11.46, from the printed precision of 2.3 days and 21%). The ds Lp comparison prints 2.4 days and 20%, which implies about 12.0 days (bounds 11.46 to 12.56). The baseline EIP50 values are not printed in the text, so these are implied values and were not compared with any printed figure.

## Falsification Checks & Alternative Explanations

Each check cites the methods sentence that names the test family. The required falsification field for a clean nhst verdict is the methods quote, and all four checks cite the same sentence, which names Z tests and chi-square tests.

Two alternative readings of the fold values were considered. Under the first, "15-fold" and "7.7-fold" are odds ratios. The odds ratios derived above are 15.9 (bounds 13.3 to 19.6) and 7.9 (bounds 7.4 to 8.4), which are consistent with the printed values. Under the second, they are risk ratios. The risk ratios derived above are 11.0 and 2.1, which are not consistent with the printed values. The sentence uses the phrase "more likely", which is ordinarily read as a risk ratio. This wording difference is recorded as a discrepancy and was not counted as a defect.

A third alternative is that the z tests are one-tailed. The methods do not say. A one-tailed p-value is half the two-tailed value, so the printed bounds of p < 0.0001 would still hold for both tests. The verdict does not depend on this choice.

## Limitations & Scope of Verdict

The verdict covers four printed inferential tests and the arithmetic of the printed percentages and EIP values. It does not verify the primary data, the group sizes, the logistic curve fits, the linear mixed models in the supplementary tables, or the modelled basic reproduction number R0 described in the abstract. The abstract's R0 range of 10.1% to 12.1% was not recomputed.

Supplementary tables S1 to S4 and the GitHub data deposit were not opened. Figure images were not read, so no value in this report was taken from a figure. The counts needed for a contingency recomputation are not in the cached text. The track value `nutrition-epi` was kept as assigned, although the subject matter is mosquito and parasite biology. The verdict REPRODUCED_CLEAN applies to the four printed tests only and is not a statement about the broader study.
