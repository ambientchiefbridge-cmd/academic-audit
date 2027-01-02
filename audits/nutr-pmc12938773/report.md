# Allostatic load and immune checkpoint inhibitor outcomes in melanoma (nutr-pmc12938773)

## Target Work & Canonical Source Anchors

The audited article is "Allostatic Load Predicts Immune-Related Toxicity and Survival in Melanoma Patients Receiving Immune Checkpoint Inhibitors" (Cancers (Basel), 2026; DOI 10.3390/cancers18040606; PubMed Central PMC12938773). The source used for every check is the full-text JATS record cached for PMC12938773. The supplementary tables S1 to S5 were not retrieved. Figure images were not read numerically. Every number below is printed in the article or derived from printed numbers by the stated arithmetic.

The study is a retrospective single-centre cohort of 399 patients with advanced cutaneous melanoma treated with immune checkpoint inhibitors at one cancer centre between 2013 and 2025. Allostatic load was built from 14 standard laboratory and vital-sign markers, dichotomized by clinical thresholds, and summed to a score from 0 to 14. Associations with immune-related adverse events, response, progression and overall survival were estimated with multinomial logistic and Cox models in three adjustment sets.

## Audited Claims & Verbatim Quotes

The abstract states that each 1-unit increase in allostatic load was associated with grade 2 or higher toxicity (adjusted OR 1.30; 95% CI 1.08 to 1.57), that higher load was associated with poorer response among patients with toxicity (adjusted OR 1.24; 95% CI 1.01 to 1.54), and that overall survival had an adjusted HR of 1.26 (95% CI 1.14 to 1.39). The Results text states "More than half of patients (51.1%) died during follow-up ( Table 1 )" and "Those who died had significantly higher pre-treatment AL scores compared with survivors (mean = 4.87 vs. 4.03, p < 0.001)". The text also states "while 10.8% had stage III disease", "Approximately 15.3% had brain metastases at baseline", and "63.9% of patients were male".

Table 1 prints "Brain metastases No 288 (33.58%)" and "Yes 111 (15.54%)", "Stage III 42 (10.55%)", "Male 256 (64.16%)", "Death Yes 212 (53.13%) 4.03 (1.93)" and "No 187 (46.87%) 4.87 (2.24)", and "Response CR 57 (17.53%)", "PR 97 (29.84%)", "SD 67 (20.62%)", "PD 104 (32.00%)". The Results text gives the response percentages for "patients with available response data (n = 325)". Table 2 prints "Grade 1 0.95 (0.85, 1.06) 0.32 0.98 (0.87, 1.20) 0.65".

The C-index sentence reads "the difference in C-index between two models was 0.038 (95% CI: 0.003, 0.006, p = 0.024)".

## Deterministic Forensic Verification

20 checks were run with the repository's kernels and all 20 were sealed. Two reproduced within rounding and 18 failed.

Response percentages. The Results state that 325 patients had response data. On that denominator, 57 (CR) is 17.538%, which rounds to 17.54, not the printed 17.53. The PR count 97 is 29.846%, which rounds to 29.85, not the printed 29.84. The SD and PD rows reproduce at two decimals. Both failing rows are sealed as separate checks, and the passing rows are sealed as one check. The four counts sum to 325, so the block is internally complete.

Brain metastases. The two printed counts sum to 399, the cohort size. Their printed percentages do not reproduce on 399 (288 is 72.18%, 111 is 27.82%). They do not reproduce on 325 or on 398 either. On 399, 33.58% is 134 patients and 15.54% is 62. Each percentage is sealed as a separate failing check. The text value of 15.3% for brain metastases is sealed as a claim against the printed 15.54% (chk-text-brain-share-table).

Text against table. The sex value in the text (63.9%, which corresponds to 255 of 399) does not match the table (256, 64.16%); the difference is 0.26 points and is sealed. The death value in the text (51.1%, 204 of 399) does not match the table (212, 53.13%); the difference is 2.03 points and is sealed. The stage III value in the text (10.8%) does not match the table (42, 10.55%); it is sealed. The mean AL for older patients in the text (4.73) does not match the table (4.64), and the mean for younger patients (4.13) does not match the table (4.21); both are sealed. The text gives 4.87 as the mean for patients who died, while the table gives 4.87 for the row labelled No (survived) and 4.03 for Yes (died); this reverses the direction. Both means are sealed (chk-text-al-died-mean and chk-text-al-survivor-mean).

Died and survived means. The Table 1 assignment (212 died, mean 4.03; 187 survived, mean 4.87) gives a weighted mean of 4.424, which agrees with the printed overall 4.43 (chk-table1-death-al-weighted-mean, reproduced). Exchanging the means on those counts gives 4.476, which does not agree. The crude hazard ratio of 1.15 in Table 4 points the other way, toward higher scores in patients who died. If instead the row labels were exchanged, 187 patients (46.87%) would have died, which contradicts the text's "more than half". The paper does not settle which entry is wrong.

Survival by toxicity group. The text gives HR 1.23 (1.10, 1.37) with toxicity and 1.19 (0.99, 1.42) without toxicity. Table 4, Model 3, prints 1.19 (0.99, 1.42) for Toxicity and 1.23 (1.10, 1.37) for No toxicity. The two groups are exchanged, and both are sealed.

Stage III. 42 of 399 is 10.53%, not the printed 10.55%, which fits 398. Stage IV, 356 (89.22%), fits only 399. The Stage III percentage is sealed (chk-table1-stage-iii-pct).

Mean score by sex. The weighted mean of 4.57 (256 men) and 4.15 (143 women) is 4.419 against the printed 4.43. The gap of 0.0105 is 0.0005 beyond the rounding allowance. It is sealed as a minor failure (chk-table1-sex-al-weighted-mean).

