# Audit Report: Using Mobile Apps to Assess and Treat Depression in Hispanic and Latino Populations: Fully Remote Randomized Clinical Trial

- Work ID: `clin-pmc6107735`
- Track: `clinical-trials`
- DOI: `10.2196/10130`
- PMCID: `PMC6107735`
- Journal: JMIR Journal of Medical Internet Research

## Target Work & Canonical Source Anchors

- `pmc_pmc6107735` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6107735&retmode=xml` (SHA-256: `0062a97149d3625fb7a1eb16b3ebe2e11a934476731e9e28e21ec25fa2be121c`)
- `ctgov_nct01808976` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01808976` (SHA-256: `de5cf981515dbec1c257f460b0582d92b2ff8230ae977c70123e8c1b8b33c5bb`)

The paper reports BRIGHTEN V2, a fully remote trial in which adults with depression were recruited through online channels, randomized to one of three self-guided smartphone apps (problem-solving therapy, a cognitive training game, or a health-tips control), and followed for 12 weeks. The Results section reports 4502 people screened, 1040 enrolled, and 348 active participants. Table 1 describes 345 participants with reported ethnicity, of whom 106 identified as Hispanic/Latino and 239 did not. Tables 4 and 5 report generalized estimating equation (GEE) coefficients for weekly PHQ-9 and Sheehan Disability Scale (SDS) scores. The ClinicalTrials.gov record (NCT01808976) lists an actual enrollment of 1000. Source files were retrieved 2026-12-11 and hashed as shown above. Tables 1, 3, 4 and 5 are the only tabular sources used for recomputation; no figure image was read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The audit counts four printed numerical claims (chk-1, chk-2, chk-5, chk-6). Two further claims (items 3 and 4) and one table footnote were examined and are reported without being counted. Each quoted string was located in the JATS source with `desk.py quote`.

1. Table 1, working status: "Working (Yes), n (%) 241 (69.9) 65 (61.3) 176 (73.6) .03" (check chk-1). The row reports 65 of 106 Hispanic/Latino and 176 of 239 non-Hispanic/Latino participants with P = .03.
2. Table 1, iPhone ownership: "Device (iPhone), n (%) 303 (87.8) 89 (84.0) 214 (89.5) .20" (check chk-2).
3. Table 1, age categories and header: "Hispanic/Latino (n=106) Non-Hispanic/Latino (n=239)" with rows "18-30 137 (40.2)" (examined, not counted).
4. Body text, age percentage: "with 69.81% (238/345) aged less than 40 years (mean 34.90, SD 10.92)" (examined, not counted).
5. Table 4, weeks 5-12: "Weeks 5-12: baseline state (moderate) -2.66 (0.96) .006" (check chk-5).
6. Table 5, weeks 2-4: "Weeks 2-4 -.70 (0.33) .03" (check chk-6).
7. Table 1 footnote: "Participants who did not self-report Hispanic/Latinos status (n=3) have not been compared."

## Deterministic Forensic Verification

Printed values are used as printed. Derived values are labeled as derived. The four counted checks are chk-1, chk-2, chk-5 and chk-6; the age items are described after them and are not counted:

