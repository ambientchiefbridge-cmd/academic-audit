# Audit Report: Impact of maternal overweight and obesity on milk composition and infant growth.

- Work ID: `nutr-pmc7296794`
- Track: `nutrition-epi`
- DOI: `10.1111/mcn.12979`
- PMCID: `PMC7296794`
- Journal: Maternal & child nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc7296794` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7296794&retmode=xml` (cached as `.desk/cache/nutr-pmc7296794/PMC7296794_fullText.xml`)

The target is a 2020 cohort study of 52 mother-infant dyads, grouped as normal weight (NW, 22) or overweight or obese (OW/OB, 30). A subsample of 32 dyads (16 per group) provided milk at about two weeks. The printed tables used are Table 1 (participant characteristics, full sample and milk subsample), Table 2 (adjusted associations with infant anthropometry), Table 3 (human milk fatty acids), Table 4 (milk macronutrients, lipid factors and insulin) and Table 5 (change-score associations). The Methods describe Student t tests and Mann-Whitney U tests for milk comparisons without naming the test for each row. No registry entry is linked to this article. The supplementary files listed in the PMC package (Table S1 and Figures S1 and S2) were not analysed in this bundle.

## Audited Claims & Verbatim Quotes

The audit tested whether the printed group counts in Table 1 reconcile to the printed group sizes and whether the printed percentages reproduce. The sealed claims are the six count-and-percentage blocks for race, mode of birth and infant sex, each in the full sample (NW 22, OW/OB 30) and in the milk subsample (NW 16, OW/OB 16). The counts and group sizes come from the Table 1 header and rows.

Representative quotation for the full-sample race block: "ethnicity (%) Caucasian 12 (54) 22 (73) 9 (56) 14 (88) African American 1 (5) 5 (17) 0 (0) 1 (6) Hispanic 1 (5) 0 (0) 1 (6) 0 (0) Asian 4 (18) 0 (0) 4 (25) 1 (6) Other/not available 4 (18) 3 (10) 2 (13) 0 (0)." The group size quotation is the Table 1 header: "NW ( n = 16) OW/OB ( n = 16)" with the full-sample sizes "NW ( n = 22) OW/OB ( n = 30)" in the same header row.

The Methods sentence used for the methods field of each sealed check is: "We described participant demographics including 52 dyads for growth and 32 dyads for which milk analysis was completed using descriptive statistics (Table 1)."

Claims in the Abstract and Results about milk fatty acids, insulin, macronutrients and growth were not sealed (see the inventory and the sections below).

## Deterministic Forensic Verification

Scope of the run. Six contingency blocks from Table 1 were sealed as REPRODUCED_CLEAN. Each block tests that the printed counts sum to the printed group size (row total) and that every printed percentage reproduces at whole-number precision under the kernel's rounding rule. All six pass. The verdict is REPRODUCED_CLEAN with six substantive checks, and no FINDING_CONFIRMED check was sealed.

Sealed blocks, all REPRODUCED_CLEAN:
1. Full-sample race (NW 22, OW/OB 30; five categories each). All nine printed percentages in the sealed block reproduce. The tenth, the NW Caucasian percentage, is left out of the block, as explained below.
2. Full-sample mode of birth (NW 22, OW/OB 30). All four percentages reproduce.
3. Full-sample infant sex (NW 22, OW/OB 30). All four percentages reproduce.
4. Milk-subsample race (NW 16, OW/OB 16; five categories each). All ten percentages reproduce.
5. Milk-subsample mode of birth (NW 16, OW/OB 16). All four percentages reproduce. The NW value 62 is 10 of 16 (62.5), which sits on the rounding boundary and reproduces under the kernel's accepted variants.
6. Milk-subsample infant sex (NW 16, OW/OB 16). All four percentages reproduce.

