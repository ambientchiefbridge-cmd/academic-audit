# Audit Report: Astegolimab pooled analysis of ALIENTO and ARNASA in COPD with frequent exacerbations

- Work ID: `clin-pmc13519342`
- Track: `clinical-trials`
- PMCID: `PMC13519342`
- Journal: American journal of respiratory and critical care medicine (published 2026-05-18 per the bundle metadata)
- Trial registrations: NCT05037929 (ALIENTO) and NCT05595642 (ARNASA)

## Target Work & Canonical Source Anchors

The target article is a prespecified pooled analysis of two randomized trials of astegolimab, an anti-ST2 monoclonal antibody, in chronic obstructive pulmonary disease (COPD) with frequent exacerbations. The pooled modified intent-to-treat population comprises 2682 randomized participants (1302 from ALIENTO and 1380 from ARNASA), of whom 2676 received at least one dose. The primary endpoint is the annualized rate of moderate or severe exacerbations over 52 weeks, with the every-2-weeks arm compared with placebo.

The canonical source is the PMC JATS XML cached for this audit, with the two trial registration numbers listed in its metadata. The trial registry records were cached as separate files and were not used for any value in this report. Supplementary tables S1 to S4 were not available in the cache, so the hierarchical testing order and the every-4-weeks safety data were not analyzed.

## Audited Claims & Verbatim Quotes

Four inferential claims were recomputed from the values printed in the article:

1. Primary endpoint, every-2-weeks arm: "rate ratio [RR], 0.85 [95% CI, 0.76-0.96]; P = .0077".
2. Severe exacerbations, every-2-weeks arm: "RR, 0.68 [95% CI, 0.52-0.87]; P = .0028".
3. Responder analysis, SGRQ-C improvement of 4 points or more: "odds ratio, 1.35 [95% CI, 1.11-1.64]; P = .0029".
4. SGRQ-C mean change at week 52, difference from placebo: "-1.31 (-2.95 to 0.34) P = .1195" (Table 2).

Safety rates per 100 patient-years in Table 3 were also recomputed from the printed event counts and total patient-years. Table 1 counts and percentages were recomputed in full.

## Deterministic Forensic Verification

Four substantive checks were run. Each uses printed values only.

- chk-1 (`table_ratio_and_subgroup`, log-ratio midpoint): RR 0.85, CI 0.76 to 0.96, printed P 0.0077. The tool reports the check result in the bundle. Derived values: standard error 0.0596, Wald z of -2.727, two-sided P 0.0064. The printed P of 0.0077 lies inside the range implied by rounding the three printed values to two decimals (0.0029 to 0.0123), so the printed P is consistent at reported precision, though the centered Wald P (0.0064) is lower than the printed value.
- chk-2 (`table_ratio_and_subgroup`, log-ratio midpoint): RR 0.68, CI 0.52 to 0.87, printed P 0.0028. Derived Wald P 0.0033, within the rounding range 0.0020 to 0.0051.
- chk-3 (`table_ratio_and_subgroup`, log-ratio midpoint, OR): OR 1.35, CI 1.11 to 1.64, printed P 0.0029. The odds ratio also reproduces from the printed responder percentages: (0.566/0.434) divided by (0.492/0.508) gives 1.3466, which prints as 1.35. Derived Wald P 0.0026, within the rounding range 0.0019 to 0.0035.
- chk-4 (`regression_consistency`): difference -1.31, CI -2.95 to 0.34, printed P 0.1195. The CI midpoint is -1.305. Derived standard error 0.8393, z of -1.561, P 0.1186. Across the rounding bounds of the three printed values, P spans 0.1161 to 0.1211, which contains the printed 0.1195.

All 68 percentages printed in Table 1 reproduce at one decimal when computed from the printed counts over the printed denominators (derived). The category sums in Table 1 also match the printed arm sizes (892 and 888), and the rate ratios implied by the printed adjusted rates are 1.04/1.22 = 0.8525 for the every-2-weeks arm (printed 0.85) and 1.07/1.22 = 0.8770 for the every-4-weeks arm (printed 0.88). Safety rates in Table 3 reproduce at two decimals for 13 of the 14 printed rates; the remaining placebo any-AE rate (408.39) matches the derived value 408.41 only within the rounding range of the printed patient-years, as described in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds were computed for each printed value. The primary and severe rate ratios can only be bounded to a wide range because their printed rates carry two decimals: the severe rate ratio computed from the printed adjusted rates 0.15 and 0.22 spans 0.644 to 0.721 across the rounding interval, so the printed 0.68 is consistent but is not a sharp test. The placebo any-AE rate of 408.39 per 100 patient-years is reproduced exactly from 4147 events over 1015.45 patient-years; the printed patient-years are rounded to one decimal, so 408.37 to 408.43 is the range from the 1015.35 to 1015.45 bound.

No counterfactual value was needed for the verdict. No figure image was read or used. Figure 1 and Figure 2 were not used for any number.

## Falsification Checks & Alternative Explanations

The Wald-type recomputation from each printed CI assumes that the printed P-value and CI come from the same normal approximation on the log scale. The article does not name the test or the model that produced the P-values. For the primary endpoint the centered Wald P (0.0064) is below the printed 0.0077, and the severe-exacerbation Wald P (0.0033) is above the printed 0.0028. Both differences lie within rounding bounds, which is the benign reading. A model-based test that is not a Wald test would also produce this pattern, and the methods do not state which test was used.

The fixed-sequence testing hierarchy means that the secondary P-values (severe exacerbations, responder analysis, and SGRQ-C mean change) are nominal. The article says so explicitly ("statistical significance cannot be claimed for any secondary endpoints"). The verdict does not treat the nominal values as confirmatory.

Denominator ambiguity was tested for the pooled baseline eosinophil statistic. The printed value of 87.2 percent for baseline eosinophil count below 300 cells/microliter reproduces if the denominator is the full 1780 (1552 divided by 1780, which gives 87.19), but not if it is the 1776 participants with eosinophil data (87.39). The article does not state its denominator. Benign explanation: the four participants without eosinophil data may have been counted as not below 300.

## Limitations & Scope of Verdict

The verdict covers only the four printed inferential values above, the printed frequency and percentage arithmetic in Tables 1 and 3, and the adjusted-rate ratios. It does not cover the exacerbation model, the subgroup analyses beyond the printed values, or the safety-population definitions.

Several printed quantities could not be reconciled from the printed values and are reported here without counting them as findings. The discussion states "over the 3115 patient-years of observation" for MACEs, but the three-arm sum is not printed; the two printed arms in Table 3 total 2058.7 patient-years, a difference of 1056.3 patient-years. The every-4-weeks arm's patient-years are not printed in the cached text (Table S4 was not available), so the difference may reflect that arm, and that reading is unconfirmed. The safety-population denominator for the every-2-weeks arm is 902 in Table 3, while the Results report 892 participants dosed in that arm; the safety population is defined by treatment received, so a reassignment explanation is possible but not stated. The Results give a trial dropout rate of 13.8 percent and a discontinuation count of 415 (15.5 percent of 2676, which reproduces). The 13.8 percent figure has no printed denominator that reproduces it, so it is reported as not reproduced.

Three one-decimal rounding differences between printed percentages and recomputed values were not counted. The verdict is limited to the arithmetic stated above and makes no statement about clinical significance, safety conclusions, or the trial's conduct.
