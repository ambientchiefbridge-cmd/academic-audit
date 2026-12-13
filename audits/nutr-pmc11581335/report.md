# Audit Report: Association of tobacco purchasing behaviors with tobacco use by user groups during the COVID-19 pandemic: A mixed methods analysis.

- Work ID: `nutr-pmc11581335`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0313566`
- PMCID: `PMC11581335`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc11581335` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11581335&retmode=xml` (SHA-256: `bab32ba19890572c6c510cd1ce99d4428e0dc24a4b91782c54a86edb5e233a01`)

The target is a 2024 mixed-methods study of tobacco purchasing behavior during the COVID-19 pandemic, with a survey component and a focus-group component. The survey tables report weighted percentages alongside unweighted counts, with a total sample of 1,460 respondents across exclusive e-cigarette users (N = 237), dual users (N = 143) and exclusive smokers (N = 1,080). Adjusted odds ratios appear in Tables 2 through 5. Table 6 describes the focus-group participants (N = 61) in three user groups: current exclusive smokers (16), transitioning smokers and e-cigarette users (23), and current e-cigarette users (22). Table 7 lists qualitative themes with quotations. The article prints seven tables and no figures were read for any value.

The bundle track is `nutrition-epi`, which matches the article's epidemiology framing. The scaffold review timeline fields are null and were not used.

## Audited Claims & Verbatim Quotes

Claim one is the test statement printed under Table 6: "† Pearson Chi-Square test used to compute P values for Age group, Gender, Race, Education, and Household Income." Every P value in Table 6 is attributed to this test. The chi-square checks below depend on that attribution.

Claim two is the set of Table 6 counts and printed P values. The rows used as source locators are "Sex Male 1 (6.3) 13 (56.5) 10 (45.5) 24 (39.3) .005" for sex, "Age group 21-29 0 4 (17.4) 7 (31.8) 11 (18) .182" for age, "Race NH, White 11 (68.8) 13 (56.5) 13 (59.1) 37 (60.7) .518" for race, "Education Less than High School 1 (6.3) 0 0 1 (1.6) .546" for education, and "Household Income Under $25K 1 (6.3) 2 (8.7) 0 3 (4.9) .094" for household income.

Claim three is the set of adjusted odds ratios with confidence intervals in Tables 4 and 5. The rows used are "8.21 (2.53, 26.62)" for increased purchasing frequency in Table 4, "2.54 (1.57, 4.10)" for more packs per store visit in Table 5, and "29.35 (17.45, 49.36)" for fewer cigarettes than normal in Table 5. The Table 5 footnote states the adjustment set, quoted in the falsification section.

## Deterministic Forensic Verification

Eight checks were run. Five were contingency checks on Table 6 and three were log-scale ratio midpoint checks on adjusted odds ratios.

Table 6 contingency results (printed P values compared with the Pearson chi-square computed from the printed counts, with P rounded to three decimals):
- Sex (2 by 3): chi-square 10.531, 2 degrees of freedom, P = 0.0052 (derived). Consistent with the printed 0.005. REPRODUCED_CLEAN.
- Education (5 by 3): chi-square 6.911, 8 degrees of freedom, P = 0.546 (derived). Consistent with the printed 0.546. REPRODUCED_CLEAN.
- Household income (7 by 3): chi-square 18.796, 12 degrees of freedom, P = 0.094 (derived). Consistent with the printed 0.094. REPRODUCED_CLEAN.
- Age group (3 by 3), not counted: chi-square 7.829, 4 degrees of freedom, P = 0.098 (derived). The printed P is 0.182.
- Race (3 by 3), not counted: chi-square 2.968, 4 degrees of freedom, P = 0.563 (derived). The printed P is 0.518.

The age and race P values are both non-significant at 0.05, both as printed and as recomputed, so no significance decision changes. The disagreement is in the magnitude of the P value only.

Adjusted odds ratio midpoint results (geometric midpoint of the printed interval, compared with the printed ratio after endpoint rounding):
- 8.21 (2.53, 26.62): midpoint 8.2066 (derived), rounding range 8.1977 to 8.2155. REPRODUCED_CLEAN.
- 2.54 (1.57, 4.10): midpoint 2.5371 (derived), rounding range 2.5315 to 2.5427. REPRODUCED_CLEAN.
- 29.35 (17.45, 49.36): midpoint 29.3485 (derived), rounding range 29.3428 to 29.3541. REPRODUCED_CLEAN.

The printed counts in Table 6 are internally consistent. Each group total equals the sum of its column counts, and each row total equals the sum of its counts. Every printed column percentage for the age and race rows equals its count divided by the column total, rounded half up. This was computed for all cells and is derived.

The overall verdict is REPRODUCED_CLEAN, resting on the three reproduced chi-square P values and the three adjusted odds ratio midpoints. The age and race P values are reported as observations and not counted, because the tables are sparse and a different test than the footnote names cannot be excluded from the printed text. No missing-data footnote is printed for Table 6.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed counts to the Pearson statistic and the P value. For the age table, a P value of 0.182 on 4 degrees of freedom corresponds to a chi-square of about 6.24 (derived). The counts give 7.83 (derived). For the race table, 0.518 corresponds to a chi-square of about 3.24 (derived), against 2.97 from the counts (derived).

Other tests were run on the same counts to test sensitivity to the choice of test. A likelihood-ratio G test gives P = 0.038 for age and P = 0.577 for race (derived). A permutation test of the chi-square statistic with 40,000 random relabelings gives P = 0.094 for age and P = 0.589 for race (derived; Monte Carlo error is about 0.0015). No test on these counts reproduces the printed 0.182 or 0.518, so the disagreement does not depend on the choice between Pearson, G and permutation tests.

Sensitivity to rounding was also checked. The printed counts are integers, so no rounding applies to them. The printed percentages carry one decimal, and the percentage check above is consistent with that rounding.

## Falsification Checks & Alternative Explanations

The methods quote for the clean chi-square checks is the Table 6 footnote naming the Pearson test. The adjusted odds ratio checks cite the Table 5 footnote: "¶ Adjusted for all other cigarette purchasing behaviors, nicotine addiction, smoking behavioral group, age, gender, race, household income, state of residence, and employment status."

For the two uncounted P values, three alternative explanations were considered. First, a transcription error in one or more printed counts could produce the disagreement. This is limited by the observation that every printed column percentage matches the printed counts, so an error would have to appear in both the count and the percentage. Second, the printed P values may come from a different test than the footnote names, such as an exact test or a test that accounts for the small expected counts. Three of nine cells in the age table and four of nine cells in the race table have expected counts below 5, so the chi-square approximation is weak. The permutation test does not reproduce the printed values, and an exact Fisher-Freeman-Halton test was not computed, so this explanation is not excluded. Third, the printed P values may come from a different analysis sample or a weighted analysis. The footnote describes Table 6 as unweighted counts with a Pearson test, so a weighted analysis is not indicated, but the text does not state that explicitly.

No explanation was confirmed or excluded from the text of the article, so the two P values are not counted as defects.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on three Table 6 chi-square P values that reproduce from the printed counts and three adjusted odds ratio intervals whose midpoints reproduce the printed ratios. Two printed P values, for age group and race in Table 6, do not match the Pearson chi-square that the footnote names and are reported as uncounted observations.

Not counted, and listed for the reader: (1) the Table 6 footnote reads "Row percentages," while the printed percentages equal each count divided by its column total; (2) in Table 5, the entry "1.05 (0.50, 2.20" lacks a closing parenthesis; (3) the Table 1 weighted Rao-Scott P values cannot be recomputed from unweighted counts because the survey weights are not printed; (4) the Table 2 and Table 3 weighted percentages were not recomputed because the weights are not printed, and the Table 3 footnote gives a denominator of 1,222 for one row, which was not otherwise tested.

Scope: only the printed tables and text in the cached JATS XML were used. Survey weights, the survey dataset and the qualitative transcripts were not available, so no weighted quantity was checked. Derived values are computed from printed numbers only, and rounding ranges are reported as computed bounds. The check of the age and race P values covers chi-square, G and permutation variants and does not establish which analysis produced the printed values.