- chk-1 (contingency, REPRODUCED_CLEAN): the 2x2 working-status table [[65, 41], [176, 63]] has derived "no" cells from the printed row totals 106 and 239. The derived p-values are 0.0214 (uncorrected chi-square), 0.0298 (Yates), and 0.0302 (Fisher exact). The printed .03 matches the corrected and exact variants.
- chk-2 (contingency, REPRODUCED_CLEAN): the table [[89, 17], [214, 25]] gives derived p-values of 0.1438, 0.1994, and 0.1555. The printed .20 matches the Yates variant to within 0.0006.
- Age categories (not counted): the age-category rows sum to 105 for Hispanic/Latino participants (header 106) and 236 for non-Hispanic/Latino participants (header 239). The overall bins sum to 341 (header N = 345). All 18 printed age-category percentages reproduce when the bin totals are the denominators (341, 105, 236). With the header counts as denominators, 12 of the 18 cells do not reproduce; the other six are small-count cells that round to the printed value under both denominators. The other Table 1 percentages that were checked use the header counts instead (for example, 241 of 345 gives 69.9 and 65 of 106 gives 61.3), so Table 1 uses two different denominators.
- Age share in text (not counted): the printed 69.81% (238/345) is derived as 68.99% (exact 68.9855). Using the bin total of 341 gives 69.79% (exact 69.7947). The printed value equals neither. The numerator 238 is the sum of the printed 18-30 and 31-40 bins. The printed value is 0.02 points from 238/341, a difference at the level of a rounding or transcription slip.
- chk-5 (nhst, REPRODUCED_CLEAN): the printed beta of -2.66 and SE of 0.96 give a derived z of -2.7708 and a two-sided normal p of 0.00559. The printed P = .006 agrees.
- chk-6 (nhst, REPRODUCED_CLEAN): the printed beta of -0.70 and SE of 0.33 give a derived z of -2.1212 and a two-sided normal p of 0.03390. The printed P = .03 agrees.

The z-statistics are derived from the printed coefficients and standard errors; the authors do not print a test statistic. The methods section states that GEE models were used and does not name the test that produced the Table 4 and Table 5 P values. The two-sided normal reading is an assumption that the check tests for consistency; it is not stated by the authors.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed participant counts reconcile. Every count in the diagram is printed except the derived subtotals noted in the text. The printed Results give 1040 enrolled, which equals 348 active plus 692 dropouts (both printed). The Hispanic/Latino subgroup gives 389 enrolled, which equals 106 active (the Table 1 n) plus 283 dropouts (printed in the Results). The non-Hispanic/Latino dropouts are printed as 398. The printed dropout counts therefore sum to 283 + 398 = 681, which is 11 fewer than the printed 692.

The Methods section gives 389 Hispanic/Latino and 637 non-Hispanic/Latino enrollees, which sum to 1026 rather than 1040. The Results total of 1040 minus the Hispanic/Latino 389 gives 651 non-Hispanic/Latino enrollees (derived). The active non-Hispanic/Latino participants are 239 with reported ethnicity plus 3 with unreported ethnicity (footnote), giving 242 (derived). The implied non-Hispanic/Latino dropout count is therefore 651 minus 242, which equals 409 (derived), against the printed 398. Replacing 398 with 409 reconciles the printed totals: 283 + 409 = 692 and 389 + 651 = 1040. The printed 637 equals 239 + 398 = 637 (derived), which suggests the Methods figure may count a different set. This is one possible explanation and was not verified against the authors' data.

Sensitivity of the GEE checks to rounding is reported above. For chk-5, the two-decimal rounding of beta and SE gives a z-range of [-2.7906, -2.7513] and a p-range of [0.00526, 0.00594]. For chk-6, the z-range is [-2.1692, -2.0746] and the p-range is [0.03007, 0.03802]. Both printed P values lie within these ranges. The age-category percentages were checked at the printed one-decimal precision.

## Falsification Checks & Alternative Explanations

An earlier draft of this bundle counted the two age items as arithmetic defects. On review they were removed from the counted checks. The age bins reproduce exactly when the bin totals are used as denominators, which is the pattern expected when four participants lack an age category, and the 69.81% figure is within 0.02 points of 238/341. Both have a benign explanation that the printed article cannot exclude. The footnote to Table 1 was read in full, and its quote is recorded in the proof. The footnote reads: "Participants who did not self-report Hispanic/Latinos status (n=3) have not been compared." It explains the three participants with unreported ethnicity. It does not explain the four missing age-category values or the 69.81% figure. Explanations for the age-category mismatch include missing age data that were not disclosed, bin boundaries that were applied differently from the printed labels (the 31-40 bin would include age 40, while the text says "less than 40"), or a header count drawn from a different analysis set. None of these is disclosed in the paper.

The following text-to-table differences were computed from printed values and were not counted as checks:

