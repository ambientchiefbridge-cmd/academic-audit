# Audit Report: Weight Loss Improves Predicted 10-Year MACE and Type 2 Diabetes Risk, but Benefits Partially Rebound at 1 Year.

- Work ID: `clin-pmc13615421`
- Track: `clinical-trials`
- DOI: `10.1002/oby.70291`
- PMCID: `PMC13615421`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc13615421` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13615421&retmode=xml` (SHA-256: `d3d29a7cb409b36391f5b65628499487645f3ebd23d1f9237f2c3df3a1097fc6`)
- `ctgov_nct00067873` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00067873` (SHA-256: `160a83a4ace8b289b3661e4303f5a29deee39713d4765c79591d1c483c5b3f7d`)

The target is a secondary analysis of a randomized trial in sedentary premenopausal women with overweight (BMI 27 to 30). Participants were assigned to Diet+Aerobic, Diet+Resistance, or Diet-only arms, and all completed an 800 kcal/day diet until BMI fell below 25. The paper reports predicted 10-year MACE and type 2 diabetes (T2D) risk at Baseline, post-weight-loss (Post-WL), and 1-year follow-up, using cardiometabolic disease staging equations and fractional logit GEE models.

The efetch XML was fetched again during this audit and returned the same bytes as the cached copy. A separate S3 copy of the JATS file listed in the PMC media manifest carries the same title, DOI and NCT identifier, but has a different byte hash; it was not used for any check. The printed sample sizes are 221 enrolled, 212 in the baseline-risk analytic sample, 131 at Post-WL and 105 at 1 year. The arm sizes at Baseline, Post-WL and 1 year are 82, 44 and 31 (Diet+Aerobic), 84, 57 and 47 (Diet+Resistance), and 46, 30 and 27 (Diet-only). All of these are printed in the Results section and Table 1.

The registry record lists a start date of 2000-12 and a first-submitted date of 2003-08-29. Both are printed in the record. The difference was observed and not counted as a check.

## Audited Claims & Verbatim Quotes

The audit covered five summary claims, one cell-count claim, and two contrast claims.

1. Mean BMI of 28.3 kg/m2 at Baseline, 23.9 at Post-WL, and 25.8 at 1 year. The Results text states: "Mean BMI across groups decreased from 28.3 kg m -2 at Baseline to 23.9 kg m -2 at Post-WL, with partial regain to 25.8 kg m -2 at 1-year follow-up." (Results, section sec-0018.)
2. Weight-loss exercise adherence of 78.7 percent (n = 101), follow-up exercise adherence of 55.9 percent (n = 78), and follow-up diet adherence of 55.1 percent (n = 101). The Results text reads "Diet+Resistance arms, averaged 78.7% +/- 16.5% during weight loss ( n = 101)", followed by the follow-up values.
3. Arm and race counts at Baseline. Table 1 prints "Race (EA/AA) 41/41 20/24 14/17 41/43 27/30 21/26 23/23 16/14 13/14".
4. Diet-only versus Diet+Resistance MACE reduction, z = -2.90 and p = 0.004 raw (0.022 adjusted), printed in Table 3.
5. AA versus EA T2D net reduction, z = -1.72 and p = 0.085, printed in Table 3.

Each claim is paired with the source locator recorded in `proof.json`. The methods statement used for the falsification fields reads: "Tests were two-sided and statistical significance was defined as p < 0.05."

## Deterministic Forensic Verification

Eight checks were run. The table below lists each one with its inputs, its derived value, and its rounding bounds. Printed values were copied from the paper. Derived values were computed in Python from those printed values. No value was read from a figure image.

| Check | Type and mode | Printed value | Derived value and bounds | Outcome |
|---|---|---|---|---|
| Baseline BMI | table_ratio_and_subgroup, subgroup mean | 28.3, from n 82/84/46 with means 28.6/27.9/28.5 | 28.301, bounds [28.251, 28.351] | Consistent |
| 1-year BMI | table_ratio_and_subgroup, subgroup mean | 25.8, from n 31/47/27 with means 25.6/25.9/26.0 | 25.837, bounds [25.787, 25.887] | Consistent |
| Weight-loss exercise adherence | table_ratio_and_subgroup, subgroup mean | 78.7, from n 44/57 with means 80.6/77.3 | 78.738, bounds [78.688, 78.788] | Consistent |
| Follow-up exercise adherence | table_ratio_and_subgroup, subgroup mean | 55.9, from n 31/47 with means 54.7/56.7 | 55.905, bounds [55.855, 55.955] | Consistent |
| Follow-up diet adherence | table_ratio_and_subgroup, subgroup mean | 55.1, from n 31/45/25 with means 58.8/50.4/59.1 | 55.132, bounds [55.082, 55.182] | Consistent |
| Arm-by-race counts | contingency, margins | Row totals 82/84/46; grand total 212 | Row totals 82/84/46 and total 212, exact | Consistent |
| MACE, Diet-only vs Diet+Resistance | nhst, z to p | z = -2.90, raw p = 0.004 | p = 0.00373, range 0.00367 to 0.00379 | Consistent |
| T2D, AA vs EA net reduction | nhst, z to p | z = -1.72, p = 0.085 | p = 0.08543, range 0.08453 to 0.08635 | Consistent |

For the subgroup checks, the bounds come from the half-unit rounding of one-decimal printed means, which is plus or minus 0.05 per subgroup mean and per printed total. The overlap of the pooled-value interval with the printed-total interval was tested for each check. The arm-by-race counts reproduce exactly. The z-test checks used the printed z values, and their bounds came from the plus or minus 0.005 rounding of z.

Discrepancy seen and not counted. The change columns of Table 2 (Delta1 Post-WL minus Baseline, Delta2 1-year minus Post-WL) do not equal the differences between the displayed predicted-risk values beyond display rounding. For MACE, 10 of 15 cells differ by more than the 0.015 pp allowance implied by two-decimal display, and the largest gap is 0.04 pp. For T2D, 11 of 15 cells differ by more than the 0.15 pp allowance implied by one-decimal display, and the largest gap is 0.5 pp. Example: the Diet+Aerobic MACE Delta1 is printed as -0.14, while the displayed values 0.85 and 0.74 differ by -0.11. No registered check_type tests difference-of-marginal-means arithmetic, so this was not counted as a defect. For MACE, the nine Table 3 contrasts (reduction, rebound and net change for three contrasts) agree with differences of the printed Table 2 change columns within 0.01 pp. For T2D they do not agree: the Diet+Resistance minus Diet+Aerobic reduction is +1.4 pp in Table 3 against +1.6 pp from Table 2, and the Diet-only minus Diet+Aerobic reduction is -0.28 pp in Table 3 against 0.0 pp from Table 2. This second mismatch was also not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path the audit followed: printed means and counts, the subgroup and margin checks that passed, and the Table 2 change values that were compared with the displayed means but not counted.

For the Table 2 discrepancy, the counterfactual is simple arithmetic. The printed Diet+Aerobic MACE Delta1 of -0.14 would be reproduced by the displayed Post-WL value of 0.74 only if the Baseline value were 0.88 (derived: 0.74 + 0.14). The printed Baseline is 0.85, and the rounding bound on 0.85 is plus or minus 0.005, so 0.88 is outside that bound. For T2D, the Diet+Aerobic Delta1 of -5.2 would require a Baseline of 13.3 with Post-WL held at 8.1 (derived: 8.1 + 5.2), against a printed 12.9 with bounds [12.85, 12.95].

The Table 3 MACE contrasts reproduce from the printed change columns, so they do not depend on the displayed-means discrepancy. The z-based checks are insensitive to rounding of the estimate at the printed precision, since the derived z ranges bracket the printed values.

## Falsification Checks & Alternative Explanations

The most plausible benign explanation for the Table 2 gaps is that the change columns were computed from unrounded model-estimated marginal means of a specification that differs from the displayed values. The paper says that the Deltas are percentage-point differences of model-estimated marginal means, so the displayed and derived values should agree within display rounding. Rounding alone cannot account for gaps of 0.02 to 0.04 pp in MACE, which exceed the 0.015 pp allowance from two-decimal display, or for gaps of 0.1 to 0.5 pp in T2D, which exceed the 0.15 pp allowance from one-decimal display. A transcription error in one displayed column is another possibility, and the paper alone cannot distinguish the two.

The subgroup-mean checks passed on every pooled value, so the displayed subgroup means and n values are internally consistent with the printed totals. The count check passed exactly. The z-test checks passed, and the printed z values lie within the derived ranges. The raw Diet-only minus Diet+Resistance contrast and the AA minus EA T2D contrast both passed. The adjusted 0.022 was not re-derived because the family size is not stated.

The abstract describes a T2D rebound in the Diet+Aerobic arm. The printed Delta2 for that arm is +3.5 pp with p = 0.119, and the Results text describes it as not significant. This wording difference was noted and not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the eight checks listed in `proof.json`. These checks reproduce the printed pooled means, the arm-by-race counts, and two z-test p values. The verdict does not cover the Table 2 change-column arithmetic, which is described above as a discrepancy not counted, because no registered check_type tests it. A reviewer may decide that the discrepancy should be escalated.

The supplementary files were not analysed. The PMC media manifest lists a supplementary .docx and a figure, but neither was used. Figure 1 was not used, and no value was read from a figure image. The individual-level data are not public, according to the paper's data availability statement, so no re-analysis of the GEE models was possible. The predicted-risk equations were not recomputed from raw participant data, which were not available.

The verdict describes only the printed values and their internal consistency. It does not assess whether the GEE models were correctly specified, whether missing data were handled appropriately, or whether the trial results generalize. The paper itself notes that missing follow-up was assumed to be missing at random.
