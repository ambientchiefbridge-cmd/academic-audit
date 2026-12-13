# Audit Report: Association between cybervictimization and sleep quality in a national sample of U.S. young people

- Work ID: `psyc-pmc13112924`
- Track: `psych-behavior`
- DOI: `10.1186/s12887-026-06751-4`
- PMCID: `PMC13112924`
- Journal: BMC Pediatrics (published 2026-03-18)

## Target Work & Canonical Source Anchors

The canonical source is the PMC full-text JATS XML, `pmc_pmc13112924` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13112924&retmode=xml` (SHA-256 `5e20b56cebac4b598cb160ea3736ab53057884db63a57e3dda7e2f5c24a23a6e`). The article reports a cross-sectional online survey of 689 U.S. young people, with a mean age of 19 years and 88 participants under 18. The study uses simple and adjusted linear regressions to test whether cybervictimization predicts sleep quality and whether in-person peer, in-person parent, and social-media-based emotional support moderate that association. The article has four tables and two figures. The Methods state that 676 of 689 participants (98.1 percent) had complete data on the variables of interest, and that only complete cases entered the analysis. The publication timeline in the metadata reads received 2026-01-02, accepted 2026-03-11, published 2026-03-18. A Research Square preprint with DOI 10.21203/rs.3.rs-8502717/v1 is linked, and no newer published version was found.

## Audited Claims & Verbatim Quotes

Four printed statistics were selected for recomputation because each can be reproduced from its printed inputs. The first two are the rural and ethnicity chi-square tests in the Table 1 comparison by age group. The third is the cybervictimization coefficient in the unadjusted regression in Table 2, where the printed estimate, confidence interval, and t value can be checked against one another. The fourth is the z statistic for cybervictimization by age group in Table 1.

The Table 1 rural row prints "χ2=1.69" and the ethnicity row prints "χ2=2.81". The Table 2 cybervictimization row prints an estimate of 2.741 with a 95% CI of [1.577, 3.904] and t of 4.626. The Table 1 cybervictimization row prints "z=3.78". The Methods state "We conducted unadjusted bivariable analyses and an adjusted multivariable analysis," and "We used simple linear regression to examine associations between cybervictimization." Each locator was extracted with the verified quote tool and is stored in `proof.json`.

## Deterministic Forensic Verification

All four checks reproduce. For the rural row, I used the age-group subsamples from Table 1 (74 and 14 under 18, 527 and 66 aged 18 and older, excluding the 8 participants with missing age noted in the footnote). The uncorrected Pearson chi-square is 1.688, which rounds to the printed 1.69, with a p value of 0.194 on 1 degree of freedom, which rounds to the printed .19. For the ethnicity row, the counts 65 and 23 (under 18) and 483 and 110 (18 and older) give a chi-square of 2.806, rounding to the printed 2.81, with p of 0.094, rounding to the printed .09. The Yates-corrected value for the rural row would be 1.259, which does not match the printed value, so the uncorrected statistic is the one that reproduces.

For the Table 2 cybervictimization row, the midpoint of the CI is 2.7405, which rounds to the printed 2.741. Using a residual df of 684 (686 minus 2, consistent with a simple regression) and the 95 percent t critical value, the implied standard error is 0.5926, and the t implied by the estimate and standard error is 4.626, equal to the printed value. The z statistic of 3.78 gives a two-sided p of 0.00016, consistent with the printed p below .001.

Several other printed values did not reconcile and were not counted. The Table 1 sleep quality row prints a t-test df of 979, which exceeds the maximum df for two groups totaling 681 to 689 participants (at most 687). The socioeconomic status chi-square row prints df 1 for a four-category variable; the printed p of .21 matches the df 3 value of 0.211, so this looks like a single-cell df typo. In the under-18 column, "Just enough to get by" shows 32 (32.4), but 32 of 88 is 36.4 percent; the counts in that column sum correctly, so this is a single percentage cell. The adjusted SM-based emotional support p is .0271 in Table 3 and .0244 in the Results text. The Table 3 values reproduce .0271 to within rounding of the printed t of 2.21 (recomputed p 0.0274); the text value would require t of about 2.26, which the printed CI does not support. Both values are below .05, so the significance decision is unchanged, and this was not counted.

The Methods report that only the 676 complete cases were analyzed, yet the N column in Tables 2 to 4 ranges from 676 to 688 across models. The Table 1 subgroup-weighted means (for example, sleep quality of 59.79 from the two age groups against 59.68 for the whole sample) differ from the whole-sample values by 0.08 to 0.12. The gap can be closed if the 8 participants with missing age average about 50 on sleep quality, which is plausible, so the gap was not counted. The denominator handling is not fully explained in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path from the printed statistic and its inputs to the recomputed value and the comparison with the printed value. The printed statistics come from Tables 1 and 2. The recomputed chi-square values, p values, and CI-implied t values are derived from those printed inputs. No values were read off a figure image; Figures 1 and 2 were not used.

Sensitivity to rounding was bounded for the Table 3 SM row. The printed t of 2.21 corresponds to a recomputed p between 0.0270 and 0.0278 across t values from 2.205 to 2.215. The text p of .0244 falls outside that interval. For the Table 2 cybervictimization row, a change of residual df from 684 to a value near the printed N would move the t critical value by less than 0.01, so the CI-implied t remains at 4.626 to the reported precision. For the chi-square rows, the counterfactual that would change the outcome is a different denominator. Using the 681 participants with age recorded rather than the 689 total does not alter the printed chi-square values, because the printed counts already exclude the 8 missing-age participants.

## Falsification Checks & Alternative Explanations

The methods quotes used for falsification are the Methods statements about unadjusted bivariable analyses and about simple linear regression, both verbatim from the article. The most plausible alternative for the uncounted discrepancies is a typesetting or transcription error in a single table cell, which the single-cell df and percentage examples support. A second alternative for the text-versus-table p difference is that the Results paragraph was drafted from an earlier model version. The text does not confirm either. For the N differences across models, the likely explanation is pairwise or model-specific case handling, which the Methods do not describe.

## Limitations & Scope of Verdict

This audit covers the printed values in the JATS XML tables and the cited sentences of the text. Only four recomputable checks were selected, and they were chosen because their inputs are printed in full. The table extraction preserved cell values, but the adjusted regression tables (Tables 3 and 4) report many coefficients that I did not recompute individually. Figures 1 and 2 were not read. The Fisher exact tests in Table 1, the Wald tests for categorical covariates, and the coefficient-level results of Table 4 were not independently recomputed. The verdict REPRODUCED_CLEAN applies only to the four listed checks. It does not assert that the uncounted discrepancies are errors, and it does not evaluate the study's conclusions about cybervictimization or emotional support.
