# Audit Report: Private Kindergarten Teachers' Intention to Remain: A Comparison Between the Effects of Organizational and Individual Psychological Factors

- Work ID: `educ-pmc9309270`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.912608`
- PMCID: `PMC9309270`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9309270` (`jats_xml`): cached JATS XML for PMC9309270 (SHA-256 recorded in `source_snapshot.json`).

The article reports a questionnaire study of 582 full-time teachers in private kindergartens in one city (printed), after 250 non-private preschools were excluded from 832 returned questionnaires (printed). It validates two instruments and then fits a partial least squares structural model in which demographic variables, organizational factors and individual psychological factors predict intention to remain. The cached JATS XML contains three tables (a confirmatory factor analysis table, a discriminant validity table and an outer-model reliability table) and four figures. No supplement is listed in the cached record, so none was downloaded. No trial registration is involved. Figures were not read for values; every number below is printed in the text or a table, or is derived from them and marked as derived.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition and the flow from returned to analysed questionnaires; the path coefficients, t-values and p-values of the overall, organizational and individual-factor models; the outer-model reliability minima stated in the results text; the composite reliability range stated in the validity paragraph; the R-squared values and their differences; and the abstract counts. Each quote was extracted from the cached XML with the desk quote command and stored in `proof.json`. The four sealed path checks cite the sentence containing each printed t and p. The three sealed outer-model checks cite the outer-model sentence in the results text and the Table 3 row for construct WD, which holds the lowest printed values. The sealed validity check cites the validity sentence and the Table 1 row for WD.

## Deterministic Forensic Verification

Eight checks are sealed, and all eight fail. The two with the largest effect are the overall-model significance labels for sense of gain from work and satisfaction with the salary.

1. `chk-nhst-overall-sense-of-gain-t` (`nhst`, normal reference): the printed t = 0.643 gives a two-tailed p of 0.520 (derived), but the paper prints p = 0.000. This changes the significance label.
2. `chk-nhst-overall-satisfaction-t` (`nhst`, normal reference): the printed t = 0.817 gives p = 0.414 (derived), but the paper prints p = 0.000.
3. `chk-nhst-individual-work-discard-t` (`nhst`, normal reference): the printed t = 0.306 gives p = 0.760 (derived), but the paper prints p = 0.021. The printed p corresponds to t = 2.306 (derived). The overall model reports t = 2.24 and p = 0.025 for the same construct, which reproduces (derived).
4. `chk-nhst-org-kindergarten-management-t` (`nhst`, normal reference): the printed t = 0.804 gives p = 0.421 (derived), against the printed p = 0.414. The difference does not change the conclusion; both values are non-significant.
5. `chk-text-table-overall-ir-minimum` (`claim_consistency`, matched): the results text gives a minimum indicator reliability of 0.556 for the overall outer model. Table 3 gives 0.57 for its lowest construct (WD). The gap of 0.014 is larger than the combined rounding tolerance of 0.0055 (derived).
6. `chk-text-table-overall-cr-minimum` (`claim_consistency`, matched): the text gives a minimum composite reliability of 0.847; Table 3 gives 0.91 for WD, and no Table 3 row is lower.
7. `chk-text-table-overall-ave-minimum` (`claim_consistency`, matched): the text gives a minimum AVE of 0.935; Table 3 gives 0.66 for WD. The individual-factor text gives 0.656 for the same construct, which rounds to 0.66, so the overall-model figure is the one that conflicts.
8. `chk-text-table1-cr-minimum` (`claim_consistency`, matched): the validity paragraph says composite reliability ranged from 0.66 to 0.90. Table 1 prints composite reliability from 0.91 to 0.99, and the value 0.66 is the printed AVE for WD. The paragraph's lambda range (0.75 to 0.95) matches Table 1 exactly, which confirms the reference.

Rows run for the path statistics: 21 printed t and p pairs (overall model 12, organizational model 3, individual-factor model 6). Of these, 17 reproduce within rounding (derived), and the 4 failing rows are the four sealed nhst checks above. The reference distribution is normal, which the paper does not name. For the organizational kindergarten management row, a t reference with 10, 30 or 581 degrees of freedom gives p = 0.440, 0.428 and 0.422 (derived), so no plausible reference gives 0.414.

Rows run for the text against tables: 11 claim comparisons, of which 4 are sealed mismatches and 7 pass. The individual-factor text values (indicator reliability 0.566, combined reliability 0.905, AVE 0.656) round to the Table 3 WD values (0.57, 0.91, 0.66), and pass. The lambda range 0.75 to 0.95 in the validity paragraph matches Table 1 and passes. The R-squared values 0.799, 0.620 and 0.798 in the discussion reproduce the printed differences 0.179 and 0.001 and the printed 79.90 % (derived). The paragraph on the organizational model, however, prints its R-squared as "0.7 98", against 0.620 in the discussion. The Table 3 composite reliability for IOR (0.96) differs from Table 1 (0.95) by 0.01, which equals the two half-units and passes. The AVE values on the diagonal of Table 2 equal the square roots of the Table 3 AVEs within rounding (derived), including WC1 at 0.89, which needs an AVE near the top of its rounding interval.

