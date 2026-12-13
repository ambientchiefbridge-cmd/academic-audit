# Audit Report: Prevalence, awareness, treatment and control of diabetes and impaired fasting glucose in the Southern Cone of Latin America.

- Work ID: `nutr-pmc5587261`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0183953`
- PMCID: `PMC5587261`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a cross-sectional, population-based analysis from the CESCAS I baseline study, published in PloS one in 2017. It reports prevalence of impaired fasting glucose (IFG) and diabetes (DM) among adults aged 35 to 74 years in four cities in Argentina, Chile and Uruguay, together with awareness, treatment and control of diabetes. The methods state that a multistage random sample of 7,524 adults was drawn, that prevalence rates were weighted to the 2010 census distribution of the four cities by gender and age, and that logistic regression was used to evaluate risk factors for diabetes.

The canonical source is the PubMed Central JATS XML record, retrieved through the NCBI efetch endpoint and hashed in the scaffold (`pmc_pmc5587261`, SHA-256 `d5651c8eb67c397e90c1c421baab0de3f90bc729ac213430e5bc869bf80ac3cb`). The XML carries four tables and one figure. Table 1 gives unweighted counts and percentages by fasting glucose category and sex. Tables 2 and 3 give weighted percentages with 95% confidence intervals. Table 4 gives multivariable odds ratios with 95% confidence intervals and p-values. No raw participant data, supplement, or analysis code was available to the audit, so every check below uses printed values only.

The derived analyzed sample is 3,103 men and 4,284 women, a total of 7,387, obtained by summing the Table 1 counts. The text and the abstract give a larger women total, discussed in the falsification section. The publication timeline in the metadata records receipt on 2016-06-03, acceptance on 2017-08-15 and publication on 2017-09-06.

## Audited Claims & Verbatim Quotes

Four checks were run. Each rests on a printed table, and each quote below was extracted and verified with the repository quote tool.

- Table 1 sex-specific counts and percentages, men row: "Men No. (%) 2477 (79.8) 211 (6.8) 117 (3.8) 298 (9.6)". Women row, verified: "Women No. (%) 3461(80.8) 177(4.1) 107(2.5) 539(12.6)".
- Table 4 odds ratios used for CI-midpoint checks: parental history of diabetes "2.5 (2.07, 3.04) p<0.0001"; obesity "2.33 (1.66, 3.27) p<0.0001"; hypertension "1.51 (1.24, 1.83) p<0.0001".
- Methods, verified: "Logistic regression analysis was used to evaluate the association between socio-demographic, lifestyle, and metabolic risk factors".
- Results sentence, verified, that the sample size is printed as a women total: "A total of 3 103 men and 4 304 women were included."

The Results text also states that awareness among people with diabetes was 79.8%, that treatment was 58.8% of all people with diabetes, and that control was 46.2% of all people with diabetes. The Results text further states that "Among persons who had reported a prior diagnosis of DM, the overall rate of control was 58.3%." These textual values were tested against Table 3 as described below.

## Deterministic Forensic Verification

Table 1 contingency check. The eight printed percentages were recomputed from the printed counts with the men denominator 3,103 and the women denominator 4,284. The exact values are 79.83, 6.80, 3.77 and 9.60 for men, and 80.79, 4.13, 2.50 and 12.58 for women. Each printed one-decimal value equals the exact value rounded to one decimal. The contingency check returned no margin or percentage anomaly.

Odds ratio CI-midpoint checks. For each of three Table 4 odds ratios, the geometric midpoint of the printed 95% CI was compared with the printed point estimate, with rounding corners of plus or minus 0.005 on each printed value. Parental history gives a midpoint of 2.5085 against 2.5 (log difference -0.0034, corner range -0.0074 to +0.0006). Obesity gives 2.3298 against 2.33 (difference +0.0001, corner range -0.0044 to +0.0045). Hypertension gives 1.5064 against 1.51 (difference +0.0024, corner range -0.0043 to +0.0091). In each case the corner range contains zero, so no arithmetic impossibility was found.

Table 3 identity checks, derived and not counted as checks. Across 42 printed rows (overall, men and women, for each city and subgroup), the treatment-among-total value was never below the awareness multiplied by the treatment-among-aware value, beyond rounding. The control-among-total value was never below treatment-among-total multiplied by control-among-treated, beyond rounding. Overall values lay between the men and women values in every row. Two rows that contain garbled cells were excluded from this check entirely (see Falsification Checks).

Table 2 totals. For all 18 printed rows, the total-diabetes column equals newly diagnosed plus previously diagnosed diabetes within rounding. The women row sums to 14.1 against a printed 14.0, which is inside the rounding interval.

The text value of 58.8% for treatment among all people with diabetes is consistent with the printed awareness and treatment-among-aware values, because 79.8 multiplied by 73.6 gives 58.7, and the rounding corners give a product between 58.65 and 58.80, so the printed 58.8 sits at the top of that interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The audited quantities reproduce under the printed rounding. The largest log-scale deviation in any odds ratio check is 0.0091 (hypertension, upper rounding corner), and every corner interval contains zero. No counterfactual value is needed to reproduce a printed number that was tested.

The one textual value that does not fit the paper's own definitions is the control rate among people with a prior diagnosis, printed as 58.3%. Control among those aware equals controlled-and-aware divided by aware. Controlled-and-aware cannot exceed total controlled, which is printed as 46.2% (upper rounding bound 46.25%). With awareness printed as 79.8% (lower rounding bound 79.75%), the largest possible control rate among the aware is 46.25 divided by 79.75, or 57.99%. The printed 58.3% therefore sits 0.3 percentage points above the maximum implied by the paper's stated definitions. Reproducing 58.3% would require a weighting or denominator that the paper does not state, for example an unweighted calculation for this one statistic.

The Table 4 p-values were compared with two-sided Wald p-values computed from the printed CI widths on the log scale. Male sex gives 0.26 derived against 0.07 printed. Low physical activity gives 0.019 derived against 0.002 printed. Central obesity gives 1.5e-4 derived against a printed p<0.0001. These differences are discussed as discrepancies below, since none of them changes the significance decision at the 0.05 level.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted, because each has a plausible benign explanation or does not change a decision:

1. Women sample total. The Results text states "A total of 3 103 men and 4 304 women were included," and the abstract states 7407 adults. The Table 1 women cells sum to 4,284, and the printed women percentages (80.8, 4.1, 2.5, 12.6) match 4,284 and not 4,304. The 4,304 figure is therefore treated as a single-number text typo that the table cells contradict.
2. Table 4 p-values. The printed p for male sex (0.07), low physical activity (0.002), central obesity (p<0.0001), overweight (0.03) and high school versus college (0.18) differ from two-sided Wald values derived from the printed CIs (0.26, 0.019, 1.5e-4, 0.025 and 0.167). The paper does not state whether a likelihood-ratio test or another adjustment was used, and no printed decision changes.
3. Control rate among the aware (58.3%). Described above. A weighting or denominator not stated in the paper would reconcile it, so it was not counted.
4. Garbled Table 3 cells. Two cells are typeset with the confidence bound run into the point estimate: men's awareness for primary school ("67.059.3, 74.8)") and women's awareness at ages 45 to 54 ("83.175.9, 90.2)"). The two rows containing them were excluded from the identity checks. A third cell, women's control at ages 65 to 74, is truncated to "55.(48.0, 63.4)"; it was parsed as 55.0, passed the identity checks, but its true value cannot be read from the table.
5. Weighted versus unweighted tables. Table 1 counts are unweighted, while Tables 2 and 3 are weighted to the census distribution. Table 1 percentages are therefore not expected to match Table 2 values, and no comparison was counted.

Alternative explanations for the checks that passed were considered. Rounding of printed values could in principle hide small mismatches, which is why rounding corners were computed rather than assumed. The counted checks use only printed numbers and printed intervals, so they do not depend on the survey weights, which were not printed.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks: one contingency check on Table 1 and three odds-ratio CI-midpoint checks on Table 4. It does not cover the weighted prevalence and treatment-rate estimates in Tables 2 and 3, because the weights and the design variance were not printed and the raw data were not available. The Table 4 p-values were examined only against Wald values derived from printed CIs, not against the model that produced them. The overall row of Table 3 is not present in the extracted table, although the text quotes overall values, so overall figures were checked only through the city and subgroup rows.

No figure values were read. The one figure in the XML was not used for any number. Quotes were drawn from the JATS XML, which may differ in typesetting from the journal's PDF.

The audit does not make a finding about the study's conclusions, and it does not evaluate the representativeness of the city samples or the choice of fasting plasma glucose over the oral glucose tolerance test. The REPRODUCED_CLEAN verdict is limited to the printed arithmetic of the checks listed in proof.json.
