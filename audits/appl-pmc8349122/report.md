# Audit Report: Strengthening Nutrition Interventions in Antenatal Care Services Affects Dietary Intake, Micronutrient Intake, Gestational Weight Gain, and Breastfeeding in Uttar Pradesh, India: Results of a Cluster-Randomized Program Evaluation.

- Work ID: `appl-pmc8349122`
- Track: `applied-econ`
- DOI: `10.1093/jn/nxab131`
- PMCID: `PMC8349122`
- Journal: The Journal of nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc8349122` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8349122&retmode=xml` (SHA-256: `f70b35f7959d2336366231b23816138832b55e8d37c7e4fb45a7373f91da3938`)
- `ctgov_nct03378141` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03378141` (SHA-256: `324c195dde16742f360f625b2bc881113bba8718f2493d7ba252313f71cf6de9`)

The target paper reports a cluster-randomized program evaluation in Uttar Pradesh, India. Thirteen matched pairs of blocks (26 blocks in two districts) were randomized to a nutrition-intensified antenatal care arm (I-ANC) or a standard antenatal care arm (S-ANC), with 182 villages sampled for repeated cross-sectional surveys at baseline (2017) and endline (2019). The printed sample sizes in Table 2 are 333 and 334 pregnant women and 904 and 934 recently delivered women at baseline. A separate repeated-measures study enrolled 496 women (251 and 245), while the abstract reports n = 400 for that study. The trial is registered as NCT03378141. This bundle uses the JATS full text as its source. The registry record was not used for any check in this bundle.

## Audited Claims & Verbatim Quotes

Claim 1, Results text on iron-folic acid (IFA) tablet consumption. The text states: "Consumption of ≥100 IFA tablets was nondifferential and low in both areas (27% in I-ANC and 23% in S-ANC areas)." The Figure 2 caption states: "Percentage that consumed ≥100 IFA tablets: 8.0% compared with 7.0% at baseline and 26.0% compared with 23.2% at endline for I-ANC and S-ANC, respectively." Both locations describe the endline value for the I-ANC arm. The text prints 27% and the caption prints 26.0%. The check is sealed as chk_claim_ifa100_endline_text_vs_caption.

Claim 2, Table 3, rows "Weight gain" and "Taking IFA". Both rows sit in the block "Received counseling on maternal nutrition and breastfeeding practices", so they report the share of women who were counseled on each topic, not weight gain or tablet consumption. The Weight gain row reads: "Weight gain, % 17.9 19.8 50.3** 40.2 11.7 ± 3.7***". The Taking IFA row reads: "Taking IFA, % 70.8 73.7 89.4*** 80.9 11.0 ± 3.7***". The footnote defines the stars for difference-in-difference estimates as "* P < 0.05, ** P < 0.01, *** P < 0.001". The checks are sealed as chk_nhst_t3_weight_gain_three_star_did and chk_nhst_t3_taking_ifa_three_star_did.

Claim 3, abstract and Methods sample for the repeated-measures study. The abstract prints n = 400. The Methods state that 496 women were recruited (251 and 245), and the trial profile section states that this study "experienced some loss to follow-up due to miscarriages, mother or child deaths, refusals, migrations, or early deliveries". The analysed n of 400 is therefore consistent with the paper's own account of attrition. It is not sealed, and the analysed count is not printed in the text.

Claim 4, Methods on the difference-in-difference model. The paper states that the repeated cross-sectional impacts were estimated with the "Stata diff command" and a cluster robust estimator "using df appropriate for the number of blocks given that the arms were allocated to blocks". No exact degrees of freedom are printed, and no tailedness or multiple-comparison correction is stated.

## Deterministic Forensic Verification

Three checks are sealed and all three fail in the kernel.

Table 3 difference-in-difference rows. I ran all 14 rows in the difference-in-difference column. For each, I computed z as the printed difference divided by the printed SE, then compared the printed stars with two-sided and one-sided normal p values and with a t distribution at 24 degrees of freedom, which is an illustration only because the df is not printed. Ten rows reproduce their printed stars under a two-sided normal reference. Four rows do not: Visited at home by AWW (14.4 ± 4.3, printed **, normal two-sided p = 0.0008), Visited at home by ASHA (6.8 ± 2.6, printed *, normal two-sided p = 0.0089), Weight gain (11.7 ± 3.7, printed ***, normal two-sided p = 0.0016, one-sided p = 0.0008) and Taking IFA (11.0 ± 3.7, printed ***, normal two-sided p = 0.0029, one-sided p = 0.0015). The Taking IFA row fails under every tail choice and every degrees of freedom tested, so it is sealed. The Weight gain row fails the two-sided test at any degrees of freedom and is also sealed. It passes only as a one-sided test with a near-normal reference, which the paper does not state and which the next section shows is incompatible with the AWW row of the same table. The AWW and ASHA rows carry fewer stars than a normal reference would give, and they match a t distribution with 24 degrees of freedom. They depend on a df the paper does not print, so they are listed as unsealed below.

Text against table and figure. I compared the text with Table 2, Table 3, Table 4 and the Figure 2 caption at printed precision. The following agree within rounding: the VHND participation values (59% and 48% text; 59.2 and 48.3 table); individual counseling (52% and 43%; 52.2 and 42.9); group counseling (44% and 33%; 44.2 and 33.0); home visit difference-in-difference values (14 and 7 points; 14.4 and 6.8); counseling differences (10 to 23 points; 9.9 and 23.2); counseling on IFA (11 points; 11.0); counseling on calcium (14 points; 14.0). The abstract value of 14.1 points for calcium is the effect on receipt of calcium supplements (Figure 3; "14 pp" in the Results text). It is a different outcome from the Table 3 counseling row, so the two are not compared. The text value of 57% for the ASHA four-visit share is 56.5 in the table, a gap of 0.5, also within tolerance. The sentence on ANC coverage (41% to 44% in the first trimester; about one-fourth with four or more visits) agrees with Table 3.

Count sums. Education shares in Table 2 sum to 99.9, 100.1, 100.0 and 99.9 across the four columns. Caste shares sum to 99.9, 100.0, 100.1 and 100.0. BMI categories sum to 100.1 (I-ANC) and 100.0 (S-ANC). Tertiles sum to 99.9 or 100.0. Gestational-trimester shares sum to 100.0 in both arms. All of these are within the combined rounding of their printed values, so none is a finding.

Leads from the pre-screen. The script flagged one item: Table 2, I-ANC column, "Household food secure, %" printed as 83.1 with n = 333. The values 276/333 = 82.9% and 277/333 = 83.2% do not print 83.1. The value does fit a base of 332 (276/332 = 83.13%) or 331 (275/331 = 83.08%). The paper prints no missing-data count for this row, so I cannot determine which base was used. It is listed as unsealed. The other 15 percentages in that column fit n = 333, and the S-ANC value of 83.5 fits n = 334 (279/334 = 83.53%).

Difference-in-difference estimates in Tables 3 and 4 are regression estimates. The Methods state that models were adjusted for gestational age and for infant age and sex, and that standard errors are clustered. Raw differences of means cannot reproduce them exactly (for example, the raw Taking IFA difference is 11.4 against a printed estimate of 11.0), so they are not tested as sums of raw means.

Percentages without printed counts. Table 3 and Table 4 percentages have no printed counts. With groups of 904 to 934 women one person is about 0.11 points, so almost any one-decimal percentage is reachable and a count test has little power. These rows were not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 3 Taking IFA row, the printed difference is 11.0 and the printed SE is 3.7. The ratio 11.0 / 3.7 = 2.973 is derived here and is not printed. Its two-sided normal p-value is 0.0029, with a range of 0.0025 to 0.0035 over the rounding bounds of both printed values. Its one-sided p-value is 0.0015, with a range of 0.0012 to 0.0018. Both are above the 0.001 that the three-star mark requires. Under a t distribution with 24 degrees of freedom, the two-sided p-value is 0.0066. For a two-sided normal test, p below 0.001 requires |z| of at least 3.29, which is a difference of 12.2 points at SE 3.7, or an SE of at most 3.34 at difference 11.0. Neither counterfactual is printed in the paper.

For the Table 3 Weight gain row, the printed difference is 11.7 and the printed SE is 3.7, so the derived ratio is 3.162. Its two-sided normal p-value is 0.0016, with a range of 0.0013 to 0.0019 over the rounding bounds. Under a t distribution with 24 degrees of freedom it is 0.0042. Three stars at SE 3.7 would again need a difference of 12.2 points. The one-sided normal p-value is 0.0008, which would carry three stars. Under that same one-sided normal reading the AWW row (14.4 ± 4.3) has p = 0.0004 and would also carry three stars, but it is printed with two. I searched one-sided and two-sided tests at every df from 2 to 399 and at the normal limit, using the rounding bounds most favourable to the paper. No single combination gives three stars for Weight gain and only two for the AWW row.

For the Results text and Figure 2 caption, the printed values differ by 1.0 percentage point. Each value carries a rounding half-unit of 0.5 (text) and 0.05 (caption), so the largest explainable gap is 0.55 points. Setting the text value to 26% would bring the two locations into agreement. Keeping the text at 27% would require the caption to print about 26.5 or higher.

None of the three discrepancies changes the direction of any result. Both counseling differences remain significant at the 0.01 level under every test shown above, and the text's statement that consumption of at least 100 tablets was low and similar across arms holds for both 26.0% and 27%.

## Falsification Checks & Alternative Explanations

For the Taking IFA star check, I reran the kernel under each benign alternative the paper does not rule out. Two-sided and one-sided tests both fail. A t distribution at 24 degrees of freedom fails, and any other degrees of freedom would give a larger p-value than the normal reference, so the result does not depend on df. Corrections for the 14 difference-in-difference rows would only raise p-values. Rounding bounds of the printed difference and SE fail at both extremes. The paper prints the three-star footnote without naming a test, so the two-sided normal reference is the conventional default and is not the only defensible one; the check fails under the one-sided alternative as well, so the verdict is unchanged.

For the Weight gain star check, a two-sided test fails at any degrees of freedom and at both rounding extremes, and a multiple-comparison correction would only raise the p-value. A one-sided normal test is the one reading that gives p below 0.001. The paper never states a one-sided test, says its df follow the number of blocks (26 blocks, far from a normal reference), and prints an AWW row that the one-sided normal reading does not fit. The two-sided result is therefore sealed.

For the text and caption check, the alternatives are a different denominator, a different population or a different definition for the two locations. The paper prints the same endline, arm and outcome label for both, and neither location states a different population or denominator, so these alternatives are not supported by the text. Rounding cannot account for a gap of 1.0 point against a tolerance of 0.55.

Items not sealed, with the reason for each:

1. Table 3, Visited at home by AWW (14.4 ± 4.3, printed **). Normal two-sided p is 0.0008, which would carry three stars. A t distribution at 24 degrees of freedom gives 0.0027 and two stars. The degrees of freedom are stated only as "appropriate for the number of blocks", so the result depends on an unstated df.
2. Table 3, Visited at home by ASHA (6.8 ± 2.6, printed *). Normal two-sided p is 0.0089, which would carry two stars. A t distribution at 24 degrees of freedom gives 0.0152 and one star. Same reason as item 1.
3. Table 2, I-ANC "Household food secure, %" printed as 83.1 with n = 333. No base of 333 gives 83.1, and bases of 332 and 331 do. The paper prints no missing-data count for this row, so the denominator cannot be determined and no deterministic check applies.
4. Abstract n = 400 for the repeated-measures study against 496 enrolled (Methods). The paper reports loss to follow-up for that study but does not print the analysed count. Explained by the paper's account of attrition.
5. Figure values (Figures 2 to 5, including the IFA and calcium received and consumed counts, early breastfeeding, exclusive breastfeeding and gestational weight gain). These values are in figure images that I did not read, so they are not tested.

Row counts by script after the final edit: Table 3 difference-in-difference rows run 14, reproduce their printed stars under a two-sided normal reference 10, differ under that reference 4, and sealed 2 (the other 2 carry fewer stars, not more). Table 2 and Table 3 percentage leads run 1, unsealed. The text-against-table comparisons listed above were checked by hand at printed precision; all are within tolerance except the sealed claim.

## Limitations & Scope of Verdict

This verdict rests on three sealed checks. One is a disagreement between the Results text and a figure caption about the same endline value. The other two are significance marks in Table 3 that the printed SEs do not support. None changes the direction of the reported results. The audit could not recompute the regression-based difference-in-difference estimates from raw data, the figure values, or the analysed sample size for the repeated-measures study, because those values are not printed in the text or tables. Percentages without printed counts were not tested as checks. The Table 2 lead and the two unsealed star rows depend on denominators and tests the paper does not state, and they are reported here without a verdict. The audit does not assess the quality of the intervention or the study design.
