# Audit Report: MINDSET 2.0: feasibility of digital decision support for epilepsy self-management.

- Work ID: `psyc-pmc13642207`
- Track: `psych-behavior`
- DOI: `10.3389/fneur.2026.1913366`
- PMCID: `PMC13642207`
- Journal: Frontiers in neurology

## Target Work & Canonical Source Anchors

- `pmc_pmc13642207` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13642207&retmode=xml` (SHA-256: `a9d5016aa7129486cf3252d17aefe7d2338e88451997f36d445d54eec8235797`)

The target is a feasibility study of a digital decision-support program for epilepsy self-management. The sample is seven participants (Table 1 and Table 2 headers both read N = 7). Table 6 reports ratings from three neurologists. Precheck found six tables and one figure. No retraction, expression of concern, or prior public scrutiny was flagged, and the precheck found no linked code, supplement files, or registration numbers. The figure image was not used for any value in this report. All numbers below are either printed in the paper (printed), computed from printed counts or means (derived), or both.

## Audited Claims & Verbatim Quotes

The paper's demographic table states that the sample is N = 7 and gives counts with percentages for location, income, and employment. Table 2 gives the depression screen (NDDI-E) as a mean of 10.57 with SD 4.3 and range 6 to 15, with footnote 3 stating a maximum summed score of 24. Table 6 gives neurologist ratings on a 5-point Likert scale (footnote 2), including the row "Thorough 4 5 5 4.67 0.58". The verbatim source locators used for the sealed checks are recorded in `proof.json`. The table caption quote is "Participant demographics ( N = 7)." Table 1 rows used for the conservation checks are "Location (State) Texas 3 (42.9) Arizona 4 (57.1)" and "Income level Less than $10,000 4 (57.1) $10,000-$49,000 3 (42.9)".

## Deterministic Forensic Verification

Rows run through the kernel: 4. Rows sealed: 4. Each sealed check reproduced. In addition, all 19 rated rows of Table 6 were recomputed by hand from the three printed ratings, and every printed mean and sample SD reproduces.

1. `chk-1`, GRIM on the NDDI-E mean of 10.57 with n = 7 and integer summed scores: derived 74/7 = 10.571, which rounds to 10.57. Pass.
2. `chk-2`, GRIMMER on the neurologist row "Thorough" (mean 4.67, SD 0.58) with n = 3 and integer 1 to 5 ratings: derived mean 14/3 = 4.667 and sample SD 0.577, both rounding to the printed values. Pass.
3. `chk-3`, contingency check of the count sum and both printed percentages for Table 1 Location (3 + 4 = 7). Derived percentages 42.9 and 57.1 match the printed values. Pass.
4. `chk-4`, contingency check of the count sum and both printed percentages for Table 1 Income (4 + 3 = 7). Derived percentages 57.1 and 42.9 match the printed values. Pass.

Sibling-variable check, required before counting checks 3 and 4: every other Table 1 and Table 2 row with a count-and-percent layout was recomputed by hand from its printed counts (not run through the kernel). Failures are listed in the next section. The counts of every multi-category block that lists the whole sample (education, marital status, employment, insurance, both language blocks, and Table 2 health status) also sum to 7, so no sibling fails the sum. The sibling failures are in printed percentages only. Checks 3 and 4 cover the Location and Income rows and say nothing about the rows that fail.

Discrepancies that exceed 0.2 percentage points and were not sealed. The kernel can test a printed percentage against its count, and these rows would not pass that test at N = 7. They were not sealed as `FINDING_CONFIRMED` because they are isolated errors in descriptive cells, a transcription-level explanation is available, and no test, comparison or feasibility result in the paper uses them:
- Table 1 Ethnicity, Hispanic: printed 6 (80.0). Derived 6/7 = 85.7. No integer count out of 7 gives 80.0. The Results text also prints 80%, so the value is repeated and is not confined to one table cell; the paper does not show whether the count or the percentage is wrong. Miss: 5.7 points.
- Table 1 Language preference (reading and speaking), Only English: printed 3 (42.3). Derived 3/7 = 42.9. The four counts in that block sum to 7, so the miss is in the percentage only. Miss: 0.6 points.
- Table 2 Seizure frequency, Last 30 days: printed 3* (24.6). Derived 3/7 = 42.9. The count 3 is consistent with the printed mean of 6.33 over three participants, so the percentage is the value that does not reproduce. Miss: 18.3 points.
- Table 2 Social determinants, Financial Resource Strain: printed 2 (2.9). Derived 2/7 = 28.6. Miss: 25.7 points. The rows in that block are multi-select, so counts were not summed.
- Table 2 Social determinants, Social Isolation: printed 1 (1.43). Derived 1/7 = 14.3. Miss: 12.9 points.

Discrepancies within 0.2 percentage points, reported and not counted: Table 1 Insurance, No coverage, printed 42.7 against derived 42.86 (gap 0.16). Table 1 Marital status, Single or separated/divorced, printed 85.6 against derived 85.71 (gap 0.11). Table 2 Health status, Good, printed 57.2 against derived 57.14 (gap 0.06).

Printed-truncation item, not counted: the Table 2 missed-medication mean is printed as 0.16 with SD 0.4 and range 0 to 1. One missed day among six respondents gives 0.167 and SD 0.408; among seven it gives 0.143. The printed mean fits six respondents with truncation, and the number of respondents for that row is not stated.

Precheck lead not counted: GRIM on the Table 2 Safety score (mean 4.27, SD 0.76, n = 7). A single integer item cannot give that mean at n = 7, so the lead is real under that assumption. The paper describes each domain score as a mean of item scores per participant, and the item count per domain is not stated in the text I read. With a 9-item average, 269/63 = 4.270 reproduces. Because a benign alternative passes, the lead is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Hispanic row, the printed 80.0 would require a denominator and count pair such as 4 of 5. Under the printed denominator of 7, the nearest reproducible values are 71.4 (5/7) and 85.7 (6/7), so the printed count of 6 implies 85.7 and not 80.0. For the Only English row, the printed 42.3 would require a denominator of about 7.09, which is not an integer. For the Social Isolation row, the printed 1.43 equals 14.3 with the decimal point moved one place, which is consistent with a typographical error in the percentage column only. The Financial Resource Strain value has the same pattern: 28.57 with the decimal point moved one place is 2.857, which rounds to the printed 2.9.

Rounding bounds used: a printed 42.9 has a bound of 42.85 to 42.95, which contains 3/7 = 42.857. A printed 57.1 has a bound of 57.05 to 57.15, which contains 4/7 = 57.143. A printed 10.57 has a bound of 10.565 to 10.575, which contains 74/7 = 10.571. A printed 4.67 has a bound of 4.665 to 4.675, which contains 14/3 = 4.667. Bounds were computed, not asserted.

## Falsification Checks & Alternative Explanations

For the NDDI-E mean, the alternative of a non-integer score would remove the GRIM test, but the table footnote states a maximum score of 24 and the Methods describe a six-item, 4-point scale with scores from 6 to 24, which supports integer values. For the Table 6 row, the alternative of a different denominator is ruled out by the footnote stating one neurologist did not respond, so the denominator is 3. For the Table 1 denominators, the alternative of a missing response removing one participant from a row would change the denominator to 6, which would not reproduce the printed 42.9 and 57.1 values, so the denominator of 7 is the one that reproduces.

For the discrepant percentages above 0.2 points, the alternative of a different denominator was tested for each row. Computed by hand: the Hispanic count of 6 gives 100.0, 85.7, or 75.0 under denominators 6, 7, or 8, and none of these is 80.0. The Only English count of 3 gives 50.0, 42.9, or 37.5 under the same denominators, and none is 42.3. The Last 30 days count of 3 gives the same three values, and none is 24.6. No alternative denominator therefore explains these rows. The remaining explanation is a transcription or editing error, which the printed values alone cannot confirm. That is why the rows are listed as unresolved discrepancies and not as a finding. For the GRIM lead on the Safety score, the alternative of a per-participant item average was tested only for the 9-item case, and the paper's item count was not read from the text.

## Limitations & Scope of Verdict

The verdict covers the four sealed checks only. It does not certify the percentages in Table 1 or Table 2, several of which do not reproduce from their own counts as listed above. The sample is seven participants and three clinicians, so the arithmetic tests have low power, and passing them shows internal consistency, not validity of the instrument or of the program. The QoLIE-31 overall quality-of-life mean of 88.57 (SD 14.6) with n = 7 was not tested, because the paper does not state the score transformation for that single item. The QoLIE-10 mean of 1.95 was not tested for the same reason and because its denominator is not stated. No supplement or registry record was available for this paper. No figure values were used. This report makes no statement about the intent of any author.
