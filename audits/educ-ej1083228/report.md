# Audit Report: Critical Thinking Development in Undergraduate Engineering Students from Freshman through Senior Year: A 3-Cohort Longitudinal Study

- Work ID: `educ-ej1083228`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: American Journal of Engineering Education

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1083228` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1083228.pdf` (SHA-256: `a82fa7063451d9612c3afac0f3f2f363b7f04525cbf5e1fbb628cb0af34c0ec6`)

The paper is a descriptive longitudinal study by Ralston and Bays (University of Louisville, 2015). Three cohorts of engineering students (n = 50, 62 and 70 for cohorts 1 to 3) were followed through four years, and one written artifact per year was scored on a four-point holistic critical thinking rubric. The analysed sample is 182 students, as stated in the Participants section. The study has no control group, which the authors acknowledge. The PDF text layer was extracted with `pdftotext -layout` and read page by page. Page rendering was not available in this environment, so no table or figure was checked against an image. Tables 1 to 4 have scrambled cell alignment in the text layer, and their column assignments could not be bound reliably. They are not checked here.

## Audited Claims & Verbatim Quotes

The audited claims are the Bonferroni pairwise comparisons in Tables 5, 6 and 7 (page 10), which the Findings section cites as the basis for the significant differences between artifact scores in each cohort. The methods sentence that names those tables is quoted in every check's falsification record. The Table 2 cohort means (page 8) were used only to test the mean differences in Tables 5 to 7. Each row of Tables 5 to 7 carries a mean difference, a standard error, a Bonferroni-adjusted significance value and a 95% interval, printed on one line of the text layer. The row labels are present in the text layer for all eighteen rows, and the labelled order matches the cohort means for cohort 3 exactly.

## Deterministic Forensic Verification

Eighteen rows were run (three cohorts of six pairwise contrasts). Rows run: 18. Rows sealed: 11. Rows excluded: 1 (cohort 2 Senior vs Sophomore, item 4 below). Rows noted but not counted: 6 (cohort 1, items 1 and 2). Eleven rows were sealed as `regression_consistency` checks with `se`, both printed bounds, `df_resid` equal to n minus 1, `ci_level` equal to 0.9916667 (one minus 0.05 over six comparisons) and `sample_n`. Every sealed row passes the rounding-aware test: the critical t implied by the printed bounds and standard error (interval half-width divided by SE, each bound allowed plus or minus 0.0005) contains the Bonferroni t for the cohort's degrees of freedom, and the printed midpoint is within 0.001 of the printed mean difference. The Bonferroni multiplier for six comparisons at df 61 is 2.7270 and at df 69 is 2.7165. Sidak with six comparisons also fits cohort 3 (2.7086), but it does not fit cohort 2 (2.7191 against an implied range of 2.7243 to 2.7354 for the rows checked there), so the Bonferroni multiplier was used throughout.

Cohort 3 means in Table 2 (2.4000, 2.3620, 2.8833, 2.9596) reproduce all six Table 7 mean differences within 0.0004 under the row labels printed in the text layer. Those mean-difference checks restate the same printed statistic as the interval checks and were not counted a second time.

Not counted, listed in full:

