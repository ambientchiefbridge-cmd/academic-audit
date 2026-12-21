# Audit Report: Literacy Training of Kindergarten Children With Pencil, Keyboard or Tablet Stylus: The Influence of the Writing Tool on Reading and Writing Performance at the Letter and Word Level

- Work ID: `educ-pmc6987467`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.03054`
- PMCID: `PMC6987467`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6987467` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6987467&retmode=xml` (SHA-256: `131f2c89ab6e072f372d00005b8722deeb2a0a0ecf877a8b763d273b5ddeb8f9`)

The target is a 2019 training study (Frontiers in Psychology, published 22 January 2020) with 147 kindergarten children recruited and 145 analyzed. Children were split into three matched groups (pencil, stylus, keyboard; Table 1 group sizes 49, 49 and 47) and trained for seven weeks. Outcomes were letter recognition, letter writing, word reading, word writing and visuo-spatial skills, measured before training (T1), after training (T2) and four to five weeks later (T3). The analysis uses regression for single time points and linear mixed models (LMMs) for repeated measures. The only source used for this audit is the JATS XML from the cache, and every quoted locator was produced by `desk.py quote`. The supplementary tables and the figure images were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The Participants section states that the three groups did not differ on the matching variables, with the balance tests printed as F(2,142) = 0.672, p = 0.512 for age; chi-square(2) = 2.710, p = 0.258 for sex; and further F tests for phonological awareness, free letter writing and non-verbal intelligence. Table 4 reports LMM coefficients for letter recognition, including the contrast of the keyboard group with the pencil group on the T3 time slope, printed as -1.15 (0.56), t = -2.04, p = 0.043, 95% CI -2.27 to -0.03. Table 7 reports the same kind of model for visuo-spatial skills, including the T2 time-slope contrast of the keyboard group with the pencil group, printed as -1.94 (0.82), t = -2.36, p = 0.020, 95% CI -3.57 to -0.31. The Results text describes both contrasts as significant. Each claim was matched to its locator through `desk.py quote`, and the four sealed checks quote these rows directly.

## Deterministic Forensic Verification

Four checks were sealed as REPRODUCED_CLEAN. Two are `regression_consistency` checks on the pencil-reference LMM coefficients in Table 4 (T3 * keyboard group) and Table 7 (T2 * keyboard group). Each check recomputes t from beta and SE, the two-sided p from the printed t and df, and the CI midpoint and half-width. The T4 row gives t = -2.054 against printed -2.04, p = 0.0432 against printed 0.043, and a CI midpoint of -1.150. The T7 row gives t = -2.366 against printed -2.36, p = 0.0197 against printed 0.020, and a CI midpoint of -1.940. Two are `nhst` checks: the age F(2,142) = 0.672 gives p = 0.5123 (printed 0.512), and the sex chi-square(2) = 2.710 gives p = 0.2579 (printed 0.258).

Rows run: 26 coefficient rows were recomputed from printed SE, t, p and CI (14 in Table 4 and 12 in Table 7, covering the intercept, time, group, control and interaction terms in both reference blocks; the keyboard-block visuo-spatial and letter-reading rows repeat the pencil-block estimates and were not run separately). All 26 reproduce within the rounding bounds of their printed values, except the cell discussed below under discrepancies. Tables 5 and 6 (the word tests) were checked by hand for t against estimate and SE and for the cross-reference contrasts, and they are not part of the 26 rows and are not counted. Balance tests run: 5 (four F tests and one chi-square). Substantive checks sealed: 4 (two regression coefficient checks and two test-statistic checks). The four F values other than age (phonological awareness, free letter writing, non-verbal intelligence) were recomputed and reproduce (p = 0.5394, 0.7339, 0.8941), but were not sealed as separate checks.

A raw weighted-mean conservation test was also run on the Table 1 totals. Each total equals the group-size-weighted mean of the three group means (n = 49, 49, 47) for phonological awareness (36.344 against printed 36.34), free letter writing (8.380 against 8.38), non-verbal intelligence (65.325 against 65.32), letter reading at T1 (8.365 against 8.37) and visuo-spatial skills at T1 (15.775 against 15.77). The four sibling variables fail no check, so none is listed as a failure. These totals are not counted as sealed checks.

Near-threshold rows, listed in full: Table 4 letter-recognition T3 * keyboard group, p = 0.043 (reproduced and counted); Table 4 letter reading at T1, p = 0.056 (not significant, reproduced by the script); Table 5 pencil-reference stylus contrast, p = 0.062, and keyboard-reference stylus contrast, p = 0.033 (both checked by hand against their estimate, SE and t, not sealed); Table 7 keyboard-reference T2 * stylus, p = 0.092 (reproduced by the script).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path the sealed checks test: writing medium, then the LMM time-by-group term, then the printed coefficient, SE, t, p and CI. No counterfactual value is needed for a reproduced check. The sensitivity to printed rounding is stated per check. For the T4 coefficient, the t value must lie between -2.081 and -2.027 for the printed rounding of beta (-1.15) and SE (0.56) to hold, and the printed t of -2.04 sits inside that band. The corresponding two-sided p band is 0.0393 to 0.0446, and the printed 0.043 sits inside it. For the T7 coefficient, the t band is -2.387 to -2.345, with printed -2.36 inside it, and the p band is 0.0183 to 0.0204 when recomputed from the t band, with printed 0.020 inside it. The half-width of the printed CI implies an SE of 0.5665 for T4 (band 0.5639 to 0.5690 after rounding of the CI bounds) and 0.8244 for T7 (band 0.8219 to 0.8269). The T7 band lies inside the printed 0.82 rounding band. The T4 band overlaps the printed 0.56 rounding band (0.555 to 0.565) only in the narrow range 0.5639 to 0.565, so the T4 SE check passes at the edge of its tolerance.

For the cell with a missing sign described below, the printed interval (0.87 to 0.85) is inverted. If the sign is restored to give -0.87, the printed t (-0.03), p (0.979) and estimate (-0.01) reproduce. This is a presentation question and no value other than the sign is supported by the row.

## Falsification Checks & Alternative Explanations

Each sealed check uses only printed quantities. The alternative that the printed LMM p values use a different df was tested. With the printed df of 139.13 (T4) and 139.09 (T7), the p values reproduce (0.0432 and 0.0197). With the df of the intercept rows in the same tables (264.44 for T4), the T4 p value would be 0.0423, which does not reproduce its printed value 0.043 at the printed rounding. For T7 the intercept df is 195.83, which gives p = 0.0193, and df 264.44 gives p = 0.0190; neither reproduces the printed 0.020 at its rounding (0.0195 to 0.0205). The printed p values are therefore consistent with the within-group df and not with the intercept df, which is a reason the sealed checks use the printed df. The alternative that the age F test uses a different df was not separately tested because the printed df 2 and 142 reproduce p. The sex chi-square has 2 degrees of freedom, the only value consistent with a 3-by-2 table, and it reproduces p = 0.258.

Discrepancies seen but not counted, listed in report only:
1. Table 4, keyboard-reference block, Pencil group row: the printed CI is 0.87 to 0.85. The estimate (-0.01), SE (0.44) and t (-0.03) together imply -0.87 to 0.85, so the first bound is most likely missing a minus sign. This is a single-cell presentation issue that the row's own values contradict, so it is not a finding.
2. Table 5, keyboard-reference block, Pencil group row: the estimate is printed as "-08" with SE "(4.72)", and the SE matches the Table 6 rows rather than this row. The printed t of -0.28 reproduces only at the edge of its rounding band if the estimate is -0.08 and the SE is 0.26, which is the pencil-reference contrast. The cell is not decodable as printed, so it is not counted.
3. Table 1, age row: values such as 5;97 (0;53), 5;98, 5;10, 5;90 and the group maxima 6;70 cannot be decoded as years and months, because the month field exceeds 11. Under a decimal reading the printed total maximum of 6;11 is below the group maxima of 6;70, and the Participants text gives a maximum of 6 years 7 months and an SD of 5.2 months, which does not match the table's 0;53. Not counted.
4. Participants text reports N = 147 with 75 female, while Table 1 reports 145 analyzed with 75 female. These agree only if both excluded children were male, which the paper does not state. Not counted.
5. Table 3 correlations carry significance stars without a printed N or p, so the stars were not recomputed. Not counted.
6. The power calculation (45 per group for d = 0.25 at power 0.90) was not recomputed.

The supplementary tables (S1 to S12) were not checked, and no multiplicity correction was applied to the sealed coefficients because the paper does not describe one for them.

## Limitations & Scope of Verdict

The verdict covers only the four sealed checks and the printed quantities in the main text and tables of this article. The supplementary tables (S1 to S12), the figure images, and the raw data were not used, and no figure value is read. Regression and LMM p-values were recomputed from printed t values with the printed df, and the CI-derived SE is approximate because the critical value is taken at the printed df. The rounding bounds used are the half unit of the last printed decimal. The verdict does not address the causal design, the adequacy of the matching or the choice of covariates, the measurement validity of the tests, or the power of the study. It also does not verify the external literature cited for the theoretical framing. The verdict is REPRODUCED_CLEAN for the four sealed checks only, and it does not state that the paper is free of printed errors: the discrepancies listed above were noted and not counted.
