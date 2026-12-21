# Audit Report: Suzetrigine, a Nonopioid Na V 1.8 Inhibitor for Treatment of Moderate-to-severe Acute Pain: Two Phase 3 Randomized Clinical Trials.

- Work ID: `clin-pmc12061372`
- Track: `clinical-trials`
- DOI: `10.1097/aln.0000000000005460`
- PMCID: `PMC12061372`
- Journal: Anesthesiology

## Target Work & Canonical Source Anchors

The paper reports two randomized, double-blind, placebo- and active-controlled phase 3 trials of suzetrigine. The abdominoplasty trial (NAVIGATE 2, ClinicalTrials.gov NCT05558410) randomized 1,118 participants who received at least one dose. The bunionectomy trial (NAVIGATE 1, NCT05553366) randomized 1,073 participants who received at least one dose. Both trials randomized participants in a 2:2:1 ratio to suzetrigine, hydrocodone bitartrate/acetaminophen (HB/APAP), or placebo over a 48-hour treatment period. The primary endpoint is SPID48 for suzetrigine compared with placebo.

Canonical sources used in this audit:

- `pmc_pmc12061372` (`jats_xml`), SHA-256 `36557e874782b3210182321644bcfed3944eeed1dc886310652ad81b0a6c60cd`
- `ctgov_nct05553366` (`clinicaltrials_json`), SHA-256 `bfc3e6f53fc267ff6af09fc5546b19562074f7ea033007a0bfc415c003dc7d55`
- `ctgov_nct05558410` (`clinicaltrials_json`), SHA-256 `98d0cbb93ade8553b8b5981455c391c21407a35f8e1ddbe3f350d1d589fc4f98`

The registry records for both trials are marked COMPLETED. The registered primary outcome of each trial is SPID48 for suzetrigine compared with placebo, which matches the paper. The registry enrollment is 1,118 for NCT05558410 and 1,075 for NCT05553366. Precheck reported six tables, three figures, two NCT identifiers, and one supplement reference. Precheck reported no retracted references and no spinbot, LLM-residue, or cloned-tuple leads.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 1 (demographics, four variables in each trial) and the maximum-severity rows of Table 6 (adverse events, in each trial). The Table 1 footnote used as the methods quote for the denominators reads: "Table includes participants who were randomized and received at least one dose of study drug." The Table 6 footnote used for the safety denominators reads: "Table includes participants who received at least one dose of study drug."

The Results text states the primary endpoint as: "The least squares mean difference in SPID48 between suzetrigine and placebo was 48.4 (95% CI, 33.6 to 63.1; P < 0.0001) after abdominoplasty and 29.3 (95% CI, 14.0 to 44.6; P = 0.0002) after bunionectomy." The primary-endpoint inference (Table 2) was not sealed as a check, for the reason given below.

## Deterministic Forensic Verification

Rows run: 10. Rows sealed: 10. All ten are `contingency` checks. The kernel verifies column totals, row totals, and each printed percentage against its stated denominator at the printed decimal precision. Each check is a count-sum reconciliation whose printed percentages were recomputed.

Table 1, abdominoplasty (arm N: suzetrigine 447, HB/APAP 448, placebo 223, total 1,118): sex (chk-1), race (chk-2), NPRS category (chk-3), and VRS (chk-4). All four reconcile. The sex counts sum to 447, 448, and 223. The race counts sum to the same arm totals. The NPRS and VRS counts also sum to these totals. Every printed percentage reproduced at the printed integer precision.

Table 1, bunionectomy (arm N: suzetrigine 426, HB/APAP 431, placebo 216, total 1,073): sex (chk-5), race (chk-6), NPRS category (chk-7), and VRS (chk-8). All four reconcile, and every printed percentage reproduced.

Sibling-variable rule: the four Table 1 variables in each trial were all run. No sibling failed.

Table 6, maximum-severity partition: abdominoplasty (chk-9) with the column totals 224, 272, and 125 matching the printed any-AE row; bunionectomy (chk-10) with the column totals 132, 180, and 76. Each partition reconciles to the any-AE count. The printed one-decimal percentages reproduced with the safety denominators 448, 448, and 222 for abdominoplasty and 426, 431, and 216 for bunionectomy.

Rows not sealed, with reasons:

- Table 6 SAE, discontinuation, and AE of 4% or more rows are not partitions of one another, so no count-sum check was run. Their printed percentages were recomputed by hand against the same denominators and reproduced at one decimal.
- Table 2 and Table 3 treatment-difference p-values. The primary analysis is an analysis of covariance, and its test statistic and the standard error of the difference are not printed. Deriving them from the one-decimal least-squares-mean standard errors gives approximate results only, so these rows were not sealed.
- Table 4 log-rank p-values and median times. These cannot be recomputed from the printed summaries.
- Table 5 subgroup medians. Table 5 omits the HB/APAP arm, so the subgroup sums cannot be reconciled with Table 1.

