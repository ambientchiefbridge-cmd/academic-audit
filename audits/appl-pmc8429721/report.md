# Audit Report: Aridity-driven shift in biodiversity-soil multifunctionality relationships.

- Work ID: `appl-pmc8429721`
- Track: `applied-econ`
- DOI: `10.1038/s41467-021-25641-0`
- PMCID: `PMC8429721`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited article reports field and microcosm data relating plant and soil microbial diversity to soil multifunctionality at 130 dryland sites along an aridity gradient in northern China. The canonical source is the PMC JATS XML, retrieved from the NCBI E-utilities endpoint and pinned by SHA-256 in the source snapshot (`pmc_pmc8429721`, SHA-256 `6743c8fa60d7cfbe27b069ecac263ddad9d52b3da1a24d358faf96366623ffcc`). The XML contains one table, Table 1, which reports a linear mixed-effects model with the columns df, ddf, MS, F, P, Estimate and VIF, plus the marginal and conditional R2 values in its footer. The main text states the site split used in the study: dry-subhumid 12, semiarid 42, arid 56 and hyperarid 20 sites, which sum to 130 (derived), and an aridity split at 0.8 into 54 less-arid and 76 more-arid sites, which also sum to 130 (derived).

The three supplementary files, the figures and the figure images were not downloaded, so no value in this audit was read from a figure image. Every number below is either printed in the article, derived by arithmetic from printed numbers, or derived from a probability distribution evaluated at printed values. The derivations are stated where they are used.

The pre-screening step reported zero statistical statements in running text (`nhst_scanned=0`) and zero count or percentage leads. Because Table 1 prints F statistics with their degrees of freedom, the table was examined directly and the audit rests on its printed statistics.

## Audited Claims & Verbatim Quotes

The audited unit is each row of Table 1 that prints an F statistic with a numerator df of 1, a denominator df (ddf) and a P value. Thirteen rows qualify. Eleven print a non-zero F and were sealed as individual `nhst` checks. Two rows (soil microbial diversity index, and plant species richness by soil microbial diversity index) print an F and mean square of zero and were bounded only.

The table footnote reads, in the desk-verified passage: "variance ratio, P probability of type-I error (two-sided), VIF variance inflation factor." The methods passage that defines the model reads: "We then employed analysis of variance based on type-I sum of squares in a linear mixed-effects model (Eq. ( 2 ); Table 1 )." Each sealed check carries its own row quote from `Table 1` (XPath `.//table-wrap[@id='Tab1']`) as its source locator; the quotes are those returned by the desk quote step and are reproduced in `proof.json`.

Text-to-table comparisons: the Results state that plant species richness, BNPP and soil clay content are positively associated with soil multifunctionality, and aridity and soil pH negatively. The printed Estimate signs agree (0.03, 0.05 and 0.18 positive; -0.36 and -0.26 negative). The Results also describe the aridity interaction with the soil microbial diversity index as significant and positive; its printed estimate is 0.26 with P 0.019, which agrees. These are sign and significance comparisons only, and no coefficient magnitude was checked, because no standard errors are printed.

## Deterministic Forensic Verification

Each sealed check recomputes the upper-tail p value of F(1, ddf) from the printed F and ddf with the F distribution (derived, scipy). The rounding of F (two decimals) and of ddf (one decimal) was propagated to a p interval for each row, and the printed P was compared with that interval at the printed precision. Eleven checks were run and eleven were sealed: ten reproduce, and one does not.

Ten rows reproduce within the rounding tolerance: Year (derived p 0.00434, printed 0.004); plant species richness (0.00052, printed below 0.001); BNPP (0.02628, printed 0.026); soil pH (0.00226, printed 0.002); soil clay content (0.00017, printed below 0.001); elevation (0.06594, printed 0.066); latitude (0.00039, printed below 0.001); aridity by plant species richness (0.05425, printed 0.054); and aridity by soil microbial diversity index (0.01890, printed 0.019). Longitude is listed separately below because it sits near a threshold.

Aridity does not reproduce. The printed F of 20.83 with ddf 18.7 gives a derived upper-tail p of 0.00022, with an interval of 0.00022 across the rounding of F and ddf. The printed value is 0.001, and at three decimals 0.00022 rounds to 0.000, not 0.001. The row is sealed as a finding, with the severity tier set to tier 3 (minor rounding), because the significance decision is unchanged: both values are below 0.05.

The MS column is consistent with the F column. Across the eleven rows with a non-zero F, the ratio MS/F ranges from 0.3574 to 0.3594 (derived), so the printed F values agree with a common denominator mean square of about 0.358. The aridity row gives 7.45 / 20.83 = 0.3577 (derived), which is inside that range, so the printed F of that row is consistent with its printed MS and the printed P is the value that differs.