Rows run and not sealed. The continuous Table 1 rows (maternal age, pre-pregnancy BMI, birthweight, infant age) report group means and SDs only, with no overall column, so no conservation check applies. Table 2 coefficients were compared with the printed group means and agree within rounding in every row; this is consistent with model-based marginal means and is not a test of the adjusted estimate, so it is not sealed. Table 3 and Table 4 p-values were not recomputed because the Methods name two tests without assigning one to each row. Table 5 gives adjusted change-score estimates with CIs and no test statistic. Its CIs were not counted because containment alone is not substantive.

Discrepancies recorded but not counted. (a) Table 1, full-sample NW Caucasian: 12 of 22 is 54.55 percent, printed as 54. The printed value lies 0.045 points outside the integer rounding interval (53.5 to 54.5). This is below the audit's 0.2-point threshold, so it is recorded here and left out of the sealed race block. The same printed row prints 1 (5) for a value of 4.55, which rounds up, so the printed rounding is not uniform across the table. (b) Table 1 text: the Results say the infants had an equal percentage of male and female sexes. The printed NW and OW/OB sex counts total 23 male and 29 female of 52 (44 and 56 percent). This is a prose characterisation and is not counted. (c) Discussion: milk insulin is described as higher in OW/OB mothers. Table 4 prints 14.5 plus or minus 15.7 (NW, n = 16) against 29.5 plus or minus 21.3 (OW/OB, n = 13) with p = .02. The test for this row is not named, so the p-value was not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the count reconciliation. For each block, the two printed group counts sum to the printed group size, and each count divided by the group size reproduces the printed percentage at whole-number precision.

Under the kernel's rule, a printed integer percentage is consistent when the exact percentage lies in the half-unit interval around it. For the NW Caucasian cell, the exact value is 12 divided by 22, or 54.55 percent. The interval for a printed 54 is 53.5 to 54.5, so the gap is 0.045 points. The printed 54 matches truncation of 54.55 rather than rounding, while other printed values in the same table (for example 1 of 22 printed as 5 from 4.55) follow rounding. The gap is below the audit's 0.2-point threshold, which is why this one cell is recorded and left out of the sealed block.

Values in this section are printed where they come from the table (counts, group sizes, percentages), and derived where computed here (exact percentages and rounding gaps). No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Alternative denominators. The group size used in each sealed block is the printed group n from the Table 1 header (22, 30, 16 and 16). No other denominator was used. Under the kernel's accepted rounding variants the sealed blocks reproduce. The NW Caucasian cell is the only one that fails the printed rounding rule, and it misses by 0.045 points, which is below the 0.2-point threshold. Under the brief's rules it is not a finding, so the verdict stays REPRODUCED_CLEAN.

Mixed rounding in the table. Some printed percentages round up at the half-unit (for example 4.55 printed as 5, and 6.25 printed as 6) while others sit at the boundary (62.5 printed as 62). The kernel accepts both halves of the boundary, so these cells reproduce. The mixed convention is noted and does not change any sealed result.

Test ambiguity. The Table 3 and Table 4 p-values could not be recomputed because the Methods do not assign a test to each row. Recomputing them under a single test would not establish which test the authors used, so these rows are recorded as inconclusive in the inventory.

Adjusted estimates. The Table 2 and Table 5 estimates are covariate-adjusted regression estimates. The printed Table 2 coefficients equal the differences of the printed group means in all 20 rows, within rounding (each difference lies within 0.01 of the printed coefficient). This agreement is consistent with the means being estimated marginal means. The adjusted estimates cannot be recomputed from the printed summaries.

## Limitations & Scope of Verdict

This audit recomputes only from printed summaries. No individual-level data were available. The six sealed blocks test count reconciliation and percentage rounding in Table 1; they do not test the fatty-acid, insulin or growth associations, which depend on the regression models and per-row tests the paper does not print in full. The supplementary files were not analysed. The verdict is REPRODUCED_CLEAN for the sealed blocks only. It is not a verdict on the paper's main associations, which remain untested in this bundle.
