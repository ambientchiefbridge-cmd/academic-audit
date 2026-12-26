# Audit Report: Open-source QSAR models for pKa prediction using multiple machine learning approaches.

- Work ID: `ml-pmc6749653`
- Track: `ml-compbio`
- DOI: `10.1186/s13321-019-0384-1`
- PMCID: `PMC6749653`
- Journal: Journal of cheminformatics

## Target Work & Canonical Source Anchors

The paper builds open-source pKa models from the DataWarrior pKa collection (7,912 chemicals, with experimental strongest acidic and basic values in water). After KNIME standardization, the acidic and basic datasets contain 3,260 and 3,680 QSAR-ready structures (Option 3). Three modelling families are compared: support vector machines with kNN classification (SVM), extreme gradient boosting (XGB) and deep neural networks (DNN). Table 6 gives the best test-set results. The paper also benchmarks two commercial predictors (ACD/Labs and ChemAxon) on the DataWarrior set and on a 8,904-chemical TSCA subset.

The canonical source is `pmc_pmc6749653` (`jats_xml`), retrieved from the NCBI efetch service for PMC6749653. Additional files 1 to 5 and the GitHub repositories named in the paper were not retrieved. Figures 1 to 9 are images and were not read; their numbers were not used.

## Audited Claims & Verbatim Quotes

The count and percentage layer was tested. The quoted passages that carry sealed checks are:

- Text, TSCA comparison: "ChemAxon predicted that 12% (1059/8094) of the TSCA chemicals would be non-ionizable", with the same paragraph stating "leaving 8904 chemicals for further analysis".
- Text, TSCA comparison: "ACD predicted that 45% (4030/8904) of the chemicals would be non-ionizable".
- Text, concordance paragraph: "76% (2457/3234) of the commonly predicted chemicals with acidic pKas were concordant" and "46% (1089/2366) of the commonly predicted chemicals with basic pKas were concordant".
- Table 8, row "pKa difference ≤ 2 units", In common columns (1534 and 1974), and Table 9, column "Predictions within 2 pKa units of the DataWarrior pKa values" (1543 and 1974).

## Deterministic Forensic Verification

Five rows were sealed, and further count rows were run by hand. Sealed rows: chk-1 (ChemAxon 12% with count 1,059 and denominator 8,094) and chk-7 (Table 8 against Table 9) fail; chk-4 (ACD/Labs 45% with 4,030 of 8,904), chk-5 (76% with 2,457 of 3,234) and chk-6 (46% with 1,089 of 2,366) reproduce.

chk-1, contingency kernel, reported-percentage mode. The printed count 1,059 divided by the printed denominator 8,094 gives 13.08% (derived), which does not round to the printed 12%. The percentage reproduces with the paper's own total of 8,904 instead: 1,059 / 8,904 = 11.89% (derived), which rounds to 12%. The kernel result is CONTINGENCY_MARGIN_IMPOSSIBILITY, a percentage mismatch. For a printed count and printed percentage, the denominator consistent with 12% at integer precision lies between 8,472 and 9,208 (derived from 1,059 / 0.125 and 1,059 / 0.115). The value 8,094 lies outside that range. This is a one-digit transposition of 8,904 (the digits 9 and 0 swapped). The benign alternative of a different denominator is contradicted by the paper's own statement of 8,904 chemicals, so the check is kept as a finding.

chk-7, claim_consistency kernel, matched mode. Table 8 gives 1,534 acidic chemicals that both tools predict within 2 pKa units of the DataWarrior value. Table 9 gives 1,543 for the same quantity. The basic counts in the same two places are identical (1,974 and 1,974), so the two columns use one definition. The gap is 9 chemicals (derived), and these are exact counts with no rounding.

chk-4 to chk-6, contingency kernel. ACD/Labs 4,030 / 8,904 = 45.26% (derived), printed 45%. Acidic concordance 2,457 / 3,234 = 75.97% (derived), printed 76%. Basic concordance 1,089 / 2,366 = 46.03% (derived), printed 46%. All three reproduce to the printed precision.

Rows run: five sealed as above, plus the hand checks below. Of the five sealed, two fail and three pass.

