# Audit Report: Co-occurrence of chronic pain and anxiety/depression symptoms in U.S. adults: prevalence, functional impacts, and opportunities.

- Work ID: `psyc-pmc10859853`
- Track: `psych-behavior`
- DOI: `10.1097/j.pain.0000000000003056`
- PMCID: `PMC10859853`
- Journal: Pain

## Target Work & Canonical Source Anchors

- `pmc_pmc10859853` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10859853&retmode=xml` (SHA-256 as recorded in the source snapshot)

The paper analyses the 2019 National Health Interview Survey (31,997 sample adults, representing an estimated 244.6 million US adults). It estimates the prevalence of chronic pain alone, anxiety and/or depression symptoms alone, and co-occurrence, and it gives contingent prevalences in Table 2 (anxiety/depression given chronic pain) and Table 3 (chronic pain given anxiety/depression). Table 1 gives unweighted counts (n), weighted national estimates in millions (N) and percentages of the population. Table 2 and Table 3 give the same quantities split by chronic pain impact. Supplemental Table 2 is cited for functional limitations and is not present in the cached source.

## Audited Claims & Verbatim Quotes

Claims checked in the three tables and in the Results text:

1. Table 2, which counts respondents with A/D symptoms. Chronic pain row: n = 1599, with lower-impact chronic pain n = 616 and high-impact chronic pain n = 989. The Methods state that "Respondents coded as having chronic pain were additionally coded as either having or not having high-impact chronic pain", so the two impact rows are complementary within that group.
2. Table 3, no anxiety/depression symptoms, any chronic pain: N = 38.0 with printed 95% CI "3.6, 4.0" and a percentage of 17.1%.
3. Table 3, anxiety/depression symptoms row: n = 1599, with depression only n = 503, anxiety only n = 255 and depression and anxiety n = 829.
4. The missing-data footnote in the Methods: "The NHIS 2019 adult data set includes 787 missing observations (responses of “refused,” “not ascertained,” and “don't know,” 2.5% of data); these observations were excluded from pain and A/D prevalence calculations."
5. Results text on weighted figures (for example 162.1 million adults without A/D symptoms; 19.8% of adults with chronic pain and without A/D symptoms experiencing high-impact pain; 12.0 million respondents with both anxiety and depression, of whom 6.3 million (61.3%) have chronic pain).

## Deterministic Forensic Verification

Precheck reported tables=3, figures=2, nhst_scanned=0, and the leads scan listed no count/percentage or estimate-versus-CI leads. All three tables were opened and read in full, and the Results, Methods, Discussion and figure text were searched for p values, test statistics, counts and percentages. Statistical tests in the paper are Rao-Scott chi-square tests and two-sample t-tests with printed p values but without printed statistics or degrees of freedom, so they are not recomputable from the text.

Checks run and sealed:

- `chk-cp-impact-split-exceeds-cp-total` (contingency, margin check). The unweighted lower-impact and high-impact rows, 616 and 989, sum to 1605 (derived). The printed total for respondents with chronic pain and A/D symptoms is 1599. The two impact rows are complementary under the Methods coding, so they cannot sum above their total. Result: CONTINGENCY_MARGIN_IMPOSSIBILITY, sealed as a finding. Weighted values reconcile (4.8 + 7.2 = 12.0, derived, equal to the printed weighted total).
- `chk-ad-cp-no-ad-high-impact-ci` (CI containment). The printed estimate 38.0 million lies outside its printed 95% interval 3.6 to 4.0 million (containment test, derived). Result: REGRESSION_CI_STAT_IMPOSSIBILITY, sealed as a finding. The same row's 17.1% and the text figure of 38.0 million are consistent with an interval near 36 to 40 million, so the interval appears to be misprinted.

- `chk-no-ad-population-162-1` (partition total). The text gives 162.1 million adults without A/D symptoms. Table 1 gives 184.1 million with neither condition and 38.1 million with chronic pain only, which add to 222.2 million (derived), and the Discussion calls the four Table 1 groups mutually exclusive and exhaustive. Result: CLAIM_CONSISTENCY_MISMATCH, sealed as a finding. The sentence's own figures, 38.0 million and 17.1%, also imply about 222 million (38.0 / 0.171, derived); 38.0 of 162.1 would be 23.4%.

Rows run: 3 sealed checks, 3 failing the printed arithmetic (findings), 0 passing. Substantive checks that reproduce within rounding were also computed by hand and are listed below as passing.

Passing by hand, within rounding (derived): Table 1 weighted counts sum to 243.8 million and the percentages reproduce (75.5%, 15.6%, 3.9%, 4.9%). The headline 8.8% (21.6 / 244.6 = 8.83%) reproduces. 23.9% (12.0 / 50.1 = 23.95%), 33.4% (7.2 / 21.6 = 33.3%), 39.5% (7.2 / 18.2 = 39.6%), 15.0% (4.8 / 31.8 = 15.1%) and 60.1% (7.2 / 12.0 = 60.0%) lie inside the rounding bounds of their rounded inputs. The unweighted Table 1 counts, 22,886 + 5,559 + 1,166 + 1,599 = 31,210, equal 31,997 minus the 787 excluded observations.

Not sealed, with reasons:

- Table 3, anxiety/depression row: 503 + 255 + 829 = 1587 (derived), 12 below the printed row total of 1599. The paper does not state that the three subgroups are exhaustive, and a respondent with incomplete scale scores could fall outside them. Not sealed.
- Text, 19.8% of adults with chronic pain and without A/D symptoms experiencing high-impact pain: Table 3 gives 11.0 million (high-impact) out of 38.0 million (derived 28.9%). The printed value does not reproduce. Unsealed because the only comparator is a quotient of two weighted estimates, and the kernel's percentage test takes integer counts only.
- Text, 12.0 million respondents with both anxiety and depression, 6.3 million (61.3%): 6.3 / 12.0 = 52.5% (derived). The printed 61.3% implies a denominator of about 10.3 million (derived), consistent with the row values 6.6 and 4.6 million for the single-symptom groups summing to about 21.6 million. The 12.0 million is also the printed figure for co-occurring chronic pain and A/D symptoms, so it may have been carried over. Unsealed for the same reason: no total for this group is printed, and the kernel's percentage test takes integer counts only.
- Text, 38.1 million (chronic pain without A/D, Results) against Table 3's 38.0 million: the two printed values differ by 0.1, which equals the sum of the two half-units of the one-decimal rounding, so this is inside tolerance and not a finding.
- Text, 244.6 million (Methods population) against Table 1's weighted sum of 243.8 million (derived): the difference of 0.8 million is consistent with the excluded missing observations, which the Methods state were excluded from the prevalence calculations. Not sealed as a finding.
- Table 2 footnote, "Pop. % = national prevalence as a proportion of the US adult general population": the Table 2 percentages are proportions of the subgroup (for example 23.9% = 12.0 / 50.1), not of the general population. This is a definitional description issue, not a numerical finding.
- Rao-Scott chi-square p values and two-sample t-test p values for the mean workdays and functional comparisons: the statistics and degrees of freedom are not printed, so these cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the first finding, the unweighted impact rows would have to total 1599 for the printed values to be consistent. Their printed sum is 1605 (derived), so the gap is 6 respondents, about 0.4% of the row. Three alternatives were considered. First, a missing impact response would lower the impact rows, which cannot close a gap in that direction. Second, a different base for the impact rows would need the paper to print one, and it does not. Third, a one-digit misprint in an impact row (610 for 616, or 983 for 989) would close the gap. That is plausible, because 1599 is printed in all three tables, but it is an inference. The finding is a printed-value inconsistency of 6 respondents.

For the second finding, the interval would contain 38.0 only if its limits were near 36 and 40 million. The printed limits, 3.6 and 4.0, lie 34.4 and 34.0 million below the estimate, respectively (derived). A typographic omission of the leading digit is consistent with the row's 17.1% and the text's 38.0 million, but that reading is an inference, not a printed value.

For the third finding, a denominator of 222.2 million would make both percentages in the sentence correct: 38.0 million is 17.1% and 11.0 million is 5.0% of it. The printed 162.1 million gives 23.4% and 6.8% (derived).

Printed, derived and figure-read values. Printed values are 616, 989, 1599, 38.0, 38.1, 184.1, 162.1, 11.0, 3.6, 4.0, 17.1%, 787 and 31,997. Derived values are 1605, 1587, 1605 minus 1599 (6), 243.8, 222.2, 38.0 / 0.171, 6.6 and 4.6, the rounding bounds and the interval gaps. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

For the chronic pain split, the alternative readings were: (1) the impact categories overlap, so that a respondent could appear in both rows; (2) the chronic pain total of 1599 is a misprint; (3) the impact rows use a different denominator. Reading (1) is excluded by the Methods statement that each chronic pain respondent is coded as having or not having high-impact pain, and by the weighted rows summing exactly to the printed total. Reading (2) is a printed discrepancy, not an explanation; the check reports the printed values. Reading (3) is not stated in the paper.

For the interval, the alternatives were a misprint of the interval limits and an error in the estimate. The same row's percentage (17.1%) and the text's 38.0 million are mutually consistent, which points to the interval limits rather than the estimate. The footnotes give no alternative scale for the cell. The methods state that estimates used the survey's weighting and stratification. Neither reading is confirmed by the paper.

For the 162.1 million figure, rounding allows at most 0.15 million and the gap is 60.1 million. Excluded missing responses were removed from all the prevalence calculations, so they do not create a separate base. The same addition reproduces the text's other two denominators, 50.1 million (38.1 + 12.0) and 21.6 million (9.6 + 12.0).

The remaining statements that could not be sealed are listed above with their reasons. The 19.8% figure and the 12.0 million base in the anxiety-and-depression sentence are inconsistent with the printed table values. No kernel check can test a percentage of two weighted estimates in millions, so they are reported here as unsealed discrepancies.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on three sealed checks, all of which have headline impact assessed as not affecting the headline prevalence figures (4.9%, about 12.0 million, 23.9%, 17.1%, 55.6%). The headline weighted estimates were not tested beyond the rounding checks listed above, because the survey weights are not printed and the kernel cannot bind weighted estimates to integer counts. The supplemental tables and the NHIS public-use data file were not downloaded or retrieved for this audit. The values checked are those in the cached full-text XML. The verdict makes no statement about the survey methodology, the PHQ-8 and GAD-7 cut-offs, or the interpretation of the functional outcomes.
