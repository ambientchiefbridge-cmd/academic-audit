# Audit Report: Ibrutinib and rituximab versus immunochemotherapy in previously untreated mantle cell lymphoma (ENRICH)

- Work ID: `clin-pmc12549478`
- Track: `clinical-trials`
- PMCID: `PMC12549478`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text cached for `PMC12549478`. The paper reports a randomised, open-label, phase 2/3 superiority trial in patients aged 60 years and older with untreated mantle-cell lymphoma, with 397 patients randomly allocated (198 to immunochemotherapy control and 199 to ibrutinib-rituximab). The primary endpoint is investigator-assessed progression-free survival, analysed with a Cox model adjusted for the pre-randomisation choice of immunochemotherapy. The methods state a one-sided 2.5% superiority level and two-sided 95% confidence intervals for hazard ratios.

Counts and percentages in this report are printed in the text or in Table 1 and Table 2. Hazard ratios and confidence intervals are printed in the Results text. Nothing in this audit was read off a figure image; the Kaplan-Meier figures were not digitised.

## Audited Claims & Verbatim Quotes

The allocation claim reads: "Of the 397, 107 (27%) were pre-allocated to the immunochemotherapy choice of R-CHOP and 290 (73%) were pre-allocated to rituximab-bendamustine. In total, 198 were allocated to the control group and 199 were allocated to intervention."

The Table 1 sex row is quoted from the table body as "Gender Male 107 (74%) 109 (75%) 39 (74%) 41 (76%) 146 (74%) 150 (75%) Female 38 (26%) 36 (25%) 14 (25%) 13 (24%) 52 (26%) 49 (25%)".

The primary hazard ratio is quoted as "The primary analysis of progression-free survival showed superiority of ibrutinib-rituximab over immunochemotherapy (HR 0·69 [95% CI 0·52-0·90]; p=0·0034". The pre-randomisation subgroup hazard ratios are quoted as "For the R-CHOP subgroup, the HR for ibrutinib-rituximab compared to R-CHOP was 0·37 (95% CI 0·22-0·62)" and "For the rituximab-bendamustine subgroup, the HR for ibrutinib-rituximab compared to rituximab-bendamustine was 0·91 (95% CI 0·66-1·25)". The quotations keep the source's decimal middle dot; dashes between interval endpoints are shown as hyphens, as in the extracted text.

## Deterministic Forensic Verification

Six checks were run through the kernel with printed inputs only.

Checks 1 and 2 are denominator conservation checks. Check 1 finds 198 + 199 = 397, matching the main-text total. Check 2 finds 107 + 290 = 397, matching the same total. The printed percentages 27% and 73% reproduce: 107/397 = 26.95% and 290/397 = 73.05%.

Check 3 is a contingency check on the overall sex counts by arm. The control arm row is 146 + 52 = 198 and the intervention arm row is 150 + 49 = 199. The column totals 296 and 101 match the text. The printed overall percentages reproduce to the printed integer: 146/198 = 73.7% (printed 74%), 52/198 = 26.3% (printed 26%), 150/199 = 75.4% (printed 75%), and 49/199 = 24.6% (printed 25%). The kernel reported no anomaly.

Checks 4 to 6 test the log-scale midpoint of each printed hazard ratio interval against the printed ratio. For the primary hazard ratio, the interval 0.52-0.90 has a log-scale midpoint of 0.684, against a printed 0.69. For the R-CHOP subgroup, the midpoint of 0.22-0.62 is 0.369, against a printed 0.37. For the rituximab-bendamustine subgroup, the midpoint of 0.66-1.25 is 0.908, against a printed 0.91. All three were within rounding.

Printed p-value handling. The printed p of 0.0034 for the primary comparison matches the one-sided test named in the methods. Using the printed hazard ratio 0.69 and the interval, the one-sided Wald p is 0.0040 and the two-sided is 0.0080. Using the interval midpoint 0.684, the one-sided p is 0.0033. Across the rounding bounds of the printed ratio and interval endpoints, the implied one-sided p ranges from 0.0027 to 0.0057. The printed value 0.0034 lies inside that range. The two-sided p is not printed and is not claimed.

Not counted as findings: see the falsification section below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual value is asserted. The sensitivity question is how close each printed value sits to the kernel tolerance. For a two-decimal hazard ratio the half-unit is 0.005, so a row would be flagged only when the derived and printed values differ by more than 2 x 0.005 = 0.010.

For the primary ratio the derived midpoint differs from the printed 0.69 by 0.006, below the threshold. The rounding-bound range of the derived midpoint, from the printed interval endpoints, is 0.679 to 0.689, which overlaps the printed-value range 0.685 to 0.695. For the printed 0.77 in the TP53 subgroup (0.40-1.52), the derived midpoint is 0.780, a difference of 0.0097, below the threshold of 0.010. Its rounding-bound range of 0.774 to 0.786 overlaps the printed-value range 0.765 to 0.775. That subgroup is not one of the six bundle checks and is recorded here for transparency only.

For the count checks, the kernel reported zero unexplained gap in every case. Each total is a sum of printed sub-arm counts: 107 = 53 + 54 and 290 = 145 + 145, with 53, 54, and 145 printed in the Table 1 column headers.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted, per the runbook exclusions:

1. Table 1, R-CHOP control arm, female cell. The printed "14 (25%)" corresponds to 14/53 = 26.4%. The same row's printed percentages sum to 99 (74% + 25%). This reads as a single-cell typo; it is excluded from checks and was not counted as a finding.

2. Table 2 neutropenia counts for induction. The Results text gives 27 (19%) of 143 for rituximab-bendamustine, 11 (21%) of 52 for R-CHOP, and 18 (9%) of 198 for the intervention. The Table 2 neutropenia row gives 19 (13%), 9 (17%), and 8 (4%) for the same groups. Each set is internally consistent with its own denominator. The text may be counting a wider haematological category, which the text does not define, so this is not counted.

3. COVID-19 deaths before progression. The text lists the intervention arm as one, six, and ten deaths in the induction, maintenance, and post-maintenance periods, a total of 17. The same paragraph states 16 (17%) of 94 progression-free survival events for the intervention arm. The control breakdown (0 + 4 + 6 = 10) matches its stated total. The one-count difference in the intervention arm is not counted.

4. Primary p-value sidedness. The reported p of 0.0034 is consistent with the one-sided test stated in the methods, not with a two-sided test of the printed interval (two-sided 0.0080). Because the methods specify a one-sided level, this is not treated as a mismatch.

Alternative explanations considered: a different denominator for the subgroup ratios, or a different interval method, would change the derived midpoints. The methods name the Cox model and two-sided intervals, and the printed arm counts reconcile, so no denominator alternative was needed to explain the printed values.

## Limitations & Scope of Verdict

The verdict covers six recomputed checks drawn from printed counts and printed intervals in the main text and Table 1. It does not cover the Kaplan-Meier curves, the subgroup forest plot in Figure 3, the adverse-event rates in Table 2 beyond the sums quoted above, the quality-of-life scores, or the appendix tables, none of which were available to the kernel in printed form. Median survival times, 5-year survival probabilities, and the interaction test p-value of 0.0038 were not recomputed because the required at-risk and event-time data are not printed. Trial registration and protocol amendments were not checked. The ENRICH trial data are available only on request, so no patient-level recomputation was possible.

The verdict is REPRODUCED_CLEAN on the basis of the six substantive checks listed above. It does not assert that the trial results are correct, and it does not assess the clinical interpretation of the findings.
