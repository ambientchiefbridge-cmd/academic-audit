# Audit Report: Apixaban compared to heparin/vitamin K antagonist in patients with atrial fibrillation scheduled for cardioversion: the EMANATE trial.

- Work ID: `nutr-pmc6110194`
- Track: `nutrition-epi`
- DOI: `10.1093/eurheartj/ehy148`
- PMCID: `PMC6110194`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

- `pmc_pmc6110194` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6110194&retmode=xml` (SHA-256: `0299e305df70af0a6c54bad60277b934d2bbdc5ad42926adc7b00e174078c65d`)
- `ctgov_nct02100228` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02100228` (SHA-256: `282337108d27c5f43146dcaea1a8955044800dd61c7a087c056a4c604c697786`)

The paper reports a randomized, descriptive trial of apixaban against heparin followed by a vitamin K antagonist in patients with atrial fibrillation scheduled for cardioversion. The intention-to-treat population is 1500 patients: 753 assigned to apixaban and 747 to heparin/VKA. The analysis tables are Table 1 (baseline characteristics), Table 2 (time from first dose to active cardioversion), Table 3 (efficacy and safety counts), and Tables 4 to 6 (individual event listings). The paper states that the study was descriptive, with no hypothesis testing. Table 1 and Table 2 contain the printed counts, percentages, means, standard deviations and confidence intervals used here.

## Audited Claims & Verbatim Quotes

Claim A, baseline counts (Table 1). The table prints counts and percentages for sex, race, hypertension, left ventricular ejection fraction, diabetes, first documentation of atrial fibrillation, and antithrombotic treatment within 48 hours. The verbatim table text for the first-documentation block reads: "First documentation of AF, n (%) New onset 504 (67.5) 505 (67.1)". The Number of patients row prints 747 and 753.

Claim B, time to active cardioversion (Table 2). The verbatim table text reads: "Mean (95% CI) 3.3 (2.2-4.4) 4.1 (0.8-7.4) 3.4 (2.3-4.4) 21.7 (18.3-25.0) 32.5 (29.4-35.5) 25.7 (23.2-28.2)". The heparin/VKA column prints overall mean 17.8 with subgroup means 11.5 and 40.7.

Claim C, recent atrial fibrillation. The Results text reads: "Atrial fibrillation was first detected within 3 months before entry in 1170 (78%; Table 1". Table 1 prints 504 and 505 for new onset and 82 and 81 for less than 3 months.

Claim D, difference in time to cardioversion (Table 2). The loaded-dose comparison is printed as "0.8 (2.4-3.9) P = 0.6214".

Claim E, thrombus resolution. The Results text gives resolution in 10 (56%) of the re-imaged heparin/VKA patients. The Discussion gives 52% and 58% for apixaban and heparin/VKA.

Methods quote used as the population statement for every count check: "Efficacy (stroke, SE, all-cause death) was assessed in all randomized patients, defined as the intention-to-treat population." The methods quote used for the mean checks: "The mean, standard deviation, and 95% CI of the mean were presented by treatment group, and by image guidance status within each treatment group."

## Deterministic Forensic Verification

Checks sealed: 15. Nine are REPRODUCED_CLEAN (chk-1 to chk-6 and chk-8 to chk-10). Six are FINDING_CONFIRMED (chk-7 and chk-11 to chk-15). In addition, every count and percentage in all ten Table 1 columns was recomputed by hand, and every row was compared across the treatment-arm and cardioversion-status columns.

Contingency checks (chk-1 to chk-7). Each block was run with its printed counts and the printed column totals as denominators. Percentages were computed as count divided by the column total and rounded to one decimal, with half-up rounding. Sex, race, hypertension, LVEF, diabetes and antithrombotic treatment reproduce exactly in both randomized arms. The first-documentation block (chk-7) fails on the apixaban column: its four count rows sum to 752 against the printed 753 patients. The heparin/VKA column of the same block sums to 747 and passes. The printed apixaban percentages (67.1, 10.8, 21.9, 0.1) reproduce only with a denominator of 753. Running the kernel with a denominator of 752 gives a percentage mismatch at the 'New onset' cell (505/752 = 67.154, printed 67.1). The cardioversion-status columns locate the gap. The first three rows agree with the arm totals (1009, 163 and 322), but the Not reported row gives 0 + 2 + 4 = 6 patients against 4 + 1 = 5 in the arms. An apixaban Not reported count of 2 (0.3%) would close both sums.

