# Audit Report: Center Bias Does Not Account for the Advantage of Meaning Over Salience in Attentional Guidance During Scene Viewing

- Work ID: `psyc-pmc7399206`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2020.01877`
- PMCID: `PMC7399206`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The target is a free-viewing eye-tracking study by Peacock, Hayes and Henderson, published online 28 July 2020. The canonical source is the JATS XML record `pmc_pmc7399206` (`jats_xml`, SHA-256 `072bf1c169a6bf755f17b71e4d435d274f19b256445e1cb0c84996d915492207`), cached as `PMC7399206_fullText.xml`. The article reports 32 recruited participants, of whom 2 were excluded under the 75% signal criterion, leaving 30 datasets. Twenty photographs of real-world scenes were each viewed for 8 seconds after a peripheral fixation start. All inferential statistics are computed at the scene level over 20 scenes, so the degrees of freedom are 19.

The precheck reported 2 tables, 7 figures, no figure clones, 26 candidate significance strings scanned with none flagged, and no retracted references. No figure image was opened or read for this audit. Every value below comes from the article text and the two tables in the JATS XML, or from a computation on those values.

## Audited Claims & Verbatim Quotes

The audit targets the statistical claims that the paper uses to conclude that meaning explains fixation density better than image salience with central fixation bias reduced. Each quoted passage was extracted with `desk.py quote` and is stored verbatim in the corresponding `proof.json` check.

The center-bias reduction claim reads: "A two-tailed one-sample t-test showed that center bias was significantly reduced in the current peripheral start study relative to the central start study (M = 0.28, SD = 0.42): t(19) = 3.05, p = 0.006, 95% CI = [0.09, 0.48]." The all-pixel replication reads: "t(19) = 5.17, p < 0.001, 95% CI = [0.02, 0.06]." The unbiased linear comparison reads: "t(19) = 7.44, p < 0.001, 95% CI = [0.19, 0.33]." The center-biased unique-saliency test reads: "t(19) = 2.40, p = 0.03, 95% CI = [0.003, 0.04]." The early-fixation claim for the third fixation reads: "fixation 3: t(19) = 4.03, Bonferroni-corrected p < 0.001, 95% CI = [-0.05, 0.17]."

## Deterministic Forensic Verification

Four checks were counted, and all four were consistent with the printed values within rounding. A fifth printed result, the fixation-3 interval, was examined and is reported below as an uncounted discrepancy.

Check chk-1 (`regression_consistency`) used the printed point estimate 0.28, the printed CI [0.09, 0.48], t = 3.05 and df = 19. The kernel returned REPRODUCED_CLEAN with an expected CI of [0.0879, 0.4721]. The CI-implied t is derived as 3.059, with rounding bounds of 2.98 to 3.14, which contains the printed 3.05.

Check chk-2 (`regression_consistency`) used the printed estimate 0.04, CI [0.02, 0.06] and t = 5.17. The kernel returned REPRODUCED_CLEAN with an expected CI of [0.0238, 0.0562]. The derived CI-implied t is 4.19, with rounding bounds of 3.35 to 5.58, which is consistent but uninformative at this precision.

Check chk-3 (`nhst`) used t(19) = 7.44 with reported p < 0.001. The kernel recomputed a two-tailed p of 4.8e-07, which is consistent.

Check chk-4 (`nhst`) used t(19) = 2.40 with reported p = 0.03. The kernel recomputed a two-tailed p of 0.02681, which rounds to the printed 0.03 at two decimal places.

The fixation-3 result was examined outside the counted checks. As printed, the kernel's `regression_consistency` test flags it, because the CI midpoint is 0.06 and the half-width is 0.11, so the implied t is 1.14 with rounding bounds of 1.05 to 1.24, against a printed t of 4.03. Using the stated means instead (0.23 minus 0.12 gives 0.11), the implied t is 2.09 with bounds of 1.82 to 2.39. Under the printed half-width, t = 4.03 would require a point estimate of 0.212. If the lower bound is read as 0.05 rather than -0.05, the interval [0.05, 0.17] has midpoint 0.11, which equals the difference of the printed percentages (23% minus 12%), and its implied t is 3.84 (derived), with rounding bounds of 3.54 to 4.19 that contain the printed 4.03. A single dropped or added minus sign therefore reconciles every printed number in the row, so the row is treated as a typo-level slip and is not counted as a defect.

Values are labeled as follows. Printed values are the means, SDs, t statistics, p values and CI endpoints in the text and in Table 1 and Table 2. Derived values are midpoints, half-widths, implied SEs, implied t values and recomputed p values, each computed in the audit script. No values were read off figure images.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram follows from the one-sample t-interval, in which the CI equals the estimate plus or minus t(0.975, 19) times the SE, and t equals the estimate divided by the SE. With t(0.975, 19) = 2.093 and a printed half-width of 0.11, the SE is 0.053. A printed t of 4.03 then requires an estimate of 0.212, which would give a counterfactual interval of about [0.10, 0.32]. The printed interval is centered at 0.06, so it cannot be produced by the printed t under this algebra. The smallest counterfactual edit is the sign of the lower bound: the interval [0.05, 0.17] is centered at 0.11, matches the printed 23% and 12% values, and implies t = 3.84 (derived), which is consistent with the printed 4.03 under rounding.

Sensitivity to rounding was bounded by allowing each printed CI endpoint to vary by plus or minus 0.005 and each stated mean by plus or minus 0.005. Under these bounds the implied t for the fixation-3 interval ranges from 1.05 to 1.24 using the midpoint, and from 1.82 to 2.39 using the stated mean difference. Neither range reaches 4.03 as printed; with the lower bound read as 0.05, the implied t ranges from 3.54 to 4.19 (derived), which contains 4.03. The check on chk-1 and chk-2 holds under the same bounds.

The uncorrected two-tailed p for t(19) = 4.03 is 0.00072. Multiplying by an assumed three comparisons gives 0.0021, which is not below 0.001. The paper does not state the number of comparisons used in its correction, so this value is not counted as a finding.

## Falsification Checks & Alternative Explanations

For the fixation-3 row, which is not counted, the table footnotes were checked: neither Table 1 nor Table 2 contains a footnote element in the cached XML, so no footnote explains the interval. The methods quote states that "p-values were corrected for multiple comparisons using the Bonferroni correction," which does not describe a CI computation that would reconcile with the printed t.

Alternative explanations were considered. A typographical error in the CI endpoints, in the t value, or in the sign of the lower bound would each produce this pattern. The sign reading is the only one that reconciles the interval with both the printed t and the printed percentages, and the paper describes the fixation-3 difference as significant, which an interval crossing zero would contradict. Because a one-character slip explains the row, it is not reported as a defect. A different model or test for the fixation-3 row would also produce a different interval, but no alternative model or test is described for this row. The two-tailed and one-sample test descriptions in the methods were verified for chk-1, chk-3 and chk-4. The Table 1 values match the text for every row compared.

In total three discrepancies were seen and not counted: the fixation-3 interval discussed above and the two below. The printed p = 0.006 for t(19) = 3.05 recomputes to 0.00659, which rounds to 0.007 at three decimals; the kernel marked this p_consistent false with no decision change, and it is not counted. The Bonferroni-corrected statement for fixation 3 is discussed above and is not counted because the number of comparisons is not stated.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the four counted checks. The fixation-3 interval, whose printed CI and t cannot both hold for df = 19, is reported as an uncounted discrepancy consistent with a sign slip in the lower bound, together with the p = 0.006 rounding drift and the unverifiable Bonferroni-corrected p for fixation 3. These are reported for readers and are not treated as defects. The audit covered the text and the two tables in the cached XML. It did not open figure images, did not run the GitHub analysis code linked in the article, did not reproduce the meaning-map generation or histogram matching, and did not access the raw participant data, which the article's data availability statement says the authors will make available. The scope of the verdict is therefore limited to the internal arithmetic of the printed statistics.
