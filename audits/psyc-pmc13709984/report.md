# Audit Report: Neurobehavioral dysregulation, depressive symptoms, and cognition in former American football players.

- Work ID: `psyc-pmc13709984`
- Track: `psychology`
- DOI: `10.3389/fneur.2026.1952836`
- PMCID: `PMC13709984`
- Journal: Frontiers in Neurology

## Target Work & Canonical Source Anchors

- `pmc_pmc13709984` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13709984&retmode=xml` (cached JATS XML, the source for every check)

The target is a cross-sectional study of baseline data from former American football players in the DIAGNOSE CTE Research Project. The abstract reports 179 players: 119 former professional (PRO) and 60 former college (COL). The methods state that 120 PRO players were recruited and that one PRO player was excluded from the current analyses, which matches the 119 PRO count in every table. The outcomes are four neurobehavioral dysregulation (NBD) scales: BIS-11, BRI, BDHI and CNS-LS. The predictors include three depressive factor scores, five cognitive factor scores, playing level, exposure and TES status.

The cached JATS XML contains eight tables and no figures. The precheck found no supplement files, no retraction, no expression of concern, no public-scrutiny notice and no retracted references. The citation-integrity lookup returned HTTP 400, so reference integrity was not assessed. The registry check found no NCT identifier.

## Audited Claims & Verbatim Quotes

The sealed checks read Table 2 (group counts and p-values) and Table 3 with Table 4 (group means). The methods sentence used for the group-count tests states that the categorical comparisons use the Fisher-Freeman-Halton test for position played, TES status, pre-existing attention disorders, age group and race. The methods sentence used for the group-mean checks states that comparisons between exposure groups used analysis of variance for continuous variables.

The abstract claims that depressive symptom burden is associated with NBD across domains. That claim rests on Table 6 and Table 5, which were not sealed (see below), so it is not verified by a kernel check in this audit.

## Deterministic Forensic Verification

Rows run: 4 Table 2 group-count tests, 10 Table 3 versus Table 4 group-mean reconciliations, and the 60 Table 6 regression rows, which the auditor recomputed. Rows sealed: 11 (3 group-count tests and 8 group-mean reconciliations). Table 6 was recomputed but not sealed, because the regression kernel needs a printed standard error or t statistic and the paper prints only confidence intervals. Table 5 (48 rows) was not sealed because it uses Firth penalized regression, whose intervals and p-values cannot be rebuilt from printed values.

Group counts (Table 2). The TES status test (Fisher exact, 0.0679), the pre-existing attention disorder test (Fisher exact, 0.0415) and the age group test (chi-square, p below 0.0001) reproduce and are sealed. The position row was enumerated by the auditor: the Freeman-Halton exact p for the printed 2 by 4 table is 0.2284, which matches the printed value. The kernel has no exact test for tables larger than 2 by 2, so the position row is not sealed. The race row was run but not sealed. Its printed counts sum to 117 PRO and 59 COL rather than 119 and 60, and the exact test on the printed 176 gives p = 0.0014, not 0.002.

Group means (Table 3 against Table 4). Table 4 lists four cells per scale in the order PRO with TES+, PRO with TES-, COL with TES+, COL with TES-. Weighting each pair by the Table 2 TES counts (83 and 36 for PRO, 33 and 27 for COL) reproduces the Table 3 group mean. Eight of the ten checks sit inside the printed rounding and are sealed (BIS-11 PRO and COL, BRI COL, BDHI COL, CNS-LS PRO and COL, BDI PRO and COL). Two miss the window and are not counted: BRI PRO (derived 67.647 against printed 67.7, 0.003 below the window edge at 67.65) and BDHI PRO (derived 27.672 against printed 27.6, a miss of 0.072). Both misses are below the 0.2-point threshold, so neither is a finding.

Printed, derived and figure values. Every count and mean used in a sealed check is printed in Table 2, Table 3 or Table 4. Every sum, weighted mean, p-value and rounding window was derived by the auditor. No value was read off a figure image, and the paper has no figures.

Table 6 (recomputed, not sealed). For the 60 rows, the standard error was derived as (upper minus lower) divided by 3.92 and tested against the printed p with a normal reference. Of these, 41 rows fall within the printed rounding, 3 rows are printed as p below 0.0001, and 16 rows miss the window by at most 0.0023 with the same significance decision. None of the 60 rows could be sealed as a kernel check, because the derived standard error is not a printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Counts in Table 2 are exact integers, so a group-count test has no rounding tolerance. Each of the three sealed tests reproduces from the printed counts, so no change in any count is needed to reproduce a printed p-value.

For the group means, each derived mean is a weighted average of two printed cell means. Each cell mean is printed to two decimals, so its rounding contributes at most 0.005 to the derived mean. The Table 3 group means are printed to one decimal, so their window is 0.05 on each side. Under the kernel tolerance a row flags only when the derived and printed values differ by more than 2 x 0.05 = 0.10 points. The largest miss among the sealed rows is 0.03 (BDHI COL: derived 31.832 against printed 31.8), so no sealed row sits near the flag threshold. The two excluded rows miss by 0.003 and 0.072, which would not flag under the 0.10 tolerance either.

For the Table 6 rows, the normal-reference p-value sensitivity was computed by moving each printed estimate and interval endpoint by its half-unit (0.005) and taking the range of resulting p-values. The closest row to a threshold is BRI core depression (printed p 0.0494, window 0.0489 to 0.0504), where the 0.05 decision depends on rounding. CNS-LS age 45-54 (printed p 0.0084, window 0.00776 to 0.00837) sits at the upper edge of its window. In Table 5, BRI number span prints p = 0.0512 with an upper CI bound of 1.00. These rows are listed here because they sit near a threshold, and none of them is sealed.

## Falsification Checks & Alternative Explanations

The table notes were read for every sealed check. The Table 2 note states that TES+ with NBD is a subset of TES+ and gives 64 PRO and 31 COL participants in that subset. This is consistent with the printed TES+ counts of 83 PRO and 33 COL, which leave 19 and 2 cognitive-impairment-only participants in each group. The 95 and 21 totals in the note also match.

Whole-row duplication: the PRO and COL rows of Table 2 and the four NBD blocks of Table 6 differ in every count and estimate, so no cloned value tuple or duplicated row was found.

Derived text values: 65% TES+ (116 of 179 is 64.8%), 53% TES+ with NBD (95 of 179 is 53.1%) and 12% cognitive impairment only (21 of 179 is 11.7%) all reproduce. The 120 PRO players recruited minus one excluded gives the 119 used in every table.

Discrepancies seen but not counted. First, the Table 2 percentages use the pooled denominator of 179 rather than the group denominators of 119 and 60. For example the printed 20.1% for PRO linemen equals 36 of 179, whereas 36 of 119 is 30.3%. The printed percentages reproduce only under the pooled denominator, which the paper does not state, so this is not counted. Second, the race row sums to 117 PRO and 59 COL, with no missing or other category printed, and its printed p of 0.002 does not match the exact test on the 176 that remain (0.0014). Third, two group means (BRI PRO and BDHI PRO) miss their printed rounding windows by 0.003 and 0.072, which is below the 0.2-point threshold. Fourth, the Table 5 Firth rows show intervals and p-values that a Wald reading does not reproduce, for example BDHI educational attainment (odds ratio 0.98, interval 0.27 to 1.35). The method is disclosed as Firth penalized logistic regression, so these asymmetries are expected and not counted.

Alternative explanation for the two group-mean misses: a different analytic sample would have to shift the PRO cells consistently across the TES split, and the paper states one PRO exclusion, which is already reflected in the 119 count. No alternative denominator was needed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers 11 sealed checks: three group-count tests from Table 2 and eight group-mean reconciliations between Table 3 and Table 4. Those are the substantive basis, and the runbook minimum of two is met. The verdict does not extend to the Table 6 linear regressions, the Table 5 Firth odds ratios, the Table 3 and Table 4 p-values, the Table A2 sensitivity interactions, the factor analysis, the ROC and fit statistics, or the causal conclusions. Table A1 contains thresholds rather than statistics.

The Table 6 recomputation rests on a normal reference, since residual degrees of freedom are not printed and the model sample is not stated. Because those rows are not sealed, the verdict does not depend on that assumption. No supplement file was present in the source package. The audit is limited to the cached JATS XML and did not use the published PDF.
