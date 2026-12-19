# Audit Report: Gender differences in cooperation: experimental evidence on high school students

- Work ID: `educ-pmc3867463`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0083700`
- PMCID: `PMC3867463`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3867463` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3867463&retmode=xml` (SHA-256: `b77d4f2a573de2f4aeda64f04ebe22e26f526fab2ed2083f81c5041be26115de`)

The target is a 2013 PLoS ONE article reporting a repeated prisoner's dilemma experiment with 1,229 final-year high school students from 42 schools in Aragon, Spain. The paper contains three tables: Table 1 (summary statistics), Table 2 (OLS regressions) and Table 3 (random-effects regressions). The supplementary tutorial file is not part of the cached source and was not examined. The analysis used the cached JATS XML for the article body. Printed values are taken directly from the text and tables. Derived values are computed from printed values and are labelled as such below.

## Audited Claims & Verbatim Quotes

Two printed count claims were audited. Both were extracted with `desk.py quote`.

- Sample composition (Methods): "The final sample of volunteers comprises 541 males and 688 females representing 44.02% and 55.98% of the total number of players, respectively."
- Regression sample sizes (Table 2): "Observations 30200 31250 61450 34428 35625 70053 Number of id 604 625 1229 625 604 1229".
- Table 1 denominator (Table 1): "N Observations 131,503".

The methods text states the round-1 exclusion: "so we will exclude round 1 of each phase during the empirical analysis."

The sealed checks are chk-1 (sex split of the 1,229 volunteers) and chk-2 (the four Table 2 phase-by-network subsamples against the Table 1 N). Both are denominator (count-sum) reconciliations. The printed percentages in chk-1 (44.02% and 55.98%) were recomputed and reproduce.

## Deterministic Forensic Verification

Rows run and sealed: 2 run, 2 sealed, 0 released. Both are `supplement_conservation` in `denominator_conservation` mode.

- chk-1: main_text_n = 1229 (printed); supplement_subgroup_ns = [541, 688] (printed); declared_missing_or_excluded = 0 (the paper declares no excluded volunteers). Derived: 541 / 1229 = 44.02% and 688 / 1229 = 55.98%, both matching the printed percentages. Sum 541 + 688 = 1229. Result: REPRODUCED_CLEAN.
- chk-2: main_text_n = 131503 (printed, Table 1 N Observations); supplement_subgroup_ns = [30200, 31250, 34428, 35625] (printed, Table 2 Observations, first, second, fourth and fifth columns). Derived: 30200 + 31250 + 34428 + 35625 = 131503. The phase-by-network cells are mutually exclusive (each observation belongs to one subsample). Result: REPRODUCED_CLEAN.

Sibling-column rule. For Table 2 the sibling sums were also run. Het + Sq phase 1 (30200 + 31250 = 61450) matches the printed column 3. Het + Sq control (34428 + 35625 = 70053) matches the printed column 6. Number of id sums (604 + 625 = 1229) match columns 3 and 6. No sibling split failed.

Reconciliations run but not counted as substantive checks (listed for transparency):

- Lattice split: 274 males + 351 females = 625 lattice players, and 625 + 604 = 1229. These sum correctly but the heterogeneous-network sex split is not printed, so the check is not counted.
- Binary-outcome SDs: for a 0/1 variable, SD = sqrt(p(1 - p)). Derived SDs at the printed means are 0.474 (mean 0.341), 0.496 (0.440), 0.484 (0.375), 0.460 (0.304), 0.487 (0.386) and 0.461 (0.307). All six match the printed SDs to three decimals. These are not counted.
- Round-count reconciliation: 62679 + 71282 = 133961 printed phase-level n (including round 1). Subtracting 2 x 1229 = 2458 for the declared round-1 exclusion gives 131503, which equals Table 1 N. The subtraction uses the declared exclusion rule, so it is not counted.
- Phase and gender tests (Welch t from printed means, SDs and n): phase 1 vs control gives t of about 30.4 (derived), consistent with the printed p < 0.0001. The gender test gives t of about 27.4, but male n is not printed (derived as 541 x 109 = 58969). Both are consistent with p < 0.0001. Neither is counted because the t statistics are derived rather than printed.
- Regression rows: the Male coefficient row in Tables 2 and 3 was compared with its starred significance level. Derived t values (coefficient / SE) for Table 2 are 2.92, 5.08, 5.56, 5.06, 4.25 and 6.08, and for Table 3 are 3.17, 6.30, 5.67, 5.86, 5.31 and 7.40. All twelve cells are at or above the 1% threshold, consistent with the *** stars. Because neither a t value nor a CI is printed, these rows are not counted as substantive checks.

Counts. Rows ran: 2 substantive, plus 6 uncounted reconciliation or consistency rows listed above. Rows sealed: 2.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism for both sealed checks is a count partition, shown in ![Mechanism diagram](diagrams/mechanism.svg). Both sealed checks would fail only if a printed count were changed, so the sensitivity analysis is simple. Changing the total 131503 by one observation would produce a discrepancy of one, and the kernel would flag it. No rounding bound applies to integer counts. The printed percentages in chk-1 are rounded to two decimals; the derived shares 44.0195% and 55.9805% lie inside the rounding intervals of the printed 44.02% and 55.98%, so no rounding allowance is needed.

Derived values that are not printed: the sum 131503, the derived shares 44.02% and 55.98%, and the derived round counts (see below). Printed values: all counts and the printed percentages. No value was read off a figure image.

Round counts. The text gives conflicting round counts. The Introduction states that phase 1 had 51 rounds and phase 2 had 59. The Methods state that phase 1 lasted 59 rounds and phase 2 lasted 51. The figure notes state that round numbers run from 1 to 58. The printed phase counts give 62679 / 1229 = 51.0 for phase 1 and 71282 / 1229 = 58.0 for phase 2, counting round 1. Table 2 per-player observation counts (30200 / 604 = 50 and 34428 / 604 = 57, derived) match 51 and 58 rounds once round 1 is excluded. The 34428 / 604 pairing uses the heterogeneous-network size of 604 players; Table 2 prints 625 under column 4 (Heterogenous Control) and 604 under column 5 (Sq. Lattice Control). Under the printed pairing, 34428 / 625 = 55.08 and 35625 / 604 = 58.98 (derived), neither a whole number of rounds; under the swapped pairing both columns give 57.00 (derived). The two Number of id cells in columns 4 and 5 therefore appear transposed. Their sum (1229) is unchanged, so chk-2 is not affected; this is recorded as discrepancy 7 below. The Methods round counts are therefore inconsistent with the printed sample sizes, and the Introduction phase 2 count is inconsistent with the same sizes.

## Falsification Checks & Alternative Explanations

Alternative denominators. For chk-1, the only alternative denominator would be a sample that excludes students with missing data. The paper declares no such exclusions, and 541 + 688 already equals the stated 1,229, so no alternative denominator changes the result. For chk-2, the alternative would be the total including round 1 (133961). That total does not equal the printed 131503, so the check uses the Table 1 denominator as printed, with the declared round-1 exclusion stated in the Methods.

Discrepancies noted and left out of the sealed checks:

1. Round counts in the Introduction and Methods conflict with each other and with the figure notes (see Counterfactual section). This is a text-level inconsistency and is not a kernel check.
2. Phase 2 payoff coefficient in the text. The text says each additional ECU in phase 2 reduces cooperation by "around 0.07 percentage points". Table 2 columns 4 to 6 print -0.007, -0.008 and -0.007, which is 0.7 percentage points on a 0 to 1 scale. This is a scale mismatch between one prose figure and the table cells, so it is recorded here rather than counted.
3. Percentage-point range for female advantage. The text states "between 11 and 23 percentage points". Dividing the printed male coefficients by the printed mean cooperation of 0.341 gives 0.038 / 0.341 = 11.1% and 0.081 / 0.341 = 23.8%. The upper bound rounds to 24, and the text prints 23. This is a printed-truncation pattern and is not counted.
4. Wording: the sentence "male students have a probability between 4 and 8 percentage points lower of cooperating compared to male students" names the male group as its own comparison group. The comparison group should be female students. This is a wording error with no effect on the printed coefficients.
5. Label: Table 3 uses "Number of Brothers" where Table 2 and the text use "Number of siblings".
6. Table 2 column 6 Humanities 0.025 with SE 0.013 carries ** stars. The derived t range given the rounding of both values is about 1.8 to 2.0, so the ** level is at the edge of the rounding interval. It is not counted, because regression rows without printed t values are not substantive under the brief.
7. Table 2 Number of id, columns 4 and 5. The printed 625 and 604 appear transposed relative to the observation counts 34428 and 35625 (see the Counterfactual section). This is a two-cell transcription pattern that the other cells contradict, and the column sums are unchanged.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two substantive count reconciliations. It does not state that the regression coefficients, standard errors or significance stars are correct. Those rows can only be tested against printed t values or confidence intervals, and neither is printed, so the coefficients were not recomputed. The random-effects and OLS estimates were not re-estimated because the microdata are not in the cached source.

The verdict also does not test the round-count inconsistency, the scale and truncation discrepancies, or the ten-to-one scale mismatch in the phase 2 payoff prose. Those discrepancies are recorded above and would need an author response to resolve.

The supplementary tutorial file (S1) was not part of the cached source and was not examined. The article's sample design and experimental procedures were not independently verified. The audit is limited to deterministic arithmetic on printed values in the cached JATS XML.
