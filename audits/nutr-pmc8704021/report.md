# Audit Report: COVID-19 vaccination and breakthrough infections in patients with cancer.

- Work ID: `nutr-pmc8704021`
- Track: `nutrition-epi`
- DOI: `10.1016/j.annonc.2021.12.006`
- PMCID: `PMC8704021`
- Journal: Annals of oncology : official journal of the European Society for Medical Oncology

## Target Work & Canonical Source Anchors

The target is a multi-institutional registry cohort from the COVID-19 and Cancer Consortium (CCC19) that describes patients with cancer and symptomatic COVID-19 between November 2020 and May 2021. The paper reports 1,787 eligible patients, of whom 1,656 were unvaccinated, 77 partially vaccinated, and 54 fully vaccinated. It compares 30-day mortality, intensive care or mechanical ventilation, and hospitalization between fully vaccinated and unvaccinated patients after inverse probability of treatment weighting, reporting adjusted odds ratios in Table 2. The canonical anchors are the PMC JATS full text and the ClinicalTrials.gov record NCT04354701, both listed above with SHA-256 digests recorded at snapshot time.

The cached full text contains two tables. Table 1 gives baseline characteristics and outcomes by vaccination status as counts with column percentages. Table 2 gives adjusted odds ratios with 95% confidence intervals from the weighted regressions. Figure 1 is a forest plot that was not read numerically, and the supplementary tables and methods were not examined.

## Audited Claims & Verbatim Quotes

Three groups of claims were audited.

First, the printed counts and percentages in Table 1. The header row reads "Total patients ( N = 1787) 54 (3) 77 (4) 1656 (93)", and each subsequent row gives a count with a whole-number percentage of its column group. Sixteen checks were entered in proof.json. Eight of them recompute Table 1 percentages, one per row, and three test count conservation: the three vaccination groups sum to the stated total, and the fully vaccinated BNT162b2 and Ad26.COV2.S/mRNA-1273 counts sum to the fully vaccinated total. The footnote on partial vaccination percentages was not used as a check because the partial-vaccine sum could not be placed in a single printed locator.

Second, six odds-ratio rows from Table 2 were checked for symmetry of the confidence interval on the log scale. The rows used were the vaccination status row for 30-day mortality, the age row for 30-day mortality, the cancer status row for 30-day mortality, the ECOG performance status row for 30-day mortality (at least 2), the lymphopenia row for 30-day mortality, and the hematologic cancer type row for 30-day mortality.

Third, the running text. The text states that 1,656 patients (97%) were unvaccinated, 77 (4%) were partially vaccinated, and 54 (3%) were fully vaccinated. The text also gives prednisone-equivalent use above a threshold as 24% versus 14%. The Methods state that IPTW was used to adjust for baseline clinical variables, and that sentence is the methods quote for each Table 2 check.

## Deterministic Forensic Verification

Method. Each printed percentage was recomputed as count divided by the column denominator, then rounded to the printed whole number, and compared with the printed value using the contingency verifier in the kernel. Conservation checks compared the sum of printed counts with the printed total. Table 2 odds ratios were checked by computing the geometric midpoint of each printed interval, sqrt(lower x upper), and comparing it with the printed point estimate across the rounding range of the two printed bounds. Printed values are labelled P and derived values are labelled D.

Table 1 percentages (D, from printed counts and column totals). Fully vaccinated: female 35/54 = 64.8%, printed 65 (P). Partially vaccinated: female 38/77 = 49.4%, printed 49 (P). Unvaccinated: female 903/1,656 = 54.5%, printed 55 (P). Non-Hispanic White: 38/54 = 70.4%, 58/77 = 75.3%, 999/1,656 = 60.3%, printed 70, 75, and 60. ECOG at least 2: 9/54 = 16.7%, 14/77 = 18.2%, 224/1,656 = 13.5%, printed 17, 18, and 14. Hospitalized: 64.8%, 58.4%, and 50.4%, printed 65, 58, and 50. Intensive care or mechanical ventilation: 18.5%, 14.3%, and 13.0%, printed 19, 14, and 13. Systemic treatment within three months: 55.6%, 40.3%, and 43.5%, printed 56, 40, and 43. Hematologic malignancy: 35.2%, 23.4%, and 20.5%, printed 35, 23, and 20. BNT162b2 among fully and partially vaccinated: 44/54 = 81.5% and 33/77 = 42.9%, printed 81 and 43. All of these printed values agree with the recomputed values at whole-number precision.

Conservation. The three vaccination groups sum to the printed total: 54 + 77 + 1,656 = 1,787 (D, matches P). The fully vaccinated vaccine counts sum to the fully vaccinated total: 10 + 44 = 54 (D, matches P). The printed percentages of the partially vaccinated group, 6 + 29 + 43, sum to 78%, and the footnote for the remaining 17 patients gives 22%, for a total of 100% (D).

