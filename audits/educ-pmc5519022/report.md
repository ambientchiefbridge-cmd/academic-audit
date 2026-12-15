# Audit Report: Effect of child marriage on girls' school dropout in Nepal: Analysis of data from the Multiple Indicator Cluster Survey 2014

- Work ID: `educ-pmc5519022`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0180176`
- PMCID: `PMC5519022`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5519022` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5519022&retmode=xml` (SHA-256: `5c0f07ca0041f5178ac9778af3fe17a7eb1f061de646efe32bef930b1179eb96`)

The target paper is a cross-sectional analysis of the Nepal Multiple Indicator Cluster Survey (MICS) 2014. Its marriage and schooling regressions are restricted to girls aged 15 to 17, with an analytic sample of n = 1,351 for the unadjusted odds ratios and n = 1,344 for the adjusted odds ratios. Tables 1 and 2 are restricted to women aged 20 to 24. The cached JATS XML contains seven tables and no figure elements, so no figure values were read. The XML lists two supplement files, which were not opened. The cached editorial metadata gives a received date of 2016-09-16, an accepted date of 2017-06-12, and a publication date of 2017-07-20. The paper states that it received no specific funding.

The audit uses only the printed tables and the stated Methods. No survey microdata, sampling weights, or design variables are contained in the cached source, so the design-based standard errors cannot be rebuilt from the paper.

## Audited Claims & Verbatim Quotes

Three printed blocks were audited, together with one Methods sentence that states how the percentages were weighted.

Table 4 gives the counts and percentages of girls aged 15 to 17 by schooling and marital status:

> "of girls aged 15-17 by schooling status and marital status (n = 1,351). Married Unmarried In school 53 (3.9) 1,040 (77.0) Out of school 111 (8.2) 147 (10.9) Data are n (weighted %)."

Table 3 gives the weighted shares of married and unmarried girls by schooling status:

> "marital status Married Yes 202 (11.8%) - - - - No 1,429 (88.2%) - - - - Schooling a P < 0.001 In-school 1,093 (78.5%) 53 (31.2%) 1,040 (84.9%)"

Table 6 gives the unadjusted and adjusted odds ratios for school dropout:

> "Associations between child marriage and school dropout. Unadjusted OR 95% CI Adjusted OR a 95% CI Married 12.40 *** [7.54, 20.40] 10.04 *** [5.84, 17.25] n = 1351 for OR; n = 1344 for adjusted OR."

The Methods sentence on weighting reads:

> "Weighted percentages were calculated to compare demographic and socioeconomic characteristics among married and unmarried girls"

Every number above is printed in the paper. Values marked as derived in the sections below were computed from these printed values.

## Deterministic Forensic Verification

Three substantive checks were run with the repository kernel. Each one takes printed values only. None of the three is a containment-only check.

1. Contingency reproduction (Table 4, check chk-1). Each printed cell percentage was recomputed as the count divided by the stated n of 1,351. The derived values are 53 / 1,351 = 3.92, 1,040 / 1,351 = 76.98, 111 / 1,351 = 8.22, and 147 / 1,351 = 10.88. Each one rounds to its printed value at one decimal (3.9, 77.0, 8.2, and 10.9). The row and column structure sums to 1,351. Verdict: REPRODUCED_CLEAN, with no anomalies returned by the kernel.

2. Subgroup weighted-mean conservation (Table 3, schooling row, check chk-2). The printed total in-school share of 78.5% should equal the average of the married and unmarried in-school shares, weighted by the printed shares of married (11.8%) and unmarried (88.2%) girls. The weights were entered as 118 and 882 (sum 1,000) because the printed shares are one-decimal values. The derived weighted mean is 0.118 x 31.2 + 0.882 x 84.9 = 78.56, which differs from the printed 78.5 by 0.06. The kernel tolerance is twice the half-unit at one decimal, which is 0.10, so the value is not flagged. The same identity for the out-of-school row gives 21.44 derived against 21.5 printed, a difference of 0.06, and is reported here as supporting arithmetic.

3. Log-scale interval midpoint (Table 6, unadjusted OR, check chk-3). The geometric midpoint of the printed interval is the square root of 7.54 times 20.40, which is 12.40 to two decimals and matches the printed OR. The implied log-scale standard error is 0.254 and the implied Wald z is 9.9, both derived from the interval width. The kernel returned an asymmetry z of 0.0007 and no containment or confidence-interval versus p-value anomaly. The adjusted row gives a derived midpoint of 10.04 against a printed 10.04. Verdict: REPRODUCED_CLEAN.

Two further reconciliations were computed as supporting evidence and were not entered as separate checks. First, the printed Table 5 odds ratios are the reciprocals of the Table 6 odds ratios: 1 / 12.40 = 0.081 (printed 0.08), and the interval 1 / 20.40 = 0.049 to 1 / 7.54 = 0.133 (printed 0.05 to 0.13). For the adjusted row, 1 / 10.04 = 0.100 (printed 0.10), and 1 / 17.25 = 0.058 to 1 / 5.84 = 0.171 (printed 0.06 to 0.17). Second, the crude OR implied by the printed Table 3 row shares is (68.8 / 31.2) / (15.1 / 84.9) = 12.398. Across the full plus or minus 0.05 rounding range on each of the four printed shares, this crude OR runs from 12.32 to 12.48, which contains the printed 12.40.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram links the printed weighted shares in Table 3 to the derived crude odds ratio, and then to the printed Table 6 unadjusted odds ratio and its reciprocal in Table 5. The Table 4 counts are shown alongside because they reproduce the printed percentages but do not reproduce the printed odds ratio (see the falsification section).

Sensitivity to rounding. The crude odds ratio moves by about 0.08 across the full rounding range of its inputs, from 12.32 to 12.48. The printed 12.40 sits near the centre of that range, so the printed value does not depend on any particular rounding of the inputs. For the subgroup identity, a printed one-decimal total would be flagged only if the derived weighted mean differed from it by more than 0.10. The derived in-school total is 78.56 at the printed inputs. Across the envelope of input rounding, the derived total runs from 78.49 to 78.64, and this range overlaps the interval of values that would print as 78.5 (78.45 up to 78.55). The check is therefore consistent, although the printed value sits toward the low end of what the rounded inputs allow.

Counterfactual weight. Holding the printed means of 31.2% and 84.9% fixed, the married weight that reproduces 78.5% exactly is 11.92%. The printed weight is 11.8%. The gap of 0.12 points is larger than the 0.05 rounding of the printed weight, but it falls inside the input rounding envelope described above, which is the reason the identity is reported as consistent rather than as an exact match.

## Falsification Checks & Alternative Explanations

Four alternative explanations were considered before the verdict was set.

First, the label in the Table 4 footnote says the data are weighted percentages, but the printed percentages equal the counts divided by 1,351 at one decimal. That makes them unweighted shares of the total sample. This mismatch was not counted as a finding. The printed percentages reproduce under the unweighted denominator, and the odds ratios in Tables 5 and 6 do not depend on those four percentages.

Second, the crude odds ratio computed directly from the Table 4 counts is (111 / 53) / (147 / 1,040) = 14.82, and from the printed Table 4 percentages it is 14.85. Neither reproduces the printed unadjusted OR of 12.40. The printed value does reproduce from the weighted row shares in Table 3 (12.398). The difference therefore disappears under the weighted denominator that the Methods describe, and it was not counted.

Third, the subgroup identity uses the printed weights. If the unweighted counts of 202 married and 1,429 unmarried girls are used as weights instead, the derived total is 78.25, which is 0.25 points below the printed 78.5. This is the expected gap between weighted and unweighted shares and was not counted, because the weighted reading reproduces the printed total.

Fourth, the Table 7 odds ratio for Kirat, 2.31 with interval [1.00, 5.34], carries a single-star marker for p < 0.05. The lower bound prints as 1.00, so the interval sits at the edge of 1. The Wald p derived from the printed upper bound is about 0.050, and across the rounding envelope of the printed odds ratio and upper bound it runs from 0.049 to 0.052. The star is therefore on the boundary of the decision, which is a discrepancy that was noted and not counted.

Other items were checked and produced no finding. The percentages in Table 1 sum to 100.1 and those in Table 2 sum to 99.9, both within rounding for their numbers of entries. No value tuple is duplicated across rows of the tables, apart from repeated header rows. The Table 1 and Table 2 denominators (n = 1,092 and n = 326) cannot be reconciled with the weighted percentages without the weights, so they were not tested. The Table 3 covariate p-values are design-based tests with unknown degrees of freedom and were not recomputed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three recomputations from printed numbers: a count-to-percentage reproduction in Table 4, a weighted subgroup identity in Table 3, and a log-scale interval midpoint for the unadjusted odds ratio in Table 6. Together with the supporting reciprocal and crude-odds-ratio reconciliations, these show that the printed tables are internally consistent to their stated precision, with the one labelling discrepancy noted above.

The verdict does not test the adjusted logistic models in Tables 5, 6, and 7 beyond their printed intervals. Recomputing those estimates would require the MICS microdata, the survey weights, and the clustering and stratification variables, none of which are in the cached source. The two supplement files listed in the XML were not opened. The design-based p-values in Table 3 were not recomputed.

The verdict makes no statement about the substantive conclusions of the paper, the adequacy of the survey design, or the adjusted estimates. The Table 4 labelling discrepancy and the borderline significance marker in Table 7 are reported here as discrepancies that were not counted as findings.
