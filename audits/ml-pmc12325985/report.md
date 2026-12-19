# Audit Report: PreMode predicts mode-of-action of missense variants by deep graph representation learning of protein sequence and structural context.

- Work ID: `ml-pmc12325985`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-025-62318-4`
- PMCID: `PMC12325985`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc12325985` (`jats_xml`): PMC JATS XML for PMC12325985, as cached in this bundle's checkout.

The paper presents PreMode, a graph-representation model that predicts whether a missense variant acts through gain of function (GoF) or loss of function (LoF). It curates a GoF/LoF dataset from several sources and a pathogenic/benign training and testing dataset. The precheck found two tables, six figures, and six supplement files. Table 1 lists the curated GoF and LoF variants by source; Table 2 lists the pathogenic and benign training and testing variants. No retraction, expression of concern, or public scrutiny notice was flagged, so no `prior_scrutiny` entry is required. The precheck listed five GitHub repository links. Those repositories were not fetched.

## Audited Claims & Verbatim Quotes

The quotes below were extracted from the cached JATS XML with `desk.py quote`.

- Table 1 footnote: "We removed the duplicated variants in Bayrak et al. that overlapped with other datasets."
- Results, GoF/LoF totals: "2043 gain- and 7889 loss-of-function missense variants in ~1300 genes."
- Table 1, GoF block: "GoF Bayrak et al. 45 765 a 2043 209 247 Clinical Knowledge Base 53 669 22 cBioportal cancer hotspots 50 199 27 Flanagan et al. 48 56 3 Kagawa et al. 49 45 1 Heyne et al. 37 309 10 LoF"
- Table 1, LoF block: "LoF Bayrak et al. 45 4571 a 7889 948 1189 Clinical Knowledge Base 53 1232 40 cBioportal cancer hotspots 50 1,506 248 Flanagan et al. 48 57 3 Kagawa et al. 49 7 1 Heyne et al. 37 516 7"
- Methods, training set: "We collected a total of 148,324 missense variants for training, including 51,494 benign variants from PrimateAI 18 and 32,350 non-overlapping benign variants from ClinVar 59 with at least one-star non-conflict submits that labeled as “benign” or “likely-benign”; 64,480 “pathogenic”"
- Results, testing set: "533 pathogenic missense variants in cancer hotspots from cBioportal ,, , and same number of benign variants in the same genes randomly selected from common variants in primates."
- Discussion: "We selected 17 genes with sufficient deep mutation scan data or labeled gain/loss-of-function missense variants for model development and evaluation."

## Deterministic Forensic Verification

Three checks were sealed. Each is a `supplement_conservation` check in `denominator_conservation` mode, testing whether printed subgroup counts sum to a printed total, with declared missing or excluded set to 0.

- chk-1, GoF variants: source counts 765, 669, 199, 56, 45 and 309 sum to 2043, the printed GoF total. Raw gap 0. Verdict REPRODUCED_CLEAN.
- chk-2, LoF variants: source counts 4571, 1232, 1506, 57, 7 and 516 sum to 7889, the printed LoF total. Raw gap 0. Verdict REPRODUCED_CLEAN.
- chk-3, training set: pathogenic 64,480, benign PrimateAI 51,494 and benign ClinVar 32,350 sum to 148,324, the total stated in the Methods. Raw gap 0. Verdict REPRODUCED_CLEAN.

The three checks are the substantive checks. Each reconciles a printed total with its printed parts, and each could have failed. The partition basis differs by check. For chk-3 the Methods states that the benign ClinVar set is non-overlapping. For chk-1 and chk-2 the paper states only that Bayrak et al. duplicates were removed. The exact match of each sum to the printed total is consistent with additive source counts, but the paper does not state that the other sources were deduplicated against each other. The partition assumption is therefore recorded as a basis for each check and is not an independent finding.

Rows run and sealed: the three count sums were computed and sealed. The two Table 1 gene columns were not run as conservation checks, because a gene can appear in more than one source. Their per-source sums exceed the printed unique-gene totals: GoF 209 + 22 + 27 + 3 + 1 + 10 = 272 against a printed 247, and LoF 948 + 40 + 248 + 3 + 1 + 7 = 1247 against a printed 1189. A sum above the total is expected for overlapping categories and is not a finding. Table 2 gene counts, 3703 and 13,748, were not summed, because the paper prints no total for them and they overlap across datasets.

Table 2 testing rows print 533 pathogenic and 533 benign variants. The text states that the benign set matches the pathogenic count. No total is printed, so there is no sum to reconcile and no check was sealed.

Derived values are sums and differences of printed counts, computed in Python. No values were read from figure images. The model AUC values are displayed in figures and were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check failed, so there is no counterfactual count to report. For a denominator check, a row flags whenever the printed subgroup counts differ from the printed total by any nonzero amount. Each sealed check returned a gap of 0, so none would flag under the current printed values. No sensitivity threshold is asserted for any row. Under the alternative of using the Table 1 gene columns as partitions, the GoF per-source sum would exceed the printed unique-gene total by 25 and the LoF sum by 58; that alternative is rejected because genes overlap across sources, so these differences are not treated as evidence of a count error.

## Falsification Checks & Alternative Explanations

Benign alternatives were considered for each sealed check. For the GoF and LoF sums, the alternative that some sources were deduplicated against each other would change the subgroup counts, and the paper does not describe such a step. The exact match of each sum to the printed total is the evidence against a hidden overlap adjustment, because any unreported adjustment would have to reproduce the printed total exactly. For the training total, the Methods already states that the ClinVar benign set does not overlap, so no alternative denominator applies.

Whole-row duplication was checked by inspection. The GoF and LoF blocks of Table 1 have different values in every row. The testing rows of Table 2 differ from the training rows. No cloned tuple was found, so no duplication finding is raised.

The Discussion refers to 17 selected genes. The GoF/LoF evaluation section uses nine genes, which it lists by name. The cited passages do not state how the 17 relate to the nine, so this is recorded as a text-level observation and is not counted.

The Figure 5 legend gives 13704 benign variants from "the same set of genes." The text gives 83,844 benign training variants in 13,748 genes. These are different sets as described, so the two numbers were not compared.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the three sealed count sums: the GoF total, the LoF total, and the training total. It does not assess the AUC values, the transfer-learning comparisons, the baseline comparisons, the structural or energy analyses, the funNCion and LoGoFunc comparisons, or the DMS results. The figure values were not digitised, and no values were read from figures. The six supplement files were not present in the cache and were not audited. The paper's model code and per-gene splits were not available to the audit, so no re-execution was attempted. The verdict is about the printed counts and their internal consistency only. It is not a verdict on the model's accuracy, on the labelling of the sources, or on the biological interpretation of the predicted GoF and LoF regions.
