# Audit Report: Efficacy of a single low dose of esketamine after childbirth for mothers with symptoms of prenatal depression: randomised clinical trial

- Work ID: `clin-pmc11957566`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2023-078218`
- PMCID: `PMC11957566`
- Journal: BMJ (published 2024)
- Registration: NCT04414943

## Target Work & Canonical Source Anchors

The target is a randomised, double-blind trial of one low dose of esketamine or placebo given immediately after delivery to mothers with prenatal depression. The canonical source is the PMC JATS XML for PMC11957566, whose digest is recorded in the source snapshot. The article has four tables (Tables 1 to 4) and two figures, and no figure values were used. The trial registration NCT04414943 was read for enrolment and the primary outcome. Supplementary eTables and eFigures were not retrieved, so nothing in them is checked here.

## Audited Claims & Verbatim Quotes

The audited claims are the descriptive percentages in Tables 1 to 4, the P values for two-group counts in Tables 2 and 3, the primary endpoint of a major depressive episode at 42 days, its missing-data sensitivity analysis, the persistent-pain relative risk, and the matching statements in the Abstract and Results. Each check quotes the verified JATS table-cell string for its block, such as the Table 3 primary endpoint row (`Major depressive episode at 42 days 12 (6.7) (2) 46 (25.4) (1) Relative risk: 0.26 (0.14 to 0.48) <0.001`) and the Table 2 maternal-data block (`Use of analgesics or sedatives 17 (9.4) 18 (9.9) >0.99`). The Results text states the primary result as 6.7% (12/180) against 25.4% (46/181), relative risk 0.26, 95% CI 0.14 to 0.48, and the Table 3 row prints the same values, so the text and table agree.

## Deterministic Forensic Verification

38 checks were sealed. 35 reproduce and 3 fail.

1. `chk-f1-analgesics-pct`. The Table 2 row "Use of analgesics or sedatives" prints 17 (9.4) for the esketamine group on a base of 182. 17/182 is 9.34%, which rounds to 9.3%. The placebo cell, 18/182, is 9.89% and reproduces as 9.9%. This is a last-digit miss and carries the minor-rounding tier.
2. `chk-f2-father-preference-p`. The Table 2 row "Sex consistent with father's preference" prints 165 of 189 babies and 161 of 185 babies with a P value of 0.63. The uncorrected chi-squared test gives 0.94, and the continuity-corrected test and Fisher's exact test both give 1.00. The two shares, 87.3% and 87.0%, are almost identical.
3. `chk-f3-breastfeeding-7d-p`. The Table 3 row for exclusive breastfeeding at 7 days prints 83 and 76 of 181 with a P value of 0.43. The uncorrected test gives 0.46, and the other two tests give 0.53.

The Methods say categorical variables were analysed with a "χ2 test, continuity corrected χ2 tests, or Fisher's exact test", so all three were tried for each failing row. Both P values stay above 0.05, so neither comparison changes its reading.

The remaining sealed checks reproduce. Table 1 education and income percentages, Table 2 percentages for epidural analgesia, delivery mode, maximal temperature, neonatal sex, Apgar score and first destination, the Table 3 primary, imputed and persistent-pain percentages, and the Table 4 adverse-event percentages all match their printed counts on the printed bases. Thirteen printed P values reproduce from the printed counts. Ten use the uncorrected chi-squared test: delivery mode, first destination, epidural analgesia (two rows), temperature above 37.5°C, male sex, mother's preference, breastfeeding at 1 day, persistent pain and the primary endpoint. Three use Fisher's exact test: analgesic use, temperature of 38°C or more and Apgar score below 7. The non-event counts in these tests are the printed group size minus the printed count. Seven relative risks lie on the geometric midpoint of their printed intervals, including the primary endpoint (0.26, 0.14 to 0.48), the imputed endpoint (0.30, 0.17 to 0.53) and persistent pain (0.74, 0.58 to 0.95).

Recomputation outside the sealed checks gives the following. The primary endpoint relative risk from the printed counts is 0.262 (95% CI 0.144 to 0.478), consistent with the printed 0.26 (0.14 to 0.48). The imputed relative risk is 0.304 (0.174 to 0.534), consistent with 0.30 (0.17 to 0.53). The risk difference is 0.187, giving a number needed to treat of 5.3 with Wald limits of 3.8 to 8.7, consistent with the printed 5 (4 to 9). The P values printed in the Results text for adverse events (for example 10 v 1 sedated, P=0.006) are each given by one of the three named tests. The breastfeeding P value at 42 days is 0.495 by the uncorrected test, which agrees with the printed 0.50.

## Counterfactual Mechanism & Sensitivity Analysis

If the analgesia cell were 17 of 182 at 9.3%, the printed 9.4% would be the only change needed, and nothing else in the Table 2 maternal-data block would move. If one esketamine record were missing for this row, the base would be 181 and the cell would correctly read 9.4%. The table marks missing records with a ‡ in other rows and prints none here, so the printed base is 182. For the father's-preference row, allowing for the ten twin pairs would normally widen the standard error and push the P value towards 1, further from 0.63. A second counterfactual concerns the Table 3 ratios. The relative risks recomputed from the printed counts are 1.82 and 1.71 for the 42-day response rows printed as 1.83 and 1.72, and 1.09 for the 7-day breastfeeding row printed as 1.10. The Methods state no covariate adjustment that would explain the gaps. No kernel mode recomputes a relative risk from counts, so these three are reported here and not sealed. Correcting any of these rows would not change the primary conclusion, because the primary endpoint and its imputed analysis reproduce on their own.

## Falsification Checks & Alternative Explanations

The failing analgesia cell was tested against the 182 base in the table header and a 181 base. On 181 it would round to 9.4%, but the row has no missing-data mark. Its footnote marker (†) lists the drugs included and does not change the base.

The two failing P values were tested against every test the Methods name. The male-sex and mother's-preference rows sit beside the father's-preference row, use the same 189 and 185 babies, and reproduce with the uncorrected test, so the base is not the cause. The table does not say whether babies whose father had no preference formed a separate category, and a test on such unprinted counts cannot be excluded. For breastfeeding at 7 days, the printed percentages confirm a base of 181 in each group, and the day 1 and day 42 rows reproduce.

The primary endpoint was also tested on two denominators. The printed percentages 6.7% (12/180) and 25.4% (46/181) use the withdrawn participants' exclusion that the table footnote describes. On the table header base of 182 the esketamine cell would read 6.6%, so the printed 6.7% depends on the footnote. The missing-data sensitivity analysis on 182 per group reproduces the printed 7.7% and 25.3%. No falsification check was needed for the primary relative risk, which reproduces on both bases.

One text statement was compared with the tables and left unsealed. The Abstract gives 82/182 (45.1%) and 40/182 (22.0%) for neuropsychiatric adverse events. Both percentages recompute, but no printed row in Table 4 carries these totals; the table rows are for the during-infusion window (61 and 20) and the two-hour window (37 and 24). Counts of 82 and 40 are possible totals of people with a symptom in either window, because one person can appear in both, so there is no contradiction to test.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Results and Abstract text and the registry record. It does not cover the supplementary material, the per-protocol analysis of 361 participants, the subgroup interaction analyses, or the adjusted models, none of which were retrieved. The number needed to treat and the relative risks from counts were recomputed by hand, because no kernel mode tests them. The Results text says that all 364 participants were analysed intention-to-treat, while the primary percentages use 180 and 181 participants after withdrawals; this is a reporting choice and is noted without an arithmetic verdict. The findings are one percentage and one P value in the baseline table and one P value for a secondary outcome. They do not affect the primary endpoint, the imputed sensitivity analysis or the persistent-pain result, and they do not change the reported headline relative risk. The verdict is limited to arithmetic reproducibility from the printed values and does not judge the trial's design, conduct or clinical meaning.

![Mechanism diagram](diagrams/mechanism.svg)
