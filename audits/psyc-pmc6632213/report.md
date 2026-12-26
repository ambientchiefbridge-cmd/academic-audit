# Audit Report: The Society for Immunotherapy of Cancer consensus statement on immunotherapy for the treatment of squamous cell carcinoma of the head and neck (HNSCC).

- Work ID: `psyc-pmc6632213`
- Track: `psych-behavior` (as recorded in the work metadata)
- DOI: `10.1186/s40425-019-0662-5`
- PMCID: `PMC6632213`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

The paper is a consensus statement from a Society for Immunotherapy of Cancer subcommittee on immunotherapy for recurrent or metastatic head and neck squamous cell carcinoma. The subcommittee had 18 participants, and consensus was defined as at least 75% agreement. Table 1 lists clinical recommendations with consensus or level-of-evidence labels. Table 2 summarizes published trials of immunotherapy combinations, with their results as stated in the statement.

The canonical source is the PMC JATS XML, `pmc_pmc6632213`. The publisher PDF and the three additional files were not retrieved. The cached registry records for the trials named in Table 2 were not used, because the table makes no registry-type claims about design or outcomes. Precheck found no retraction, expression of concern or public scrutiny for this article.

## Audited Claims & Verbatim Quotes

Claim 1, Table 2 photoimmunotherapy row: "ORR*IRC of 28% (8/28), CR of 14% (4/28) [149]." The same row gives "Median PFS for 28 evaluable patients was 173 days (5.7 months)."

Claim 2, Results, KEYNOTE-012: "ORR was 32% (9/28 patients) and 14% (15/104 patients) among patients with HPV+ and HPV- disease, respectively."

Claim 3, Results, HIV section: "HIV remained suppressed in 26 of the 28 (93%) with undetectable HIV load."

Claim 4, Results, KEYNOTE-040: "Pembrolizumab monotherapy significantly prolonged OS in patients with a CPS ≥20 (14.9 vs 10.7 months, respectively; HR 0.61 [95% CI 0.45–0.83]) and in patients with a CPS ≥1 (12.3 vs 10.3 months, respectively; HR 0.78 [95% CI 0.64–0.96])."

Claim 5, Results, OS comparison: "(HR 0.74; 95% CI: 0.58–0.93, p = 0.0070)".

Claim 6, Results, PD-L1 section: "HR: 0.74 (95% CI: 0.58–0.93), p = 0.0049)".

Claim 7, Methods: "Consensus was defined as ≥75% agreement among subcommittee members."

