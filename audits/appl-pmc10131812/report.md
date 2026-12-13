# Audit Report: Using Normative Language When Describing Scientific Findings: Randomized Controlled Trial of Effects on Trust and Credibility

- Work ID: `appl-pmc10131812`
- Track: `applied-econ`
- DOI: `10.2196/45482`
- PMCID: `PMC10131812`
- Journal: Journal of Medical Internet Research

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS record for PMC10131812, retrieved from the efetch endpoint and anchored as `pmc_pmc10131812` (`jats_xml`, SHA-256 `58321c4d9cc220ff237961156dc5772e2f4381726ae27dcb96369c38b507cc8f`). The paper reports a two-arm randomized controlled trial of US adults recruited through Prolific. The printed sample is 1526 analysed participants, of whom 778 were allocated to the intervention arm and 748 to the control arm (printed). The trial is preregistered on the Open Science Framework (osf.io/kb3yh). The printed sample-flow text reconciles arithmetically: 1635 accepted individuals minus 101 removed before randomization (2, 6, 14, 20, 48 and 11 in the listed categories) gives 1534 randomized, and removing 8 randomized participants with no study data gives 1526 (derived).

The source contains one printed data table, Table 1 (sample characteristics by study arm). It is the object of every deterministic check in this bundle. Figures 1 through 13 are image files that were not read, so no value in this report was taken from a figure image. Values are labelled as printed (stated in the paper text or table), derived (computed by the audit from printed values), or figure-read (none in this bundle).

## Audited Claims & Verbatim Quotes

The audit tested whether the Table 1 counts reproduce the printed arm sizes and whether the printed percentages follow from those counts. The table lines used as source locators are the following verified verbatim strings. "Male 354 (45.5) 378 (50.5)" anchors the gender rows. "Race, n (%) White 626 (80.5) 567 (75.8)" anchors the race rows. "Less than high school (no diploma or general educational development) 9 (1.2) 7 (0.9)" anchors the education rows. The methods sentence "Missingness was low (no more than 0.6% by variable), so cases with missing data were treated using pairwise exclusion." is cited as the methods quote for every check.

The paper also prints regression coefficients used for the trust outcomes. Two are quoted for rounding-bound analysis. The abstract states "β=0.05, 95% CI 0.00 to 0.10; P=.04" for the arm by political-orientation interaction on trust in scientific information from the author. The results state "β=0.00, 95% CI -0.06 to 0.05; P=.89" for overall trust in science and scientists.

## Deterministic Forensic Verification

Three `contingency` checks were run on Table 1, each with the printed arm sizes as reported column totals. All three return REPRODUCED_CLEAN.

1. Gender (`chk-t1-gender-margins-pct`): the column sums are 778 and 748. All eight printed percentages reproduce at one decimal place (for example 354/778 = 45.501, printed 45.5).
2. Race (`chk-t1-race-margins-pct`): the column sums are 778 and 748. All ten printed percentages reproduce (for example 567/748 = 75.802, printed 75.8). The Hispanic or Latino row is not used because ethnicity is a separate variable.
3. Education (`chk-t1-education-margins-pct`): the column sums are 778 and 748. All twelve printed percentages reproduce (for example 341/778 = 43.830, printed 43.8).

The contingency routine also computes chi-square and Fisher p-values, but it compares them with a printed value only when a reported p is supplied. None was supplied, so these checks verify margins and percentages and do not verify any test statistic. The political-orientation (party) rows were not used as a check because they sum to 773 and 744, not to the arm sizes (see the falsification section). The regression coefficients were not submitted as `regression_consistency` checks because the paper prints no standard errors or test statistics, so the containment test would add little beyond reading the printed interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed percentage carries a denominator equal to a printed arm size. Under that denominator, a one-decimal value fixes a narrow range of counts. For gender, the printed 45.5 over 778 implies a true percentage in [45.45, 45.55), which corresponds to a count in [353.6, 354.4) (derived). The only integer in that range is 354. The neighbouring counts give 353/778 = 45.373 (would print 45.4) and 355/778 = 45.630 (would print 45.6). The same uniqueness holds for all 30 printed percentages in the three tables (derived). In the education table, the printed 43.8 over 778 bounds the count to [340.38, 341.15), which contains only 341 (derived).

Only the printed arm sizes were tested as denominators. For example, the printed 50.5 for males in the control arm implies a count of 378 over 748 (378/748 = 50.535, derived). Other denominators were not tested, so the sensitivity result is confined to the printed arm sizes.

For the inferential statements, rounding bounds were computed as a sensitivity analysis only, not as checks. Using the printed beta and printed confidence limits, each rounded to two decimals, and a normal approximation for the test (the residual degrees of freedom are not printed; with 1526 participants the t and normal distributions are nearly identical), the implied two-sided p-value ranges are: overall trust, P=.89 gives a range of 0.845 to 1.000 (derived), which contains the printed value; author-trust interaction, P=.04 gives 0.017 to 0.109 (derived), which contains the printed value; additional-analysis overall trust, P=.97 gives 0.769 to 0.929 (derived), which does not contain the printed value. The last item is discussed below.

## Falsification Checks & Alternative Explanations

The required methods quote was supplied for each check. The falsification fields were checked against the paper's own methods text. No check returned a defect verdict, so no defect-level falsification was run.

Discrepancies seen but not counted:

- Party rows. The printed Republican, Democrat and Other counts sum to 773 in the intervention arm (5 short of 778) and 744 in the control arm (4 short of 748). The paper states pairwise exclusion for missing data and a missingness ceiling of 0.6 percent. The intervention shortfall is 5/778 = 0.643 percent (derived), which exceeds the 0.6 ceiling by 0.04 percentage point. A miss smaller than 0.2 point is not a finding under the audit rules, and the paper discloses pairwise exclusion, so this is recorded only here.
- Additional-analysis overall trust. The printed P=.97 lies outside the range 0.769 to 0.929 implied by the printed beta and interval under rounding bounds (derived). Both the printed and the bounded values are above .05, so the significance decision is unchanged. Under the rules for this audit, this is not a finding.
- Sample-flow arithmetic and the 38/778 (4.9%) and 14/748 (1.9%) comprehension percentages reproduce and are not discrepancies.

Alternative explanations for the reproduced margins are limited. Table 1 is internally consistent with the printed arm sizes, which is what a faithful table would show. This check does not establish that the table was derived from the analysed dataset, because the raw data were not retrieved.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three contingency checks on the printed Table 1 margins and percentages. It does not cover the trial's inferential results. The regression output, the covariate-adjusted models and the full outcome tables are in Multimedia Appendix 2, which was not part of the cached canonical source, and the raw data and analysis code were not retrieved. The p-value ranges above are derived from printed values and a normal approximation, and they are sensitivity bounds, not verified checks. The figures, including the CONSORT diagram and the interaction plots, were not read. The verdict does not evaluate the paper's conclusions about normative language, the preregistered interaction analysis, or the generalizability of the Prolific sample.
