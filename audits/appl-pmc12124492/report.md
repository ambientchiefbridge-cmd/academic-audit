# Audit Report: Costs of non-metastatic prostate cancer treatment among privately insured men in the United States

- Work ID: `appl-pmc12124492`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0324902`
- PMCID: `PMC12124492`
- Journal: PLoS One (published 2025-05-30)

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study of privately insured men with non-metastatic prostate cancer, drawn from Merative MarketScan commercial claims for diagnoses in 2007 to 2019. The authors report cumulative total and out-of-pocket costs at Years 1, 3 and 5 for three initial strategies (radiation, surgery, conservative management), an inverse-probability-weighted log-cost regression, and predicted costs for a typical patient. The canonical source is the PMC JATS XML (source id `pmc_pmc12124492`, retrieved from the NCBI efetch endpoint; SHA-256 recorded in `source_snapshot.json`).

Three kinds of values appear below. Printed values are transcribed from the paper's Table 1, Table 2 and Results text. Derived values are my arithmetic on printed values, computed in Python with the stated precision. No value was read off a figure image: Figures 2 and 3 were not used, and the supplementary S1 File was not in the cached source.

## Audited Claims & Verbatim Quotes

The audited text makes four quantitative claims that can be recomputed from printed numbers.

1. Cohort size and exclusions. The Results state: "Our full cohort included 74,324 patients in Year 1, 30,670 in Year 3 and 12,603 in Year 5." They also state: "an additional 33 patients for Year 1 cohort (OOP/total cost cohort n = 74,291/74,324)."
2. Table 1 cohort composition. The caption reads: "Characteristics of the full cohort of privately insured men diagnosed with prostate cancer from 2007-2019 stratified by treatment group."
3. Test procedure. The Methods state: "To compare across treatment groups, we performed χ 2 tests for categorical variables and ANOVA tests for continuous variables."
4. Regression and predictions. The Results report: "Year 1: β = 1.41, 95% Confidence Interval [CI]: 1.40-1.43, p < 0.0001", and: "the cumulative total cost at Year 1 for conservative management was $15,896, for surgery was $38,348, and for radiation was $65,397."

## Deterministic Forensic Verification

Five checks were sealed and passed. All five are denominator or count reconciliations from Table 1 and Table 2, and two are chi-square p-value recomputations.

- chk-1 (contingency, Table 1 relation to employee). Column totals are 18,801, 32,377 and 23,146 (derived sum 74,324). Row totals are 58,170, 16,134 and 20. All nine printed percentages reproduce at two decimals. The Pearson chi-square on the 3 by 3 table is 18.703 on 4 df, giving p = 0.000899 (derived). The printed p = 0.0009 reproduces at four decimals.
- chk-2 (contingency, Table 1 region). Column totals and row totals reproduce, and all fifteen printed percentages reproduce at two decimals. The chi-square is 542.02 on 8 df (derived p = 6.7e-112), consistent with the printed "<0.0001".
- chk-3 (denominator conservation, Table 2 Year 1 OOP cohort). 74,324 less the 33 disclosed exclusions is 74,291, which equals the sum of the three OOP group counts (18,794 + 32,366 + 23,131 = 74,291).
- chk-4 (denominator conservation, Year 3 OOP cohort). 30,670 less the 2 disclosed exclusions is 30,668, equal to 7,253 + 14,248 + 9,167.
- chk-5 (denominator conservation, Year 5). 12,603 equals 2,843 + 6,241 + 3,519, with no exclusion printed.

Not sealed, derived only. For each of the twelve ratios in the Results (total and OOP costs, Years 1, 3 and 5, radiation and surgery, each against conservative management), I divided the printed predicted costs and compared the natural log of the ratio with the printed beta under its two-decimal rounding interval. All twelve comparisons overlap their printed beta intervals. One example: Year 1 total, radiation over conservative management, is 65,397 / 15,896 = 4.1141 (derived), with a dollar-rounding interval of [4.1139, 4.1142]; exp(1.41) = 4.0960, and the beta rounding interval [1.405, 1.415) maps to [4.0755, 4.1165]. This comparison assumes a log-linear model with no smearing and identical covariate profiles, which the paper implies but does not state; it is therefore reported and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the sealed checks connect. The printed cohort totals feed the three treatment groups, the Table 2 OOP counts follow from the disclosed exclusions, and the predicted-cost ratios are compared with the regression coefficients. Each sealed check asks what the printed counts or statistics would have to be for the printed value to hold. In all five checks the printed value holds, so the audit proposes no alternative value for any sealed quantity.

Sensitivity to rounding is stated, not asserted. Printed dollar figures carry a half-dollar rounding interval, and printed percentages carry a half-unit interval at their printed decimal. For example, 14,729 / 18,801 = 78.3416 percent (derived), inside the printed-precision interval [78.335, 78.345) for the printed 78.34. The printed chi-square p values carry four decimals or a "<0.0001" bound. In the predicted-cost comparison, dollar rounding moves the Year 1 total radiation ratio by less than 0.01 percent, while the beta rounding interval spans about plus or minus 0.5 percent around exp(1.41).

## Falsification Checks & Alternative Explanations

Each sealed check carries the methods quote required for a REPRODUCED_CLEAN verdict. The quotes are the Methods sentence on chi-square tests (chk-1, chk-2) and the Results sentences on cohort size and disclosed exclusions (chk-3 to chk-5).

Alternative explanations that were considered and not counted as findings:

- Plan type denominators (Table 1). The plan-type counts sum to 18,453 (radiation), 31,877 (surgery) and 22,802 (conservative), or 73,132 in total, against column totals of 18,801, 32,377, 23,146 and 74,324. The 348, 500 and 344 patients (1,192 in total) without a plan type are not shown as a row or footnote. The printed plan-type percentages reproduce only when the non-missing plan-type sum is the denominator (for example 975 / 18,453 = 5.28 percent). The mismatch disappears under that denominator, which the paper does not disclose, so it is recorded here as a discrepancy and not counted.
- Table 1 footnote wording. The footnote defines conservative management as receipt of "any other therapy other than surgery or radiation," while the Methods define it as no surgery or radiation codes within 12 months. The numeric tables do not depend on which wording applies, so this is noted and not counted.
- Table 2 moments and nonparametric tests. Means and SDs in Table 2, and the Kruskal-Wallis p values, depend on individual-level claims that are not printed. They are not recomputed.
- Regression specification. The IPTW weights, the multinomial propensity model and the covariate coefficients in S1 File Table 1A and 1B were not available in the cached source. No regression output beyond the printed betas and CIs was tested.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the five sealed checks: two chi-square recomputations from Table 1 counts and three denominator reconciliations from the Table 2 cohort counts and the Results exclusion sentences. Those checks reproduce the printed numbers at printed precision.

The verdict does not cover the IPTW regression, the propensity model, the covariate balance, the Kruskal-Wallis tests, the cost means and SDs, or the causal reading of the cost differences. Claims data are licensed from Merative and available only on request with permission, so no reexecution was possible, and the supplementary file was not in the cached source. The plan-type denominator discrepancy is recorded above as a discrepancy and not as a finding. The audit does not evaluate whether the typical-patient mode profile is a useful summary for individual patients. Its scope is the arithmetic of the printed tables and text.
