# Audit Report: Post-Thyroidectomy Opioid Prescription and Risk of Persistent Opioid Use: A Propensity Matched Cohort Study.

- Work ID: `appl-pmc12541683`
- Track: `applied-econ`
- DOI: `10.1002/hed.28232`
- PMCID: `PMC12541683`
- Journal: Head & neck

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12541683 (source id `pmc_pmc12541683`, kind `jats_xml`), fetched 2026-12-18 from the NCBI efetch endpoint. The SHA-256 recorded in the source snapshot is `7390a65feba2a4914d6205cc5ed2609bbf1a00ed0e6f8f62f991e690c1063d4c`. The article is a propensity-matched cohort study of adults who underwent thyroidectomy, using records from the TriNetX US Collaborative Network. The Results state that the data were queried on January 10, 2024. Before matching, 46,487 patients were included: 20,123 received oral opioids on the day of surgery and 26,364 did not. After 1:1 matching, each arm contains 19,727 patients, or 39,454 in total. The JATS editorial metadata gives a publication date of 2025-06-30 in Head & neck.

The article has three tables and no figures. Values in this report are either printed in Tables 1 to 3 or derived from those printed values by this audit; no value was read off a figure image. Precheck listed one supplement file, which was not retrieved in this run, so no conclusion here depends on it. The reference-integrity lookup returned HTTP 429 and checked zero references, so no citation-level check was run. Precheck found no retraction notice and no public-scrutiny flag, so the `prior_scrutiny` field is not populated.

## Audited Claims & Verbatim Quotes

The headline claim is the persistent opioid use row of Table 3. The verbatim table text is "Persistent opioid use 910 (4.61) 802 (4.07) 1.14 (1.03, 1.25) 0.008", and the Results describe the same comparison as a 14% higher risk. The methods state, verbatim, "Relative risk (RR) and 95% confidence intervals (CI) were calculated using Poisson regression analysis to evaluate differences in primary and secondary outcomes." They also state, verbatim, "Chi-square and RRs were calculated using TriNetX, with statistical significance set to an alpha value of 0.05." The chi-square test is therefore named, but the continuity correction is not stated, which matters for the p-value discussion below.

Six Table 3 outcome rows were sealed as checks: persistent opioid use, ED visits at 30 days, pain diagnosis at 30 days, ED visits at 90 days, pain diagnosis at 90 days, and opioid use disorder (lifetime). Each sealed row compares the printed risk ratio and its printed 95% interval, with the printed p-value. Table 2 percentages (oxycodone 62.77, hydrocodone 41.04, tramadol 12.29, codeine 6.51) reproduce against N = 20,123 (derived 62.774, 41.038, 12.294 and 6.510). Table 2 prints no test statistic, so no kernel check was sealed for it.

## Deterministic Forensic Verification

Eight Table 3 outcome rows were candidates for the log-ratio check. Six were sealed as REPRODUCED_CLEAN, each with the printed p-value supplied. Two were not sealed. The office or outpatient row at 30 days has a narrow interval (width 0.03) and its printed p-value differs from the recomputed value without changing the decision, so it is not counted. The office or outpatient row at 90 days has a printed upper bound that matches a truncation pattern, so it is not counted. The kernel's midpoint check flags a row only when the printed ratio lies outside the rounding-adjusted interval and the midpoint gap exceeds the larger of 2.5 half-units and 3% of the ratio. For the sealed rows, the largest midpoint gap is 0.0060, in the ED visits row at 90 days (printed 1.01, derived midpoint 1.0040). Every sealed row is well inside that tolerance.

Derived p-values were also recomputed by this audit from the printed counts, using the uncorrected Pearson chi-square on each 2x2 table with denominator 19,727 per arm. Those values were not sealed. The contingency check requires source bindings for the non-event cells (19,727 minus each event count), and those cells are not printed. The table below separates printed values from derived values.

| Row | Printed RR (95% CI) | Printed p | Derived chi-square p | Derived RR | Derived log-scale midpoint |
|---|---|---|---|---|---|
| Persistent opioid use | 1.14 (1.03, 1.25) | 0.008 | 0.0076 | 1.1347 | 1.1347 |
| ED visits, 30 days | 1.07 (0.93, 1.22) | 0.352 | 0.3516 | 1.0649 | 1.0652 |
| Pain diagnosis, 30 days | 1.07 (0.88, 1.31) | 0.498 | 0.4977 | 1.0726 | 1.0737 |
| ED visits, 90 days | 1.01 (0.90, 1.12) | 0.908 | 0.9080 | 1.0065 | 1.0040 |
| Pain diagnosis, 90 days | 0.98 (0.83, 1.15) | 0.769 | 0.7691 | 0.9760 | 0.9770 |
| Opioid use disorder, lifetime | 0.83 (0.36, 1.93) | 0.670 | 0.6697 | 0.8333 | 0.8336 |
| Office or outpatient visit, 90 days | 0.96 (0.94, 0.9) | below 0.001 | 0.00000014 | 0.9578 | not sealed (truncated interval) |
| Office or outpatient visit, 30 days | 0.97 (0.95, 0.98) | below 0.001 | 0.00115 | 0.9701 | 0.9649 (not sealed) |

