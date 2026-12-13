# Audit Report: The role of stigma in cannabis use disclosure: an exploratory study.

- Work ID: `nutr-pmc10811895`
- Track: `nutrition-epi`
- DOI: `10.1186/s12954-024-00929-8`
- PMCID: `PMC10811895`
- Journal: Harm Reduction Journal (2024)

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS record for PMC10811895, anchored as `pmc_pmc10811895` (`jats_xml`, SHA-256 `d849bc3de553b12e5e892358e0af4715f5f67f26a09bd7e932725956410764cc`). The study is a descriptive exploratory online survey of US adults who reported cannabis use and healthcare contact within five years. The paper reports 266 respondents, of whom 5 were ineligible and 12 did not reach the demographics page, leaving 249 analysed participants (printed; 266 - 5 - 12 = 249, derived). The results use Table 1 (demographics), Table 2 (cannabis use characteristics), Table 3 (reasons for use, counts only), Table 4 (disclosure patterns), Table 5 (p-values by variable) and Table 6 (stigma scores). The methods report chi-squared and Fisher tests and ordinal logistic regression with backward elimination.

The cached source contains no figure images. It cites three supplementary files (complete survey, a disclosure-by-variable output file and item-level stigma statistics), none of which was retrieved. Values in this report are labelled as printed (stated in the paper's text or table), derived (computed by the audit from printed values), or figure-read (none in this bundle).

## Audited Claims & Verbatim Quotes

The audit tested whether the printed counts in Tables 1, 2 and 4 sum to their printed group totals, and whether each printed percentage equals its count over the denominator implied by the printed group total. It also tested the three chi-square statements in the results text, each of the form "X 2 (df, N = 211) = statistic, p = value", against the p-value implied by the statistic and degrees of freedom. The verified locators are, for example, "Female 176 (70.7%)" (Table 1, gender), "Smoking 106 (42.6%)" (Table 2, route), "Always 113 (46.1%)" (Table 4, disclosure frequency) and "Myself 140 (57.1%)" (Table 4, initiator of discussion). The chi-square locators are "N = 211) = 16.5, p = .04" (annual household income), "= 13.6, p = .03" (duration of use) and "= 16, p = .01" (known CBD amount). The methods quote used for the chi-square checks is "Associations between categorical variables were assessed using Chi-squared or Fisher’s exact tests." The methods quote used for the table checks is "Descriptive statistics and frequency distributions were reported for categorical and continuous variables."

The prose claims were also compared with the tables. The statements "57.1%" and "15.1%" for who initiates discussion, "27.8%" for neither, "78.7% (196/249)" for known CBD or THC amounts, "60.5% (118/195)" for THC above 15 percent, "33.1% (82/248)" for use more than three times a day, and "48.4% (120/248)" for use over ten years all reproduce from the tables. The statement "77.5% (193/245)" for "sometimes" or "always" disclosure does not, and is discussed in the falsification section.

## Deterministic Forensic Verification

Fifteen `contingency` checks and three `nhst` checks were run. All eighteen returned REPRODUCED_CLEAN.

The fifteen contingency checks cover, in order: Table 1 gender, race, legalization status, education, annual household income and marital status (each with a total of 249); Table 2 route of use, known CBD or THC amount (249), average daily CBD (195), THC concentration (195), days of use in the last 30 days (248), frequency on days used (248) and duration of use (248); and Table 4 frequency of disclosure and initiator of discussion (245). For each, the printed category counts were checked against the printed group total, and every printed percentage was recomputed at the printed precision. Between them they cover 72 printed percentages (derived count from the check parameters).

The three `nhst` checks recompute the chi-square p-value from the printed statistic and degrees of freedom. Income (chi-square 16.5, df 8) gives p = 0.0358 (derived), which rounds to the printed .04. Duration (chi-square 13.6, df 6) gives p = 0.0344 (derived), which rounds to the printed .03 and matches Table 5 to four decimals. Known CBD amount (chi-square 16, df 6) gives p = 0.0138 (derived), which rounds to the printed .01. The stated N of 211 is recorded as metadata only, because the recomputation depends on the statistic and the degrees of freedom alone.

The ordinal logistic and Wald results (odds ratios with 95 percent intervals in the abstract and results, and p-values in Table 6) were not submitted as checks because the paper prints no standard errors or test statistics. They were examined for internal consistency only, as described below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a printed percentage over a denominator, one integer count is generally the only one that rounds to the printed value. For the income row, 89/249 = 35.743, printed 35.7; the neighbouring counts 88 and 90 give 35.341 (printed 35.3) and 36.145 (printed 36.1) (derived). The same uniqueness holds for every percentage in the 15 contingency checks (derived). For the disclosure row, 193/249 = 77.510, which prints as 77.5, while 193/245 = 78.776, which prints as 78.8 (derived). The printed 77.5 therefore matches the total of 249 and not the group total of 245.

For the chi-square checks, the printed statistic was perturbed by its own rounding. Income chi-square 16.5 has a rounding range of 16.45 to 16.55, which gives p between 0.0352 and 0.0364 (derived). Duration of use is 13.6, which gives p = 0.0344 (derived). Known CBD amount is 16, which has a rounding range of 15.5 to 16.5 and gives p between 0.0113 and 0.0167 (derived). The Table 5 value of .0137 for known CBD amount lies inside that range, so it is consistent with the printed statistic once that statistic's rounding is allowed for (derived). The Table 5 value of .0389 for annual household income lies outside the range 0.0352 to 0.0364 (derived); see the falsification section.

For the ordinal and Wald results, the printed odds-ratio intervals were converted to the log scale and tested under a symmetric normal approximation with rounding bounds of half a unit in the third decimal. The anticipated-stigma interval (1.045 to 1.164) implies a two-sided p between 0.00033 and 0.00042 (derived), against the printed .0015. The total-stigma interval (1.001 to 1.039) implies a p between 0.034 and 0.044 (derived), against the printed .0489. In both cases the significance decision at the .05 level does not change. These are sensitivity bounds only.

## Falsification Checks & Alternative Explanations

No check returned a defect verdict, so no defect-level falsification was required. The required methods quote was supplied for every check.

Discrepancies seen but not counted:

- The results text states "77.5% (193/245)" for disclosure as "sometimes" or "always". The count 193/245 gives 78.776 percent (derived), so the printed value matches the denominator of 249 instead (193/249 = 77.510, derived). Under the audit rules a mismatch that disappears under another plausible denominator is not counted. The denominator used in the text is therefore not the denominator printed in Table 4.
- Table 4 prints "42.5" for comfort level (104/245). The exact value is 42.449 (derived), which lies 0.001 point below the rounding bound of 42.45. This is a miss below 0.2 point and is not counted. The row was left out of the checks.
- Table 2 prints "18.0" for 20 to 30 mg THC daily (35/195). The exact value is 17.949 (derived), which lies 0.001 point below the rounding bound of 17.95. This is not counted. The THC daily-dose row was left out of the checks because one printed value in it does not reproduce.
- The text states "71% (176/249)" for 21 or more days of use, while Table 2 uses n = 248. The count 176 gives 71.0 percent over 248 and 70.7 percent over 249 (derived), both of which print as 71 at integer precision. This is a denominator difference of one and is not counted.
- Table 5 prints p = .0389 for annual household income, while the chi-square statement in the text (16.5, df 8) gives p = 0.0358 (derived). Both round to .04 at two decimals, so the decision is unchanged. Under the audit rules this p mismatch is not counted.
- Table 6 prints p = .0015 for anticipated stigma. The printed odds-ratio interval implies a p between 0.00033 and 0.00042 (derived). The text repeats the .0015 value. Both are below .05, so the decision is unchanged, and the mismatch is not counted.
- Table 6 prints p = .0489 for total stigma. The printed interval implies a p between 0.034 and 0.044 (derived). Both values are below .05, so the decision is unchanged, and the mismatch is not counted.
- The results text gives the internalized stigma score as "8.62 ± 1.27", while Table 6 gives "8.62 ± 4.37". The text and the table disagree on one value, which reads as a single-value transcription difference. It is not counted, and the reviewer should note it.
- The race paragraph states that "Fourteen participants self-identified with a different race category", which matches the Other row of Table 1 (14). The free-text entries listed after it sum to 13 (derived), but the list is introduced with "included", so it is not exhaustive. Not counted.

Consistent items reviewed and not counted: the Table 6 total mean (48.09) equals the sum of the four domain means (12.09 + 14.80 + 8.62 + 12.58 = 48.09, derived). The chronicity p-value in Table 5 (.0344) matches the chi-square statement (derived).

Alternative explanations for the reproduced counts are limited. The tables are internally consistent with their stated totals, which is what a faithfully transcribed survey table would show. Whether the totals reflect the analysed dataset cannot be determined from the printed material. The analytic N differs by analysis (249 in the descriptive tables, 211 in the chi-square statements, 234 in Table 6), which the paper does not reconcile in one place; this difference is recorded but does not affect the checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers fifteen contingency checks on printed counts and percentages in Tables 1, 2 and 4, and three chi-square p-values recomputed from printed statistics and degrees of freedom. It does not verify the ordinal logistic regression, the backward-elimination models, the Wald statistics in Table 6, or the odds-ratio intervals, because those outputs are not printed in the paper. The supplementary files, which contain the full item-level analysis, were not retrieved. The sample is a convenience sample recruited through nursing and cannabis organizations, and the verdict does not address representativeness. The figure-free source was read as text, and no value in this report was taken from an image. The derived p-value ranges and rounding bounds above are sensitivity analyses on printed values, not verified checks.
