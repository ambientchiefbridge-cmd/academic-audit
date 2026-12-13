# Audit Report: Lipoprotein(a) and incident venous thromboembolism by menopausal and hormonal status in UK Biobank

- Work ID: `nutr-pmc13266305`
- Track: `ml-compbio`
- DOI: `10.1093/eurheartj/ehag252`
- PMCID: `PMC13266305`
- Journal: European Heart Journal

## Target Work & Canonical Source Anchors

This is a cohort study of UK Biobank participants with baseline lipoprotein(a) [Lp(a)] measurements. It estimates the association between Lp(a) at or above 125 nmol/L and incident venous thromboembolism (VTE) separately in premenopausal women (n = 55 302), postmenopausal women (n = 129 045) and men (n = 189 013), using Cox proportional hazards models. Subgroups by oral contraceptive use, menopausal hormone therapy use and circulating oestradiol are reported in Tables 3 and 4. The canonical source is the PMC JATS XML record listed below.

- `pmc_pmc13266305` (`jats_xml`): PMC13266305 full text, cached locally from the source record under `.desk/cache/nutr-pmc13266305/`.

Each value in this report is labelled as printed (it appears in the article text or a table), derived (computed here from printed counts or printed hazard ratios), or read off a figure image. No value was read off a figure image; the three figures were not used. Supplementary tables S1 to S12 are cited in the text but were not in the cached source, so no value from them is used in any check.

## Audited Claims & Verbatim Quotes

1. Subgroup sizes. Printed: "Among 55 302 premenopausal women, 129 045 postmenopausal women, and 189 013 men" and "4930 [8.9%] OCP users". Table 3 prints OCP users 4930 and non-OCP users 50 372, MHT users 9289 and non-MHT users 119 756, and men under 50 years 46 610 and men aged 50 years or over 142 403.
2. Oestradiol subgroups. Printed: "we also examined a subgroup of 50 815 premenopausal women and 118 767 postmenopausal women with baseline oestradiol measurements". Table 4 prints the premenopausal strata 30 688, 13 140 and 6 987, and the postmenopausal strata 111 383 and 7 384.
3. Event proportion. Printed: "Over a median (interquartile range) follow-up of 13.6 (12.9–14.4) years, 8186 VTE events occurred (cumulative incidence 2.2%)".
4. Adjusted hazard ratios and P values. Printed, for example: "adjusted hazard ratio (aHR) 1.32; 95% confidence interval (CI) 1.04–1.66; P = .02" (premenopausal women), "(aHR 1.03; 95% CI 0.94–1.13; P = .47" (postmenopausal women), "(aHR 1.00; 95% CI 0.92–1.08; P = .94)" (men), "(aHR 1.48; 95% CI 1.03–2.12; P = .03" (postmenopausal MHT users), "oestradiol ≥800 pmol/L (aHR 3.16; 95% CI 1.57–6.39; P = .001)" and "(aHR 1.60; 95% CI 1.13–2.28; P = .009)" (postmenopausal women with oestradiol at or above 175 pmol/L).

The methods statements used for the checks are "Categorical variables are reported as n (%) and were compared using the Pearson chi-squared test" and "Multivariable-adjusted Cox models were used to assess the association between Lp(a) levels ≥125 nmol/L and incident VTE in premenopausal women, postmenopausal women, and men".

## Deterministic Forensic Verification

Ten checks were run. Four are contingency checks and six are log-scale hazard ratio checks with a P value consistency test. All ten reproduce at the printed precision.

- chk-1 (`contingency`, Table 3): rows [4930, 50372], [9289, 119756] and [46610, 142403] with reported totals 55302, 129045 and 189013. All three sums match. The printed share 4930 of 55302 recomputes to 8.9147 percent and rounds to 8.9. Verdict: REPRODUCED_CLEAN. The row totals are printed in the Results text and the cell counts are printed in Table 3.
- chk-2 (`contingency`, Table 4): premenopausal oestradiol strata 30688, 13140 and 6987 sum to 50815, which matches the subgroup size in the Methods. Verdict: REPRODUCED_CLEAN.
- chk-3 (`contingency`, Table 4): postmenopausal oestradiol strata 111383 and 7384 sum to 118767, which matches the Methods. Verdict: REPRODUCED_CLEAN.
- chk-4 (`contingency`, Results): 8186 events over the derived denominator 373360 (the sum of the three printed group sizes) recomputes to 2.1925 percent, which rounds to 2.2 and matches the printed figure. This is a simple proportion. Verdict: REPRODUCED_CLEAN.
- chk-5 (Table 2, premenopausal women, adjusted HR 1.32, CI 1.04 to 1.66, P = .02): the geometric midpoint of the printed limits is 1.3139 (difference -0.0061 from the printed HR). Allowing half-unit rounding, the midpoint lies in [1.3088, 1.3191] and the HR in [1.315, 1.325]; the ranges overlap. The Wald P implied by the interval is 0.0199, which rounds to the printed .02. Verdict: REPRODUCED_CLEAN.
- chk-6 (Table 2, postmenopausal women, adjusted HR 1.03, CI 0.94 to 1.13, P = .47): midpoint 1.0306, difference +0.0006. Ranges overlap. Implied P 0.5291 against printed .47. Verdict: REPRODUCED_CLEAN (the decision, non-significance, agrees).
- chk-7 (Table 2, men, adjusted HR 1.00, CI 0.92 to 1.08, P = .94): midpoint 0.9968, difference -0.0032. Ranges overlap. Implied P 1.0000 against printed .94. Verdict: REPRODUCED_CLEAN (non-significance agrees).
- chk-8 (Table 3, postmenopausal MHT users, adjusted HR 1.48, CI 1.03 to 2.12, P = .03): midpoint 1.4777, difference -0.0023. Ranges overlap. Implied P 0.0333, which rounds to .03. Verdict: REPRODUCED_CLEAN.
- chk-9 (Table 4, premenopausal oestradiol at or above 800 pmol/L, adjusted HR 3.16, CI 1.57 to 6.39, P = .001): midpoint 3.1674, difference +0.0074. Ranges overlap. Implied P 0.0013, which rounds to .001. Verdict: REPRODUCED_CLEAN.
- chk-10 (Table 4, postmenopausal oestradiol at or above 175 pmol/L, adjusted HR 1.60, CI 1.13 to 2.28, P = .009): midpoint 1.6051, difference +0.0051. Ranges overlap. Implied P 0.0087, which rounds to .009. Verdict: REPRODUCED_CLEAN.

