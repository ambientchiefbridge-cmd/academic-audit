# Audit Report: Social Desirability Bias in a Randomized Controlled Trial That Included Breastfeeding Promotion in Western Kenya.

- Work ID: `clin-pmc12125686`
- Track: `clinical-trials`
- DOI: `10.1016/j.cdnut.2024.103779`
- PMCID: `PMC12125686`
- Journal: Current developments in nutrition

## Target Work & Canonical Source Anchors

The audited article reports breastfeeding outcomes from the WASH Benefits Kenya cluster randomized trial (NCT01704105). It compares the prevalence of early initiation of breastfeeding (EIBF), the duration of exclusive breastfeeding (EBF), and the consistency of repeated maternal reports between a nutrition-message group and a non-nutrition group. The canonical source is the PMC JATS full text, anchored below with its retrieval hash. The trial registry record is listed as a source anchor; its outcome lists were not compared with the article in this audit. The supplementary material and the data and analytic code stated to be on OSF were not retrieved. The article prints three tables (Tables 1 to 3) and four figures. Figure values were not read from the images, so statements that rest only on a figure are not tested.

- `pmc_pmc12125686` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12125686&retmode=xml` (SHA-256: `cc124d7d2c9a31206f1172d0067eaf855af39d84cb694021b3f987d27d3d1e9c`)
- `ctgov_nct01704105` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01704105` (SHA-256: `ef85c64718024d29c2f94c245ec9e5a7dc98aa44dcfd1100b016f5f0545ae738`)

## Audited Claims & Verbatim Quotes

The main claims are a prevalence ratio of 1.50 for EIBF (77.3% vs 51.4%), a median EBF duration of 6.0 vs 3.0 months, and a consistency comparison in Table 3. The Table 3 rows that were tested are quoted below as printed in the source:

> initially reported EBF ≥6 mo ( n ) 296 305 EBF consistently reported ≥6 mo (%) 83.8 54.8 <0.001 EBF ≥6 mo later changed to EBF<6 mo (%) 16.2 45.3

The Discussion states a constant of 100 in an unrelated passage that is used here only to turn a percentage into a proportion: "maternal report of EBF over the past 24 h to that as determined by stable isotopes at 1 mo (100% reported EBF compared with 56% by the isotope method)".

The Results text makes a baseline claim that does not match Table 2: "Approximately 65% believed that breastfeeding within the first hour is important and ∼45% believed that infants aged <6 mo need water." Table 2 prints 86.0% and 87.3% for the first-hour item and 65.0% and 64.0% for the water item, by arm, with no overall column.

## Deterministic Forensic Verification

The tested rows are the printed percentages of Table 3 (eight cells, each with its printed n from the column header or the row header) and of Table 2 (eight cells: the belief items, hunger and completed-primary rows, by arm, with arm n of 1461 and 4438). For each cell, the GRIM test asks whether some whole number of women out of the printed n gives the printed percentage at the printed precision. Seven of the eight Table 3 cells and all Table 2 cells are feasible. The Table 3 cell for non-nutrition women who initially reported EBF of 6 months or more and later reported less than 6 months (45.3%, n = 305) is not feasible.

Derived values, all computed from the printed numbers: 138 of 305 women is 45.246% (printed as 45.2); 139 of 305 is 45.574% (45.6); 167 of 305 is 54.754% (54.8). The Table 3 pairs sum to 100.0 in three rows and to 100.1 in the non-nutrition row with 54.8 and 45.3. Table 2's months-of-EBF column sums to 100.0 for the nutrition arm and 100.1 for the non-nutrition arm. Five rounded parts can differ from 100 by up to 0.25 points, so 0.1 is inside that tolerance. The Table 2 arm counts sum to 5899 (1461 + 4438), which matches the footnote and the Results count. The Table 1 counts (3850, 2507, 1471 and 1477) match the Results text.

Ratio checks on printed values: 77.3/51.4 = 1.504 and the log midpoint of the printed CI (1.43, 1.57) is 1.499, both rounding to 1.50. 52.8/34.7 = 1.522 and the log midpoint of (1.37, 1.68) is 1.517, both rounding to 1.52. The hazard ratio 0.78 with CI (0.72, 0.84) has a log midpoint of 0.778, rounding to 0.78, and 1 − 0.78 = 22%, as printed.

