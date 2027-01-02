# Audit Report: Machine learning based clinical decision tool to predict acute kidney injury and survival in therapeutic hypothermia treated neonates.

- Work ID: `ml-pmc12089479`
- Track: `ml-compbio`
- DOI: `10.1038/s41598-025-01141-9` (as printed in the article's supplementary-information note)
- PMCID: `PMC12089479`
- Journal: Scientific Reports, 2025

## Target Work & Canonical Source Anchors

- `pmc_pmc12089479` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12089479&retmode=xml` (SHA-256: `6664036461beee471f531a775f3bd0428d70906ed280343d5ad8094efb72be65`)

The study is a retrospective multinational machine learning analysis. It uses gestational age, birth weight, postnatal age and serum creatinine to classify therapeutic-hypothermia-treated neonates with neonatal encephalopathy into five outcome classes, and compares a hierarchical classifier with a single classifier. The JATS XML was read in full, including the abstract and all nine tables. The text reports 1149 treated neonates and 801 controls. The supplementary material, the nine figure images and the code repository were not retrieved. The figure-based values (including the 80.65% confusion-matrix cell in the Fig. 3 text) were therefore not checked. Precheck reported no p values or test statistics, so the nine printed tables were opened and read before any check was written.

## Audited Claims & Verbatim Quotes

The claims that print the same quantity in two places were compared:

- Results: "All ML classifiers performed with an overall accuracy score (across all labels) of 54%–65% except for XGBoost, which predicted an outcome with 73% accuracy".
- Table 2, AdaBoost row: "adjusting the weights of incorrectly classified instances 56 52", where 52 is the printed accuracy score.
- Discussion: "Although the overall accuracy of 73% may appear modest, it must be interpreted in the context of complex, multi-class clinical outcomes."
- Methods: "The model achieved an overall accuracy score of 75.1%."
- Table 3, hierarchical block: "Precision 0.757 0.828 0.508 0.685 0.708 Recall 0.798 0.671 0.625 0.619 0.712 F1 0.777 0.740 0.560 0.647 0.737".
- Methods definition: "F1 Score is the harmonic mean of precision and recall."

## Deterministic Forensic Verification

Three checks were sealed, and each is a discrepancy. The first compares the stated lower end of the accuracy range (54) with the AdaBoost value printed in Table 2 (52). For integer percentages the combined half-unit tolerance is 1.0, and the gap is 2, so the check fails. The second compares the Discussion's overall accuracy of 73% with the Methods' overall accuracy score of 75.1% for the final model. The combined half-unit tolerance is 0.55 and the gap is 2.1, so the check fails. The third recomputes the Class 5 F1 of the hierarchical approach from its printed precision (0.708) and recall (0.712). The harmonic mean is 0.7100, with a rounding box of 0.7095 to 0.7105. The printed F1 is 0.737, a gap of 0.027. The stem-metric kernel uses a tolerance of 0.008 and fails this row.

Ten F1 values in Table 3 were recomputed by hand. Five reproduce within half-unit rounding: hierarchical Classes 1 and 3, single Classes 1, 2 and 5. The Class 5 hierarchical value is the sealed failure. Four more differ from the harmonic mean by more than half-unit rounding but inside the kernel tolerance: hierarchical Class 2 (0.740 printed, 0.7413 computed, difference 0.0013), hierarchical Class 4 (0.647, 0.6503, 0.0033), single Class 3 (0.537, 0.5390, 0.0020) and single Class 4 (0.708, 0.7140, 0.0060). No kernel check fails these four, so they are not sealed.

Sums in the text and tables reconcile. Table 5 neonate counts sum to 1149, and observation counts sum to 5526. That total equals the Table 7 treated total (4099 + 699 + 519 + 209). Table 7's 8407 equals 5526 plus the 2881 control observations. These are count-only sums and were not used as substantive checks. The descriptive statistics in Table 8 have each mean and median inside its minimum and maximum. The Results' statement that single-classifier recall for the died-without-AKI class is about 12 points lower than the hierarchical value matches the printed values (0.625 minus 0.505 is 0.120). The abstract's 75.08% rounds to the Methods' 75.1%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the accuracy-range discrepancy, a lower end of 52 in the Results would reproduce Table 2. For the Discussion discrepancy, a value of 75.1 in the Discussion would reproduce the Methods. For the Class 5 F1, the printed 0.737 would need recall of about 0.7685 with precision held at 0.708, or precision of about 0.7638 with recall held at 0.712. Both are derived values and neither appears in the paper. The kernel's 0.008 tolerance is wider than half-unit rounding for three-decimal proportions, so the four inside-tolerance F1 differences above are listed here without being sealed.

## Falsification Checks & Alternative Explanations

For the range discrepancy, the alternative that the 54% refers to a subset omitting AdaBoost is contradicted by the sentence's wording, "All ML classifiers". No averaging or run difference is described for Table 2, and no per-run values are printed.

For the Discussion discrepancy, the alternative is that the 73% is the pre-optimisation XGBoost value, which the Results label that way. The Discussion sentence does not say that it refers to that earlier model. Its paragraph opens with "Although the present algorithm achieved 95% of AUC", and the paper gives the final model's overall accuracy as 75.08% (Abstract and Discussion) and 75.1% (Results and Methods). The sentence may therefore carry over the earlier value. The check is sealed. It does not affect the headline, because the Abstract, Results and Methods agree on the final accuracy.

For the Class 5 F1, the paper defines F1 as the harmonic mean of precision and recall, and it states no other averaging for Table 3. The stated definition is therefore the reference. The paper describes cross-validation that averages accuracy across test sets. Averaging over folds cannot produce this gap. The harmonic mean is a concave function, so the average of fold-level F1 values is never above the harmonic mean of the averaged precision and recall, and the printed 0.737 is above it. It is also above both the printed precision (0.708) and the printed recall (0.712). The four smaller differences go the other way (each printed F1 is below the harmonic mean), which fold averaging allows.

Other differences were read and not sealed. The text gives death-case ranges of 48% to 56% for the hierarchical model and 51% to 58% for the single classifier, citing Table 3. The hierarchical sentence is about the first classifier, which separates survival from death, and Table 3 prints no metrics for that step. The printed hierarchical values for Classes 3 and 4 run from 0.508 to 0.685. The single-classifier range fits Class 3 alone (0.505 to 0.578) but not Class 4 (0.708 to 0.718). The text prints percentages and the table prints proportions, and no kernel check converts units. The Methods state a gestational age inclusion threshold of 36 weeks or more, but Table 8 prints minimum gestational ages of 34 (treated) and 35 (control). The Ankara description explains a consultant decision for 34 to 35 week neonates, which may cover the treated minimum. Nothing explains the control minimum. No kernel tests a threshold against a printed minimum.

## Limitations & Scope of Verdict

The verdict rests on three sealed checks: two text-table comparisons and one F1 recomputation. It does not cover the figure images (including the AUC in Fig. 4, the calibration and confusion matrices, and the 80.65% cell), the supplementary material and its classifier tables, the code repository, the confusion matrix (not printed, so the Matthews correlation coefficients in Table 4 could not be recomputed), or the data, which the paper states are available on request and were not obtained. Table 7's title refers to neonates while its column header refers to observations; the counts match observations. The overall verdict is a finding based only on the sealed checks. The unsealed items are listed above with their reasons.
