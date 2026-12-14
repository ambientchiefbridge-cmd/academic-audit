# Audit Report: The Effect of Formative Assessment Practices on Student Learning: A Meta-Analysis Study

- Work ID: `educ-ej1329204`
- Track: `education-policy`
- DOI: `10.21449/ijate.870300`
- PMCID: ``
- Journal: International Journal of Assessment Tools in Education

## Target Work & Canonical Source Anchors

The target is Karaman, P. (2021), "The Effect of Formative Assessment Practices on Student Learning: A Meta-Analysis Study," *International Journal of Assessment Tools in Education*, 8(4), 801-817. The canonical source is the open-access PDF `pdf_educ-ej1329204` (`oa_pdf`), taken from `https://files.eric.ed.gov/fulltext/EJ1329204.pdf` with SHA-256 `3d9958b3403500ca6e0958d1267e9b0054c79a1f55c970719d4d21fe65b59499`. The cached PDF has 17 pages and, by the precheck count, about 8,453 words.

The paper reports a random-effects meta-analysis of 32 Turkish experimental and quasi-experimental studies that yield 47 effect sizes (text, Section 2.2 and Table 1). Section 3 reports 3,253 participants. The paper prints six tables: Table 1 (included studies with effect-size counts), Table 2 (study characteristics as counts and percentages), Table 3 (overall fixed and random effects with heterogeneity), Table 4 (feature subgroups), Table 5 (education-level subgroups), and Table 6 (publication-type subgroups). The flow chart (Figure 1), funnel plot (Figure 2) and forest plot (Figure 3) were not used as a source of values. No value in this report was read off a figure image.

Each value below is labelled as printed (taken from the text or a table), derived (computed by this audit from printed values), or excluded (noted but not counted).

## Audited Claims & Verbatim Quotes

The audited claims are the printed heterogeneity tests for the subgroup analyses, the study counts and percentages in Table 2, and the effect-size and study counts in Table 1 and Tables 4 to 6. Quotations were located with the desk quote tool and are carried in `proof.json`.

- Table 4 heterogeneity row (page 8, printed): "Heterogeneity test 11.54 3 .009". The text repeats the statistic as "Total between tests (Q=11.54, df=3, p<.05)" (page 8).
- Table 6 and text (page 9, printed): "(Q=2.27, df=1, p= .13)".
- Table 2 (page 7, printed): "Adult initiated feedback 12 37.5 Student initiated feedback 5 15.62 Computer initiated feedback 10 31.25 Mixed feedback", with the education rows "Primary 5 15.62 Secondary 16 50 Tertiary 11 34.37" and the study-type rows "Thesis (master's and doctoral) 10 31.25 Article 22 68.75".
- Methods (page 5, printed): "To test the heterogeneity in effect sizes, Q and 𝐼2 statistic were used."
- Methods (page 4, printed): "Ultimately, 32 studies with 47 effect sizes that were unpublished theses and peer-reviewed articles".

## Deterministic Forensic Verification

Five substantive checks were run and each reproduces at the printed precision.

1. `chk-1` (nhst, chi-square): Table 4 between-subgroup Q = 11.54, df = 3, printed p = .009. Derived p = 0.00914. The difference from the printed value is 0.00014, inside the half-unit of 0.0005 at three decimals.
2. `chk-2` (nhst, chi-square): Table 6 Q = 2.27, df = 1, printed p = .13. Derived p = 0.13190. The difference is 0.0019, inside the half-unit of 0.005 at two decimals.
3. `chk-3` (contingency): Table 2 feature counts 12, 5, 10 and 5 sum to 32, the stated number of studies. The printed percentages 37.5, 15.62, 31.25 and 15.62 reproduce from count/32 (derived: 37.5, 15.625, 31.25, 15.625). The two values of 15.625 round to 15.62 under round-half-even.
4. `chk-4` (contingency): Table 2 study-type counts 10 and 22 sum to 32. The printed percentages 31.25 and 68.75 reproduce exactly (derived: 31.25, 68.75).
5. `chk-5` (contingency): Table 2 education counts 5, 16 and 11 sum to 32. The printed percentages 15.62 and 50 reproduce (derived: 15.625, 50.0). The third printed percentage, 34.37, is left out of this check (see Falsification Checks).

Derived values not used as checks:

- Table 3 heterogeneity I-squared, computed as (Q - df) / Q = (188.91 - 46) / 188.91 = 75.649 percent. The printed value is 75.65 percent, which is consistent.
- Random-effects overall z = 0.72 / 0.07 = 10.29, which is consistent with the printed p of .00.
- Chi-square tail probability for Q = 188.91 at 46 df is about 3e-19, consistent with the printed .00.

