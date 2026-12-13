# Audit Report: Dopaminergic genetic variation and response to social comparative feedback when learning a motor sequence task

- Work ID: `psyc-pmc13419189`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0354275`
- PMCID: `PMC13419189`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

The target is a 2026 research article by Allison F. Lewis, Rachel Bohnenkamp and Jill Campbell Stewart in PLoS One (article e0354275). The canonical source is the open-access JATS XML from PubMed Central, recorded in `source_snapshot.json` for PMC13419189. The article has four tables (Table 1 SNP descriptions, Table 2 polygene scoring, Table 3 baseline characteristics, Table 4 estimated marginal means) and two figures. Supplementary material is listed as S1 File, which was not retrieved.

The study is a secondary analysis of two primary studies (28 participants in Study 1 and 24 in Study 2). Of 78 participants, 16 control participants were excluded, one could not provide enough saliva, and nine could not be fully genotyped. These steps give 78 - 16 - 1 - 9 = 52 analysed participants (derived), which matches the printed total. The analysed sample comprises 38 women and 14 men (printed, and the sum of the Table 3 cells, derived). The two feedback groups and two polygene groups (Low 1 to 4, High 5 to 8) are printed in Table 3: 15, 13, 9 and 15 participants, giving 28 Low and 24 High (derived).

Values in this report are labelled by origin. Printed values appear in the text or a table. Derived values were computed by this audit from printed values using the formulas named in each check. No figure image was used as a numeric source.

## Audited Claims & Verbatim Quotes

Three printed F-tests from the Results were tested with deterministic checks. The first is the three-way interaction, which the Results state as: "Time X Feedback X Polygene group interaction F (1,44) = 4.327, p = 0.043, η p 2 = 0.090" (Results section 3.2). The second and third are the post-hoc simple-effect tests, which the Results state as: "an interaction between time and feedback group for the Low Dopamine group (F (1,24) = 5.143, p = 0.033, η p 2 = 0.176) but not for the High Dopamine Group (F (1,20) = 0.944, p = 0.343, η p 2 = 0.045)."

The analysis method that governs these tests reads: "we performed a repeated measures ANOVA to examine the effects of time (Day 1 Block 1, Day 2 Block 1), feedback group (RT ONLY, RT + POS), polygene group (Low, High), and their interactions on response time." (Statistical analysis, section 2.4). Each quote above was confirmed with the quote extraction tool.

## Deterministic Forensic Verification

Check 1 is an `nhst` check on the three-way interaction, with F = 4.327, df (1, 44), reported p = .043, and upper-tail test. The verdict is REPRODUCED_CLEAN. The upper-tail p for the printed F is 0.04337 (derived). Across the printed F rounding interval of 4.3265 to 4.3275, p lies between 0.043357 and 0.043380 (derived), which rounds to the printed .043. The partial eta squared, F divided by (F + 44), is 0.0895 (derived), which rounds to the printed 0.090.

Check 2 is an `nhst` check on the Low Dopamine post-hoc Time x Feedback test, with F = 5.143, df (1, 24), reported p = .033. The verdict is REPRODUCED_CLEAN. The upper-tail p is 0.03262 (derived). Across the printed rounding interval of 5.1425 to 5.1435, p lies between 0.032617 and 0.032632 (derived), rounding to .033. The partial eta squared is 0.1765 (derived), rounding to 0.176. The printed error df of 24 is taken as reported; the audit did not reconstruct it from the model.

Check 3 is an `nhst` check on the High Dopamine post-hoc Time x Feedback test, with F = 0.944, df (1, 20), reported p = .343. The verdict is REPRODUCED_CLEAN. The upper-tail p is 0.34286 (derived). Across the printed rounding interval of 0.9435 to 0.9445, p lies between 0.342731 and 0.342981 (derived), rounding to .343. The partial eta squared is 0.0451 (derived), rounding to 0.045. The printed error df of 20 is taken as reported on the same basis.

Two further consistency checks were derived but not counted as schema checks. First, the Table 4 95% confidence intervals equal the printed estimated marginal mean plus or minus t times the printed standard error, using t with 24 df for the Low group and 20 df for the High group (derived). Most endpoints reproduce to the printed two decimals, and the remaining endpoints fall within the joint rounding bounds of mean, standard error and endpoint. Second, the within-group changes derived from Table 4 match the Discussion: Low RT ONLY 1.80 s (printed 1.8), Low RT + POS 1.127 s (printed 1.1), and the High-group changes of 1.04 s and 1.53 s (derived; not described numerically in the text).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed F statistics and degrees of freedom to the three verified checks. Sensitivity was assessed by moving each printed F across its rounding interval. The p values stayed within the rounding interval of the printed p in every case, so no decision changes. For the three-way interaction, the decision at alpha 0.05 is unchanged across the rounding interval, and the p value would reach 0.048 only at F = 4.137 with df (1, 44) (derived). That value is not the printed F, so the Abstract figure is treated as a discrepancy and is not counted.

The Discussion treats the Low-group result as the substantive finding. The post-hoc contrast for that group (F(1,24) = 5.143) is the test that carries the Low-group claim, and its p is 0.0326 (derived), which is below .05 by a margin of about 0.017. The High-group contrast (F(1,20) = 0.944) is non-significant at p = 0.343 (derived), so the statement that the High group showed no significant change difference between feedback conditions is consistent with the printed test.

## Falsification Checks & Alternative Explanations

Several alternative explanations were examined. First, the Time x Feedback x Polygene result could arise from a different error term or sample. Each check uses the printed df as given, (1, 44), and the audit did not reconstruct the full model degrees of freedom, so no alternative denominator was substituted. Second, the post-hoc error df could differ from what the table intervals imply. The Table 4 intervals reproduce when the Low-group estimates use 24 df and the High-group estimates use 20 df (derived), which supports the post-hoc error df reported in the Results. Third, the sex counts in Table 3 (12F and 10F in the Low group, 5F and 11F in the High group) sum to 38 women and 14 men, matching the Participants section.

Discrepancies seen but not counted, because each does not change a significance decision or falls within rounding:

- The Abstract reports p = 0.048 for the three-way interaction, while the Results report p = 0.043 for the same F(1,44) = 4.327 (printed in both places). The printed F gives p = 0.0434 (derived). The difference does not change the significance decision at alpha 0.05, so it is not counted under the rule for p mismatches that do not change the decision.
- The Results state that 4 of 60 participants (6.66%) reproduced part or all of the repeated sequence. The fraction 4/60 equals 6.67% (derived), so the printed 6.66% reflects truncation rather than rounding. The denominator 60 also matches neither the 52 analysed participants nor the 62 non-control participants (derived). The Methods do not state which participants were tested for awareness, so the denominator is unclear. This is a printed-truncation pattern and is not counted.
- Table 2 footnote describes DRD3 as "dopamine receptor D4". The rest of the paper identifies DRD3 as a D3 receptor, so this is a wording error, not a statistic.
- The Discussion states that the High group "showed similar improvement in both feedback conditions". The derived changes are 1.04 s for RT ONLY and 1.53 s for RT + POS. The three-way and High-group tests do not show a significant difference, so the wording is a characterisation of a null result rather than a counted discrepancy.
- Several printed 95% confidence intervals in Table 4 sit at the edge of their joint rounding bounds, for example the High RT + POS first-block interval. They are feasible within the printed mean and standard error and are not counted.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of three printed F-tests from the Results of the main article. It does not cover the validity of the genetic scoring, the choice to collapse the polygene score into Low and High groups, the choice of a summary score over individual SNP groupings, or the causal and mechanistic interpretation in the Discussion. The article states that the study is secondary and was powered for moderate effects, so the precision of the estimates is limited by the authors' own description.

The article names an Open Science Framework data deposit (osf.io/xrjs3). That deposit was not retrieved in this audit, so the checks are limited to printed values and no raw-data re-execution was performed. Supplementary file S1 was not retrieved, so the distributions in Tables S1 and S2 and the single-SNP analyses are outside the scope of this verdict. No trial registry, funding or conflict-of-interest statement, or overlap screen was examined in this audit.

The overall verdict is REPRODUCED_CLEAN with three verified checks. Each check was recomputed from printed values only, and every derived number in this report was computed by the audit from those printed values.
