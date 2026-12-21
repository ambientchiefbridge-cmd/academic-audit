# Audit Report: Low-Density Lipoprotein Cholesterol Lowering With Inclisiran Plus Usual Care in Recent Acute Coronary Syndrome: VICTORION-INCEPTION, a Randomized, Controlled, Open-Label Trial.

- Work ID: `nutr-pmc13279551`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.125.043655`
- PMCID: `PMC13279551`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The target is VICTORION-INCEPTION, a 330-day phase 3b, open-label, randomized trial of inclisiran plus usual care versus usual care in 400 adults discharged after an acute coronary syndrome. The article was received 2025-05-12, accepted 2026-03-26, and published 2026-05-14 in the Journal of the American Heart Association. The canonical source is the PMC JATS XML (SHA-256 `311e35670bfa554f023ef735079606282f788c2deea15fe1ad47df683d112d03`). Five ClinicalTrials.gov JSON records are cached as anchors. They were used only for registration dates in precheck, and no check in this report depends on them.

Two printed tables were available in the text. Table 1 reports baseline characteristics in the full analysis set, with 201 inclisiran participants, 199 usual care participants, and a total of 400. Table 2 reports adverse events in the safety set, with 203, 197, and a total of 400. The supplement (Tables S1 to S12) is not in the cached snapshot, and no check depends on it.

## Audited Claims & Verbatim Quotes

Five partition claims were audited from Table 1. Each claim states that a set of mutually exclusive count rows sums to the printed arm sizes and total, and that the printed percentages reproduce from those counts.

- Sex: Female 63 (31.3), 53 (26.6), total 116 (29.0); Male 138 (68.7), 146 (73.4), total 284 (71.0). Anchor phrase: "Sex, No. (%)".
- Race: seven categories whose printed totals are 333, 49, 9, 1, 1, 6, and 1. Anchor phrase: "Race, No. (%)".
- Index ACS event, MI and unstable angina: MI 188 (93.5), 184 (92.5), total 372 (93.0); unstable angina 13 (6.5), 15 (7.5), total 28 (7.0). Anchor phrase: "Index event—MI 188".
- Index ACS event, STEMI and NSTEMI: STEMI 78 (38.8), 80 (40.2), total 158 (39.5); NSTEMI 110 (54.7), 104 (52.3), total 214 (53.5). Anchor phrase: "STEMI 78 (38.8)".
- LLT at the index event: any LLT 125 (62.2), 133 (66.8), total 258 (64.5); no LLT 76 (37.8), 66 (33.2), total 142 (35.5). Anchor phrase: "LLT at time of index ACS event".

The methods anchor for every check is the table footnote "Data were analyzed in the full analysis set."

## Deterministic Forensic Verification

Rows run: 5 contingency checks, all treated as substantive. Rows sealed: 5, each with claimed verdict REPRODUCED_CLEAN. Each check verifies row sums and column sums against the printed totals, and verifies each printed percentage (one decimal) against its count and denominator using the kernel's rounding rule. The printed values are the counts, the percentages, the arm sizes, and the totals. The sums, the rounding intervals, and the derived values in Section 4 were computed from those printed values. No value was read off a figure image.

Forty-two printed percentages were checked across the five checks. All 42 reproduce. Six of them sit exactly on a rounding tie: the race total cells 333 (83.25 exact, printed 83.3), 49 (12.25, printed 12.3), 9 (2.25, printed 2.3), and three cells of count 1 (0.25, printed 0.3). These six reproduce only under round-half-up, since round-half-even would print 83.2, 12.2, 2.2, and 0.2. The kernel accepts either rule.

Sibling runs: every mutually exclusive count group in Table 1 was run, which is the five groups above. No sibling partition failed. Four groups were not run as partitions. Current and former smoker give 138 of 201 inclisiran participants, and no never-smoker row is printed. The revascularization sub-rows (PCI with stent 153, PCI without stent 11, CABG 19) sum to 183 against a printed 177, and these categories are not exclusive. The LLT sub-rows (statin 120, ezetimibe 14, other 4) sum to 138 against a printed 125, and the table footnote says participants could be counted in multiple groups. Age under 65 is a single row, and 128 plus 126 equals the printed 254.

Rows within 0.15 of a printed rounding boundary, in units of the printed decimal: Sex female inclisiran 31.3 (exact 31.343, 0.07 units), Sex male inclisiran 68.7 (exact 68.657, 0.07 units), Race Black inclisiran 12.4 (exact 12.438, 0.12 units), Race Black usual 12.1 (exact 12.060, 0.10 units), NSTEMI usual 52.3 (exact 52.261, 0.11 units), and MI usual 92.5 (exact 92.462, 0.12 units). All six reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The five checks show how a change to one count would move the printed percentages. For the inclisiran arm of 201, one participant equals 0.50 percentage points. For the usual care arm of 199, one participant equals 0.50 points. For the total of 400, one participant equals 0.25 points. Every printed percentage matches its own count to the stated decimal, so a one-participant change would be detectable at the printed precision. No count change is required to reproduce any checked value.

The primary odds ratios cannot be recomputed from the printed counts. The Statistical Analysis section states that the Day 90 and Day 330 logistic models include baseline LDL-C as an explanatory variable. The printed Day 90 percentages of 74.6% and 26.6%, with arm sizes 201 and 199, imply an unadjusted odds ratio of 8.10 (8.06 to 8.15 across the half-unit rounding of both percentages). This value is derived, not printed, and it differs from the printed odds ratio of 10.84 because the printed value is adjusted. The adjustment is stated in the paper, so the difference is not counted. The geometric midpoints of the printed 95% and 97.5% confidence intervals for the four printed odds ratios (10.84, 26.58, 5.42, and 8.24) fall within the rounding bounds of the printed endpoints. These midpoint checks were computed and are not counted as checks.

## Falsification Checks & Alternative Explanations

Each discrepancy below was reviewed and is recorded here without being counted as a finding.

1. Table 1 BMI row. The footnote gives usual care n=198 and total 399, while the header gives 199 and 400. The footnote attributes the difference to one missing BMI value, which is a footnote-explained denominator.
2. Other Table 1 footnote denominators. Several rows marked with footnote symbols print row-specific denominators between 389 and 397. These rows are not partitions and are footnote-explained.
3. Table 2 diabetes subgroups. The inclisiran subgroups sum to 56 plus 143, or 199, against a safety n of 203. The usual care subgroups sum to 61 plus 134, or 195, against 197. The footnote defines the two subgroups but does not mention the 4 inclisiran and 2 usual care participants who fall in neither. A benign explanation such as missing baseline HbA1c or fasting glucose is plausible, but the paper does not state it. The mismatch disappears only under that undisclosed exclusion, so it is not counted.
4. Table 2 new-onset or worsening diabetes. The inclisiran arm reports 16 events, while the subgroup counts sum to 9 plus 6, or 15. The usual care arm reconciles, since 8 equals 2 plus 6. One inclisiran event is not placed in either subgroup, and the paper does not disclose why. Not counted.
5. Primary odds ratios. As described in Section 4, the printed value is adjusted for baseline LDL-C, and the unadjusted value derived from printed percentages is 8.10. The adjustment accounts for the difference, so no count is inferred.
6. Registration. NCT04873934 and NCT04929249 were submitted before their recorded start dates, so the retrospective-registration flag does not apply. Their last updates were posted 435 and 609 days after completion. This is recorded as context and does not enter any check.

## Limitations & Scope of Verdict

The verdict covers five partitions of Table 1 and the 42 printed percentages that depend on them. It does not assess the adjusted odds ratios, the confidence intervals, the p-values, the mixed-model least-squares means, the Cox hazard ratios, or the Table 2 totals beyond the spot checks. The supplement (Tables S1 to S12) is not in the cached snapshot. Table 2 spot checks reproduce under round-half-up, and they were not run as checks in this bundle. No value was read off a figure image. Derived values in this report were computed from printed values, and the arm sizes 201 and 199 are printed in the Table 1 header.

REPRODUCED_CLEAN here means that the five count checks passed and the methods anchor was located. It is not a judgment on the trial's conclusions, and it does not cover analyses that cannot be recomputed from the printed counts.
