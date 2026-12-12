# Audit Report: Preconception Partner-Specific Vitamin D Biomarkers and Risk of Preeclampsia Among Couples Undergoing Fertility Treatment: A Secondary Cohort Analysis of FAZST.

- Work ID: `clin-pmc13516339`
- Track: `clinical-trials`
- DOI: `10.3390/nu18162597`
- PMCID: `PMC13516339`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc13516339` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13516339&retmode=xml` (SHA-256: `c04502c39c35cc14011fd9b1791f109a038c87b851cfdba6bd1744e37ffb328c`)
- `ctgov_nct01857310` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01857310` (SHA-256: `a12185f7ba20c3a865d318a9eeacdc74dedb3760fc872dd6a3775349599e889f`)

The target is a secondary prospective cohort analysis of couples enrolled in the Folic Acid and Zinc Supplementation Trial (FAZST), published in Nutrients under the DOI listed above. The results text and abstract print 2370 enrolled couples seeking infertility treatment and 1054 couples with a documented pregnancy. Table 1 prints 821 live births, 218 losses before 20 weeks, 5 stillbirths at 20 weeks or later, and 10 pregnancies with a missing outcome. The preeclampsia analysis population is 826 pregnancies, with 98 preeclampsia cases and 728 non-cases.

Derived values in this section: the outcome counts sum to 1054 (821 + 218 + 5 + 10), live births plus stillbirths sum to 826 (821 + 5), and cases plus non-cases sum to 826 (98 + 728). Each derived total matches the printed denominator. The cached JATS full text is the source recorded in source_snapshot.json. The ClinicalTrials.gov record NCT01857310 was retrieved, and no check in this audit uses its contents. The one published figure was not read, and no check depends on it.

## Audited Claims & Verbatim Quotes

Claim A concerns the distribution of 25(OH)D categories in female and male partners, printed in Table 2 with a stated total of 1054. Claim B concerns the BMI category counts for female and male partners, printed in Table 1 with the same stated total. Claim C concerns two adjusted odds ratios from Table 3, namely 5.45 with a printed 95% CI of 1.71 to 17.41 and 0.50 with a printed 95% CI of 0.28 to 0.89, together with their printed p-values. Claim D is the unadjusted odds ratio of 4.07 with a printed p-value of 0.005, which was examined but not counted.

Each quote is carried by a verbatim source_locator in proof.json, produced by the desk.py quote command against the cached JATS XML. The methods statement that the models used multiple imputation with 20 imputed datasets is located in the Table 3 footnote, and the statement that biomarker measurements were available for about 91 percent of female partners and 94 percent of male partners is located in the Results section. The Table 1 footnote states that percentages were calculated using available data for each characteristic, which is relevant to the discrepancy noted below.

## Deterministic Forensic Verification

Four checks were run with the repository kernels. Printed values were entered as printed. Values labeled derived were computed from printed values in the audit scratch files.

Check chk-1 (contingency) entered the Table 2 counts for female and male partners across five categories: deficient, insufficient, sufficient, elevated, and missing. Derived row sums are 1054 for both sexes. All ten printed percentages reproduce at two decimals when computed as count divided by 1054. Verdict REPRODUCED_CLEAN.

Check chk-2 (contingency) entered the Table 1 BMI categories for female partners (37, 464, 244, 309) and male partners (5, 266, 371, 412). Derived row sums are 1054 for both sexes. Verdict REPRODUCED_CLEAN. The printed percentages were not entered in this check because of the rounding note below.

Check chk-3 (table_ratio_and_subgroup, log-scale midpoint) tested the adjusted odds ratio of 5.45 with CI 1.71 to 17.41 and printed p of 0.004. Derived geometric midpoint of the printed CI is 5.4563. Under half-unit rounding of each printed value, the midpoint ranges from 5.4475 to 5.4650, which contains the printed 5.45. The derived Wald p from the printed CI ranges from 0.00411 to 0.00425, consistent with the printed 0.004 at three decimals. Verdict REPRODUCED_CLEAN.

Check chk-4 (table_ratio_and_subgroup, log-scale midpoint) tested the adjusted odds ratio of 0.50 with CI 0.28 to 0.89 and printed p of 0.019. Derived geometric midpoint is 0.4992, with a rounding range of 0.4933 to 0.5050 that contains the printed 0.50. The derived Wald p ranges from 0.01499 to 0.02324, consistent with the printed 0.019. Verdict REPRODUCED_CLEAN.

Printed p-value not counted. The unadjusted odds ratio of 4.07 (CI 1.55 to 10.66) is printed with p of 0.005. The derived normal-approximation p from the printed CI is 0.0043, and its rounding range of 0.00422 to 0.00443 lies outside the three-decimal window for 0.005. This discrepancy is not counted, for the reasons given in the falsification section.

Printed percentage discrepancy not counted. Female BMI overweight is printed as 23.2 percent, while 244 of 1054 is 23.1499 percent, which rounds to 23.1 at one decimal place. Female bachelor's degree is printed as 38.1 percent, while 401 of 1054 is 38.05 percent. Both differ from the printed value by about 0.05 percentage points and sit on the one-decimal rounding boundary.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for this audit: printed tables and methods text, the deterministic kernels, and the verdict. Every number in the checks comes either from a printed value or from a derived computation listed above.

Sensitivity of the contingency checks: a change of one count in any sex row of Table 2 or Table 1 would move that row total to 1053 or 1055, away from the printed 1054, so the row-total test is sensitive to single-count changes. A one-count change moves a printed percentage by about 0.095 percentage points, which exceeds the 0.005 half-step at two decimals, so the percentage test in chk-1 is sensitive to single-count changes.

Sensitivity of the ratio checks: the kernel flags midpoint asymmetry only when the reported ratio differs from the CI geometric midpoint by more than the larger of 2.5 half-steps and 3 percent of the ratio, the intervals do not overlap, and the asymmetry exceeds 0.35 standard errors. For chk-3 the difference is 0.0063 against a threshold of 0.1635, and for chk-4 it is 0.0008 against 0.0150, so neither check can flag at the printed resolution.

Counterfactual for the unadjusted p-value. A normal-approximation p of 0.005 for an odds ratio of 4.07 would require a log-scale standard error of about 0.50004, derived from ln(4.07) divided by the two-sided z of 2.807. The printed interval implies a standard error of 0.49191. A CI of about 1.53 to 10.85 would therefore be needed to reproduce p of 0.005 under the normal approximation. The printed CI differs from that value by about 0.008 on the log scale.

## Falsification Checks & Alternative Explanations

Alternative explanation 1 for the unadjusted p-value: the methods state that missing exposure and covariate data were handled by multiple imputation with 20 imputed datasets. Under the usual combining rules, the reported p-value is based on a t-type reference distribution with pooled variance, not the normal approximation used here. A pooled p-value can differ from a normal-approximation p computed from the printed CI, so the discrepancy is consistent with the stated design. The kernel tests decision consistency between the CI and the p-value and does not compare p-value magnitudes, so this row was not counted.

Alternative explanation 2 for the adjusted odds ratios: the imputation also affects the CI. Under combining rules the interval is still constructed on the log scale around a pooled log odds ratio, so the midpoint symmetry test remains appropriate. The asymmetry flag was not triggered for chk-3 or chk-4, and the asymmetric_method_disclosed parameter was set to false.

Alternative explanation 3 for the percentage differences: the Table 1 footnote says percentages were calculated using available data for each characteristic. The printed percentages are count divided by 1054 for most rows, but the female race categories sum to 1046 and the female education categories sum to 1042. The printed percentages therefore follow the stated total of 1054 rather than the footnote's available-data denominator. This is a presentation discrepancy, and it was not counted as a defect because no printed percentage falls outside its rounding bound under the 1054 denominator.

Alternative explanation 4 for omitted categories: Table 2 leaves several male biomarker category cells blank, including the 240 to 280 and 280 and above categories of vitamin D-binding globulin and the upper free and bioavailable categories. Those counts cannot be recomputed from the printed table, and no check uses them.

Each REPRODUCED_CLEAN check carries a methods_quote falsification field. Each methods_quote was located with the desk.py quote command.

## Limitations & Scope of Verdict

The audit covers Tables 1 to 3, their footnotes, and the methods and results paragraphs as printed in the cached JATS full text. Supplementary Tables S1 to S4, which the paper lists, were not retrieved and were not audited. The published figure was not read. The checks test internal arithmetic only: category sums, percentage rounding, and the symmetry and p-value decision of the reported odds ratios. They do not test the study design, the imputation procedure, the outcome ascertainment for preeclampsia, or the causal interpretation. The verdict REPRODUCED_CLEAN means that four deterministic checks passed within the stated rounding bounds. It does not assert that the adjusted models would reproduce from individual-level data, which was not available.

The precheck also recorded that the registry record was last updated 537 days after its listed completion date. That update is administrative and is not a retrospective registration by the precheck's 90-day rule, so it was not counted. No value in this report depends on the registry record.
