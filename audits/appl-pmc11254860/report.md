# Audit Report: Treatment Referrals Post-prohibition of Alcohol Exclusion Laws: Evidence from Colorado and Illinois.

- Work ID: `appl-pmc11254860`
- Track: `applied-econ`
- DOI: `10.1007/s11606-023-08544-2`
- PMCID: `PMC11254860`
- Journal: Journal of general internal medicine

## Target Work & Canonical Source Anchors

- Canonical source: `pmc_pmc11254860` (`jats_xml`), the PMC full-text XML cached for this audit (SHA-256: `316ea043ca1466c04147a68a881edcca704cdb1dab91f333abbc4c5bf91d3eb8`). All quotations below are taken from that XML.
- Not retrieved: the supplementary file (ESM 1, DOCX), which holds the any-alcohol outcome analysis, and the figure images (Figures 1 to 3). No value in this report was read from a figure image.
- The paper estimates how repeal of alcohol exclusion laws (AELs) in Colorado (effective 1 January 2007) and Illinois (effective 1 January 2008) relates to state-level counts of alcohol-primary treatment admissions referred by healthcare professionals. The design is a heterogeneous difference-in-differences model with state covariates, using Treatment Episode Data Set (TEDS) data for 2002 to 2017. Table 1 gives state-specific ATETs by calendar year (Colorado and Illinois, 2003 to 2017). Table 2 gives combined ATETs by year (2007 to 2017). Table 3 gives ATETs by exposure time relative to repeal (-5 to 10).

