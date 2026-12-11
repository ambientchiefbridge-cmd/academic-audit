# Audit Report: Maternal respiratory SARS-CoV-2 infection in pregnancy is associated with a robust inflammatory response at the maternal-fetal interface.

- Work ID: `prec-pmc8084634`
- Track: `preclinical-bio`
- DOI: `10.1016/j.medj.2021.04.016`
- PMCID: `PMC8084634`
- Journal: Med (New York, N.Y.)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8084634 (SHA-256 `df04613e588bdb365b3679445cbbe1cee5d25506901477e7284861174acb2f5d`). The article is a 2021 Med paper with three tables, six figures, and three supplementary files. Table 1 lists 15 individuals tested by qRT-PCR. Table 2 lists 39 COVID-19 cases, a subset of 27 cases with placenta histology, and 10 histological controls. The statistical section states that one-way ANOVA compared clinical and demographic features across the groups in Table 2, and that chi-square tests compared histologic features of cases versus controls.

Values in this report are labeled as printed (copied from the paper), derived (computed by this audit from printed values), or image-read (taken from a figure image). Sample sizes of 49 and 15 are derived by addition and by counting table rows, respectively.

## Audited Claims & Verbatim Quotes

Claim 1 (abstract, printed): "The majority (13 of 15) of placentas analyzed had no detectable viral RNA." The text in the results section also states that viral RNA was detected in two of the placentas.

Claim 2 (methods, printed): "One-way ANOVA was used to compare clinical and demographic features between the three groups presented in Table 2." The chi-square sentence in the same paragraph reads "Chi-square tests were used for statistical comparisons of histologic features of cases versus controls."

Claim 3 (Table 2, printed): five ANOVA rows, each with a printed F statistic, F(1,47), and a printed p-value. The age row reads "F(1,47) = 0.073" with p 0.788. The gestational age row reads "F(1,47) = 0.208" with p 0.650. The gravidity row reads "ANOVA F(1,47) = 0.227" with p 0.636. The parity row reads "ANOVA F(1,47) = 0.006" with p 0.94. The BMI row reads "ANOVA F(1,47) = 5.863" with p 0.0194. Each locator was produced by the verified quote tool and is stored in the proof file.

## Deterministic Forensic Verification

Table 1 count (derived). The 15 rows of Table 1 each list a placenta qRT-PCR result. Two rows are positive (COVID 1 and COVID 3). Thirteen rows are negative (COVID 2 and COVID 4 through COVID 15). This matches the printed "13 of 15" in the abstract and the two positives named in the results text. No kernel check type exists for a row count, so this count is reported here and not as a check.

ANOVA p-value recomputation (five checks, `nhst`, two-sided F-test, df1 = 1 and df2 = 47). The expected denominator df is 49 minus 2 = 47, where 49 is derived from the printed group sizes of 39 cases and 10 controls. The table below gives the printed value, the nominal recomputed p-value, and the p-value range implied by rounding the printed F by plus or minus 0.0005.

| Row (Table 2) | Printed F | Printed p | Recomputed p (nominal) | p range from F rounding | Verdict |
|---|---|---|---|---|---|
| Age | 0.073 | 0.788 | 0.7882 | 0.78749 to 0.78891 | REPRODUCED_CLEAN |
| Gestational age | 0.208 | 0.650 | 0.6504 | 0.65005 to 0.65083 | REPRODUCED_CLEAN |
| Gravidity | 0.227 | 0.636 | 0.6360 | 0.63559 to 0.63634 | REPRODUCED_CLEAN |
| Parity | 0.006 | 0.94 | 0.9386 | 0.93608 to 0.94120 | REPRODUCED_CLEAN |
| BMI | 5.863 | 0.0194 | 0.01938 | 0.01937 to 0.01938 | REPRODUCED_CLEAN |

All five printed p-values agree with the recomputed values at the printed precision. The df2 consistency test (expected 47) passed for all five rows.

Chi-square rows (not counted). The printed p-values for hypertension (0.752), preeclampsia (0.640), and diabetes (0.932) match a chi-square distribution with 2 degrees of freedom (recomputed 0.7516, 0.6402, and 0.9319). The printed p-values for mode of delivery (0.472) and infant sex (0.488) match 4 degrees of freedom (recomputed 0.4720 and 0.4877), not 2 degrees of freedom (recomputed 0.1704 and 0.1794). Table 2 prints no degrees of freedom. A two-group comparison of a binary variable would have 1 degree of freedom, so none of these rows is clean under the stated methods. These rows were not counted.