Hand checks that reproduce but were not sealed: the Table 7 non-ionizable shares (244 / 6,940 = 3.5%; 18 / 6,940 = 0.26%, printed 0.3%); the Table 7 partitions, which sum to 6,940 for both tools when the amphoteric counts are included (derived); the Table 11 applicability-domain shares (2,374 / 3,141 = 75.6%, printed 76%; 1,850 / 2,201 = 84.0%, printed 84%; 3,201 / 3,696 = 86.6%, printed 87%); and the Table 12 counts and pooled RMSE values (inside plus outside counts give 1,847 and 853, and pooled RMSE values of 3.82 and 2.17 match the printed values). These were not sealed because the paper prints no column complements for the kernel's margin form in Tables 7 and 11.

Cross-table model statistics agree at printed precision (derived by comparison): Table 6 SVM acidic 0.72 / 1.80 and basic 0.78 / 1.53 match Table 1; Table 6 XGB acidic 0.75 / 1.68 and basic 0.73 / 1.69 match Table 4 (0.754 / 1.679 and 0.728 / 1.694); Table 6 DNN acidic 0.80 / 1.51 and basic 0.77 / 1.57 match Table 5. The text's "RMSEs of 1.68 and 1.69" also match Table 4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the stated 12% would be reproduced by a denominator anywhere from 8,472 to 9,208 (derived), and 8,904 is the paper's own total. For chk-7, either table could hold the intended value: 1,534 and 1,543 differ by a swap of the last two digits, and the paper prints nothing that decides between them. The Table 9 overlap of 1,468 is below both.

The affected counts feed the descriptive overlap statistics only. The headline accuracy statistics in Tables 1, 4, 5 and 6 do not depend on Tables 8 and 9 or on the TSCA text percentage.

## Falsification Checks & Alternative Explanations

Benign alternative for chk-1: a different denominator. Rejected, because the printed count and the paper's own total of 8,904 reproduce the 12%, and 8,094 does not.

Benign alternative for chk-7: a different subset or definition in one table. The captions and notes give none, and the equal basic counts show the two columns are defined alike. The check is kept.

Benign alternative for chk-4 to chk-6: a different percentage basis. None applies; the printed counts reproduce the printed percentages at the paper's own denominators.

Unsealed rows, with reasons:
- Table 8 in-common rows. They sum to 2,189 (1,534 + 655) against 2,917 for acidic chemicals, and to 2,419 (1,974 + 445) against 3,557 for basic chemicals (derived). The paper does not state that the two rows make up the in-common total. If each row counts chemicals that both tools place in the same band, those placed within 2 units by one tool only are in neither row. The single-tool columns fit that reading: the basic columns imply 204 + 954 = 1,158 split chemicals against a gap of 1,138, and the acidic columns imply 330 + 488 = 818 against a gap of 728; the small excess can come from chemicals that only one tool predicted (derived).
- Option 1 counts. 2,960 + 3,158 = 6,118 (derived), against 6,188 total, which implies 70 amphoteric chemicals. The combined set of 4,897 implies 1,291 amphoteric chemicals (derived: 6,188 - 4,897). The paper prints no amphoteric count, so both implied values cannot hold. Not sealed: the paper's count layout is not a stated partition.
- Initial counts. 3,614 acidic and 4,298 basic pKa values sum to 7,912 (derived), the chemical total, although 1,659 chemicals are said to have both types. Whether the figures count chemicals or values is not stated.
- Bound claims. "Over 90%" of acidic chemicals (computed 89.5%, derived) and "over 97%" of basic chemicals (computed 96.7%, derived) are predicted by both tools. No kernel tests a bound.
- Approximate values. The text says "RMSEs as low as 1.50"; the lowest printed test RMSE in Table 5 is 1.51. The gap is 0.01, which equals two half-units at two decimals, so it is within rounding.
- Interpretive statement. The reduced acidic benchmark section says the three models "showed about the same performance", while Table 13 prints RMSE 2.42, 2.88 and 2.90. This is an interpretive statement and no kernel applies.

## Limitations & Scope of Verdict

The verdict covers printed counts and percentages only. The model statistics are summaries; predictions and the Additional files were not retrieved, so the model metrics cannot be recomputed and are listed as untested. The figures were not read. The two sealed failures are table and text arithmetic in the overlap and TSCA sections. They do not change the reported test-set accuracy, the choice of models, or the claims about the open-source release. The verdict is provisional under the finding rules and is limited to the arithmetic of the printed values.
