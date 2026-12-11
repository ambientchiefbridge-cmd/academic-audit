# Audit Report: Vaping and smoking trajectories among youth and adults in the United States across the period 2014-2022.

- Work ID: `nutr-pmc12968259`
- Track: `nutrition-epi`
- DOI: `10.3389/fpubh.2026.1775015`
- PMCID: `PMC12968259`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc12968259` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12968259&retmode=xml` (SHA-256: `b2a5dbcc69bd24640d058abddfb2c0d1da9b8807a166b32dd4916ad0e4949546`)

The target is a descriptive analysis of two PATH Study periods, 2014 to 2017 and 2019 to 2022, using weighted population estimates for youth ENDS use and adult cigarette discontinuation. The cached JATS XML contains four tables (Table 1 to Table 4) and no figure files. Unweighted subject counts are 9,582 youth and 8,999 adults who smoked cigarettes in 2014, and 7,325 youth and 5,800 adults in 2019, as printed in the Overall rows of Table 1 and Table 3. The paper also cites one supplement (Supplementary Tables S1 to S16 and Supplementary Figures S1 to S9), which was not available in the cached record. The editorial metadata record a publication date of 2026-02-23.

## Audited Claims & Verbatim Quotes

The audit focused on the adult cigarette discontinuation values in Table 3, because those values are the only printed row-level percentages in the paper that can be tested against their own printed weighted counts. The Results text states that "20.0% (95% CI: 16.3-31.5%) discontinued cigarette smoking in 2017" for adults who smoked cigarettes and used ENDS frequently in 2014. The Table 3 row reads "Cigarettes+frequent ENDS 116 627,000 [483,000-771,000] 28 144,000 [88,000-201,000] 20.0 [16.3, 31.5]". The same table gives the 2019 cohort row as "Cigarettes+frequent ENDS 530 3,778,000 [3,393,000-4,163,000] 234 1,601,000 [1,344,000-1,858,000] 42.4 [37.0, 47.9]".

The Discussion also compares populations: it states that there were "approximately four times more youth vaping frequently than adults quitting smoking when they vaped frequently across the period 2014-2016-2017", and it compares 35% and 24% cigarette discontinuation rates for adults who used ENDS less frequently and adults who did not use ENDS. These comparative statements were examined for arithmetic consistency with the printed table values but were not counted as checks.

## Deterministic Forensic Verification

Three contingency checks were run with the `contingency` kernel. Each rounding bound below assumes that a printed weighted count is rounded to the nearest 1,000, so the true value lies within 500 of the printed value. Unweighted counts are integers and carry no rounding bound.

Check chk-1 (verdict REPRODUCED_CLEAN) covers the 2014 weighted rows. The cigarettes-only row gives 7,221,000 of 38,287,000 = 18.86% (printed 18.9%), the cigarettes-plus-less-frequent row gives 2,300,000 of 11,407,000 = 20.16% (printed 20.2%), and the overall row gives 9,665,000 of 50,321,000 = 19.21% (printed 19.2%). The three row denominators (38,287,000, 11,407,000 and 627,000) sum to the printed overall 50,321,000, and the three numerators (7,221,000, 2,300,000 and 144,000) sum to the printed overall 9,665,000. The cells in the second column of the check table are derived as denominator minus numerator.

One 2014 value was recorded and not counted. For the cigarettes-plus-frequent-ENDS row, the printed numerator of 144,000 divided by the printed denominator of 627,000 gives 22.97%, with rounding bounds of 22.87% to 23.06%, while the printed percentage is 20.0%. The printed 95% CI for that percentage is 16.3 to 31.5. A logit-scale interval centred on the point estimate would have its centre at 23.03% (derived; 22.98% to 23.09% across the rounding of the bounds), which agrees with the count ratio and not with 20.0%. The printed counts, their own confidence intervals and the percentage interval are therefore mutually consistent with about 23.0%, and the printed 20.0% differs from that value by one digit. Because this is consistent with a single-digit printing difference, it is not counted as a defect.

Check chk-2 (verdict REPRODUCED_CLEAN) covers the 2019 weighted rows. Printed values reproduce within rounding: 7,894,000 of 33,656,000 gives 23.46% (printed 23.5%), 2,714,000 of 7,855,000 gives 34.55% (printed 34.6%), 1,601,000 of 3,778,000 gives 42.38% (printed 42.4%), and 12,208,000 of 45,289,000 gives 26.96% (printed 27.0%). The three row denominators sum to 45,289,000, which matches the printed overall denominator. The three row numerators sum to 12,209,000, which differs from the printed overall numerator of 12,208,000 by 1,000, a difference that the rounding of each printed count permits.

