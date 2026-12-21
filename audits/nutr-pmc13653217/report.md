# Audit report: nutr-pmc13653217

## Target Work & Canonical Source Anchors

This audit examines McKay et al. (2026), "Genomic and transcriptomic correlates of deep prostate-specific antigen response in patients with metastatic androgen pathway modulation-sensitive prostate cancer," published in The Oncologist (DOI: 10.1093/oncolo/oyag368, PMCID: PMC13653217, PMID: 42752828). The manuscript was received 2026-05-10, accepted 2026-09-13 (126-day turnaround), and published online 2026-09-17 under a CC-BY-4.0 license.

The canonical source is the NCBI PMC E-utilities JATS full-text XML (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13653217&retmode=xml`), retrieved at 2026-12-21T04:25:12Z (2026-12-20 22:25:12 CST, America/Chicago). The cached 125,398-byte XML file has SHA-256 `b98ec2a4bb1818410df74329f23aecf89eb4511c89623207edc0adcdb86fef9e`.

Author contributor entries were inspected directly in JATS XML. All nine listed contributors carry `contrib-type="author"`, and no handling editor element appears in the XML (`editors: []`). Five authors report employment and stock at Tempus AI, Inc., and the corresponding author and senior author disclose consulting or institutional research relationships with Tempus alongside other firms in the Conflicts of interest section.

This work was selected by priority-weighted sampling (`priority_score: 37.69`) because `priority_profile.json` links it to prior confirmed findings in the same journal, The Oncologist (`clin-pmc13157340` and `clin-pmc6656521`), and under the same funder, NCI NIH HHS (`appl-pmc5358512`, `appl-pmc7850547`, `appl-pmc9140236`, `clin-pmc13157340`, `clin-pmc6656521`, `prec-pmc10954546`, and `psyc-pmc8939766`). Four of those linked audits (`clin-pmc13157340`, `clin-pmc6656521`, `appl-pmc7850547`, and `appl-pmc9140236`) recorded `CONTINGENCY_MARGIN_IMPOSSIBILITY`. That same discrepancy class appears in Table 2 of this paper.

## Audited Claims & Verbatim Quotes

Primary finding (`chk-1`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Table 2 (`oyag368-T2`), column header `PSA-low Median (Q1, Q3) or N (%) (N = 240)` versus `PSA-high Median (Q1, Q3) or N (%) (n = 285)`:

> Race .5 White 165 (58) 135 (52) Asian 39 (14) 38 (16) Black/African American 6 (2.1) 4 (1.7) Other race 23 (8.1) 16 (6.7) Unknown 52 57

The Results section repeats the percentage for White individuals in PSA-low:

> The majority of patients were white (58% PSA-High, 52% PSA-Low), and most had metastatic diagnosis at first inclusion (92% PSA-High, 89% PSA-Low).

Five comparator Table 2 distributions were anchored and verified from the same JATS XML element (`oyag368-T2`): first-line systemic therapy (`chk-2`), ethnicity (`chk-3`), bone metastases (`chk-4`), lymph node metastases (`chk-5`), and liver metastases (`chk-6`). All quotes were validated verbatim against the SHA-256-pinned XML using XPath normalization.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py:verify_contingency` on `chk-1` (`[[165, 135], [39, 38], [6, 4], [23, 16], [52, 57]]`, reported column totals `[285, 240]`, stated subject count `525`, reported `P = .5`) returns `CONTINGENCY_MARGIN_IMPOSSIBILITY` with four simultaneous anomalies:

1. Column total mismatch in PSA-low: `135 + 38 + 4 + 16 + 57 = 250`, exceeding the stated `N = 240` by 10. In PSA-high, `165 + 39 + 6 + 23 + 52 = 285`, matching exactly.
2. Percentage mismatch for White in PSA-low: `135 / 240 = 56.25%` (rounds to 56%), not the printed `52%` (+4.25 percentage-point gap). Dividing by the printed column sum gives `135 / 250 = 54.00%`, and dividing by the known-only sum gives `135 / 193 = 69.95%`. All three other race percentages in PSA-low match denominator `N = 240`: Asian `38 / 240 = 15.83%` (16%), Black/African American `4 / 240 = 1.67%` (1.7%), and Other race `16 / 240 = 6.67%` (6.7%).
3. Contingency p-value mismatch: for the printed 5 x 2 table including Unknown, uncorrected Pearson chi-squared equals `2.6202` (`df = 4`, `p = 0.62324`), which rounds to `.6` rather than the printed `.5`.
4. Subject-count conservation violation: the printed Race grand total is `285 + 250 = 535`, exceeding the cohort size `N = 525` (`inflation_ratio = 1.019`).

All five comparator checks returned `REPRODUCED_CLEAN`:

- First-line systemic therapy (`chk-2`, 4 x 2): sums 285 and 240, all eight percentages match, Pearson chi-squared `3.9065`, `p = 0.27174` (printed `.3`).
- Ethnicity (`chk-3`, 3 x 2 including Unknown): sums 285 and 240, percentages match full-arm denominators (`187 / 285 = 65.6%`, `126 / 240 = 52.5%`, `16 / 285 = 5.6%`, `11 / 240 = 4.6%`), Pearson chi-squared `11.4247`, `p = 0.00330` (printed `.003`).
- Bone metastases (`chk-4`, 2 x 2): `161 / 285 = 56.49%` (56%), `100 / 240 = 41.67%` (42%), uncorrected chi-squared `p = 0.00071`, Yates `p = 0.00098`, Fisher exact `p = 0.00086` (printed `<.001`).
- Lymph node metastases (`chk-5`, 2 x 2): `100 / 285 = 35.09%` (35%), `81 / 240 = 33.75%` (34%), Fisher exact `p = 0.78248`, Yates `p = 0.81880` (printed `.8`).
- Liver metastases (`chk-6`, 2 x 2): `6 / 285 = 2.11%` (2.1%), `2 / 240 = 0.83%` (0.8%), Fisher exact `p = 0.29983` (printed `.3`).

Additional non-kernel screening inspected log-scale confidence-interval symmetry for all 16 reported odds ratios and hazard ratios (all `d_lo / d_hi` ratios between `0.907` and `1.030`), Table 3 quartile ordering, and spinbot/paraphrase tells (0 found).

## Counterfactual Mechanism & Sensitivity Analysis

As shown in `diagrams/mechanism.svg`, changing a single printed digit in the PSA-low White cell from `135` to `125` resolves all four anomalies at once. With `White = 125`, the PSA-low column sums to `125 + 38 + 4 + 16 + 57 = 240`, the grand total sums to `525`, the percentage becomes `125 / 240 = 52.083%` (rounding to `52%`, matching both Table 2 and Results text), and the 5 x 2 uncorrected Pearson chi-squared equals `3.5852` (`df = 4`, `p = 0.46504`), which rounds to `.5`.

An alternative single-cell adjustment reducing `Unknown` from `57` to `47` restores the column sum to `240` and grand total to `525`, but it leaves `135 / 240 = 56.25%` (inconsistent with `52%` in both Table 2 and prose) and produces a 5 x 2 chi-squared `p = 0.89859` (inconsistent with `.5`). The simultaneous match of margin sum, percentage, prose text, and chi-squared p-value isolates `135` versus `125` as a single-digit discrepancy consistent with a transcription error during table entry or typesetting.

A methodological observation also emerged from `chk-3` (Ethnicity). The printed bolded `P = .003` matches the 3 x 2 test including `Unknown` (`p = 0.00330`). Restricting the comparison to known ethnicity (`[[187, 126], [16, 11]]`) yields two-sided Fisher exact `p = 1.000` and uncorrected chi-squared `p = 0.96067`. The statistical significance reflects differential missingness (`Unknown`: `103 / 240 = 42.9%` in PSA-low versus `82 / 285 = 28.8%` in PSA-high; Fisher exact `p = 0.00094`). Similarly, Table 2 reports percentages using full-arm denominators for Race, Ethnicity, and First-line therapy, while switching to known-only denominators (`267` and `226`) for Time from primary diagnosis to initial metastatic diagnosis.

## Falsification Checks & Alternative Explanations

All Table 2 footnotes and surrounding Results prose were checked for explanations of overlapping categories or alternate denominators. Table 2 footnotes define only the PSA cutpoint, hypothesis tests, bolding, abbreviations, and baseline PSA timing. No footnote indicates multiracial overlap, duplicate rows, or post-hoc exclusion. Unknown race is already printed as its own row (`52` and `57`).

Two ClinicalTrials.gov identifiers cached during precheck (`NCT05241860`, A-DREAM; `NCT06592924`, TRIPLE-SWITCH) were inspected and excluded as trial-registration comparators because the manuscript cites them solely as external ongoing prospective trials illustrating response-adaptive design, not as registrations of this retrospective Tempus Lens cohort.

Known-only testing for Race was also evaluated. On the 4 x 2 table excluding Unknown, printed `White = 135` gives `p = 0.82020`, and counterfactual `White = 125` gives `p = 0.75438`. Neither rounds to `.5`, confirming that the authors included Unknown as a category in both Race and Ethnicity chi-squared tests, matching `Ethnicity` (`p = 0.00330` rounds to `.003`).

## Limitations & Scope of Verdict

This finding is limited to baseline demographic reporting in Table 2 (`oyag368-T2`) and the matching `"52% PSA-Low"` sentence in Results. It does not affect the genomic alteration models, RNA expression tests, quanTIseq comparisons, or 6-month landmark overall survival estimates, and it does not reverse the paper's prognostic conclusions.

No patient-level records or supplementary tables (`Table S1` through `Table S4`) are publicly deposited; the Data availability statement notes restricted access through Tempus AI, Inc. under data use agreements. Consequently, multivariable logistic regression models, Cox proportional hazards models, and raw RNA-seq differential expression analyses could not be re-executed. This report describes only observable numerical and text outputs and makes no claim regarding author intent.

## License & AI-Assistance Disclosure

The audit record (`report.md`, `proof.json`, `source_snapshot.json`, and `diagrams/mechanism.svg`) is released under CC0-1.0. Verification and reproduction scripts in the repository are licensed under Apache-2.0.

This audit was drafted and verified with AI assistance using model identifier `antigravity-hourly`, executing deterministic Python checks from the repository kernel (`tools/forensics/stat_consistency.py`) and verifying verbatim anchors against the SHA-256-pinned NCBI PMC JATS XML.
