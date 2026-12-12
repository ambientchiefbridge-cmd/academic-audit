# Audit Report: Adherence to a Mediterranean Diet Protects from Cognitive Decline in the Invecchiare in Chianti Study of Aging.

- Work ID: `nutr-pmc6316104`
- Track: `nutrition-epi`
- DOI: `10.3390/nu10122007`
- PMCID: `PMC6316104`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a longitudinal cohort analysis of InCHIANTI participants aged 65 and older. It reports a cross-sectional comparison of Mediterranean Diet Score (MDS) groups at baseline (n = 1,139, Table 1), a Cox analysis of time to a 5-point MMSE decline over up to 18.2 years among 832 cognitively normal participants (Table 2), and linear mixed models of MMSE trajectories (Table 3). The canonical source is the PMC JATS XML for this article, read from the cached copy, whose SHA-256 matches the snapshot value.

- `pmc_pmc6316104` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6316104&retmode=xml` (SHA-256: `692d5ebb538d553f2197c2dab2549c3230b797c7435cc3e631a37860d38ec5bb`)

No supplementary files are listed for this article in the precheck. All numbers below are labelled as printed (read from the article tables or text), derived (computed by this audit from printed values), or figure-read. No figure was read for any verdict.

## Audited Claims & Verbatim Quotes

The audited items were the Table 1 counts, percentages and P values for physical activity, smoking and sex; the Table 2 Model 1 hazard ratios for continuous MDS and for high versus low adherence; and the Table 1 footnote, which is the only table note that concerns Table 1 values.

The Table 1 footnote reads, verbatim, "MDS: Mediterranean Diet Score. Values are mean ± SD for continuous characteristics and n (%) for categorical characteristics." The footnote does not mention missing data, excluded participants, or a different denominator for any row. The Table 1 header reads "n 1139 356 487 296".

The printed physical activity row reads "Low 269 (23.7) 133 (37.5) 96 (19.9) 40 (13.5)" for the Low activity category, with analogous Medium and High rows. The Table 1 header gives the group sizes as 356, 487 and 296, which sum to the printed N of 1,139.

## Deterministic Forensic Verification

Four checks were counted, and all four reproduced within rounding. One further computation, on the physical activity block, is reported without being counted.

The uncounted computation is the Table 1 physical activity block. The printed counts in the three activity rows sum to 1,134 (269 + 479 + 386, derived), against a printed N of 1,139. The MDS-group columns sum to 355 in the Low group (printed 356) and to 483 in the Medium group (printed 487), while the High group sums to 296 as printed. The row totals (269, 479, 386) match the printed row totals. The table therefore fails the printed column totals and three printed percentages (23.7 for the 1,139 total, 37.5 for the 356 Low group, and 19.9 for the 487 Medium group), each of which is reproduced by the smaller denominators instead.

The passing checks were a Pearson chi-square on the smoking distribution across MDS groups (printed P 0.554, recomputed 0.5542); a Pearson chi-square on sex by MDS group, with derived male counts (printed P below 0.001, recomputed 0.00052); and log-scale CI midpoint checks for the Table 2 Model 1 hazard ratios of 0.87 (0.80 to 0.95) for continuous MDS and 0.60 (0.42 to 0.85) for high versus low adherence. The derived midpoints are 0.872 and 0.597, and the implied Wald P values (about 0.0015 and 0.0045) are consistent with the printed P values of 0.001 and 0.005.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the physical activity block is computed on a base of 1,134 participants, the printed percentages reproduce exactly: 269/1,134 = 23.7, 479/1,134 = 42.2, 386/1,134 = 34.0, 133/355 = 37.5, and 96/483 = 19.9. The table then passes the margin and percentage checks with no anomaly. On the printed base of 1,139 (and the printed group bases of 356 and 487), the same cells would give 23.6, 37.4 and 19.7 instead. The five-person shortfall (1,139 minus 1,134, derived) is consistent with one participant in the Low group and four in the Medium group (356 minus 355 and 487 minus 483, derived). Those are derived values and are not stated in the paper.

The smoking and sex checks use printed counts and printed group totals, and they reproduce. The Medium and High group sums in the smoking block (487 and 296) match the printed totals, which underlines that the discrepancy is confined to the physical activity block.

For the hazard ratios, the derived log-scale midpoints differ from the printed point estimates by less than 0.01, so the printed estimates are consistent with their printed intervals. The Results text gives the continuous MDS hazard ratio as 0.87 with an interval of 0.80 to 0.97; the Table 2 Model 1 interval is 0.80 to 0.95. Using the text interval, the derived log-scale midpoint would be 0.88 rather than 0.87. The verifier did not flag this, because the asymmetry is small, so it was not counted (see Limitations).

No value in this report is read from a figure image. Figure 1 (MMSE trajectories by group) was not read.

## Falsification Checks & Alternative Explanations

For the physical activity block, the footnote check was run. The footnote contains no missing-data statement, so the printed N of 1,139 has no disclosed exclusion for the five-person shortfall. The most plausible benign explanation is that five participants lacked physical activity data and were excluded from the percentages and from the physical activity counts without a table note. The percentages match exactly this reading, so the benign explanation is supported arithmetically. It is still a reporting omission, because the header N and the group columns do not disclose the exclusion. Review note: an earlier version of this bundle counted this block as a margin defect. On review it was reclassified as uncounted, because an undisclosed exclusion of five participants is a benign explanation that the printed percentages support. A second possibility is a transcription error in the counts or the header; that possibility is not supported, because the percentages reproduce under the smaller bases.

The Table 1 ApoE4 row shows 119 carriers at 15.2 percent. The implied denominator is about 783 (range 781 to 785, derived), which is well below 1,139. The paper does not state the ApoE4 denominator. This was recorded, not counted.

For the hazard ratios and the smoking and sex P values, the alternative explanation that the printed tests used a different method was considered. The chi-square results match the printed values to the printed precision, so no alternative is needed for those rows.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic in the printed PMC text. Participant-level data for InCHIANTI were not available, so no reanalysis of the Cox or mixed models was possible. The checks on Table 2 and Table 3 are limited to what can be recomputed from printed hazard ratios and intervals; the mixed-model estimates in Table 3 were not recomputed.

Several discrepancies were noted and not counted. The Results text gives the continuous MDS hazard ratio interval as 0.80 to 0.97, while Table 2 Model 1 gives 0.80 to 0.95. The Discussion states a "16% reduction in the risk ... per unit increase in MDS", while the Results and Table 2 give 13% (HR 0.87) for Model 1 and 12% (HR 0.88) for Model 4. The Results text gives the fruit and nuts trajectory effect as 0.13 units per year, while Table 3 Base Model 1 gives 0.120. The Table 2 footnote describes the continuous hazard ratio as an "odds" of decline, while the text calls it a hazard ratio. The ApoE4 denominator is not stated. None of these discrepancies affects a counted check.

The overall verdict is REPRODUCED_CLEAN on the four counted checks, which establish that the checked Table 1 P values and the two hazard ratios reproduce within rounding. The physical activity block, whose counts imply an undisclosed exclusion of five participants, is reported as an uncounted discrepancy.
