# Audit Report: A spotlight on preschool: the influence of family factors on children's early literacy skills

- Work ID: `educ-pmc3994054`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0095255`
- PMCID: `PMC3994054`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3994054` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3994054&retmode=xml` (SHA-256: `a12c2a4a07ee647aa1046625128f2ae48777a9a54d8659939e5d5e6976b77bc1`)

The study is a longitudinal report published in 2014. It follows 102 children (46 girls, 56 boys) from Preschool to the end of Year 1, and classifies them into high-risk (three or more family risk factors, N = 33) and low-risk (N = 69) groups. Pre-literacy measures were taken at four time points, RAN at the end of Kindergarten, and literacy outcomes at the end of Year 1. The analysed sample is the 102 children left after 14 family withdrawals, 6 families providing no data, 20 families removed for developmental conditions and 20 children with incomplete tasks, as stated in the Participants section. Supplementary Tables S1 to S3 were not retrieved, and no raw data or analysis scripts were available, so no coefficient in the paper could be recomputed from source data.

## Audited Claims & Verbatim Quotes

The audited claims are the printed statistics in the Results, the classification percentages in Table 6 and the abstract, and the Table 1 demographic counts.

The first finding concerns the results sentence on early non-readers: "proportion of early non-readers, i.e., p (High-risk) = .56 and p (Low-risk) = .10". The high-risk group is printed as N = 33 in Table 3 ("High-risk ( N = 33)"). The low-risk value is printed as N = 69 in the same table.

Table 1 prints counts that sum to the sample of 102 in each of its three blocks (mother's education, school SES and family risk), with percentages given to one decimal. The F and chi-square statistics in the Results text were each checked against their printed degrees of freedom. The abstract values (sensitivity .85, specificity .90, overall .88) match the T3 additional-factor row of Table 6 at the printed precision (85.0%, 90.3%, 88.2%).

## Deterministic Forensic Verification

Twelve checks are sealed. One is a sealed discrepancy and eleven reproduce.

1. GRIM on the high-risk proportion of early non-readers (`chk_grim_high_risk_nonreader_proportion`): n = 33 from Table 3, printed value 0.56 at two decimals, binary indicator (items per score 1). Every whole count k from 0 to 33 gives k/33; k = 18 gives 0.5455 (printed 0.55) and k = 19 gives 0.5758 (printed 0.58). No integer count prints as 0.56. Verdict: ARITHMETIC_IMPOSSIBILITY, sealed as provisional.
2. Eight F and chi-square p-values were recomputed from their printed statistics and degrees of freedom: F(2,200) = 6.84 (p = .001), F(5,96) = 5.70 (p < .001), F(4,97) = 7.05 (p < .001), F(4,97) = 10.99 (p < .001), F(2,99) = 21.67 (p < .001), F(1,100) = 22.65 (p < .001), F(1,100) = 5.70 (p = .019) and chi-square(3) = 6.95 (p = .073). Each reproduces at its printed precision.
3. Table 1 blocks: the mother's education counts (3, 14, 21, 14, 28, 22) sum to 102, and the school SES (18, 44, 40) and family risk (22, 80) blocks also sum to 102. Each printed percentage reproduces at one decimal.

Beyond the sealed checks, the following values were recomputed and reproduce. The partial eta-squared values for the F tests follow from the printed F and df (for example 6.84 x 2 / (6.84 x 2 + 200) = .064), with one exception: the T1 PA comparison, F(1,100) = 22.65, gives 22.65 / 122.65 = .1847, which rounds to .185, while the paper prints .184. No kernel check can test partial eta-squared, so this row is listed and not sealed. The F(4,97) = 10.99 statistic gives R-squared .31, matching the text's 31 percent. The F(5,96) = 5.70 statistic gives R-squared .23, matching the text's 23 percent. The F(2,99) = 21.67 statistic gives R-squared .30 and adjusted .29, matching Table 4's adjusted .29 for the T1 child set. The classification counts behind Table 6 fit group sizes 40 (below average) and 62 (above average): all 18 printed sensitivity, specificity and overall values at each time point reproduce at the printed precision, for example 19/40 = 47.5%, 48/62 = 77.4% and 67/102 = 65.7%. The chi-square values at T1 and T3 add to the printed totals (18.96, 16.13, 35.09 and 44.20, 6.95, 51.15), and the T3 pair 46.61 and 17.53 sums to 64.14 against a printed 64.13, inside the half-unit rounding of the two printed values.

Rows that were checked and not sealed, with the reason:

- Table 4 against Table 5 step 1, T1 to T3. The same predictor sets are printed with different standardized coefficients: T1 letter knowledge .45 (Table 4) and .41 (Table 5a); T1 sentence recall .25 and .19; T2 sentence recall .23 and .18; T2 PA .21 and .14; T3 oral language .26 and .11; T3 RAN .26 and .33. The adjusted R-squared values agree (.29, .48 and .44). The paper describes Table 4 as stepwise and Table 5 as hierarchical, and states neither that the two are the same estimate nor the N used. No standard errors are printed, so the coefficients cannot be recomputed. Listed, not sealed.
- Table 4, oral language at T3: t = 3.12 with 97 degrees of freedom gives a two-sided p of 0.0024, which the printed legend would mark with two stars (p < .01). The table prints one star. The significance decision is unchanged, so the row is listed, not sealed.
- The Table 5 step 2 entries with one star: school SES at step 2 of 5a (t = 1.99, df 96) gives p = 0.0494, consistent with one star. Family history and parents' PA entries reproduce their stars at their t values.
- The Table 2 and Table 3 means and standard deviations were not tested, because no overall mean with its n is printed for the pre-literacy or early literacy blocks, and the weighted-mean rule needs that n.
- The RAN comparison (p = .512) was recomputed by hand from the Table 2 means and standard deviations (97.74, 15.73, N = 69 against 95.64, 13.65, N = 33), which give p = .513, consistent with rounding of the inputs. The bootstrap confidence intervals in the pairwise comparisons were not recomputed, because the raw scores are not available.
- The classification percentages in the Discussion (65.7%, 82.4%, 77.5%, 47.5%, 77.5%) match Table 6 and were not sealed separately, because they repeat the same printed values.

Summary of rows: 12 checks were sealed (1 discrepancy, 8 F and chi-square reproductions, 3 contingency reconciliations). Two Table 4 and Table 5 coefficient comparisons and one star row are listed unsealed. The checks list above is the authority for the count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the high-risk proportion, the printed .56 can arise only from a denominator other than 33. The paper states that the final sample of 102 children completed the literacy tasks, and it prints N = 33 for the high-risk group in Table 2, Table 3 and the Results. A denominator of 32 (18/32 = 0.5625) would print .56, but no missing-data statement for this measure supports it. If the value is a rounding artefact of a different count, the closest whole counts are 18 of 33 (.55) and 19 of 33 (.58); neither is printed. The value therefore does not change the group comparison, because the paper's conclusion rests on the much larger difference in early non-reader share (p = .10 in the low-risk group, which reproduces as 7 of 69).

The sensitivity bound for the proportion is one count: moving from 18 to 19 children changes the printed value by .03, and moving from 33 to 32 denominators changes it by a comparable amount. Neither is stated in the paper.

## Falsification Checks & Alternative Explanations

The GRIM check assumes a binary indicator for each child (non-reader or not). The paper's wording ("proportion of early non-readers") implies that each child is either counted or not, so the items-per-score setting of 1 is the only one consistent with the text. The denominator is the printed group N, and the paper states that all 102 children completed the literacy measures and that missing pre-literacy scores were replaced only for the T1 to T3 tasks, which are not the source of this proportion. No benign alternative is stated for this value, so the discrepancy stands as provisional.

The F and chi-square checks assume the printed degrees of freedom, which follow from N = 102 and the number of predictors or groups stated in the text. The F(2,200) and F(1,100) checks use the mixed-design and between-group degrees of freedom given in the text. The paper states that the analyses were run in SPSS 19 and checked with robust tests, and that at least two of three robust tests had to confirm each result. Where the paper reports a robust test that failed, it states so; the sealed rows are the standard parametric statistics.

The Table 4 and Table 5 coefficient differences were not sealed because the paper does not state that the stepwise and hierarchical models are the same estimation, and the tables print no N or standard errors. Alternative explanations include different predictor handling in the stepwise procedure, different coding of the predictors, or a different sample for the stepwise run. The adjusted R-squared agreement favours the view that the same fit is reported, but this cannot be settled from printed values.

The star discrepancy in Table 4 (oral language, T3) can be explained by a table that uses a legend based on a different threshold than the one printed. Its significance decision is the same at either marking.

The paper states that missing scores were replaced by group means for T1 to T3 measures, and that a median split defined the risk groups. These choices affect the group sizes only through the stated N values, which the sealed checks use directly.

## Limitations & Scope of Verdict

The verdict covers the JATS full text and its printed tables, statistics and text values. Supplementary Tables S1 to S3 were not retrieved, so the correlation matrices and the factor structure of the parental self-efficacy scale were not checked. No raw data or analysis scripts were available, so no regression, classification or bootstrap result could be recomputed from source. Figure 1 was not examined for plot geometry.

The one sealed discrepancy is an arithmetic statement about a printed proportion. It is provisional: it reflects the paper's printed N and the statement that all 102 children completed the measures, and a different denominator stated by the authors would clear it. Its effect on the paper's conclusions is small. The unsealed coefficient differences in Table 4 and Table 5 could affect the regression interpretation if they were found to be different estimates, and the scope of this verdict does not settle which values are correct.

The checks run were 12 sealed and the rows above were listed without sealing. The verdict is limited to these checks and does not assess the study design, the choice of predictors or the validity of the measures.
