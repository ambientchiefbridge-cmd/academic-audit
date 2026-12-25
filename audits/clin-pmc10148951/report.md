# Audit Report: Caloric Restriction and DNA Methylation Pace of Aging (CALERIE, Nature Aging 2023)

## Target Work & Canonical Source Anchors

The target is a 2023 Nature Aging letter reporting a post hoc analysis of blood DNA methylation measures of biological aging in the CALERIE Phase 2 randomized trial of 25 percent caloric restriction. The source used is the PubMed Central JATS full text for the article, with the DOI 10.1038/s43587-022-00357-y and trial registration NCT00427193. The article's Table 1 reports baseline characteristics for the randomized arms (AL n = 75, CR n = 145) and for the analysis sample (AL n = 69, CR n = 128). An Author Correction dated 2023-05-09 (DOI 10.1038/s43587-023-00432-y, PMC10275750) was read. It corrects one author affiliation and does not mention Table 1 or any reported number. The supplementary tables were not retrieved.

![Mechanism diagram for the audit of this work](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The Table 1 note states the arm sizes and completer counts. The verbatim wording reads: "AL n = 75, of whom n = 71 completed the study; CR n = 145, of whom n = 118 completed the study". The BMI stratum row for the full sample reads "BMI stratum 22.0-24.9 kg m -2 37 (54%) 70 (48%) 25.0-27.9 kg m -2 38 (55%) 75 (52%)". The analysis-sample caption reads "AL n = 69, CR n = 128", and the analysis-sample BMI rows read "22.0-24.9 kg m -2 33 (48%) 60 (47%) 25.0-27.9 kg m -2 36 (52%) 68 (53%)". The Methods state: "Analysis included all participants with available DNAm data at trial baseline and at least one follow-up timepoint." The primary Results statement on pace of aging reads that CR treatment reduced DunedinPACE by the 12-month follow-up, with d = -0.29 (95% CI -0.45 to -0.13). The abstract gives the direction of the effect without a number.

## Deterministic Forensic Verification

Three contingency checks were run on the Table 1 percentages. The first two test the full-sample AL column against its randomized arm size of 75. The stratum with 37 participants printed as 54 percent gives 49.3 percent on 75, and the stratum with 38 participants printed as 55 percent gives 50.7 percent on 75. Both sealed checks return the margin-impossibility verdict. The third check tests the four analysis-sample BMI cells on their stated denominators of 69 and 128. All four reproduce within rounding, and the check is sealed as a clean result. The remaining Table 1 cells were reproduced by hand on the column N values and are listed as explained in the inventory, not as separate sealed checks. The DunedinPACE effect estimate and its confidence interval were checked only by hand, because the available kernels do not test standardized mean differences.

## Counterfactual Mechanism & Sensitivity Analysis

If the full-sample AL BMI percentages were computed on the analysis-sample denominator, they would read 54 and 55 percent. The counts 37 and 38 sum to 75, however, so the counts follow the randomized arm size while the percentages follow the analysis sample. The two printed percentages sum to 109 percent. The mechanism diagram shows that the counts and percentages come from different denominators. A reader who uses the counts gets 49 and 51 percent. A reader who uses the percentages gets an arm of 69 participants, which contradicts the counts. Neither reading makes the two strata consistent in one column.

The discrepancy is confined to two baseline descriptor cells. The primary outcome statistics, including the DunedinPACE effect sizes, do not depend on these cells, and no sealed check reaches them. The effect of the discrepancy on the headline finding is therefore recorded as none.

## Falsification Checks & Alternative Explanations

A missing-data rule could explain a different denominator. The Table 1 note states completer counts (AL 71, CR 118) but gives no missing-data rule for the BMI row, and the percentages do not reproduce on 71 either: 37 of 71 is 52 percent and 38 of 71 is 54 percent. A rounding convention could explain small gaps, but a 5 percentage point gap on a stratum of this size is outside rounding. A transcription error in the counts is possible; the counts sum correctly to 75 with the other AL stratum, which makes a single typo less likely than a denominator mismatch. The analysis-sample BMI rows reproduce exactly, which is consistent with the percentages having been computed on 69 for the analysis sample and carried into the full-sample column. The published correction does not address these cells. The authors may have an explanation in the supplementary tables, which were not retrieved, so this audit leaves that open.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 cells and the arithmetic of the primary effect statistics as far as the printed numbers allow. It does not test the DunedinPACE model, the clock algorithms, the instrumental-variable analysis, or the dose-response analysis, because the printed text gives no denominators or test statistics for them. The supplementary tables were not retrieved. The analysis used only printed values, so no individual-level trial data were available.
