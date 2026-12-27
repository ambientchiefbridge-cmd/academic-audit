# Audit Report: Gardening and subjective cognitive decline: a cross-sectional study and mediation analyses of 136,748 adults aged 45+ years

- Work ID: `nutr-pmc11149237`
- Track: `nutrition-epi`
- DOI: `10.1186/s12937-024-00959-9`
- PMCID: `PMC11149237`
- Journal: Nutrition Journal

## Target Work & Canonical Source Anchors

- `pmc_pmc11149237` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11149237&retmode=xml` (SHA-256: `616e6e38c7e77c59952f22525eb5683fd67072f9b44d141bbd67733f83c2b9fc`)

The paper is a cross-sectional analysis of 136,748 adults aged 45 years and older from the 2019 Behavioral Risk Factor Surveillance System (BRFSS) cognitive decline module. Participants were grouped as non-exercisers (n = 41,846), gardeners (n = 12,705) and other exercisers (n = 82,197). Outcomes were subjective cognitive decline (SCD, 14,909 cases) and SCD-related functional limitations (6,611 cases). Odds ratios came from logistic regression with survey weighting, and mediation analyses tested energy expenditure, depression and fruit and vegetable intake. The analytic sample of 136,748 follows from the stated flow: 225,150 minus 15,670, 71,775, 325 and 632 excluded participants.

The supplementary material (Supplemental Tables 1 to 4, a .docx file) was not retrieved. Prevalence ratios, the sensitivity analyses and the state-stratified results that appear only there are not tested in this bundle.

## Audited Claims & Verbatim Quotes

The audit covered the odds ratios and confidence intervals in Table 2 and Table 4, the significance markers in Table 4, the subgroup and total counts in Tables 1, 2 and 4, the mediation proportions in Table 3, and the numbers repeated in the abstract and results text.

The one failing row is the Table 4 race stratum "Other" for SCD-related functional limitations, printed as "0.66 (0.38, 1.16) *". The table footnote reads "*Compared with the non-exercisers group: P < 0.01. Missing data were not presented". The interval includes 1, so the starred significance claim conflicts with the printed interval. The quotations are stored in `proof.json` with their verified source locators.

The abstract figures match Table 2, Model 2: gardeners vs non-exercisers, OR 0.72 (95% CI 0.62 to 0.83) for SCD and OR 0.57 (95% CI 0.44 to 0.73) for SCD-related functional limitations. The percentage reductions in the discussion, 28% and 43%, equal 1 minus 0.72 and 1 minus 0.57. The mediation percentages quoted in the abstract and results (39.0%, 21.5%, 3.4%, 58.0% and 14.9%) match Table 3.

## Deterministic Forensic Verification

Odds ratio rows. The log-scale midpoint and interval-significance kernel (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, two decimals) was run on all 28 printed odds ratios with 95% intervals: 8 rows from Table 2 and 20 rows from Table 4. Twenty-seven rows pass. One row fails: Table 4, race "Other", SCD-related functional limitations, OR 0.66 (0.38, 1.16). That row is sealed as FINDING_CONFIRMED. Of the 27 passing rows, 18 carry a P < 0.01 marker (9 SCD and 9 functional limitation rows in Table 4). All 18 have intervals that exclude 1 and Wald p values below 0.01 (derived values range from 3 x 10^-7 to 0.0088). The Table 2 rows are all below P < 0.0001, matching the footnote. Table 4 row "Other", SCD: OR 0.75 (0.49, 1.15) is unstarred; its Wald p is 0.19 (derived). No passing rows were sealed.

Counts. Table 1 block counts sum to the group totals in all four blocks (age, education, ethnicity and income): 41,846, 12,705 and 82,197, which add to 136,748. The Table 2 SCD counts (6,357 + 1,124 + 7,428) sum to 14,909, and the functional limitation counts (3,512 + 350 + 2,749) sum to 6,611. In Table 4, the strata of each variable sum to N = 54,551 after the missing counts from Table 1 are removed: age 15,814 + 38,019 = 53,833 = 54,551 - 718; education 24,244 + 30,115 = 54,359 = 54,551 - 192; race 43,670 + 9,892 = 53,562 = 54,551 - 989; sex 21,061 + 33,490 = 54,551; BMI 13,147 + 41,404 = 54,551. These are count-only sums and are not sealed.

Mediation. The Table 3 proportions were checked against 1 minus ln(adjusted)/ln(total) on the log scale, with half-unit bounds on each printed effect. All six printed proportions fall inside the derived bounds: energy expenditure 39.0 for SCD (derived 36.4 to 42.7) and 58.0 for functional limitations (56.2 to 59.3); depression 21.5 (16.7 to 24.0) and 14.9 (11.1 to 16.1); fruit and vegetables 3.4 (0.0 to 8.2) and 1.6 (-2.9 to 2.8). The paper does not state the formula used by the SAS macro, so these results are not sealed.

Rows run and sealed: 28 odds ratio rows run; 27 pass; 1 fails and is sealed; 0 passing rows sealed. Counts: 1 sealed check in total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed interval gives a log-scale standard error of ln(1.16/0.38)/3.92 = 0.2847 (derived). The Wald z is ln(0.66)/0.2847 = -1.458, and the two-sided normal p is 0.144 (derived). The kernel's Wald p is 0.1444. The z form used for Mplus-style odds ratios, (OR - 1)/(OR x ln(upper/lower)/3.92), gives z = -1.809 and p = 0.070 (derived). Neither value is near the printed P < 0.01.

Rounding bounds. Each printed value was moved by half a unit in the second decimal (0.005) on a 3 x 3 x 3 grid of ratio and limits. The implied Wald p ranges from 0.131 to 0.158 (derived). No value within the printed rounding reaches P < 0.01.

What would reproduce the marker. A p of 0.01 at OR 0.66 requires a log-scale standard error of 0.1613 (z = 2.576). That would correspond to an upper limit of about 0.91 instead of 1.16, with the lower limit near 0.48 (derived). The printed midpoint of the interval, the geometric mean sqrt(0.38 x 1.16) = 0.664, rounds to the printed 0.66, so the interval is internally symmetric. The inconsistency lies in the significance marker, not in the interval's arithmetic.

Printed values, derived values and figure readings. The OR, the limits and the P < 0.01 marker are printed. The standard errors, z values and p values above are derived from them. No figure was read in this bundle.

## Falsification Checks & Alternative Explanations

The benign explanations considered were these. A different test form (the Mplus-style z) gives p = 0.070, still above the printed threshold. Rounding of the printed values gives p = 0.131 to 0.158. A finite-df t reference, or a multiple-testing correction such as Bonferroni or Holm, raises p rather than lowering it, so it cannot produce P < 0.01. Missing data do not explain the marker: the footnote says missing data were not presented, and missing covariates would change the stratum n, not the p value implied by the printed interval. The paper names SAS 9.4 and does not name Mplus, so the Mplus-style form is listed here only as an alternative. The printed interaction p for race is 0.21 and does not bear on this stratum's marker.

Why the row is sealed. None of the alternatives above reaches the printed P < 0.01, so the row is sealed as a FINDING_CONFIRMED discrepancy with tier 2 severity (table arithmetic). Its headline impact is recorded as not affecting the headline, because the subgroup marker does not bear on the Table 2 headline odds ratios, which pass.

Items seen but not sealed. Each item below was checked and is listed with the reason it is not sealed.

1. Table 3 against Table 2. Gardeners vs non-exercisers for SCD has the same point estimate (0.72) and the same adjustment in both tables. Table 2 Model 2 gives the interval (0.62, 0.83), which implies a log-scale standard error of 0.0744. The Table 3 direct effect gives (0.68, 0.77), which implies 0.0317 (both derived). The paper does not state the variance method used for the mediation model, so the difference cannot be tested deterministically.

2. Mediation formula. The six proportions are consistent with the log-scale formula within rounding (see the Deterministic section), but the paper does not state its formula, so these are not sealed.

3. Identical rows. In Table 4, the age under 60 and below-college strata for functional limitations both print 0.60 (0.41, 0.88), with different stratum sizes (15,814 and 24,244). Coincidence is not excluded and no kernel tests equality of two printed rows, so this is listed without a verdict.

4. Exclusion label. The Methods list 71,775 excluded participants as "experiencing SCD". The Discussion describes 72,100 excluded participants (71,775 + 325) as having "missing cognitive decline information". The flow arithmetic closes (225,150 - 15,670 - 71,775 - 325 - 632 = 136,748), and the analysis contains 14,909 SCD cases, so the first label does not describe the people excluded. This is a wording question in the text, not a count conflict that a kernel can test.

5. Wording. The discussion says energy expenditure "mediated approximately half" of the association. Table 3 gives 39.0% for SCD. The wording is not a numerical conflict and is not sealed.

6. State count. The Methods describe "32 states", and the list contains 31 states and the District of Columbia.

7. Weighted percentages. The Table 1 and Table 2 percentages are weighted, as the footnotes say. For example, women are 56.3% of non-exercisers in Table 1, while the unweighted count gives 59.8% (25,038 / 41,846, derived). Weighted percentages cannot be reproduced from the printed counts, so they are not tested.

8. Remaining text values. The mediation percentages for physical activity (31.3% and 52.1%) and diabetes (4.3% and 2.5%) appear only in the text or the supplement. They are not tested.

## Limitations & Scope of Verdict

This verdict rests on one sealed check and is treated as provisional. It covers the printed odds ratios and intervals in Tables 2 and 4 and their significance markers. It does not cover the supplementary tables, which were not retrieved, or the survey-weighted estimates, which cannot be recomputed from the printed counts. The mediation analyses are reported as consistent within rounding, but their formula and variance method are not stated in the paper, so they are not verified. The finding concerns one significance marker in one subgroup stratum. It does not assess whether the study's conclusions are correct, and it does not establish how the marker was produced.
