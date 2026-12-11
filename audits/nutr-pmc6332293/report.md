# Audit report: nutr-pmc6332293

## Target Work & Canonical Source Anchors

The target is Balasubramanian et al., "Risk of subsequent fracture after prior fracture among older women", published in Osteoporosis International in 2019 (DOI 10.1007/s00198-018-4732-1; PMC6332293). The canonical source is the PMC JATS full-text XML recorded in source_snapshot.json (source_id pmc_pmc6332293). The study is a retrospective Medicare claims cohort of 377,561 women aged 65 or older with an incident clinical fracture. The audit uses Table 1 (baseline characteristics of the 1-year analysis cohort), Table 2 (cumulative incidence of subsequent fracture), Table 3 (cumulative mortality) and Table 4 (odds ratios from logistic models), together with the Methods sentence that names the regression model.

Value provenance is stated for each number. Printed values are copied from the tables or prose. Derived values were computed by the audit script from printed counts or printed intervals. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Three groups of printed values were tested.

Table 1, age group by initial fracture site. The printed age rows are "65-74 13,012 (15.3) 25,842 (23.7) 53,839 (34.2) 5966 (23.0)", "75-84 31,234 (36.6) 43,800 (40.2) 58,500 (37.2) 9751" and "≥ 85 41,000 (48.1) 39,288 (36.1) 45,117 (28.7) 10,212 (39.4)", with printed column totals 85,246, 108,930, 157,456 and 25,929 (check chk-1).

Table 4, adjusted odds ratios. Three printed rows were tested: "Spine 1.86 (1.81-1.91)" in the simple model (chk-2), "Sarcoidosis 0.92 (0.68-1.23)" in the simple model (chk-3), and "≥ 85 1.26 (1.22-1.29) 1.30 (1.26-1.35) 1.30 (1.25-1.35)", where the full-model value 1.30 (1.25-1.35) was tested (chk-4).

The Methods sentence used as the falsification anchor reads: "Logistic regression was used given that the occurrence of a fracture event at any time during the 1-, 2-, and 5-year observation periods was the event of interest".

## Deterministic Forensic Verification

Four checks were run and all four are REPRODUCED_CLEAN.

chk-1 (contingency, 3 age groups by 4 fracture sites). The three age rows sum to the printed column totals 85,246, 108,930, 157,456 and 25,929. These sum to 377,561, the cohort size printed in the Results. All twelve printed column percentages match the counts divided by the column totals, rounded to one decimal. Derived example: 13,012 / 85,246 = 15.26%, printed 15.3%.

chk-2 (log-scale CI midpoint, OR 1.86, CI 1.81 to 1.91, two decimals). The geometric mean of the interval bounds is 1.8593. Allowing each printed value to vary by its rounding half-width of 0.005, the geometric mean ranges from 1.8543 to 1.8643, which overlaps the rounding interval [1.855, 1.865) of the printed ratio.

chk-3 (log-scale CI midpoint, OR 0.92, CI 0.68 to 1.23). The geometric mean is 0.9145, and the rounding-feasible range of the geometric mean is 0.9093 to 0.9198. The printed ratio's rounding interval is [0.915, 0.925). The two ranges overlap only in the upper part of the geometric-mean range, so this check passes narrowly.

chk-4 (log-scale CI midpoint, OR 1.30, CI 1.25 to 1.35, full model). The geometric mean is 1.2990, the feasible range is 1.2940 to 1.3040, and the printed ratio's rounding interval is [1.295, 1.305). The ranges overlap.

Other derived values: the Results state 10%, 18% and 31% cumulative subsequent fracture at 1, 2 and 5 years. The printed Table 2 "Any site" values are 9.8%, 17.9% and 30.9%, which round to the stated figures. The stated mortality figures for hip fractures (19%, 31%, 64%) match the printed Table 3 hip row (18.7%, 31.0%, 64.0%).

Discrepancies observed but not counted toward the verdict:

1. The site groupings differ between tables. Table 1 prints 85,246 hip, 108,930 clinical vertebral and 157,456 other initial fractures. Table 2 prints 96,090 hip and 111,382 spine. The Table 1 footnote states that the site columns are mutually exclusive but uses different groupings, so the two tables cannot be reconciled from the printed numbers.

2. The Table 2 intervals are cumulative-incidence estimates with death as a competing risk. A simple binomial interval on the printed denominators would not be the appropriate reference, so those intervals were not recomputed.

![Audit mechanism for nutr-pmc6332293](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the path from printed counts and printed intervals to the recomputed quantities. The only inputs that were not printed are the rounding half-widths (0.005 for two-decimal ratios and 0.05 percentage points for one-decimal percentages), which are fixed by the printing convention.

The sensitivity of chk-3 is the most informative result. The geometric mean of the two interval bounds ranges from 0.9093 (bounds 0.675 and 1.225) to 0.9198 (bounds 0.685 and 1.235) across the bounds' rounding tolerances. Only the upper part of that range, from 0.915 to 0.9198, falls inside the rounding interval [0.915, 0.925) of the printed ratio. At the lower extreme the geometric mean is outside that interval, so chk-3 passes because of the upper part of the tolerance range. For chk-1, one person changes a cell's percentage by at most 0.0012 percentage points (100 / 85,246). The closest unrounded Table 1 percentage lies 0.0032 points from a rounding boundary (75-84 year olds, other sites, 37.15 percent), so no single-person change in one cell would alter a printed one-decimal value.

## Falsification Checks & Alternative Explanations

The four checks are consistent with the printed values as rounded and with the logistic-regression description in the Methods. The three checked intervals are symmetric on the log scale within rounding, which is the pattern expected for Wald-type intervals from a logistic model. Only three rows were tested, so this does not establish the pattern for the whole of Table 4. An alternative explanation for any future mismatch would be that the authors used a non-Wald interval for some rows; the methods do not state the interval method, so the symmetry check is the only falsification available here and it passes.

The site-grouping difference between Tables 1 and 2 could arise from the footnote rule that case-qualifying fractures within 30 days are placed only in the multiple-fracture column. That rule may explain part of the difference, but the printed counts do not allow it to be tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers one age-by-site contingency table with its column percentages and three printed odds ratios from Table 4. It does not verify the subsequent-fracture estimates in Table 2, the mortality estimates in Table 3, the figure-based age-stratified risks, the statements that results for 2- and 5-year outcomes are "data not shown", or any claim based on the supplementary materials. The data are Medicare claims, and the audit does not assess claims-coding validity, selection into the cohort, or the causal interpretation of the risk factors.

The verdict makes no statement about the study's design, its clinical implications, or its conclusions.