Weighted-mean checks (chk-8 to chk-10). Each Table 2 group was run as a two-subgroup conservation check, with the printed subgroup means, standard deviations and counts (with image guidance and without), and the printed overall mean and standard deviation. Means were treated as printed to one decimal and standard deviations to two decimals. Computed weighted means: heparin/VKA 17.757 (printed 17.8); apixaban loaded dose 3.400 (printed 3.4); apixaban non-loaded dose 25.723 (printed 25.7). Feasible pooled-SD ranges: heparin/VKA 24.647 to 24.695 (printed 24.66); loaded 8.838 to 8.850 (printed 8.84); non-loaded 19.639 to 19.674 (printed 19.65). All three pass. The heparin/VKA gap of 0.043 is inside the two half-unit allowance for one-decimal means (0.10) and is shown here so that it is not read as an exact match. These checks use raw, unadjusted, unweighted means. The sibling split of each table is image guidance, and all three sibling groups pass.

Text-to-table count (chk-11). The Results text cites Table 1 for 1170 patients. The Discussion describes the same 78% as new onset or first diagnosed within 3 months. The two matching rows give 504 + 505 + 82 + 81 = 1172, two more than the text.

Subgroup-column percentages (chk-12 and chk-13). In the first-documentation block, 22/331 = 6.647% is printed as 6.7 and 15/52 = 28.846% is printed as 28.9. In the diabetes block of the active cardioversion column, 204/1038 = 19.653% is printed as 19.6 and 834/1038 = 80.347% is printed as 80.0. One further cell, 2 (<0.1) for race Other in the active cardioversion column, is 0.19%. The contingency kernel does not accept a less-than percentage, so that cell is reported without a sealed check. All other printed Table 1 percentages reproduce at one decimal.

Interval containment (chk-14). The printed interval of 2.4 to 3.9 does not contain the printed estimate of 0.8.

Thrombus resolution (chk-15). 10/18 = 55.6%, which matches the 56% in the Results. The Discussion prints 58%, which the Results give as the share of patients re-imaged (18/31 = 58.1%).

Count-only checks by hand (not sealed). Table 1 cardioversion-type columns for heparin/VKA sum to 523 (electrical 464, pharmacological 30, electrical plus pharmacological 29) against 519 active cardioversions. For apixaban the same columns sum to 519. Footnote b and the Results text state that four patients were electrically cardioverted after spontaneous cardioversion and reversion; the excess of 4 matches that footnote. The arm to which the four belong is not stated, so this is treated as footnote-explained. The Tables 4 to 6 event listings were counted by hand against Table 3: apixaban deaths 2 (listed 2); heparin/VKA strokes 6 (listed 6) and deaths 1 (listed 1); apixaban major bleeds 3 (listed 3) and clinically relevant non-major bleeds 11 (listed 11); heparin/VKA major bleeds 6 (listed 6) and clinically relevant non-major bleeds 13 (listed 13). These listings match Table 3. They are count-only checks and are not counted as substantive.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For chk-7, the printed apixaban percentages require a denominator of 753, since 505 must round to 67.1 and only 753 does so among 752, 753 and 754. Adding one patient to any printed apixaban row changes that row's percentage. The cross-column comparison points to the Not reported row, where 2/753 would print as 0.3 rather than 0.1.

For chk-13, a denominator of 1042 would give both printed values (19.58% and 80.04%). The column prints 1038 patients, its two counts sum to 1038, and its Not reported cell is 0, so the table does not support 1042.

For chk-14, the interval was recomputed from the printed means, SDs and group sizes with a pooled t interval. The result is about -2.4 to 4.0 with P about 0.62, close to the printed 3.9 and P = 0.6214. A minus sign on the lower limit would resolve the row.

Printed, derived and figure-read values. Printed values: all counts, percentages, means, standard deviations, confidence intervals and the 1170, 930, 56% and 58% figures in the text. Derived values: the column sums (752, 1172, 924, 523), the recomputed percentages and weighted means, and the feasible pooled-SD ranges. No figure image was read for any value in this report.