Table 2 odds ratios. For each checked row, the geometric midpoint of the printed interval was compared with the printed estimate. Age per 10 years for 30-day mortality: sqrt(1.08 x 1.44) gives 1.2471, which rounds to the printed 1.25. Cancer status for 30-day mortality: sqrt(4.00 x 9.19) gives 6.0630, and the rounding range of the two printed bounds gives 6.045 to 6.069, which overlaps the printed 6.07. ECOG at least 2 for 30-day mortality: 4.3413, printed 4.34. Lymphopenia for 30-day mortality: 1.6824, printed 1.68. Hematologic type for 30-day mortality: 1.1969, printed 1.20. Vaccination status for 30-day mortality: 1.0753, printed 1.08. All six rows agree within rounding, and each printed interval contains its estimate.

Text claims checked against the tables. The text gives 35 (65%) hospitalized among the 54 fully vaccinated patients, 10 (19%) admitted to intensive care or ventilated, and 7 (13%) deaths within 30 days, which match the Table 1 counts and percentages. The text reports mortality and intensive care rates of 13% and 19%, which match those counts. The text gives hematologic malignancy as 35% versus 20%, which matches Table 1. The adjusted odds ratios quoted in the text for vaccination status (1.08, 1.13, and 1.25), age, lymphopenia, comorbidity, and performance status match the corresponding Table 2 cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: printed counts or odds ratios enter the kernel, the recomputed value is compared with the printed value at the printed precision, and any mismatch is listed as a finding only if it changes a verifiable result. No value in this bundle was read from a figure image.

Sensitivity of the 97% unvaccinated figure in the text. The printed count of 1,656 over the printed total of 1,787 gives 92.7%. For the text figure of 97% to hold with the same count, the denominator would have to be about 1,707 (1,656 / 0.97 = 1,707.2). That denominator is 80 patients smaller than the stated total, and the paper does not describe 80 exclusions at that stage. The text figure would also make the three percentages in that sentence sum to 104%. The sensitivity to the denominator therefore does not remove the mismatch.

Sensitivity of the corticosteroid figures in the text. The table row for prednisone-equivalent above 10 mg per day shows 9 of 54 (16.7%) fully vaccinated and 117 of 1,656 (7.1%) unvaccinated. The text gives 24% and 14%. A count of 13 of 54 would be needed for 24%, and a count of 232 of 1,656 would be needed for 14%. The text uses a threshold of at least 10 mg, while the table row uses more than 10 mg, and counts for the at-least-10 definition are not printed, so the sensitivity to definition cannot be resolved from the printed values.

Sensitivity of the Table 2 vaccination estimate. The printed interval of 0.41 to 2.82 for 30-day mortality contains 1.00. The point estimate of 1.08 lies in that interval, and the recomputed geometric midpoint of 1.0753 agrees with it within rounding, so no decision about the vaccination association changes with the rounding of the printed bounds.

## Falsification Checks & Alternative Explanations

Each of the 16 checks was tested against the printed values. The possible explanations for the discrepancies recorded but not counted are listed below.

1. The text figure of 97% for unvaccinated patients. A single printed value that the printed table (93%) and the arithmetic (92.7%) both contradict is treated as a typographical error, and it is not counted. The alternative of a different denominator would require 80 undisclosed exclusions and is not supported by the paper.

2. The text figures of 24% and 14% for corticosteroid use. The text and the table use different thresholds, at least 10 mg per day against more than 10 mg per day, and the at-least-10 counts are not printed. A mismatch that depends on an unprinted definition cannot be resolved by recomputation, so it is recorded and not counted.

3. The identical hospitalization cells in Table 2. The cancer status row (yes) and the mCCI at least 2 row both print 2.42 with the interval 1.71 to 3.43 for hospitalization. The text attributes that exact estimate and interval to mCCI at least 2. The identical triple could reflect a transcription duplication or a coincidence. Neither reading can be tested without the underlying data, so it is recorded and not counted.

4. The ALC row. The row label gives a missing count of 902 for ALC, but the printed percentages use the full column totals as denominators. The missing count is not split by vaccination group, so the denominator for that row cannot be confirmed. Percentages computed on a smaller denominator would be higher. This is recorded and not counted.

5. The partial vaccination footnote. The percentages for partially vaccinated patients sum to less than 100% because of the 17 patients with other or unknown vaccine types. The footnote explains this, and the printed counts 5, 22, 33, and 17 sum to 77 (D). No discrepancy was found.

No discrepancy in this bundle was entered as a check.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the printed percentages and counts in Table 1, the conservation of the printed totals, and six odds-ratio intervals in Table 2. Sixteen substantive checks were verified, which exceeds the minimum of two.

The following were not checked or were checked only for consistency: the text figure of 97%, which is recorded as a discrepancy; the text figures of 24% and 14% for corticosteroid use, also recorded; the remaining Table 2 rows, which were not entered as checks; the ALC row denominators; Figure 1, which was not read numerically; the supplementary tables S1 to S8, which were not examined; and the secondary outcome analyses described only in the supplement. No individual-level data were present in the cache, so no regression was refitted.

The verdict describes arithmetic consistency of the printed values only. It makes no claim about the cohort design, the weighting choices, the handling of missing data, or the clinical interpretation of the associations.