Longitude (printed F 2.77, ddf 114.6, printed P 0.098) gives a derived p of 0.09878, which rounds to 0.099. The printed 0.098 is reached only when F is above about 2.7746 (derived), inside the rounding interval of F, which runs from 2.765 to 2.775. The kernel interval for this row, 0.09848 to 0.09908, overlaps the printed rounding interval of 0.0975 to 0.0985 in a narrow sliver. Because the check is consistent within tolerance, it is reported as reproducing, and the row is listed here as near the threshold.

Two rows print F = 0 and MS = 0. With MS below 0.005 and MS/F about 0.358, F is below about 0.014 and the upper-tail p must lie between 0.905 and 1.000 (derived). The printed P values of 0.996 (soil microbial diversity index) and 0.994 (plant species richness by soil microbial diversity index) fall inside that range. No point value is testable for these two rows, so they were not sealed. The scale of the printed Estimate for the soil microbial diversity index (0.21) cannot be assessed without its standard error.

Rows run: 13 Table 1 rows with an F or zero-F entry; 11 run and sealed as `nhst` checks; 2 bounded and not sealed. Of the 11 sealed checks, 10 are REPRODUCED_CLEAN and 1 is a MINOR_NHST_DRIFT finding. The check count in this report matches the checks list printed by the verifier.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the printed F statistic, its numerator df of 1, and its denominator df mapped to a p value through the F distribution. The diagram shows the three steps: the printed row values, the recomputed upper-tail p with the rounding of F and ddf propagated, and the comparison with the printed P at its printed precision.

For the aridity row, the printed P of 0.001 would be reproduced by a different denominator df or a different F. Derived values: the F that gives P = 0.001 at ddf 18.7 is about 15.17, and the F that gives P = 0.0005 is about 17.64. Holding F at 20.83, a ddf between roughly 8.7 and 13.3 would give a P that rounds to 0.001 (derived). The printed MS of 7.45 with the common denominator mean square of 0.358 gives F of about 20.8, which supports the printed F, so the F reading is the less likely source of the difference, and the printed ddf of 18.7 is the value the paper prints.

Three benign alternatives were rerun. First, a different denominator df: the paper does not name its ddf method, but the printed ddf is the paper's own value, and the alternative range (8.7 to 13.3) is not printed anywhere in the paper. Second, a one-sided P: half of 0.00022 is 0.00011, which moves further from 0.001. Third, an upward-rounding convention, which would print 0.00022 as 0.001 at three decimals: the same table prints the smaller values 0.00052, 0.00017 and 0.00039 as "<0.001", so the table itself does not use that convention. None of the three alternatives reproduces the printed value, so the row is sealed.

For the Longitude row, the sensitivity is set by the rounding of F: a printed F of 2.77 with P 0.098 is consistent only in the top 0.0004 of the F rounding interval (derived).

## Falsification Checks & Alternative Explanations

For each sealed check, the methods passage quoted above states the model family and the type-I sum of squares. It does not name the denominator df method, and it does not name a multiplicity correction. The printed ddf values are non-integer, so the paper's software produced them by a method that is not named; the reproduction used those printed values and therefore does not depend on which method produced them. No correction for multiple testing is stated for Table 1, and no adjusted P values are printed.

The F test has one tail by construction, and the table footnote states that P is two-sided. The printed P values were compared with the upper-tail F value, which is the two-sided p for an F statistic with one numerator df.

Not tested: the estimates and VIF values, because no standard errors are printed; the marginal and conditional R2 values, because no kernel check reproduces mixed-model R2 from printed F statistics; the zero-F rows, as described above; and the abstract claims about a threshold near 0.8 and an expected advance of about 28 percent, which depend on figure-based moving-window analysis and climate projections. The 130-site count reconciles with the printed site classes and with the 54 and 76 split (both derived). The Supplementary Table 4 mixed-model results, and the 21 correlation combinations in Supplementary Fig. 18a, were not downloaded, so the statements that depend on them are untested.

Discrepancy list: aridity row, printed P 0.001 against derived 0.00022, sealed as MINOR_NHST_DRIFT, tier 3, headline impact does not affect the headline. The text reports the aridity interaction with the soil microbial diversity index as significant, and the printed P of 0.019 agrees with that wording.

## Limitations & Scope of Verdict

This verdict covers Table 1 of the article as printed in the cached JATS XML, the text statements that name its terms, and the site counts in the Methods. It does not cover the supplementary material, the figures, the microcosm experiment's statistics, which are not part of Table 1, or the paper's climate projections. The verdict is not a judgment about the study's conclusions or about the choice of model; it reports only which printed values reproduce from other printed values.

The F-test p values were recomputed with the printed ddf. Because the paper does not name its ddf method, any reader who wants to test an alternative method must start from the printed ddf values. The one sealed finding is a printed P that does not follow from the printed F and ddf. It does not change whether any term is significant at 0.05, and it does not change the direction of any association in Table 1.

The verdict is FINDING_CONFIRMED, because one kernel check fails. The remaining ten sealed checks reproduce, and the two zero-F rows and the untestable rows are listed above with their reasons.
