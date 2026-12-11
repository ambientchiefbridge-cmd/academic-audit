# Audit Report: Reading Skills and Reading Anxiety Symptoms in Youth.

- Work ID: `appl-pmc13722791`
- Track: `applied-econ`
- DOI: `10.1007/s10802-026-01518-y`
- PMCID: `PMC13722791`
- Journal: Research on child and adolescent psychopathology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13722791, recorded in the bundle snapshot as `pmc_pmc13722791` (SHA-256 `2a4fa73d3d8032d0ae1095e84cde743ccd442238f0d182a1750bfea01a5ccf0c`). The paper reports a study of 230 children aged 8.1 to 13.6 years (Table 1), of whom 110 are twin pairs according to the Table 3 caption. It relates a reading anxiety score (RASYC-R) to decoding, reading fluency and reading comprehension measures using mixed-effects linear regressions and likelihood-ratio comparisons of nested models (Tables 3 and 4).

The cached JATS metadata lists receipt on 2026-04-23, acceptance on 2026-10-26 and publication on 2026-10-30. The precheck counted four tables, no figures, one supplement file, no NCT identifiers and no linked code repositories. The cached data disclosure reads that the data are "not publicly available and not published elsewhere". The precheck reference-retraction lookup returned an HTTP 400 error, so the retraction status of the cited references was not established by this audit.

## Audited Claims & Verbatim Quotes

This audit covers the printed descriptive statistics in Table 2, the regression coefficients and variance components in Table 3, and the likelihood-ratio statistics in Table 4. The Results text describes the Table 4 comparisons as tests of whether a skill domain improves model fit "as indexed by log-likelihood". The Table 4 rows used as checks are:

- "ReadAnx ~ DEC ReadAnx ~ DEC + COMP 11.01 0.001**" (decoding model compared with decoding plus comprehension).
- "ReadAnx ~ DEC ReadAnx ~ DEC + FLU 6.74 0.009**" (decoding model compared with decoding plus fluency).
- "ReadAnx ~ FLU ReadAnx ~ FLU + DEC 1.19 0.275" (fluency model compared with fluency plus decoding).

The Table 2 rows used as checks are "PIAT Word Recognition raw score 230 48.3 11.9 22-76" and "SCARED Self-Report Total raw score 101 19.9 12.2 1-70".

Every quoted string above was returned by the verified `desk.py quote` lookup against the cached JATS source.

## Deterministic Forensic Verification

Five checks were run. All five returned REPRODUCED_CLEAN.

1. Table 4, decoding then comprehension (`nhst`, chi-square, df 1, printed statistic 11.01, printed p 0.001). The recomputed p is 0.00091, which is consistent with the printed value at three decimals.
2. Table 4, decoding then fluency (`nhst`, chi-square, df 1, printed statistic 6.74, printed p 0.009). The recomputed p is 0.00943, consistent at three decimals.
3. Table 4, fluency then decoding (`nhst`, chi-square, df 1, printed statistic 1.19, printed p 0.275). The recomputed p is 0.27533, consistent at three decimals.
4. Table 2, PIAT Word Recognition (`grim`, N = 230, mean 48.3, one decimal). Integer raw totals give a mean of 48.30 at N = 230, so the printed mean is arithmetically possible.
5. Table 2, SCARED total (`grim`, N = 101, mean 19.9, one decimal). The integer total 2,010 divided by 101 gives 19.90, so the printed mean is arithmetically possible. Both GRIM checks have no detection power: with N of 101 or more and one printed decimal, the spacing between achievable means (1/N) is smaller than the rounding step of 0.1, so every one-decimal mean is feasible. They are recorded for completeness, and the verdict rests on the three chi-square checks.

Values in this section are printed (the statistics, N and means), derived (the recomputed p-values from the chi-square distribution with one degree of freedom, and the GRIM totals), or computed by the verifier. No value was read off a figure image, because the paper contains no figures.

As an additional arithmetic reconciliation, not registered as a check, the Table 1 percentages reproduce integer counts at N = 230. Sex gives 114 female and 116 male, zygosity gives 69 monozygotic and 161 dizygotic, and the ethnicity categories sum to 230. The grade percentages sum to 226 counted youth, leaving 4 for the 8th grade, which is consistent with the printed "< 2%".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct comparison of each printed statistic with its reference distribution. The chi-square statistics are printed to two decimals, so each has a rounding band of plus or minus 0.005. Across the three checked rows, every recomputed p-value falls inside the band implied by the printed statistic and inside the rounding interval of the printed p-value. The mean checks show that each printed mean can be produced by some integer total at the stated N.

A sensitivity bound was computed for the one Table 4 row not counted as a check. The row with statistic 0.02 and printed p 0.881 has a rounding band for the statistic of 0.015 to 0.025. Over that band the recomputed p-value lies between 0.874 and 0.903, which contains the printed 0.881. The verifier's point test used the printed 0.02 and therefore flagged a minor drift, but that flag comes from the rounding of the printed statistic and is not counted here as a discrepancy. For the three counted rows the statistic would need to move by more than the printed rounding to change the verdict.

## Falsification Checks & Alternative Explanations

The alternative explanation tested is that the printed p-values were adjusted for multiple comparisons. The Table 3 footnote states Benjamini-Hochberg correction, but the Table 4 footnote states only significance thresholds. The recomputed unadjusted chi-square tail probabilities match the printed Table 4 values, which indicates that the Table 4 values are not adjusted, although the paper does not say so. A second alternative is that the models were estimated by restricted rather than full maximum likelihood, which would alter the likelihood-ratio statistics. The raw data are not public and the models cannot be re-estimated, so this alternative is not resolved by this audit.

Four printed items in Table 3 were not counted as discrepancies because the number of tests behind any correction is not stated. The Age coefficient in the combined model (0.21, SE 0.04, z about 5.25) is labelled with two stars, while the Table 3 footnote defines one, two and three stars at thresholds that an unadjusted z of about 5.25 would clear at three stars. The Comprehension coefficient in the combined model (-0.15, SE 0.05, z -3.00, unadjusted two-sided p about 0.003) carries one star. The Fluency coefficient in the combined model carries a dagger symbol that the footnote does not define. Each of these could reflect corrected p-values that cannot be recomputed without the number of tests.

## Limitations & Scope of Verdict

The audit covers the printed numbers in Tables 1 through 4 and the Table 2 descriptive statistics, the cached JATS source, and the deterministic checks listed above. It does not cover the individual participant data, which the paper states are not publicly available. It does not re-estimate the mixed-effects models, so the Table 3 coefficients and R-squared values were not verified. The four printed intraclass correlations lie within the rounding bounds implied by the printed variance components; for example, the decoding model's printed 0.062 lies within roughly 0.026 to 0.079, while the exact ratio from the printed two-decimal components is about 0.053. The supplement file (Online Resource 1) was counted by precheck but not reviewed, and the reference-retraction lookup failed.

The REPRODUCED_CLEAN verdict is limited to the five recomputed checks. It is not evidence about whether the substantive association between reading skills and reading anxiety is real, whether the sample is representative, or whether the causal language in the paper is warranted. The verdict describes only whether the printed statistics recompute within rounding.
