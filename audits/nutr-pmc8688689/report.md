# Audit Report: Association Between Household Income and Self-Perceived Health Status and Poor Mental and Physical Health Among Cancer Survivors.

- Work ID: `nutr-pmc8688689`
- Track: `nutrition-epi`
- DOI: `10.3389/fpubh.2021.752868`
- PMCID: `PMC8688689`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc8688689` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8688689&retmode=xml` (SHA-256: `6fa4c3c900546f2b33ddd2aa23b17afb68bf4705e6ae9a8f397bc261e989322d`)

The paper is a cross-sectional analysis of the 2009 Behavioral Risk Factor Surveillance System cancer survivorship module. It covers seven cancer sites (thyroid, colon, lung, cervical, breast, prostate, ovarian) and four household income bands against the lowest band. Table 1 gives sociodemographic counts and percentages by site. Table 2 gives adjusted odds ratios (OR1 poor self-perceived health; OR2 more than 2 weeks of bad physical health days; OR3 more than 2 weeks of bad mental health days). The Results text gives 59,173 weighted survivors, and the Methods give 26,391 survivors included. Figure 1 and Supplementary Table 1 are not in the cached source text and were not retrieved. All tests in this report use the cached JATS XML only.

## Audited Claims & Verbatim Quotes

The audit tested four groups of printed claims:

1. The Table 1 N row, sex, coverage and marital rows, against each other and against the Results text counts for cervical, prostate and ovarian cancer (quoted with `desk quote`).
2. The printed percentages in Table 1 against their printed counts and denominators.
3. The Results paragraphs that quote odds ratios with 95% CIs for physical and mental health by site, against Table 2.
4. The abstract and Discussion statements about the income gradient, which are interpretive and were not reduced to kernel checks.

The Results sentence that introduces the counts is quoted in the bundle as the locator for the three text-count checks. The Table 2 rows are quoted as flattened table windows. Each sealed check names its locators in `proof.json`.

## Deterministic Forensic Verification

Sealed checks: 37 (counted from the `checks` list after the final seal).

- Table 1 rows against the N row (`claim_consistency`, mode `flow`): 6 checks. The three coverage rows and the two marital rows (married, other) each sum to 3,526 for cervical, 5,723 for prostate and 1,307 for ovarian, against a printed N of 3,512, 5,713 and 1,304.
- Methods total against the N row (`claim_consistency`, mode `flow`): 1 check. The seven N-row counts sum to 26,364; the Methods print 26,391 survivors included and grouped by site.
- Text counts against the Table 1 N row (`claim_consistency`, mode `matched`): 3 checks. The Results text gives 3,526, 5,723 and 1,307; the N row gives 3,512, 5,713 and 1,304.
- Printed percentages (`contingency`): 7 checks, covering three N-row cells (cervical 6.0, breast 17.6, prostate 9.8), one coverage cell (ovarian 40.4) and three colon cells (Hispanic 3.6, other race 2.2, some college 26.6).

The first three groups (10 checks) are one discrepancy seen from several places: the N row prints 3,512, 5,713 and 1,304 where the text, the category rows and the Methods total all fit 3,526, 5,723 and 1,307. They should be read as three N-row cells in question, not ten separate errors.

- Results odds ratios against Table 2 (`claim_consistency`, mode `matched`, value and both CI bounds): 20 checks, covering the physical-health paragraphs (cervical, breast) and the mental-health paragraphs (lung, cervical, breast), four income rows each. Nineteen differ in the point estimate and in at least one CI bound. In the twentieth (mental health, cervical, $50,000 or more) the point estimate agrees at 0.27 and both CI bounds differ (0.13 to 0.60 against 0.18 to 0.39).

Not sealed, with the reason for each:

- Self-perceived-health odds ratios for cervical, breast and ovarian survivors (12 values) reproduce Table 2 exactly, so they pass and are not sealed.
- Table 1 percentages: of 144 printed percentages in the site blocks, 104 reproduce from the printed row count over the printed column N. Another 36, all in the cervical, prostate and ovarian columns, reproduce over the site count printed in the Results text (3,526, 5,723 or 1,307); these include the sex-row cells 99.6, 99.8 and 99.8. They are consistent with a printed denominator, so the N-row mismatch is sealed and these cells are not sealed again. The remaining 4 (ovarian 40.4 and the three colon cells) reproduce over neither and are sealed. Of the seven N-row percentages, four reproduce and three are sealed.
- The race and income blocks sum below the column N in every column (thyroid race 1,188 of 1,195; breast income 8,539 of 10,314). The education block sums below N in four columns, equals it for ovarian, and exceeds it for cervical (3,521 against 3,512) and prostate (5,716 against 5,713). The paper prints no missing row and does not state that these blocks are complete, so the sums are listed as unsealed.
- The seven abstract odds ratios for income by site do not appear in Table 2 or any printed table, so they could not be bound to a cell. Listed as unsealed.

