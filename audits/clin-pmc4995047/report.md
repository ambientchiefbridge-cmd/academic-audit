# Audit Report: Integrated Delivery of Antiretroviral Treatment and Pre-exposure Prophylaxis to HIV-1-Serodiscordant Couples: A Prospective Implementation Study in Kenya and Uganda.

- Work ID: `clin-pmc4995047`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002099`
- PMCID: `PMC4995047`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is Baeten et al., PLoS Medicine 2016 (PMCID PMC4995047). It reports a prospective implementation study of integrated antiretroviral treatment (ART) and time-limited pre-exposure prophylaxis (PrEP) among 1,013 heterosexual HIV-1-serodiscordant couples enrolled at four sites in Kenya and Uganda. The canonical sources are the PMC JATS XML full text (source id `pmc_pmc4995047`) and the ClinicalTrials.gov record for NCT02775929 (source id `ctgov_nct02775929`). Both are listed in `source_snapshot.json` with SHA-256 digests that were checked at seal time.

The printed study size is N = 1,013 couples. The printed follow-up is 858 person-years. The printed count of observed incident infections is two, reported among 1,001 couples after 12 infections were classified as prevalent at enrollment. The 1,001 figure is derived here as 1,013 minus 12.

The ClinicalTrials.gov record prints a study start month of 2012-11 and a first submission date of 2016-05-10. The paper does not disclose the registration date. The interval between these dates is recorded as a leads item and is not a verdict input.

No figure image was read for any value in this report. Figure 3 was not digitized.

## Audited Claims & Verbatim Quotes

Claim 1, person-time: "A total of 858 person-years of follow-up were accrued, with a median follow-up of 11.4 mo per couple for assessment of incident HIV-1 infection".

Claim 2, observed incidence (abstract): "HIV-1 infections were observed, at an incidence of 0.2 per 100 person-years (95% CI 0.0-0.9, p < 0.0001 versus predicted)."

Claim 3, counterfactual expectation (abstract): "Counterfactual simulations predicted 39.7 HIV-1 infections would be expected in the population at an incidence of 5.2 per 100 person-years (95% CI 3.7-6.9)."

Claim 4, reduction (Results): "Thus, the observed HIV-1 incidence represented a 96% reduction (95% confidence interval 81%-99%, p < 0.001)."

Claim 5, Table 2 risk-score components, age row: "Age of HIV-1-uninfected partner 20 y or less 4 38 (4%) 21-30 y 1 533 (53%) more than 30 y 0 442 (44%)".

Claim 6, Table 2 risk-score components, children row: "Number of children within the partnership 0 2 572 (56%) 1-2 1 334 (33%) 3 or more 0 107 (11%)".

Claim 7, Table 2 risk-score components, HIV-1 RNA row: "HIV-1-infected partner plasma HIV-1 RNA concentration (per mL) 50,000 copies or higher 3 417 (41%) 10,000-49,999 copies 1 301 (30%) Fewer than 10,000 copies 0 295 (29%)".

Each quote above was obtained with `desk.py quote` and anchored to the JATS XML at seal time.

## Deterministic Forensic Verification

Three `contingency` checks were run. Each uses one printed Table 2 risk-score component, the printed counts for its categories, the printed total of 1,013, and the printed integer percentages. The checks confirm that the category counts sum to the printed total and that each printed percentage reproduces at integer precision.

chk-1 (age categories): counts 38, 533 and 442 sum to 1,013. Computed percentages are 3.75, 52.62 and 43.63, which reproduce the printed 4%, 53% and 44%. Verdict REPRODUCED_CLEAN.

chk-2 (children categories): counts 572, 334 and 107 sum to 1,013. Computed percentages are 56.47, 32.97 and 10.56, which reproduce the printed 56%, 33% and 11%. Verdict REPRODUCED_CLEAN.

chk-3 (RNA categories): counts 417, 301 and 295 sum to 1,013. Computed percentages are 41.16, 29.71 and 29.12, which reproduce the printed 41%, 30% and 29%. Verdict REPRODUCED_CLEAN.

These three checks verify printed arithmetic only. They do not test any inferential statistic.

Discrepancies seen and not counted, with the reason each is not counted:

(a) Observed rate. Two infections over 858 person-years gives 0.233 per 100 person-years (derived). The printed 0.2 matches at one decimal. The exact Poisson 95% interval for two events over 858 person-years is 0.028 to 0.842 per 100 person-years (derived). The printed upper bound of 0.9 does not match at one decimal. No catalogue check type covers person-time interval arithmetic.

(b) Counterfactual rate. 39.7 expected infections over 858 person-years gives 4.63 per 100 person-years (derived), not the printed 5.2. The printed count and printed rate together imply 763 person-years (derived as 39.7 divided by 0.052). Allowing for rounding of 39.7 and 5.2, the implied denominator lies between 755 and 772 person-years (derived). The printed count interval (28 to 52) and rate interval (3.7 to 6.9) imply 754 to 757 person-years (derived). None of these values equals 858. The denominator for the counterfactual is not stated in the paper.

(c) Reduction. One minus 2 divided by 39.7 gives 95.0% (derived). One minus 0.2 divided by 5.2 gives 96.2% (derived). Rounding bounds on the printed rates give 95.1% to 97.1% (derived). The printed 96% is reproduced only from the rounded printed rates.

(d) P-values. The abstract prints p < 0.0001 for the comparison with predicted. The Results print p < 0.001 for the same comparison. Both are printed values and are not reconciled in the text.

(e) Risk-score table. The 0-children row of Table 2 prints a score of 2, while the footnote assigns 4 points to zero children. The footnote component maxima (4, 4, 1, 1, 2 and 3) sum to 15 (derived), while the footnote states a maximum of 12. No catalogue check type covers risk-score rules.

(f) Registration timing. The ClinicalTrials.gov record prints a first submission of 2016-05-10 against a start month of 2012-11. The precheck tool computed 1,286 days between these dates. The paper does not disclose retrospective registration.

(g) Registered outcomes. The registry lists primary outcomes on recruitment ratios and costs. The Author Summary and Discussion name uptake, adherence, continuation and safety as the primary goals. A registry_diff comparison requires a fixed published-outcome text, which this audit did not select. No registry_diff check was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The comparison sets two observed infections against 39.7 expected infections from a bootstrap counterfactual. The expected rate depends on the person-time used. At the printed 858 person-years, 39.7 expected infections give 4.63 per 100 person-years (derived). The printed 5.2 would require 44.6 expected infections over 858 person-years (derived as 5.2 times 8.58). Alternatively, the printed 39.7 at the printed 5.2 implies 763 person-years, with a rounding range of 755 to 772 (derived).

The observed rate of 0.233 per 100 person-years (derived) has an exact Poisson interval of 0.028 to 0.842 (derived), against the printed 0.0 to 0.9. The reduction figure varies with the inputs: 95.0% from counts, 96.2% from printed rounded rates, and 95.1% to 97.1% over the rounding bounds of the printed rates (all derived).

No value that would reproduce the printed 5.2 can be identified from the printed inputs alone, because the counterfactual person-time is not stated. The bootstrap code and output are not published.

## Falsification Checks & Alternative Explanations

The three contingency checks use the same printed totals. They would not detect a change in the counterfactual denominator, and they do not test the Poisson or bootstrap results.

Alternative explanations for the uncounted discrepancies are listed without preference. First, the counterfactual may have used person-time from the bootstrap sample rather than the 858 person-years stated for the cohort; the paper does not say. Second, the 96% figure may have been computed from unrounded rates and then printed from rounded values. Third, the p-value difference between the abstract and Results may reflect different tests or rounding. Fourth, the Table 2 zero-children score and the footnote may differ because of a transcription or version change. None of these explanations was tested because the required inputs are not printed.

The methods quote required for each contingency check is: "Descriptive statistics were used to characterize the cohort and describe uptake of and adherence to ART and PrEP."

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three printed-table checks. It establishes that the Table 2 category counts sum to the printed total of 1,013 and that the printed integer percentages reproduce. It does not establish that the counterfactual comparison, the reduction estimate, or the p-values are correct.

Not audited: the bootstrap counterfactual (no code or output is published, and the Data Availability statement directs requests to the study center); Figure 3; the statistical analysis plan, protocol and STROBE checklist, which are supplementary files not present in the cache; Table 1, which reports medians and interquartile ranges that do not support deterministic recomputation; and the ClinicalTrials.gov endpoint comparison.

The discrepancies (a) to (g) are reported for human review. They are not findings in this bundle because no catalogue check type covers them, or because a required input is not printed.
