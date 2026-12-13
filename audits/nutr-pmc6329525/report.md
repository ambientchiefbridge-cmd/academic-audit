# Audit Report: Patterns and predictors of chronic opioid use in older adults: A retrospective cohort study.

- Work ID: `nutr-pmc6329525`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0210341`
- PMCID: `PMC6329525`
- Journal: PLoS ONE (2019)

## Target Work & Canonical Source Anchors

The audited article is a 2019 PLoS ONE retrospective cohort study of chronic opioid use among older adults (DOI 10.1371/journal.pone.0210341; PMCID PMC6329525). The canonical source is the PMC JATS XML anchor in the scaffold metadata. The cached article contains four tables and two figures; the figures show group-based trajectory models and were not read. The precheck found no inline test statistics in the Results text (zero candidate test statistics scanned), no retracted references, no registry numbers, and no fragility leads, so the audit's recomputable content is the four tables.

Tables 1 and 2 give baseline characteristics as counts with column percentages for four trajectory groups of any opioid use (Table 1) and of strong opioid use (Table 2). Tables 3 and 4 give adjusted odds ratios with 95% confidence intervals from multivariable logistic models. The Methods state that participants with missing values were excluded from the logistic analysis, with type of residence as the exception, and that adjusted odds ratios with 95% confidence intervals came from the full and reduced models. The article prints no p-values in Tables 3 and 4, so the confidence-interval and p-value decision check was not available.

All numbers in this report are one of three kinds: printed in the article's tables, derived by computation in this session, or a rounding interval derived from the printed precision. No figure was read.

## Audited Claims & Verbatim Quotes

Six adjusted odds ratios were selected for the formal checks, each spanning a different table block and comparison. Their printed table text is quoted from the source XML: Table 3 contains "Female vs. male - 1.76 (1.35, 2.30) 0.72 (0.52, 0.98) 1.23 (1.03, 1.46)", which gives the prevalent-versus-minimal, prevalent-versus-discontinuing, and incident-versus-minimal estimates for female sex. Table 3 also contains "Black - 1.92 (1.41, 2.61)" for the prevalent-versus-minimal comparison. Table 4 contains "Current smoking - 2.34 (1.31, 4.16)" for prevalent use versus non-users, "Unknown 6.53 (0.77, 55.73)" for prevalent use versus discontinuing use, and "Care facility 3.14 (0.83, 11.91) 3.46 (1.73, 6.94) - 2.37 (1.44, 3.90)" for the care-facility estimates.

The Methods sentence that governs the odds ratios is "Adjusted odds ratios (OR adj ) with 95% confidence intervals (CI) were obtained from the full and reduced models." The Methods sentence on missing values is "Participants with missing values, including 'unknown', were excluded from this analysis with the exception of type of residence."

## Deterministic Forensic Verification

Each check tests whether the printed odds ratio lies at the log-scale midpoint of its printed 95% confidence interval. For a Wald interval the log of the odds ratio is the average of the logs of the two bounds, so the geometric mean of the bounds should equal the odds ratio. The rounding interval for each geometric mean was computed by moving each printed bound and the odds ratio by plus or minus 0.005, the half-unit of two-decimal rounding.

| Check | Printed OR (CI) | Geometric mean of CI | Rounding range of geometric mean | Result |
|---|---|---|---|---|
| chk-1, Table 3 female, prevalent vs. minimal | 1.76 (1.35, 2.30) | 1.7621 | 1.7569 to 1.7673 | Consistent |
| chk-2, Table 3 Black, prevalent vs. minimal | 1.92 (1.41, 2.61) | 1.9184 | 1.9131 to 1.9236 | Consistent |
| chk-3, Table 3 female, incident vs. minimal | 1.23 (1.03, 1.46) | 1.2263 | 1.2212 to 1.2314 | Consistent |
| chk-4, Table 4 current smoking, prevalent vs. non-users | 2.34 (1.31, 4.16) | 2.3344 | 2.3286 to 2.3403 | Consistent |
| chk-5, Table 4 unknown residence, prevalent vs. discontinuing | 6.53 (0.77, 55.73) | 6.5507 | 6.5291 to 6.5723 | Consistent |
| chk-6, Table 4 care facility, incident vs. non-users | 2.37 (1.44, 3.90) | 2.3698 | 2.3642 to 2.3754 | Consistent |

The same screen was applied to all 69 printed odds ratios with confidence intervals in Tables 3 and 4. All 69 contain their printed estimate within the rounding range of the geometric mean of their interval. The largest gap between the log of the odds ratio and the midpoint of the log bounds was 0.139, for the 0.12 (0.02, 0.95) estimate with a lower bound printed at two decimals. Its rounding range is wide enough to contain the printed value, so it is not a discrepancy. The six checks were selected from the 69 for presentation.

For the descriptive tables, percentages were recomputed as count divided by the column N printed in the header. Table 1 has 21 cells, and Table 2 has 21 cells, whose recomputed percentage differs from the printed value by more than 0.05 point. These are reported in the Falsification section and are not counted. The block counts were also summed. Age, residence, and medication blocks sum exactly to the column N in both tables. The race blocks sum to 11,786, 286, 655, and 308 in Table 1 (short of N by 20, 1, 2, and 1) and to 12,295, 115, 443, and 182 in Table 2 (short by 22, 1, 1, and 0).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a log-scale symmetry property of Wald intervals. If the printed odds ratio were moved to the boundary of its rounding range, the geometric mean of the printed bounds would still have to fall inside the rounding range of the printed value for the check to pass. The per-check counterfactual summaries in the proof record the computed midpoint and the range for each of the six checks. For the wide interval in chk-5, the rounding range of the geometric mean is 6.5291 to 6.5723, a span of about 0.043 around a midpoint of 6.5507.

For the descriptive percentages, the counterfactual is a change in the denominator. For each mismatched cell, the denominator that reproduces the printed percentage was computed. In most cells it is the column N minus a small number of values, usually one to five. For the race row in Table 2 (White, discontinuing group, printed 80.0 against 79.31 on N = 116), the denominator 115 reproduces the printed value, and 115 equals the non-missing race total in that column. These implied denominators are derived, not printed.

## Falsification Checks & Alternative Explanations

The first alternative explanation considered for the descriptive percentages is that the printed percentages use a denominator other than the column N. For race, the implied denominators match the non-missing race totals in each column, which the Methods' missing-value exclusion would produce. For most other cells the implied missing counts are one to five per column. Several Minimal-column cells imply larger missing counts: cardiovascular disease in Table 1 (111 to 157), diabetes in Table 2 (32 to 130), and hypertension in Table 1 (15 to 36). The article does not report these counts. These cells are not counted on the basis of the missing-value exclusion, but the reader should treat them as unexplained by the printed text.

The following discrepancies were observed and not counted.

- Table 1 has 21 cells, and Table 2 has 21 cells, whose recomputed percentage differs from the printed percentage by more than 0.05 point. The largest gap in Table 1 is 0.329 points (cardiovascular disease, discontinuing group). In Table 2 the largest gaps are 0.690 (race, White, discontinuing group, explained below) and 0.384 (cardiovascular disease, prevalent group). The implied denominators for the other cells are non-missing counts. These are not counted under the rule for percentages that are explained by another plausible denominator or by a disclosed exclusion.
- Table 2 race, White, discontinuing group: printed 80.0, recomputed 79.31 on N = 116. The implied denominator of 115 equals the non-missing race total, so the mismatch disappears under that denominator.
- Race blocks in Tables 1 and 2 do not sum to the column N. The shortfalls (20, 1, 2, and 1 in Table 1) are consistent with missing race values and are not counted.
- The adjusted odds ratio 0.12 (0.02, 0.95) in Table 4 has a log-scale midpoint gap of 0.139 from the printed estimate, but the rounding range of the bounds contains the printed value, so the gap is not counted.

The second alternative explanation considered for the odds ratios is that the intervals are not Wald intervals and so their midpoints need not match. For all 69 printed intervals the midpoint matches within rounding, which is consistent with Wald intervals. No interval was found to be asymmetric beyond rounding.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the four printed tables: six odds ratio checks with a CI midpoint test, the full CI midpoint screen over 69 odds ratios, and the percentage and block-sum recomputation in Tables 1 and 2. It does not assess the model specification, the backward variable selection that produced the reduced models, the trajectory classification shown in the figures, or the interpretation of the predictors.

The raw cohort data and the supplementary tables cited in the Results were not retrieved, so the implied denominators for the descriptive percentages could not be confirmed against the underlying counts. The article prints no p-values in Tables 3 and 4, so no p-value or decision recomputation was possible for the odds ratios. The figures were not read, and any value that appears only in a figure was not used.

The percentages that differ from the recomputed values are reported above and are not counted as findings. The author's choice of missing-value handling is described in the Methods and is taken as stated. The verdict is limited to the scope above.