The identical four-value sentence ("0.33, 0.38, 0.33, 0.27" with the same CIs) appears in six paragraphs, five in the physical and mental sections and once in the self-perceived ovarian paragraph. The values equal the ovarian OR1 row of Table 2. That repetition is the reason the twenty text-against-table checks share one locator for the four values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the coverage rows, the printed categories reproduce the text counts exactly (cervical 2,147 + 506 + 873 = 3,526; prostate 1,060 + 84 + 4,579 = 5,723; ovarian 640 + 138 + 529 = 1,307, all derived). The marital rows give the same three totals. With those three counts in place of the N-row values, the seven sites sum to 26,391, the Methods total (derived). The coverage categories sum above the printed N row, which cannot happen for a partition of the same people, and the categories include an explicit "don't know/not sure/refused" row, so an unanswered-item explanation is not available for this gap.

Rounding bounds for the N-row percentages, over the printed denominator 59,173 (derived): 6.0% requires a count between 3,521 and 3,579, which excludes 3,512 and includes 3,526. 17.6% requires a count between 10,385 and 10,443, which excludes 10,314. 9.8% requires a count between 5,770 and 5,828, which excludes both 5,713 and 5,723. A single unstated denominator between 58,553 and 58,594 would reproduce all seven N-row percentages from the printed N row (derived). The paper prints only 59,173, so the three cells are sealed against that figure, and this alternative is recorded as a possible cause.

For the ovarian "don't know" cell, 40.4% from a count of 529 requires a denominator between 1,308 and 1,311 (derived). Neither 1,304 nor 1,307 gives 40.4.

For the colon cells, 109, 66 and 816 over 3,074 give 3.546, 2.147 and 26.545 percent (derived), which round to 3.5, 2.1 and 26.5 against the printed 3.6, 2.2 and 26.6. Rounding to two decimals first and then to one would give the printed values. That is a possible cause. The gaps are about 0.005 points beyond the half-unit tolerance.

For the sex-row cells, the printed percentages equal the count over 3,526, 5,723 and 1,307 respectively, so the sex rows are consistent with the text counts and not with the printed N row.

## Falsification Checks & Alternative Explanations

- Unanswered items. The coverage and marital rows sum to more than the N row, and unanswered items could only make them sum to less. The race, education and income blocks are not stated to be complete and are not sealed.
- Weighting. The paper does not say clearly whether the Table 1 counts are weighted. The three text counts, the block totals and the Methods total agree with one another exactly, so weighting does not account for the N-row mismatch.
- Definition of poor days. The Measures section says 14 or more days; the analysis and the Table 2 footnote say more than 14 days. The two wordings differ by one day, and the paper prints no Table 2 under the other wording. The four text values also equal a different printed row, so the threshold wording does not account for the gap between 0.33 and 0.53.
- Adjustment. The text and Table 2 both describe adjusted ORs, and no other set of adjusted ORs is printed for these rows.
- Dose-response wording. The abstract and Discussion describe a consistent positive dose-response for all three measures at all seven sites. Table 2 does not show this (for example, lung OR2 runs 0.40, 1.70, 0.22, 0.41 and prostate OR3 runs 0.41, 0.14, 0.32, 0.19). This is an interpretive statement and is listed as unsealed. The headline impact of the lung mental-health checks is marked unclear for a related reason: the text intervals for all four income rows exclude 1, while the Table 2 intervals for the two lower rows (0.15 to 1.90 and 0.14 to 2.33) include it.
- Mental-health site list. The Discussion names prostate and ovarian among the mental-health dose-response sites; the Results name only lung, cervical and breast. Text-level; listed as unsealed.

## Limitations & Scope of Verdict

This verdict covers only the printed text and tables of the cached JATS XML. Figure 1 (adjusted means) and Supplementary Table 1 were not retrieved. The BRFSS microdata were not downloaded, so no model was refitted and no weighted total was recomputed. Each kernel result is a test of internal consistency between printed values; it does not establish which printed value is correct. The text-against-table findings show that the Results sentences and Table 2 report different numbers for the same rows. The Table 1 count findings show that the N row disagrees with the coverage and marital totals, the text and the Methods total. The race, education and income block sums are listed without sealing because the paper does not rule out an unanswered-item explanation.
