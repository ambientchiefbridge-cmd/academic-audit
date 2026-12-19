# Audit Report: White Matter Network Architecture Guides Direct Electrical Stimulation through Optimal State Transitions.

- Work ID: `psyc-pmc6849479`
- Track: `psych-behavior`
- DOI: `10.1016/j.celrep.2019.08.008`
- PMCID: `PMC6849479`
- Journal: Cell reports

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6849479, cached by the desk tooling with the SHA-256 anchor `9b932823231e470ddbe0b7bd21513a8d149d5c1407251a76ab1b8dee728615d1`. The article is a 2019 Cell Reports paper by Stiso and co-authors. It applies network control theory to intracranial recordings and reports how optimal electrical stimulation moves brain activity between memory states.

The JATS contains one printed table. That table is a Key Resources Table that lists reagents, software, and deposited data. It contains no test statistics, counts, or percentages, so no table-based conservation, denominator, or count-sum check was run. The inferential statistics appear in the Results text as t, F, and chi-square values with printed p-values and, in some cases, printed degrees of freedom.

Precheck recorded one linked code repository (`jastiso/NetworkControl`) and one linked preprint (`10.1101/313304`). Neither was used as a source for any check. Precheck recorded zero retracted references and no prior scrutiny notice, so no `prior_scrutiny` entry was added.

## Audited Claims & Verbatim Quotes

Three printed chi-square statistics were sealed as nhst checks. Each quote below was extracted with `desk.py quote` and is verbatim from the JATS text in the Results section (sec S2).

1. `persistent controllability χ 2 (1,374) = 3.89, p = 0.049` (chk-1, primary claim: persistent controllability of the stimulated region relates to transition energy)
2. `transient controllability χ 2 (1,374) = 1.69, p = 0.19` (chk-2)
3. `linear mixed effects model χ 2 (1,374) = 3.5, p = 0.061` (chk-3, strength of the stimulated region)

The methods anchor for all three rows is the phrase "linear mixed effects model" from the same Results section.

## Deterministic Forensic Verification

Rows recomputed: 17. Every printed t, F, and chi-square statistic with a printed p-value in the Results text was recomputed from the exact analytical distribution as a reference. The t rows use two-sided tests with 10 degrees of freedom, which follows from N = 11. The F rows use the printed numerator and denominator degrees of freedom (2 and 20). The chi-square rows use the printed degrees of freedom in the first parenthesis.

Rows sealed: 3 (chk-1 through chk-3, all `nhst`, verdict `REPRODUCED_CLEAN`). Each sealed row was bound to its printed statistic, printed p, and printed df with input bindings, and each passes the kernel.

Rounding intervals for the sealed rows, derived by moving the printed statistic by half of its last printed unit and recomputing p:
- chi-square(1) 3.89: p in [0.04843, 0.04872]; printed 0.049, compared at a half-unit of 0.0005.
- chi-square(1) 1.69: p in [0.19294, 0.19426]; printed 0.19, compared at a half-unit of 0.005.
- chi-square(1) 3.5: p in [0.05955, 0.06325]; printed 0.061, compared at a half-unit of 0.0005.

Printed, derived, and figure values. The statistics, p-values, and N values are printed in the text. The chi-square degrees of freedom of 1 are read from the printed parenthetical "(1,374)". The number 374 is not treated as a degrees-of-freedom value: with 374 degrees of freedom each p would be close to 1 and would not reproduce the printed values. No value was read off a figure image.

Rows that miss or sit near a threshold, not counted:
- t 5.83, printed p = 3.31 x 10^-5 (text: `t test N = 11, t = 5.83, p = 3.31 x 10 -5`). With 10 degrees of freedom the two-sided p is 1.66e-4. The printed value is reproduced exactly with 15 degrees of freedom. N = 11 implies 10, and the paper does not state 15, so the row is listed and not counted. The significance decision is unchanged because both values are below 0.001.
- t 3.64, printed p = 4.6 x 10^-3 (text: `paired t test: N = 11, t = 3.64, p = 4.6 x 10 -3`). With 10 degrees of freedom the two-sided p is 4.54e-3, and the rounding interval for t does not include the printed value. The difference is about one percent and does not change the decision at 0.05.
- t 4.27, printed p = 1.65 x 10^-3 (text: `permutation test N = 11, t = 4.27`). The paper labels this test a permutation test, so a t-distribution recomputation does not apply. The t-distribution two-sided p with 10 degrees of freedom is 1.64e-3, at the edge of the rounding interval.
- One-way repeated-measures ANOVA F(2,20) = 14.75, printed p = 1.06 x 10^-4. The recomputed p is 1.16e-4, and the rounding interval excludes the printed value. No denominator degrees of freedom from 10 to 60 reproduce 1.06e-4. The decision is unchanged.
- Linear mixed effects chi-square(2, N = 33) = 13.3, printed p = 2.65 x 10^-5. With 2 degrees of freedom the recomputed p is 1.29e-3, and no degrees of freedom from 1 to 11 reproduce 2.65e-5. The paper does not state whether a likelihood-ratio or Wald form was used, so the row is ambiguous and not counted. The decision is unchanged.

