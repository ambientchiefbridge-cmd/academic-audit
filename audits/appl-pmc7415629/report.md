# Audit Report: Accurate Nonendoscopic Detection of Barrett's Esophagus by Methylated DNA Markers: A Multisite Case Control Study.

- Work ID: `appl-pmc7415629`
- Track: `applied-econ`
- DOI: `10.14309/ajg.0000000000000656`
- PMCID: `PMC7415629`
- Journal: The American Journal of Gastroenterology

## Target Work & Canonical Source Anchors

The audited article is a multisite case-control study of methylated DNA markers for nonendoscopic detection of Barrett's esophagus, using sponge-on-string samples from 295 consenting patients at three sites. The canonical source is the PMC JATS XML, retrieved from the NCBI E-utilities endpoint and pinned by SHA-256 in the source snapshot. The XML body and abstract were read in full. Its two tables are present only as captions (Table 1, baseline characteristics; Table 2, predicted probabilities and positivity rates), so no cell value from either table is used. The figures and the six supplementary files were not downloaded, and no value in this audit was read from a figure image.

Every number below is printed in the article, derived by arithmetic from printed numbers, or derived from a binomial or Wald calculation on printed values. The derivations are stated where they are used. The pre-screen reported no statistical statements in running text (`nhst_scanned=0`) and no count or percentage leads, so the checks below cover the percentages and counts that are printed in the text, the abstract and the Methods.

## Audited Claims & Verbatim Quotes

Four percentage-and-count groups were audited with `contingency` checks. Each source locator is a passage verified by the desk quote step.

- Abstract and Results: "Of 295 patients consented, 268 (91%) swallowed the SOS device." The 295 and 268 are printed in the abstract.
- Results, endoscopy: "there was either no trauma (injury score of 1) in 171 (64%) participants or superficial mucosal abrasions without bleeding (injury score of 2) in 97 (36%)."
- Results, controls: "Controls underwent endoscopy for the evaluation of chronic reflux or follow-up of previously diagnosed esophagitis (46, 52%), abdominal pain or dyspepsia (14, 16%), gastrointestinal bleeding (5, 6%), diarrhea (5, 6%), iron deficiency anemia (4, 5%), or miscellaneous reasons (15)."
- Results, classification: "Using the criteria listed above, 112 were classified as BE cases, 89 as controls, and 67 as indeterminate."

The Methods define the control group in the passage "Controls were defined as subjects without endoscopic evidence of BE who were undergoing clinically indicated endoscopy."

## Deterministic Forensic Verification

The four checks were run with the `contingency` kernel. Each percentage was recomputed as count divided by denominator (derived) and compared with the printed value at the printed decimals.

Three checks reproduce. The enrolment figure, 268 of 295, gives 90.85 percent (derived), printed 91. The injury grades, 171 and 97 of 268, give 63.81 and 36.19 percent (derived), printed 64 and 36, and the two counts sum to 268 (derived). Four of the control-reason percentages, 46 (52), 14 (16), 5 (6) and 5 (6), reproduce at the block denominator of 89, which is the printed control count and also the sum of the six printed reason counts (derived). The denominator 89 is the block sum, so no unanswered-item explanation is needed for this block.

One check does not reproduce. Iron deficiency anemia is printed as 4 (5%) of 89 controls. Four of 89 is 4.49 percent (derived), which rounds to 4, not 5. The check was sealed as a finding. The kernel verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY, with a percentage mismatch of 4 against the printed 5.

Rows run: eight printed percentages in four checks (91 for enrolment; 64 and 36 for injury; 52, 16, 6 and 6 for the control reasons that pass; and 5 for the anemia row). Rows sealed: four checks. Three are REPRODUCED_CLEAN and one is a finding.

Not sealed, with reasons: the "Eleven (10%)" count of short-segment cases is printed as a word and no digit form appears in the paper, so it cannot be bound. The "248 (94%)" tolerability item has no printed respondent count, and the paper gives no statement that all 268 answered it. Two calculations fit that denominator: 248 of 268 is 92.5 percent (derived), which would print 93, and 94 percent requires 263 to 265 respondents (derived). Because the item is a survey question that can be left unanswered, its denominator is not deterministic and it is listed here as inconclusive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the printed count, its printed denominator, and the rounding rule that maps the exact percentage to the printed integer. The diagram shows the three steps: the printed count and denominator, the exact percentage, and the comparison with the printed value.

