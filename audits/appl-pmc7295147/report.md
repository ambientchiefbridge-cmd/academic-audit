# Audit Report: Association Between US Administration Endorsement of Hydroxychloroquine for COVID-19 and Outpatient Prescribing.

- Work ID: `appl-pmc7295147`
- Track: `applied-econ`
- DOI: `10.1007/s11606-020-05938-4`
- PMCID: `PMC7295147`
- Journal: Journal of General Internal Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7295147` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7295147&retmode=xml` (SHA-256: `b6c9bf3e69c6da337f28ab21c22db7e696e98b00aabacf2be5dbedf8ed22a6ce`)

The target is a 2020 research letter in the Journal of General Internal Medicine. It analyses weekly outpatient hydroxychloroquine prescriptions recorded in the electronic health records of two health systems, the University of Pennsylvania Health System and the Yale New Haven Health System. The exposure is a public endorsement of hydroxychloroquine for COVID-19 at a US presidential press briefing on March 19, 2020. The window is 9 weeks before and 4 weeks after that date, and the same calendar window in 2019 serves as a seasonal comparison. The estimator is a difference-in-differences model "estimated using a Poisson generalized linear model".

The cached JATS record contains one table (Table 1, the difference-in-differences summary) and one figure (Figure 1, prescribing trends). No supplement files were found in the cache. The precheck identified no retracted references and no registration numbers. No figure values were used in this audit. The three checks below rely only on the printed table and text.

## Audited Claims & Verbatim Quotes

Table 1 prints the mean weekly prescriptions and 95% CIs for each period and year. For 2019 it prints a pre-period mean of 251.7 and a post-period mean of 253.7, with a percent change of 0.80% (CI −6.4% to 8.6%) and p = 0.827. For 2020 it prints a pre-period mean of 292.9 and a post-period mean of 666.2, with a percent change of 127.5% (CI 115.6% to 140.1%) and p < 0.001. The difference-in-differences row prints 125.6% (CI 105.9% to 147.3%) with p < 0.001.

The Results text prints the same 2019 result as "percent difference = 0.8% [95% CI, - 6.4 to 8.7%], p = 0.827", which gives an upper bound of 8.7%, where Table 1 prints 8.6%. The Results text also prints "DID 95% CI, 105.9 to 147.3%, p < 0.001". The Results text states that "a total of 3280 and 5301 new prescriptions" were identified in 2019 and 2020 "between January 1 and April 15".

## Deterministic Forensic Verification

Three checks were run with the `table_ratio_and_subgroup` verifier in `log_ratio_ci_midpoint` mode, which tests log-scale midpoint symmetry and CI and p-value agreement. Each printed percent change was converted to a ratio by adding 1, and each ratio was given a rounding half-step of 0.0005, half of the 0.001 step at three decimals.

Check chk-1 covers the difference-in-differences row. The printed ratio is 2.256 with CI 2.059 to 2.473. The geometric midpoint is 2.2566 (derived), which differs from the printed ratio by 0.0006. The asymmetry index is 0.005 (derived). The verifier returns REPRODUCED_CLEAN.

Check chk-2 covers the 2020 percent change. The printed ratio is 2.275 with CI 2.156 to 2.401. The geometric midpoint is 2.2752 (derived), with an asymmetry index of 0.0033 (derived). The verifier returns REPRODUCED_CLEAN.

Check chk-3 covers the 2019 percent change. The printed ratio is 1.008 with CI 0.936 to 1.086, and the printed p is 0.827. The geometric midpoint is 1.0082 (derived), with an asymmetry index of 0.0056 (derived). The CI includes 1, which is consistent with the printed non-significance. The verifier returns REPRODUCED_CLEAN.

Three further arithmetic checks were run by hand and not counted as verifier checks. The ratio of the printed 2019 means gives 0.79% (derived; bounds 0.75% to 0.83% from the rounding of each mean), which overlaps the printed 0.80%. The ratio of the printed 2020 means gives 127.45% (derived; bounds 127.37% to 127.51%), which overlaps the printed 127.5%. The difference-in-differences from the four printed means gives 125.66% (derived; bounds 125.51% to 125.80%), which overlaps the printed 125.6%.

