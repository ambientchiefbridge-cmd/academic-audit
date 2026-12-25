# Audit Report: Trajectories of procrastination among Swedish University students over one academic year

- Work ID: `educ-pmc11481787`
- Track: `education-policy`
- DOI: `10.1186/s40359-024-02072-2`
- PMCID: `PMC11481787`
- Journal: BMC Psychology (2024)

## Target Work & Canonical Source Anchors

- `pmc_pmc11481787` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11481787&retmode=xml`

The paper is a cohort study of 1410 Swedish university students who completed web surveys at four time points over one academic year (late, mid, after and early semester). Procrastination was measured with five items from the Pure Procrastination Scale (range 5 to 25), and trajectories were estimated with generalized estimating equations. The cached JATS XML contains one table (Table 1, baseline characteristics stratified by gender identity, perfectionistic concerns and perfectionistic strivings) and five figures. Precheck returned tables=1, figures=5, nhst_scanned=0 and supplements=1. Table 1 prints counts and percentages, so it is recomputable. The paper was therefore not released and was taken through the seal path.

## Audited Claims & Verbatim Quotes

The audited claims are the sample partitions printed in Table 1: gender, perfectionistic concerns, perfectionistic strivings, education type, highest parental education and place of birth, together with the gender splits by perfectionistic concern. Each sealed check binds its inputs to verbatim quotes from the Table 1 block and, for the sample size, to the header row that prints n = 1410. The Methods sentence that excludes participants with another gender identity (n = 9) is quoted as the falsification anchor. Text claims about the trajectories are paraphrased and listed in the verification section.

## Deterministic Forensic Verification

Eight checks were sealed, all as claim_consistency flow checks in REPRODUCED_CLEAN form. Each check asks whether the printed parts add to the printed total under the one-unit partition rule.

- Gender partition: 795 + 606 + 9 = 1410. Percentages 56 + 43 + 1 = 100 round from the counts (795/1410 = 56.4%, 606/1410 = 43.0%, 9/1410 = 0.6%).
- Perfectionistic concerns: 698 + 712 = 1410.
- Perfectionistic strivings: 686 + 724 = 1410.
- Education type: 240 + 944 + 224 + 2 = 1410.
- Highest parental education: 1026 + 384 = 1410.
- Place of birth: 1102 + 23 + 98 + 187 = 1410.
- Female counts by perfectionistic concern: 440 + 355 = 795.
- Male counts by perfectionistic concern: 255 + 351 = 606.

All eight pass. Two derived counts were used only to test internal coherence and are not printed: other-gender participants number 3 in the high-concern group (698 - 440 - 255) and 6 in the low-concern group (712 - 355 - 351), totalling 9, which matches the printed other-gender count.

Several text-level claims were run by hand and were not sealed, because the kernel has no matching mode or because the two sides are not the same quantity:

- Table 1 procrastination means. The overall mean 13.4 is consistent with the group means 13.2 (female), 13.5 (male), 14.4 (high concern), 12.3 (low concern), 13.2 (high strivings) and 13.5 (low strivings) once rounding bands are applied. The implied mean for the 9 other-gender participants falls between about 9 and 40, so the figures are feasible but cannot be bound to a kernel mode.
- Age. The group age means (23.5 female, 22.8 male, 23.1 high concern, 23.3 low concern) weight to about 23.2 overall, matching the printed 23.2 and the text's "23 years".
- Response rates. 1328/1410 = 94.2%, 1197/1410 = 84.9% and 1126/1410 = 79.9%, matching the printed 94%, 85% and 80%.
- Recruitment. 1410/11761 = 12.0%, matching the printed "only 12% of the invited students".
- Late-to-After difference. The Discussion says the differences were "only 0.4 points or less". The printed observed means 13.4 and 12.9 differ by 0.5, with a rounding band of 0.4 to 0.6. The 0.4 figure matches the model-based estimates (13.4 minus a slope of -0.4 gives 13.0), a different quantity. Not sealed.
- Gender difference at late semester. The Results give 0.4 (95% CI -0.1 to 1.0). The printed observed means give 13.5 - 13.2 = 0.3, with a band of 0.2 to 0.4. The Results figure is a model-based estimate with no covariates, so it cannot be matched to the observed means. Not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a partition check, a change to any one printed count would need to be offset by a change in another printed count or in the printed total for the sum to fail. The Table 1 checks are closed: each printed total is the sum of the printed parts, and each split reconciles with its margin, so no single printed number is the only source of a mismatch. Shifting one count by one unit (for example 795 to 796 for female gender) would break the gender partition (796 + 606 + 9 = 1411), which confirms that the sums are tight rather than loosely rounded. The derived other-gender counts (3 and 6) are the only unprinted values involved, and they are fixed by the printed totals.

The text-level sensitivity is different. The 0.4 late-to-After figure changes from 0.4 to 0.5 when the observed means are used rather than the model estimates, and the gender difference shifts from 0.3 to 0.4 across the rounding band. Neither change alters the study's main reported pattern, which is that mean procrastination was stable across the year and that perfectionistic concerns were associated with higher levels at every time point.

## Falsification Checks & Alternative Explanations

An alternative explanation for a sum mismatch would be a missing category printed elsewhere. The footnotes state that the "other gender" group is collapsed and that the education "other" category (2) is not cross-tabulated. Both footnotes account for the unprinted categories, and the totals reconcile with them, so no missing category is needed to explain the partitions.

A second alternative is that the gender-moderation analyses used a different N (1401 after excluding the 9 participants with another gender identity). The Methods state this exclusion explicitly and cite n = 9, which matches Table 1. The Results do not print an N for the gender models, so this is a reporting gap rather than a numerical conflict.

For the interaction p-values (0.42, 0.76 and 0.16), the paper gives no F statistic or degrees of freedom, so the nhst kernel cannot test them. These are reported as untested.

The strivings result is described in the Discussion as playing no role. The Results report a slope difference of -0.4 with a 95% CI of -0.8 to 0.0 at the mid and after time points, and an overall interaction p of 0.16. The reading is interpretive, not arithmetic, and was not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached JATS XML. It checks the internal arithmetic of Table 1 and records text claims that do not reconcile with printed values. It does not verify the GEE models, the estimated means, the confidence intervals or the supplemental eTables, none of which are present in the XML. The raw data are restricted by the authors and cannot be tested.

Text items that were not sealed, with reasons: the Late-to-After "0.4 points or less" statement (observed means differ by 0.5, model estimates by 0.4); the late-semester gender difference of 0.4 (model-based, observed means give 0.3); the Methods description of the FMPS scale (the 5-point 1-to-5 and 6-point 0-to-5 descriptions do not agree with each other); the unprinted N for gender-moderation models (1401 implied); and the interaction p-values, which lack test statistics. These are listed so a reader can check them against the full text and the supplement.
