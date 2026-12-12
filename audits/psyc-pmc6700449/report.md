# Audit Report: Dynamic functional connectivity in schizophrenia and autism spectrum disorder: Convergence, divergence and classification

- Work ID: `psyc-pmc6700449`
- DOI: `10.1016/j.nicl.2019.101966`
- PMCID: `PMC6700449`
- Journal: NeuroImage: Clinical (2019)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6700449, retrieved as `pmc_pmc6700449` (`jats_xml`, SHA-256 recorded in `source_snapshot.json`). The study is a resting-state fMRI analysis of dynamic functional connectivity (dFNC) states in young adults. The Methods state that 100 young adults were included in the analyses (34 healthy controls, 33 autism spectrum disorder, 33 schizophrenia), and that one ASD participant was excluded because of diagnostic ambiguity, so analyses used n = 99. The group sizes printed in Table 1 and Table 2 are 34, 32 and 33, totalling 99. The paper reports state-participation percentages only in the text of the Fig. 3 legend.

## Audited Claims & Verbatim Quotes

Two counted checks and one uncounted comparison were run on text and tables that the source XML carries as machine-readable content. The sex row of Table 1 reads "Sex M/F (M%) 23/11 (67.6%) 28/4 (87.5%) 25/8 (75.8%) p = .160". The Table 3 classification row for the schizophrenia group reads "SZ 81.8% (27) 15.2% (5) 3.0% (1)". The state-participation sentence in the Fig. 3 legend reads "state 1 (43% HC; 22%; 12%), state 2 (97% HC; 100% ASD, 100% SZ), state 3 (97%; 90%, 73%)". The state-1 counts appear in the Results description of the brain states as "This state was engaged by 18 HC participants, 7 ASD, and 4 SZ." The exclusion sentence in the Methods reads "Data of one ASD participant was excluded due to diagnostic ambiguity, thus statistical analyses included n = 99." The sex test is described as "For sex, chi-square test was used." The classification method is described as "a cross-validated supervised classification analysis (discriminant analysis; DA)."

No value was read from a figure image. All percentages used here are printed in the article text or tables.

## Deterministic Forensic Verification

Check chk-1 (contingency, sex by group, claimed REPRODUCED_CLEAN). The 3 by 2 table of counts is 23/11, 28/4 and 25/8. Row totals of 34, 32 and 33 match the printed group sizes. The uncorrected Pearson chi-square statistic is 3.671 with 2 degrees of freedom, giving p = 0.1595 (derived). The printed value p = .160 matches at three decimals. The three printed male percentages 67.6, 87.5 and 75.8 reproduce from the counts at one decimal (derived).

Check chk-2 (contingency, classification matrix, claimed REPRODUCED_CLEAN). The rows are 27/5/1 (SZ), 10/16/6 (ASD) and 10/10/14 (HC). Row totals of 33, 32 and 34 sum to 99 and match the printed group sizes. All nine printed percentages reproduce at one decimal (derived). The diagonal sensitivities 81.8, 50.0 and 41.2 match the text in Section 3.6.

Uncounted comparison (state participation). The Results text prints state-1 counts of 18 HC, 7 ASD and 4 SZ, and the Fig. 3 legend prints 43, 22 and 12 percent. The ASD and SZ values match 7 of 32 (21.9) and 4 of 33 (12.1), but 18 of 34 is 52.9 percent (derived) against the printed 43, and no integer count out of 34 rounds to 43. For state 3, the counts used for comparison were 33 of 34 HC, 29 of 32 ASD and 25 of 33 SZ; 97 matches, 90 matches 29 of 32 (90.6) only by truncation, and 73 corresponds to 24 of 33 (72.7) rather than 25 of 33 (75.8). These legend values were not counted as defects, for the reasons given in the falsification section.

Table 2 ANOVA degrees of freedom were not used as a check. The Methods state that Welch's ANOVAs were used, and Welch-adjusted second degrees of freedom are not equal to N minus k.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the state-participation comparison, which is reported as an uncounted observation. For state 1, the printed HC count of 18 gives 52.9 percent of 34 (derived). Treating 18 as the numerator, the only integer denominator in the range 30 to 60 whose rounded percentage equals 43 is 42 (derived: 18 of 42 is 42.9 percent). Because the legend percentages carry zero decimals, the rounding half-width is 0.5 percentage points, and the gap between 52.9 and 43 is about 9.9 points (derived).

For the counted checks, sensitivity is small. The sex chi-square p of 0.1595 sits 0.0005 from the printed .160, and every printed percentage in the sex row and the classification matrix lies inside its one-decimal rounding interval. The Methods exclusion (one ASD participant) is already reflected in the ASD denominator of 32 used by both counted checks.

## Falsification Checks & Alternative Explanations

The counted checks use the methods sentences "For sex, chi-square test was used." and the cross-validated discriminant-analysis sentence as their anchors. The uncorrected Pearson chi-square reproduces the printed p, so no alternative test variant is needed.

The state-participation mismatches were not counted as defects. The legend gives no denominator, so the percentages may rest on participants with usable state data rather than on the full group sizes; this cannot be tested from the printed text. The state-1 HC value of 43 against a recomputed 52.9 differs in a single digit, the SZ value of 73 corresponds to a count one lower than the comparison count, and the ASD value of 90 matches truncation. Each of these is consistent with a typographical or rounding-convention difference in a figure legend, so none supports a deterministic defect.

## Limitations & Scope of Verdict

The verdict covers the Table 1 sex comparison and the Table 3 classification matrix, using only numbers printed in the article text and tables of the cached JATS XML. The Fig. 3 legend percentages are reported as unresolved observations. Figure images were not read and no raw data or supplements were checked. The Table 2 cells were recovered from flattened XML text and were not used for kernel checks because the cell boundaries were ambiguous. Two items were examined and not counted. First, the head-motion p value: from the printed means and standard errors, the recomputed F is 3.68 with df (2, 96) and p = 0.029 (derived), against a printed p = .034; rounding of the inputs gives a p range of about 0.001 to 0.25 (derived), too wide to count. Second, the text gives 77 percent as the proportion of correctly identified participants within the HC cluster, while the printed counts give 14 of 21 = 66.7 percent (derived). The paper uses the term specificity for a quantity computed over the assigned cluster, so the definition used for the 77 percent figure is not clear, and the item was not counted. The Wilks lambda, chi-square and p values from the discriminant analysis were not recomputed because the degrees of freedom are not printed. The findings describe printed numbers only.