Check chk-3 (verdict REPRODUCED_CLEAN) covers the 2014 unweighted subject counts in Table 3. The row totals 6,755, 2,128 and 116 sum to 8,999, which equals the printed overall count. The numerators 1,240, 416 and 28 sum to 1,684, which equals the printed overall numerator.

Values not counted as checks: the Table 2 and Table 1 weighted percentages were spot-checked. For example, 14,000 of 62,000 gives 22.58% against a printed 22.9%, and the rounding bounds (21.6% to 23.6%) include the printed value. The Discussion sentence that describes 24% of adults who did not use ENDS discontinuing cigarette smoking corresponds to the printed 23.5% (exact 23.45%), which rounds to 23% at integer precision, not to 24%. This was recorded and not counted.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the arithmetic for the uncounted 2014 cigarettes-plus-frequent-ENDS discrepancy. The recomputed percentage is a direct ratio of two printed weighted counts, so the diagram is limited to values that were computed from those counts and the printed percentage.

For the printed 20.0% to follow from the printed denominator of 627,000, the numerator would have to be 125,400 (rounding range 125,087 to 125,714), which is 18,600 below the printed 144,000 (range 18,287 to 18,914 below). For the printed numerator of 144,000 to yield 20.0%, the denominator would have to be 720,000 (rounding range 715,711 to 724,311), which is 93,000 above the printed 627,000 (range 88,711 to 97,311 above). Neither value appears elsewhere in the printed tables for this row, and both would be inconsistent with the printed confidence intervals of the counts. A printed value of 23.0% would agree with the counts and with the percentage interval.

The Discussion comparison of youth and adult counts is sensitive to the choice of numerator. The youth figure of 625,000 is the overall count of youth who used ENDS frequently in 2017, and the adult figure of 144,000 is the count of adults who smoked cigarettes and used ENDS frequently in 2014 and did not smoke in 2017. Their ratio is 4.34 (bounds 4.32 to 4.36), which matches the phrase "approximately four times." Using the Table 4 count of 85,000 for adults who stopped at both measurements gives a ratio of 7.35, so the phrase depends on which adult count is used. No value in this paragraph was read from a figure image.

## Falsification Checks & Alternative Explanations

Each check carries the methods sentence on balanced repeated replication as its methods quote. The table footnote of Table 3 states that unweighted counts, rounded weighted counts and weighted row percentages are shown. The same footnote points to Table 2 for the weighted denominators, although the denominators are printed in Table 3, so the pointer is inconsistent with the table. No footnote gives an alternative denominator, numerator or adjustment for the cigarettes-plus-frequent-ENDS row. The cached full text contains no missing-data statement and no imputation statement.

Alternative explanations for the uncounted 20.0% value were considered in the following order. First, rounding of the printed counts cannot account for the gap, because the bounds exclude 20.0% by at least 2.87 percentage points. Second, the paper does not state whether the percentage was computed from the same weighted totals as the printed counts, or from a separate estimator; a separate estimator with replicate weights and Fay's adjustment could produce a different point estimate from the printed totals. This cannot be tested without the restricted-use PATH data or the analysis code, so it remains open. Third, a transcription error in the source would appear identically in the Results text and the table, which is the case here; the XML alone cannot distinguish this from an estimation difference. Fourth, a different subpopulation could explain the difference, but no alternative subpopulation count is printed for this row. The logit-scale centre of the printed percentage interval (23.03%) agrees with the count ratio, which favours a printing difference in the point estimate over a different estimator. For that reason the value was not counted.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of values printed in the cached JATS XML of this article, namely Table 1 to Table 4 and the sentences quoted above. The supplementary tables and figures were not examined, and the restricted-use PATH data were not available, so no weighted analysis was re-estimated. The rounding bounds assume rounding to the nearest 1,000 as stated in the table footnote. The verdict that the audited values reproduce rests on three checks covering the 2014 weighted rows, the 2019 weighted rows and the 2014 unweighted counts. The 20.0% value for the 2014 cigarettes-plus-frequent-ENDS row is recorded as an uncounted discrepancy. The audit does not assess the study design, the weighting strategy, the interpretation of the findings, or the causal claims discussed in the Discussion, and it makes no statement about the intent of the authors.
