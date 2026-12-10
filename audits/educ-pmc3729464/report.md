# Audit Report: Developmental gains in visuospatial memory predict gains in mathematics achievement

- Work ID: `educ-pmc3729464`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0070160`
- PMCID: `PMC3729464`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3729464` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3729464&retmode=xml` (SHA-256: `854681bbb53a5a430461d9ee9b601a0656b1a0df4dc549149ca7ab97e1e65b5a`)

Li and Geary (2013) report a prospective longitudinal study of working memory development and academic achievement from kindergarten through fifth grade. Two hundred sixty-eight children completed working memory testing in first grade, 187 completed the fifth-grade working memory follow-up, and 10 of those 187 were excluded for missing achievement scores, leaving an analyzed sample of 177 children (82 boys). The PLOS ONE manuscript was received on 2013-03-04, accepted on 2013-06-15, and published on 2013-07-31 (103-day turnaround), handled by editor Kevin Paterson and funded by NICHD grant R37 HD045914.

## Audited Claims & Verbatim Quotes

- **Sample size and exclusions** (`sec[@id='s2']`): "children were dropped because achievement data were missing for one or more grades. Thus, the final sample included 177 (82 boys) children. At the end of first grade, the mean intelligence of these 177 children"
- **Table 2 correlation and significance legend** (`table-wrap[@id='pone-0070160-t002']`): "-.23 ** -.27 ** -.29 ** -.19 * 1.00 16∶5 th Grade Letter RT -.21 ** -.29 ** -.28 ** -.23 ** -.16 ** -.13 -.14 .50 ** .47 ** -.34 ** -.28 ** -.26 ** -.24 ** -.21 ** .83 ** 1.00 17∶5 th Grade" and "Memory; BR = Block Recall; MM = Mazes Memory; NO = Numerical Operations; WR = Word Reading. ** p<.01; * p<.05."
- **Attrition and repeated-measures F-tests** (`sec[@id='s2']`, `sec[@id='s3']`): "the 91 children who were dropped had lower intelligence (M = 94, SD = 15), F(1,263) = 16.02, p<.0001, and mathematics achievement (M = 99, SD = 14), F(1,266) = 6.08, p = .0143, scores"; "visuospatial memory increased more than the capacity of the central executive, F(1,352) = 3.63, p = .0575, and phonological memory, F(1,352) = 22.87, p = .0001, and central executive capacity increased more than phonological memory, F(1,352) = 15.07, p = .0001"; "the magnitude of the difference decreased across grades, F(1,176) = 5.06, p = .0257."
- **Table 1 working memory span summary** (`table-wrap[@id='pone-0070160-t001']`): "Visuospatial memory 2.79 (.63) 4.21 (.82) 1.42 0.76 2.3 2.4"
- **Table 3 mixed-effects estimates** (`table-wrap[@id='pone-0070160-t003']`): "1 st grade central executive on intercept 1.36(.40) .0007"; "5 th grade visuospatial memory span on intercept .28 (.13) .0346 .81(.65) .2126"

## Deterministic Forensic Verification

1. **Table 2 Correlation Significance Mismatch (`chk_table2_r_vsm1_letter5_star`, `DECISION_P_MISMATCH`)**: Cell (16, 5) reports `r = -0.16**` between first-grade visuospatial memory and fifth-grade letter naming reaction time, where `**` denotes `p < .01`. At `N = 177` (`df = 175`), `r = -0.16` yields `t = -2.1442` and exact two-tailed `p = 0.03339` (`abs_p_delta = 0.0234` vs `0.01`), crossing the claimed `alpha = 0.01` boundary (`p < 0.05` holds, `p < 0.01` does not).
2. **Table 2 Correlation Matrix PSD Feasibility (`chk_table2_psd_feasibility`, `REPRODUCED_CLEAN`)**: Across all 18 variables, the raw minimum eigenvalue is `-0.007626` because rows 5 and 12 (1st- and 5th-grade Visuospatial Memory) are exact averages of Block Recall and Mazes Memory, giving two theoretical zero eigenvalues perturbed by 2-decimal rounding. Within the `+/-0.005` rounding box, Dykstra projection achieves PSD feasibility (`min_linf_perturbation_to_psd = 0.004356`, zero infeasible 3x3 triples), and the 16 non-composite submatrix is strictly positive definite (`min_eigenvalue = 0.13566`).
3. **Inline NHST F-tests (`chk_nhst_attrition_iq`, `chk_nhst_attrition_math`, `chk_nhst_wm_gain_vsm_pm`, `chk_nhst_ran_interaction`, `REPRODUCED_CLEAN`)**: All four tested F-statistics (and all ten inline F-tests in the article) match analytical F-distributions (`F(1,263) = 16.02 -> p = 0.0000816`; `F(1,266) = 6.08 -> p = 0.01430`; `F(1,352) = 22.87 -> p = 2.55e-6`, printed at the SAS `.0001` floor; `F(1,176) = 5.06 -> p = 0.02572`), with degrees of freedom matching `N = 268`, `N = 265` (IQ), and `N = 177`.
4. **Table 3 Mixed-Effects Models & Table 1 GRIMMER (`chk_reg_no_5th_vsm`, `chk_reg_no_1st_ce`, `chk_grimmer_t1_vsm1`, `REPRODUCED_CLEAN`)**: In Table 3, fifth-grade visuospatial memory on Numerical Operations (`b = 0.28, SE = 0.13, p = .0346`) gives `t = 2.154` (`p = 0.0326` at `df = 176`, rounding bounds `[0.0229, 0.0433]`), and first-grade central executive (`b = 1.36, SE = 0.40, p = .0007`) gives `t = 3.400` (`p = 0.00083`, bounds `[0.0006, 0.0010]`). All 40 Table 3 rows fall inside 2-decimal rounding bounds. Table 1 first-grade visuospatial memory (`M = 2.79, SD = 0.63`, `N = 177`, 2 subtests) passes GRIMMER (`sum_y = 986, sum_y2 = 5768 -> SD = 0.6254`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under 2-decimal rounding of `r = -0.16`, the unrounded correlation lies in `[-0.165, -0.155]`. At `N = 177` (`df = 175`), the resulting two-tailed p-value is bounded within `[0.02819, 0.03940]`, remaining nearly three times larger than the `0.01` threshold indicated by `**`. Achieving `p < 0.01` at `df = 175` would require `|r| >= 0.1932`, or keeping `r = -0.16` fixed would require `N >= 258` (`N >= 243` at `r = -0.165`). Two additional descriptive presentation slips appear in the tables without altering the primary models: Table 2 cell (18, 7) reports `r = 0.23*` (`p = 0.00207 < 0.01`) while cell (18, 6) reports `0.20**` (`p = 0.0076`), and Table 1's footnote lists the central executive, phonological, and visuospatial correlations in `(5th grade, 1st grade)` order (`0.51, 0.60`; `0.48, 0.57`; `0.25, 0.45`) despite stating "In first and fifth grades respectively."

## Falsification Checks & Alternative Explanations

- **Subsample size variation**: Could Table 2 cell (16, 5) reflect `N = 187` (children completing fifth-grade working memory before the 10 achievement exclusions) or `N = 268`? At `N = 187` (`df = 185`), `r = -0.16` gives `p = 0.0287` (`0.0241` at `-0.165`), still exceeding `0.01`. `N = 268` is ruled out because 91 children had no fifth-grade assessment, and the Table 1 footnote `r = .25, p = .0008` confirms `df = 175` (`N = 177`, exact `p = 0.00079`).
- **One-tailed testing**: Even under a one-tailed hypothesis at `df = 175`, `r = -0.16` gives `p = 0.0167` (`0.0141` at `-0.165`), exceeding `0.01`.
- **Covariate adjustment or rounding**: Table 2 reports unadjusted bivariate Pearson correlations, and cell (18, 7) (`0.23*` vs `0.20**`) independently confirms isolated asterisk-threshold mislabeling in Table 2. By contrast, `-.19**` in cells (15, 6) and (17, 15) can arise legitimately if unrounded `r` lies in `[-0.1950, -0.1932]` (`p <= 0.0099`), so those cells were not flagged.

## Limitations & Scope of Verdict

This audit examined the canonical JATS XML text and all published summary tables (`jats_xml` and `statistical_tables`). Individual-level cognitive and achievement microdata, SAS `PROC MIXED` scripts, and supplementary spreadsheets were not deposited with the PLOS ONE article and could not be re-executed, and the article contains no figures (`figure_count = 0`). The confirmed `DECISION_P_MISMATCH` is confined to a single secondary bivariate correlation asterisk threshold in Table 2 (`1st Grade VSM` with `5th Grade Letter RT`, where `p = 0.0334` remains statistically significant at `alpha = 0.05` but not at `alpha = 0.01`); all audited inline F-tests, Table 1 summary parameters, Table 2 PSD consistency, and Table 3 focal mixed-effects findings reproduce cleanly and are unaffected by this discrepancy.
