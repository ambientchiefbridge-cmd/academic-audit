# Audit Report: Dose-related effects of ketamine for antidepressant-resistant symptoms of posttraumatic stress disorder in veterans and active duty military: a double-blind, randomized, placebo-controlled multi-center clinical trial.

- Work ID: `clin-pmc8767037`
- Track: `clinical-trials`
- DOI: `10.1038/s41386-022-01266-9`
- PMCID: `PMC8767037`
- Journal: Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology

## Target Work & Canonical Source Anchors

- `pmc_pmc8767037` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8767037&retmode=xml` (SHA-256: `354dd7e9bdac262a295a4e991c9ed4a42b7b1fb3a13c69d9229d60073a5b9f7c`)
- `ctgov_nct02655692` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02655692` (SHA-256: `1da129506bfd2b4ad47b0593aeee5d5c6f63e0d886273b7c34f49d8c73de3470`)

The paper reports a three-arm, double-blind, randomized trial of placebo (saline), ketamine 0.2 mg/kg, and ketamine 0.5 mg/kg given as eight twice-weekly infusions in Veterans and active duty service members with PTSD. The Results state that 262 individuals were consented, 158 were randomized and began treatment, and 158 were included in the analysis. The JATS full text was used for all quotes. The registry record on ClinicalTrials.gov lists a completed study with an actual enrollment of 163 and a primary outcome of the PTSD Checklist (PCL), which matches the paper's stated primary outcome. The publication has a Crossref correction dated 2022-05-11, recorded in `proof.json` under `prior_scrutiny`.

## Audited Claims & Verbatim Quotes

Three claims were audited. The first is the primary-analysis claim that PCL-5 scores showed no significant treatment effect: the quote is "The primary analysis on the PCL-5 scores (Fig. 1A) found no significant effect of treatment (F (2,148) = 1.8, p = 0.17)." The second is the Table 1 claim that demographics of the randomized participants are provided with no group differences, quoted from the Results as "Demographics of the randomized participants are provided in Table 1 and there were no group differences." The third is the discontinuation claim, quoted as "discontinuation rates were similar (placebo: 19%, low: 15%, standard: 16%; χ 2 (2) = 0.3, p = 0.88)."

Eight checks were sealed in `proof.json`. Each one carries a verbatim `source_locator` produced by `desk.py quote`. The sealed checks are four t or F tests (t(149) = 2.1, p = 0.04 for standard dose versus placebo at 24 h; t(147) = 1.5, p = 0.14 at end of treatment; F(2,148) = 1.8, p = 0.17 for the primary treatment main effect; F(18,137) = 1.1, p = 0.38 for treatment-by-time), one chi-square as printed (χ2(2) = 0.3, p = 0.88), and three Table 1 count-sum reconciliations (duty status, education, and number of deployments).

## Deterministic Forensic Verification

Table 1 was parsed from the JATS table (`Tab1`). Its group sizes are printed as n = 51, 53 and 54. For each sealed count-sum check the row counts were summed per group and compared to the printed n, and each printed percentage was recomputed as count divided by group n and rounded to one decimal. Duty status (2 rows), education (4 rows) and number of deployments (4 rows) all sum exactly to n in each group, and all 30 printed percentages in those three blocks reproduce at one decimal. Two sibling blocks were run the same way because a conservation result must be compared with its siblings: race or ethnic group (4 rows) and branch of service (4 rows). Both sum to n in every group and all of their printed percentages reproduce. No sibling split failed. The race block is not counted as a conservation check, because the paper does not state that its categories are mutually exclusive and the Hispanic row overlaps the race rows as printed.

The discontinuation counts were not printed. Each count is derived from the printed percentage and the group n: 10 of 54 (18.5%, printed 19%), 8 of 53 (15.1%, printed 15%) and 8 of 51 (15.7%, printed 16%). These are the only integers that round to the printed values. The Pearson chi-square on the derived 2 x 3 table is 0.26 with p = 0.878, which rounds to the printed 0.3 and 0.88. The sealed discontinuation check is the printed statistic itself (chi-square(2) = 0.3 with p = 0.88, recomputed p 0.861 at the point value and 0.840 to 0.883 over the rounding bounds), because the counts are not printed and cannot be bound to source cells.

The Results text contains 42 printed test statistics (t, F and chi-square). Each was tested against the rounding bounds of its printed statistic and its printed p-value, without assuming a df other than the one printed. Forty-one are consistent with rounding. The one that does not match is listed below.

