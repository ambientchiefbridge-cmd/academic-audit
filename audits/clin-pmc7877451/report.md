# Audit Report: Correlations Between MRI Biomarkers PDFF and cT1 With Histopathological Features of Non-Alcoholic Steatohepatitis.

- Work ID: `clin-pmc7877451`
- Track: `clinical-trials`
- DOI: `10.3389/fendo.2020.575843`
- PMCID: `PMC7877451`
- Journal: Frontiers in endocrinology

## Target Work & Canonical Source Anchors

- `pmc_pmc7877451` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7877451&retmode=xml` (SHA-256: `fdedfb2527f0daa1d6eec0ad20be0031837c81f6796ee155d258964ada0d7079`)
- `ctgov_nct01543646` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01543646` (SHA-256: `e2c634c3fc4f84e1f738c7c60749bcb4aa193fbce03c26617cbf4d11d1fb7217`)
- `ctgov_nct02443116` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02443116` (SHA-256: `d8865f708ddb58b9155ef741b927b5d90555af162a7a2094db90b2811f434546`)
- `ctgov_nct02548351` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02548351` (SHA-256: `e32dd0e4deff24057ef6c75cf275fe4749edd024c99372172548b52adb82072a`)
- `ctgov_nct03142867` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03142867` (SHA-256: `7dd8dd76d7bca16be9b4547fa31bcd1f2930d4f77627f76d011ec2f5dec94186`)
- `ctgov_nct03900429` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03900429` (SHA-256: `075930a3fdce012023414ed6b5eb0f0dc00bbd3dbce41746f347dda25975b15f`)

The paper is a retrospective pooled analysis of 264 paired liver biopsy and MRI datasets drawn from the RIAL/NICOLA, CALM and Prevalence studies. Its central statistics are Spearman correlations between two MRI-derived measures (PDFF and cT1) and histology scores (Table 2), together with linear regressions of those measures on the NAFLD activity score (NAS) and on ballooning. The primary source is the PMC JATS full text. The five ClinicalTrials.gov records are listed in the source snapshot; they supply no numbers to the checks in this bundle. No figure image was used as a numeric source.