C-index. The printed estimate 0.038 lies outside its printed 95% interval of 0.003 to 0.006. No rounding of these values places the estimate inside the interval. This is sealed as a regression containment failure.

Odds ratio interval. For Table 2, Grade 1, Model 1, the printed interval (0.87, 1.20) has a log-scale midpoint of 1.02, while the printed estimate is 0.98. The interval and the estimate cannot both be correct at printed precision. The check is sealed. The other Grade 1 and Grade 2 to 4 rows in Table 2, and all printed intervals in Tables 3 and 4, were checked by hand: each printed estimate matches its interval midpoint at printed precision, and the other printed Table 2 p values agree with the intervals within rounding. In Table 3, the Model 1 row for PD prints p = 0.29 beside 0.93 (0.80, 1.09), which implies a p value of about 0.31 to 0.41. This is unsealed, because the ratio kernel tests only the significance decision, and that agrees.

Rows not sealed. The Table 1 age block sums to 391 (196 and 195) against N = 399, and the percentages reproduce on 399. The treatment toxicity block sums to 374 (224 with no toxicity, then 116, 23, 9 and 2) against 399. The progression block sums to 368 (218 and 150) against 399. The stage block sums to 398. The paper does not state missing data for these blocks, so these shortfalls are listed as unsealed under the count-shortfall rule. The text's 43.9% with any irAE implies 175 patients, while the grade rows sum to 150; this gap of 25 is unexplained. The text's 8% with grade 2 or higher is 34 of 399 (8.52%) from the printed grade rows, which rounds to 9 at zero decimals; this is a derived value and is not sealed. The text's therapy shares (nivolumab 37.6%, pembrolizumab 33.1%, ipilimumab plus nivolumab 21.6%, ipilimumab 7.7%) sum to PD-1 monotherapy of about 70.7% and CTLA-4 combinations of 21.6%, which do not match the two-class printed variable (PD-1 50.88%, CTLA-4 plus PD-1 49.12%); the text does not define the two classes against its regimen shares, so this is not sealed. The BRAF share of 34.6% "of tested patients" has no printed tested denominator and is not sealed.

Precheck leads. The precheck listed seven count and percentage pairs against a guessed denominator of 399. Two of them (SD and PD) reproduce on n = 325, and five are the stage III, brain metastases, CR and PR rows sealed above. The one estimate lead, the C-index sentence, is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

If the brain metastases counts were transposed or otherwise wrong, the printed percentages would need to be 72.18% and 27.82%, and the text value of 15.3% would still not match either. The text value of 15.3% corresponds to 61 of 399 (15.29%), which is not printed anywhere in the paper. The sealed checks therefore do not identify which value is intended.

The CR and PR percentages would reproduce if they were cut off at two decimals instead of rounded (17.538 and 29.846), but the SD value (20.615, printed 20.62) is rounded, so one rule does not cover the block. One patient fewer would give 17.23% and 29.54%, which also do not match. The failures are one hundredth off and do not change any conclusion.

If the Table 1 age, toxicity and progression blocks were complete on a different denominator, the percentages would have to be recomputed on that denominator; the printed percentages fit 399 for every row in those blocks, so no smaller denominator is supported. If the toxicity block excluded 25 patients with missing grades, the text value of 43.9% would be consistent only with those 25 counted as having irAEs; the paper does not state this.

For the Grade 1, Model 1 interval, the printed estimate 0.98 would match the midpoint if the upper limit were 1.10 instead of 1.20. The paper gives no reason for an asymmetric interval, so the printed upper limit is taken as printed.

The effect on the headline is recorded as unclear. The grade 2 or higher toxicity estimates (OR 1.21 to 1.30), the progression and survival hazard ratios, and the overall survival association agree with their printed intervals. The unadjusted comparison that the text offers in support of the survival result is reversed in Table 1.

## Falsification Checks & Alternative Explanations

The alternative explanation that the text and table refer to different subsets was tested for the sex, death and stage claims. The paper prints no subset label, and the text sentences describe the full cohort of 399. The alternative that the text means a different denominator (for example 255 rather than 256 for males) is a one-patient discrepancy and is not a rounding result.

The alternative explanation for the death and AL-direction claims is that the text refers to the reverse group. The table row labelled Yes (died, 212) has mean 4.03 and the row No (187) has 4.87. The text sentence "those who died had ... higher" therefore states the opposite of the table labels. The paper does not give an alternative labelling.

The alternative explanation for the C-index interval is a transcription error in the upper or lower limit. The paper states the estimate is from a paired bootstrap, which does not allow an estimate outside its percentile interval at this size of separation. The reported p value of 0.024 is not tested against any alternative interval, because the interval itself is not consistent with its estimate.

The alternative explanation for the Table 2 Grade 1 interval is a mistyped limit. Only the upper limit, if it were 1.10, would reconcile the estimate. The paper does not say which limit was intended, and the check is sealed on the printed values.

## Limitations & Scope of Verdict

The verdict covers the published article and its full-text table and figure captions. The supplementary tables, the raw data, and the figure images were not retrieved or read numerically. The Kaplan-Meier log-rank p value, the sensitivity analyses, the organ-system breakdowns and the stratified survival analyses cannot be recomputed from printed data. The verdict does not assess the clinical validity of allostatic load, the choice of thresholds, or the retrospective design.

The sealed failures are count, percentage and text-against-table discrepancies. Each is specific and checkable against the printed numbers. The adjusted hazard ratios keep their reported direction, but the died and survived means in Table 1 point the opposite way, so the effect on the survival headline is unclear. The failures also bear on the descriptive Table 1 and on the reliability of the text's reported means, and the unsealed count shortfalls may reflect missing data that the paper does not describe.

![Mechanism diagram](diagrams/mechanism.svg)