Derived values (computed by this audit from printed numbers, not printed in the paper): the abdominoplasty primary difference is 118.4 minus 70.1, which gives 48.3 against the printed 48.4. The rounding bounds from one-decimal means are [48.2, 48.4], so the printed value sits at the upper edge. The bunionectomy difference is 99.9 minus 70.6, which gives 29.3, matching the printed value. The implied standard error from the abdominoplasty confidence interval half-width is 7.526, against derived bounds of [7.394, 7.533] from the printed standard errors assuming independent arms. That is inside the bounds but near the upper edge. The bunionectomy implied standard error is 7.806, against bounds of [7.672, 7.812], also near the upper edge. These values are not counted.

Table 3 p-values, derived with a two-sided normal approximation from the printed means and standard errors: abdominoplasty suzetrigine versus HB/APAP (printed 0.2781, derived 0.2778), bunionectomy (printed 0.0016, derived 0.0015), abdominoplasty as-treated (printed 0.0595, derived 0.0594), and bunionectomy as-treated (printed 0.0752, derived 0.0759). Each printed value falls within the bounds computed from the one-decimal inputs. These are not sealed.

Text-stated percentages in the Results (not in a table): 20.3% and 33.5% for nausea or vomiting in the abdominoplasty trial, and 9.2% and 16.5% in the bunionectomy trial. These are consistent with the integer counts 91 of 448, 150 of 448, 39 of 426, and 71 of 431. The union counts are not printed, so they were not checked. The text gives nominal p-values of below 0.0001 and 0.0014 without naming the test. An uncorrected Pearson chi-square on the derived counts gives 0.0014 for the bunionectomy comparison, but the paper does not name the test, so this is not counted.

Baseline NPRS below 6 is stated as 31% after bunionectomy and 16% after abdominoplasty. From Table 5, using only the suzetrigine and placebo arms, the proportions are 30.8% and 16.3%. The HB/APAP arm is absent from Table 5, so the full-trial figures cannot be checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity to single counts. Several printed percentages sit close to a rounding boundary. In the abdominoplasty suzetrigine race row, 123 of 447 is 27.52 percent, which prints as 28. A count of 122 would give 27.29 and print as 27, so the printed 28 requires a count of at least 123. Counts from 123 to 127 are the range that prints as 28. The abdominoplasty placebo White count of 155 of 223 is 69.51 percent, printed as 70, and 154 would give 69.06, printed as 69. Within this denominator, counts from 155 to 157 print as 70, so the printed value constrains the count to that range. These are derived boundaries from the printed denominators.

Denominator sensitivity in Table 6. In the abdominoplasty suzetrigine mild row, 131 of 447 is 29.31 percent, which would print as 29.3. The printed value is 29.2, and 131 of 448 is 29.24, which prints as 29.2. The printed percentage reproduces only with the safety denominator of 448, which the Table 6 footnote explains: one participant randomized to placebo received suzetrigine. The denominator used in the check is therefore the paper's disclosed safety denominator, not the randomized count.

## Falsification Checks & Alternative Explanations

For every contingency check, the methods quote is the Table 1 footnote or the Table 6 footnote, which states the analysis population. The alternative denominators the paper does not rule out were tested by recomputation. The randomized denominators do not reproduce several printed Table 6 percentages: 224 of 447 gives 50.1, while the printed value is 50.0, and 224 of 448 gives 50.0. The disclosed safety denominators of 448 and 222 reproduce the printed values checked, so the printed percentages are consistent with the footnote-disclosed population.

The abdominoplasty placebo safety denominator of 222 differs from the randomized count of 223 by the single participant who was randomized to placebo and received suzetrigine. This is disclosed in the Table 6 footnote and is treated as a benign explanation.

Discrepancies seen but not counted. These are recorded here and left out of the checks, as the audit rules require for text inconsistencies and whole-row duplication.

- The Disposition paragraph gives 84.6% completion for the abdominoplasty trial, while the Discussion gives 88.6% for the same trial.
- The Disposition paragraph gives 87.4% completion for the bunionectomy trial, while the Discussion gives 87.3%.
- In the extracted Table 1, the row labeled "Age, yr, mean ± SD" appears twice with identical values in all eight columns (48 ± 13 and 42 ± 9 patterns). This whole-row repetition is recorded as a possible table copy error and is not counted.
- The bunionectomy registry enrollment is 1,075 (ACTUAL), while the paper reports 1,073 randomized and dosed. The paper does not explain the two-participant difference, so no registry check was sealed for enrollment.
- Age means by sex are consistent with the overall means when weighted by the printed counts: 41.9 for abdominoplasty suzetrigine (printed 42), 47.7 for bunionectomy suzetrigine (printed 48), and 41.9 for abdominoplasty placebo (printed 42). The weighted-mean conservation check requires the standard deviation of each split, which the table prints only for the overall group, so this is not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the reconciliations listed above: ten contingency checks on the Table 1 demographic counts in both trials and the Table 6 maximum-severity partitions in both trials. It does not assess the primary or secondary inferential statistics, whose model outputs (analysis-of-covariance test statistics, standard errors of differences, and log-rank statistics) are not printed. The Supplemental Digital Content (eTables 1 to 7 and eFigures 1 to 3) was not retrieved and was not used. No values were read off figure images. The registry records were used only for identifiers, enrollment, and the registered primary outcome. Every number in this report was either printed in the paper or registry record, or computed by this audit from printed values as stated above.