![Audit mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The sealed claim compares a sentence in the results text with Table 1. The sentence reads: "persistent through 2011. Specifically, the repeal of AELs was associated with an additional 929 treatment admissions ( p -value = 0.078) when compared to states with no similar policy (the control group)." The Table 1 Colorado row for 2009 reads: "2009 929.28 259.13, 1599.38 0.007". The estimate in the sentence (929) is printed only in that row, and the p-value printed in the sentence (0.078) is printed in the Colorado 2008 row, which reads "2008 448.05 -49.53, 945.64 0.078". The sentence does not name a year.

The second group of audited claims is the set of estimate-and-p pairs in the results text, together with the four values in the abstract. The text gives Illinois 2008 to 2011 as 859 (p < 0.001), 1392 (p < 0.001), 1770 (p = 0.017) and 1857 (p = 0.009), and Colorado 2011 as 2183 (p < 0.001). It gives the combined 2008 to 2011 values as 653 (p = 0.003), 1161 (p = 0.001), 1388 (p = 0.022) and 2020 (p < 0.001). The abstract gives 653, 1161, 1388 and 2020 for the same years. In total the results text supplies ten estimate-and-p pairs (including the sentence above) and the abstract supplies four values.

## Deterministic Forensic Verification

Rows run and rows sealed:

- Table 1: 30 rows (15 Colorado, 15 Illinois). For each row I recomputed the CI midpoint, which should equal the printed estimate for a symmetric interval, and a two-tailed p from the printed estimate and CI half-width under a normal reference (derived values). The p reproduces at printed precision in 29 of 30 rows. The midpoint agrees with the printed estimate within the 0.01 rounding tolerance in 26 of 30 rows.
- Table 2: 11 rows (2007 to 2017). Each combined value was compared with the equal-weight average of the printed state estimates for the same year (derived). For 2007 only Colorado is compared, because Illinois repeal took effect in 2008. Nine of the ten averages from 2008 onward agree within 0.01. The exception is 2012 (see below).
- Table 3: 16 rows (exposure -5 to 10). Each value was compared with the equal-weight average of the state estimates at the same event time (derived). Exposure -5 and exposure 10 contain one state each. Twelve of the fourteen two-state averages agree within 0.01. The exceptions are exposure 2 and exposure 5 (see below). Exposures -5 and 10 match the single state value exactly.
- Text and abstract: 10 estimate-and-p pairs and 4 abstract values were compared with the tables. All agree at printed precision except the Colorado sentence sealed below. The Illinois 2009 p < 0.001 is consistent with the printed table p of 0.001, because values from 0.0005 up to 0.001 satisfy both.
- Sealed: 1 check (`claim_consistency`, mode `matched`), with verdict CLAIM_CONSISTENCY_MISMATCH. The sentence gives p = 0.078, the table gives p = 0.007 for the same estimate, and the gap of 0.071 (derived) is 71 times the 0.001 tolerance at three decimals. The overall verdict is FINDING_CONFIRMED, provisional on author response.

Discrepancies found but not sealed. None of them fails a kernel check that this repository can run on the printed numbers, so each is listed here with its reason.

- Colorado 2012 (printed estimate 804.18). The printed CI (-352.41, 1960.56) has midpoint 804.075 (derived), 0.105 from the printed estimate, which is 10.5 times the tolerance. Table 2 for 2012 (885.23) and Table 3 at exposure 5 (1053.24) reproduce only if the Colorado 2012 estimate is 804.08. With 804.08, the CI midpoint rounds to 804.08, the equal-weight average with Illinois 2012 (966.38) is 885.23, and the average with Illinois exposure 5 (1302.39) is 1053.235, which rounds to 1053.24. This is a single-digit change and is a hypothesis, not a confirmed correction. It is not sealed because no kernel tests CI midpoints for these ATETs, the CI method is not stated, and the averaging scheme for combined values is not stated.
- Illinois 2014 (printed estimate 1480.71). The printed CI (-1337.74, 4299.27) has midpoint 1480.765 (derived), 0.055 from the estimate, which is 5.5 times the tolerance. The p (0.303) reproduces. Not sealed for the same reason as above.
- Illinois 2017 (printed estimate 3232.80). The printed CI (-1779.23, 8042.83) has midpoint 3131.80 (derived), 101.00 from the estimate. The printed p of 0.188 differs from the normal-reference p of 0.197 (derived) from the printed estimate and CI. Table 2 (2017) and Table 3 (exposure 9) each imply an Illinois 2017 value near 3232.80 (derived: 2 x 656.64 + 1919.51 = 3232.79, and 2 x 731.63 + 1769.55 = 3232.81). The printed CI bounds therefore appear to disagree with the estimate. Not sealed: no kernel accepts a CI and estimate without a printed standard error or statistic, so a containment or midpoint test would not be substantive, and the CI method is not stated.
- Colorado 2009 (printed estimate 929.28). The printed CI midpoint is 929.255 (derived), 0.025 from the estimate, which is 2.5 times the tolerance. The p (0.007) reproduces. Not sealed for the same reason.
- Table 2, 2012 (885.23) against the equal-weight average of Colorado and Illinois 2012 (885.28, derived). The difference is 0.05, which is 5 times the tolerance. The same averaging reproduces the other combined values to rounding, so it is the most likely scheme. The paper does not state the scheme, so the difference is not sealed. It is the same discrepancy as the Colorado 2012 item above.
- Table 3, exposure 2 (1349.69) against the average of Colorado 2009 and Illinois 2010 (1349.705, derived). The difference is -0.015, 1.5 times the tolerance. Not sealed for the same reason.
- Table 3, exposure 5 (1053.24) against the average of Colorado 2012 and Illinois 2013 (1053.285, derived). The difference is -0.045, 4.5 times the tolerance. Same reason as the Colorado 2012 item.

Values that reproduce at printed precision and were checked by hand without a sealed check: the Colorado 2011 estimate 2183 with p < 0.001; the Illinois 2008 estimate 859 with p < 0.001; the Illinois 2010 and 2011 estimates 1770 and 1857 with p = 0.017 and 0.009; the combined values 653, 1161, 1388 and 2020 with their p values; and the abstract values. All other Table 2 values (2008, 2009, 2010, 2011, 2013 to 2017) and all other Table 3 two-state values (exposures -4, -3, -2, -1, 0, 1, 3, 4, 6 to 9) agree with the averages within the 0.01 tolerance; exposure 2 and exposure 5 do not, and neither does Table 2 for 2012.

## Counterfactual Mechanism & Sensitivity Analysis

The sealed mismatch is a reporting error in one sentence. The Colorado 2009 row is internally consistent: its printed CI (259.13, 1599.38) gives a normal-reference p of 0.0066 (derived), which rounds to the printed 0.007. The 2008 row is also internally consistent: its printed CI gives 0.0776 (derived), which rounds to the printed 0.078. The sentence therefore appears to attach the 2008 p-value to the 2009 estimate.

Headline sensitivity. If the sentence's value of 0.078 were correct for the 929 estimate, Colorado 2009 would not be significant at 0.05, while the same paragraph describes a significant increase from 2009. The table value of 0.007 supports that description. The combined 2008 to 2011 estimates, the Illinois estimates, the abstract values and the conclusion do not use this sentence. The finding is therefore recorded as not affecting the headline.

Sensitivity to the Colorado 2012 question. If the Colorado 2012 estimate were 804.08 rather than 804.18, the p-value would be 0.173 under the normal reference (derived: 804.08 / 590.05 gives p = 0.1730), which equals the printed value. The significance decision for Colorado 2012 is therefore unchanged. The Illinois 2017 discrepancy, if the estimate is correct and the bounds are wrong, does not change any significance decision, because the printed p is 0.188 in either case.

## Falsification Checks & Alternative Explanations

For the sealed check, the required falsification items were run and recorded in the proof file. The alternatives tested for the Colorado 2009 p-value are these. A one-sided test gives 0.0033 (derived). A Bonferroni correction over the 15 Colorado p-values gives 0.0985 (derived). A Holm correction over the same 15 values gives 0.0788 (derived), which rounds to 0.079 and not 0.078, and applying Holm to the whole Colorado column would give 0.776 for the 2008 row, against the printed 0.078. A Benjamini-Hochberg correction gives 0.0246 (derived). A t reference would need about 2.8 degrees of freedom to give 0.078 (derived), a value the paper does not state. None of these reproduces 0.078 for the 2009 row while keeping the printed values of the other rows.

Two other explanations were considered. First, the table p-value could be mistyped. The printed CI gives 0.0066 (derived), so the table's estimate, CI and p agree with one another. A typing error would have to change the CI as well. Second, the sentence could refer to a different specification, such as the any-alcohol outcome in the supplement. The supplement was not retrieved, so this cannot be excluded. The sentence's estimate of 929 is printed only in the Colorado 2009 row of the primary table, which makes this explanation less likely.

For the unsealed items, the principal benign alternatives are these. The CI method is not stated. An asymmetric interval, such as a bootstrap percentile interval, would move the midpoint away from the estimate and could explain the Colorado 2009, Colorado 2012, Illinois 2014 and Illinois 2017 deviations, although the size of the Illinois 2017 deviation (101.00) is large. The averaging scheme for the combined and exposure-based values is not stated. Unequal weights could reproduce Table 2 for 2012 with a Colorado weight of 0.5003 (derived) rather than 0.5, but no unequal scheme is stated and every other year agrees with equal weights. Covariate-adjusted ATETs are not raw means, so a weighted-mean conservation check does not apply to them.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, with one sealed claim-consistency mismatch at severity tier 2 that does not affect the headline. It is provisional. It rests on the printed text and Table 1, and the author response is unknown.

Limitations of this audit. The supplementary file (ESM 1) and the figures were not retrieved, so no value from them is used. The CI method is not stated in the paper, so the midpoint and CI-based p-value recomputations are not deterministic for every row. The averaging scheme for combined values is not stated, so the Table 2 and Table 3 discrepancies are recorded but not sealed. Weighted-mean conservation checks are excluded because the ATETs are covariate-adjusted. The sentence's time label is inferred from the printed value, because the sentence names no year; the finding does not depend on that label.

Counts. Rows run: 30 (Table 1), 11 (Table 2), 16 (Table 3), 10 estimate-and-p pairs and 4 abstract values from the text. Sealed checks: 1. Unsealed discrepancies: 7, listed above.
