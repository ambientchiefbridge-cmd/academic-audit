# Audit Report: Sofrito and Fruit Consumption Associated with Lower Risk of Type 2 Diabetes in an Urban Latin American Cohort.

- Work ID: `nutr-pmc13074639`
- Track: `nutrition-epi`
- DOI: `10.3390/nu18071024`
- PMCID: `PMC13074639`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc13074639` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13074639&retmode=xml` (SHA-256: `c2b92fbddc6cf16e9c791455e1b5a66ca540b98f6ae0eaa558e18df7a8d7fbec`)

The target is a 2026 cross-sectional study in Nutrients of 1373 adults aged 18 to 75 years in Loja, Ecuador. Adherence to the Mediterranean diet was scored with the 14-item MEDAS-14 screener, and type 2 diabetes risk was scored with the FINDRISC questionnaire (outcome defined as FINDRISC 12 or more). Prevalence ratios come from Poisson regression with robust variance. The paper reports eight tables: Table 1 (sociodemographic profile by adherence), Tables 2 and 3 (body composition by adherence, in males and females), Table 4 (prevalence ratios for individual MEDAS-14 components), Tables 5 and 6 (odds ratios for anthropometric measures, males and females), and Tables 7 and 8 (multivariable Poisson models). The precheck counted no supplementary files. The `nutrition-epi` track label is the scaffold's assignment and was left unchanged.

## Audited Claims & Verbatim Quotes

The audited objects are the printed counts and percentages in Tables 1 to 4, the printed odds ratios in Tables 5 and 6, and the statements in the abstract and Results that repeat those values. Verbatim anchors come from `desk.py quote`. The Table 1 extract begins with "Table 1 Association between MedDiet adherence and sociodemographic parameters." and includes "Elementary school 3 (1.5%) 41 (3.4%) 0.002 **". The abstract sentence tested is "Most participants showed low adherence to the MedDiet (85.2%)". The Results sentence "Of the total cohort (n = 1373), the majority (85.8%) exhibited low MedDiet adherence" gives the same group's share as Table 1. The methods anchors are "Data were analyzed using SPSS version 26 and EPIDAT version 3.1." and "Individuals with missing data on these variables were excluded."

Several Results sentences repeat table values with different numbers. The males paragraph states that each unit increase in BMI was associated with "a 24% higher risk of T2D (OR = 1.241; 95% CI: 1.105-1.393; p < 0.001)". Table 5 prints 1.303 (1.122-1.513) for the adjusted BMI odds ratio.

## Deterministic Forensic Verification

Rows run: 50 kernel checks. Rows sealed: 50. Breakdown: Table 1 (9 blocks, including the total split), Table 2 (males, 5 blocks), Table 3 (females, 5 blocks), Table 4 (13 component rows, each as a two-cell or single-row percentage check), seven matched comparisons between text or abstract values and table values, six chi-square p-values from Tables 1 to 3, and four prevalence ratios with intervals from Tables 4 and 7. Each contingency check used the printed count, the printed block total (or the sum of the printed cells) as the denominator, and the printed percentage at its printed decimal precision. Each matched check compared the printed value and qualifier from one location with the value from another location for the same endpoint.

Sealed as discrepancies (13 checks):

| Check | Printed | Recomputed | Note |
|---|---|---|---|
| Abstract low adherence share | 85.2% | 85.8% (1178/1373) | Table 1 and Results agree on 85.8% |
| Table 1 education, low group, elementary | 41 (3.4%) | 41/1178 = 3.48% | Count and sum agree; percentage does not |
| Table 3 female low-adherence total | 668 (83.5%) | 688 (cells sum to 688) | Percentages reproduce only with 688 |
| Table 4 pastries, cakes, cookies or pasta | 517 (62.2%) | 517/826 = 62.6% | Printed pair sums to 99.6% |
| Men, BMI adjusted OR, text vs Table 5 | 1.241 | 1.303 (Table 5) | Difference 0.062 |
| Men, WC adjusted OR, text vs Table 5 | 1.11 | 1.129 (Table 5) | Difference 0.019 |
| Men, SMM adjusted OR, text vs Table 5 | 0.914 | 0.907 (Table 5) | Difference 0.007 |
| Men, SMM unadjusted p, text vs Table 5 | p < 0.011 | p < 0.001 (Table 5) | Single-digit difference |
| Women, SMM adjusted p, text vs Table 6 | p < 0.001 | p = 0.018 (Table 6) | Same OR and interval in both |
| Abstract fruit p-value vs Table 7 | p = 0.001 | p < 0.001 (Table 7) | Significance decision unchanged |
| Men, SMM adjusted p, text vs Table 5 | p < 0.001 | p = 0.004 (Table 5) | Significance decision unchanged |
| Table 1 education p-value | 0.002 | 0.00074 (Pearson chi-square) | Prints as 0.001 at three decimals |
| Table 4 white meat, unadjusted PR and interval | 0.993 (1.333-0.962) | Lower bound above the estimate and the upper bound | Log midpoint of the two bounds is 1.132 |

The other 37 checks reproduced: 17 are Table 1 to Table 3 blocks, 12 are Table 4 component rows, five are chi-square p-values (sex 0.00275, smoking 0.02538, alcohol 0.42869, T2D risk in men 0.11627 and in women 0.30975, all computed), and three are prevalence ratios whose interval and p-value agree (sofrito in Table 4, fruit and sofrito in Table 7). Near a rounding edge (within 0.01 percentage points of the nearest half-unit boundary, using the exact value from the printed counts): Table 2 males with low adherence, 184 of 490 at 37.6% (exact 37.551%, margin 0.001 points); Table 2 header counts 59 and 490 (10.747% and 89.253%, margin 0.003); Table 3 females with high adherence, 41 of 136 at 30.1% (30.147%, margin 0.003); Table 1 education high group, 98 at 50.3% (50.256%, margin 0.006); Table 1 education low group, 195 at 16.6% (16.553%, margin 0.003) and 275 at 23.3% (23.345%, margin 0.005); Table 4 sofrito row, 593 at 66.6% (66.554%, margin 0.004). All of these reproduce.

