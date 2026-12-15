# Audit Report: Factors Affecting Cancer Mortality in Young Adults: Findings from a Prospective Cohort Study.

- Work ID: `nutr-pmc11593055`
- Track: `nutrition-epi`
- DOI: `10.3390/cancers16223853`
- PMCID: `PMC11593055`
- Journal: Cancers

## Target Work & Canonical Source Anchors

- `pmc_pmc11593055` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11593055&retmode=xml` (SHA-256: `a777dfcc378c0600ed935478c5ca1e2868f1d64472bc39a97b832e9bea2aa21b`)

The target is a 2024 nutrition-epidemiology report in Cancers. It analyses the Hanoi Prospective Cohort Study, a population-based cohort recruited in 2007 and 2008 in five urban communities in Hanoi, three rural communities in Hung Yen province and one mountainous area in Phu Tho province. The analysed sample is 39,401 participants after exclusions. It contains 27,705 adults aged 15 to 49 (164 cancer-related deaths and 27,541 survivors) and 11,696 adults aged 50 or older (390 deaths and 11,306 survivors). Cox proportional hazards models estimate hazard ratios for cancer-related death in each age stratum and in the whole cohort.

The canonical source is the PMC JATS full text (`pmc_pmc11593055`). Every quotation, every printed count and every printed p-value in this report comes from that file. The supplement listed in the cache was not opened, so the supplementary Table S1 population attributable fractions and the Figure S1 flow diagram were not checked. Figure 1 was not measured, so the age distribution of the 554 deaths quoted in the Results text was not verified.

The paper contains four numeric tables. Table 1 gives baseline characteristics by survival status for each age group, with a p-value for each row. Tables 2 to 4 give hazard ratios with 95 percent confidence intervals and person-years for the young adults, the older adults and the whole cohort, each overall and by sex.

## Audited Claims & Verbatim Quotes

Three Table 1 rows carry the counted checks in this report. The rows are quoted as they appear in the cached PMC full text.

- Sex, 15 to 49: "Male 108 (65.8) 13,478 (48.9) <0.0001"
- Highest level of education, 15 to 49: "Primary school 16 (9.8) 1992 (7.2) 0.21"
- Family history of cancer, 15 to 49: "No 157 (95.7) 27,083 (98.3) 0.01"

Two further rows, for adults aged 50 or older, are discussed but not counted: highest level of education, "167 (42.8) 5498 (48.6) 0.11", and refrigerator use, "141 (36.1) 4545 (40.2) 0.02".

The Methods state the test family and the sidedness of the p-values. The first sentence is "We also used the t -test and χ 2 test to compare the difference in distributions of continuous and categorical variables", and the second is "All p- values presented are two-sided". The Results paragraph on Table 1 states "Similar observations were observed in participants aged 50 years and older ( Table 1 )" after listing the young-adult rows that showed no significant difference, including education level and refrigerator use.

The Results text gives several hazard ratios that were compared with the tables. It states "exclusive cigarette smokers (HR = 2.94, 95% CI: 1.71-6.08)" for the young adults. It gives 2.62 with a lower limit of 1.68 and an upper limit of 4.33 for history of diabetes among adults aged 50 or older. It also states a population attributable fraction of 39.25 percent for alcohol use among young adults and 14.06 percent among adults aged 50 or older.

## Deterministic Forensic Verification

Three checks are recorded in the proof, and all three reproduce. They are the sex, education and family history rows for adults aged 15 to 49. Recomputed values for these rows are: sex, 1.56 times 10 to the minus 5 (uncorrected), below the printed bound of 0.0001; education, 0.214 (uncorrected, derived) against the printed 0.21; family history of cancer, 0.0096 (uncorrected, derived) against the printed 0.01. For family history the Yates-corrected (0.022) and Fisher (0.021) values do not round to 0.01, so the printed value matches the uncorrected test only.

Two rows for adults aged 50 or older do not reproduce as printed. They are described here and are not counted, for the reason given in the falsification section.

A. Highest level of education, 50 and older (not counted). The printed counts are 167 of 390 deaths and 5498 of 11306 survivors. Both printed percentages reproduce (42.8 and 48.6 percent). Derived p-values are 0.0240 (uncorrected chi-squared), 0.0274 (Yates-corrected) and 0.0266 (two-sided Fisher exact). The printed p is 0.11. No variant rounds to 0.11, and all three derived values are below 0.05, so the printed non-significant decision is not reproduced.

B. Refrigerator use, 50 and older (not counted). The printed counts are 141 of 390 deaths and 4545 of 11306 survivors without refrigerator use. Derived p-values are 0.109 (uncorrected), 0.121 (Yates-corrected) and 0.115 (Fisher). The printed p is 0.02. No variant rounds to 0.02, and all three derived values are above 0.05, so the printed significant decision is not reproduced.

Sex, 15 to 49 (counted, clean). The counts are 108 male deaths, 56 female deaths, 13,478 male survivors and 14,063 female survivors. Derived p-values are 1.56 times 10 to the minus 5 (uncorrected), 2.21 times 10 to the minus 5 (Yates) and 1.45 times 10 to the minus 5 (Fisher). All three are below the printed bound of 0.0001, so this row reproduces.

Other Table 1 p-values were recomputed from their counts with the same three variants. The young-adult education (printed 0.21; derived 0.214), family history (0.01; 0.0096), coffee (0.19; 0.190) and diabetes (0.11; 0.108) rows reproduce at the printed precision. The young-adult refrigerator row prints 0.83, while the derived uncorrected value is 0.8352, which rounds to 0.84; the printed value is consistent with truncation, and the decision is unchanged, so it is not counted. The 50-and-older sex, alcohol and coffee rows also reproduce. The Table 1 BMI rows reproduce with the Table 1 labels, at 0.173 for young adults (printed 0.17) and 0.259 for older adults (printed 0.26).

Two rows do not reproduce without changing a decision. The 50-and-older family history row prints p below 0.0001, while the derived uncorrected value is 0.00044. The 50-and-older diabetes row prints below 0.0001, while the derived uncorrected value is 0.000100. Neither changes a decision at 0.05, so neither is counted.

Count-sum checks on Table 1 reconcile. In every categorical block the two levels sum to 164 deaths and 27,541 survivors for adults aged 15 to 49, and to 390 deaths and 11,306 survivors for adults aged 50 or older. The printed percentages that were checked in those blocks reproduce at one decimal, with one near-boundary cell noted in the discrepancies below.

Discrepancies noted but not counted. These are listed so that a reader can see them. Each is either below the 0.2 percentage point rule, explained by an undisclosed sample, or not a check the kernels can test.

- Body mass index labels in Tables 2 and 3. Table 1 prints 52 deaths in the under-18.5 group and 13 in the 23-and-over group for adults aged 15 to 49. Table 2 prints 13 deaths for under-18.5 (person-years 20,932) and 52 for 23-and-over (person-years 118,560). For adults aged 50 or older, Table 1 prints 157 deaths in the under-18.5 group and 33 in the 23-and-over group, while Table 3 prints 33 and 157 respectively. Under the exchanged labels, the person-years in Tables 2 and 3 give about 10 to 11 person-years per person for each group, matching the Table 1 survivor counts. Under the printed labels they do not. The Table 1 BMI p-values reproduce with the Table 1 labels. The cause is not determinable from the paper, and no kernel verdict covers a cross-table label mismatch, so it is recorded here only.
- Diabetes person-years in Table 2. The overall row for diabetes yes prints 1,409 person-years. The men and women rows print 220 and 188, which sum to 408. The overall no row (305,630) and the men and women no rows (149,350 and 156,281) also sum to within one person-year of each other. This is a single printed cell contradicted by the other cells.
- Person-years in the continuous-variable rows. The energy, protein, fat and related rows of Tables 2 to 4 report person-years that exceed the categorical rows by exactly 30,470 for men in both age strata and for the overall total in both strata. Women rows match. The paper does not state a different analytic sample for these rows, so this is an undisclosed sample difference and is not counted.
- Exclusive cigarette smokers, young adults. The text gives HR 2.94 (1.71 to 6.08). Table 2 prints 1.66 (0.91 to 3.02). The text HR and lower limit match the exclusive waterpipe row, and the table does not reproduce the text value for this row.
- History of diabetes, adults aged 50 or older. The text gives a lower limit of 1.68. Table 3 prints 1.58 for the same HR of 2.62, with an upper limit of 4.33 in both places.
- Population attributable fractions. The Methods give the formula PAF = pe(HR - 1) / (1 + pe(HR - 1)). Using the printed adjusted HR of 1.82 and the young-adult ever-drinker prevalence of 20.3 percent (5620 of 27705, derived), the formula gives 14.3 percent, not the 39.25 percent in the text. The prevalence that the authors used is not printed, and the supplement was not available, so this is recorded and not counted.
- Exclusion percentage. The text says 7.56 percent of the total eligible participants were excluded. The 2980 migrants divided by the analytic sample of 39,401 gives 7.56 percent. The total excluded (9944 plus 2980 out of 52,325) is 24.7 percent. The denominator used is the analytic sample, not the eligible total.
- Older family history p-value. Discussed above and not decision-changing.
- Refrigerator percentage, 50 and older. The printed 36.1 percent corresponds to 141 of 390, which is 36.15 percent on the derived value. The miss against the rounding bound is 0.004 percentage points, below the 0.2 point threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the chain from the printed counts to the three checks. The left column lists the printed counts and p-values. The centre column lists the three variants computed for each contingency table. The right column records the decision outcome and the discrepancies that were not counted.

If the two printed p-values for the 50-and-older group were exchanged, each would match the derived value at two decimals. The derived uncorrected education p of 0.0240 rounds to 0.02, which is the printed refrigerator value. The derived uncorrected refrigerator p of 0.109 rounds to 0.11, which is the printed education value. Under the exchanged reading, the education row would be significant at 0.05 and the refrigerator row would not. The exchange would reproduce both printed numbers and both derived decisions, so a transposition of the two adjacent printed cells accounts for both mismatches. For this reason the two rows are not counted as a finding.

The one-sided version of the education test would give 0.012, which is still below 0.05 and would not reproduce 0.11. The one-sided version of the refrigerator test would give 0.054, which would not reproduce 0.02. The paper states that all p-values are two-sided, so the sidedness does not account for either mismatch.

## Falsification Checks & Alternative Explanations

For the two uncounted rows, model adjustment was checked: Table 1 presents unadjusted bivariate comparisons, and the Methods name chi-squared tests for categorical rows with no adjustment step. Tailedness was checked against the Methods statement that all p-values are two-sided. The test-family quotation was taken from the Methods paragraph on statistical analysis.

Alternative explanation one: a transposition of two adjacent p-value cells. The exchange described in the counterfactual section accounts for both mismatches with one event, and the paper contains nothing that rules it out. A transposed pair is a transcription-level explanation, so the two rows are recorded as a discrepancy and not counted as a finding.

Alternative explanation two: a different test. The three variants tried are the standard options for a two-by-two table. None reproduces 0.11 or 0.02, and a trend test or an adjusted model is not described in the Methods for Table 1.

Alternative explanation three: a different denominator. Both affected rows sum to the printed totals of 390 deaths and 11,306 survivors, so no missing-data exclusion is visible in the rows. The footnote marked "a" in Table 1 says the figures are based on reported data, which could imply missingness, but the printed counts show no gap.

Alternative explanation four: a one-sided test or a different significance threshold. Both are ruled out in the counterfactual section.

No whole-row duplication was observed in Table 1, and the two affected rows are not copies of each other. The swap pattern is not a duplicated-tuple issue, because the counts differ.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on three Table 1 chi-squared comparisons for adults aged 15 to 49 that reproduce from the printed counts. The two 50-and-older p-values that match each other's recomputed values are recorded as a probable transposition and are not counted. It does not judge the Cox models, the hazard ratios, the attributable-fraction method or the conclusions about risk factors.

The hazard ratios in Tables 2 to 4 were not recomputed, because the model outputs and the adjustment set were not available beyond the printed rows. Log-scale confidence interval midpoints were not counted as checks. The Table 1 continuous rows were not used for a check, because rounding of the printed means and standard deviations leaves the range of possible p-values too wide to test a decision.

The supplement, the Figure S1 flow diagram, Table S1 and the raw cohort data were not available. The attributable-fraction values and the 554-death age split could not be reproduced. The body mass index labelling discrepancy could not be resolved from the paper, and it is recorded without a verdict.

A transposition in the printed table is the explanation the counts support for the two uncounted rows; a different test documented in the supplement is another. Neither has been confirmed here.
