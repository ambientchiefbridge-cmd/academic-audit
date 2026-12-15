# Audit Report: Weekend specialist intensity and admission mortality in acute hospital trusts in England: a cross-sectional study

- Work ID: 
utr-pmc4945602
- Track: 
utrition-epi
- DOI: 10.1016/s0140-6736(16)30442-1
- PMCID: PMC4945602
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the phase 1 HiSLAC cross-sectional study of English NHS acute hospital trusts by Aldridge and colleagues, published in The Lancet in July 2016 (DOI 10.1016/s0140-6736(16)30442-1). The canonical source anchor is the PubMed Central JATS XML file (pmc_pmc4945602), whose SHA-256 digest is recorded in source_snapshot.json.

All numerical figures cited below come directly from the XML tables and text unless labelled as derived. The study surveyed 34 350 hospital clinicians across 115 participating acute trusts on Sunday June 15 and Wednesday June 18, 2014, obtaining 15 537 responses (45%) and retaining 14 532 accredited specialist responders after 1005 exclusions. Patient-level logistic regression used 2013-14 Hospital Episode Statistics emergency admissions across 141 eligible trusts.

## Audited Claims & Verbatim Quotes

Five quantitative claims were verified: the Table 1 Sunday specialist attendance counts across trust size quintiles, the Table 1 Wednesday specialist attendance counts across trust size quintiles, the trust-level correlation between survey response rates and Sunday specialist presence, the Table 2 system-wide weekend admission mortality odds ratio, and the Table 2 Sunday admission mortality odds ratio. Exact verbatim quotes and XPath locators are stored in proof.json.

## Deterministic Forensic Verification

Five deterministic checks were executed via the repository kernel:

1. chk-t1-sunday-specialists (contingency). Sunday attending counts across the five bed-size quintiles (157, 220, 273, 430, and 587) sum to 1667 out of 14 532 specialist responders (quintile denominators 1362, 1873, 2304, 3598, and 5395). All five printed percentages (12%, 12%, 12%, 12%, and 11%) reproduce at zero decimal places. Verdict: REPRODUCED_CLEAN.
2. chk-t1-wednesday-specialists (contingency). Wednesday attending counts across the five quintiles (593, 855, 961, 1549, and 2147) sum to 6105 out of 14 532 specialist responders. All five printed percentages (44%, 46%, 42%, 43%, and 40%) reproduce at zero decimal places. Verdict: REPRODUCED_CLEAN.
3. chk-corr-sunday-responder-bias (
hst). For r = -0.184 across 115 contributing trusts (df = 113), the exact t-transformation yields t = -1.9899 and two-sided p = 0.04901, matching the printed p = 0.049 at three decimal places. Verdict: REPRODUCED_CLEAN.
4. chk-t2-weekend-or (	able_ratio_and_subgroup). For the system-wide weekend effect OR 1.10 (95% CI 1.08-1.11), the geometric midpoint of the printed bounds is 1.0949 and the bound-rounding interval reaches 1.1000, overlapping the printed point-estimate rounding interval [1.095, 1.105]. Verdict: REPRODUCED_CLEAN.
5. chk-t2-sunday-or (	able_ratio_and_subgroup). For Sunday admission OR 1.13 (95% CI 1.10-1.15), the geometric midpoint is 1.1247 and the bound-rounding interval reaches 1.1297, overlapping [1.125, 1.135]. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every audited table count and ratio bound is insensitive to minor rounding choices except where odds ratios sit near half-ULP boundaries. For the system-wide weekend effect (1.10 [1.08-1.11]), a true log-odds estimate around 0.092 (OR 1.096) with standard error near 0.007 yields rounded bounds of 1.08 and 1.11 while rounding to 1.10. Similarly, the primary null correlation between Sunday-to-Wednesday intensity ratio and weekend mortality odds ratio (r = -0.042, N = 115, p = 0.654) gives exact p = 0.6558 at the rounded r = -0.0420, whereas r = -0.0422 within the 3-decimal rounding band yields p = 0.6541.

## Falsification Checks & Alternative Explanations

Before concluding that the tables are clean, we checked all remaining Table 1 response-rate and exclusion rows (total surveyed 3168 + 4210 + 5807 + 8572 + 12 593 = 34 350; responders 1480 + 2013 + 2465 + 3857 + 5722 = 15 537; exclusions 118 + 140 + 161 + 259 + 327 = 1005) and all remaining Table 2 weekday odds ratios (Monday 1.02, Tuesday 1.00, Thursday 1.02, Friday 1.01, Saturday 1.09). All reproduce cleanly within rounding.

One discrepancy was observed in the Results prose and not counted as a statistical error: the sentence on directorate-level daily reviews states that daily review on Wednesdays was the norm for "59 (86%) of 69 units, ten (100%) of 70 units, and 32 (58%) of 55 wards". Immediately preceding that clause, Sunday intensive care review is reported as "70 (100%) of 70 intensive care units". Because 10/70 would be 14% rather than 100%, the word "ten" is an apparent copyediting or typesetting typo for 70.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers only the printed Table 1 survey counts, Table 2 odds ratios, and reported correlation tests in the JATS XML. Raw Hospital Episode Statistics data, individual trust survey responses, supplementary appendix PDFs, and plotted points in Figures 1 to 4 were not audited.