1. Cohort 1 (Table 5, six rows). The printed bounds do not match Bonferroni at df 49. The recomputed Senior vs Freshman interval is (0.135, 0.971) against a printed (0.133, 0.973). The printed bounds imply a multiplier between 2.7601 and 2.7756 for the rows checked, which a df of about 41 to 44 reproduces. The paper reports n = 50 for cohort 1 in Tables 1 and 2 and does not state a smaller analysis sample, so this is recorded as an undisclosed analysis sample rather than a finding.
2. Cohort 1 Bonferroni significance values. Recomputed at df 49 these are 0.165 against 0.169 printed (Senior vs Junior), 0.698 against 0.707 (Junior vs Freshman) and 0.430 against 0.435 (Junior vs Sophomore). None changes a significance decision, so none is counted.
3. Cohort 1 means against Table 5. Differences from the cohort 1 means in Table 2 (2.6434, 2.6563, 2.8370, 3.1367) are 0.493, 0.480, 0.300, 0.194, 0.181 and 0.013 for Senior vs Freshman, Senior vs Sophomore, Senior vs Junior, Junior vs Freshman, Junior vs Sophomore and Sophomore vs Freshman. The printed Table 5 values are 0.553, 0.527, 0.318, 0.235, 0.208 and 0.026, each 0.013 to 0.060 higher. A subset of cohort 1 with complete data would account for this pattern, but the paper does not state one. Not counted.
4. Cohort 2 Senior vs Sophomore. The printed mean difference is 0.588 with SE 0.102 and bounds (0.280, 0.837). The midpoint of the bounds is 0.5585 and the Table 2 means (2.9437 and 2.3846) give 0.5591. The printed value is 0.029 above both. This looks like a transcription or typesetting problem, and it is not counted. The row was left out of the checks.
5. Cohort 2 other means and near-threshold rows. The cohort 2 Sophomore vs Freshman recomputed bounds are (-0.252, 0.250) against printed (-0.253, 0.252), so the upper bound sits 0.002 from its printed value, at the edge of the rounding bound; the row is sealed because its test passes. Against Table 2 cohort 2 means (2.3871, 2.3846, 2.9781, 2.9437), the printed differences differ by 0.0014 (Senior vs Freshman), 0.0006 (Senior vs Junior, near the rounding bound), 0.0020 (Junior vs Freshman) and 0.0015 (Sophomore vs Freshman). Their intervals were sealed and reproduce; only the means comparison is off by these amounts. Not counted.
6. Table 2 cohort 2 and cohort 1 column order is read from the text layer. Cohort 3 reproduces exactly, which supports the reading, but cohorts 1 and 2 cannot be confirmed against the printed image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the multiplicity correction. The Bonferroni multiplier for six comparisons is 2.7496 at df 49, 2.7270 at df 61 and 2.7165 at df 69. The unadjusted two-sided 95% multiplier at df 49 is 2.0096, which would narrow the cohort 1 interval by about 27 percent, so a missing or different multiplier would change the widths far more than the rounding differences seen here. For cohort 2 Senior vs Sophomore, the value that reproduces both the printed interval midpoint (0.5585) and the Table 2 means (0.5591) is about 0.559, not the printed 0.588, a difference of 0.029. For cohort 1, the printed bounds reproduce at a df of about 41 to 44 with the same Bonferroni multiplier, which is the counterfactual analysis sample size this report cannot confirm. Printed values are the Table 2 means and the Table 5 to 7 entries. Derived values are the t statistics, the Bonferroni significance values, the recomputed bounds and the critical multipliers, all computed from the printed entries in Python with SciPy. No value in this report was read off a figure image.

Rounding bounds: each printed mean difference, SE and bound is rounded to three decimal places (the means to four), so a printed bound can differ from a recomputed bound by up to 0.0005 plus the effect of the SE rounding, which is 0.0014 for the cohort 2 and 3 SEs multiplied by the critical t. The sealed rows fall inside that combined bound. The cohort 1 misfit (about 0.002 per bound) exceeds it at df 49 and is explained by the df range above.

## Falsification Checks & Alternative Explanations

The alternatives considered are: a different multiplier (Sidak, or Bonferroni over three or twelve comparisons), a different df, an undisclosed analysis subset, a transcription error in the Table 2 means, and a mismatch in the row order of the text layer. Bonferroni over six comparisons with df equal to n minus 1 reproduces every interval in cohorts 2 and 3 once the cohort 2 Senior vs Sophomore row is excluded. Three and twelve comparisons do not fit any cohort. Sidak fits cohort 3 but not cohort 2. The cohort 1 misfit is not explained by any of these at df 49, and it is consistent with a df of about 40 to 44. The paper does not disclose a subset, so the cohort 1 intervals are reported and not counted, as the brief requires for mismatches explained by an undisclosed exclusion. The cohort 2 Senior vs Sophomore value is consistent with a transcription problem in the printed value and is reported and not counted. The mean-difference mismatches in the cohort 2 means and the cohort 1 means are small or systematic and are reported without a sealed check.

Substantive count: eleven sealed checks, each on a different printed interval, all in cohorts 2 and 3. Two checks that restate one printed statistic were not counted twice. The verdict is REPRODUCED_CLEAN on that basis.

## Limitations & Scope of Verdict

The verdict covers only the eleven sealed interval checks in cohorts 2 and 3 and the arithmetic of the Bonferroni multiplier. It does not confirm the cohort 1 intervals, the cohort 1 means, the cohort 2 Senior vs Sophomore value, the repeated-measures ANOVA (Table 4) or the sphericity tests (Table 3), because their cell alignment in the text layer is scrambled. Table 1 demographics and Table 2 standard deviations were not checked. The inter-rater ICC values (0.377 and 0.428) and rater third-scoring percentages (20 and 5 percent) are printed in the text but are not recomputable from the paper. No raw artifact data, rater sheets or supplement were available, so no rater-level recomputation was possible. The finding that the study shows an increase over four years is a claim about the paper's inference and is not tested here; the verdict concerns only the printed interval arithmetic.