Rows that matched within rounding but were not sealed. Six rows are written in scientific notation (t 4.82, t 6.68, F(2,20) 21.78, F(2,20) 20.6, chi-square 13.8, chi-square 11.4). Three rows use a printed df of 10 derived from N = 11 (t 2.83, t -1.80, t -0.40). The binding rule requires each numeric parameter to appear as a printed token in the source quote, and these values have no such token, so they were not sealed. Each of these rows is consistent with its printed value within rounding.

Totals: 17 rows recomputed, 3 sealed, 5 listed as not counted (four misses and one permutation-test label), and 9 matched but not sealed.

Whole-row duplication was checked. The sealed rows are distinct statistics and no duplicated tuple was found.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct recomputation. A printed chi-square statistic and its degrees of freedom determine a p-value. If the printed p lies inside the interval produced by rounding the statistic and the printed p, the row reproduces. For the three sealed rows, every printed p lies inside its interval, so no alternative statistic or degrees of freedom is needed to explain them.

The widest relative interval among the sealed rows is the chi-square 3.5 row, where the statistic is printed to one decimal place and the interval for p spans roughly plus or minus three percent. The chi-square 3.89 row has the narrowest interval, and its printed p (0.049) sits just below the 0.05 threshold. Its recomputed p of 0.0486 keeps the decision at the 0.05 level.

For the uncounted rows, the only alternative that reproduces a printed value is 15 degrees of freedom for t 5.83. No degrees of freedom reproduce the printed values for F(2,20) 14.75 or chi-square 13.3 within the ranges tested.

## Falsification Checks & Alternative Explanations

Benign alternatives were tested for the sealed rows. The first alternative is a different degrees-of-freedom reading of the parenthetical "(1,374)". Reading 374 as the degrees of freedom gives p values near 1, which do not match. The reading of 1 as the degrees of freedom reproduces all three printed p-values, so it is the reading used.

The second alternative is the form of the chi-square statistic. The paper does not state whether the statistic is a Wald or likelihood-ratio form. Both forms are chi-square distributed with 1 degree of freedom in this setting, and the check uses the standard survival function for that distribution, so the verdict does not depend on which form was used.

The third point concerns the threshold. The chi-square 3.89 row (p = 0.049) and the chi-square 3.5 row (p = 0.061) both sit close to 0.05. The recomputed values keep the printed significance decisions in both rows.

Multiple comparisons. The paper reports some values as uncorrected and reports a Bonferroni correction for the alpha-band statements. The sealed rows use the printed p-values as printed, so the values checked are the ones the paper reports.

Figure images were not used for any value, and table counts were not used, because the only table contains no statistics.

## Limitations & Scope of Verdict

The verdict covers the printed inferential statistics in the Results text. It is limited to the internal arithmetic consistency of each printed test statistic, its degrees of freedom, and its p-value. It does not assess the network models, the stimulation method, the neural recordings, or the choice of tests.

Not audited: the linear mixed-effects coefficients (not printed), the supplementary figures and the statistics attributed to them (not used as a source), the linked code repository (`jastiso/NetworkControl`, not executed), and the deposited data. Precheck flagged one supplement file, which was not used.

The verdict `REPRODUCED_CLEAN` rests on three sealed rows, which meets the minimum of two substantive checks. Four printed p-values (t 5.83, t 3.64, F(2,20) 14.75, and chi-square(2) 13.3) did not reproduce exactly and are listed without being counted. None of them changes a significance decision at the 0.05 level. Nine further rows matched within rounding but could not be bound under the source-cell rule. The listing is a record of the arithmetic and is not a conclusion about the study's results.
