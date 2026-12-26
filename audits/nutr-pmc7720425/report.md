# Audit Report: Long-term effects of PM 2·5 on neurological disorders in the American Medicare population: a longitudinal cohort study.

- Work ID: `nutr-pmc7720425`
- Track: `nutrition-epi`
- DOI: `10.1016/s2542-5196(20)30227-8`
- PMCID: `PMC7720425`
- Journal: The Lancet. Planetary health

## Target Work & Canonical Source Anchors

- `pmc_pmc7720425` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7720425&retmode=xml` (SHA-256: `d36e6ee7dbb62fdd281694b3e7ff1b3e88d4e497b1684c6cf47bdfb79bc03523`)

The target is a 2020 longitudinal cohort study of fine particulate matter (PM2·5) and first hospital admission with a Parkinson’s disease or Alzheimer’s disease and related dementias code. The cohort is all fee-for-service Medicare beneficiaries aged 65 years or older in the contiguous United States, 2000–16. The canonical source is the JATS XML anchor above. It prints two tables: Table 1 (cohort characteristics for the full cohort of 63 038 019 individuals and the low-exposure cohort of 21 928 573) and Table 2 (cause-specific admissions and hazard ratios). The appendix and the three figure images were not retrieved, so the appendix sensitivity analyses and figure values are outside this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort counts in Table 1, the admission counts and hazard ratios in Table 2, and the count statements in the abstract and results text. Each quoted passage below is taken from the canonical XML.

- Table 1 header: "Full cohort (n=63 038 019)" and "Low-exposure cohort (n=21 928 573)".
- Abstract: "we identified 1·0 million cases of Parkinson’s disease and 3·4 million cases of Alzheimer’s disease and related dementias".
- Table 2, main analyses: "HR per 5 μg/m3 PM2·5 | 1·13 (1·12–1·14) | 1·13 (1·12–1·14)".
- Table 2, low-exposure analyses: "1·14 (1·12–1·16) | 1·18 (1·15–1·21)".
- Results: "Of the Parkinson’s disease cases, 77 016 (7·5%) of 1 033 669 had Parkinson’s disease as the primary discharge diagnosis code".
- Results: "In our main analysis, 956 653 (92·5%) of the Parkinson’s disease cases and 2 922 537 (85·3%) of the Alzheimer’s disease and related dementias cases that we identified were based on secondary causes and had a different primary cause of admission."
- Results: "and of the Alzheimer’s disease and related dementias cases, 502 565 (14·7%) of 3 425 102 did."
- Results, sensitivity analyses: "The primary discharge code appeared in 392 588 (41·1%) cases of Parkinson’s disease and 1 323 044 (45·3%) cases of Alzheimer’s disease and related dementias."

Each Table 1 block (age at entry, sex, race and Medicaid eligibility) was tested in both cohort columns. The count rows of each block were summed and compared with the printed column total. All printed percentages in these blocks were recomputed by hand, because the middle-dot decimals in the source cannot be bound to a kernel check.

## Deterministic Forensic Verification

Ten count-partition checks were sealed with the denominator-conservation kernel. Each check sums printed subgroup counts and compares the sum with a printed total. Eight checks cover Table 1: four blocks in each of the two cohort columns. Two checks cover the Parkinson’s and Alzheimer’s admission splits in the results text. All ten sums close exactly, with a gap of zero. The kernel returns REPRODUCED_CLEAN for each. The denominator-conservation mode takes no bindings, so no published number needed to be bound to a token for these checks.

The printed percentages were recomputed by hand from the printed counts. For the full cohort, the age percentages are 77·4, 16·7, 5·3 and 0·6 (the 105–114 row is below 0·1). The exact values are 77.39, 16.74, 5.28 and 0.60. The low-exposure age percentages are 77·6, 16·8, 5·2 and 0·5, with exact values 77.57, 16.75, 5.17 and 0.50. Sex, race and Medicaid percentages in both columns also reproduce at the printed precision: for example, men are 44·9% of the full cohort (exact 44.89%) and 46·0% of the low-exposure cohort (exact 45.99%). All 24 printed percentages in these blocks reproduce. These values are derived, not kernel-tested.

The two hazard-ratio rows were not sealed as substantive checks. Each interval contains its point estimate, and the log-scale midpoint of each interval rounds to the printed estimate (for example, the low-exposure Alzheimer’s interval 1·15–1·21 has a log-scale midpoint that gives 1·18). No standard error, test statistic or p value is printed, so these are containment checks only. The Results text repeats the Table 2 hazard ratios exactly.

The results-text percentages for the admission splits also reproduce by hand: 77 016 / 1 033 669 = 7.45%, printed 7·5%; 956 653 / 1 033 669 = 92.55%, printed 92·5%; 502 565 / 3 425 102 = 14.67%, printed 14·7%; and 2 922 537 / 3 425 102 = 85.33%, printed 85·3%.

One printed value did not reproduce and is listed unsealed. The sensitivity paragraph prints 392 588 (41·1%) Parkinson’s cases with a circulatory primary code. Its count is printed with a space, so it cannot be bound to a kernel check and no check was sealed for it. By hand, 392 588 / 956 653 = 41.04%, which prints as 41.0%, not 41.1%. Against the all-cases total of 1 033 669, the figure is 37.98%. The same paragraph’s Alzheimer’s figure, 1 323 044 (45·3%), reproduces against the secondary-cause denominator 2 922 537 (45.27%, printed 45.3%).

Totals of the checks: 10 kernel checks run and sealed; 24 printed percentages recomputed by hand; 4 hazard-ratio rows checked by containment only; the abstract count statement, the Table 2 person-year and follow-up values, the overlap and coverage percentages, and the sensitivity hazard ratios checked by hand or by containment only; 1 printed percentage listed unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two steps used for the sealed checks: the printed subgroup counts are summed and compared with the printed total, and the result is compared with the printed percentages. The unsealed row is the only place where the two steps disagree.

For the 41·1% value, the implied numerator and denominator were computed from the printed counts. At the printed denominator of 956 653, a value of 41.1% requires a numerator between 392 706 and 393 662 (a 0.05 percentage-point half-unit on each side of 41.1%). The printed numerator of 392 588 is 118 below the lower bound. Conversely, with the printed numerator of 392 588, a denominator between 954 042 and 956 365 would print as 41.1%. The printed secondary-cause count of 956 653 lies 288 above the upper bound. Neither printed candidate denominator reproduces the value, so the discrepancy does not depend on which of the two printed candidates the authors used.

The sensitivity to the denominator choice is therefore large in one direction only. Moving from 956 653 to 1 033 669 lowers the value to 37.98%, which widens the gap rather than closing it. The paper does not state the denominator used for this sentence. If the count were bindable, the failing check would be sealed as a finding of the smallest tier, because the gap is 0.06 percentage points. It has not been sealed, for the binding reason given above.

Tightest rounding margins among the 24 Table 1 percentages, all of which reproduce as printed because the counts are exact integers: low-exposure age 75–84 is 16.7514% (printed 16·8%), 0.0014 above the 16.75 boundary; full-cohort Black share is 8.7464% (printed 8·7%), 0.0036 below 8.75; full-cohort Medicaid-eligible share is 12.4587% (printed 12·5%), 0.0087 above 12.45; full-cohort ineligible share is 87.5413% (printed 87·5%), 0.0087 below 87.55; full-cohort White share is 84.4401% (printed 84·4%), 0.0099 below 84.45; full-cohort age 75–84 is 16.7360% (printed 16·7%), 0.0140 below 16.75. The low-exposure Medicaid shares (10.9690% and 89.0310%) sit 0.0190 from their boundaries. Because the counts are printed as exact integers, these margins add no uncertainty to the reproduction; the rows are listed so that a reader can see how close each one sits to a rounding boundary.

## Falsification Checks & Alternative Explanations

The admission-split checks were tested against the paper’s own statement that the secondary-cause cases are the complement of the primary-code cases. The methods quote used for those checks is the sentence stating that the 956 653 Parkinson’s cases and 2 922 537 Alzheimer’s cases were based on secondary causes and had a different primary cause of admission. The Methods also define the outcomes as principal or secondary diagnoses. Both partitions close exactly, so the partition assumption is consistent with the printed numbers.

The Table 1 checks rest on the abstract’s statement that the cohort includes all fee-for-service beneficiaries aged 65 years or older with no exclusions. The printed column totals are then the sum of the printed blocks, and the sums close. A subgroup that was excluded from the printed blocks would have to appear as a printed count, and none is printed.

For the 41·1% value, the alternative explanations considered were: a denominator of 1 033 669 (gives 37.98%), a denominator of 956 653 (gives 41.04%), and a different count used in the analysis. The third alternative cannot be tested from the printed values. The paper’s appendix (page 8), which is not retrieved here, is cited in the Results for the primary-code distribution of secondary-cause cases, and that distribution could settle the denominator. It was not available.

The hazard-ratio rows were not substantively tested. A substantive test would need a printed standard error, test statistic or p value, and none is printed. The containment result therefore establishes only that the intervals are consistent with their estimates.

Prior scrutiny: precheck and the source metadata list one PubPeer thread with one comment, last dated 2026-10-13. The comment text was not retrieved, and this audit does not rely on it. It is recorded in the prior_scrutiny field of the proof.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the ten sealed count-partition checks. It does not cover the hazard ratios, the Table 2 person-year and follow-up values, the appendix sensitivity analyses, the figures, or the Medicare source data. The Medicare data were not downloaded, and no model was refit. The audit uses only the values printed in the canonical XML.

One printed percentage, 41·1% in the sensitivity paragraph, could not be bound to a kernel check and is listed as unsealed. Its recomputation is shown above. A reader should weigh this unsealed value together with the verdict. The verdict does not state that the value is correct, and it does not state that it is in error; it states only that the sealed checks reproduce and that this value was not sealed.

The Table 1 percentages were recomputed by hand, not by a kernel check. The hazard-ratio intervals were checked for containment only. The appendix and figure images were not retrieved, so no value was read off a figure. The scope of the audit is the printed numbers in the main text and the two tables.
