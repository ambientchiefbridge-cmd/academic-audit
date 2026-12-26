# Audit Report: Social Media Messaging to Reduce HIV-Related Stigma Among Young Adults in Peru: A Randomized Controlled Study.

- Work ID: `appl-pmc13401724`
- Track: `applied-econ`
- DOI: `10.1002/jia2.70168`
- PMCID: `PMC13401724`
- Journal: Journal of the International AIDS Society (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13401724` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13401724&retmode=xml` (SHA-256: `6a5725aeb4f9ce2aab94c867e6e6f4dd63f36e5b9a713e6fea0b11b5dee9ce2f`)

The study randomized 580 young adults aged 18 to 29 in Lima to one of five simulated social media feeds: four HIV stigma-reduction videos or a control video. Stigma was measured with a modified Bogardus social distance scale (six items after one item was dropped), scored as a standard score and as an intensity score (iScore). The analytic sample is 567 participants, with arms of 113 or 114. The primary outcome is the change between pre- and post-exposure scores, compared with the control arm by Wilcoxon rank-sum tests. The supporting information (Tables S1 to S5) and the figures were not retrieved, so the audit used the printed tables and text of the cached full-text JATS XML only.

## Audited Claims & Verbatim Quotes

The audit covered every printed count and percentage in Tables 1 and 3, the participant flow in the Results, the abstract figures for the sample, and the sample-size statement in the Methods. Table 1 is quoted in four blocks (age and birth country, education, sex and gender identity, sexual orientation), and the arm sample sizes are quoted from the table header. Table 3 is quoted as one block. The check quotes are taken from the cached XML.

Two claims in the Results were compared with the printed tables. The Results state that 567 participants were analysed, which matches the arm sample sizes in Table 1. The Results also state that "most participants were born in Peru (97%)", which matches 549 of 567 (96.8%). The abstract states "53% male". The sex-assigned-at-birth row of Table 1 gives 300 males across the five arms, which is 52.9% of 567 and rounds to 53%.

## Deterministic Forensic Verification

Twelve contingency checks were run. Six check printed percentages and counts for passing rows and blocks, and six check a printed row or column that fails. The contingency kernel recomputes each printed percentage as the exact value of count divided by denominator and accepts the printed value only if it equals one of the two rounding variants (half-up or half-even) at the printed decimal. The same kernel compares each column of a block with the printed column total.

The six passing checks cover the birth-country rows, the sex-assigned-at-birth rows, the gender-identity rows, the sexual-orientation rows Bisexual, Pansexual and Other, the education rows, and the Table 3 change distribution. All printed percentages in these rows reproduce. Where a printed percentage reproduces only on a block sum that differs from the printed arm n, the cell is not entered as a percentage item. The control sexual-orientation cells for heterosexual (81.3), homosexual (5.4) and other (3.6), and the arm 4 education cells for secondary (37.5), trade school (15.2) and university (47.3), reproduce only on the block sum of 112. That sum is derived and cannot be bound to a printed value, so these cells are listed here as untested as percentage items. Their counts remain in the table of each check and in the two column-total checks, which show the 112 sums.

Six checks fail. Four are percentage rows that fail at one arm each: the age 18-23 row at arm 1 (printed 71.0, exact 71.053), the age 24-29 row at arm 1 (printed 29.0, exact 28.947), the heterosexual row at arm 1 (printed 79.0, exact 78.947), and the homosexual row at arm 4 (printed 8.9, exact 8.850). Each exact value lies just beyond the half-unit at one decimal, and no integer denominator reproduces the printed value with the printed count, except that the homosexual arm 4 value reproduces on a denominator of 112. Two are column totals that do not match the printed arm n: the control column of the sexual-orientation block sums to 112 against n = 113, and the arm 4 column of the education block sums to 112 against n = 113. The printed percentages in both blocks reproduce on 112, and the paper prints no missing-data row or footnote for either block.

Printed values, derived values and figure-read values are kept separate here. Every count and printed percentage in Tables 1 and 3 is printed. Every denominator is either a printed arm n or a block sum that was computed from printed counts. The derived values are the exact percentages and block sums reported above, and each one was computed from the counts. No value was read from a figure image; Figures 3 to 5 were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds were computed for each failing percentage. For the age 18-23 arm 1 value, the exact value 81/114 is 71.0526, which rounds to 71.1 at one decimal, so the printed 71.0 is 0.0526 below the rounded value. For the age 24-29 arm 1 value, 33/114 is 28.9474, which rounds to 28.9, and the printed 29.0 is 0.0526 above it. For the heterosexual arm 1 value, 90/114 is 78.9474, which rounds to 78.9, and the printed 79.0 is 0.0526 above it. For the homosexual arm 4 value, 10/113 is 8.8496, which rounds to 8.8, and the printed 8.9 is 0.0504 above it. Each of these differences is just outside the half-unit of 0.05 at one decimal. Three of the four printed values (71.0, 29.0 and 79.0) are whole numbers with a trailing zero, which is what whole-percent rounding of the same exact values would produce (71.05 to 71, 28.95 to 29, 78.95 to 79). The fourth (8.9) is not a whole number, so the four cells may reflect a different rounding step or a different denominator rather than a single cause.

For the two column totals, the counterfactual is one participant. If one participant with no recorded orientation and one with no recorded education were added to the respective blocks, the column totals would match the printed n of 113. The paper does not state missing data for these blocks, so this is a counterfactual and not a finding that the blocks are short.

The headline comparison is not affected by any of these cells. The primary result is the distribution of change in Table 3, and every row of Table 3 reproduces: for example, arm 1 has 20 decreases of 114 (17.5%), 91 unchanged (79.8%) and 3 increases (2.6%), and the control arm has 7 decreases of 113 (6.2%), 96 unchanged (85.0%) and 10 increases (8.8%). The Wilcoxon p values for the change comparison were not recomputed because the per-participant data were not retrieved.

## Falsification Checks & Alternative Explanations

For each percentage failure, a benign denominator was tested. Changing the arm n to any integer other than the printed value does not reproduce the printed percentage for the age 18-23 arm 1 cell, the age 24-29 arm 1 cell or the heterosexual arm 1 cell. For the homosexual arm 4 cell, the denominator 112 reproduces 8.9, but the arm 4 block as printed sums to 113, so that reading requires a count inside the block to differ from its printed value. No such count was identified. The paper's rounding convention is not stated, so both half-up and half-even variants were accepted; neither variant reproduces any of the four cells.

For the two column totals, the alternative explanation is an unreported missing value for one participant in each block. The paper reports missing data explicitly for one other row (the item on knowing someone with HIV, where the block is labelled N = 549), but not for these blocks. The check therefore stands as written, and the Table 1 footnote quoted in the check does not address either block.

The sample-size statement in the Methods (50 per arm, 80% power, minimum detectable change 0.57 for the standard score and 2.8 for the iScore) was checked by hand. A normal approximation with SD 1 gives 0.56, and a t-based approximation gives 0.565, which rounds to 0.57. The method is not stated and the analysis uses a rank-sum test, so the figure is recorded as inconclusive and was not sealed. The iScore figure of 2.8 reproduces under both approximations with SD 5.

The Results statement that the iScore reduction was "statistically significant in Arms 1, 3 and 4" depends on the Arm 4 p value, which is printed as 0.05 in the Figure 5 caption. The Methods define significance as p < 0.05, and a printed p of 0.05 cannot be classed as below 0.05 without the unrounded value. The Table S5 values were not retrieved, so this statement was not tested.

## Limitations & Scope of Verdict

The audit used only the cached full-text XML. The supporting information (Tables S1 to S5) and the figures were not retrieved. The per-participant change data and the rank-sum statistics were not available, so no Wilcoxon p value or median change was recomputed. The abstract's p values were compared only with the text and the Figure 3 caption, where they agree.

The verdict is FINDING_CONFIRMED, with headline_finding_impact set to does_not_affect_headline. Six checks failed. Four are percentage cells that differ from their exact values by about 0.05 at one decimal, and two are column totals that are one participant short of the printed n in a block. None of these cells enters the primary comparison of change in Table 3, and none changes the direction or significance of the reported result as far as the printed values allow. The verdict does not address whether the randomization was adequately concealed, whether the message content was effective outside a simulated feed, or the durability of the effect, which the paper itself states is unknown.

Checks run: 12 contingency checks (6 REPRODUCED_CLEAN and 6 CONTINGENCY_MARGIN_IMPOSSIBILITY). Checks sealed: 12. Inventory: 21 items, and each of the 12 checks is linked to one inventory item.
