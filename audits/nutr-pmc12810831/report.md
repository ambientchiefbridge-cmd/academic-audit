# Audit Report: Prevalence and predictors of preconception medical and behavioral risks among soon-to-be married couples: A quantitative cross-sectional survey in Rwanda.

- Work ID: `nutr-pmc12810831`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0336023`
- PMCID: `PMC12810831`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12810831` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12810831&retmode=xml` (SHA-256: `8654b1f957901e4862488d24687323f5ef67f2bc544dc250d22e98426551af6c`)

The target is a descriptive cross-sectional survey of engaged couples in Rwanda. The Methods and Results describe 600 couples, or 1,200 individuals, analysed after screening 670 couples. Table 1 reports sex as 600 female and 600 male. Table 5 reports a bivariate logistic regression with one predictor per row, with each row split into a low-risk and a high-risk count.

Every value below is labelled as printed (taken from the JATS tables or text), derived (a sum or percentage of printed values), or computed (recomputed by this audit from the printed counts). No figure image was used for any value. The supplementary minimal data set (an XLSX file listed by the precheck among three supplement files) was not present in the cache, so no check depends on it.

With a single binary predictor and no covariates, the fitted odds ratio equals the crude odds ratio of the corresponding 2x2 table. The printed low- and high-risk counts in Table 5 are therefore sufficient to recompute each crude odds ratio, its Wald 95% confidence interval and its p-value, which is the basis of the checks below.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 5 odds ratios, confidence intervals and p-values, the Table 1 and Table 2 counts and percentages that bear on the same sample, and the Results and Discussion statements that rely on Table 5.

Short quotations used in this audit (full locators are stored in the proof file):

1. Methods: "Bivariate logistic regression analysis was performed" (printed).
2. Results, sex: "males were 1.28 times (or 28% more) likely" with printed OR 1.28, 95% CI 1.03 to 1.62, p = .033 (printed).
3. Results, awareness: "reduced the odds of high risk by approximately 91%", printed OR 0.092 (95% CI 0.01 to 0.72), p = .023 (printed).
4. Discussion, employment: "employed participants had elevated risk" (printed), while the Table 5 employed row prints OR 0.90 with p = .412 (printed).

The Results also state that approximately 49.3% of individuals were high risk (printed). Table 5 low- and high-risk totals for nine of its eleven variables sum to 609 and 591 (derived), and 591 divided by 1,200 is 49.25% (computed), which agrees with the stated 49.3%.

## Deterministic Forensic Verification

Each item below was recomputed from the printed counts. Two items are counted in the verdict: the employment row, which is the counted defect, and the education row, which reproduces. The other items are reported as discrepancies and are not counted, because each has a sufficient transcription-level explanation or does not change a printed significance decision; the reason is given with each item.

- Sex row (Table 5, female 323 low and 277 high; male 314 low and 286 high). Computed two-sided Fisher p = 0.644 and Pearson chi-square p = 0.603, against printed p = .033 (computed). The printed significance decision does not follow from the printed counts. Not counted: exchanging the two male counts reproduces the printed statistics and the margins (see the counterfactual section).
- Sex row margins. The two sex rows sum to 637 low and 563 high (derived), while the other nine variables sum to 609 low and 591 high (derived). Not counted, for the same reason as the sex row.
- Awareness row (56 low and 5 high for awareness; 553 low and 586 high for none). Computed odds ratio for no awareness versus awareness is 11.87 with Wald 95% CI 4.72 to 29.85, so the reciprocal, the odds ratio for awareness relative to none, is 0.0843 with CI 0.034 to 0.212 (computed). Printed OR is 0.09 with CI 0.01 to 0.72. Computed Fisher two-sided p is about 2.5e-12, against printed p = .023. The p-value is not reproduced, though the decision (significant) is the same. Not counted, because the printed conclusion is unchanged.
- Employment row (427 low and 446 high for employed; 182 low and 145 high for no job). Computed odds ratio for employed versus no job is 1.311 with Wald 95% CI 1.016 to 1.692, and Wald p = 0.038 (computed). Printed OR is 0.90 with CI 0.69 to 1.16 and p = .412 (printed). The printed odds ratio, interval and p-value are consistent with each other (the log midpoint of 0.69 and 1.16 is 0.895), so no single-digit slip in the statistics reconciles them with the printed counts, and no exchange of the printed counts keeps the 609 and 591 margins. Counted. Kernel verdict: DECISION_P_MISMATCH.
- Income row (352 low and 374 high for low income; 257 low and 217 high for medium to high income). Computed odds ratio for medium-to-high versus low income is 0.795 with CI 0.630 to 1.002, and Pearson p = 0.052 (computed). Printed OR is 0.79 with CI 0.63 to 1.02 and p = .042 (printed). The printed interval 0.63 to 1.02 includes 1, which agrees with the computed p of 0.052 and not with the printed .042, so a one-digit slip in the printed p-value is a sufficient explanation. Not counted.
- Length of friendship row. Short-friendship rows sum to 578 low and 591 high (derived). Relative to the 609 and 591 totals of the other rows, 31 low-risk individuals are not accounted for. The short-friendship low-risk cell, 352 (48.5), is identical to the low-income cell printed directly above it, which is consistent with a copied cell. Not counted.
- Table 2 percentages. 157 of 600 long relationships is 26.17% (derived), against the printed 21.7%. 262 of 600 couples living in the same zone is 43.67% (derived), against the printed 46.66%. Not counted, because each is a single printed percentage with a transcription-level explanation.
- Education row (418 low and 433 high for least educated; 191 low and 158 high for high educated). Computed p = 0.078 (computed), matching the printed .078. The printed OR 0.80 matches the reciprocal of the computed odds ratio, which is 0.799 (computed). Kernel verdict: REPRODUCED_CLEAN.

Discrepancies observed but not counted in the verdict:

- The Table 3 underweight row and the Table 4 poor physical activity row have identical printed values in all seven cell pairs (for example 186 and 414 in the first pair). No check type in the kernel covers duplicated rows across tables, so this was recorded only.
- Table 1 occupation counts sum to 1,156 of 1,200 (derived), with no footnote for the 44 missing individuals.
- Table 1 gives 978 rural and 222 urban participants (printed). Table 5 rows sum to 780 rural and 420 urban (derived), so the two tables give different urban and rural totals for the same sample.
- The Christian row prints OR 1.05 with CI 0.75 to 1.34. The geometric midpoint of the printed CI is 1.0025 (computed), and rounding bounds on the CI give a midpoint range of 0.997 to 1.008 (computed), which does not include 1.05. The kernel asymmetry statistic is 0.31 (computed), below its 0.35 threshold, so the kernel reported this row as clean.
- The time-to-marriage row prints OR 0.59, while the reciprocal of the computed odds ratio is 0.597 (computed). Rounding bounds on the printed value (0.585 to 0.595) exclude 0.597.
- The friendship row prints OR 1.25 with p = .086. The reciprocal of the computed odds ratio for short versus long friendship is 1.126 (computed), with Wald CI 0.891 to 1.423 and p = 0.32 (computed).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used by each check: printed counts are recomputed into a crude odds ratio and p-values and then compared with the printed statistics. Its values are all derived from the printed counts.

Counterfactual for the sex row. If the female low- and high-risk counts are exchanged (277 low and 323 high), the computed odds ratio for female versus male high risk is 1.280 with Wald 95% CI 1.020 to 1.606 (computed), Pearson chi-square p = 0.033 (computed) and Fisher p = 0.038 (computed). These values reproduce the printed 1.28 and p = .033 at the printed precision, and the CI is close to the printed 1.03 to 1.62. This is an arithmetic observation that a transposition of the female counts would reproduce the printed summary. It does not establish how the counts were entered. Under that split, the sex row sums to 591 low and 609 high (derived), the reverse of the 609 low and 591 high in the other rows, so that version still fails the margin check. Exchanging the male counts instead (286 low and 314 high) gives an odds ratio of 1.280 for male versus female high risk, matching the Results statement that males were 1.28 times as likely, with Pearson p = 0.033 (computed), and gives margins of 609 low and 591 high, which match the other rows. That version reproduces both the printed statistics and the margins, so the sex row is treated as a transposition and not counted.

Sensitivity to rounding. A printed odds ratio of 0.09 covers 0.085 to 0.095 at its rounding half-width. The computed 0.0843 lies outside that interval (computed), so the rounding of the printed value does not reconcile the awareness row either. The printed 0.59 for time to marriage has the same property, since its rounding interval 0.585 to 0.595 excludes the computed 0.597.

Rounding of the Christian row's CI does not reconcile its printed point estimate, as described above. Tests with a one-sided p-value do not reconcile the printed p-values for the sex, employment or income rows (one-sided values are 0.301, 0.019 and 0.026 respectively, computed).

## Falsification Checks & Alternative Explanations

The required falsification fields were completed for the counted defect check, as recorded in the proof file. The items below cover both the counted employment row and the uncounted rows.

1. Covariate adjustment. Table 5 describes bivariate regression, and no covariates are reported for any row. A multivariable model would not change the crude counts printed in the table, so adjustment does not explain the mismatch between printed and recomputed odds ratios.
2. Analytic sample. A different analytic sample could explain the friendship and sex margins, which differ from 609 and 591. It does not explain the sign or size of the sex, employment, awareness and income mismatches for rows whose margins are 609 and 591.
3. Reference-category orientation. The education and age rows reproduce only as reciprocals of the printed odds ratios, so the reference direction is not consistent across rows. Reversing the direction does not explain the sex, employment, awareness or income rows, whose printed values do not match either direction.
4. Transcription. Exchanging the male counts (286 low and 314 high) reproduces the printed sex-row odds ratio of 1.28 and keeps the 609 and 591 margins (computed), so the sex row is fully explained by a transposition and is not counted. The friendship row repeats the income row's cell, the income p-value conflicts with its own printed interval, and the Table 2 percentages are single-cell slips; none is counted. For the employment row, no exchange or single-digit change reconciles the internally consistent printed statistics with the printed counts while keeping the margins.
5. Tail choice. One-sided p-values reduce the income p-value to about 0.026 (computed), which is below .05 but not the printed .042. The employment and sex p-values remain inconsistent with the printed decisions under either tail.
6. Rounding. Rounding bounds were computed for each reported ratio. They reconcile the point estimates of the education, age, child-desired and low-income rows, but not the sex, employment, awareness, friendship or time-to-marriage values. The low-income upper CI bound (1.002 computed against 1.02 printed) also falls outside rounding.

No benign explanation was found for the employment row. Its printed counts imply a significant association (Wald p = 0.038), while the printed statistics report p = .412 and the Results list employment among the non-significant predictors; the Discussion states that employed participants had elevated risk. The finding rests on this one row.

## Limitations & Scope of Verdict

This verdict is limited to the printed numbers in the JATS full text. The audit did not retrieve the supplementary minimal data set, the regression output, or the authors' analysis code, so it cannot determine whether the printed counts or the printed statistics are the mistaken values. The counted finding is that the employment row's printed counts and printed statistics give opposite significance decisions; the audit cannot say which of the two is the mistaken entry.

Figure 2 and the other figure images were not used for any value. The dyadic analysis of couples and the Table 3 and Table 4 percentages were not recomputed beyond the duplicated-row observation. Tables 3 and 4 are reported above as observations, not as verdict-bearing checks.

Nothing in this report describes intent. The statements are limited to what the printed numbers reproduce and what they do not.