![Mechanism of the sealed checks](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Claim 1 is the Table 2 cell for PDFF against fibrosis in the Full (unadjusted) row, printed as "rs = 0.08, P <.05". The source is table `T2` of the JATS full text.

Claim 2 is the Results sentence on the partial correlation of PDFF with inflammation after adjustment for steatosis: "the correlation with PDFF was no longer significant (r s = 0.13, P = 0.07)". Table 2 prints the same coefficient in the PDFF Partial row as "rs = 0.13, P= 0.08".

Claim 3 is the Results sentence on the partial correlation of PDFF with ballooning: "the correlation with PDFF was weaker (r s = 0.21, P = 0.03)". Table 2 prints the same cell as "rs = 0.21, P <.001".

Claim 4 is the decision rule in the Methods: "A p-value less than 0.05 was considered statistically significant." Claims 1 to 3 are tested against this rule.

Claim 5 is the Table 1 block structure (N = 264): fibrosis, ballooning, lobular inflammation, steatosis, NAS, NASH classification and sex.

Claim 6 is the age standard deviation, which is printed three times for the same cohort: "mean age of 54 (SD:9.9)" in the abstract Results sentence, "54 years (9.7)" in the Results body, and "54.1 [9.6]" in Table 1.

Two further statements were read and are not sealed. The first is the regression illustration in the Results, which says a 21.1% relative change "for a patient moving from NAS 5 to NAS 3 would be equivalent to a drop from 15.6% to 12.4%". The second is the Discussion sentence stating that the results "confirm the observation regarding the relative difference in PDFF of around 30% for a two-point change in NAS", where the Results print 21.1%.

## Deterministic Forensic Verification

Method. Each printed Spearman coefficient was converted to a two-tailed p-value with t = r x sqrt(df / (1 - r^2)) and df = N - 2 = 262, using the Student t survival function. Rounding bounds are the printed two-decimal coefficient plus or minus 0.005. Printed values are the coefficients, N = 264, the printed P statements and the Table 1 counts and percentages. Derived values are the t statistics, the recomputed p-values, the rounding bounds and the counterfactual coefficients. No figure image was used as a numeric source.

Rows run. All 28 coefficient cells of Table 2 were run. The 17 correlations printed in the Results text were also run; 16 of them repeat a Table 2 cell or the cT1-PDFF correlation of rs = 0.66, which is not a Table 2 cell and gives p of about 2 x 10^-34 (derived). The regression F statistics were run as described below. Every Table 1 count block was run, seven blocks in total.

Rows sealed. Five nhst checks (chk-1 to chk-4 and chk-14) and seven contingency checks (chk-5 to chk-11) were sealed. Two claim_consistency checks (chk-12 and chk-13) were sealed for the age standard deviation. In total 14 checks are sealed: five nhst checks (chk-1 to chk-4 and chk-14, three DECISION_P_MISMATCH and two MINOR_NHST_DRIFT), two CLAIM_CONSISTENCY_MISMATCH checks (chk-12 and chk-13), and seven REPRODUCED_CLEAN count reconciliations (chk-5 to chk-11). The count of checks in this report matches the checks list printed by verify.

Table 2 cells that fail. The PDFF Full row cell for fibrosis (rs = 0.08, printed P < .05) gives p = 0.195 (bounds 0.169 to 0.225). The PDFF Partial row cell for inflammation (rs = 0.13, printed P = 0.08) gives p = 0.035 (bounds 0.028 to 0.042). Both are sealed (chk-1 and chk-3).

Results text that fails. The text statement for PDFF with inflammation (rs = 0.13, printed P = 0.07) gives p = 0.035, the same value as the table cell (chk-2). The text statement for PDFF with ballooning (rs = 0.21, printed P = 0.03) gives p = 0.00059 (bounds 0.00043 to 0.00081) (chk-4).

Near the threshold. The steatosis cell with fibrosis (rs = 0.19, printed P < .001) gives a two-tailed p of 0.0019 (bounds 0.0015 to 0.0025). It is sealed as chk-14. Its one-tailed p is 0.00097, which is below .001, but the table itself is two-tailed: the cell rs = -0.04 with P = 0.49 reproduces only under a two-tailed test (bounds 0.467 to 0.571), while one tail gives about 0.26 or 0.74. The PDFF Partial cell with NAS (rs = 0.20, printed P < .001) gives p = 0.0011 at the printed value. P < .001 holds for any rs at or above 0.2014 (derived), and 0.2014 lies inside the printed rounding interval of 0.195 to 0.205, so this cell is inside the rounding tolerance and is not a finding.

Table 2, other cells. The remaining cells reproduce within their bounds. Examples are cT1 Partial with inflammation (rs = 0.17, printed P < .05, p = 0.0056) and PDFF Partial with fibrosis (rs = -0.04, printed P = 0.49, p = 0.518, bounds 0.467 to 0.571). The text statement that cT1 with fibrosis has P < .0001 (rs = 0.43, p of about 3 x 10^-13, derived) is consistent with the table.

Table 1. Each count block was checked as one contingency row with its printed percentages. Fibrosis (83, 96, 42, 31, 12), ballooning (92, 128, 44), lobular inflammation (72, 158, 32, 2), steatosis (0, 119, 80, 65), NAS (38, 50, 42, 43, 69, 17, 5) and NASH classification (175, 89) each sum to 264. All printed integer percentages reproduce under half-up rounding. Sex is 103 female (39%) in Table 1 and 161 male (61%) in the Results text; the two sum to 264, and both percentages reproduce. The demographic rows (age, BMI) are not counts and are not partitions. The BMI median of 32.6 with IQR 29.7 to 36.3 matches the Results text.

Regression statistics. The Results print six F statistics with P < .001: F(1,262) = 142.2, 129.9 and 73.3; F(1,261) = 123 and 39; and F(1,262) = 157. Each recomputed p-value lies far below .001. The printed R-squared values of 35%, 22%, 32% and 13% match F / (F + denominator df) at printed precision (derived values 0.352, 0.219, 0.320 and 0.130). The 49% value after PDFF adjustment and the 44 ms adjusted coefficient cannot be recomputed without standard errors. No regression check was sealed because the paper gives no standard error or t statistic for these models.

Age standard deviation. The abstract Results sentence prints SD 9.9, the Results body prints 9.7 and Table 1 prints 9.6, all for N = 264. The gap of 0.3 between 9.9 and 9.6, and the gap of 0.2 between 9.9 and 9.7, exceed the two half-units of 0.1 (sealed as chk-12 and chk-13). The gap of 0.1 between 9.7 and 9.6 equals the two half-units and is not sealed.

Text and table agreement for the PDFF-inflammation cell. The text prints P = 0.07 and Table 2 prints P = 0.08. The gap of 0.01 equals the two half-units at two decimals, so the two printed values agree with each other under the matched rule. Both fail against the recomputation (chk-2 and chk-3).

## Counterfactual Mechanism & Sensitivity Analysis

Mechanism. At df = 262 a two-tailed p of 0.05 corresponds to |rs| of 0.1208 (derived). The printed PDFF-fibrosis coefficient of 0.08 sits below that value, while its printed P < .05 sits on the significant side (chk-1). For the PDFF-inflammation partial coefficient of 0.13, the printed P values of 0.07 (text) and 0.08 (table) sit on the non-significant side, while the recomputed p of 0.035 sits on the significant side (chk-2 and chk-3).

Counterfactual values (derived, df = 262, two-tailed). A printed P of 0.07 would be reproduced by |rs| of 0.1117. A printed P of 0.08 would be reproduced by |rs| of 0.1079. A printed P of 0.03 for the PDFF-ballooning partial would be reproduced by |rs| of 0.1336. None of these values appears in Table 2, which prints 0.13 for the inflammation cell and 0.21 for the ballooning cell.

Sensitivity to rounding. Across the rounding interval of 0.075 to 0.085 for the fibrosis cell, p runs from 0.169 to 0.225. Across 0.125 to 0.135 for the inflammation cell, p runs from 0.028 to 0.042. Across 0.205 to 0.215 for the ballooning cell, p runs from 0.00043 to 0.00081. None of these intervals reaches the side of the printed statement.

Printed, derived and figure values. Printed values are the rs coefficients, N = 264, the P statements, the Table 1 counts and percentages, and the F statistics. Derived values are the t statistics, the recomputed p-values, the rounding bounds, the counterfactual coefficients and the R-squared values from F. No figure values were used. The illustrative 21.1% and 12.4% figures are printed in the Results text and are not used as inputs to any sealed check.

## Falsification Checks & Alternative Explanations

Degrees of freedom. The partial correlations are described in the Methods only as Spearman coefficients with steatosis as a covariate. Using df = 261 (N - 3, as for one covariate) gives p = 0.196 for the fibrosis cell (chk-1), 0.035 for the inflammation cell (chk-2 and chk-3) and 0.00061 for the ballooning cell (chk-4). The flips in chk-1, chk-2 and chk-3 persist.

Tails. The Methods do not state whether tests are one- or two-tailed. Under a one-tailed reading, chk-1 gives p = 0.098, which is still above .05 and so still contradicts the printed P < .05. chk-2 and chk-3 give p = 0.017, which is still below .05 and still contradicts the printed non-significant values. chk-4 gives p = 0.0003, which still contradicts the printed P = 0.03. Each of these four checks therefore fails under both tails. The steatosis-fibrosis cell (chk-14) would pass under one tail (p = 0.00097). That reading is not supported by the paper's own table, because the printed P = 0.49 for rs = -0.04 is reproduced only by a two-tailed test.

Denominator. The Results state that 264 paired datasets were analysed after case-wise deletion, and Table 2 is headed N = 264. A prevalence-only denominator of N = 187 (df = 185) would give p = 0.276 for the fibrosis cell, which still flips, and p = 0.076 for the inflammation cell, which would reproduce a printed value near 0.07 to 0.08. This alternative is ruled out by the paper's stated sample of 264, so chk-2 and chk-3 are kept on N = 264.

Test choice. The kernel converts each coefficient with df = N - 2 and a t approximation. An exact Spearman or permutation p-value was not computed. The paper does not name the test used for its partial correlations, and the results above are reported on the t-approximation basis only.

Unsealed discrepancies and reasons. (1) The steatosis-fibrosis cell is sealed as chk-14 and is no longer in this list. (2) Table 2, PDFF partial with NAS: printed rs 0.20 with P < .001; the statement holds for any rs at or above 0.2014, which is inside the printed rounding interval. Not a finding. (3) Results illustration, 21.1% and 12.4%: 15.6% to 12.4% is a 20.5% decrease (derived). Under the log-transformed model the Results describe, a two-unit drop gives 15.6 / 1.211 = 12.9% (derived). Under a linear reading it gives 15.6 x 0.789 = 12.3% (derived). The printed 12.4% matches neither reading, and the paper does not state the scale of the illustration. No kernel mode checks a back-transformed illustration, so the item is reported here and not sealed. (4) Discussion, "around 30%": the Discussion says the results confirm a relative difference of around 30% for a two-point change in NAS, while the Results print 21.1%. "Around" is a qualifier, so no matched printed value exists to test. (5) Regression statistics that need standard errors (the 49% R-squared and the 44 ms coefficient) cannot be recomputed from the printed text. (6) The statement that 69% of patients have BMI of 30 or more is not tabulated and cannot be checked. (7) Table 1 SD of 9.6 and Results SD of 9.7 differ by 0.1, equal to the two half-units; this matched pair passes at the boundary and is not sealed.

Lead check. The lead check run on this source returned no count-percentage leads and no estimate-versus-interval leads. This is not a statement that the paper is clean; the rows above were checked directly.

## Limitations & Scope of Verdict

The verdict covers only the sealed checks: two Table 2 coefficient-to-significance mismatches, one Table 2 and one text version of the same PDFF-inflammation mismatch, one text PDFF-ballooning P magnitude mismatch, one Table 2 steatosis-fibrosis P magnitude mismatch, the age standard deviation disagreements, and the Table 1 count reconciliations. It does not assess the headline claim of the paper, which depends on the interpretation of partial correlations and the regression models, and the mapping between the findings and the claim that cT1 is superior for inflammation and fibrosis is marked unclear. The abstract's statement that PDFF did not correlate with inflammation after adjustment rests on the cell in chk-2 and chk-3.

The analysis is cross-sectional and pools three observational studies with histology read independently, not centrally. The source data are not publicly available according to the Data Availability Statement, so no raw data were used. The five ClinicalTrials.gov records are listed in the source snapshot but supply no numbers to any check here. The figure images were not used as numeric sources.

The recomputed p-values use the t approximation with df = N - 2, which the paper does not state. The sealed mismatches chk-1 to chk-4 are robust to the benign alternatives tested (df 261, one-tailed tests, and the prevalence-only denominator, which the paper rules out). The verdict FINDING_CONFIRMED is provisional until reviewed, as required for each finding.
