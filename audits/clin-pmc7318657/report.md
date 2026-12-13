# Audit Report: Semaglutide 2.4 mg for the Treatment of Obesity: Key Elements of the STEP Trials 1 to 5.

- Work ID: `clin-pmc7318657`
- Track: `clinical-trials`
- DOI: `10.1002/oby.22794`
- PMCID: `PMC7318657`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc7318657` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7318657&retmode=xml` (SHA-256: `7389644484e02ee82944f10e3c179ab5a4dc99992baebe4dff00b8852f3a80ed`)

The target is the 2020 review article "Semaglutide 2.4 mg for the Treatment of Obesity: Key Elements of the STEP Trials 1 to 5" in the journal Obesity (Silver Spring), DOI 10.1002/oby.22794, PMCID PMC7318657. The canonical source is the PMC JATS XML record listed above, cached at audit time. The article describes the design of five phase 3 trials of semaglutide 2.4 mg once weekly against placebo: STEP 1 (weight management), STEP 2 (weight management in type 2 diabetes), STEP 3 (weight management with intensive behavioral therapy), STEP 4 (sustained weight management) and STEP 5 (long-term weight management). It is a design overview. The text states that results were not yet available and would follow in 2020 and 2021, so the article reports no efficacy outcomes.

The recomputable content is limited to Table 1 (participants enrolled per trial) and Table 3 (baseline sex and race counts and percentages). Table 1 prints enrollment of 1,961, 1,210, 611, 902 and 304 participants. Their sum is 4,988 (derived), which is consistent with the abstract phrase "~5,000 participants". The article lists ten NCT registry identifiers. Registry records were not compared against the article in this audit.

## Audited Claims & Verbatim Quotes

Two groups of printed values were audited. The first is the sex row of Table 3, with counts and percentages for each trial. The sex row begins with the label "Female", and its STEP 1 female cell reads "1,453 (74.1)". The second is the race block of Table 3, where the White row for STEP 1 reads "White 1,472 (77.2)". The baseline definition, stated in the table footnote, is quoted as "Baseline was defined as randomization for WM", and it was used as the methods quote for both checks.

The audited claims are that the printed sex and race counts sum to the printed trial totals, and that the printed percentages agree with those counts under one-decimal rounding. Ethnicity counts were not used as a check because the Hispanic or Latino and not-reported rows do not form a complete partition in the printed table.

## Deterministic Forensic Verification

Check chk-1 is a contingency check on the sex row. The table has five trial rows and two columns (female, male). The printed row totals 1,961, 1,210, 611, 902 and 304 equal the sums of the printed counts, so the margins are consistent. Nine printed percentages (five female, four male) were supplied to the check with the trial totals as denominators, and all nine reproduce at one-decimal rounding. The STEP 5 male percentage was not supplied. Its printed value is 22.3, while 68 of 304 is 22.37 (derived). That value lies 0.02 point outside the rounding interval [22.25, 22.35), so it is recorded in the discrepancy list below and is left out of the check's percentage list. The check result is REPRODUCED_CLEAN for the margins and the nine supplied percentages.

Check chk-2 is a contingency check on the race block. The table has five trial rows and six race columns. The printed category counts sum to 1,906 for STEP 1, 1,210 for STEP 2, 611 for STEP 3, 902 for STEP 4 and 304 for STEP 5 (all derived). Thirty printed percentages were supplied with the row sums as denominators. All thirty reproduce at one-decimal rounding, including the three printed zero cells. The check result is REPRODUCED_CLEAN.

All counts and percentages in the two checks are printed in Table 3. The row sums, the rounding intervals and the recomputed percentages are derived by this audit. No figure values were read, since the audit used no figure images.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sensitivity question concerns the STEP 1 race block. Its printed category counts sum to 1,906 (derived), while the printed enrollment for the same trial is 1,961 (Table 1). The printed White percentage of 77.2 reproduces only with a denominator of 1,906 or 1,907 (derived from the rounding interval [77.15, 77.25)). With the enrollment denominator of 1,961, the White share would be 75.1 (exact 75.06, derived), a difference of 2.1 points from the printed value. The 1,906 denominator reproduces every STEP 1 race percentage.

The gap is 55 participants (1,961 minus 1,906, derived). Table 3 prints a "Not reported" row of 55 for ethnicity in STEP 1, but it prints no not-reported row for race. The printed table does not state which denominator the race percentages use, and the audit cannot determine whether the two groups of 55 overlap. The value that would reproduce the printed race percentages is therefore the sum of the printed race categories, 1,906, and not the enrollment count.

For the sex row, the enrollment denominator of 1,961 reproduces the STEP 1 percentages (female 74.1, male 25.9; derived exact values 74.10 and 25.90), so the sex row and the race row use different denominators within STEP 1. In the other four trials the race category sums equal the enrollment counts, and no denominator question arises.

## Falsification Checks & Alternative Explanations

The methods quote used for both checks is the footnote sentence beginning "Baseline was defined as randomization for WM". It establishes that the baseline counts correspond to randomized participants for STEP 1, which is consistent with the enrollment denominator used for the sex row. It does not state how missing race was handled.

Three benign explanations for the STEP 1 race denominator were considered. First, participants with no reported race may have been removed from the race percentages without a footnote, which would produce the 1,906 denominator. Second, the race categories may have been tabulated from a self-report field with a different completion rate than the enrollment record. Third, the printed race counts may contain a transcription difference in one cell. The first explanation reproduces every printed STEP 1 race percentage at one-decimal rounding, so it is the explanation most consistent with the printed values. The article provides no text that confirms or rules it out, and the two other explanations cannot be separated from the printed table alone.

The STEP 5 male percentage is a second discrepancy with a possible benign explanation: a rounding or transcription difference of 0.02 point. It is below the 0.2 point threshold that the runbook uses to separate discrepancies from findings, so it is not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to chk-1 and chk-2, which test the sex and race blocks of Table 3 and the margins of those blocks. It does not cover the age, BMI, waist circumference, laboratory values, blood pressure or eGFR rows of Table 3, because those are printed as means with standard deviations or as geometric means with coefficients of variation, and their underlying distributions cannot be recomputed from the printed summaries. It does not cover Table 2 (eligibility criteria), and it does not compare the ten NCT registry records against the article text. The article contains no p-values, so no significance test was checked. The supplementary material, if any, was not examined.

Discrepancies recorded but not counted: (1) the STEP 5 male percentage, printed 22.3, against an exact value of 22.37 (derived), a miss of 0.02 point; (2) the STEP 1 race denominator, which is 1,906 in the printed categories against 1,961 enrolled, a difference that disappears under the 1,906 denominator, which the article does not disclose. Neither item changes the verdict, and neither is listed as a check.

Every number in this report is printed in Table 1 or Table 3, or was computed by this audit from those printed values. Sums, row totals, exact percentages and rounding intervals are derived. No value was read from a figure image.
