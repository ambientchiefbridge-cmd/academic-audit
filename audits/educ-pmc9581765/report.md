# Audit Report: Using sentiment analysis to evaluate qualitative students' responses

- Work ID: `educ-pmc9581765`
- Track: `education-policy`
- DOI: `10.1007/s10639-022-11349-1`
- PMCID: `PMC9581765`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc9581765` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9581765&retmode=xml` (SHA-256: `52d246967bacc2bfbadec147bd0878ac5e2657e761aca2bd4ea33229d46c323d`)

The paper (Dake and Gyimah, 2023) applies four supervised classifiers (Naive Bayes, SVM, J48 decision tree and Random Forest, run in Weka) to open-ended course feedback. The paper reports 280 Google Forms responses from one Level 100 course. After 48 responses with unidentified characters were removed, 232 instances were used to build the model. Cross-validation accuracy is reported at 10 and 5 folds (Table 2), per-class precision, recall, F-measure and ROC values at both fold counts (Tables 3 and 4), and predictions for 31 new comments (Table 5). The full text was cached as JATS XML and read in full, including all five tables and their captions. No supplement is present.

## Audited Claims & Verbatim Quotes

Claims were taken from the abstract, Research questions 1 to 3, the discussion and the conclusions. Each checked claim is tied to its own quotation in the bundle's `proof.json`.

1. Results text: the test predictions "show 92% accurate detections from the 31 test data supplied". Checked as a share of 31. Sealed as `chk-grim-92pct-n31`.
2. Table 2, random forest column, 5-fold row: 62.01%, against 232 instances used for model construction. Sealed as `chk-grim-rf5fold-62-01-n232`.
3. Literature review and discussion, the same study (Duwairi and Qarqaz, 2014): SVM accuracy given as 75.25% in one passage and 72.25% in the other. Sealed as `chk-claim-duwairi-svm-accuracy`.
4. Abstract and conclusions: SVM accuracy of 63.79%, matching Table 2 (10-fold). Reproduces as 148 of 232 and is recorded as explained in the inventory.

## Deterministic Forensic Verification

Rows checked: 10 (eight GRIM rows, the 92% GRIM row and the matched comparison). Passed: 7. Failed and sealed: 3. The passing rows were checked by a script that applies the same GRIM and matched rules; they are not sealed.

- GRIM on the eight accuracy cells of Table 2 at n = 232: seven pass (SVM 10-fold 63.79%, J48 10-fold 57.76%, NB 10-fold 57.76%, RF 10-fold 63.79%, SVM 5-fold 62.93%, J48 5-fold 61.21%, NB 5-fold 58.19%). The RF 5-fold cell (62.01%) fails and is sealed.
- GRIM on the 92% of 31 test instances (Results). Fails and is sealed.
- Claim consistency, matched: SVM accuracy for the same cited study, 75.25% against 72.25%. Fails and is sealed.
- Counts reconciled by hand, not sealed as kernel checks: 280 minus 48 equals 232; the Figure 6 class counts 35, 140 and 57 sum to 232; Table 5 lists 31 rows.
- Recall against accuracy, by hand: Weka reports weighted recall equal to the proportion correct. Seven of eight rows in Tables 2 to 4 agree at three decimals. The RF 5-fold recall printed as 0.621 does not agree with 62.01%, which rounds to 0.620.

Each sealed check uses the printed values only. Derived values are marked as derived in the counterfactual summaries.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The 92% figure. 92% of 31 is 28.52 (derived). Whole counts of 28 and 29 give 90.32% and 93.55% (derived). Neither rounds to 92% at zero decimals, so no count out of 31 reproduces the printed figure. A count of 28 or 29 correct would be the nearest fit; the paper prints no correct count. Smaller bases (for example 12 of 13, or 23 of 25) would reproduce 92%, but the paper states the base as the 31 test data supplied.

The RF 5-fold cell. 62.01% of 232 lies between 143 (61.64%) and 144 (62.07%), both derived. No whole count gives 62.01% at two decimals. The nearest reproducible value, 144 of 232 = 62.07%, is the value that agrees with the printed recall of 0.621 when rounded to three decimals. Denominators from 200 to 280 that would give 62.01% are 229 and 279 only (derived); both conflict with printed counts in the text.

The duplicated SVM value. The gap between the two printed values for the same study is 3.00 percentage points (derived). The tolerance from two half-units at two decimals is 0.01.

Ranking effect. The SVM remains the highest accuracy in Table 2 under both fold counts for any RF 5-fold value at or below 62.93%, which covers the reproducible value 62.07%. The ranking under the printed 10-fold values is unchanged. The reported headline, that SVM gives the highest accuracy at 10 folds, does not depend on the RF 5-fold cell.

Headline impact. The abstract's result, SVM accuracy of 63.79% at 10 folds, reproduces as 148 of 232 and stays the highest in Table 2. The 92% figure answers research question 3 and appears in the conclusions; the nearest possible shares of 31 (90.32% or 93.55%) would leave the description of high accuracy unchanged. The impact is recorded as does_not_affect_headline for all three findings.

Values printed: every percentage and count above. Values derived: the fractions, nearest-count figures and the gap. Values read off a figure image: none. The figure files were not examined.

## Falsification Checks & Alternative Explanations

- A smaller base for the 92% figure was tested (12 of 13, 23 of 25, 24 of 26 all give 92%). The paper states the base as the 31 test data supplied and prints 31 prediction rows. No exclusion is stated, so the smaller base is not adopted.
- A different denominator for the RF 5-fold cell was tested (229 and 279 are the only denominators from 200 to 280 that give 62.01%). 229 conflicts with the 232 instances stated for model construction. 279 conflicts with 280 minus 48.
- A different experiment for the duplicated SVM value was considered. The paper names no different fold count, subset or preprocessing for either passage.
- The two passages describe the Duwairi and Qarqaz dataset differently (review polarity in one, students' feedback in the other). The matched check uses the cited dataset as both passages name it. The description difference is noted here and is not resolved by this audit.
- Tables 3 and 4 were not used to seal any claim, because their per-class counts are not printed and their weighted precision and F-measure cannot be recomputed.
- Directional claim: the paper says J48, NB and RF performed significantly better with 5-fold cross-validation. Table 2 shows RF falling from 63.79% to 62.01%. No significance test is named, and no kernel mode covers a directional claim. No kernel mode applies; reported as an observation.
- Gottipati et al. (2017) F-Score of 83.5% against precision 80.1% and recall 86.4%. The harmonic mean of the printed values is 83.13%. Averaged F-measures are not a function of averaged precision and recall, and the averaging scheme is not stated. No kernel mode applies; reported as an observation.
- The 85% male share has no printed count. Not testable.
- Table 5 accuracy: the paper prints predicted labels only. Without true labels the correct count cannot be recomputed. The 92% claim is tested only as a share of 31, which is the sealed check.

## Limitations & Scope of Verdict

This audit covers the cached JATS XML of the paper, its tables and the prose. It does not cover the figure images (Figures 1 to 11, including the Weka screenshots), the underlying course data, or the Weka run files, none of which are available in the cached source. Supplementary material is not present. The audit does not address whether the classifiers are well chosen for the question, whether the labels were assigned reliably, or whether the results generalise beyond the one course described.

The verdict is FINDING_CONFIRMED on three sealed kernel checks. Two concern printed accuracy values that cannot be produced from the stated counts. One concerns two different printed values for one cited study. No finding depends on a figure image or on a value outside the paper. The remaining items are listed in the inventory as untested or inconclusive, each with its reason. They are reported as observations and carry no kernel result.
