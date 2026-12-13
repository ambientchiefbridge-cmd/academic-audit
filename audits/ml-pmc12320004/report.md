# Audit Report: Brain age identification from diffusion MRI synergistically predicts neurodegenerative disease.

- Work ID: `ml-pmc12320004`
- Track: `ml-compbio`
- DOI: `10.1162/imag_a_00552`
- PMCID: `PMC12320004`
- Journal: Imaging neuroscience (Cambridge, Mass.)

## Target Work & Canonical Source Anchors

The target is a published study of brain age estimated from diffusion MRI, with white-matter (WM) and gray-matter (GM) brain age models compared across cognitively normal (CN), mild cognitive impairment (MCI), and Alzheimer's disease (AD) groups. The canonical source is the PMC JATS XML record `pmc_pmc12320004` (`jats_xml`, SHA-256 `0427fc57a7ff25b636b224b09d52832a8270271ef2226b99b45f38ddac098fc2`), retrieved from the NCBI efetch endpoint listed in the scaffold.

The audit is limited to numeric content present in the XML text layer. Three items were in scope: Table 1 (dataset characteristics, 12 cohorts, 13,398 participants), Table 3 (likelihood-ratio tests for adding WM age nonrigid to Cox proportional-hazards models), and the survival sample counts in Section 3.5 (421 participants, 131 progressing to MCI). Table 2 is present in the text layer only as a caption and footnotes, with no cell values, so its classification results were not recomputed. The supplementary materials were not available to the audit.

Values are labelled below as printed (appearing in the paper), derived (computed here from printed values), or read from a figure image (none were used).

## Audited Claims & Verbatim Quotes

Claim 1 concerns the Table 3 likelihood-ratio statistics. The table row for the basic model reads "1263.9 1236.5 29.42 ≪0.001" and the row for the GM age (ours) addition reads "1240.1 1236.3 5.79 0.016". The TSAN row reads "1246.4 1237.8 10.58 0.001" and the DBN row reads "1253.8 1238.3 17.48 ≪0.001". The table footnote states that "Likelihood ratio tests were conducted by comparing the log likelihood of models with and without WM age nonrigid."

Claim 2 concerns the test definition in Section 2.7. The paper states that "The chi-squared (χ 2 ) statistic and corresponding p-value are computed to determine the statistical significance of the improvements with the addition of WM age nonrigid." This sentence is the methods basis for treating each row as a chi-square test.

Claim 3 concerns the survival cohort in Section 3.5. The text reads "Among the 421 participants included for the survival analysis, 131 progressed to MCI, while the remaining 290 remained cognitively normal." The arithmetic 131 + 290 = 421 is derived and holds.

Claim 4 concerns the Table 1 combined row, printed as "Combined 13398 (5998/7400) 12030 CN, 852 MCI, 516 AD 18573 (15876 CN, 1940 MCI, 757 AD) 1.9 ± 1.1 21945". The per-cohort rows were re-added as a derived check. Each cohort's participant total equals the sum of its CN, MCI and AD counts. The column sums match the combined row for participants (13,398), male (5,998), female (7,400), CN participants (12,030), MCI participants (852), AD participants (516), sessions (18,573), CN sessions (15,876), and scans (21,945). All of these matches are derived, not printed as checks.

## Deterministic Forensic Verification

Four `nhst` checks were run, one per row of Table 3. Each row was recomputed as an upper-tail chi-square test with one degree of freedom, which is the degree of freedom implied by adding a single variable (WM age nonrigid) to a nested model. The degree of freedom is an inference: the paper does not print it, and the AIC identity in the next paragraph supports it.

For the basic row, the printed chi-square of 29.42 gives a derived p of 5.8e-08, consistent with the printed "≪0.001". For the GM age (ours) row, 5.79 gives a derived p of 0.01612, which rounds to the printed 0.016 at three decimals. For the TSAN row, 10.58 gives a derived p of 0.00114, which rounds to the printed 0.001. For the DBN row, 17.48 gives a derived p of 2.9e-05, consistent with the printed "≪0.001". All four decisions at alpha 0.05 agree with the printed significance statement.

