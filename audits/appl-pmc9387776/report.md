# Audit Report: Self-administered transcranial direct current stimulation for pain in older adults with knee osteoarthritis: A randomized controlled study.

- Work ID: `appl-pmc9387776`
- Track: `applied-econ`
- DOI: `10.1016/j.brs.2022.06.003`
- PMCID: `PMC9387776`
- Journal: Brain stimulation
- Trial registration: ClinicalTrials.gov NCT04016272

## Target Work & Canonical Source Anchors

- `pmc_pmc9387776` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9387776&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The paper reports a double-blind, sham-controlled, phase II randomized trial of self-administered home tDCS for knee osteoarthritis pain. The Methods describe 120 participants assigned 60 per arm, with a 15-session, 3-week course and follow-up at 3 months. The primary outcome is the numeric rating scale (NRS) change at 3 weeks. Table 1 gives baseline characteristics by arm, Table 2 gives NRS and WOMAC changes with Wilcoxon statistics, Tables 3 and 4 give mixed-model profile estimates, and Table 5 gives questionnaire item means. The precheck found five tables, three figures and no supplement. The figures were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline counts and percentages of Table 1, the Wilcoxon-based p-values of Table 2, the effect sizes reported in Table 2 and the Results, the participant flow stated in the Results, and the number randomized as stated in the Methods, the Abstract and the Results. Each sealed check quotes its source passage in `source_locator` and `additional_locators`. Two of the quoted passages are: "120 individuals who meet eligibility criteria and give informed consent were randomly assigned" (Methods) and "Therefore, 123 participants were randomly assigned" (Results). The same Results paragraph states that 129 were assessed and 6 declined, and that one active and two sham participants withdrew, leaving 120 who completed all sessions.

## Deterministic Forensic Verification

Six checks were sealed. Four are contingency checks on Table 1 count blocks with the arm sizes of 60 as the denominator: gender (2 rows, percentages only, passing), race (5 rows, with the printed p of 0.23), marital status (6 rows, printed p of 0.70), and K/L grade (4 rows, printed p of 0.37). Each block sums to 60 in each arm. All 34 arm-level percentages reproduce at one decimal. The race, marital and K/L p-values reproduce under the Pearson chi-square, giving 0.2262, 0.6978 and 0.3714 respectively, and all three round to the printed values.

Two checks are findings. The first is a contingency check on the gender p-value. The printed p of 0.70 does not reproduce. The Pearson chi-square gives 0.6947, and the likelihood-ratio form also gives 0.6947. Yates gives 0.8444 and Fisher's exact test gives 0.8446. Only the Pearson and likelihood-ratio forms are near the printed value, and neither rounds to 0.70 at two decimals. The gap is 0.0053, which is 0.0003 beyond the half-unit of 0.005 at two decimals. It is recorded as a minor rounding discrepancy (tier 3) that does not affect the headline result.

The second finding is a claim-consistency mismatch on the number randomized. The Methods and the Abstract give 120, and the Results give 123 for the same randomization step. The difference is 3 people, and the matched-claim tolerance at zero decimals is 1. This is a tier 2 count discrepancy. It does not affect the headline result, because the pain comparison uses the 60 and 60 participants who completed the study. The Abstract's own count of people randomly assigned would change from 120 to 123. The analysed counts of 60 per arm are consistent across the Abstract, Methods and Results.

Hand checks that were not sealed, with their results:

