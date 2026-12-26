# Audit Report: Validation of the Multidimensional Scale of Perceived Social Support (MSPSS) in Diné bizaad (Navajo): randomized comparison of a community translation versus a forward translation.

- Work ID: `psyc-pmc13721562`
- Track: `psych-behavior`
- DOI: `10.1186/s40359-026-05285-9`
- PMCID: `PMC13721562`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

This audit covers a 2026 randomized comparison of two Diné bizaad (Navajo) translations of the 12-item Multidimensional Scale of Perceived Social Support (MSPSS). Two hundred bilingual participants were randomized 1:1 to a community-engaged translation (Community arm) or a forward translation (Forward arm). Each arm was analysed by confirmatory factor analysis with a robust MLR estimator and listwise deletion, and subscale reliability was assessed with Cronbach's alpha. The canonical source is the PMC JATS XML listed below. Its main text, Tables 1 to 5 and the abstract were used. The supplementary files and the figure images were not retrieved, so no value was read off an image.

- `pmc_pmc13721562` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13721562&retmode=xml` (SHA-256: `fa08fc941a50d3b502333d0014ae9418f49ce00814a0efc9104f3c51ec8bc01a`)

## Audited Claims & Verbatim Quotes

Table 2 prints, for each of the 12 items and each arm, a count n, a mean M and a standard deviation SD. The printed n values run from 96 to 100. The items use a 1-to-7 integer scale, which the Methods state in these words: a Likert-type scale that ranges from a minimum score of one to a maximum score of seven. Each of the 24 item cells was tested for arithmetic feasibility with the GRIMMER check. The abstract and Results state that both translations adequately fit the three-factor structure, that the Forward arm showed better incremental indices and SRMR, and that the Community arm showed better RMSEA and chi-square/df. Table 4 prints the scaled chi-square/df, CFI, TLI, RMSEA and SRMR for each arm, with Community chi-square/df 2.22, CFI 0.856, RMSEA 0.120 and Forward chi-square/df 2.38, CFI 0.885, RMSEA 0.140. Table 5 prints the Cronbach's alpha values for each subscale, and the Results give the ranges 0.72 to 0.78 (Community) and 0.87 to 0.89 (Forward), which match the printed values.

## Deterministic Forensic Verification

Rows run: 24 item cells in Table 2 (12 items, 2 arms), each checked by GRIMMER with n, the printed mean and the printed SD, on a 1-to-7 integer scale with one item per score. Sealed: 24 checks in total, all REPRODUCED_CLEAN. Each check finds at least one integer item sum that gives the printed mean at two decimals for that n (derived). The printed SD was passed to the same check and did not produce a failure. The direction and magnitude of the Table 4 fit differences were also compared with the text, and the direction matches for every index named in the abstract.

Not sealed, with the reason for each. (1) Table 4 RMSEA: the simple single-group relation, sqrt((ratio - 1)/(n - 1)), applied to the printed scaled chi-square/df with n = 96 gives 0.113 for the Community arm and 0.120 for the Forward arm (derived), against printed values of 0.120 and 0.140. This is not a contradiction. The table labels the chi-square as scaled and the RMSEA as robust, and the robust RMSEA also depends on a scaling correction factor that the paper does not print. The df of the statistic is not printed either. (2) Table 4 CFI and TLI: the baseline model chi-square is not printed, so the incremental indices cannot be recomputed. (3) Table 4 SRMR: not recomputable from the printed values. (4) Table 3 loadings: every printed estimate divided by its SE is at least 3.48 (derived), consistent with the printed p < 0.001 stars; the standardized loadings cannot be recomputed. (5) Table 2 subscale means: a subscale is a per-person average over four items, and the item n values differ, so the subscale mean is not a deterministic function of the printed item means. (6) Table 5 alpha: item covariances are not printed, so alpha cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks reproduce at the printed precision, so no counterfactual changes their verdict. For the unsealed RMSEA values, a robust RMSEA under a robust maximum likelihood estimator is the scaled value multiplied by the square root of the scaling correction factor. The printed values would follow from factors of about 1.13 (Community) and 1.36 (Forward), both derived. A factor above 1 is expected when item responses are not normally distributed, which is the reason the Methods give for using the robust estimator. The factors are not printed, so this account is consistent with the table but not confirmed.

## Falsification Checks & Alternative Explanations

Each GRIMMER check was tested with the printed n, not with the n in another column, and the arm-specific n values were taken from the same row. The mean and SD were tested against a 1-to-7 integer scale; if the items were scored with half points, the feasible set would be wider, so every printed value would still be feasible. The GRIMMER passes therefore do not depend on half-point scoring. The alternative explanation for the RMSEA gap is the robust correction described above; it cannot be tested from the printed text.

## Limitations & Scope of Verdict

The verdict covers the main text, Tables 1 to 5 and the abstract of the PMC JATS XML. It does not cover the supplementary files, the figure images or the raw data, none of which were retrieved. Twenty-four item-level checks were sealed, and all reproduce. Six rows (the Forward and Community RMSEA, the CFI and TLI, the SRMR, the loadings, the subscale means and the alpha values) are unsealed or inconclusive, with reasons given above. The verdict is REPRODUCED_CLEAN for the sealed checks only. It does not state that the unsealed fit values are correct or incorrect, and it does not evaluate whether the translation is valid. The printed values were compared with each other and with the methods as stated.