Other observations, with the reason each has no kernel verdict. (1) The Results sentence "non-smoking was associated with a 32.5% lower probability" does not match Table 7. The printed prevalence ratio of 0.798 gives 20.2% (computed), and 32.5% equals 1 minus the lower bound 0.675. The comparison needs a two-step derivation that the kernel bindings do not accept. (2) The Results sentence describing "lower SMM" with "a higher probability" is worded in the opposite direction to the printed unadjusted odds ratio of 1.088, which is above 1. No kernel mode tests wording. (3) The physical activity p-value in men is printed as 0.251. The Pearson chi-square gives 0.2453 and the likelihood-ratio chi-square gives 0.2509 (both computed). The footnote says only "Chi-squared test", so the likelihood-ratio variant explains the value. (4) Wald p values recomputed from the printed rounded intervals differ from the printed p by 0.001 in some rows (for example Table 4 fruits, printed 0.065 and recomputed 0.064). The rounding of the bounds overlaps the printed p in these rows, and the test is not stated. (5) The remaining prevalence ratios and odds ratios in Tables 4 to 8 were run through the same midpoint function and are consistent. They were not sealed individually.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Most percentage discrepancies are consistent with a one-digit difference. Table 1 education: 41 gives 3.48%, while 40 gives 3.40% and would reproduce the printed 3.4%, but 40 makes the block sum 1177, not the printed 1178, so the count and the percentage cannot both be right. The abstract: 1170 out of 1373 gives 85.2%, but Table 1 and the Results print 1178 and 85.8%. Table 3: the printed low-adherence total of 668 changes to 688 with one digit, and 688 reproduces both percentages (16.5% and 83.5% of 824). The sex-split totals in Table 4 (874 and 499) also require 688, since 379 men plus 495 women gives 874. Table 4 pastries: 62.2% would need a denominator between 830.5 and 831.9, while 37.4% needs 825.9 to 826.9, so no single denominator reproduces both printed values.

The men's unadjusted SMM p-value difference (0.011 against 0.001) is a single-digit change. The other matched differences are not: the men's BMI difference (0.062 odds ratio units) and WC difference (0.019) are larger than any rounding bound for the printed precision, and the women's SMM p-value (printed 0.001 in the text, 0.018 in Table 6) differs by more than one digit. No rounding reading reconciles these. For the white-meat row, the printed upper bound 0.962 equals the p-value printed in the next column. Swapping the two bounds does not reconcile the row, because the log-scale midpoint of 0.962 and 1.333 is 1.132 and not 0.993. For the education p-value, the Pearson, likelihood-ratio and exact tests give 0.00074, 0.00094 and about 0.0011 (computed), and all print as 0.001.

For the headline associations, the only sealed conflict is the abstract's fruit p-value (0.001 against p < 0.001 in Table 7), which does not change the printed significance decision.

## Falsification Checks & Alternative Explanations

Each discrepancy was rerun under the benign alternatives the paper does not rule out. Alternative denominators: Table 1 education (denominators 1189 to 1223 would be needed for 3.4%, but the printed block sums to 1178 with no missing row); Table 4 pastries (no single denominator reproduces both printed percentages); the abstract's 85.2% (only a count of about 1170 reproduces it). Alternative totals: the Table 3 kernel rerun with the low-adherence total set to 688 and denominator 824 returns REPRODUCED_CLEAN. Alternative rounding: no printed percentage in the sealed discrepancies lies within the half-unit tolerance of its recomputed value. Alternative model for the men's odds ratios: the Results describe a final model after WHR, body fat percentage and fat mass were removed. A different final model could produce different values. However, the sentence cites Table 5, Table 5 has one adjusted column, and the paper names no second adjusted model for men. The matching sentence for women reproduces every adjusted estimate and interval in Table 6. The alternative is therefore not supported by the paper.

Alternative interval method for the white-meat row: any interval method requires the lower bound to be below the estimate, so an asymmetric method does not explain it. Alternative test for the education p-value: the variants listed above do not give 0.002, and the other Table 1 categorical p-values reproduce with the Pearson chi-square.

Methods anchors checked: the statistical analysis paragraph confirms SPSS version 26 and EPIDAT version 3.1, the prevalence ratios use Poisson regression with robust variance, and missing data were excluded (complete-case analysis). Complete-case exclusion is stated, so it does not explain the percentage discrepancies, which involve printed counts and not missing data.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED covers 13 sealed discrepancies out of 50 kernel checks. The continuous means and standard deviations in Tables 1 to 3 have no kernel mode in this bundle. The multivariable estimates were checked only for agreement between each estimate, interval and p-value, and the models were not refitted. The Results text beyond the sentences quoted above was read but not tested, and the study design (cross-sectional, convenience sample) is outside the scope of a deterministic check. The headline dietary associations are not overturned: the sofrito adjusted prevalence ratio of 0.817 and its p-value of 0.028 are consistent with the printed interval, and the fruit association's significance is unchanged. The bundle severity tier is recorded as tier 2. The individual findings range from a 0.08-point percentage discrepancy (Table 1 education) to text-to-table differences of up to 0.062 odds ratio units.