For the anemia row, the printed 5 cannot be produced by any whole count at denominator 89. Five controls give 5.62 percent (derived), which prints as 6. The only way to print 5 from a count of 4 is a denominator between 73 and 88 (derived). The other four printed percentages reproduce at 89, and the block sums to 89, so the denominator of 89 is the one the paper uses. A one-digit change in the printed percentage, from 5 to 4, makes the row consistent. The alternative explanations were rerun. A different denominator (73 to 88) would print 5 but conflicts with the other four percentages. A multi-select reading of the reasons would break the sum of printed counts to 89 and is not what the text describes. Half-even rounding gives 4 as well. None of these closes the gap.

Sensitivity of the enrolment and injury checks: each passes at the printed decimals with no rounding slack needed, so no sensitivity band changes the verdict.

## Falsification Checks & Alternative Explanations

For the anemia finding, the paper contains no table footnote for the control-reason list and no statement of missing, unknown or excluded control reasons. The search covered "missing", "unknown", "excluded", "not recorded" and "unanswered". The printed reasons, including the miscellaneous group of 15, sum to the printed 89 controls, which leaves no unexplained controls.

Consistency checks that pass and that were used to rule out a denominator problem: the four passing control percentages reproduce at 89, and the injury counts sum to 268. The 268 figure is printed in the abstract and matches the count that swallowed the device.

Explained, not a finding: "Five patients (7%) had technical issues". The Figure 2 legend places technical sponge-on-string issues in the 67 indeterminate group. Five of 67 is 7.46 percent (derived), which prints as 7. The denominator is explained by the legend, so no finding is made.

Text-to-abstract comparisons. The abstract reports that 95 percent preferred SOS over endoscopy. The Results print 248 (94%) for the same preference. No single denominator gives 248 at 94 and 95 percent together (derived). The one-point difference equals the sum of the two half-unit tolerances (95 minus 94 is 1, and the two half-units are 0.5 each), so it is at the tolerance boundary and is not sealed.

The abstract's sensitivity of 92 percent (95% CI 85 to 96) and specificity of 94 percent (95% CI 87 to 98) do not match any value printed in the Results. The Results give sensitivity 93 percent at 90 percent specificity and 90 percent at 95 percent specificity, so the abstract operating point is not printed in the text. This is not sealed.

Power statement: "100 subjects per group ... CI widths no larger than ±7% for sensitivity and ±6% for specificity" at 85 and 90 percent. The Wald half-widths at n = 100 are 7.0 points (derived) and 5.9 points (derived), which match the stated values. This is a design calculation and is not a result check.

Not tested: the cross-validated sensitivities, AUCs and their confidence intervals, because case-level classifications are not printed; the dysplasia sensitivities (89 and 95 percent), their confidence intervals and the P value of 0.16, because case counts by dysplasia are not printed; the four undetected short-segment nondysplastic cases; the 87 percent secondary sensitivity; the predicted-probability figures for the indeterminate group, which appear only in Table 2 and are not in the cached XML. The "approximately 50 percent" of cases without dysplasia is an approximate share and has no count.

Discrepancy list: iron deficiency anemia, 5 percent printed for 4 of 89 (derived 4.49 percent), sealed as a finding with headline impact not affecting the headline. The abstract's 95 percent preference is at the tolerance boundary and is not sealed. The abstract's 92 and 94 percent operating point is not printed in the Results and is not sealed.

## Limitations & Scope of Verdict

This verdict covers the abstract, the text and the Methods of the cached article as printed in the JATS XML. It does not cover the two tables (which are present only as captions in the cached XML), the figures, the six supplementary files, or any cell-level case data. The accuracy results, which are the paper's main findings, depend on per-subject data that are not printed, so they are not tested here. The verdict is a statement about printed counts and percentages only, and it does not assess the assay, the sampling design or the clinical conclusions.

The one sealed finding is a single printed percentage that does not follow from its printed count and block denominator. It does not change any count, any accuracy figure or any other percentage in the paper, and it is not part of the accuracy results. The verdict is FINDING_CONFIRMED because one kernel check fails; the three remaining checks reproduce.
