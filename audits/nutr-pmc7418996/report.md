# Audit Report: Development and validation of a model for individualized prediction of hospitalization risk in 4,536 patients with COVID-19.

- Work ID: `nutr-pmc7418996`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0237419`
- PMCID: `PMC7418996`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7418996` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7418996&retmode=xml` (SHA-256: `2cde0c74fe68f061589d13da96459a675a95da0b5d7ef918b61a5650771dc585`)
- Supplementary material: not downloaded. The cached source is the article XML only, and it also contains a block of editorial and review correspondence that is not part of the article; that block was not audited.

The article is a retrospective cohort of 4,536 patients who tested positive for SARS-CoV-2 between March 8 and June 5, 2020, at one health system. The development cohort (tested before May 1) has 2,852 patients, of whom 582 were hospitalized. The validation cohort (tested May 1 to June 5) has 1,684 patients, of whom 376 were hospitalized. The article reports 958 hospitalized in total (21.1%). Table 1 compares characteristics by outcome in each cohort; Table 2 reports sensitivity, specificity, positive predictive value and negative predictive value of the model in the validation cohort at five risk cutoffs.

## Audited Claims & Verbatim Quotes

The audit covered the cohort counts in the Abstract and Results, the race, ethnicity and smoking blocks of Table 1, the binary symptom, comorbidity, vaccination and medication rows of Table 1, the c-statistic stated in the Discussion and the Conclusions, the sensitivity-analysis group sizes and their percentage, and the four metrics in Table 2.

The two sealed discrepancies are these. The Conclusions state that the model has an excellent predictive performance with a "c-statistic of 0.926", while the Discussion (section "How well does this nomogram perform?") states that the model's concordance index "is excellent (c-statistic = 0.900)". The Results and the Abstract print the same 0.900 as the area under the curve in the development cohort. The Sensitivity analysis states that "237 patients, 5.4%" were in inappropriate initial management, out of the 4,536 patients described in the Results.

The Results state the three sensitivity-analysis groups as 750 hospitalized with a stay over 24 hours, 3,549 not hospitalized, and 237 in inappropriate initial management, with the 4,536 total stated at the start of the Results. The Methods state that all COVID-positive patients in the period were included in model development and validation.

## Deterministic Forensic Verification

Eight checks were run and all eight were sealed. Six are contingency checks on the race, ethnicity and smoking blocks of Table 1, one for each block in each cohort. Each of these six verifies that the printed counts sum to the printed cohort column totals (2,270 and 582 in development; 1,308 and 376 in validation), that every printed row percentage equals its count divided by the row total at the printed precision, and that the uncorrected chi-square p value is below 0.001. The six checks returned REPRODUCED_CLEAN. The chi-square statistics were 87.19 (race, development), 70.74 (race, validation), 122.34 (ethnicity, development), 75.57 (ethnicity, validation), 53.30 (smoking, development) and 38.70 (smoking, validation), with p values below 0.001 in every case. All 44 printed percentages in these blocks were recomputed by hand and reproduce at the printed precision.

Two checks are findings. The first is a claim-consistency comparison of the Conclusions value 0.926 against the Discussion value 0.900. Both sentences give the same quantity, and neither states a cohort. The comparison fails with a gap of 0.026, which is 26 times the sum of the two half-units at three decimals (0.001). The kernel returned CLAIM_CONSISTENCY_MISMATCH. The second is a one-row contingency check on the three sensitivity-analysis groups (750, 3,549 and 237). Their sum, 4,536, equals the printed total. The printed 5.4% does not reproduce: 237 divided by 4,536 is 5.2255%, which rounds to 5.2. The kernel returned CONTINGENCY_MARGIN_IMPOSSIBILITY.

Several further items were computed by hand and not sealed. The 33 binary rows of Table 1 each give a development and a validation p value, 66 in total. Each was recomputed as a Yates-corrected 2 x 2 test with the "No" counts derived as cohort total minus "Yes" count. All 66 reproduce at the printed precision. Rows whose printed p sits near the 0.05 threshold are the validation male-sex row (printed 0.049; Yates 0.0486, uncorrected 0.0423), the validation family-member row (0.021) and the validation diarrhea row (0.022); each reproduces and each is below 0.05 under the Yates test. They are not sealed because the "No" cells are not printed, so no kernel input can be bound to them.

In Table 2, the 10%, 50%, 70% and 90% cutoffs each have a single integer two-by-two table consistent with the printed sensitivity, specificity, PPV and NPV, given 376 hospitalized and 1,308 not hospitalized in the validation cohort. At the 30% cutoff the printed values are sensitivity 0.519, specificity 0.918 and PPV 0.646, which fix the counts at 195 true positives, 181 false negatives, 107 false positives and 1,201 true negatives. The implied NPV is 1,201 divided by 1,382, which is 0.869. The printed NPV is 0.896, which is the same three digits in a different order. No kernel binds derived cell counts, so this row is listed here and not sealed.

The text values for the sex split (male share of 56.9% among hospitalized and 48.3% among non-hospitalized) and for the race split (36.2% of hospitalized and 21% of non-hospitalized) are column shares that the table does not print. From the printed counts, 505 of 958 hospitalized patients (52.7%) and 1,605 of 3,578 non-hospitalized patients (44.9%) are male, and 412 of 958 hospitalized (43.0%) and 920 of 3,578 non-hospitalized (25.7%) are Black. These are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the c-statistic, the two printed values are 0.926 (Conclusions) and 0.900 (Discussion, Results and Abstract). The half-unit at three decimals is 0.0005, so the two printed values agree only if their true values lie within 0.001 of each other. The gap is 0.026. The Abstract gives 0.900 as the development-cohort area under the curve and 0.813 with interval (0.786, 0.839) for the validation cohort. Neither value equals 0.926.

For the sensitivity-analysis percentage, the printed 5.4% carries a rounding range of 5.35% to 5.45%. Given 237 of 4,536, the exact value is 5.2255%, which lies 0.12 percentage points below that range. The count that the printed 5.4% implies is 0.054 times 4,536, which is 244.9, or 245 when rounded to a whole patient. The difference from the printed count is 8. Denominators that would reproduce 5.4% must lie between 4,349 and 4,429. The only totals the paper prints or implies are 4,536 (the cohort), 4,507 (958 hospitalized plus 3,549 not hospitalized, giving 5.3%) and 4,299 (750 plus 3,549, giving 5.5%). None lies in the required range.

For the Table 2 row at 30%, the counterfactual value of NPV is the one that the printed sensitivity, specificity and PPV imply, which is 0.869. The printed 0.896 would require a true negative count of about 1,559, which exceeds the 1,308 patients who were not hospitalized in the validation cohort.

## Falsification Checks & Alternative Explanations

For the c-statistic discrepancy, the first alternative is that the two sentences describe different cohorts or models. The paper names no other cohort, model or correction for 0.926. The second alternative is that the Conclusions value comes from an optimism-corrected bootstrap or a different predictor set. The paper does not state either, and no table prints 0.926. The third alternative is a typographical slip in one sentence. This cannot be decided from the source, so the discrepancy is sealed as a text inconsistency with the two values left as printed.

For the sensitivity-analysis percentage, the alternatives are a different denominator, a different subset, or an excluded group. The denominator alternatives are listed in the counterfactual section and none reproduces 5.4%. The Limitations paragraph repeats the figure as "5.4% of the total cohort in our series", which names the full cohort as the denominator. Excluded groups are ruled out by the Methods, which state that all COVID-positive patients in the period were included. The sensitivity analysis is a sentence, not a table, so no table footnote applies. No missing-data footnote is printed for the groups.

For the block checks, the choice of test matters. The uncorrected Pearson chi-square was used because it is the test the Methods name for categorical variables ("categorical variables were compared using the Chi-square test"). The printed p values are below 0.001 under that test, so the choice does not change any decision. For the binary rows, the printed p values match the Yates-corrected test and not the uncorrected one in the cases where they differ, so the binary rows are described above as Yates-corrected and are not sealed.

For the 30% row of Table 2, the alternatives are a different cohort, a different outcome window, or a different negative predictive value definition. Using the development totals (582 hospitalized and 2,270 not hospitalized), every integer pair that reproduces the printed sensitivity and specificity (302 true positives; 2,083 to 2,085 true negatives) gives NPV 0.882, which also does not reproduce 0.896. The paper names the validation cohort for Table 2, so this alternative is not the stated analysis.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. The two sealed findings are text-level discrepancies. Neither changes the paper's stated conclusion that the model discriminates well, since 0.900 and 0.926 are both described as excellent and the Abstract reports the validation value 0.813 alongside the development value. The headline impact is recorded as does_not_affect_headline for both.

The audit did not examine the model itself, its coefficients, its nomogram or its calibration curves, none of which are printed as numbers in the cached source. The AUCs and Brier scores in the Abstract have no printed counts from which they could be recomputed. The pooled medians in the Discussion (65.5 and 48.0 years) cannot be tested, because Table 1 gives cohort-specific medians only. The hospitalized total of 958 cannot be partitioned from the sensitivity-analysis categories, because the outcome window (hospitalization within three days) and the definitions of categories B and D are not stated together.

The derived counts used in the 2 x 2 recomputations, the "No" cells and the Table 2 cell counts, come from printed totals and printed percentages and are not printed in the article. They are described as derived wherever they are used. No raw data were retrieved, and the article states that its data are available on request.
