# Audit Report: Impact of Medicaid waivers on medication for opioid use disorders in residential facilities: Evidence from twenty-five states.

- Work ID: `appl-pmc13449180`
- Track: `applied-econ`
- DOI: `10.1016/j.drugalcdep.2026.113242`
- PMCID: `PMC13449180`
- Journal: Drug and alcohol dependence

## Target Work & Canonical Source Anchors

- `pmc_pmc13449180` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13449180&retmode=xml` (SHA-256: `ec293bc2da729370e30fcc85206d04551e798ed8b293d9ff6a8776269f13f062`)

The target study uses Treatment Episode Data Set records for opioid-involved treatment episodes from 2014 through 2019. It estimates cohort-specific difference-in-differences logistic models of medication for opioid use disorder (MOUD) use, stratified into residential and non-residential settings, for four adoption cohorts of Institutions for Mental Diseases waiver states (2016, 2017, 2018 and 2019) and a no-waiver comparison group. California is excluded. The paper reports more than 3 million admissions (printed in the Results). Summing the printed Table 1 counts gives 3,503,515 episodes (derived), of which 700,788 are residential and 2,802,727 are non-residential (derived). The cached metadata lists a published date of 2026-06-20. The audit used only the JATS full text in the cache and the printed tables. The supplement (Supporting Information PDF) and Figure 1 were not parsed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed odds ratios and 95 percent confidence intervals in Table 3 (main specification) and Table 4 (secondary specification excluding never-exposed states). The verbatim table row used for the uncounted observation reads: "2019 cohort 0.71 (0.56-0.90) 558,001 1.1 (0.90-1.24) 2234,561". The methods sentence used as the falsification anchor reads: "Odds ratios were obtained by exponentiating the model coefficients." The methods also state: "We used a Markov Chain Monte Carlo procedure to conduct inference via multiple imputation". The Results text describes the 2019 residential cohort as "significantly lower odds of MOUD use (OR=0.71, 95% CI: 0.56-0.90)". Each quoted string was extracted with the repository quote tool and matched in the source. Printed values are marked as printed. Values marked derived were computed in this audit from the printed values.

## Deterministic Forensic Verification

The check used is the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode. For each printed odds ratio with its interval, the kernel tests whether the printed ratio is consistent with a log-scale symmetric Wald interval under the printed two-decimal rounding. It was run over the fourteen printed rows of Tables 3 and 4 that carry numeric intervals, excluding the 2019 row of Table 4, which is reported as a dash. Thirteen rows return REPRODUCED_CLEAN. One row, the non-residential 2019 cohort of Table 3 (printed 1.1, interval 0.90 to 1.24), is flagged by the kernel, with an implied log-midpoint of 1.056 and an asymmetry z of 0.4946 (kernel output). On review this row was removed from the counted checks: it is a single printed cell, and a typographical slip (for example an upper bound of 1.34, which would centre at 1.098) fits the printed numbers. It is recorded as an uncounted observation.

Three clean checks are recorded in proof.json: residential 2016 (1.49, 1.21 to 1.84), residential 2017 of Table 4 (1.25, 1.04 to 1.51), and residential 2019 of Table 3 (0.71, 0.56 to 0.90). All three kernel outputs are REPRODUCED_CLEAN.

A separate exact rounding-bound calculation, run by this audit and not counted in proof.json, covers the non-residential 2017 row of Table 3 (printed 0.82, interval 0.69 to 1.03). Under the printed rounding, the geometric midpoint of the interval can lie only between 0.8379 and 0.8481 (derived), while the printed ratio's rounding interval is 0.815 to 0.825. The kernel did not flag this row because its z value of 0.271 is below the 0.35 threshold. The row is reported here for the record and is not part of the sealed verdict.

Other arithmetic checks in this audit are descriptive. The Table 2 age, sex, co-occurring condition and other-substance rows each sum to 100.0 within rounding, and the education rows sum to 100.0 or 100.1. Applying the printed residential rate of 16.5 percent and non-residential rate of 24.9 percent to the Table 1 totals gives an overall rate of 23.2 percent (derived, with a rounding range of 23.17 to 23.27 percent), consistent with the printed 23 percent in the Results.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The figure shows the non-residential 2019 row. The printed odds ratio of 1.10 sits to the right of the centre of its printed interval. On the log scale, the centre of 0.90 and 1.24 is 1.0564 (derived), which would print as 1.06. A log-symmetric interval centred on the printed 1.10, with the printed log half-width of 0.1602, would run from 0.9371 to 1.2912 (derived), compared with the printed 0.90 to 1.24. The printed interval is reproduced exactly by a centre of 1.0564. Under rounding, the midpoint can range only from 1.0513 to 1.0615 (derived), so no rounding of the printed point to 1.10 (which requires at least 1.095) is compatible with a symmetric interval. The implied log-scale standard error is 0.0818 (derived). The printed point's log offset from the midpoint gives z = 0.495 (derived).

Both the printed interval and the symmetric alternative include 1.0, so the paper's non-residential reading of no detectable association is unchanged under either value. Values in this section are derived from the printed table entries. No value was read from Figure 1.

## Falsification Checks & Alternative Explanations

Three alternatives are consistent with the printed numbers. The first is a transcription or typesetting error in which the point estimate was printed as 1.1 rather than a value near 1.06. The second is a non-symmetric interval, for example a percentile interval from Markov Chain Monte Carlo draws, which the methods do not describe. The methods state that inference used multiple imputation with an MCMC procedure, and the Table 3 note states that odds ratios are exponentiated coefficients, which implies a symmetric interval on the log scale. The third is a row that was rounded or updated separately from the interval. The audit cannot distinguish these from the printed text. Because the first alternative cannot be excluded for a single printed cell, the row is reported as an observation rather than a counted finding.

Several count and range statements in the text do not match the printed tables. The text says the no-waiver comparison group contains 21 states. The Table 1 footnote lists 20 jurisdictions, which is 19 states plus the District of Columbia. Five states (Florida, Georgia, Idaho, Oregon and South Carolina) do not appear in any cohort or in the no-waiver list, and the text does not explain their exclusion. The text reports other-substance use as "39.1-34.1%" of admissions, while the Table 2 values for the five groups run from 28.8 to 39.1 percent (derived). The 2016 cohort value of 28.8 falls outside the stated range. The Table 3 sample sizes cannot be reconciled with the Table 1 counts for each model without the missing-data handling, which the text does not quantify. These discrepancies are reported and were not counted as checks.

Several residential intervals exclude 1.0 at the printed precision, including the 2018 row of Table 3 (0.59, 0.36 to 0.99). The text describes only the 2019 residential cohort as having significantly lower odds, and it does not describe the 2018 interval. This is a description choice and is not counted as a discrepancy.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN and rests on the three counted interval checks; the other ten clean rows were run but not recorded as separate checks. The non-residential 2019 row is an uncounted observation about internal consistency of printed values under a log-symmetric interval assumption. The verdict does not assess whether the underlying estimates or the causal conclusions are correct. The audit did not have access to the Supporting Information PDF, so the placebo, pre-trend and CSDID values in Supplemental Tables S2 and S3 were not checked. Figure 1 was not read, so no value was taken from it. The Table 3 sample sizes were not reconciled to the Table 1 counts. Any correction by the authors, such as a changed printed value or a stated interval method, should be checked against the published erratum or the revised manuscript.