Composition and flow checks run, all passing by hand (derived, not sealed): the age-of-service counts 302, 128, 62, 49 and 41 sum to 582 and reproduce 51.9, 22.0, 10.7, 8.4 and 7.0 per cent. The marital counts 287, 286 and 9 sum to 582 and reproduce 49.3, 49.1 and 1.5 per cent. Certificate counts 421 and 161 and background counts 521 and 61 each sum to 582 and reproduce their printed percentages. The flow 832 returned minus 250 excluded equals 582. A leads-tool flag on "7.0 %" read the count 21 rather than 41; 41/582 gives 7.0 % (derived), so that flag is not a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the two overall-model t-values of 0.643 and 0.817 were the values intended, their p-values would be 0.520 and 0.414 (derived), and neither path would be significant. If instead the p-values are correct, the t-values must be wrong, and the individual-factor model reports t = 7.401 and 6.256 for the same two constructs (printed), which would be consistent with significance. The paper's ranking of the four significant factors therefore depends on which value is right, and the verdict records the headline impact as unclear for that reason.

For the individual-factor work discard row, printed p = 0.021 corresponds to t = 2.306 (derived). A single dropped digit would produce 0.306 from 2.306, but this is an inference and is not treated as established.

For the outer-model checks, each text minimum can be set equal to the Table 3 value: 0.57 for indicator reliability (gap 0.014), 0.91 for composite reliability (gap 0.063) and 0.66 for AVE (gap 0.275). Each restated value would remove its sealed mismatch. The AVE gap is the largest of the three.

## Falsification Checks & Alternative Explanations

For each sealed path check, the alternatives were a one-tailed test, a different reference distribution and a different model. The one-tailed p values are about half the two-tailed values and match none of the printed labels. The t-reference with 10 to 581 degrees of freedom moves each p by at most about 0.03 and never reaches the printed labels for the two p = 0.000 rows, which require p below 0.0005. The paper names a PLS method but not the resampling procedure that produced the t-values; the methods quote used for the falsification record is the sentence describing PLS as variance-based, which does not name a reference distribution.

For the outer-model checks, the alternative was that the text refers to the individual-factor model or a subset. That is ruled out for the three overall-model minima: the individual-factor text gives 0.566, 0.905 and 0.656, which match Table 3, and the overall model contains those same constructs, so the overall minima cannot exceed them. For the validity paragraph, the alternative was that the CR sentence refers to a different sample. The same paragraph gives a lambda range that matches Table 1, so the reference is the same table.

Several statements could not be tested by a kernel mode and are listed here as unsealed. The organizational-model R-squared of "0.7 98" conflicts with 0.620, but the source breaks the number with a space, so it cannot be bound as a printed value. The correlation between KM and WE is 0.85 in Table 1 and 0.94 in Table 2. Table 1 is a confirmatory factor analysis and Table 2 is the PLS overall model, and the paper does not say they share one estimation. The Fornell-Larcker criterion is not a kernel mode. Table 2 prints a correlation of 0.94 between KM and WE (derived from the table), which is larger than the printed square roots of AVE for KM (0.93) and WE (0.89), yet the table marks every pair Y and the text says all pairs meet the criterion. The text also reports SRMR = 0.500 for the organizational and individual-factor models, while stating a criterion of below 0.05 or 0.06 and calling both models relevant; no kernel mode takes an SRMR with no interval. The abstract says 22 experts were recruited, but the methods describe 12 teachers plus 12 additional teachers (24) for the revision panel and a separate panel of 12 Ph.D. experts for content validity. The paper does not say whether these groups overlap, so the count is inconclusive. The text's AVE range "should be between 0.54 and 0.83" in the validity paragraph uses "should" and may be a criterion rather than an observed range; it was not sealed.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML only. No supplement was retrieved. Figures 2 to 4, which show path results and may contain values not printed in the text, were not read. Path p values were checked against a normal reference because the paper does not name the reference distribution of its bootstrap t-values; the check does not depend on that choice for the sealed rows, but it does for the interpretation of the rows that pass. Loadings and communalities were checked only as printed ranges, because individual loadings are not printed. Fornell-Larcker, SRMR and expert-panel statements are listed unsealed for the reasons above.

The verdict is FINDING_CONFIRMED on eight sealed checks. Four are nhst rows and four are text-table comparisons. Two overall-model path labels (sense of gain and satisfaction) conflict with their printed t-values; their headline impact is recorded as unclear because the authors' intended values cannot be recovered from the cached text. The work discard and kindergarten management rows, and the three outer-model and one validity-paragraph comparisons, are recorded with the impacts stated in `proof.json`. No result in this bundle is stated to be false; each is a printed value that does not reproduce from the other printed values.

Counts for this report, taken from the final bundle: sealed checks 8 (8 FINDING, 4 nhst and 4 claim_consistency); nhst path rows run 21, passing 17, failing and sealed 4; claim comparisons run 11, passing 7, sealed 4; composition and flow checks run 5, passing 5, not sealed.
