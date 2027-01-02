# Audit Report: CT-based deep foundation model for predicting immune checkpoint inhibitor-induced pneumonitis risk in lung cancer

- Work ID: `ml-pmc13599922`
- PMCID: `PMC13599922`
- Journal: Journal for Immunotherapy of Cancer
- DOI: `10.1136/jitc-2026-015014`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC13599922, cached for this audit and identified by the anchor below. The article describes CIPHER, a model that uses computed tomography images to estimate the risk of immune checkpoint inhibitor induced pneumonitis (ICI-P) in patients with lung cancer. The authors compare CIPHER with a clinical model and a radiomics model in an internal benchmark of 30 patients, in an internal MD Anderson (MDA) cohort of 347 patients of whom 33 developed ICI-P, and in an external Johns Hopkins (JHU) cohort of 116 patients of whom 20 developed ICI-P.

- `pmc_pmc13599922` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13599922&retmode=xml` (SHA-256: `f9c505014c92fcad2e0468e0cc5b83d9d15aa29f814e52bf731f7c19426fdf20`)

Supplementary tables and figures were not retrieved, so any statement that depends on them is marked as not checked. The cached XML contains two printed tables and seven figure legends. No figure image was read; figure legends were read as printed text. The automated precheck reported no retracted references, one linked code repository, one funding group and one supplement.

![Audit mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The following printed statements were examined. Each quote is taken from the cached XML and shortened where a phrase is omitted.

1. Table 1, MDA tobacco block: "Person who smokes currently 32 (10)", "Person who has quit smoking 242 (70)" and "Person who has never smoked 73 (20)". The counts are checked in chk-01.
2. Prior thoracic radiotherapy: "It was present in 19 of 33 ICI-P cases, 57.6%, and 158 of 314 non-ICI-P patients, 50.3%." Checked in chk-02.
3. Unadjusted association: "OR=1.34, 95% CI 0.65 to 2.77, Fisher's exact test p=0.468." The interval is checked in chk-03. The p-value is not sealed.
4. Adjusted association per 0.1 increase in CIPHER probability: "adjusted OR per 0.1 increase=3.00, 95% CI 1.94 to 4.65." Checked in chk-04.
5. Adjusted association for prior radiotherapy: "adjusted OR=1.38, 95% CI 0.47 to 4.05." Checked in chk-05.
6. Time to ICI-P: "HR 2.31, 95% CI 1.63 to 3.28" and, under conservative censoring, "HR 1.93, 95% CI 1.37 to 2.73." Checked in chk-06 and chk-07.
7. External cohort: "correctly classified 16 out of 20 ICI-P cases and 80 out of 96 negatives." The sensitivity and specificity percentages are checked in chk-08.
8. Internal benchmark: "CIPHER correctly classified 13 of 15 non-ICI-P cases and 12 of 15 ICI-P cases." Checked in chk-09.
9. External CT scanner shares: "Siemens (71.9%), Toshiba (22.2%), and GE (5.9%)." Not sealed; see the counterfactual section.
10. Internal comparison: "Mann-Whitney U test yielded U=15.0." Not sealed; see the counterfactual section.

## Deterministic Forensic Verification

Nine kernel checks were run. Eight reproduced within the rounding of the printed values, and one was sealed as a discrepancy. The discrepancy concerns the smoking percentages in the MDA column of Table 1. The counts in that column, 32, 242 and 73, sum to 347, the printed MDA cohort size, so the three rows partition the cohort. At a denominator of 347 the exact percentages are 9.22, 69.74 and 21.04, which round to 9, 70 and 21. The printed values are 10, 70 and 20. The 70% row is reproduced, but the 10% and 20% rows are not, and no single denominator reproduces all three printed values.

| Check | Type | Printed values | Recomputed result | Outcome |
| --- | --- | --- | --- | --- |
| chk-01 | contingency, percentage from count | 32 (10%), 242 (70%), 73 (20%) of 347 | 9.22%, 69.74%, 21.04% | discrepancy |
| chk-02 | contingency, percentage from count | 19 of 33 (57.6%); 158 of 314 (50.3%) | 57.58%, 50.32% | reproduced |
| chk-03 | log-scale interval midpoint | OR 1.34; CI 0.65 to 2.77 | geometric midpoint 1.34 | reproduced |
| chk-04 | log-scale interval midpoint | OR 3.00; CI 1.94 to 4.65 | geometric midpoint 3.00 | reproduced |
| chk-05 | log-scale interval midpoint | OR 1.38; CI 0.47 to 4.05 | geometric midpoint 1.38 | reproduced |
| chk-06 | log-scale interval midpoint | HR 2.31; CI 1.63 to 3.28 | geometric midpoint 2.31 | reproduced |
| chk-07 | log-scale interval midpoint | HR 1.93; CI 1.37 to 2.73 | geometric midpoint 1.93 | reproduced |
| chk-08 | contingency, percentages from counts | 16 of 20 (80.0%); 80 of 96 (83.3%) | 80.00%, 83.33% | reproduced |
| chk-09 | contingency, percentages from counts | 13 of 15 (86.7%); 12 of 15 (80.0%) | 86.67%, 80.00% | reproduced |

The interval checks test the symmetry of each printed interval on the log scale around the printed ratio. Each reproduced within the half-unit tolerance of the printed decimals. The percentage checks recompute each printed percentage from its printed count and denominator. The two-by-two test for radiotherapy with p = 0.468 was not sealed, because its non-event counts of 14 and 156 are derived rather than printed, and a derived value cannot be bound to a printed token.

## Counterfactual Mechanism & Sensitivity Analysis

The main claims of the paper concern how CIPHER probability relates to ICI-P risk. The sealed checks cover the printed ratios, intervals and counts, and they do not test the underlying model or the individual-level predictions, which are not part of the source. The discrepancy in Table 1 is descriptive. The model inputs and the reported performance metrics do not depend on the smoking percentages, so the discrepancy does not alter the headline performance claims.

The external scanner shares are listed as Siemens 71.9%, Toshiba 22.2% and GE 5.9% of the JHU cohort. If the base is the 116 patients, no whole-count split reproduces all three shares, but totals of 135 (97, 30 and 8) and 153 (110, 34 and 9) do. The base may therefore be scans rather than patients, which the cached text does not state, so the shares are not sealed.

The contrast-enhanced subgroup of the external cohort does not fit the whole-cohort counts under one threshold. The paper prints 98 contrast-enhanced patients, and 18 others with one ICI-P event, which leaves 19 events and 79 non-events (derived). The printed sensitivity 0.789, specificity 0.722, PPV 0.405 and NPV 0.934 are all reproduced by 15 of 19 and 57 of 79, which means 22 false positives. The whole cohort has only 16 false positives (80 of 96 correct). The Methods say one locked threshold was applied unchanged to the external cohort. The paper does not say whether the subgroup analysis used its own threshold, and its full results are in a supplementary table that was not retrieved, so this is listed without sealing.

The Mann-Whitney statistic U = 15.0 is reported for the internal comparison. The group sizes for that test are not printed in the quoted sentence. If the 33 ICI-P and 60 non-ICI-P held-out patients were compared, U = 15 would correspond to an AUC of about 0.008, or about 0.992 with the groups reversed. Neither value matches the AUCs of 0.77 to 0.85 that the paper reports across its five subsampling runs. The population used by the test is not stated, so the mismatch is unresolved and is not sealed.

The DeLong p-values (0.0318 for CIPHER against radiomics externally, and the benchmark values) and the external AUC p-values depend on the covariance of correlated AUCs. That covariance is not printed, so these p-values are listed without sealing.

## Falsification Checks & Alternative Explanations

Each percentage check was rerun with the printed denominator and with the rounding convention the paper uses. For the smoking block, the discrepancy was tested against four alternatives. A truncation convention gives 9, 69 and 21, which also does not match. A denominator that excludes people with missing smoking status does not apply, because the three rows already sum to 347 and the table prints missing counts only for pack-years. A denominator restricted to ever-smokers gives 32 of 274 (11.7%) and 242 of 274 (88.3%), which do not match either (derived). Rounding to the nearest ten would give 10, 70 and 20, but the paper states no such convention, and the race and baseline-condition percentages in the same column are printed to the unit (for example 78%, 58% and 27%). The gap is about one percentage point, so the check is graded as a minor rounding discrepancy.

The advisory scan flagged several AUC intervals in Table 2 as containing no matching estimate. On the scale of the table, where AUCs are printed in percent, the values 58.0, 77.3 and 82.7 lie outside intervals printed as fractions 0.367 to 0.793, 0.592 to 0.955 and 0.663 to 0.990. The same holds for the external and internal ensemble and radiomics values: 77.8 (0.605 to 0.951), 58.7 (0.437 to 0.738), 66.3 (0.551 to 0.776), 79.6 (0.695 to 0.897), and the external CIPHER value 82.6 (0.713 to 0.938). Converting the point estimates to fractions places each inside its interval, so the flags reflect a units mismatch. The scan also used the wrong denominator for the JHU white/Caucasian share; 90 of 116 gives the printed 77.6%.

The radiotherapy proportions (57.6% and 50.3%) are reproduced by chk-02. The unadjusted odds ratio of 1.34 and the adjusted odds ratios are checked for interval symmetry, which does not test whether the reported p-values are consistent with those intervals. The p-values in that section are listed without sealing for this reason.

## Limitations & Scope of Verdict

The verdict is limited to the printed values in the cached XML. The individual-level data, the supplementary tables and the supplementary figures were not available, so the model's calibration, the cohort construction and the definitions behind the counts could not be examined. The paper's own statistical methods state that all tests were two-sided with p < 0.05 considered significant, but the specific tests that produced each reported p-value are not named for every result.

The finding is confined to the smoking-status percentages in the MDA column of Table 1. It does not establish that the model performs differently from reported, and it does not establish the cause of the discrepancy. Several other items are listed without sealing because they depend on unstated test choices, unprinted covariances or unprinted group sizes. Those items are the Fisher p-value for radiotherapy, the scanner shares, the contrast-enhanced subgroup, the Mann-Whitney statistic, and the DeLong and AUC p-values. Each is described above with the reason it was not sealed.