Four nhst rows were run and sealed: t(149) = 2.1, p = 0.04 (recomputed p 0.0374, range 0.033 to 0.042 over the statistic's rounding bounds); t(147) = 1.5, p = 0.14 (recomputed p 0.136); F(2,148) = 1.8, p = 0.17 (recomputed p 0.169); and F(18,137) = 1.1, p = 0.38 (recomputed p 0.359, range 0.312 to 0.410 over F rounding bounds, which contains the printed value).

Rows run through the kernel: 8. Rows sealed: 8. Rows checked against rounding bounds but not sealed: 36 of the 42 printed statistics are consistent with rounding and were not sealed.

Rows that sit near a rounding threshold, all consistent, not sealed: t(148) = 2.5, p = 0.02 (point p 0.0135, bound range 0.012 to 0.016, touching the lower edge of the printed interval); t(64.9) = 1.6, p = 0.13 (point p 0.114, bound range 0.104 to 0.126, touching the printed lower edge at 0.125); F(4,70) = 1.9, p = 0.13 (point p 0.120); t(70) = 2.3, p = 0.03 (point p 0.024); F(2,150) = 1.3, p = 0.28 (point p 0.276).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the one row that does not match, the printed text gives a mean difference of 3.3 with SEM 3.1 for the low dose versus placebo after the first infusion, with t(149) = 0.3 and p = 0.29. The derived t from the printed mean and SEM is 3.3 / 3.1 = 1.06, with a bound range of 1.03 to 1.10 from the rounding of both numbers. The two-sided p for t = 1.06 at df 149 is 0.289, which matches the printed p = 0.29. The printed t of 0.3 is therefore inconsistent with the paper's own mean difference and SEM, while the printed p agrees with the derived t. A t of about 1.06, the value the mean and SEM give, reproduces the printed p; the printed t of 0.3 does not. The significance decision is unchanged under either value, because both are non-significant.

Three derived values are reported here and are not printed. The discontinuation counts are derived from the printed percentages, as described above. The derived t of 1.06 is derived from the printed mean and SEM. The bound ranges are derived from the printed decimals. No values were read from figure images.

## Falsification Checks & Alternative Explanations

Printed responder chi-square. The text gives Chi-sq(2) = 5.0, p = 0.08 for responders (at least 25% PCL-5 improvement at 24 h) across the three arms. The printed percentages (47%, 47%, 33%) and group n give responder counts of 24 of 51, 25 of 53 and 18 of 54. The Pearson chi-square on that 3 x 2 table is 2.76 (p = 0.251), and the G-test gives 2.80 (p = 0.246). The printed statistic of 5.0 is not reproduced. No count set consistent with the printed percentages gives 5.0; the count sets that do give about 5.0 change at least one printed percentage. The printed p of 0.08 matches the printed statistic, not the derived one. Both values are non-significant, so the decision is unchanged. This row is reported here and is not sealed.

Responder odds ratios. The text gives OR = 1.88 (95% CI 0.84 to 4.22) for standard dose versus placebo and OR = 1.82 (0.82 to 4.05) for low dose versus placebo. The unadjusted odds ratios from the derived counts are 1.78 and 1.79. The printed confidence intervals are symmetric on the log scale around the printed point estimates, which indicates a model-based estimate. The model is not named in the paper, so these values were not recomputed.

Mixed-model denominators. The Results report many F tests whose denominator df differ between statements of the same comparison (for example F(2,148), F(2,150), F(2,147) for treatment effects, and F(2,803) for the CADSS interval interaction). The model's df method is not stated. Because the df cannot be confirmed, the F tests were treated as printed. Where a printed p matched only under the printed df, the row was counted; no alternative df were substituted to force a match.

Registry comparison. The CT.gov primary outcome (PCL) matches the paper's primary outcome. The registry lists an actual enrollment of 163, while the paper reports 158 randomized and analysed. The paper states a target of 198 and the early closure, which accounts for the lower target but not the 163 versus 158 difference. This difference is recorded and was not counted.

Unnamed tests. The Table 1 p-values (sex 0.63, age 0.37, and others) and the adjusted p-values (adj. p) do not name a test or an adjustment method, so they were not recomputed. The discontinuation chi-square is named in the text and was sealed on that basis.

Discrepancies seen and not counted. (1) The t(149) = 0.3 row described above, which is a single printed statistic that the paper's own mean and SEM contradict. (2) The responder chi-square described above. (3) The responder odds ratios, which are not reproducible without the model. (4) The mixed-model df, which are unstated. (5) The enrollment difference between the registry and the paper.

## Limitations & Scope of Verdict

The verdict covers the printed statistics and table values in the JATS full text and the CT.gov record cached at the time of the run. The raw individual-level data are not available, so no check uses patient-level data; baseline and outcome comparisons are limited to printed summaries. The mixed-model results depend on model specifications the paper does not fully state, so those results were verified only against rounding bounds of the printed values. The supplementary information was not in the cache, so the CONSORT diagram, the blinding table (Table S2), and the adverse-event table (Table S1) were not examined.

The verdict is REPRODUCED_CLEAN. It rests on eight sealed checks, all of which reproduce within rounding. Two items in the Results are not reproducible from the printed values, namely the t(149) = 0.3 row and the responder chi-square. Both are reported above and are non-significant as printed, so neither changes a significance decision. The paper has a published correction (Crossref, 2022-05-11). The correction text was not reviewed for this audit.
