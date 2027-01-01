# Audit Report: Wine consumption, Mediterranean diet, and cardiovascular risk in two Spanish cohorts.

- Work ID: `clin-pmc13364079`
- Track: `clinical-trials`
- DOI: `10.1093/eurheartj/ehaf1081`
- PMCID: `PMC13364079`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

- `pmc_pmc13364079` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13364079&retmode=xml` (SHA-256: `9ec9d67c2563405da2007311f425c0acd97729e7db3746bec3387584da1690bf`)

The target is a 2026 European Heart Journal clinical research article on wine consumption, Mediterranean-diet adherence and cardiovascular outcomes in two Spanish cohorts: the PREDIMED randomized trial (7447 participants, cardiovascular events over 4.8 years, all-cause mortality extended to 17 years) and the SUN cohort (10 554 participants aged 40 or older, 22 years of follow-up). The article prints four tables and a body text with hazard ratios and their 95 percent confidence intervals. The cached source is the PMC full-text JATS record. One ClinicalTrials.gov record for the SUN project (NCT02669602) was cached with the source. Supplementary files were not downloaded.

## Audited Claims & Verbatim Quotes

The audit covered every printed hazard ratio with its confidence interval in Tables 3 and 4, the participant and event totals in the text and Tables 1 to 4, and the three text P values that sit next to a hazard ratio. Representative quotes, each taken from the cached source:

- Text: "288 incident CVD cases were adjudicated by the Clinical Endpoint Committee and 357 deaths were confirmed." Table 3 prints CVD events 113, 59, 80 and 36 across the four joint categories.
- Text: "Over the extended follow-up period (mean follow-up: 13.4 years), 1930 deaths were documented." Table 3 prints PREDIMED extended deaths 680, 303, 646 and 301.
- Text: "A total of 7447 participants were randomized." Table 1 prints N 2685, 1139, 2564 and 1059.
- Table 4 prints a participant row totalling 1730, 1429, 1283, 2570 and 383 and a death row of 520, 346, 276, 662 and 109.
- Text: "the comparison between wine consumers and non-consumers yielded an HR of 0.65 (95% CI 0.40–1.03; P = .065) for CVD". Table 3 prints .067 in the row "P value (wine vs no wine point)" for high compliance.
- Methods: "The robust estimate of variance proposed by Huber and White was used in all models."
- Methods: "Missing data were minimal in the PREDIMED and SUN cohorts for the main variables (<5%), and their values were carried forward using data from adjacent time points."

## Deterministic Forensic Verification

Precheck reported no retraction, expression of concern or prior public scrutiny, and no count or percentage leads. The lead script reported one estimate-versus-table lead, which is listed under the falsification section. Rows run in total: 168. Rows that reproduced: 165. Rows sealed: 11, of which one is a finding.

Finding: `chk-clin-cvd-wine-p-text-vs-table3` (claim_consistency, matched mode). For wine versus no wine among PREDIMED participants with high MedDiet compliance, the text prints P = .065 for cardiovascular disease and Table 3 prints .067. The text and Table 3 footnote a both give the HR as 0.65 (0.40 to 1.03). The gap of 0.002 is larger than the 0.001 allowed for rounding at three decimals. It is tier 3 and does not affect the headline, since both values are above .05.

Hazard-ratio rows: all 157 printed ratio confidence intervals in Tables 3 and 4 were run through the log-scale midpoint check for ratios in table_ratio_and_subgroup. Each printed estimate lies within the rounding envelope of the geometric midpoint of its interval, and the kernel returned REPRODUCED_CLEAN for all 157. Five of these are sealed as passing substantive rows: the PREDIMED cardiovascular disease rows at 0.55 (0.36 to 0.83) and 0.84 (0.61 to 1.15), the PREDIMED extended mortality row at 0.67 (0.57 to 0.78), the SUN mortality row at 0.54 (0.28 to 1.04), and the Table 4 alcohol row at 0.80 (0.70 to 0.92).

Three text P values were tested against the CI of the hazard ratio they accompany. The P of .065 for 0.65 (0.40 to 1.03) gives an implied Wald P of 0.074 at the printed rounding, which the kernel accepts within rounding. The P of .025 for 0.55 (0.33 to 0.93) gives 0.024, and the P of .021 for 0.83 (0.70 to 0.97) gives 0.025; both are accepted. These interval tests are not sealed because their sentences cite Supplementary Table S2. Compared with Table 3, the mortality P of .021 agrees and the cardiovascular P of .065 does not, which is the finding above.

Count conservation: seven rows were run with the supplement_conservation denominator check. Five sealed passing rows: PREDIMED CVD events 288 equal 113 + 59 + 80 + 36; PREDIMED extended deaths 1930 equal 680 + 303 + 646 + 301; SUN CVD events 324 equal 215 + 73 + 28 + 8; SUN deaths 710 equal 478 + 151 + 73 + 8; and the PREDIMED participant count 7447 equals 2685 + 1139 + 2564 + 1059. The two failing rows are described in the next section. Those counts are count-only sums, so they are recorded as conservation checks, not as substantive recomputations.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the P value, the printed interval 0.40 to 1.03 implies a Wald P of about 0.074, and the kernel accepts both .065 and .067 against it within rounding, so the interval does not show which printed value is right. Changing one digit in either place would close the gap.

The two unsealed shortfalls are the gaps between the printed totals. Table 4 sums to 7395 participants where the text gives 7447, a gap of 52, and to 1913 deaths where the text and Table 3 give 1930, a gap of 17. The paper does not print a number of excluded participants or deaths for Table 4, so no counterfactual count is reported. For scale only, the 17 deaths would be 33 percent of the 52 participants, against 26 percent for the full PREDIMED cohort (1930 of 7447). No sensitivity result for Table 4 with those participants included or excluded is printed, so the effect of the gap on the Table 4 hazard ratios cannot be computed from the paper.

## Falsification Checks & Alternative Explanations

Alternative explanation for the P value finding: the text cites Supplementary Table S2, so the two values could come from slightly different models. The HR and both limits are identical in the two places, and the matching mortality comparison (0.83, 0.70 to 0.97) prints .021 in both, so the two sources are presented as the same result. A difference of model is not stated by the paper.

The lead script flagged one estimate against its table row: the text gives 0.79 (95% CI 0.69 to 0.91) for wine consumption at 0.5 to under 2 drinks per day after removing former drinkers, and Table 4 prints 0.79 (0.70 to 0.91) for the main wine model at 0.5/day to under 3/day. The lower limit differs by 0.01, which is the combined half-unit tolerance. The sentence is not sealed, because it cites results not shown, uses a different category boundary, and the only printed row that gives 0.79 is the main model, not the row for removing former drinkers, which gives 0.81 (0.71 to 0.93). The two other HRs in that sentence, 0.90 (0.74 to 1.10) and 0.85 (0.70 to 1.03) for 2 or more drinks per day, are not printed in any table.

Alternative explanation for the 52 participants and 17 deaths: Table 4 is based on yearly food-frequency questionnaires, so participants without any questionnaire could be excluded. The paper's statement that missing values were carried forward does not say whether participants with no questionnaire at all were kept. The reading that all 7447 participants enter Table 4 is therefore not established by the paper, and the two shortfalls are not sealed.

Alternative explanation for the P value of .02 beside HR 0.67: it is the printed wine-versus-no-wine comparison within high adherence, not the test of the hazard ratio against its reference. It is not compared with the HR's own Wald P.

Not examined: the interaction P values in Table 3 and the trend P values in the text, because no test statistic is printed with them. Table 2 percentages were not sealed, because every printed percentage is consistent with some whole count at the column size, so a count test cannot discriminate.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the body text and the cached registry record. It does not cover the supplementary tables (S1 to S7), which were not downloaded, and it does not recompute any hazard ratio from individual data, which are not available. Confidence intervals were checked for internal consistency on the log scale, which is a containment-type test with a recomputation on the printed values, not a reanalysis of the cohorts. The verdict does not judge the study design, its confounder choice or its causal interpretation. The two unsealed shortfalls are listed with both printed values and the unstated population question; they are the main open items, and they would become further findings if the population of Table 4 were confirmed to be the full cohort. The sealed finding is a difference of 0.002 between two printed P values and does not change any conclusion the paper draws.
