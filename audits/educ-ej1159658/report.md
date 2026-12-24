# Audit Report: An Exploration of the Perceived Impact of Post-Master's Experience on Doctoral Study in Counselor Education and Supervision

- Work ID: `educ-ej1159658`
- Track: `education-policy`
- DOI: not printed in the cached PDF
- PMCID: not applicable
- Journal: The Professional Counselor, Volume 7, Issue 1, pages 15 to 32 (2017)

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1159658` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1159658.pdf` (SHA-256: `2ee01dbc8e445fa43efafca38919ef0969a6643e45e31e3d83d0407439f53679`)

The target is a mixed-methods study of counselor education and supervision (CES) doctoral students. The cached PDF has 18 pages. Fifty-nine advanced doctoral students or recent graduates completed an online questionnaire distributed through national listservs and CACREP liaisons. Each respondent rated the perceived impact of post-master's experience (PME) on five core areas of professional identity on an 11-point scale from -5 to +5, and answered an open-ended follow-up question for each area.

The quantitative analyses are a correlation matrix (Table 1), a multiple linear regression of impact on years of PME (R2 = .38, F(6, 47) = 4.80), and an independent-samples t-test comparing school and clinical mental health PME settings. The percentage distribution of responses is in Table 2. The PDF text layer carries the body text but not the tables, so Tables 1 and 2 were read from rendered page images. Those values are marked as read off an image in the inventory.

## Audited Claims & Verbatim Quotes

The audit covered the t-test for leadership and advocacy, the two correlations reported in the Results, the regression statistics, the Table 1 significance stars, the Table 2 percentages, the teaching percentages quoted in the text, and the participant counts.

The central quantitative sentence is the setting comparison, which reads "(t(51) = -3.26, p = .02)". The correlation sentence reads "r(57) = .43, p < .01" for supervision and "r(57) = .39, p < .01" for leadership and advocacy. The regression sentence reports "R2 = .38, F (6, 47) = 4.80, p < .01".

## Deterministic Forensic Verification

Four kernel checks were sealed. One is the FINDING_CONFIRMED check `chk_leadership_t_p_drift`, which is a MINOR_NHST_DRIFT on the t-test p-value. The other three are REPRODUCED_CLEAN checks: `chk_supervision_r_p` (r = .43), `chk_leadership_r_p` (r = .39) and `chk_regression_F` (F = 4.80).

The t statistic of -3.26 with 51 degrees of freedom gives a two-tailed p of 0.00199. The printed value is .02, which is about ten times larger. Each correlation gives a two-tailed p below .01 at 57 degrees of freedom: 0.0007 for .43 and 0.0023 for .39. The regression F from R2 = .38 with k = 6 and df 47 is 4.80, and its p is 0.0007.

Rows run through the kernel: four sealed checks, plus one further Table 1 check (r = .38) that the kernel flagged but that could not be sealed, and one borderline Table 1 check (r = .26) that was not sealed. Rows sealed: four. Values recomputed by hand and not sealed are listed in the next paragraph and in the inventory.

Recomputed by hand: all thirteen other Table 1 stars are consistent with the legend at df 57 (.33 gives p 0.011, .27 gives p 0.039, and .39, .43, .47 and .57 are all below .01), and the non-starred values are not significant. The counseling and supervision columns of Table 2 each reproduce exactly at one denominator of 58 respondents. The teaching statement that 72.3 percent reported a positive impact equals 38.9 plus 33.4. The years-of-PME counts (20, 15, 11, 10 and 3) sum to 59 and reproduce their printed percentages.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The flagged discrepancy is in the reported p-value only. The t statistic is printed to two decimals, so its rounding bound is 3.255 to 3.265. Across that range, the two-tailed p at 51 degrees of freedom lies between 0.00196 and 0.00202. The printed p of .02 would be reproduced only if |t| were about 2.40 at 51 degrees of freedom. The kernel's tolerance for a p-value printed to two decimals is two half-units, that is 0.01. The derived p differs from .02 by 0.018, which is beyond that tolerance.

The decision is insensitive to this discrepancy. Both the printed and the recomputed p are below .05, so the claim that the school and clinical groups differ significantly on leadership and advocacy holds.

The Table 1 cell for teaching and leadership (r = .38) has no star under a legend that marks p < .01 with two stars and p < .05 with one. The recomputed p is 0.0030 at 57 degrees of freedom and 0.0046 at 52, so a star is expected at either value. It was not sealed because the cell and the legend exist only in the table image.

The Table 2 teaching and research cells also contain values that no integer count can produce at any denominator of 59 or fewer. The printed 33.4 percent for weak to moderate positive teaching impact is 0.07 points from its nearest reproducible value (33.3 percent, 18 of 54). The printed 11.2 percent for strong positive research impact is 0.09 points from 11.1 percent (6 of 54). Both differences exceed the half-unit tolerance of 0.05. They are not sealed because the item denominators are not printed.

## Falsification Checks & Alternative Explanations

For the t-test, four alternatives were tested. A one-tailed test gives p of 0.00099, which still differs from .02. Degrees of freedom between 40 and 51 give two-tailed p values from 0.0020 to 0.0023. The group sizes are not printed, so the exact Welch degrees of freedom are unknown. A p of .02 would need about 5 to 6 degrees of freedom, which does not match the printed df of 51. None of these alternatives clears the discrepancy.

The printed means and SDs (4.43, 1.02 and 3.10, 1.89) suggest where the mismatch may come from. If the groups total 53 (df 51 plus 2) and the school group has 13 or 14 members, the pooled t is 2.42 to 2.50 with p of .019 to .016, which prints as .02. The Welch t for the same split is 3.23 to 3.27, which brackets the printed 3.26, with p of .0025 to .0022. The printed line could therefore pair an unequal-variance t with the equal-variance df and p. This depends on inferred group sizes, so it is an observation. Under that reading the p of .02 belongs to a different t, and the printed t, df and p still do not agree with one another.

The correlation and regression checks were tested for consistency with each other and with the printed df. They reproduce, so no alternative explanation is needed for the sealed clean checks.

The Table 1 cell for r = .26 between teaching and research has no star. Its recomputed p is 0.0467 at df 57 and 0.0576 at df 52, so the decision depends on the pairwise sample size, which is not stated. It was not scored. The Table 2 denominators for teaching, research and leadership are not stated, and the printed percentages do not share one denominator, so those cells were not scored as checks.

The regression coefficients (beta = .44 and .34) have no printed standard errors and cannot be tested. The power statements label an effect size of .88 as medium. Under Cohen (1992) conventions that value is large, and the power procedure is only partly stated, so the power figures were not recomputed.

The setting counts (29, 18, 12 and 4, summing to 63) exceed 59 because setting is multi-select. Four participants reported two settings, which is consistent with the stated total. Setting is not a partition, so no conservation check was run.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed statistics in the cached PDF. It does not assess the study design, the measurement, the qualitative coding, or the conclusions about PME. The survey data, codebook and analysis output were not available. The table values in Tables 1 and 2 were read by eye from rendered images at 130 and 320 dpi, so they carry reading uncertainty. The qualitative themes in Table 3 were not checked.

The verdict is FINDING_CONFIRMED on one provisional discrepancy: a reported p-value of .02 that the printed t statistic and degrees of freedom place near .002. The discrepancy is classed as tier2_table_arithmetic and assessed as not affecting the headline finding, because the significance decision is unchanged. Several table-level issues were observed and recorded as not sealed, with the reasons given above.