The ratio checks test only whether the printed hazard ratio, its limits and its P value are arithmetically consistent under a symmetric Wald interval on the log scale. They do not test the Cox model, the covariate set or the proportional hazards assumption.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path from printed counts and hazard ratios to the ten checks. No printed value needed to change for the checks to pass.

For the premenopausal adjusted hazard ratio, the printed limits give a standard error on the log scale of 0.11929, and a point estimate of 1.32 corresponds to z = 2.327. At this standard error, a point estimate below 1.2634 would have given P of .05 or more. The printed 1.32 therefore sits 0.0566 above that threshold, and equivalently, the lower confidence limit of 1.04 lies above 1.

Counts in the text that are not printed as counts were not used. The text states that 14.0 percent, 19.0 percent and 15.0 percent of premenopausal women, postmenopausal women and men had Lp(a) at or above 125 nmol/L. The premenopausal share implies a count between about 7715 and 7770 for the 55 302 women, but the group count itself is not printed, so the percentage was not checked. The Table 1 categorical percentages and their Pearson P values were also not checked, because the denominators for each Lp(a) group are not printed.

## Falsification Checks & Alternative Explanations

The subgroup reconciliations and the oestradiol stratum totals agree with the Methods and Results. The Methods disclose that the oestradiol subgroup is a subset of the cohort, so the difference between the premenopausal stratum total (50815) and the cohort size (55302), a derived gap of 4487, is a disclosed subset rather than an undisclosed exclusion. The same applies to the postmenopausal gap of 10278 derived from the printed sizes.

Several printed P values differ from the Wald P implied by their printed intervals. The paper does not state a different variance estimator or test for these P values, so the cause cannot be identified from the printed material. Across the 27 printed hazard ratio rows in Tables 2 to 4 that carry a P value, 13 differ from the implied Wald P by more than 0.005 when rounded to the printed decimals. The largest difference is 0.070. In no case does the printed P fall on a different side of 0.05 from the implied Wald P. Under the rules for this audit, a P mismatch that does not change the significance decision is not a finding, so none of these was counted. The rows concerned are these: T2 postmenopausal adjusted (printed 0.47, implied 0.5291); T2 men unadjusted (printed 0.88, implied 0.8059); T2 men adjusted (printed 0.94, implied 1.0); T3 OCP users adjusted (printed 0.36, implied 0.3531); T3 non-MHT unadjusted (printed 0.48, implied 0.5481); T3 non-MHT adjusted (printed 0.81, implied 0.8354); T3 men <50 adjusted (printed 0.57, implied 0.5536); T3 men >=50 unadjusted (printed 0.8, implied 0.8181); T3 men >=50 adjusted (printed 0.9, implied 0.8272); T4 premenopausal <400 unadjusted (printed 0.47, implied 0.4854); T4 premenopausal <400 adjusted (printed 0.87, implied 0.8509); T4 postmenopausal <175 unadjusted (printed 0.36, implied 0.3168); T4 postmenopausal <175 adjusted (printed 0.7, implied 0.6763). A likely reason is a different variance estimator or a score test, which the paper does not describe, so this possibility is listed without a conclusion.

Rounding explains the small discrepancies in the midpoint checks. The largest gap between a printed hazard ratio and the geometric midpoint of its printed limits among the six checked rows is 0.0074, within the rounding envelope in every case.

## Limitations & Scope of Verdict

The verdict covers ten arithmetic checks on printed counts, printed hazard ratios and printed P values. It does not cover a reanalysis of UK Biobank data, which is access-restricted and was not available to this audit. The supplementary tables, including the supplementary P values and the sensitivity analyses in Tables S1 to S12, were not in the cached source and were not used. The imputation counts reported in the Methods (for example 1297 imputed ethnic background values and 125 532 imputed oestradiol values) were not checked.

The verdict does not assess the Cox model, the choice of covariates, the incidence and ascertainment of VTE from linked records without central adjudication, the exploratory interaction tests, or the interpretation of hormonal context as an effect modifier. These are described by the authors as limitations, and this audit does not change that description. The result is a statement about printed arithmetic only, and not a statement about the validity or causal reading of the associations.