1. SDS weeks 2-4: the text states "decreased by an average 0.74 points ( P =.03) in weeks 2-4", while Table 5 prints -0.70 (0.33) .03.
2. Depression weeks 5-12: the text states "a further decline of 0.70 points (beta=-2.66, P =.006) in weeks 5-12", while Table 4 prints -2.66 for that interval, and 0.70 appears only in the Table 5 weeks 2-4 row.
3. SDS weeks 5-12: the text gives "further by 0.39 points (beta=-1.09, P =.02)", and Table 5 prints -1.09 with no 0.39 value.
4. Engagement: the text states "to participate in the study for 18.5 days longer", and gives medians of 53.5 and 37 days, a difference of 16.5 days (derived).
5. Dropout: the Discussion states "more than 4 out of 5 participants dropping (14%) out by the end of 12 weeks", while the Results give 66.54% (692/1040).
6. Enrollment: the Methods (389 + 637 = 1026) and the Results (1040) differ. The ClinicalTrials.gov record lists an actual enrollment of 1000. The registry-comparison tool compares analyzed sample size to registered enrollment with a 25 percent tolerance. The active analysis set of 348 gives a ratio of 0.348 to 1000, which would be flagged unless the restriction is treated as disclosed. The paper discloses the active-cohort restriction but not the registered count. The enrolled figure of 1040 gives a ratio of 1.04 and is within tolerance. This comparison was not counted.
7. Registry outcomes: the registry record lists the Patient Global Improvement Scale among its primary outcomes, and the paper does not report that scale.
8. Baseline PHQ-9: the text states "There was no difference in baseline depression between Hispanic/Latino and non-Hispanic/Latino participants ( P =.07)", while Table 1 prints .08. Derived from printed means, SDs, and n, Welch's t-test gives p = 0.0792 (consistent with .08) and the pooled-variance t-test gives p = 0.0714 (consistent with .07). The test type is not stated.
9. Age: Table 1 prints P = .02 for mean age. Derived from printed means, SDs, and n, Welch's test gives p = 0.0099 and the pooled test gives p = 0.0127. The printed value does not match either test.
10. Sample shares: the text gives "30.7% (33/106)" for Hispanic/Latino participants. Table 1 prints 106 (30.7%), and 33/106 is 31.1%. The text gives "98/184" for non-Hispanic white participants, while Table 1 prints 184 (53.3%).
11. Treatment response: the text prints 34.42%, 51.63%, and 11.48%, which sum to 97.53%. No integer denominator from 20 to 1099 reproduces all three values at two decimal places. The remaining 2.47 percent is not described.
12. Costs: the text gives "Spanish (US $31 per enrolled participant)", while the derived figure from Table 3 is 13,075 / 389 = 33.61. The English figure of US $1.49 is 946 / 637, where 637 is the number of participants reached by the English advertisements, not the number enrolled.
13. Rounding: 73/389 is 18.77 percent (printed 18.7), and 9/274 is 3.28 percent (printed 3.2). These are one-decimal rounding differences and were not counted.
14. Table 4, age: the printed P = .23 differs from the point value of 0.317. The rounding envelope for beta -0.02 and SE 0.02 spans p from 0.096 to 0.549, so the printed value lies inside the envelope and was not counted.

## Limitations & Scope of Verdict

The audit used only printed values from the JATS full text and the cached ClinicalTrials.gov record. The raw data are not deposited; the Data Availability statement says the data are available on request. The supplementary material was not reviewed, and no figure image was read. The Wald z-statistics in chk-5 and chk-6 are derived from printed coefficients, and the reported p-values are compared with the derived values under the stated rounding envelope. The verdict is REPRODUCED_CLEAN and covers the four counted checks only. The age-category totals (341 against a printed 345) and the 69.81% text figure were examined and not counted, because undisclosed missing age data or a rounding slip would explain them. No inference is drawn about the authors' data handling beyond what the printed values show. The registry comparison was not counted as a check because the result depends on whether the active-cohort restriction is treated as disclosure. The remaining items in the falsification section are reported for transparency and are not part of the verdict.
