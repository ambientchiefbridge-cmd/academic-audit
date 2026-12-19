# Audit Report: Quality of care delivered by general internists who graduated from foreign versus US medical schools

- Work ID: `appl-pmc5415101`
- Track: `applied-econ`
- DOI: `10.1136/bmj.j273`
- PMCID: `PMC5415101`
- Journal: BMJ (Clinical research ed.), published 3 February 2017

## Target Work & Canonical Source Anchors

The target is an observational study by Tsugawa, Jena, Orav and Jha of Medicare fee-for-service hospital admissions for patients aged 65 and older, 2011 to 2014, drawn from a 20% sample. The mortality sample is 1,215,490 admissions treated by 44,227 general internists (Table 3). The canonical source is the PMC JATS XML, `pmc_pmc5415101`, retrieved from the NCBI efetch endpoint with SHA-256 `c29d093ffd0366de4de5b0d0b2d9b5194300b0af01b3b8ac5020131756f108b8`. The article has four tables and two figures. One supplementary PDF is listed in the PMC S3 manifest; it was not retrieved or parsed. Precheck recorded no retraction, expression of concern, or PubPeer entry for this DOI. Its reference-integrity lookup returned HTTP 429 and did not complete, so reference-level retraction status is not established here.

## Audited Claims & Verbatim Quotes

The audited statistics are the adjusted odds ratios with 95% confidence intervals and P values in Tables 3 and 4, and the patient percentages in Table 2. Each was located with `desk.py quote` and its verified locator is stored in `proof.json`. The abstract states the mortality result as "adjusted odds ratio 0.95, 95% confidence interval 0.93 to 0.96; P<0.001", which matches Table 3, Model 3. Table 4 reports "1.08 (1.07 to 1.09)" for readmission Model 1 and "1.06 (1.05 to 1.07)" for Model 2, each with P<0.001.

## Deterministic Forensic Verification

Rows run: 12 of the printed odds ratio and percentage rows (six ratio rows and six Table 2 percentage rows). Rows sealed: 5 (the substantive set). Every sealed check returned REPRODUCED_CLEAN from the kernel.

Sealed checks (`table_ratio_and_subgroup`, log-scale CI midpoint with the printed P value):
- chk-1, Table 3 Model 1: OR 0.94 (0.92 to 0.95), P<0.001. Reproduces. The log-scale interval midpoint is 0.9349 (derived), 0.0051 below the printed 0.94. Near threshold.
- chk-2, Table 3 Model 2: OR 0.96 (0.94 to 0.98), P<0.001. Reproduces. Midpoint 0.9598 (derived).
- chk-3, Table 3 Model 3: OR 0.95 (0.93 to 0.96), P<0.001. Reproduces. Midpoint 0.9449 (derived), 0.0051 below the printed 0.95. Near threshold.
- chk-4, Table 4 readmission Model 1: OR 1.08 (1.07 to 1.09), P<0.001. Reproduces. Midpoint 1.0800 (derived).
- chk-5, Table 4 readmission Model 2: OR 1.06 (1.05 to 1.07), P<0.001. Reproduces. Midpoint 1.0600 (derived).

Run and reproduced in the kernel but not sealed (Table 2 percentages, printed patient N of 657,565 for international and 557,925 for US graduates):
- International women 401,396 / 657,565 = 61.04 (derived), printed 61.0.
- US women 337,538 / 557,925 = 60.50 (derived), printed 60.5.
- International Medicaid 172,505 / 657,565 = 26.23 (derived), printed 26.2.
- US Medicaid 122,375 / 557,925 = 21.93 (derived), printed 21.9.
- International home discharge 376,651 / 657,565 = 57.28 (derived), printed 57.3.
- US home discharge 324,360 / 557,925 = 58.14 (derived), printed 58.1.
These were withheld from the sealed set because the publication gate requires a source binding for each count, and Table 2 prints counts with thin spaces (for example "401 396") that the binding format cannot match.

