# Audit Report: Vaping habits and respiratory symptoms using a smartphone app platform.

- Work ID: `nutr-pmc11289986`
- Track: `nutrition-epi`
- DOI: `10.1186/s12889-024-19439-0`
- PMCID: `PMC11289986`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

- `pmc_pmc11289986` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11289986&retmode=xml` (SHA-256: `f4ba83468d5d795ac10e234101a7467f0b602458ef12e76b3c7ecaaa833ace3a`)

The target is a cross-sectional survey of electronic cigarette (EC) use and respiratory symptoms, recruited through a smartphone app platform. The paper reports 225 participants who completed the baseline survey. After 3 participants with missing age and 2 with missing other-gender responses were removed, 220 were analysed. The canonical source is the PMC JATS XML record listed above, retrieved 2026-12-21. Precheck found two printed tables, two figures, one funding group, no retraction, no Expression of Concern, no Crossref update, no PubPeer-type scrutiny notice, and no linked code repository. The metadata gives receipt on 2023-10-08, acceptance on 2024-07-10, and publication on 2024-07-30.

The two figures were not used for any value in this report, and no number was read from a figure image. Each value below is either printed in Table 1, printed in Table 2, printed in the Methods or Results text, or derived by the stated computation.

## Audited Claims & Verbatim Quotes

The audit covers the printed count and percentage cells in both tables and the Results statements that restate them. The quotes below were extracted with the verifier.

1. Table 1, sex (printed): "Sex Male 89 (40.0) Female 131 (60.0)". The same table prints 220 as the sample total for each covariate block.
2. Table 2, chest illnesses (printed): "Chest illnesses during the past 3 years 96 (43.6) 17 (14.2) 12 (12.0) 0.636".
3. Sample statement (Results, printed): "220 with no missing covariate [missing age ( n = 3) and other gender ( n = 2)] were included in the final analysis."
4. Methods (printed): "Pearson Chi-square (χ 2 ) test and two-tailed Fisher's exact test were used to assess the differences in respiratory".
5. Results text (printed): "30 (13.6%) subjects had severe-to-very severe dyspnea (mMRC grade 3-4)".

## Deterministic Forensic Verification

Scope of what ran. I recomputed 65 printed percentage cells against their printed counts and denominators: 11 in Table 1 and 54 in Table 2. The denominators were 220 for overall cells and 120 and 100 for the Ever and Never groups. I reconciled the 18 Table 2 outcome rows and the 5 Table 1 covariate blocks by count sum. The 5 Table 1 blocks all sum to 220. Of the 18 Table 2 outcome rows, 17 reconcile and 1 does not. I recomputed the 13 two-by-two p-values in Table 2 with the uncorrected Pearson chi-square test. All 13 reproduce at three decimals (the frequent cough row is printed as below 0.001, and its exact value is 0.0001). I also recomputed the single 2 by 5 mMRC p-value. Four checks were sealed, all substantive clean p-value reproductions. Two row-level discrepancies were examined and are not counted, for the reasons given below.

Discrepancy A (Table 1, sex; not counted). The printed values are Male 89 (40.0) and Female 131 (60.0), with a sample total of 220. Derived: 89/220 = 40.455% and 131/220 = 59.545%, which round to 40.5 and 59.5 at one decimal. No integer denominator up to 5,000 reproduces 40.0% from 89 or 60.0% from 131 at one decimal, and the alternative totals 218 and 225 do not either (39.6, 40.8, 58.2, 60.1, derived). The printed values do equal the derived shares rounded to whole percent (40 and 60) with ".0" appended. That rounding-presentation explanation is not ruled out by the paper, so the row is a rounding pattern, not a finding.

Discrepancy B (Table 2, chest illnesses row; not counted). The printed values are overall 96 (43.6), Ever 17 (14.2), and Never 12 (12.0). The group counts sum to 29 (13.2% of 220, derived), not 96. The overall cell 96 (43.6) is identical, count and percentage, to the Table 1 cell for never smokers, "Never 96 (43.6)". The group cells reproduce their own percentages (17/120 = 14.17%, 12/100 = 12.0%) and the printed p-value: the uncorrected Pearson chi-square on 17/120 against 12/100 gives p = 0.6362 (derived; sealed as chk-6), against the printed 0.636. The overall cell is therefore a single-cell transcription error that the other cells contradict, and the Results sentence that repeats 43.6% inherits it. Under the routine this is reported, not counted. The implied overall is 29 (13.2%, derived).

Non-findings (listed, not counted). Each of the following misses its rounding bound by 0.005 points, which is under the 0.2-point threshold:
- Table 1, current smoking 65 (29.6): 65/220 = 29.545%.
- Table 1, EC ever user 120 (54.6): 54.545%.
- Table 1, EC nonuser 100 (45.4): 45.455%.
- Table 2, grade 4 overall 10 (4.6): 4.545%.
- Table 2, nose irritation in the past month, overall 43 (19.6): 19.545%.

The remaining 58 percentage cells reproduce at their printed precision. The two-decimal cell 74 (33.64) is 74/220 = 33.636%, which rounds to 33.64.

Discrepancies seen but not counted:
- The mMRC grade p-value. The printed value is 0.005 for the 2 by 5 grade distribution by EC group. The uncorrected Pearson chi-square gives chi2 = 14.23, df = 4, p = 0.0066. Both values are below 0.05, so the significance decision does not change. The paper does not name a test for this row beyond the general footnote, so the choice of test is unresolved.
- Text against Table 2. The Results text gives 30 (13.6%) participants with mMRC grade 3 to 4. Table 2 prints 21 at grade 3 and 10 at grade 4, which sum to 31 (14.1%). Each cell reproduces its own printed percentage. The text and the table differ by one participant. No single-cell change reconciles the text with both printed cells at their own percentages, so this is recorded here and not counted.
- Percentage convention. In the mMRC rows, the Ever-column percentages use 220 as the denominator (66 (30.0) equals 66/220). In the other Ever-column rows they use 120 (27 (22.5) equals 27/120). This is a presentation issue and is not counted.
- Test choice near the 0.05 threshold. Frequent phlegm (p = 0.041) and chest cold (p = 0.039) reproduce only with the uncorrected Pearson test. The Yates-corrected values are 0.0635 and 0.0547, and Fisher's exact values are 0.0599 and 0.0446. Chest cold would be below 0.05 under Fisher's test and above 0.05 under Yates. Frequent phlegm is above 0.05 under both alternatives. The Methods name the Pearson test, so the printed values are accepted as reproduced under the stated method.

Substantive clean checks sealed. chk-3 (chest cold, p = 0.039) recomputes to 0.0389. chk-4 (frequent phlegm, p = 0.041) recomputes to 0.0410. chk-5 (ever sound wheezy, p = 0.002) recomputes to 0.0020. chk-6 (chest illnesses, p = 0.636) recomputes to 0.6362.

Row count. I ran 65 percentage cells, 18 Table 2 outcome-row count sums, 13 two-by-two p-values, and 1 mMRC p-value. I sealed 4 checks, all clean p-value reproductions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed check failed, so no counterfactual is needed for the counted rows. For the uncounted sex row, counts of 88 and 132 out of 220 (derived) would reproduce the printed one-decimal percentages, and so would the printed counts with percentages rounded to whole percent; the paper alone does not show which applies. For the uncounted chest illness row, the printed group cells and p-value are mutually consistent, and the overall cell matches another table's cell exactly, so the derived overall is 29 (13.2%).

The reported EC-use comparisons in frequent cough, frequent phlegm, wheeze, and chest cold do not use either uncounted cell, and the sealed p-values for chest cold, frequent phlegm, wheeze and chest illnesses reproduce under the stated method.

## Falsification Checks & Alternative Explanations

Alternative test for the p-values. The four sealed p-value checks reproduce with the uncorrected Pearson chi-square test, which the Methods name. The corrected and Fisher alternatives are recorded in the discrepancy list above.

Alternative test for the mMRC row. A trend test or a Fisher-Freeman-Halton exact test could give a different value for a 2 by 5 table. Neither was computed, and the paper does not name the test for this row. The decision does not change, so the row is not counted.

Benign alternatives for the two uncounted rows. The sex row has a rounding-presentation explanation (whole-percent rounding) that the paper does not rule out. The chest illness overall cell duplicates the Table 1 never-smoker cell, and the group cells and p-value contradict it, which is the single-cell transcription case the routine excludes from findings.

## Limitations & Scope of Verdict

This verdict covers only the printed arithmetic in Table 1, Table 2, and the restated Methods and Results statements listed above. It does not evaluate the study design, the sampling frame, the generalized linear mixed models described in the Methods, the supplementary tables (Supplementary Tables 3 to 5 are referenced in the text but were not examined), or the causal reading of the associations. No raw data or analysis code were available. The two figures were not read, and no value was read from a figure image.

The verdict is REPRODUCED_CLEAN on four p-value reproductions. The two row-level discrepancies are reported and not counted; this report does not assert which printed value in either row is wrong. The verdict rests on the canonical source as retrieved on 2026-12-21.