A second, independent check uses the AIC columns. For a nested comparison that adds k parameters, the likelihood-ratio statistic equals AIC without minus AIC with plus 2k. With k = 1, the derived chi-square values are 29.4, 5.8, 10.6 and 17.5 (derived from the printed AIC pairs 1263.9/1236.5, 1240.1/1236.3, 1246.4/1237.8 and 1253.8/1238.3). Each printed chi-square lies inside the interval implied by one-decimal AIC rounding (plus or minus 0.1 on the AIC difference). The one-parameter difference is an inference from the nested-model description, but the printed chi-square values are consistent with it and inconsistent with a two-parameter difference, which would require adding 4 to each AIC difference.

The two checks agree. The table's AIC columns, chi-square statistics and p-values are mutually consistent under a single added parameter. The participant, session and scan totals in Table 1 also add up as stated in the Audited Claims section.

No discrepancy met the criteria for a counted finding. Recomputed p-values match the printed precision in every row, and the derived chi-square values fall within rounding of the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the standard identity linking the Akaike criterion to the likelihood-ratio test. With AIC = 2k - 2 log L, the difference between the two nested models is the chi-square statistic minus twice the change in parameter count. The diagram shows this path from the printed AIC pair to the printed chi-square and then to the recomputed p-value.

Rounding bounds were computed rather than asserted. Each printed AIC is given to one decimal, so the AIC difference carries a bound of plus or minus 0.1, and the derived chi-square interval is 29.3 to 29.5, 5.7 to 5.9, 10.5 to 10.7, and 17.4 to 17.6 (all derived). The printed chi-square values 29.42, 5.79, 10.58 and 17.48 lie inside these intervals. For the printed chi-square values, a plus or minus 0.005 bound gives a p-value range of 0.016072 to 0.016163 for the GM age (ours) row and 0.001140 to 0.001146 for the TSAN row (both derived). The rounded printed p-values hold across these ranges.

Sensitivity to the degree of freedom is the one assumption that changes a decision. If the comparison had added two parameters, the GM age (ours) row would give a p of about 0.055 (derived from exp(-5.79/2)) and would not reach the alpha 0.05 threshold. The printed AIC pair does not support that reading, because it would require the AIC difference to be 4 units larger than printed. The reported "statistically significant" statement for that row therefore rests on the one-parameter reading, which the printed AIC values support.

## Falsification Checks & Alternative Explanations

Three alternatives were tested. First, a different degree of freedom (two added parameters) would change the GM age (ours) decision, but it is inconsistent with the printed AIC pair as shown above. Second, a Wald test or other statistic in place of the likelihood-ratio test would produce values not tied to the AIC columns, and the methods text names the likelihood-ratio test and chi-square statistic explicitly. Third, a rounding or transcription error in one cell would break the AIC identity in that row. No row was broken, so no single-cell error is indicated.

The verbatim methods quote and table footnote together fix the test as a likelihood-ratio test. The falsification fields for each check record that quote.

Items not tested include the bootstrap C-index intervals in Table 3, the AUC intervals in Table 2, and the matched-group differences in Figure 4 (0.48 years in CN* and 0.99 years in AD, as printed in the text). The bootstrap intervals depend on resampling procedures and random seeds that are not printed, so they could not be recomputed. The Figure 4 differences are printed in the text, not derived from data, and the underlying matched data are not in the audited material.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the four Table 3 likelihood-ratio statistics and their p-values, and for the Table 1 and Section 3.5 counts. It is not a verdict on the modelling, on the classification results in Table 2, on the timing claims about WM age nonrigid, or on the supplementary materials.

Table 2 cell values were absent from the text layer, so no classification result was recomputed. The Table S1 survival table and the Figure S2 and S3 flowcharts and plots are in supplementary material that was not analysed. The bootstrap intervals in Table 3 and the AUC intervals in the prediction experiments cannot be recomputed from printed information. The data deposit (a public code repository) was not audited against the paper.

The degree-of-freedom assumption noted in the Falsification section is an inference from the printed AIC values. If the authors used a different parameter count, the consistency checks above would not hold and the verdict would not apply to that reading.