Impact. The sealed defects are in baseline rows, one post hoc timing comparison and one secondary imaging statement. The paper's main comparisons are the efficacy and safety event counts in Table 3, and no defect changes a printed event count. All six are recorded as does_not_affect_headline. The two rounding misses in chk-12 are tier 3 and the rest are tier 2.

## Falsification Checks & Alternative Explanations

Alternative for chk-7: a denominator of 752 with percentages printed from that denominator. Rerun result: the 'New onset' cell prints 67.2 rather than 67.1, so this alternative is excluded by the printed percentage. Footnote review: Table 1 footnotes a and b and the abbreviation list do not describe any patient excluded from or unclassified in the first-documentation rows. The 'Not reported' rows report other values (4 for heparin/VKA and 1 for apixaban) that are already included in the sums. No footnote explains the discrepancy.

Alternative for chk-11: the text may use new onset alone. Rerun result: 1009/1500 = 67.3%, which is not the printed 78%. Summing the same rows over the cardioversion-status columns also gives 1172.

Alternative for chk-12 and chk-13: another denominator. No footnote gives one, and the counts sum to the printed column totals.

Alternative for chk-15: another denominator for resolution. Using all 31 patients with thrombus gives 10/31 = 32.3%, which is not 58%.

Alternative for chk-8 to chk-10: rounding of means and standard deviations. Rerun result: every group passes under the one-decimal mean tolerance. At two-decimal mean tolerance the heparin/VKA and non-loaded groups would fail, because their computed weighted means (17.757 and 25.723) lie 0.043 and 0.023 from the printed values. That stricter tolerance is not the printed precision, so it is not used for the sealed result.

Not sealed (reasons stated).

1. Table 2 heparin/VKA n is 518, while Table 3 prints 519 active cardioversions for heparin/VKA. Both are labelled as active cardioversion, and the paper does not state the reason for the single-patient difference. The gap is one patient in one table. It is reported here and not sealed, because no kernel mode compares these two counts from different tables, and the paper gives no label that separates the populations.
2. The Table 2 loading-dose difference is printed as "-22.3 (-24.9 to 19.7)". The interval contains the estimate, so the containment check passes. Recomputed from the printed summary statistics it is about -24.9 to -19.7, which suggests a missing minus sign. No standard error or t statistic is printed for a stricter check.
3. Table 2 reports P = 0.6214 for the apixaban loaded-dose image comparison and P < 0.0001 for the others. The printed t statistics are absent, so no nhst check binds. Not sealed.
4. The Results text says 930 (62%) patients had no anticoagulation before randomization. The Table 1 None row for antithrombotic treatment sums to 458 + 466 = 924. The two labels differ: a patient taking only an antiplatelet drug would have antithrombotic treatment but no anticoagulation. That would make the text count larger, as it is, so the counts cannot be treated as the same quantity.
5. Table 2 has 393 apixaban patients with image guidance (238 + 155), and Table 3 has 418 imaged. Table 2 is limited to patients with active cardioversion, and Table 3 is not, so the counts need not match.
6. Table 1 race row for the apixaban 'Other' category prints 0 without a percentage, so there is no printed value to reproduce. Not tested.

Other sampled text claims (stroke percentages, relative risk, confidence intervals in the Results) were not recomputed in this pass. Their event counts match Table 3 by hand, but the rate and interval statements were not run through a kernel check.

## Limitations & Scope of Verdict

The audit covers the JATS full text as cached from PMC, the TABLE blocks and the Results paragraph quoted above. The ClinicalTrials.gov record NCT02100228 was not compared against the publication in this pass. Figures were not read. No supplementary files were found. The Table 2 mean and standard deviation checks use printed precision only and are not adjusted for any covariate, which is consistent with the raw means the paper reports.

The verdict is FINDING_CONFIRMED because six checks found printed values that do not agree with each other. All six are recorded as does_not_affect_headline. The verdict does not address the trial's efficacy or safety conclusions, which rest on event counts that this audit did not test against an independent source. It also does not establish how the discrepancies arose.

Counts for the report: 15 checks sealed; 9 REPRODUCED_CLEAN; 6 FINDING_CONFIRMED.