![Mechanism diagram](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Percentage and count pairs. I tested ten printed percentages that carry both a count and a denominator in the text or Table 2. Rows run: 10. Rows sealed: 10. Nine pass: 4 of 28 gives 14.29, printed 14; 9 of 28 gives 32.14, printed 32; 15 of 104 gives 14.42, printed 14; 26 of 28 gives 92.86, printed 93; 139 of 240 gives 57.92, printed 58; 5 of 30 gives 16.67, printed 17; 24 of 36 gives 66.67, printed 66.7; 9 of 16 gives 56.25, printed 56; and 11 of 23 gives 47.83, printed 48. One fails: 8 of 28 gives 28.57, which rounds to 29 at zero decimals, but Table 2 prints 28% (chk-1, a miss of 0.57 points against a half-unit tolerance of 0.5). It is sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY, tier 3.

One result printed twice. The KEYNOTE-040 survival comparison for a PD-L1 combined positive score of at least 1 appears in two sections. Both print HR 0.74 with a 95% interval of 0.58 to 0.93 and cite reference 44. The first prints "p = 0.0070" and the second prints "p = 0.0049". The gap of 0.0021 is far outside the 0.0001 rounding tolerance. It is sealed as CLAIM_CONSISTENCY_MISMATCH, tier 3 (chk-9).

Hazard ratios. I tested three printed hazard ratios with their 95% intervals against the log-scale midpoint, with decimals set to two. HR 0.61 (0.45 to 0.83) gives a midpoint of 0.6111; HR 0.78 (0.64 to 0.96) gives 0.7838; HR 0.74 (0.58 to 0.93) gives 0.7344, which is inside rounding of the printed 0.74 once the interval bounds are allowed their own half units. All three passed (chk-6, chk-7, chk-8). Rows sealed: 3. The other hazard ratios printed with intervals in the text also fall inside the log-scale midpoint tolerance by hand and were not sealed.

Totals sealed: fourteen checks (chk-1 to chk-14), two failing (chk-1 and chk-9) and twelve passing.

Not sealed. The p-value 0.0070 for the HR 0.74 comparison is not tested by the kernel, which checks only whether the interval and p agree on significance. The Wald p-value implied by the printed interval is 0.0124 (standard error 0.1205 on the log scale). Both values are below 0.05, so the significance decision agrees, but the test behind the printed p-value is not named. The trial p-values in Table 2 (0.0007, 0.0086 and 0.0034 for KEYNOTE-048) have no test statistic or degrees of freedom printed, so the nhst kernel cannot recompute them. The percentages 82% and 94% in the Results have no printed denominators, so they cannot be recomputed.

Day-to-month conversions. 173 days divided by 30.44 gives 5.68 (printed 5.7 months); 278 days gives 9.13 (printed 9.1 months). These agree but have no kernel mode and were not sealed.

Subcommittee composition. The printed role counts (6, 5, 4, 1, 1 and 1) sum to the printed 18. The text introduces the list with "including", so the list is not shown to be exhaustive, and a count-only sum is not a substantive check.

Middle-dot decimals. The median OS interval for 7.1 months is printed with middle-dot decimals ("5·7–8·3"). No check uses that interval.

## Counterfactual Mechanism & Sensitivity Analysis

For the photoimmunotherapy cell, the printed 28% would be reproduced by a truncation rule, since 28.57 truncated is 28. The same paper, however, prints 26 of 28 as 93%. The exact value is 92.86, which truncation would print as 92, so the paper's convention is rounding and not truncation. Under rounding, no count out of 28 gives 28%, because 7 of 28 is 25.00% and 8 of 28 is 28.57%. The printed value is reproduced by 8 of 29 (27.59%), which rounds to 28%. The paper states 28 evaluable patients in the same row, so no other denominator is stated. Using 30, the cohort size printed in the same sentence, gives 8 of 30 = 26.67%, which rounds to 27%, so it also does not reproduce 28%.

Sensitivity of the passing rows: 9 of 28 (32.14) and 4 of 28 (14.29) fall within half a unit of their printed values; 15 of 104 (14.42) and 26 of 28 (92.86) also do.

For the repeated survival result, the interval does not settle which p-value is intended. The two-sided p implied by the interval is about 0.012 and the one-sided value is about 0.006. Both printed values are below 0.05, so the significance decision is the same.

## Falsification Checks & Alternative Explanations

Different subgroup. The first KEYNOTE-040 sentence defines the group as a score of at least 1, and the second prints "> 1". A different group would normally change the hazard ratio or the interval, and both are identical. The paper does not state that the two p-values come from different tests or data cuts.

Alternative denominator. The only denominator that reproduces 28% under rounding is 29, which the paper does not print. The row names 28 evaluable patients and the CR value uses 28, so the alternative is not supported by the paper.

Alternative rounding. Truncation reproduces the photoimmunotherapy value but not the printed 93% for HIV suppression, so it is not the paper's convention.

Source transcription. The sealed quotes come from the JATS XML. The Table 2 cell is a summary of a trial published elsewhere (reference 149). The trial's own publication was not retrieved, so the printed 28% may match the source trial's text, but this audit tests only the printed values.

Trial results as summarized. Results from KEYNOTE-040, KEYNOTE-048 and KEYNOTE-012 are reproduced in the statement as printed. The audit did not check them against the original trial publications.

## Limitations & Scope of Verdict

This is a consensus statement with few counts and statistics. Table 1 is qualitative, so most recommendations could not be tested. The verdict is limited to the fourteen sealed checks: one single-cell rounding miss, one p-value printed two ways, and twelve passing checks on counts and hazard-ratio intervals. The supplementary files and the publisher PDF were not retrieved. The cited trial publications were not checked. The verdict does not characterize the quality of the consensus process.
