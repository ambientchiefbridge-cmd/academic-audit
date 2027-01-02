# Audit Report: An Interactive Text Message Intervention to Reduce Binge Drinking in Young Adults: A Randomized Controlled Trial with 9-Month Outcomes.

- Work ID: `clin-pmc4651466`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0142877`
- PMCID: `PMC4651466`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4651466` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4651466&retmode=xml` (SHA-256: `28e035910dbf6f435cd1e846109aa39802dd82569a67579e4fe95507e6eda5d1`)

The paper reports a three-arm randomized trial of automated text-message interventions among young adults screened in four emergency departments in Pittsburgh: an SMS assessments-plus-feedback arm (SA+F, n = 384), an SMS assessments-only arm (SA, n = 196), and a no-SMS control (n = 185), for a total of 765 participants. Outcomes are binge drinking days, binge drinking prevalence, drinks per drinking day and alcohol-related injury prevalence, measured at baseline, 3, 6 and 9 months and analysed with population-averaged models (Poisson, logit and linear GEE). The registry record (NCT01688245, cached) lists an actual enrollment of 765 and outcome measures that match the paper's description. Two tables were parsed from the cached JATS XML: Table 1 (baseline characteristics) and Table 2 (longitudinal estimates). Supporting files (CONSORT checklist, protocol) were not retrieved.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed cells of Table 1 and Table 2, and the text values that describe them. Table 1 cells are quoted verbatim from the cached source: "158 (41.2)", "110 (28.7)" and "94 (50.0)", with the column headers "SA+F (n = 384)", "SA (n = 196)" and "Control (n = 185)". Table 2 estimates are quoted verbatim as "1.07 (0.85, 1.21)", "1.31 (0.62; 1.78)" and "0.60 (0.78; 1.84)". The Methods sentence "Estimated treatment effects are reported with 95% confidence intervals" and the Table 2 footnote "All models adjusted for sex, age, race, college enrollment, and enrollment site" are quoted as falsification fields. The Results text states that the SA+F interaction is significant for injury prevalence only at 9 months; that statement is checked against the Table 2 intervals below.

## Deterministic Forensic Verification

Seven sealed kernel checks each fail on their printed values, so the overall verdict is FINDING_CONFIRMED. Three are `contingency` checks on Table 1 percentages (chk-1, chk-2, chk-3). Two are `table_ratio_and_subgroup` log-scale midpoint checks on Table 2 ratios (chk-4, chk-5). One is a `regression_consistency` CI-containment check on Table 2 (chk-6). One is a `table_ratio_and_subgroup` weighted-mean check on the follow-up comparison (chk-7). All seven are sealed with headline impact and a severity tier.

Table 1, SA+F race. The Black row prints 158 (41.2) against an n of 384. 158/384 = 41.146%, which prints as 41.1. The printed value is not reproduced, and the SA+F race block sums to 384 (158 + 190 + 36), so the column n is the block's own total. Under half-up rounding 158/383 gives 41.253 (printing 41.3), which does not reproduce 41.2 either.

Table 1, SA+F employment. The part-time row prints 110 (28.7). 110/384 = 28.646%, which prints as 28.6. The SA+F employment block sums to 384 (120 + 110 + 154). The base 383 would reproduce 28.7 (110/383 = 28.72), but the block total excludes that base.

Table 1, SA any cannabis. The row prints 94 (50.0) against an n of 196. 94/196 = 47.959%, which prints as 48.0. The printed 50.0 is reproduced by 98 of 196 or by 94 of 188. The base 188 is ruled out because the other SA rows in the same column print percentages on 196 (daily tobacco 72 printed as 36.7, which is 72/196).

Table 2, treatment-by-time IRR at 3 months for SA. The printed 1.07 (0.85, 1.21) has a log-scale midpoint of sqrt(0.85 x 1.21) = 1.014. The printed estimate is 0.056 above the midpoint, far beyond the rounding half-unit of 0.005.

Table 2, treatment-by-time OR at 6 months for SA. The printed 1.31 (0.62; 1.78) has a log-scale midpoint of sqrt(0.62 x 1.78) = 1.051. The printed estimate is 0.26 above the midpoint.

Table 2, injury OR at 3 months. The printed 0.60 (0.78; 1.84) lies outside its own printed interval, so the point estimate is not contained by its CI. The kernel reports this as a point-estimate containment failure, and the midpoint check also fails (geometric midpoint 1.198).

Follow-up comparison, Black race. The Results print 38.1% for the 420 participants who completed the 9-month follow-up and 55.1% for those lost to follow-up (765 - 420 = 345). Weighted by those counts the overall share is 45.8%, against the printed 43% (329 of 765 in Table 1). The gap is 2.8 points and the kernel allows 1.0. The two percentages imply 160 + 190 = 350 Black participants, 21 more than Table 1. The college-enrollment pair in the same sentence reproduces the Table 1 count of 334 on the same denominators, so the denominators are not the cause.

Rows run: all 33 ratio estimates in Table 2 went through the midpoint test; 30 pass and 3 fail (the two sealed midpoint rows, and the injury 3-month row sealed as the containment check). The three Table 1 cells and the follow-up race comparison also fail and are sealed. Rows run by hand and reproduced within rounding are listed in the inventory (retention percentages, the college-enrollment comparison, and the IRR 0.69 text-to-table comparison). Rows that reproduce were not sealed. The SA+F control-column value 31.2 (120/384 = 31.25, half-even rounding) was run through the contingency kernel and passed; the other Table 1 percentages were checked by hand against their counts and column n.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each Table 1 cell, the printed percentage is the count divided by the column n, rounded to one decimal. The corrected values computed here are 41.1, 28.6 and 48.0. For the cannabis cell, the printed 50.0 would be reproduced by a count of 98 of 196, which the paper does not print. For each Table 2 ratio, the log-scale midpoint of the printed interval gives 1.014 (IRR, 3 months, SA) and 1.051 (OR, 6 months, SA). For the injury estimate, the geometric midpoint of its interval is 1.198, matching the printed SA treatment row for the same interval (1.20 (0.78; 1.84)), which is the likeliest source of the duplicated interval. The corrected estimate cannot be derived from the printed values.

The direction of the SMS effect on binge drinking days and drinks per day is not changed by any of these findings. Every interval flagged here includes 1 under either the printed or the midpoint estimate, so the treatment-by-time interactions at 3 and 6 months for SA are not significant under either value. The 3-month injury estimate is a time effect, not a treatment effect, so its correction does not touch the 9-month injury result that the paper reports as significant for SA+F.

Unsealed items, each with both values where two values are involved:

- Target sample size: a priori 750 in the Methods against target 765 in the Results, with no stated reason.
- Beta midpoint: the drinks-per-day estimate -0.64 (-1.10; -0.23) has an arithmetic midpoint of -0.665, 0.025 from the printed estimate. No kernel type tests a linear-scale midpoint without a standard error.
- The sample-size calculation and the discussion values (number needed to treat 13; a 12 percent reduction) cannot be reproduced from the printed values.

## Falsification Checks & Alternative Explanations

Contingency rows: the alternative bases 383 and 188 were run. For the race cell, 383 gives 41.253 (printed 41.3) and does not reproduce 41.2 under half-up rounding; the race block sums to 384 and rules out that base. For the employment cell, 383 reproduces 28.7 but the block sums to 384. For the cannabis cell, 188 reproduces 50.0 but the other SA rows print percentages on 196. No missing-data footnote in Table 1 states a smaller base; the only footnote states that data are presented as number (%) unless otherwise specified.

Ratio rows: the arithmetic-midpoint alternative was run for every ratio row of Table 2. Arithmetic midpoints reproduce the printed estimate within one unit for only some rows. For the flagged rows they do not (3-month IRR 1.03 against 1.07; 6-month OR 1.20 against 1.31), and for the SA treatment OR 1.01 (0.61; 1.70) the arithmetic midpoint is 1.155. The log-scale midpoint fits most rows within rounding. The Methods do not name an exact, profile or bootstrap CI method, so no such alternative is stated for these rows.

Follow-up race comparison: reading the two percentages in the opposite order gives 47.4% overall, which also misses 43%. Race is complete in Table 1, since each arm's race block sums to its n. If 38.1% is right the other value would be 49.0% (169 of 345); if 55.1% is right the other would be 33.1% (139 of 420).

Containment row: the alternative that the printed estimate was computed on a different scale was considered. The containment test is scale-free for this row because the printed estimate itself lies outside the printed interval on the same scale.

Rows not sealed, with reasons: the kernel did not flag the injury 6-month x SA ratio 1.10 (0.54; 2.16) (log midpoint 1.080, gap 0.020), the injury 6-month x SA+F ratio 1.10 (0.55; 2.03) (log midpoint 1.057, gap 0.043), or the OR 9-month x SA+F 0.52 (0.26; 0.98) (log midpoint 0.505, gap 0.015). The kernel's interval-overlap test passes for all three. The 6-month x SA+F gap is larger than 3 percent of its estimate and is listed here as unsealed rather than a finding. The IRR 0.69 text comparison differs from the table lower bound by two half-units and is within rounding.

## Limitations & Scope of Verdict

The verdict covers the printed cells of Table 1 and Table 2 and the text values that describe them, checked against the cached JATS XML and one cached registry record. Supporting files (CONSORT checklist, protocol) and the full text of the registry history were not retrieved. The values printed inside the image of Figure 2 were not read. The verdict makes no claim about the trial's conclusions, the imputation models, or the complete-case analysis, which the paper describes as similar but does not print. The sample-size calculation and the number needed to treat were not reproduced. The findings are small in size and limited to specified cells and rows; they do not establish a change in the reported direction of the SMS effect.