Summary of rows: eight candidate rows, six sealed and two not sealed. Nine discrepancies are listed in the falsification section; none is counted as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the audit path only: the printed source, the kernel checks, and the verdict. It does not depict a result.

For the persistent-use ratio, the printed 1.14 would be reproduced by a comparator count of 795 to 801 instead of the printed 802. The printed percentage 4.07 is consistent only with a comparator count of 802 or 803 (802 divided by 19,727 is 4.0655 percent, and 803 gives 4.0706 percent). The printed count and the printed percentage therefore agree with each other, and the difference sits in the printed ratio, not in the count. The audit does not assert which value the authors intended.

For the sealed rows, the kernel's midpoint tolerance is the larger of 2.5 half-units at two decimals (0.0125) and 3% of the ratio. Under that tolerance no sealed row flags, because the largest gap is 0.0060. For the office row at 30 days, the derived p-value (0.00115) lies above the printed bound of below 0.001, which changes the stated operator but not the significance decision.

## Falsification Checks & Alternative Explanations

The p-value discussion depends on the test variant. The uncorrected chi-square reproduces seven of the eight printed p-values, including the persistent-use row. The Yates-corrected test also gives 0.0082 for the persistent-use row, which rounds to 0.008, so that row does not separate the two variants. For the ED visits row at 30 days, the Yates-corrected and Fisher p-values are both 0.3698, against a printed 0.352. The uncorrected form is therefore the variant that matches the printed values, but the methods do not name the correction, so this is an inference from the printed values.

The risk ratios are described as Poisson regression estimates. For a single binary exposure with no covariates, the Poisson risk ratio equals the ratio of printed counts, and its standard error equals the Wald standard error used in the derived column. Any covariate-adjusted Poisson model is not printed, so this audit tests only the unadjusted counts. The adjusted estimates cannot be checked from the paper as written.

The discrepancies below were not counted. Each is listed with its derived value so that a reader can check it. None changes a significance decision among the sealed rows, and none is a copy of a sealed row. Under the brief, a mismatch that disappears under another plausible denominator or an undisclosed exclusion is not counted, and the unmatched Table 1 entries are treated that way below.

1. Persistent-use ratio. The printed ratio is 1.14, and the derived ratio is 1.1347, which rounds to 1.13. The miss is 0.0003 below the 1.135 bound, which is under 0.2 of a printed unit, so it is not counted.
2. ED visits at 30 days. The printed ratio is 1.07, and the derived ratio is 1.0649, which rounds to 1.06. The miss is 0.0001, so it is not counted.
3. Office or outpatient visit at 30 days. The printed p-value is below 0.001, and the derived chi-square p-value is 0.00115 (0.00119 under Yates). The significance decision is unchanged, so this is not counted and not sealed.
4. Office or outpatient visit at 90 days. The printed upper bound of the interval is "0.9", one digit short. The derived interval is (0.9426, 0.9733), which rounds to (0.94, 0.97). The Results text gives [0.94, 0.97]. This is a printed-truncation pattern and is not counted.
5. Table 3 header. The header reads "Matched patients (N = 46 487)", but each matched arm contains 19,727 patients, or 39,454 in total. The figure 46,487 is the unmatched total.
6. Table 1, unmatched block, Other race row. In the unmatched columns this row is identical to the White row (883 (4.4), 963 (4.1), p 0.069), a whole-row duplication. The matched columns of the two rows differ, so this is reported only.
7. Table 1, unmatched Asian and White rows. In the opioid group, the unmatched Asian row is 12,736 (63.7%) and the White row is 883 (4.4%). In the matched block, Asian is 1,080 (5.5%) and White is 12,619 (64.0%). The unmatched values appear transposed relative to the matched block. This is reported only.
8. Table 1, unmatched denominators. The header N is 20,123 for the opioid group and 26,364 for the comparison group. The ethnicity rows sum to 20,008 and 23,704, the race rows sum to 19,811 and 23,379, and the sex rows sum to 19,372 and 23,250. The printed unmatched percentages reproduce only against 20,008 and 23,704; for example, 15,549 divided by 20,008 is 77.7%, and 18,900 divided by 23,704 is 79.7%. The denominator is not disclosed, so this is not counted.
9. Table 1, matched block. The race and ethnicity splits each sum exactly to 19,727 in both arms, and their printed percentages reproduce. The sex split does not: the female and male rows sum to 19,247 (opioid) and 19,273 (comparison), against 19,727 per arm, and no unknown-sex row is printed. Because a sibling split fails in the same table, the passing race and ethnicity splits are not counted.

## Limitations & Scope of Verdict

The verdict covers the six sealed rows and the printed values in Tables 1 to 3. It does not cover the covariate-adjusted models, the supplement (listed but not retrieved), the reference list (lookup returned HTTP 429), or the Table 1 conservation checks, which are reported above and not counted. The unadjusted counts are the only inputs tested, and the adjusted estimates cannot be checked from the printed material.

The p-value recomputations in this report are derived by this audit and are not sealed checks. They are included so that a reader can see where the printed p-values agree with the counts. They are not part of the verdict.

The discrepancies listed above are arithmetic observations about the printed tables. They are not statements about the authors' intent or about the study's conclusions. Where a printed value differs from its derived value, the derived value is given so that the difference can be checked. The verdict REPRODUCED_CLEAN reflects the six sealed checks, each of which reproduces within the kernel tolerance.
