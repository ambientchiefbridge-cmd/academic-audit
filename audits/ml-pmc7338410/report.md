# Audit Report: β-amyloid and tau drive early Alzheimer's disease decline while glucose hypometabolism drives late decline.

- Work ID: `ml-pmc7338410`
- Track: `ml-compbio`
- DOI: `10.1038/s42003-020-1079-x`
- PMCID: `PMC7338410`
- Journal: Communications biology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7338410 (SHA-256 `d794807cc1e58d0c784cac110b2201eff5d8bee342f6854a8b7e50c8e64478ee`). The article is a 2020 Communications biology study of ADNI participants that uses a random forest model on 16 imaging, CSF, and volumetric features to classify cognitively unimpaired (CU), late mild cognitive impairment (LMCI), and Alzheimer's disease (AD) participants. Table 1 prints group sizes of 148 (CU), 147 (LMCI), and 110 (AD). The total of 405 is derived by addition. Table 1 footnote states "DF = 2 for all comparisons," and the methods state that Kruskal-Wallis tests compared the three groups.

Values in this report are labeled as printed (copied from the paper), derived (computed by this audit from printed values), or image-read (taken from a figure). No figure-based values were used in the verdict.

## Audited Claims & Verbatim Quotes

Claim 1 (methods, printed): the verbatim methods sentence reads "education, APOE genotype, ethnicity, race, and cognitive test differences using non-parametric Kruskal-Wallis tests comparing the groups CU, LMCI, and AD using JMP 1.4 software." The footnote reads "DF = 2 for all comparisons."

Claim 2 (Table 1, printed): four rows report a Kruskal-Wallis chi-square approximation and a P-value. The age row reads "7.207 0.0178 0.0272*". The education row reads "13.395 0.0332 0.0012*". The ethnicity row reads "3.673 0.00909 0.1594". The race row reads "2.799 0.00693 0.2467". Each locator was produced by the verified quote tool and is stored in the proof file.

Claim 3 (Table 5, printed): each Wilcoxon rank-sum comparison reports a Z statistic and an effect size r. The footnote assigns the ** comparison to CU versus LMCI and the ǂǂ comparison to CU versus AD. These values were used only in a derived check, described below.

## Deterministic Forensic Verification

Four `nhst` checks recompute the upper-tail chi-square p-value with 2 degrees of freedom for the four Table 1 rows above. Each reproduces at the printed four-decimal precision.

| Row (Table 1) | Printed H | Printed p | Recomputed p (nominal) | Rounding check |
|---|---|---|---|---|
| Age | 7.207 | 0.0272 | 0.027228 | within 0.00005 |
| Education | 13.395 | 0.0012 | 0.001234 | within 0.00005 |
| Ethnicity | 3.673 | 0.1594 | 0.159374 | within 0.00005 |
| Race | 2.799 | 0.2467 | 0.246720 | within 0.00005 |

The degrees of freedom of 2 is the value printed in the footnote. The nominal recomputed values were compared with the printed values at the printed precision.

Derived checks not counted in the verdict. For the Table 5 effect sizes, r equals Z divided by the square root of N, with N = 295 for CU versus LMCI (148 plus 147) and N = 258 for CU versus AD (148 plus 110). All 20 printed r values (ten features, two comparisons) agree with this relation at two decimals. This is a derived consistency check and no kernel check type covers it.

Discrepancies not counted. (a) Table 3 reports a subtotal of 75.45 for the top eight features in the LMCI versus AD comparison. The printed component values sum to 75.53, and the rounding bounds of eight two-decimal values (plus or minus 0.04) do not reach 75.45. The CU versus LMCI subtotal (69.1) and CU versus AD subtotal (86.74) match their components. (b) Table 1 ε² for ADNI_MEM is printed as 0.63, while H divided by (N minus 1) with N = 405 gives 0.659. For ADNI_EF, the printed 0.388 versus a derived 0.3997. The other nine ε² rows match this formula to the printed precision, so these two rows do not follow the same computation. (c) The gender row prints P = 0.3268, while the recomputed p is 0.32693 and the bounds from rounding H = 2.236 to plus or minus 0.0005 are 0.32685 to 0.32701. The printed value lies just outside those bounds. (d) Race percentages for CU sum to 98 percent (89, 7, and 2), which may reflect an unprinted category.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chi-square p-value with 2 degrees of freedom is a deterministic function of H, with the survival function exp(minus H divided by 2). For the education row, the printed p of 0.0012 at four decimals requires a p-value between 0.00115 and 0.00125 (derived), and the nominal recomputed value of 0.001234 falls inside that interval. The printed H of 13.395 can move by plus or minus 0.0005 without changing the verdict.

For the gender row, the printed p of 0.3268 is consistent with a printed H only if the exact statistic lies between 2.2365 and 2.2371 (derived), which would round to 2.237 rather than the printed 2.236. The nominal recomputed value is 0.32693 (derived). A statistic of 2.2375 would give 0.32669 (derived), which rounds to 0.3267. This is recorded as a sensitivity bound and not as a correction.

The ε² discrepancy for ADNI_MEM would require N minus 1 between 419.3 and 426.0 (derived from H divided by the printed 0.635 to 0.625), that is a total N of about 420 to 427, which exceeds the printed total of 405. The subtotal discrepancy in Table 3 would require one component to differ by about 0.08 to match the printed subtotal. Neither counterfactual is asserted as the actual cause.

## Falsification Checks & Alternative Explanations

Each of the four clean checks was run with the verbatim methods sentence as its falsification reference. The degrees-of-freedom value of 2 is printed in the footnote and was not inferred.

The GRIM arithmetic check was considered for the MMSE means (29.06 with n = 148, 27.61 with n = 147, and 23.14 with n = 110) and was not run. GRIM requires integer-valued data, and the paper's methods do not state that MMSE totals were used as integers, so the premise could not be confirmed from the paper alone.

Alternative explanations considered for the discrepancies: (a) the ADNI_MEM and ADNI_EF rows may be computed on a different set of participants or with different missing-value handling than the other Table 1 rows; (b) the Table 3 subtotal may have been computed from unrounded component values or a different feature list; (c) the gender p-value may come from a continuity or tie correction not described in the text. None of these alternatives was tested beyond the printed values.

## Limitations & Scope of Verdict

The verdict covers four printed Kruskal-Wallis p-values in Table 1, each recomputed from its printed chi-square statistic and the printed footnote degrees of freedom. It does not cover the random forest classification accuracies in Table 4, which are averaged over five-fold cross-validation and cannot be reproduced from printed values, nor the feature importances in Table 3 beyond the subtotal arithmetic described above. The Pearson correlation results (Figures 2 and 3), the regression-based age adjustment, and the Supplementary figures were not recomputed. ADNI source data were not retrieved, so no per-participant verification was possible. Figure-based values were not used in the verdict. Rounding bounds limit precision to the printed decimals. The discrepancies listed above are recorded as differences between printed values and their stated computations, and no conclusion about their cause is drawn.