Count reconciliation (derived by summing the Table 1 rows): 32 study rows and 47 effect sizes. Effect sizes by education level are primary 8, secondary 28 and tertiary 11, which match the Table 5 k values. Study counts by level are primary 5, secondary 16 and tertiary 11, which match Table 2. The Table 4 k values (20, 10, 12, 5) and the Table 6 k values (33, 14) each sum to 47, matching Table 3.

Subgroup Q-between recomputed from the printed subgroup means and standard errors using inverse-variance weights (derived). Table 4 gives a nominal value of 11.73, with a rounding-box range of 10.68 to 12.92 that contains the printed 11.54. Table 5 gives 0.69 (range 0.60 to 0.80) against a printed 0.66. Table 6 gives 2.38 (range 1.96 to 2.91) against a printed 2.27. The ranges were found by evaluating the inverse-variance formula over the corners and a random sample of the half-unit rounding box on each printed mean and standard error. These subgroup Q values are consistent with rounding. No kernel mode covers inverse-variance subgroup Q, so they are reported and not counted.

Printed confidence intervals in Tables 3 to 6 were tested by asking whether some pair of true values, within the rounding half-unit of the printed mean and standard error, gives interval limits (m plus or minus 1.96 SE) that round to the printed limits. Every printed interval passes. These are containment-only checks and are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism runs from printed values to a recomputed statistic, then to a verdict. For the two Q tests, the printed Q is treated as an exact chi-square statistic with its printed degrees of freedom. The recomputed p-value is then compared with the printed p-value at its printed precision.

Sensitivity bounds (derived): a printed p of .009 at three decimals is reproduced for Q between 11.456 and 11.696 at df 3, and the printed 11.54 is inside that interval. A printed p of .13 at two decimals is reproduced for Q between 2.234 and 2.354 at df 1, and the printed 2.27 is inside it.

One p value does not reproduce under the same method. Table 5 prints Q = .66 with df = 2 and p = .71. The derived p for Q = .66 is 0.7189. Across the half-unit rounding box of Q (0.655 to 0.665), the derived p runs from 0.7171 to 0.7207, so it rounds to .72 and not .71. A printed p of .71 at two decimals would require Q between 0.671 and 0.699 at df 2. The printed Q is just below that range. The derived p is about 0.009 above the printed value, which is larger than the two-decimal half-unit of 0.005. Both values are non-significant at alpha .05, so the significance decision does not change. Under the rule for p mismatches that do not change the decision, this row is reported here and is not counted as a check.

## Falsification Checks & Alternative Explanations

- Method. The paper states that Q and 𝐼2 were used for heterogeneity and that random-effects weights were used within subgroups (page 5 and page 7). The Q checks assume the printed Q is a chi-square statistic with the printed df, which matches the description of Q in the paper. The subgroup Q-between values above assume inverse-variance weights from the printed standard errors. The paper's own mixed-effects weights are not printed, so that recomputation is approximate.
- Table 5 p mismatch. Rounding of the printed Q cannot account for the difference, since the recomputed p over the Q rounding box stays between 0.7171 and 0.7207. A different df, a different test or a correction would change the p, but the paper does not describe one and no alternative was tested. The row is not counted.
- Table 2 education percentage 34.37. The exact value for 11 of 32 is 34.375. Both round-half-up and round-half-even give 34.38, so the printed 34.37 matches a truncation pattern. Under the rule for printed-truncation patterns, the value is not counted and is left out of `chk-5`.
- Cohen benchmarks (page 5). The text gives small (.18), medium (.48) and large (.83) effect values. The conventional values usually cited are .20, .50 and .80. These are stated constants rather than computed statistics, so they are noted and not counted.
- Egger's regression (page 6). The printed b = -0.66 and p = 0.155 do not include a standard error or t value, so the test cannot be recomputed.
- Rosenthal fail-safe N (page 6). The printed value 5681 depends on per-study z values that are not printed, so it cannot be recomputed.
- Trim-and-fill (page 6). The text reports that no trimming was performed. The study-level data needed to test this are not printed.
- Typographic items. The random-effects interval in the text reads ".59; 85" (page 7), which matches the Table 3 limit .85. The Table 4 header reads "Lover Limit". These are presentation items and are not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five deterministic checks based only on printed statistics: two subgroup heterogeneity p-values (Tables 4 and 6) and three count-and-percentage reconciliations from Table 2. It does not test the 47 individual effect sizes, the coding of moderators, study-level data, the funnel-plot and publication-bias tests, or the forest plot in Figure 3. The cached source contains no supplementary data, and the precheck found no linked code repository. The results describe internal arithmetic among printed values, and they do not assess the quality of the included studies or the appropriateness of the random-effects model. The one p mismatch in Table 5 and the non-recomputable statistics are recorded above as discrepancies that were not counted. The statements in this report describe printed values and their recomputation only.