- Effect sizes. The pooled-SD effect sizes recompute to 1.199 (NRS 3-week), 0.2294 (WOMAC 3-week), 0.5496 (NRS 3-month), and 0.016 (WOMAC 3-month). These round to 1.20, 0.23, 0.55 and 0.02 respectively, so all four match. The within-group ratios in the text (1.12 and 0.57) also match.
- Wilcoxon p-values. The printed Wilcoxon statistics are consistent with the Mann-Whitney U normal approximation. NRS 3-week (2879.5) gives p below 0.0001. NRS 3-month (2392.5) gives p = 0.0019, consistent with below 0.01. WOMAC 3-week (2110) gives p = 0.104, consistent with 0.10. WOMAC 3-month (1912.5) gives p = 0.5549 without continuity correction and 0.5566 with it. The printed 0.56 matches only the continuity-corrected form. Because the paper does not state which form it used, this value is not sealed.
- Baseline continuous p-values. Student t from the printed means and SDs gives age p = 0.41, against a printed 0.54; BMI p = 0.908, against a printed 0.90; OA duration p = 0.885, against 0.89; NRS p = 0.271, against 0.27; and WOMAC p = 0.530, against 0.53. The baseline test is not named, so the age value is not sealed as a finding. The BMI value reproduces once the rounding of the printed means is allowed for (p from 0.903 to 0.913).
- Table 3 and 4 internal consistency. The sham baseline intercepts (NRS 50.63, WOMAC 43.88) equal the sham baseline means in Table 1. The active-arm differences (4.42 and -1.88) equal the arm differences in Table 1 (55.05 minus 50.63, and 42.00 minus 43.88). Week-3 sham changes equal Table 2. The active week-3 WOMAC change (-10.95) equals -8.08 plus -2.87. The active week-3 NRS change is -24.06 from the coefficients and -24.07 in Table 2, a difference within rounding.
- Confidence bounds. In Tables 3 and 4, the printed bounds differ from estimate plus or minus 1.96 times the printed SE by at most 0.03 on each side. That is the kernel's containment tolerance, so these are not findings.
- Power. At 54 per group (60 less 10 percent attrition), the minimum detectable effect at 80 percent power is 0.539, which rounds to the stated 0.54, and the power for d = 0.89 is 0.9956, consistent with "more than 99 percent".
- Flow arithmetic. 129 less 6 gives 123, and 123 less 3 gives 120. Both hold. The per-arm randomized split is not printed.
- Descriptives. The pooled mean age of the two arms is 65.96 and the pooled SD is 8.409, consistent with the text's "66 years (SD = 8.41)". 82 of 120 is 68.3 percent.
- Responders. 36 plus 24 and 14 plus 46 each equal 60. Responder percentages are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the gender p-value, the printed 0.70 would need a Pearson statistic between 0.1433 and 0.1537, which gives a p between 0.695 and 0.705. The recomputed Pearson statistic is 0.1540 on 1 degree of freedom. For the randomized count, the printed figures imply 120 if the Methods wording is read as the analysed sample, and 123 if it is read as the randomized sample. Neither reading is printed as a per-arm split, so the allocation of the 3 extra participants cannot be recovered from the paper. Rounding bounds are the printed precision of each value: a two-decimal p has a half-unit of 0.005, and a zero-decimal count has a half-unit of 0.5.

## Falsification Checks & Alternative Explanations

For the gender p-value, the main benign explanation is a different test that the paper does not name. The race, marital status and K/L p-values in the same table reproduce under the Pearson chi-square, which makes that less likely. The four forms the kernel can compute were all tried, and none reproduces 0.70 within a half-unit. The likelihood-ratio form gives 0.6947, the same as Pearson. The remaining explanations are a rounding or transcription slip, which the tier 3 severity reflects. Table footnotes give no alternative denominator for the gender row, and the gender counts sum to 60 in each arm.

For the randomized count, the main alternative is that 120 describes the analysed sample. Under that reading the Methods sentence would be a description of the analysed group and not a contradiction. The paper does not say so. The Abstract and Methods both say "randomly assigned", and the Results state 123 for the same step. The two sections therefore do not agree on the randomized count, and the alternative does not clear the finding.

The precheck bounded-scale lead flagged the OA duration row (mean 69.25, SD 82.87 months). It assumed a 0 to 96 month scale that the paper does not print. Without an upper bound, a right-skewed duration with mean 69.25 months can have an SD of 82.87, so the lead is not a kernel failure and is not sealed. The same applies to the active-arm row (mean 71.35, SD 75.86). The remaining items were not sealed for the following reasons. The baseline age p-value depends on an unnamed test, and the BMI p-value is inside the rounding of the printed means. Table 5 has no denominators. The figures were not read as images. The trial registration (NCT04016272) was compared on enrollment and participant flow. Its participant flow lists 61 active and 62 sham participants started (123 in total), 60 and 60 completed, and 1 active and 2 sham withdrawals. These figures agree with the Results (123 randomized, 120 analysed) and not with the 120 randomized in the Methods and Abstract, which supports the finding above. The registry's primary outcome is the 3-week NRS change, matching the paper. The precheck also flagged a post-completion registry update 551 days after the completion date. The record's content was not compared beyond the enrollment and flow fields, so that update is not tested.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 to 4, the Results text and the Abstract numbers that repeat them. The cached source is the PubMed Central full text. Supplementary material is not included in the source, and the figures were not read as images. The findings are count and p-value discrepancies at the printed precision. Neither finding changes the direction of the reported pain effect, but the randomized count cannot be reconciled with the printed text, and the gender p-value is a recomputation from the printed counts under a Pearson form that the paper does not name. The verdict FINDING_CONFIRMED refers only to these two sealed discrepancies. The sealed percentage and p-value checks reproduce, and the remaining effect sizes and Wilcoxon p-values are hand checks listed above.
