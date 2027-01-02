# Audit Report: Association between fundamental motor skills and executive function in preschool children: A cross-sectional study

- Work ID: `educ-pmc9453748`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.978994`
- PMCID: `PMC9453748`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9453748` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9453748&retmode=xml` (SHA-256: `42e568a474ed5926715288bc2bf4f7a67bded23357b8b0810c9ab313b294169d`)

The target is a cross-sectional study of 394 children aged 4.07 ± 0.76 years in four urban and two rural preschools. Fundamental motor skills were measured with the Test of Gross Motor Development-2 and executive function with the NIH Toolbox Cognition Battery. Associations were estimated with partial correlations (Table 2) and ordinary least squares regressions (Table 3) that control for age, sex, BMI and setting. The Results state that 182 children (46.2%) were girls and 212 (53.8%) were boys, which sums to the analysed total of 394. The source is the PubMed Central JATS full text. The source lists no supplementary file, so none was retrieved. The source contains three tables: Table 1 (descriptive statistics, 11 printed values), Table 2 (21 partial correlations with significance stars) and Table 3 (39 coefficient rows across four outcomes and two models). Printed p values are given to three decimals or as thresholds. Table 2 prints no p values.

## Audited Claims & Verbatim Quotes

The audited statements are the descriptive percentages in Table 1, the sample counts in the Results, the correlation and standardized coefficients in the Abstract and Results, and every coefficient row of Table 3.

- Table 1: "Sex (girls) 46.20%" and "Setting (urban) 67.30%".
- Results: "of which 182 (46.2%) were girls and 212 (53.8%) were boys."
- Methods: "Finally, 394 children were considered in the present study," preceded by "(4) complete all measurements."
- Results and Abstract: "r = 0.33, p < 0.001" for total FMS with total EF, and "β = 0.37, p < 0.001" for the Model 2 total FMS coefficient.
- Table 3 rows: for example "Total FMS 1.763 0.257 0.373 6.862 <0.001", "Locomotor 0.829 0.210 0.213 3.945 <0.001" and "Object Control 0.789 0.286 0.168 2.759 0.006".

## Deterministic Forensic Verification

The kernel sealed 14 checks: 12 reproduce and 2 are discrepancies.

- Regression rows (10 sealed, `regression_consistency`): B, SE, t and p were checked for ten Table 3 rows, using a normal reference because the residual degrees of freedom are not printed. All ten reproduce within the half-unit rounding bounds of B and SE, and the normal-reference p values reproduce the printed p at its precision. The same rows also reproduce with a t distribution at the residual degrees of freedom implied by N = 394 and the listed predictors (387 to 389).
- Text against table (2 sealed, `claim_consistency` matched): r = 0.33 in the Results against Table 2 (both 0.33, tolerance 0.01), and β = 0.37 in the Results against 0.373 in Table 3 (gap 0.003, tolerance 0.0055). Both pass.
- Contingency (1 sealed, discrepancy): Table 1 prints girls as 46.20%. The Results give 182 of 394. 182/394 = 46.1929%, which rounds to 46.19 at two decimals. The gap of 0.0071 points exceeds the 0.005 half unit. No count over the denominator 394 reproduces 46.20.
- Grim (1 sealed, discrepancy): Table 1 prints urban setting as 67.30% with no count. At n = 394, the two nearest counts give 265/394 = 67.26% and 266/394 = 67.51%. Neither rounds to 67.30. The implied count, 0.6730 × 394 = 265.16, is not an integer.

Hand recomputations that were not sealed:

- Table 3 (39 rows): t was recomputed as B/SE for every row. Each printed t lies inside the rounding bounds of its B and SE. Each printed p reproduces at its printed precision from the printed t, except four Setting rows (listed under near-threshold below).
- Standardized betas (39 rows): each printed β was recomputed as B × SD(predictor) / SD(outcome), using the SDs in Table 1 and sqrt(p(1 − p)) for the binary predictors. All 39 fall inside the rounding bounds of the printed SDs.
- Adjusted R² (8 models): recomputed from the printed R² and N with the listed predictor count. Seven reproduce at three decimals. The Model 1 working memory value reproduces only if R² lies between 0.2725 and 0.2729, which is inside the printed rounding of 0.273.
- Table 2 (21 correlations): stars were checked against t = r·√388 / √(1 − r²). All 21 match the printed legend (* p < 0.001, # p < 0.01, $ p < 0.05).
- Table 1: total FMS 34.29 equals 17.44 + 16.85 exactly. Total EF 177.76 against the sum of its three task means 177.75 differs by 0.01, inside the combined rounding of the three printed means. N = 394 and the age 4.07 ± 0.76 match the text.

Near-threshold rows (not sealed):

- Table 3, Model 1, sex, inhibition control (t −2.450, p 0.015) and Model 1, setting, working memory (t 1.977, p 0.049): the normal reference gives 0.014 and 0.048, so these two rows depend on the t distribution. The t distribution at 389 residual degrees of freedom, which follows from N and the listed predictors, reproduces 0.015 and 0.049. They are not sealed because the residual degrees of freedom are not printed.

- Table 3, Model 1, setting, total EF: B 4.598, SE 3.563, t 1.291, p 0.198. The printed t alone gives p = 0.19747, which rounds to 0.197. The rounding bounds of B and SE give p between 0.19754 and 0.19776, which rounds to 0.198. Inside rounding.
- Table 3, Model 2, setting, inhibition control: printed t −0.584 gives p = 0.55956 (0.560 at three decimals); the bounds of B and SE give 0.55909 to 0.55966, which includes the printed 0.559.
- Table 3, Model 1, setting, cognitive flexibility: printed t 0.296 gives p = 0.76739 (0.767), printed p 0.768; the bounds give 0.76753 to 0.76814.
- Table 3, Model 2, setting, cognitive flexibility: printed t −1.007 gives p = 0.31456 (0.315), printed p 0.314; the bounds give 0.31386 to 0.31444.
- Table 2 and Table 3 stars: the Table 3 rows printed as "0.001 #" (total EF Model 1 sex; cognitive flexibility Model 2 sex) have p below 0.001 under the legend, which assigns the "*" mark to that range. The stars are a labelling convention, not a kernel check.
- Results text: "r from 0.12 to 0.25" for the locomotor and object control correlations. Table 2 prints 0.26 for locomotor with inhibition control. The gap of 0.01 equals the sum of the two half units, so it is inside tolerance.

Rows run and counts: 14 kernel checks sealed (12 pass, 2 discrepancies); 39 Table 3 rows, 21 Table 2 correlations and 11 Table 1 values were recomputed by hand.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For girls, the printed 46.20% implies 182.03 of 394 children. The count of 182 gives 46.19%, so the printed count and denominator agree with the text. Only the second decimal of the printed percentage differs. For urban setting, the printed 67.30% implies 265.16 of 394 children, which no whole count reproduces. The nearest counts give 67.26% (265) and 67.51% (266). The figure is a schematic of the two percentage checks. No figure image from the paper was used, and no value was read from a figure.

Values are labelled as follows. Printed values are those in the source text and tables. Derived values are the percentages, t-statistics, p values, betas and adjusted R² recomputed here from printed numbers. No value was read off a figure image.

Sensitivity to denominators: for girls, denominators 393, 394 and 395 give 46.31%, 46.19% and 46.08%, so none reproduces 46.20%. For setting, denominators 393 and 395 give 67.43%, 67.18%, 67.09% and 67.34% for the candidate counts, so none reproduces 67.30%.

## Falsification Checks & Alternative Explanations

Girls (46.20%). The alternative readings considered were a different denominator (393 or 395), a different count (181 or 183) and rounding of the percentage at one decimal. Under one decimal, 46.2% is reproduced, which is the reading the Results use. The table prints two decimals, and the difference is at the second decimal. The paper does not mention missing data for this variable. Its Methods state that 394 children were considered and that inclusion required "complete all measurements." No benign alternative reproduces the printed two-decimal value, so the check is sealed.

Setting (67.30%). A smaller denominator can reproduce 67.30%. For example, 107 of 159 gives 67.30%. Such a denominator would mean that between 24 and 235 children lacked a recorded setting. The paper prints no missing count for setting, states that the analysed children completed all measurements, and reports 394 as the analysed total. The check therefore assumes the denominator is 394. If the setting data were in fact incomplete in a way the paper does not report, this finding would not stand and should be re-examined. At one decimal, 265 of 394 is 67.3%, so both Table 1 percentages are what one-decimal values with a zero added would look like. The paper does not say this, and the table prints two decimals. No single denominator from 10 to 473 reproduces both 46.20% and 67.30%. The check is sealed on that stated assumption and classed as minor rounding (tier 3).

Regression p values. The paper prints no residual degrees of freedom. The ten sealed rows use a normal reference, and each reproduces its printed p at the printed precision. The same rows reproduce under a t distribution with 387 to 389 residual degrees of freedom, so the sealed results do not depend on the exact df. The two rows that reproduce only under the t distribution are not sealed, as stated above.

Text against table. The Results "from 0.12 to 0.25" statement differs from the largest printed value (0.26) by one unit in the second decimal. That gap is inside the two-half-unit tolerance, so it is reported and not sealed.

## Limitations & Scope of Verdict

The audit covers the PubMed Central full text and the three tables as printed there. No supplementary file was listed, and no supplementary material was retrieved. The raw data were not retrieved; the paper states they are available from the authors on request. Residual degrees of freedom are not printed. The sealed regression rows use a normal reference, and two rows that depend on the t distribution are not sealed. Table 2 prints stars only, so those values were checked by hand, not by a kernel check. The setting finding depends on the stated assumption that all 394 analysed children have a recorded setting.

The verdict is FINDING_CONFIRMED on two Table 1 percentage discrepancies, both at the second decimal. Both are descriptive demographic values, and both are recorded with headline impact does_not_affect_headline. The headline results (the total FMS correlation, the total FMS regression and the locomotor and object control regression coefficients) reproduce within rounding. The verdict is limited to the reproduction of the printed values and does not address the design, measurement or interpretation of the study.
