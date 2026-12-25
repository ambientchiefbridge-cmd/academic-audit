# Audit Report: Capturing experienced invisibility among people with multiple stigmatized identities: The experienced invisibility scale protocol.

- Work ID: `psyc-pmc13722165`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0361028`
- PMCID: `PMC13722165`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a registered-report protocol with pilot data on the Experienced Invisibility Scale (EIS), published in PLOS One in 2026. The canonical source is the publisher JATS XML for PMC13722165, anchored as `pmc_pmc13722165`. The pilot sample was 431 psychology undergraduates recruited at one university; 41 were excluded for failing attention checks, leaving N = 390. Studies 1 to 3 are described as planned and print no results, so the audit covers the pilot tables (Tables 3 to 8) and the pilot results text. Tables 1 and 2 list aims and hypotheses. Figures were not used as a source of numbers. The associated research-repository data and code were not retrieved, so every value below is a printed value from the article, a value derived from printed values, or a value read from the printed table text.

## Audited Claims & Verbatim Quotes

Four kinds of claim were checked against their printed numbers.

First, the CFA model comparisons in Table 4 (chi-square, degrees of freedom and RMSEA for five models), with the analysed sample of N = 390 taken from the pilot methods. Five single-group RMSEA values were sealed as checks.

Second, the pilot text reporting a multigroup latent-mean contrast of the form "M = 0.35, SE = 0.10, z = 2.504, p = .012" for White women compared with racially minoritized men on the Unnoticed factor. This value is sealed as a finding, because its printed mean and standard error do not reproduce the printed z.

Third, the pilot text reporting "M = -0.13, SE = 0.09, z = -1.1353, p = .176" for racially minoritized men compared with White men on the Unnoticed factor. The printed z does not reproduce the printed p or the printed mean and standard error. This value is sealed as a finding under two checks.

Fourth, the abstract's statement that the EIS "is most likely to be experienced by those with multiple stigmatized identities". This is interpretive, is not sealed, and is compared with the pilot regression results in the inventory.

## Deterministic Forensic Verification

Rows run and sealed. Eight checks were sealed. Five are single-group RMSEA checks from Table 4, all reproducing: one-factor 0.125, two-factor orthogonal 0.131, two-factor oblique 0.087, two-factor correlated-errors 0.054 and bifactor 0.031. Three are checks on the two Unnoticed-factor contrasts above, and all three fail. The three failing checks are one regression_consistency check on the White women and racially minoritized men contrast, one nhst z check on the racially minoritized men and White men contrast, and one regression_consistency check on that same contrast. The last two re-express the same printed statistic, so they count as one substantive check, but both are sealed because both fail.

Rows run without sealing, all reproduced within rounding. The eighteen latent-mean contrasts (M, SE, z, p) were recomputed as two-tailed normal tests with rounding bounds on each printed value. Seventeen reproduce p from the printed z within rounding. The exception is the racially minoritized men and White men Unnoticed contrast, whose z of -1.1353 gives p of .256, not the printed .176, and which is sealed. Sixteen reproduce z from the printed mean and SE within rounding. The two exceptions are that same contrast and the White women and racially minoritized men Unnoticed contrast, whose z of 2.504 does not match its mean and SE; both are sealed. Seven regression triples (b, SE, z) reproduce, with two printed as p < .001, which were read as inequalities. The chi-square difference tests in the CFA paragraph reproduce: 210.382 minus 108.347 gives 102.035 against printed 102.03, and 108.347 minus 57.403 gives 50.944 against printed 50.945. Both sit inside the rounding of the printed chi-square values. In Table 8, the chi-square differences reproduce within rounding (25.80 against printed 25.81; 32.20 against printed 32.19), all df differences reproduce, and all eight Delta CFI and Delta RMSEA values reproduce to the printed decimals.

Correlations in Tables 6 and 7 were run at N = 390. There are 76 correlations (55 in Table 6 and 21 in Table 7). Two-tailed p values were computed from each r, and Fisher 95% intervals were computed and compared with the printed intervals. All printed star levels reproduce except one cell: ESL with sexual minority, r = .10, printed without a star. At r = .10 exactly the two-tailed p is .048, but the printed interval lower limit of -.00 implies a rounded r below .0992, where p is above .05. So the absence of a star is consistent with rounding and is not a finding. All printed intervals fall within .01 of the N = 390 intervals. Per-correlation N is not printed because the paper uses pairwise deletion, so these results assume N = 390 for every cell.

Rows not sealed, with reasons. The omega-subscale ratio for the unheard factor is printed as 18% in the text. The printed omega (.16) and omega-subscale (.02) give 12.5%, with a range of 9% to 16% under rounding. No kernel mode computes omega ratios, so this row is reported here and not sealed. The race and ethnicity percentages are printed without counts. Six rows reproduce at N = 390. Black 7.23% has no integer count out of 390, and the two 0.29% rows also have none. The contingency kernel requires printed counts, so these rows are unsealed. The sexual-orientation list sums to 102.64%, and the paper does not say the categories are exclusive, so the 77% heterosexual row is not tested as a partition. Under the same reasoning the race list (sum 100.88%) is not treated as a partition. The one-factor variance share is .41 in Table 5 and 40% in the text, a gap of 0.01 that equals the sum of the rounding allowances, so it is inside tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the White women and racially minoritized men contrast, the printed mean 0.35 (rounding bounds 0.345 to 0.355) and standard error 0.10 (0.095 to 0.105) give a signed ratio between 3.29 and 3.74. The printed z of 2.504 lies outside that range. The printed p of .012 matches z = 2.504 (recomputed two-tailed p 0.0123), so the z and the p agree with each other and the mean and standard error do not agree with them. Reproducing z = 2.504 at M = 0.35 requires an SE of about 0.140 (range 0.138 to 0.142). The same paragraph also prints each group against White men: 0.12 for White women and -0.13 for racially minoritized men. Their difference is 0.25 (0.24 to 0.26 under rounding), not 0.35. A mean of 0.25 with SE 0.10 gives a ratio of 2.5, which matches the printed z. The printed mean is therefore the value that does not fit. Under the mean-and-SE reading the two-tailed p would be about .0002 to .001. Both readings are significant at .05, so the significance decision is unchanged.

For the racially minoritized men and White men contrast on the Unnoticed factor, the printed z of -1.1353 gives a recomputed two-tailed p of 0.2562 (one-tailed 0.1281), against the printed .176. The printed mean -0.13 and SE 0.09 give a ratio between -1.32 and -1.59 under rounding, and the printed p of .176 corresponds to |z| of about 1.35, which lies inside that range. So the printed p agrees with the mean and standard error, and the printed z is the value that does not fit. Reproducing z = -1.1353 at M = -0.13 would need an SE of about 0.114. Both candidate p values, .176 and .256, are above .05, so the significance decision is unchanged.

The values used in these two paragraphs are printed values (means, standard errors, z values, p values), derived values (recomputed p values, ratio ranges, implied SEs) and no figure reading. All derived values were computed from the printed decimals with the rounding bounds stated.

## Falsification Checks & Alternative Explanations

Tailedness. The Unnoticed contrast for racially minoritized men was tested with both tails. Neither the two-tailed p (.256) nor the one-tailed p (.128) reproduces the printed .176.

Reference distribution. The ratio bounds used for the mean-and-SE check do not depend on degrees of freedom, because they are computed from the printed mean and SE before any reference distribution is applied. Changing the reference distribution therefore cannot clear either mismatch. The sealed checks use the normal reference, which is the usual Wald reference for a model z value.

Rounding. Rounding of the printed mean and SE cannot close the White women and racially minoritized men gap, because the smallest possible ratio is 3.29 against a printed z of 2.504.

Adjustment. The paper states no multiplicity correction and no model adjustment for these pairwise latent-mean contrasts. The unadjusted reading is the only reading available, and the sealed checks use it.

Stated versus unstated. The paper does not say whether the reported standard errors are robust or model-based, and it does not print the latent-mean model output. A different specification is not needed to explain the first contrast, because the group means printed in the same paragraph differ by 0.25, the value that fits the printed SE, z and p. For the second contrast the printed mean, SE and p agree with each other and the printed z does not.

Other checks. The one-factor-to-bifactor RMSEA values and the multigroup RMSEA values are consistent with N = 390, and the kernel tolerance for RMSEA is 0.015 absolute, so the RMSEA checks are sensitive only to large departures. CFI and TLI cannot be recomputed because the baseline-model chi-square is not printed.

## Limitations & Scope of Verdict

The verdict covers the printed pilot tables and the pilot results text only. Studies 1 to 3 are planned and print no results, so no claim about them is tested. The verdict uses printed values only. The associated data and code were not retrieved, so no value was recomputed from raw responses. Correlation checks assume N = 390 because per-correlation N is not printed under pairwise deletion. The race, ethnicity and sexual-orientation percentages are not sealed because counts are not printed. The omega ratio is not sealed because no kernel mode covers it.

The two sealed findings concern secondary contrasts between intersectional groups on the Unnoticed factor. Each finding is a mismatch between printed numbers in the same sentence. Neither finding changes a significance decision, and neither bears on the scale-structure conclusion, which rests on the CFA and bifactor values checked above. The supplementary file S1, which describes the exploratory item reduction from 13 to 12 items, was not retrieved. Abstract wording is interpretive and is listed in the inventory without a verdict.
