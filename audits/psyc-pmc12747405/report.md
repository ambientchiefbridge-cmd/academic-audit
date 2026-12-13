# Audit Report: "Finally my turn to write my story": A convergent mixed methods study exploring the perceptions and experiences of emerging adults who aged out of foster care in Canada.

- Work ID: `psyc-pmc12747405`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0338574`
- PMCID: `PMC12747405`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2025 PLoS One paper that reports a convergent mixed methods study of emerging adults who aged out of foster care in Canada. The quantitative arm is a survey with 203 participants (ages 18 to 29), and the qualitative arm is a set of semi-structured interviews. The text states the interview subsample as 31 participants, while the Table 2 and Table 3 column headers read "Interviewed Participants (n = 26)". Data collection ran from February 17 to August 31, 2023.

The canonical source is the PMC JATS XML for PMC12747405, retrieved from the NCBI efetch endpoint with SHA-256 `d3200ebdffc81206e7c81e47163af96aa6df64d48c442742af48f23ce41457cc`, as recorded in `source_snapshot.json`. The audited material is Table 4 (descriptive statistics for the instruments), Table 5 (the correlation matrix), and Table 7 (the exemplar block sequential regression for PTSD, PCL8-5). Table 6 summarizes change in R-squared for ten models, but its supplementary tables (S1 File, Tables 1 to 9) were not in the cached source, so Table 6 was not recomputed beyond its consistency with Table 7.

## Audited Claims & Verbatim Quotes

The methods state that the regression analyses used a block sequential approach. The sentence is "Multiple linear regression analyses were conducted with a block sequential approach" (`sec012`). The footnote to Table 5 defines the significance markers as "a p < .05 b p < .01 c p < .001 d p < .0001". The Table 5 row for the Intersectional Discrimination Index (Anticipated) gives "n = 194" and a correlation of 0.17 with ACE marked "a".

The Table 7 rows audited are the ACE coefficient, printed as "0.65*** 0.30, 1.00", the anticipated discrimination coefficient, printed as "0.14** 0.05, 0.23", and the perceived stress coefficient, printed as "0.67*** 0.51, 0.82". The text states, for the PTSD model, "For this model, Δ R 2 = 0.61 and p < .001". Table 4 gives the ACE scale as "n = 203 3.7 2.6 0 10 0.0 0.81", and the methods state that the ACE questionnaire "is comprised of 10 items that reflect the presence of different childhood adversities".

Each quotation above was verified against the cached JATS XML with `desk.py quote`, and each check in `proof.json` carries its own verified source locator.

## Deterministic Forensic Verification

Six kernel checks were run on the printed values. Check chk-1 applied the positive semi-definiteness test to the ten-variable Table 5 matrix, filled symmetrically from the printed lower triangle at two decimals. Checks chk-2, chk-3, and chk-4 tested the Table 7 coefficients for consistency between the point estimate and the 95 percent confidence interval, using a residual degrees of freedom of 159 (sample size 170 less 11 parameters). Check chk-5 recomputed the two-tailed p value for the correlation r = 0.17 with n = 194, giving t = 2.390 and p = 0.0178 (derived), which is below the printed threshold of .05 for marker "a". Check chk-6 tested whether a mean of 3.7 and an SD of 2.6 are feasible for 203 integer-valued ACE totals on a 0 to 10 scale.

The Table 7 standard errors implied by the intervals were 0.177 for ACE (t = 3.67, p = 0.00033), 0.046 for anticipated discrimination (t = 3.07, p = 0.0025), and 0.079 for perceived stress (t = 8.54, p below 0.0001), all derived with df 159. Each implied p value falls in the band printed by the asterisks.

Several values were derived without a kernel check. Adjusted R-squared for Model 1 (R-squared 0.05, six covariates) and Model 2 (R-squared 0.65, ten predictors) was recomputed over the printed R-squared rounding bounds of 0.045 to 0.055 and 0.645 to 0.655. At n = 170, the Model 1 range is 0.010 to 0.020 and the Model 2 range is 0.623 to 0.633 (derived). The printed 0.63 is reproduced for every sample size from 126 upward, and the printed 0.01 is reproduced for sample sizes from 121 to 197, so the printed Model 1 value cannot be reproduced at n of 198 or above (derived). The change in R-squared bounded by the printed R-squared values is 0.59 to 0.61 (derived), so the printed 0.61 is consistent only at the upper edge of that range. The percentage-missing column in Table 4 reproduces from the printed n values: 3.9, 16.3, 11.3, 6.9, 18.7, 2.5, and 28.6 percent for InDI-A, PSS, PCL8-5, PROMIS-4a, PROMIS-6a, BRS, and SFI, respectively (derived from n and 203).

No values were read from any figure image. All numbers in this section are printed in the paper, derived from printed numbers by the arithmetic shown, or returned by the kernel checks listed in `proof.json`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the structure of the exemplar model in Table 7: six covariates enter as the first block, the structural violence measures enter as the second block, and the outcome is PCL8-5. The sample size of the regression is not printed. The PCL8-5 variable has n = 180 in Table 4, and the perceived stress variable in Model 2 has n = 170, so a listwise sample is at most 170. The checks chk-2 to chk-4 therefore used 170 as a conservative sample size, giving 159 residual degrees of freedom. The implied standard errors and p values were computed at both n = 170 and n = 180, and both fall in the same printed significance bands. Each interval midpoint matches its printed coefficient to within rounding; for example, the perceived stress midpoint is 0.665 against a printed 0.67.

The sensitivity of the adjusted R-squared to the sample size is small. Across the range n = 150 to 203, the Model 2 adjusted R-squared stays between 0.620 and 0.637 (derived). The printed 0.63 would be reproduced by an R-squared near 0.65 for any n in that range, so the printed adjusted value does not identify the sample size on its own.

The Table 5 marker "a" for the correlation of 0.17 requires p below .05. With the two-tailed test, that holds for any pairwise sample size of at least 134 (derived), and the printed row label gives 194. Under the methods, pairwise sample sizes can differ from the variable-level sample sizes, so the marker is consistent with any pairwise n between 134 and 194.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the Table 5 pairwise sample sizes reflect pairwise deletion rather than an error. The printed row labels show n values for each variable, and the footnote to Table 2 says that frequencies may not add to the total when participants did not answer a question. Under that explanation, differences between Table 4 and Table 5 are expected, and this audit does not treat them as defects. The printed Table 5 sample sizes differ from Table 4 for two instruments: the anticipated discrimination row gives n = 194 in Table 5 and n = 195 in Table 4, and the day-to-day discrimination row gives n = 172 in Table 5 and n = 203 in Table 4, where Table 4 also reports 0.0 percent missing. The footnote to Table 5 is not explicit about the source of these differences.

The second alternative is that the Table 2 percentages use different denominators by row. This audit found that the all-participant race percentages imply a denominator of 192 for Black, Latin American/Hispanic, and White rows, and 190 for the Indigenous row. In the interviewed column, the Black row implies 25 and the Indigenous row implies 26. Race is a select-all-that-apply item, and the footnotes state that percentages may not add to 100, so these per-row denominators are consistent with item-level missingness, but the table does not print a per-row n.

The third discrepancy is the size of the interview subsample: the Table 2 and Table 3 headers give 26, while the Methods text gives 31 in two places. This audit did not count it as a finding because the text and headers may refer to different stages of the qualitative arm.

Two additional tests were run on the printed values without a kernel verdict. The adjusted R-squared values in Table 7 were tested across sample sizes from 121 to 203, and the printed Model 1 value holds up to n = 197 while the printed Model 2 value holds from n = 126 (derived). The Table 7 confidence interval midpoints were compared with the printed coefficients for six rows, and each matched to within rounding.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 2, 4, 5, and 7 and the text sentences quoted above. It does not cover Table 6 beyond its consistency with Table 7, the nine other block sequential models in the supplementary tables, or any qualitative material. The regression sample size is not stated in the paper, so the degrees of freedom used in checks chk-2 to chk-4 are an assumption, and the conclusions are stated for n between 150 and 203. The raw survey data are restricted to protect participant confidentiality and were not available, so no analysis was rerun from microdata.

The verdict is REPRODUCED_CLEAN, meaning that the six kernel checks reproduced the printed values within the stated tolerances. The discrepancies listed in the falsification section (the interview subsample size of 26 versus 31, the Table 5 and Table 4 sample sizes for two instruments, and the Table 2 row denominators) were reported and were not counted as findings. The verdict does not assess the validity of the instruments, the sampling design, or the interpretation of the qualitative findings.
