# Audit Report: Comparison of vasopressin to epinephrine during pediatric in-hospital cardiac arrest: survival and physiologic responsiveness.

- Work ID: `appl-pmc12841233`
- Track: `applied-econ`
- DOI: `10.1038/s41390-025-04374-6`
- PMCID: `PMC12841233`
- Journal: Pediatric Research

## Target Work & Canonical Source Anchors

- `pmc_pmc12841233` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12841233&retmode=xml` (SHA-256: `593014c2a0ce48cb5a22d63fb0dfc834dd8596d7b2f84ffa63fe8f5648d9cdf3`)

The audited paper is a single-center retrospective cohort of in-hospital pediatric cardiac arrests. It compares 41 children who received vasopressin after at least one epinephrine dose with 41 matched children who received epinephrine only, giving 82 children in Tables 1 and 2. A physiologic subgroup has 12 vasopressin patients and 7 epinephrine patients, and Table 3 splits the 12 vasopressin patients into 4 responders and 8 non-responders. The arm sizes (41, 41, 82, 4, 8, 12) are printed in the table headers. The JATS full text is the primary source for every quotation used.

## Audited Claims & Verbatim Quotes

The sealed checks cover five printed blocks: the Table 1 sex and illness-category rows with their Fisher exact p values, the Table 3 illness-category row with its Fisher exact p value, the Table 2 cause-of-arrest partition and the Table 1 race partition. Each sealed check is anchored to its JATS table through `desk.py quote`, and the verified locators are stored in `proof.json`. The anchor strings are "Female 35 (42.7%)" (Table 1), "Non-cardiac 57 (69.5%)" (Table 1), "Cardiac 6 (50.0%)" (Table 3), "Respiratory decompensation 25 (30.5%)" (Table 2) and "Black or African American 25 (30.5%)" (Table 1). Table 1 and Table 3 headers supply the arm sizes.

The methods quote attached to each Fisher check is the Statistical analysis sentence naming Fisher's exact test for categorical variables. The unsealed primary result is the adjusted hazard ratio of 0.73 with a 95% interval of 0.31 to 1.7 and p = 0.47, anchored to the Results sentence. Its upper bound follows a hyphen in the normalized quote, which the binding rule cannot bind, so the check is listed but not sealed.

## Deterministic Forensic Verification

Runs and sealed set. The sibling conservation sweep ran 60 kernel comparisons: 37 binary rows in Tables 1 and 2 (each arm pair with its total and printed percentages), 2 multi-category partitions (race and cause of arrest), and 21 Table 3 rows. All 60 returned REPRODUCED_CLEAN. Five checks were sealed: chk-1 (Table 1 sex, Fisher p 0.66), chk-2 (Table 1 illness category, Fisher p 1.00), chk-3 (Table 3 illness category, Fisher p 0.55), chk-4 (Table 2 cause of arrest) and chk-5 (Table 1 race). All five returned REPRODUCED_CLEAN with no anomalies.

P-value recomputation. Fifty-seven printed p values were recomputed. Fifty-six come from Tables 1 to 3 and one from the Results text (p = 0.60 for the 4 of 12 versus 1 of 7 vasopressor response). Fifty-five reproduce under two-sided Fisher's exact test. Two do not: the ECPR p (printed 0.10; recomputed 0.1494) and the pre-arrest epinephrine bolus p (printed 0.49; recomputed 0.6388). Both recomputed values remain above 0.05, so the significance decision is unchanged. The sibling check for Table 1 ran all 16 of its p values. Fourteen were not sealed because their non-event cells are not printed, and their recomputed two-sided values match the printed values.

Printed, derived and read-off values. Every count and percentage in the five sealed checks is printed in the JATS table, and the arm totals are printed in the headers. No derived count enters a sealed check. The non-event cells of the 2 by 2 tables were derived only for the unsealed p-value recomputations, and were not used as bindings. No value was read from a figure image.

Near-threshold rows. The largest gap between an exact percentage and its printed value across the 48 sealed percentages is 0.046 points for one-decimal values and 0.0 points for whole-number values. The kernel flags one-decimal rows only above 0.1 point and whole-number rows only above 1.0 point. No sealed row sits near either level.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is whether each printed count, denominator and percentage agree after rounding, and whether each printed p value follows from the printed two-by-two counts. For the denominators used here (41, 82, 4, 8 and 12), a single unit change in a count moves the percentage by at least 1.2 points at the largest denominator (82), so a one-count error in a sealed row would have produced a mismatch above the flag levels.

Rounding bounds. Each sealed percentage was compared with the interval of exact values that round to its printed figure. Every sealed value falls inside that interval. For example, 22 of 41 is 53.66 percent, printed as 53.7, and sits 0.04 points from the printed value. These bounds are computed from the printed counts and denominators.

Counterfactual for the two unreproduced p values. For the ECPR row, a change of one count in either arm does not match both the printed p and the printed percentages. The shift that reproduces p = 0.10 is an epinephrine count of 17 (Fisher p 0.0957, close to 0.10) or a vasopressin count of 10 with an epinephrine count of 18, and both contradict printed percentages of 39.0 percent (16 of 41) and 22.0 percent (9 of 41). For the pre-arrest epinephrine bolus row, the shift that reproduces p = 0.49 is a vasopressin count of 16 or an epinephrine count of 13 combined with a vasopressin count of 17; both contradict printed percentages of 36.6 percent (15 of 41) and 29.3 percent (12 of 41). No single printed count or printed percentage in either row closes the gap.

Sensitivity to the printed decimals. Rows printed with one decimal flag only above 0.1 point, and whole-number rows only above 1.0 point. Under these thresholds the sealed set has no flags.

## Falsification Checks & Alternative Explanations

Benign alternatives for the sealed p values. The paper names Fisher's exact test but does not state the tails. Two-sided Fisher reproduces all three sealed p values. A one-sided version does not: sex gives 0.814 (greater) or 0.328 (less), illness category gives 0.500 (greater) or 0.684 (less), and the Table 3 illness row gives 0.970 (greater) or 0.273 (less). A Yates-corrected chi-square also reproduces the Table 1 sex value (0.6552, which rounds to 0.66) and the Table 1 illness value (1.00), but it gives 0.5403 for the Table 3 illness row, which rounds to 0.54 and not 0.55. The two-sided Fisher test is therefore the only version that reproduces all three sealed values; the sealed checks record that assumption.

Benign alternatives for the two unreproduced p values. Uncorrected chi-square gives 0.093 for ECPR and 0.481 for pre-arrest epinephrine bolus, and neither rounds to its printed value. Neither value crosses 0.05, so the significance decision is not affected under any version tested.

Discrepancies recorded and not sealed. Each of the following lacks a printed non-event count, a printed test statistic or a population statement that the kernel can bind to the source.

1. ECPR, Table 2: printed p = 0.10; recomputed two-sided Fisher 0.1494. The significance decision is unchanged, and no single printed count reproduces the printed value.
2. Pre-arrest epinephrine bolus, Table 2: printed p = 0.49; recomputed two-sided Fisher 0.6388. The significance decision is unchanged, and no single printed count reproduces the printed value.
3. Results text, printed truncation: "15/41 (36%)" for the epinephrine ROSC count, where Table 2 prints 36.6 percent, and "6/41 (14%)" for epinephrine survival to discharge, where Table 2 prints 14.6 percent. Standard integer rounding gives 37 and 15 respectively. This is a printed-truncation pattern and is recorded for the reviewer only.
4. The adjusted hazard ratio of 0.73 with interval 0.31 to 1.7 and p = 0.47 reproduces by direct run (implied Wald p 0.4685), but the bound 1.7 cannot be bound to the source quote. It is listed for the reviewer.
5. Rounding convention, Results: "1/8 (13%)" for a value of 12.5 percent. Half-up rounding gives 13, so this is consistent with the convention used and is listed only for completeness.
6. The multi-category p values (race p = 0.31 and cause of arrest p = 0.14) have no kernel test in this kernel version and are untested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the internal arithmetic of five printed blocks and the two-sided Fisher p values that the printed two-by-two counts can reproduce. It does not cover medians, interquartile ranges, Wilcoxon p values, the Cox model's covariate effects or the regression-discontinuity estimates, which need event-level records that the paper does not print. The Supplementary Fig. S1 is not present in the JATS text and was not examined. The study is a single-center retrospective cohort whose matching is described by the authors, and this audit makes no statement about the clinical conclusion. The unsealed checks are listed above so that a reviewer can see what was and was not established.