A log-scale approximation was also derived from the four printed means and CIs, using a Wald standard error for each cell and treating the cells as independent. This approximation gives a difference-in-differences CI of 105.90% to 147.31% (derived), with lower and upper ends within the rounding bounds of the printed 105.9% and 147.3%. The approximation gives a p value below 10^-67 for the difference-in-differences, consistent with the printed p < 0.001. For the 2020 percent change the same approximation gives a CI of 115.52% to 140.04% (derived), which differs from the printed 115.6% and 140.1% by 0.06 to 0.08 percentage points. The approximation is not the Poisson model in the Methods, so this agreement and this difference are recorded and are not counted.

The totals in the Results text reconcile with the analysis-window means. Nine weeks at 251.7 plus four weeks at 253.7 gives 3280.1 for 2019 (derived; bounds 3279.5 to 3280.8), against the printed 3280. Nine weeks at 292.9 plus four weeks at 666.2 gives 5300.9 for 2020 (derived; bounds 5300.3 to 5301.5), against the printed 5301. These sums cover 13 weeks, while the Results text attributes the totals to January 1 through April 15, a span of about 15 weeks. This scope question is recorded and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the mapping that the verifier tests. Each printed percent change is converted to a ratio, and the geometric midpoint of the printed CI is compared with that ratio. For the difference-in-differences row, the geometric midpoint is 2.2566 (derived) against a printed ratio of 2.256. For the 2020 row it is 2.2752 (derived) against 2.275, and for the 2019 row it is 1.0082 (derived) against 1.008. In each case the printed ratio lies within the rounding of the printed CI, so the symmetry test is not violated.

Sensitivity to rounding is small. Each printed ratio carries a half-step of 0.0005, and the geometric midpoints move by at most about 0.0005 across that range (derived). The 2019 p value is more sensitive. Under the four-cell log-scale approximation, the derived p value is 0.834 (derived; bounds 0.8335 to 0.8348) against the printed 0.827. Replacing the printed 8.6% CI bound with the 8.7% bound from the Results text would move the derived midpoint only slightly, and the printed significance decision is unchanged either way.

What value would reproduce the printed 2019 p value? Under the approximation, a standard error about 4% smaller than the one derived would bring the p value to 0.827, because a smaller standard error raises the test statistic and lowers the p value. The approximation does not establish which standard error the Poisson model produced, so this is a sensitivity statement and not an inferred model value.

## Falsification Checks & Alternative Explanations

Each of the three checks requires the methods quote field. The quoted sentence states that a difference-in-differences approach was "estimated using a Poisson generalized linear model", so the ratio and CI symmetry test is the appropriate verifier for a model-based ratio. No quoted methods sentence describes an asymmetric or non-log CI method, so no exemption from the symmetry test was claimed.

Alternative explanations were considered. The first is that the printed CIs come from a Poisson model with a different variance structure from the four-cell approximation. This would explain the 0.06 to 0.08 point differences in the 2020 CI and the 0.007 difference in the 2019 p value, and it is the most likely explanation. The second is that the 8.6% and 8.7% bounds differ because one is a typographical error; the verifier passes both, and the difference does not affect any printed decision. The third is that the totals describe a different window from the one implied by the means. The reconciliation shows that the printed totals match the 13-week analysis windows, while the text describes a span of about 15 weeks. This is a wording question that the cached text cannot resolve.

No check shows a decision flip. The difference-in-differences and 2020 CIs exclude 1, consistent with the printed p < 0.001 statements. The 2019 CI includes 1, consistent with the printed p = 0.827.

## Limitations & Scope of Verdict

This audit covers the printed table, the printed Results text, and the printed Methods sentence in the cached JATS record. It does not cover the patient-level electronic health record data, the Poisson model output, the model's covariance matrix, or the weekly series behind Figure 1. The Figure 1 trend lines were not read and no figure value enters any check. Because the Poisson model's standard errors are not printed, the log-scale approximations above are proxies and their differences from the printed values are recorded, not counted.

The verdict is REPRODUCED_CLEAN on three table rows. It states that the printed ratios, CIs and significance statements for those rows are arithmetically consistent under the log-scale symmetry and decision rules. It does not state that the model is correctly specified, that the exposure or outcome was measured correctly, or that the association is causal. The study has no control group beyond the same calendar window in 2019, and the authors note that other events during the period may have contributed to the trend. Those limitations are outside a deterministic recomputation and are not assessed here.