Rows run: 16 percentage cells (8 in Table 3, 8 in Table 2) by GRIM, plus the sum and ratio checks described above. Rows sealed: 1 (the failing Table 3 cell). The other GRIM-feasible rows are not substantive, since GRIM at one decimal on n of at least 10 cannot exclude a value, and they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the printed 45.3% at n = 305, the printed value requires a true share in [45.25, 45.35). That interval contains a count between 138.01 and 138.31 women, so no whole number of women gives it. The nearest counts are 138 (45.2459%, a difference of 0.0541 points from the printed value) and 139 (45.5738%). The half-unit rounding tolerance at one decimal is 0.05 points, so the printed value lies just beyond tolerance. Half-up and half-even rounding give the same result, because 45.2459 is not at a tie.

Benign alternatives were tested before sealing. A denominator of 307 with 139 women gives 45.28%, which rounds to 45.3. Under that denominator, the printed sibling cell of 54.8% would require 168 of 307 women (54.72%, printed 54.7), which does not match, and the printed n of 305 would not match either. A denominator of 304 with 138 women gives 45.39%, which prints as 45.4. No other tested alternative reproduces the printed row together with its sibling and its header.

The headline comparison in the article rests on the initially-under-6-months block: 75.9% of nutrition-group mothers (422 of 556) and 32.5% of non-nutrition mothers (304 of 935) changed to 6 months or more. Each of those values is feasible from whole-number counts. The failing cell is the complement of the 54.8% cell in the 305-mother block and does not enter that comparison. The finding is therefore classed as tier 3 (minor rounding), and it does not affect the headline.

## Falsification Checks & Alternative Explanations

The failing cell was tested against alternative explanations. First, a different denominator: other denominators can give 45.3% on their own (for example 139 of 307, or 135 of 298), but no denominator from 290 to 319 gives both 45.3% and the printed sibling 54.8%, and the printed header is 305. Second, missing data: Table 3 prints no missing-data denominator, and the sibling counts sum to the printed 305 (167 + 138), so the row's denominator is 305 by the table's own arithmetic. Third, a rounding convention: half-up and half-even give the same value. Fourth, weighting: the Methods describe no weights for this comparison.

Items that were not sealed, with reasons. (a) The Results sentence "Approximately 65% believed that breastfeeding within the first hour is important and ∼45% believed that infants aged <6 mo need water" does not match Table 2. The table prints 86.0% and 87.3% for the first-hour item by arm and 65.0% and 64.0% for the water item. Any weighted overall of the two arm values lies between 86.0 and 87.3, so 65% cannot be that overall. The article prints no overall column for these items, and no kernel mode compares a text overall with arm-level values, so the discrepancy is reported here and not sealed. (b) The Table 3 P values (<0.001) come from the log-binomial model with block-clustered standard errors named in the Methods; the model cannot be reproduced from printed summaries. (c) The intracluster correlations of 0.24 and 0.28 with P = 0.162 have no printed standard error for their difference, so that P is untested. (d) The 25.6 and 26.5 percentage-point differences in Discussion and the 40% born before first contact come from Figures 1 and 3 and are not in any printed table. (e) The contrast between 7308 eligible women and 8246 enrolled is not a sum that can be tested, because the Results do not state the exclusions.

## Limitations & Scope of Verdict

The verdict covers the PMC full text of the article only. The supplementary material, the OSF data and code, and the registry outcome lists were not retrieved, so nothing in this report tests them. Figure images were not read, and every statement that depends only on a figure is classed as untested. The percentage checks rely on the printed n in each row or header and assume that no unprinted subset or missing-data denominator applies to those rows; the article prints none for Table 3. The one sealed finding is a GRIM failure of a single percentage cell and is classed as tier 3 with no effect on the headline. The text-to-table discrepancy in the baseline paragraph is reported as found but not sealed, because the kernel cannot compare it. This report does not characterize the study design, its validity, or the interpretation of the authors.
