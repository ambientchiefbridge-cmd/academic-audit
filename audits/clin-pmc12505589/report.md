# Audit Report: Association between physical activity energy expenditure and markers of healthspan during prolonged calorie restriction in individuals without obesity: observations from the CALERIE phase 2 randomized controlled trial.

- Work ID: `clin-pmc12505589`
- Track: `clinical-trials`
- DOI: `10.1186/s12966-025-01825-5`
- PMCID: `PMC12505589`
- Journal: The international journal of behavioral nutrition and physical activity

## Target Work & Canonical Source Anchors

The target is a 2025 article reporting the CALERIE phase 2 trial, with 136 participants randomized to calorie restriction (104) or ad libitum eating (32). The canonical sources are the PMC JATS full text for PMC12505589 (SHA-256 `d1042925d6a411484bf71cce69fc58365baeadf87e808eeb2d97ced14289e358`) and the ClinicalTrials.gov record for NCT00427193 (SHA-256 `56506d205ec30d8a2ce9e7abadb0a2063828d7db5ab28a10673977e60a9fd17c`). The precheck found three tables, two figures, one supplement file, and no retraction, expression of concern, or PubPeer entry, so no `prior_scrutiny` object was added. The registry record shows first posting (2007-01-26) before the 2007-05 start, and a last update in 2022 about 3,422 days after the 2012-11 primary completion date. That timing is recorded as a registry observation only.

## Audited Claims & Verbatim Quotes

Three tables were audited. Table 1 gives baseline counts and percentages for N = 136. Table 2 gives model-based means with 95% confidence intervals at baseline and month 24, plus differences and p-values. Table 3 gives crude and adjusted regression estimates of each outcome change per 100 kcal/day increase in PAEE residual. The Table 1 footnote reads: "Continuous values are mean (± SD); categorical values are number (%)." Every check's `source_locator` and `additional_locators` were produced by `desk.py quote` against the cached JATS full text, and every bound numeric token appears verbatim in the quoted passage. The Table 1 header reads "Variable ( N = 136)".

## Deterministic Forensic Verification

Run count: 5 kernel checks were run and 5 were sealed as REPRODUCED_CLEAN. All five are `contingency` checks on the Table 1 categorical blocks: sex (39 and 97), race (108, 16, 6, 6), BMI class (63 and 73), household income (6, 12, 25, 11, 27, 55), and randomization group (104 and 32). Each block was tested for two things: its counts sum to the stated N of 136, and each printed percentage reproduces from its count over 136 at one decimal place. All five blocks passed both tests. No sibling variable in Table 1 failed, so there is no failure list to report. Age is a continuous mean (SD) and was not a conservation check.

Recalculated, not sealed. Two regions were recalculated from the printed intervals and p-values but were not sealed as kernel checks. First, the Table 2 PAL difference (-0.06, interval -0.10 to -0.02, printed p = 0.003) gives a central p of 0.0036 at 135 degrees of freedom. Across the rounding envelope of the printed bounds, p ranges from 0.0003 to 0.017, so the printed value is inside the envelope. Second, all 28 Table 3 rows (14 outcomes, crude and adjusted) give recomputed p-values inside the rounding envelope of the printed p. The table prints no SE or t statistic, and the kernel needs a printed SE bound to a source cell, so these recomputations were not sealed. A derived SE from interval width would not bind to a source cell.

Near-threshold rows, listed for transparency. None of them falls outside its rounding envelope. Crude HOMA-IR printed p = 0.482 against a central recomputed value of 0.470, envelope 0.447 to 0.493. Crude treadmill exercise time printed p = 0.097 against 0.088, envelope 0.076 to 0.101. Adjusted fasting insulin printed p = 0.053, envelope 0.0525 to 0.0559, so the not-significant decision at 0.05 holds under every rounding case. Adjusted TG:HDL ratio printed p = 0.043, envelope 0.034 to 0.050, which reaches 0.05 only at its upper bound. The printed significant decision is therefore consistent but sits at the edge of the rounding range.

Cross-table scale check, derived from printed values. The Table 3 betas imply a common exposure SD through beta = b times SD_x divided by SD_y. Across 24 rows with beta above 0.05 in absolute value, the implied SD_x lies between 2.27 and 2.42 per 100 kcal/day. Table 2 gives an independent value: the PAEE residual change interval (-176, -95) implies a change SD near 238.8 kcal/day, or 2.39 units, inside that range.

Table 2 differences, derived arithmetic. Every printed difference equals month 24 minus baseline within rounding (weight -6.1, BMI -2.1, fat mass -4.3, fat-free mass -1.7, PAEE -124, PAEE residual -135, energy intake -295). PAL is 1.69 minus 1.76, which is -0.07 from the printed means. Unrounded values permit a range of -0.08 to -0.06, so the printed -0.06 sits at the boundary of rounding and is not a discrepancy. Seven Table 2 rows print P < 0.001, which is an inequality that cannot be recomputed to a value, so those rows were not entered.

Values were classified as follows. Printed values are the counts, means, intervals, betas, and p-values copied from the JATS tables. Derived values are the percentages recomputed from counts, the SEs, t statistics, recomputed p-values, rounding envelopes, and implied SD values. No value was read from a figure image.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the sealed chain. The printed counts in Table 1 feed five contingency checks, and each check tests the sum against the printed N and each printed percentage against its count. The counterfactual question for a count is what percentage the printed count would imply. For every Table 1 category the implied percentage equals the printed one at one decimal place, so no counterfactual value differs from the report. The rounding bound on a percentage at N = 136 is a half-unit of 0.05 points, and every printed percentage lies within it.

For the recalculated regions, sensitivity was tested in two ways. For adjusted Table 3 models, degrees of freedom were set to n minus 6, counting the intercept, the exposure, and the four adjustment terms in footnote d. Adding three extra site terms, which is an assumption because the site count is not printed, changes the recomputed p by at most 0.0002. Replacing the t distribution with a normal reference changes p by at most 0.0034 across the 28 rows and flips no significance decision at 0.05.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the Table 1 percentages might use a different denominator, such as only participants with complete income data. The income counts sum exactly to 136, so no income missingness is implied, and the other categories also sum to 136. Alternative explanation two: the Table 1 blocks might be multi-select rows, where a sum above N would not be a finding. Each block sums exactly to N and its percentages sum to about 100, so the blocks behave as mutually exclusive partitions.

Alternative explanation three: the Table 3 intervals could be computed under a different model structure. That would change the recalculated p-values only inside the rounding envelope already reported, and it would not affect the five sealed Table 1 checks.

Whole-row duplication, cloned tuples, and repeated blocks were checked in Tables 1 to 3 and none were found. The precheck fabrication, digit-preference, terminal-digit, GRIM, and carlisle screens returned no leads. The methods anchor for the Table 1 checks is the printed footnote quoted above.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on the five Table 1 contingency checks alone. Those checks test internal arithmetic and percentage reproduction in a single baseline table. They do not test the regression results, the Table 2 means and differences as kernel checks, the abstract, the figures, or the supplement, which was not opened. Table 3 and the Table 2 PAL p-value were recalculated and fall within rounding, but they were not sealed. The Table 3 betas were used only for the scale cross-check. The bold significance marking was not verified. The registry outcome comparison was not run as a registry_diff check, and only the current registry record was screened for dates. This verdict says that the printed Table 1 counts and percentages are arithmetically consistent under the stated checks. It makes no claim about trial design, the analysis plan, or the conclusions drawn in the text.
