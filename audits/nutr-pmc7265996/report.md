# Audit of PMC7265996: cadmium, smoking and blood DNA methylation in the Strong Heart Study

## Target Work & Canonical Source Anchors

This audit covers the epigenome-wide association study of urinary cadmium (Cd) and self-reported smoking with blood DNA methylation (DNAm) in 2,325 adults from the Strong Heart Study, published in Environmental Health Perspectives (DOI 10.1289/EHP6345; PubMed Central PMC7265996). The canonical source is the JATS XML recorded in source_snapshot.json under the id pmc_pmc7265996, and every quotation in this bundle was matched against that XML. The supplemental Excel tables and figures were not available in the cache, so no value in this report depends on them. Values are marked as printed (taken from the text or a table), derived (computed here from printed values), or read from a figure image (none used).

The paper reports 6 Cd-associated CpGs, 288 current-smoking and 17 former-smoking CpGs, and 77 pack-year CpGs at a false discovery rate of 0.05, followed by enrichment analysis, a protein interaction network, and a product-of-coefficients mediation analysis of the smoking effect through Cd.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 subgroup counts and their agreement with the overall N, the sample flow from 2,351 participants with sufficient blood to the analysed 2,325, and the reported smoking-status percentages. The Table 1 splits are age (669, 1,246, 410), sex (964, 1,361), smoking status (684 never, 748 former, 893 current), study center (312, 981, 1,032), obesity (1,238 and 1,087), and eGFR (76 and 2,249).

The methods state: "Sufficient blood was available for DNAm analysis in 2,351 participants. After laboratory analyses, we removed data from 18 individuals without classical bimodal distribution in DNAm levels and from 8 individuals with low median intensity levels, leaving a total of 2,325 participants for this study." The Table 1 overall row reads "Overall 2,325 0.97 (0.62, 1.50) 32.2 38.4 4 (0, 18)". The results state: "The prevalence of current and former smokers was 38.4% and 32.2%, respectively."

## Deterministic Forensic Verification

Seven rows were run through the kernel and all seven were sealed as REPRODUCED_CLEAN. Six are denominator conservation checks, one for each Table 1 split. Each split is treated as mutually exclusive, and each sums to the overall N of 2,325. Age sums to 2,325 (derived: 669 + 1,246 + 410), sex to 2,325 (964 + 1,361), smoking status to 2,325 (684 + 748 + 893), center to 2,325 (312 + 981 + 1,032), obesity to 2,325 (1,238 + 1,087), and eGFR to 2,325 (76 + 2,249). Every sibling split was run, and none failed. The seventh row is the flow check, 2,325 + 18 + 8 = 2,351 (derived), which reconciles the printed sample flow.

The printed overall percentages reproduce from the counts. Former smokers are 748 of 2,325, or 32.17 percent (derived), which rounds to the printed 32.2. Current smokers are 893 of 2,325, or 38.41 percent (derived), which rounds to the printed 38.4. The age, sex, smoking and center blocks reproduce as shares of the 748 former and 893 current smokers. For age, the shares 47.3, 32.6 and 20.1 of 748 give counts of 354, 244 and 150 (derived), which sum to 748. The eGFR block reproduces in a different basis, as shares within each eGFR row (25 of 76 is 32.89 percent, derived).

Rows run: 7. Rows sealed: 7. Rows near a threshold: the minimum total effect in the text (-13.19) sits at the edge of the rounding bounds of the printed -13.18 in Table 4 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

The denominator checks are not sensitive to any exclusion, because no exclusion is declared for a Table 1 split and each split reproduces exactly. The flow check depends on the printed removals of 18 and 8. If either removal were misprinted, the 2,325 would not reconcile, so the check does test the flow arithmetic.

Benjamini-Hochberg adjusted p-values were tested as a derived arithmetic check and not sealed. For the top 25 current-smoking DMPs in Table 3, the printed FDR values equal the nominal p times m divided by rank, with m = 790,026 (the analysed CpG count, printed). All 25 rows reproduce within the printed rounding (derived). This is consistent with the stated family, but a kernel check needs the full family of tested CpGs, which is not in the cache.

Mediation arithmetic was tested as a derived check. For each Table 4 row, the mediated effect equals the Cd coefficient times the printed mediator coefficient of 0.38 (derived), and the percentage attributable equals the mediated effect over the total effect (derived). All six rows reproduce within rounding bounds. For example, -2.32 times 0.38 is -0.88 (derived), and -0.88 over -6.72 is 13.1 percent (derived).

## Falsification Checks & Alternative Explanations

Several discrepancies were seen and not counted, because they are single-cell text errors, printed truncation, or depend on an undisclosed overlap. (1) The text states that one of the top 25 current-smoking DMPs is annotated to PRSS23. Table 3 lists two (cg14391737 and cg00475490), which is a single-cell text count that the table contradicts, so it is not a finding. (2) Table 2 gives FDR values of 0.004 and 0.02 for ranks 4 and 5, where the derived values are 0.00476 and 0.0253. This is a printed-truncation pattern, not counted. (3) The network is described as 271 nodes, but 4 Cd nodes, 113 smoking nodes and 159 DNAm nodes sum to 276 (derived). An overlap of 5 nodes between the lists would reconcile the figures, and the paper does not state whether such overlap exists, so this is not counted. (4) The abstract gives an age range of 45 to 74 years, while the methods give 45 to 75 years. This is a text inconsistency and is not a numerical check. (5) Table 2 labels the coefficients as odds ratios, although the models are linear regressions on logit-transformed DNAm. The label is not checked here.

Alternative explanations for the clean results are limited by what the text shows. The denominator checks would not detect a split that was subset from a larger sample without disclosure, because the subset itself would still sum to its printed total. The flow check would not detect a removal that was not printed. These limits are recorded rather than resolved.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, and it covers only the Table 1 count reconciliations and the sample flow. It does not verify the EWAS regression coefficients, the FDR sets, the enrichment analyses, the protein network, the mediation models, or the supplemental Excel tables, none of which could be recomputed from the cache. The derived checks on Tables 2, 3 and 4 are reported as observations, not as sealed checks. The verdict also does not assess the causal interpretation of the mediation analysis, which the paper itself describes as resting on strong assumptions.

![Mechanism of the Table 1 reconciliation](diagrams/mechanism.svg)
