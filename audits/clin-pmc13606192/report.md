# Audit Report: Health Literacy and Tobacco Use: A Cross-Sectional Study of Associations Among Predominantly Low-Income Adults Motivated to Quit Smoking.

- Work ID: `clin-pmc13606192`
- Track: `clinical-trials`
- DOI: `10.3390/healthcare14183105`
- PMCID: `PMC13606192`
- Journal: Healthcare (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc13606192` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606192&retmode=xml` (SHA-256: `e2ca960d97bc834e931162b96a386d8c6bd03ed884c9221500989b5709b441f2`)
- `ctgov_nct04965181` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04965181` (SHA-256: `90000bd433c5c9e03f6ccc47d93e30edae97bc0f2bab9a666025c1aacc119a8e`)

The paper is a cross-sectional secondary analysis of baseline data from a clinical trial of adults who smoke and want to quit. The parent trial enrolled 504 participants. Six were excluded for missing health literacy scores, leaving an analytic sample of N = 498: 123 with low health literacy and 375 with adequate health literacy. The Methods state that missing data were handled by listwise deletion and that valid sample sizes are reported. The full text carries three tables: Table 1 (sociodemographics by health literacy group), Table 2 (tobacco use by group) and Table 3 (logistic regression). The precheck reported zero retracted references and no supplementary files. The cached registry record for NCT04965181 was not compared with the paper's outcomes (see Limitations & Scope of Verdict).

## Audited Claims & Verbatim Quotes

The verdict concerns the numerical claims in Tables 1 and 2 and in the abstract and Results text. The following verbatim passages carry the checked values.

- Employment, full-time total cell (defective): "Regular full-time work 171 (34.3) 19 (15.4) 152 (40.6)". The count 171 and the group cells reproduce; the printed total percentage does not.
- Cigar use among white participants (defective): "white participants (20 of 102, 16.4%)". The percentage does not follow from the printed count and denominator.
- Health insurance, adequate-group no-insurance cell (defective): "No health insurance 109 (21.9) 28 (22.8) 81 (21.6)". The count 81 reproduces; the printed percentage does not.
- Time to first cigarette (primary claim, abstract p = 0.02): "Within 5 min of waking 187 (37.8) 57 (46.3) 130 (34.9)", with p = 0.024 in the same block.
- Past-7-day electronic vapor products (abstract p = 0.03): "Yes 75 (15.3) 11 (9.1) 64 (17.3)", with p = 0.029.
- Health literacy score: "Mean Health Literacy Score (SD) 10.7 (1.9) 7.7 (1.2) 11.7 (0.6)", with the table header "Total ( N = 498) Low Health Literacy ( N = 123) Adequate Health Literacy ( N = 375)".
- Age: "Mean age in years (SD) 50.3 (12.7) 53.6 (12.34) 49.2 (12.7)".
- Test statement: "t-tests and chi-square tests examined associations between health literacy".
- Missing-data statement: "missing data were addressed using listwise deletion, and corresponding valid sample sizes are reported".

Text statements that restate table values were compared with the tables. The percentages 15.4% and 40.6% (full-time work), 13.0% and 26.5% (employer insurance), 22.8% and 7.5% (less than high school), 54.5% and 33.7% (poverty), 76.4% and 60.8% (Black), 14.6% and 27.2% (White), 46.3% and 34.9% (within 5 minutes), 36.4% (44/121) and 27.2% (101/371) (cigars), and 25.5%, 15.7%, 17.3% and 9.1% (vapor products) all reproduce from the printed counts. The p-values in the text (p < 0.001, 0.005, 0.024, 0.055, 0.027, 0.029, 0.69) agree with the table p-values at the printed precision.

## Deterministic Forensic Verification

Rows and cells run. Table 1 has 32 categorical rows (sex 2, education 6, poverty 2, employment 9, insurance 7, race 6), each with three printed percentages (total, low, adequate), giving 96 cells. Table 2 has 14 categorical rows in seven two-level blocks, giving 42 cells. Together that is 46 rows and 138 printed percentages, plus 13 printed chi-square p-values. Three continuous rows were run: health literacy score, age and cigarettes per day. Table 3 contributes 131 ratio cells (crude and adjusted odds ratios with 95% CIs).

The Results text adds 12 count-and-percentage triples for vapor, smoking and cigar use by subgroup; 11 reproduce and one does not.

Sealed checks: 18 in total, 15 reproduced and 3 failed.

Reproduced (contingency unless noted):
- chk-1 sex, chi-square p = 0.686 recomputed as 0.6861; percentages reproduce.
- chk-2 education, p < 0.001 recomputed as chi-square(5) = 35.31, p = 1.3 x 10^-6.
- chk-3 poverty, p < 0.001 recomputed as chi-square(1) = 16.75, p = 4.3 x 10^-5.
- chk-4 race, p = 0.005 recomputed as chi-square(5) = 16.66, p = 0.0052.
- chk-5 health literacy weighted mean (subgroup conservation): implied 10.71 against printed 10.7; implied SD range 1.84 to 1.96 contains 1.9.
- chk-6 age weighted mean: implied 50.29 against printed 50.3; implied SD range 12.69 to 12.80 contains 12.7.
- chk-7 employment, all cells except the full-time total: p < 0.001 recomputed as chi-square(8) = 43.78.
- chk-9 insurance, all cells except the adequate no-insurance cell: p = 0.005 recomputed as chi-square(6) = 18.64, p = 0.0048.
- chk-11 time to first cigarette, p = 0.024 recomputed as 0.0238.
- chk-12 menthol, p = 0.211 recomputed as 0.2106.
- chk-13 cigars, p = 0.055 recomputed as 0.05550. This sits on the rounding boundary and passes at the printed precision.
- chk-14 hookah, p = 0.075 recomputed as 0.0747.
- chk-15 chewing tobacco, p = 0.126 recomputed as 0.12649. This sits close to the boundary and passes at the printed precision.
- chk-16 past-30-day vapor products, p = 0.027 recomputed as 0.0268.
- chk-17 past-7-day vapor products, p = 0.029 recomputed as 0.0287.

Failed (CONTINGENCY_MARGIN_IMPOSSIBILITY):
- chk-8 employment, full-time total cell: 171 / 497 = 34.406%, which rounds to 34.4. The paper prints 34.3. The miss is 0.056 percentage point beyond the half-unit tolerance edge (34.35).
- chk-10 insurance, adequate no-insurance cell: 81 / 374 = 21.658%, which rounds to 21.7. The paper prints 21.6. The miss is 0.008 percentage point beyond the half-unit tolerance edge (21.65). It is close to the edge, but it is a clear mismatch at one-decimal precision.

- chk-18 cigar use among white participants: 20 / 102 = 19.6%. The paper prints 16.4%, a gap of 3.2 percentage points.

Rows that miss or sit near a threshold: chk-8, chk-10 and chk-18 (misses, reported above); chk-13 (cigar p on the boundary); chk-15 (chewing p close to the boundary); chk-14 (hookah p 0.0747 against 0.075). Table 3: all 131 ratio cells were run through the log-ratio CI midpoint and p-decision kernel outside the sealed bundle, with 0 flagged. No Table 3 cell was sealed because none failed that kernel, which tests only whether the interval and the p-value agree on significance.

A closer hand comparison of Table 3 p-values with their intervals shows a row shift in one block. In the past-30-day vapor model, the adjusted education p-values are printed as 0.32 (reference row), 0.16, 0.67, 0.09, 0.96 and 0.315. The Wald p-values derived from the printed intervals are 0.32 for high school, 0.16 for some college, 0.67 for associate, 0.09 for bachelor and 0.96 for graduate. The printed values therefore match if each is moved down one row. The reference row should have no p-value. All of these p-values are above 0.05, so no significance decision changes.

Test variant. Every printed 2x2 p-value matches the uncorrected Pearson chi-square and not the Yates-corrected version. Yates values would be 0.031 (time to first cigarette), 0.256 (menthol), 0.072 (cigars), 0.119 (hookah), 0.277 (chewing), 0.037 (past-30-day vapor) and 0.041 (past-7-day vapor), none of which match the printed values. The uncorrected reading is therefore the one the paper used, and it was used for all sealed contingency checks.

Denominators. The column headers read "no. (valid %)" for the employment and insurance blocks, so the percentages use valid counts (employment 497, insurance 497 total, 123 low, 374 adequate). Denominator choices were tested on the two failing cells. For chk-8, the 498 total (all participants) reproduces 34.3, but then the sibling cell for unemployed and looking for work (43) prints 8.7 where 498 gives 8.6, so no single denominator reproduces the whole column. For chk-10, the 375 adequate total reproduces 21.6, but then the employer-insurance cell (99) prints 26.5 where 375 gives 26.4. Both alternatives were therefore rejected as explanations. The printed percentage for chk-8 implies a count of 170.5 out of 497, which is not an integer (170 gives 34.2 and 171 gives 34.4). For chk-10 the printed percentage implies a count of 80.8 out of 374, which is also not an integer (80 gives 21.4 and 81 gives 21.7).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a transcription or rounding defect in three printed percentages. For the two Table 1 cells: The counts (171 and 81) and their column totals reproduce exactly, so the defect is in the printed percentages and not in the counts. The chi-square p-values are computed from counts, so neither p-value depends on the printed percentages. The corrected values (34.4 and 21.7) leave the insurance p-value at 0.005 and the employment p-value below 0.001. Under the corrected values, the defective cells move by 0.1 percentage point, and no quoted abstract or Results value changes.

For chk-18, the count, the denominator or the percentage could be wrong. If 20 is right, 16.4% needs a denominator of 122, which exceeds the 120 white participants in Table 1. The totals point elsewhere: the text gives 108 of 319 African American and 18 of 56 other participants, and Table 2 gives 145 users among 492 valid responses, which leaves 19 of 117 (16.2%) for white participants. The printed numbers do not settle which value was intended. On any of these readings, white participants had the lowest rate, as the paper says.

Printed values are every percentage, count and p-value quoted above. Derived values are every recomputed percentage, chi-square statistic, weighted mean, implied SD range and Yates p-value. No value in this report was read off a figure image; the paper's figures were not used.

## Falsification Checks & Alternative Explanations

Every sealed PASS check carries the Methods test-statement quote as its methods_quote. The three FINDING checks carry the footnote and the listwise-deletion quote as required by the contingency kernel.

Alternative denominators were rerun for all FINDING checks; chk-18 is covered in the section above. For chk-8, denominators of 498 and 497 were run and only 498 reproduces the printed 34.3; it fails the sibling check described above and is not a genuine non-finding. For chk-10, a denominator of 375 reproduces the printed 21.6; it fails the employer-insurance sibling and is not a genuine non-finding. No other benign alternative (rounding half-up or half-even, uncorrected or Yates test, other grouping) clears any of the checks.

Discrepancies seen and not sealed. No kernel mode tests a printed chi-square statistic against table counts, so the following were recorded as inconclusive rather than sealed:
- Education chi-square in Results 3.2 is printed as 36.31 with df 5. Recomputed on Table 1 counts it is 35.31 (p = 1.3 x 10^-6 either way). The p-value claim is sealed in chk-2.
- Employment full-time chi-square in Results 3.2 is printed as 17.92 with df 1. The full-time versus not-full-time split gives 26.03 (uncorrected) and 24.93 (Yates). An exhaustive search over the 510 two-group collapses of the nine printed employment categories found no collapse that gives 17.92. The df-8 statistic (43.78) reproduces and is covered by chk-7.
- Insurance chi-square in Results 3.2 is printed as 18.65. Recomputed it is 18.6448, which rounds to 18.64 at two decimals; the difference is 0.0052, just beyond the half-unit tolerance. The p-value 0.005 is sealed in chk-9.
- Age t(496) = 3.40. From printed means and SDs the Student t is 3.36 and the rounding range over the printed means and SDs is 3.27 to 3.44, which contains 3.40. Treated as within rounding.
- Cigarettes per day: the t-test p = 0.270 is not deterministic, because the Student p is 0.257 and the Welch p is 0.2695, and the paper does not state which variant was used. The weighted-mean check is inconclusive because listwise deletion is disclosed and no valid n is printed for this variable.
- The chewing tobacco block has no Missing row. Valid denominators of 493, 122 and 371 are inferred from the printed Yes and No counts; the percentages reproduce on them.

Alternative explanations for the FINDING checks are limited to transcription or rounding. None affects a health-literacy comparison.

## Limitations & Scope of Verdict

This verdict covers the cached JATS full text of PMC13606192 and the cached ClinicalTrials.gov JSON for NCT04965181, which was used only as a source anchor. The registry was not compared with the reported outcomes, so no registration-based check was run. No supplementary files were available. The Discussion was not numerically audited; the abstract and Results were checked. Table 3 regression coefficients were checked only at the level of their printed ratios, CIs and p-values, because no standard errors are printed.

The verdict is limited to numerical consistency. It is not an assessment of study design, the three-item health literacy measure, causal interpretation, or the adequacy of adjustment. One neutral observation is recorded without a sealed check: the Conclusions state that electronic vapor product use was more common among participants with adequate health literacy. In Table 3, the adjusted odds ratio for past-7-day use is 2.26 (p = 0.03), and the adjusted odds ratio for past-30-day use is 1.52 (95% CI 0.81 to 2.83, p = 0.19). The statement therefore holds for the 7-day outcome after adjustment and not for the 30-day outcome after adjustment.

The three FINDING checks concern single printed percentages: two differ from their counts by 0.1 percentage point and one by 3.2 points. All are classed as not affecting the headline claims, because the health-literacy comparisons in the abstract and Results use other cells, and those reproduce.
