# Audit Report: Community-based interventions to improve hepatitis C linkage to care among people with substance use disorders in Southwest Virginia

- Work ID: `clin-pmc13657273`
- Track: `clinical-trials`
- PMCID: `PMC13657273`
- NCT identifier present in the precheck output: NCT05397067

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC13657273, cached from the NCBI efetch endpoint and hashed in the source snapshot. The article is a pragmatic, non-randomized, sequential cohort pilot study of community-based interventions for linkage to hepatitis C (HCV) care among adults with substance use disorder in Southwest Virginia. Sixty adults with detectable HCV RNA were enrolled sequentially into four cohorts of 15: a control cohort and three intervention cohorts, with components modified between cohorts. The primary outcome is attendance at an outpatient HCV visit within 180 days of enrolment. Precheck counted three tables, two figures, one supplement file, and one registered NCT identifier. Precheck recorded one funding group, and it detected no retraction flag or linked code repository.

## Audited Claims & Verbatim Quotes

The audited statements are the primary linkage-to-care counts in Table 2 (3/15, 3/15, 6/15, 11/15), the risk differences, relative risks and 95 percent confidence intervals for each intervention against control, the Fisher exact p-values, and the sensitivity-analysis counts and p-value for Intervention 3. The methods sentence that fixes the statistical procedures is quoted in each check's falsification record. The printed counts and percentages in Table 1 and Table 3 were also recomputed. The report does not reproduce longer passages from the article.

## Deterministic Forensic Verification

Printed values are the cohort counts with denominators of 15, the sensitivity denominators of 11 and 14, and the printed p-values and interval bounds in Table 2.

Check chk-1 (contingency) tests the primary comparison of Intervention 2 with control, a 2 by 2 table of 3 of 15 versus 6 of 15. Fisher exact two-sided p is 0.4270, which matches the printed 0.427 at three decimals. Verdict: REPRODUCED_CLEAN.

Check chk-2 (contingency) tests Intervention 3 with control, 3 of 15 versus 11 of 15. Fisher exact two-sided p is 0.0092, which matches the printed 0.009 at three decimals. Verdict: REPRODUCED_CLEAN.

Check chk-3 (contingency) tests the sensitivity comparison of Intervention 3 with control, 3 of 11 versus 11 of 14. Fisher exact two-sided p is 0.0172, which matches the printed 0.017 at three decimals. Verdict: REPRODUCED_CLEAN.

Check chk-4 (table_ratio_and_subgroup, log-ratio midpoint) tests the relative risk for Intervention 2 with the printed interval 0.61 to 6.55. The log midpoint of the printed bounds gives a ratio of 2.00, which matches the printed ratio. Verdict: REPRODUCED_CLEAN.

Check chk-5 (table_ratio_and_subgroup, log-ratio midpoint) tests the relative risk for Intervention 1 with the printed interval 0.24 to 4.18. The log midpoint gives 1.00, which matches the printed ratio. Verdict: REPRODUCED_CLEAN.

Derived values, reported for completeness and not counted as checks. Wald risk differences computed from the counts are 0.0 (95 percent CI from minus 28.6 to 28.6) for Intervention 1, 20.0 (minus 12.0 to 52.0) for Intervention 2, and 53.3 (23.2 to 83.5) for Intervention 3. These match Table 2. Katz log-scale relative risks computed from the counts are 1.00 (0.24 to 4.18), 2.00 (0.61 to 6.55), and 3.67 (1.27 to 10.55), which also match. The Cochran-Armitage trend statistic with equally spaced scores 1 to 4 and counts 3, 3, 6, 11 of 15 was computed as Z = 3.21 with a two-sided p of 0.0013, consistent with the printed Z = 3.21 and P = .001. The scores used by the paper were not printed, so this agreement depends on the equal-spacing assumption. Every printed percentage in Table 1 and Table 3 was recomputed from its printed count and denominator, and all agree to one decimal place. The Table 2 sensitivity percentages 27.3, 21.4, 78.6 agree with 3/11, 3/14 and 11/14.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The reported p-values were recomputed under the test the paper names, Fisher exact, and they match that choice. No alternative test was run, so this audit does not measure sensitivity to the test choice. The Wald interval for the risk difference depends on the same counts and gives the printed bounds to one decimal. The sensitivity p-value of 0.017 uses the printed sensitivity denominators of 11 and 14. Other exclusions were not tested.

## Falsification Checks & Alternative Explanations

Test-family alternatives. For each comparison the Fisher p-value and the Wald confidence interval both reproduce from the printed counts. A different test, such as a continuity-corrected chi-square, was not run by the paper and is not used as an explanation.

Denominator alternatives. The primary analysis uses 15 per cohort. The sensitivity analysis uses 11 and 14. Both denominators are printed, and the sensitivity p-value reproduces with the printed values, so no undisclosed denominator is needed to explain the figures.

Table 1 discrepancies. The sex and race p-values in Table 1 (0.35 and 0.84) were not recomputed in this audit because they require a Fisher test on a larger r by c table, and that check was not run. They are therefore neither confirmed nor counted.

Quality of the pilot design. The paper itself states that the non-randomized sequential design limits causal attribution, and nothing in this audit contradicts that statement. The verdict makes no claim about causal effects.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on five arithmetic checks: three Fisher exact p-values and two relative-risk midpoint checks, plus derived agreement for risk differences, relative risks, the trend statistic and the printed percentages. The audit does not evaluate the study design, the intervention effects, the age medians with Kruskal-Wallis p-value of .025, or the DAA and virologic-response results in Table 3 beyond recomputing their percentages. The Table 1 sex and race p-values were not recomputed. The supplement file was counted by precheck but its contents were not examined in this audit. No individual-level data were available. The trend statistic depends on an assumed scoring that the paper does not print.

No discrepancies were found that were not already explained by rounding. Table 1 and Table 3 percentages agree with their counts to one decimal place. Printed values in the abstract, such as 73 percent for 11 of 15, agree with the table after rounding and are not counted.
