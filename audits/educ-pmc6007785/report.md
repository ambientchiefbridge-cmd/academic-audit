# Audit Report: Benefit-Cost Analysis of Undergraduate Education Programs: An Example Analysis of the Freshman Research Initiative

- Work ID: `educ-pmc6007785`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-06-0114`
- PMCID: `PMC6007785`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc6007785` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6007785&retmode=xml` (SHA-256: `a8d1335a2d9c8aef4cacffd5fb15c004f23f938cc05707620f67b8d820d6460c`)

The target is a Research Methods essay published in 2018 in CBE life sciences education. It is not an original effectiveness study. It presents a worked benefit-cost analysis (BCA) of the Freshman Research Initiative (FRI) at the University of Texas at Austin. The worked example uses a hypothetical cohort of 200 STEM majors, split into an FRI arm and a comparison arm of 100 students each. Its inputs come from three sources named in the paper: graduation and STEM-retention rates from a prior effectiveness study (Rodenbusch et al., 2016), one year of itemized FRI and comparison-course expenditures from 2015, and median earnings estimates from the Hamilton Project (Hershbein and Kearney, 2014). Benefits are discounted at 3 percent and expressed in 2014 U.S. dollars.

The canonical source is the PMC JATS XML at the anchor above. The cached copy was retrieved on 2026-12-13 (UTC), and every quote in this bundle was extracted from that cached file with the verification tool. The paper contains four tables and two figures. Table 1 is an illustrative vaccination example. Table 2 gives per-student costs, Table 3 gives monetized benefits, and Table 4 gives a sensitivity grid. Figure 1 is a flowchart and Figure 2 is a decision tree. No figure image was used as a numeric source. The tree counts used in the checks are stated in the body text of the Modeling Costs and Benefits section.

## Audited Claims & Verbatim Quotes

Six printed values were selected for deterministic recomputation. Each one is quoted from the cached XML with its verified locator:

- Decision-tree outcome counts for both arms. The body text states that 17 percent of FRI students and 34 percent of comparison students leave college, that 78 of the 83 FRI graduates earn STEM degrees, and that 47 of the 66 comparison graduates earn STEM degrees, leaving 5 and 19 non-STEM graduates respectively.
- Expected average median initial annual earning potential: $27,658 for FRI students and $23,305 for comparison students.
- Expected average median lifetime earning potential: $1,284,400 for FRI students and $1,106,450 for comparison students.

The cost and sensitivity claims are also audited as derived values in the next sections. The body text states that FRI costs $2875 per student against $1820 for the comparison program, a difference of $1055. Table 4 prints a baseline row with incremental BCRs of 4.13 (initial) and 168.70 (lifetime), and a graduation-rate column with 3.95 and 164.03.

## Deterministic Forensic Verification

Six checks were recorded in `proof.json`. Each check recomputes one printed value from printed inputs:

1. `chk-fri-initial-expected-earnings` (subgroup_weighted_mean_conservation). Subgroups are 17 leavers at $12,200, 78 STEM graduates at $31,300, and 5 non-STEM graduates at $23,400, over a total n of 100. The recomputed weighted mean is 27,658.0 (derived, exact). The printed value is 27,658, so the difference is zero.
2. `chk-cmp-initial-expected-earnings` (subgroup_weighted_mean_conservation). Subgroups are 34 leavers, 47 STEM graduates, and 19 non-STEM graduates, with the same initial earnings. The recomputed mean is 23,305.0 (derived, exact). The printed value is 23,305.
3. `chk-fri-lifetime-expected-earnings` (subgroup_weighted_mean_conservation). Same FRI counts with the printed lifetime earnings of $720,000, $1,425,000, and $1,010,000. The recomputed mean is 1,284,400.0 (derived, exact). The printed value is 1,284,400.
4. `chk-cmp-lifetime-expected-earnings` (subgroup_weighted_mean_conservation). Same comparison counts with the same lifetime earnings. The recomputed mean is 1,106,450.0 (derived, exact). The printed value is 1,106,450.
5. `chk-fri-arm-denominator` (denominator_conservation). The derived sum 17 + 78 + 5 equals 100, the arm size stated in the Methods text. No missing data is declared.
6. `chk-cmp-arm-denominator` (denominator_conservation). The derived sum 34 + 47 + 19 equals 100, with no missing data declared.

Labels for the values in this section: the counts, arm sizes, and earnings are printed in the text or in Table 3. The weighted means and sums are derived. No value was read from a figure image. The text states that probabilities are rounded to the nearest hundredth. With arm sizes of 100, the rounded probabilities (0.17, 0.78, 0.05 and 0.34, 0.47, 0.19) are exact multiples of the printed counts, so the rounding rule does not alter the recomputation. The earnings are printed in whole dollars, so the rounding tolerance on each mean is 0.5 dollar. All four means match with zero difference.

The illustrative Table 1 arithmetic was also checked by hand and is internally consistent: $5000 divided by 50 cases gives $100 per case, $12,500 divided by $5000 gives a BCR of 2.5, and $7500 divided by $5000 gives an ROI of 150 percent. These values are illustrative and were not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the incremental benefit-cost ratio. The printed FRI and comparison costs are $2875 and $1820 per student, so the incremental cost is 1,055 (derived from printed values). Using the printed inputs, the incremental benefit is 4,353 in initial annual earnings (derived as 27,658 minus 23,305) and 177,950 in lifetime earnings (derived as 1,284,400 minus 1,106,450).

Baseline ratios: the initial ratio is 4353 / 1055 = 4.126, which rounds to the printed 4.13. The lifetime ratio is 177950 / 1055 = 168.673, against the printed 168.70. Both cost totals are printed in whole dollars, so the increment could lie anywhere from 1054 to 1056. Over that range the initial ratio runs from 4.122 to 4.130, and the lifetime ratio runs from 168.51 to 168.83. The printed 168.70 falls inside the range, so this cell is not counted as a discrepancy.

Low-cost scenario (printed FRI cost $2137, increment 317, derived): the initial ratio is 13.732 (printed 13.73). The lifetime ratio is 561.357 (printed 561.40), with bounds of 559.59 to 563.13 under a plus or minus 1 dollar increment.

High-cost scenario (printed FRI cost $3785, increment 1965, derived): the initial ratio is 2.215 (printed 2.22). The lifetime ratio is 90.560 (printed 90.58), with bounds of 90.51 to 90.61.

Graduation-rate scenario. The Methods text says that 10 percent of students who leave move to earnings of a non-STEM graduate. Applied to both arms, this moves 1.7 of the 17 FRI leavers and 3.4 of the 34 comparison leavers. The derived benefit increments become 4,162.6 (initial) and 173,020 (lifetime). Divided by the baseline increment of 1055, the initial ratio is 3.946 (printed 3.95) and the lifetime ratio is 164.00 (printed 164.03, bounds 163.85 to 164.16). With the high-cost increment of 1965, the ratios are 2.118 (printed 2.12) and 88.05 (printed 88.07, bounds 88.01 to 88.10). With the low-cost increment of 317, they are 13.13 (printed 13.13) and 545.80 (printed 545.85, bounds 544.09 to 547.53).

The graduation-rate assumption is an inference from the paper's text, and the choice matters for the result. Applying the 10 percent shift to FRI leavers only gives an initial ratio of 4.31, which does not match the printed 3.95. Assigning the moved leavers to STEM earnings instead of non-STEM earnings gives 3.82, which also does not match.

No ratio in Table 4 was counted as a check. The schema available for this bundle contains no mode that recomputes a ratio of two printed totals. The Table 4 cells are therefore reported here as derived values, and the lifetime cells agree with the printed inputs within the whole-dollar rounding bounds above.

## Falsification Checks & Alternative Explanations

Several alternative explanations were tested against the printed expectations:

- Unweighted averaging. A simple mean of the three FRI outcome values gives 22,300 for initial earnings and about 1,051,667 for lifetime earnings. Neither matches the printed 27,658 or 1,284,400. The printed expectations follow the probability weighting described in the text, not an unweighted mean.
- Graduates-only base. Restricting the FRI calculation to the 83 graduates gives an initial mean of about 30,824 (derived), which is not printed. The printed value therefore uses the full 100-student arm.
- Probability rounding. The text states that probabilities are rounded to the nearest hundredth. Because each arm has exactly 100 students, the rounded probabilities reproduce the integer counts exactly, so the rounding rule has no effect on the checked values.
- Cost-total rounding. The Table 2 totals do not sum exactly (see the next section), so the cost increment could be 1054, 1055, or 1056. The printed baseline and scenario ratios fall within the bounds for all three values.
- Benefit assignment in the graduation-rate scenario. The leaver shift reproduces the printed initial ratio only when the moved students are assigned non-STEM earnings, as the Methods text states. The STEM and FRI-only alternatives do not reproduce it.

The verdict does not address the methodological choices the paper makes. These include the university perspective, the exclusion of student time costs and planning costs, the use of median earnings for majors rather than actual graduate earnings, and the decision not to monetize other benefits. The paper discusses several of these choices in its Limitations section.

## Limitations & Scope of Verdict

The audit covers the arithmetic that links the printed counts and earnings to the printed expectations, the cost increment, and the sensitivity grid. It does not cover the Rodenbusch et al. (2016) effectiveness estimates, the Hamilton Project earnings data, the FRI expenditure records, the propensity-score matching in the underlying study, or the 3 percent discount choice. Those sources were not retrieved. The verdict states only that the six recomputed values follow from the printed inputs within the stated tolerances.

Discrepancies seen but not counted:

- Table 2, FRI column. The component sums are 416 for teaching assistant (printed 417), 316 for materials (printed 315), and 2876 for the total (printed 2875). Each differs by one dollar. Footnote a attributes slight discrepancies to rounding.
- Table 2, comparison column. Course 1 components sum to 214 against a printed row total of 213. The column sums to 1821 against a printed total of 1820. Both differ by one dollar and fall under the same footnote.
- Table 4, lifetime cells. The baseline, low-cost, high-cost, and graduation-rate lifetime ratios differ from point derivations by 0.02 to 0.04 units. Each lies inside the whole-dollar cost-rounding bounds above.
- Building resources. The body text states that FRI courses 1 and 2 used about 75 percent more building resources than their comparators. Table 2 gives 10 against 6 for course 1 (67 percent more) and 30 against 17 for course 2 (76 percent more). Combined, the two courses show 40 against 23, or 74 percent more, which is consistent with the stated approximation.

Scope of the verdict: REPRODUCED_CLEAN is based on six recorded checks, each of which reproduces a printed value from printed inputs. The checks use means and counts only, because the paper prints no standard deviations for the earnings subgroups. The outcome counts are taken from the body text. The Table 4 values are derived but not checked. The graduation-rate scenario depends on an interpretation of the Methods text that was confirmed only by the printed output.
