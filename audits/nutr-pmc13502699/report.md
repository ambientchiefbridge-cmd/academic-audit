# Audit Report: Antidiabetic medications and risk of cognitive disorders in type 2 diabetes: A retrospective cohort study.

- Work ID: `nutr-pmc13502699`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0356138`
- PMCID: `PMC13502699`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13502699` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13502699&retmode=xml` (SHA-256: `e77496b8d58bec7c5355e9871fbcd4c423d6cb8fba40dd39e4aae62b74b6af89`)

The target is a retrospective cohort study that uses the TriNetX US Collaborative Network to compare five antidiabetic regimens in adults aged 40 to 69 years with type 2 diabetes. The comparison groups are metformin plus DPP-4 inhibitors, metformin plus GLP-1 receptor agonists, metformin plus SGLT-2 inhibitors, and insulin monotherapy, each matched 1:1 to a metformin-only comparator. Outcomes are incident mild cognitive disorder, Alzheimer disease, and vascular dementia, analyzed with Cox models in landmark windows below and at or above 5 years. The record is open access and states that the data are within the paper and its Supporting Information. The underlying TriNetX extract is not available, so the audit uses only the printed tables and text. The audit scope is Tables 1 through 4 and the Results text.

## Audited Claims & Verbatim Quotes

- Table 2, metformin plus GLP-1 RA versus metformin, vascular dementia under 5 years: "0.457 (0.368-0.568) <0.001".
- Table 2, metformin plus DPP-4i versus metformin, mild cognitive disorder under 5 years: "1.279 (0.958-1.709) 0.095".
- Table 3, insulin monotherapy versus metformin, mild cognitive disorder under 5 years: "1.709 (1.559-1.874) <0.001".
- Methods, model specification: "Hazard ratios with 95% confidence intervals were estimated using Cox proportional hazards models."
- Results, comparator sizes: the matched pairs are 43,383 for DPP-4 inhibitors, 102,399 for GLP-1 receptor agonists, 58,327 for SGLT-2 inhibitors, and 333,153 for insulin, and each is matched to an equal-sized metformin-only group.
- Results, treatment-group sizes: 446,109 metformin only, 43,519 DPP-4, 115,362 GLP-1, 59,691 SGLT-2, and 368,668 insulin, out of 1,528,885 eligible adults.

## Deterministic Forensic Verification

Three checks used the log-ratio midpoint mode of the table-ratio kernel. Each takes a printed hazard ratio, its 95% interval, and its printed p-value. The kernel tests whether the ratio is the geometric midpoint of the interval within rounding and whether the p-value agrees with the interval. The three rows were chosen to cover a protective estimate with a very small p-value (GLP-1 RA, vascular dementia, under 5 years), a null estimate with a p-value near 0.10 (DPP-4i, mild cognitive disorder, under 5 years), and an insulin estimate with a p-value below 0.001 (insulin, mild cognitive disorder, under 5 years). All three returned REPRODUCED_CLEAN. A hand recomputation over all 24 hazard ratios in Tables 2 and 3 gave the same pattern: each geometric midpoint matched its printed ratio to within 0.00064, and each interval-implied p-value agreed with the printed p-value to within 0.003.

The Table 4 absolute risk differences were recomputed outside the kernel as the comparator incidence minus the metformin incidence, where incidence is the printed case count divided by the person-years. Person-years equal the matched N multiplied by the printed mean follow-up in days from Table 1, divided by 365.25. For all 24 values, 21 agree with the printed figure to within the printed rounding of 0.005. Allowing in addition for whole-day rounding of the printed mean follow-up times, which moves individual values by at most 0.0047, 22 of 24 agree. Two values remain outside both bounds: SGLT-2 inhibitors with a 5-year-or-longer window for Alzheimer disease (computed -0.137, printed -0.13, outside by 0.0016) and insulin with a 5-year-or-longer window for mild cognitive disorder (computed 0.742, printed 0.75, outside by 0.0013). These gaps are small. They may reflect a different person-year convention in the source analysis, and the audit does not attribute them to any cause.

A sample-size flow check was also run by hand. The matched-pair counts reproduce the printed unmatched percentages: 0.3 percent for DPP-4i (43,383 of 43,519), 11.2 percent for GLP-1 RA (102,399 of 115,362), 2.3 percent for SGLT-2i (58,327 of 59,691), and 9.6 percent for insulin (333,153 of 368,668). The five treatment-group counts, however, sum to 1,033,349, which is 495,536 fewer than the 1,528,885 eligible adults. That is 32.4 percent of the eligible total. The Methods describe the five groups as mutually exclusive classifications, but the text does not state whether the remaining patients belong to other regimens or are excluded. This gap is recorded as an uncounted observation. No kernel mode was applied to it because the design of the classification cannot be determined from the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the absolute risk differences were recomputed. For GLP-1 RA with metformin, vascular dementia under 5 years, the printed counts are 124 cases among 102,399 matched patients with mean follow-up of 618 days, and 243 metformin-only cases with mean follow-up of 526 days. The comparator incidence is 124 divided by 173,258 person-years, or 0.716 per 1,000 person-years. The metformin incidence is 243 divided by 147,466 person-years, or 1.648 per 1,000. Their difference is -0.932, which matches the printed -0.93.

Sensitivity to whole-day rounding of the printed mean follow-up was computed for each of the 24 rows by moving each mean by plus or minus 0.5 day. The largest change in any absolute risk difference is 0.0047 (insulin, vascular dementia, under 5 years). Adding this bound to the printed rounding brings all but the two rows named above within range. Separately, the printed hazard ratios differ from the geometric midpoints of their intervals by at most 0.00064 across the 24 rows.

Two sensitivity boundaries bear on interpretation rather than arithmetic. The first is the competing-risk issue acknowledged in the paper. The insulin group has a median follow-up of 303 days against 612 days for matched metformin users, and the Cox hazard ratios are cause-specific. Cumulative incidence could differ in direction or size, and the audit cannot quantify this without person-level data. The second is residual hemoglobin A1c imbalance after matching (standardized mean differences of 0.164 for DPP-4i and 0.152 for SGLT-2i, both above the 0.1 threshold stated in the paper). The audit does not evaluate the effect of this imbalance on the associated hazard ratios.

## Falsification Checks & Alternative Explanations

Alternative explanation one is that the reported p-values were computed from different intervals or rounding. The interval-implied p-values agree with the printed values, and the midpoint test passed for each checked row, so this does not explain the printed figures.

Alternative explanation two is that the absolute risk differences were computed from a different follow-up measure, such as the median. Substituting the insulin and metformin median follow-up values (303 and 612 days) into the same calculation for insulin, vascular dementia, under 5 years, gives 7.79 against the printed 3.40, so the median-based convention does not reproduce Table 4. The mean-based convention reproduces 22 of 24 rows within the bounds described above.

Alternative explanation three is that the group-size gap is a reporting omission of the other regimens among eligible patients. This is plausible, since many diabetic patients use other agents, and the audit does not treat it as an error. It is listed as an open question about the sample flow.

Alternative explanation four concerns the reference group. Each comparison uses a metformin-only group drawn from the same pool of 446,109 patients, and the matched comparator counts across the four comparisons sum to 537,262. Reuse across separate comparisons is consistent with the design as described, and the audit does not treat it as a defect.

The principal interpretive limitation is confounding by indication. The paper states that insulin is prescribed to patients with longer disease duration and greater complication burden, and that these factors are not captured in the matching. The insulin hazard ratios are therefore reported as recorded and are not evaluated here as drug effects.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It covers the internal arithmetic of the printed hazard ratios, confidence intervals, p-values, and absolute risk differences that could be checked from the printed tables and the stated Methods. It does not cover the underlying TriNetX data, the code, or the supplementary tables S1 through S6, none of which were available in the cached record. The verdict does not evaluate whether the associations are causal. The paper itself states that the insulin association is likely confounded, and the audit does not dispute that statement.

Two absolute risk difference values remain outside the printed rounding and day-count rounding, by 0.0013 and 0.0016. They are reported here and are not counted as defects. The five-group sum gap of 495,536 is also reported and not counted. The verdict rests on three log-ratio checks, each recorded in proof.json, and on the hand recomputation of Table 4 described above. No finding is asserted, and no statement is made about intent, data quality at the source, or the reasons for the residuals.