Summary-statistic comparison (derived, not counted). Using the printed BMI means and SDs (cases 33.0 with SD 7.3, n = 39; controls 27.1 with SD 2.33, n = 10) and a pooled-variance two-group F, the derived F ranges from 5.99 to 6.58 across the printed rounding bounds, with a nominal value of 6.28. The printed F is 5.863. The difference may reflect BMI values missing from one group, which the table does not report.

Percentage arithmetic (derived, not counted). Infant sex is printed as 50 percent male among 39 cases. The integer counts 19 of 39 (48.7 percent) and 20 of 39 (51.3 percent) do not round to 50 percent, so the printed denominator is not 39 unless the table excludes some infants. The subset value of 66 percent among 27 cases is closest to 18 of 27 (66.7 percent, which rounds to 67 percent) and 17 of 27 (63.0 percent).

Figure lead (image-read, not counted). The precheck flagged a within-figure match on gr3.jpg between the merged composite panel and the mNeon channel panel of the Cytotrophoblast, Inf. row. The crops show the same cells in both displays, so the match reflects one field shown in two channels rather than two different fields. No subpanel_duplication check was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The p-value for an F-test with 1 and 47 degrees of freedom is a deterministic function of the F statistic. For the BMI row, the printed p of 0.0194 at four decimals requires a p-value between 0.01935 and 0.01945 (derived), which corresponds to an F between 5.855 and 5.866 (derived). The printed F of 5.863 sits inside that range, so the printed F and p agree.

The derived summary-statistic F of 6.28 (nominal) gives a p-value of 0.0157 (derived). Across the rounding bounds of the printed means and SDs, the derived F gives p between 0.0136 and 0.0182 (derived). The printed p of 0.0194 lies outside that range. If the BMI denominators differ between groups, the derived F would change, and the printed F and p could then be correct. The table does not print group-specific BMI counts, so the sensitivity of the result to the missing-data assumption cannot be bounded from the paper alone.

For the four other rows, the printed F and p agree within rounding, so no alternative F value is needed to reproduce the printed p-values.

## Falsification Checks & Alternative Explanations

Each of the five clean checks was run with the same methods sentence as its falsification reference. The degrees-of-freedom consistency test (expected df2 of 47) passed for all five rows. The methods sentence describes three groups, but the printed F statistics carry df1 = 1, which corresponds to two groups. The subset of 27 cases is also contained in the column of 39 cases, so the three Table 2 columns overlap. The check treats the comparison as cases (39) against controls (10).

Alternative explanations considered. (a) The ANOVA may have been run as a two-group comparison, consistent with the printed degrees of freedom, while the text describes a three-group comparison. (b) The BMI discrepancy may come from unreported missing values in one group. (c) The chi-square rows may use a 2 degree-of-freedom or 4 degree-of-freedom test that is not described in the text. (d) The figure match on gr3.jpg may be an expected relationship between a composite panel and its source channel. None of these alternatives was tested beyond the printed values, and each is recorded here without a conclusion about cause.

The Apgar row reports F(1,46), which implies 48 observations, one fewer than 49. This is consistent with one missing value and was not checked as a kernel check.

## Limitations & Scope of Verdict

The verdict covers only the five printed ANOVA F-to-p recomputations in Table 2 and the count in Table 1. Raw individual-level data (Data S1) and supplementary Tables S1 and S2 were not retrieved, so the BMI and chi-square discrepancies cannot be resolved from the paper alone. The verdict does not cover the single-cell RNA-sequencing results, bulk RNA-sequencing results, immunohistochemistry scoring, in vitro infection experiments, or the Mann-Whitney and regression analyses described in the figure legends, since those rely on data that were not provided in the canonical source. The figure lead on gr3.jpg was checked by image inspection only, and no pixel-level statistical check was run. Rounding bounds limit precision to the printed decimals. Neutral reporting applies throughout: the discrepancies above are recorded as differences between printed values and their stated methods, and no conclusion about their cause is drawn.