Run and not counted:
- Table 4 Model 3 readmission, OR 1.00 (0.98 to 1.01), P=0.54. The log-scale midpoint is 0.9949 (derived). The CI-implied P is about 0.505 (derived), so the printed P sits about 0.035 above that value. The significance decision is unchanged. Under this audit's rules it is a P discrepancy that does not change the decision, so it is recorded here and not counted.
- Table 2 sibling rows, listed in full so that no failure is hidden beside the counted rows. Failing by 0.2 point or less (not counted): international Hispanic 40,420 / 657,565 = 6.147 (derived), printed 6.2, miss 0.053; international skilled nursing facility 178,510 / 657,565 = 27.147, printed 27.2, miss 0.053; US skilled nursing facility 143,658 / 557,925 = 25.749, printed 25.8, miss 0.051; US hospice 26,479 / 557,925 = 4.746, printed 4.8, miss 0.054; US other discharge 49,920 / 557,925 = 8.947, printed 9.0, miss 0.053. Reproducing: international White 79.6, Black 11.4, Other 2.9, rehabilitation 2.6, hospice 4.3, other 8.7; US White 82.9, Black 10.2, Hispanic 3.8, Other 3.1, rehabilitation 2.4.
- Table 1 (not counted). The printed group totals are 19,589 international and 24,638 US general internists. The hospital-size and teaching blocks sum to 19,426 and 24,486, and their percentages reproduce on those row sums (for example, international large hospitals 6,632 / 19,426 = 34.14, printed 34.1). The region, ownership and rural-urban blocks sum to other totals; international region sums to 19,368, 221 below the printed 19,589. In each block the percentages reproduce on the row sum. The paper does not state the missing counts, so the difference is recorded as an undisclosed denominator and not counted.
- Table 4 costs. The adjusted difference of $47 (95% CI $39 to $55) is symmetric about its midpoint. Model 1 printed means $1192 minus $1041 give $151 (derived) against a printed $152, which is within rounding of the two printed means. These are covariate-adjusted, with no printed standard error or t statistic, so no substantive check was run on them.

Near-threshold rows: Table 3 Model 1 and Model 3 midpoints each differ from the printed point estimate by 0.0051. Table 4 Model 3 P differs from its CI-implied value by about 0.035. None of these changes a significance decision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The kernel flags a one-decimal percentage only when the exact value does not round to the printed value. The half unit is 0.05, so each discrepancy listed above (0.051 to 0.054) lies just outside it and is less than 0.2 point. A printed value of 6.1 in place of 6.2 would reproduce the exact 6.147 (derived); this describes the printed value only. For the odds ratios, the midpoint of the printed log-scale interval is compared with the printed point estimate, and the 0.0051 differences are within the rounding of two-decimal printed values. The adjusted odds ratios come from regression models, so the marginal counts in Table 2 cannot reproduce them, and no counterfactual value is asserted for them.

## Falsification Checks & Alternative Explanations

The sealed checks test only the symmetry of each printed log-scale interval about its printed point estimate, together with the printed P value. They do not re-estimate the models and cannot detect misspecification. For the uncounted Table 2 differences, the alternative explanation is rounding from a slightly different denominator or truncation, neither stated by the paper. For Table 1, the most plausible benign explanation is that hospital blocks use the non-missing count, which the paper does not disclose. The Results text says readmission rates "did not differ" between graduate groups. Table 4 reports Model 1 and Model 2 ratios of 1.08 and 1.06 with P<0.001 and Model 3 of 1.00 with P=0.54. The audit records the printed values and does not interpret the text claim.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the five sealed odds-ratio checks, which reproduced from printed intervals and P values. Six Table 2 percentages reproduced in the kernel but are not part of the sealed set. The verdict does not extend to the adjusted cost analyses, the sensitivity analyses in the appendix, the hospitalist analysis, or the supplementary appendix PDF, none of which were parsed. No raw Medicare data were available, so the models were not re-estimated. The audit does not assess causal interpretation. Discrepancies recorded above are not counted and do not change the verdict under the rules applied for this audit.
