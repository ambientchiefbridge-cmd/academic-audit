# Audit Report: Neuropathological Diagnoses and Clinical Correlates in Older Adults in Brazil

- Work ID: `psyc-pmc5369698`
- Track: `psych-behavior`
- Journal: PLoS Medicine (2017), PMC5369698, DOI 10.1371/journal.pmed.1002267

## Target Work & Canonical Source Anchors

- PubMed Central full-text XML for PMC5369698, as cached for this audit.

The study reports neuropathological and clinical data from 1,092 community-based autopsy cases in a Brazilian brain bank. Participants are grouped by Clinical Dementia Rating: CDR = 0 (n = 665), CDR = 0.5 (n = 123) and CDR of 1 or more (n = 304). The statistical content is in four tables: sociodemographics (Table 1), neuropathological lesion frequencies (Table 2), the ordinal-model points score (Table 3), and clinicopathological agreement (Table 4). The table text was read from the JATS XML, which keeps the printed cell values.

## Audited Claims & Verbatim Quotes

Table 2 is the main audited table. Its percentages use the printed column totals as denominators, and its p values come from the tests named in its footnote: "‡ Chi-square test; † Fisher’s exact test; § Data available for 347 participants". The Methods section states that "using chi-square or Fisher’s exact tests when variables were categorical". The Results text states that "all neuropathological lesions, except AGD, were associated with dementia (p < 0.001, except for CAA with p = 0.004)". The audit tests these statements against the printed counts.

Table 4 compares the clinical diagnosis (columns) with the neuropathological diagnosis (rows) in 287 participants with dementia. The Results text states that "the sensitivity of the clinical diagnosis for AD (pure AD plus AD with cerebrovascular disease) was 83%, the specificity was 47%, and the accuracy was 61%". The Methods define sensitivity as "the number of true positives divided by the number of true positives plus false negatives".

## Deterministic Forensic Verification

Eleven checks were run and sealed (ten contingency checks and one confusion-matrix check): eight discrepancies and three passes.

The largest discrepancy is in Table 4. The sensitivity of the clinical diagnosis for AD is printed as 82.8%. In the four neuropathological AD rows (totals 71, 29, 20 and 12, together 132), the clinical AD and AD+CVD cells are 40, 14, 16, 8, 11, 4, 5 and 5, together 103. That gives 103/132 = 78.0%. The same grouping reproduces the printed specificity (73/155 = 47.1%) and accuracy (176/287 = 61.3%), so the grouping is the one the authors used. The sealed check uses 103 true positives, 29 false negatives, 82 false positives (185 clinical AD or AD+CVD diagnoses minus 103) and 73 true negatives. These four counts are sums of printed Table 4 cells, not printed values. The six values for VaD and LBD also reproduce by hand (50/106, 126/181, 176/287, 7/38, 241/249 and 248/287). Every row and column total reconciles to 287, which is sealed as a pass.

Seven Table 2 rows contain percentages that do not reproduce to the printed precision when the column totals are used as denominators. CERAD neuritic plaque has three cells: 464/665 = 69.77 (printed 69.7), 110/665 = 16.54 (printed 16.6) and 126/304 = 41.45 (printed 41.5). Braak NFT stage has one: 5/123 = 4.07 (printed 4.0). Hippocampal sclerosis has one: 4/123 = 3.25 (printed 3.2). Lacunar infarcts has two: 20/123 = 16.26 (printed 16.4) and 77/304 = 25.33 (printed 25.6). Hyaline arteriolosclerosis has two: 58/665 = 8.72 (printed 8.8) and 14/123 = 11.38 (printed 11.5). Siderocalcinosis has three: 92/665 = 13.83 (printed 13.9), 23/123 = 18.70 (printed 18.9) and 74/304 = 24.34 (printed 24.4). Argyrophilic grain disease has two: 116/665 = 17.44 (printed 17.5) and 44/304 = 14.47 (printed 14.9).

The chi-square p values were checked where the 2 x 3 table could be formed from the printed counts. The CERAD chi-square reproduces as below .001 (recomputed value 7e-23). The cerebral amyloid angiopathy row gives chi-square(2) = 11.08 and p = 0.0039, which rounds to the printed 0.004.

Two Table 2 rows pass. All three cerebral amyloid angiopathy percentages reproduce, and so does the p value. All nine Lewy body disease percentages reproduce, and the column totals sum to 665, 123 and 304.

The leads from the pre-check number 17. Fourteen of them are the percentage cells listed above (3 + 1 + 1 + 2 + 2 + 3 + 2). The other three are the TDP-43 cells, 27 (9.0), 3 (18.8) and 9 (30.0). Table 2's footnote § states that data are available for 347 participants. The printed percentages reproduce with denominators 301, 16 and 30, which sum to 347 (27/301 = 8.97, 3/16 = 18.75, 9/30 = 30.0). The denominator 301 is not printed, so these cells are explained rather than sealed.

Rows not sealed. The Table 3 odds ratios each equal the geometric mean of their printed confidence limits, which is consistent. The NPC points in Table 3 are not reproducible from the printed odds ratios. No single linear scale maps 2.80 to 2 points, 4.57 to 3 and 10.88 to 7, and the paper states no scoring rule. The argyrophilic grain disease p value (printed 0.49) is unsealed because the row carries no test marker and the non-lesion counts are not printed: the chi-square p is 0.44 with the column totals as denominators and about 0.51 with the smaller denominators that the printed percentages imply. The Results percentages for the clinical diagnosis (45%, 20% and 17%) match the Table 4 column totals 128, 57 and 48 of 287. Table 1 prints percentages without counts, and some, such as hypertension 72.3% at CDR = 0.5, cannot come from the column n, so the row denominators are unstated and those cells were not sealed. The Table 1 p values were not checked because that table prints percentages and means without per-row counts. The abstract statistics, the figures and the supplementary tables were not examined.

Summary. Eleven checks were sealed: eight discrepancies and three passes. The AD sensitivity, lacunar infarcts, siderocalcinosis and argyrophilic grain disease checks are tier 2, and the other four discrepancies are tier 3. The AD sensitivity has the largest gap, 4.8 points. The largest gap in Table 2 is 0.43 points (argyrophilic grain disease, 14.9 printed against 14.47).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the AD sensitivity, other readings were tried. Footnote † lists only AD+VaD, AD+LBD and AD+other as the neuropathological group, without the pure AD row. Read literally, that gives 49/61 = 80.3%. Dropping the five undefined clinical diagnoses gives 103/127 = 81.1%. Neither gives 82.8%. The AD + VaD row alone gives 24/29 = 82.8%, which may be where the printed value came from.

A one-decimal percentage should lie within 0.05 of its exact value. The sealed Table 2 cells differ from their exact values by 0.05 to 0.43 points. Two explanations fit most of them. First, unstated missing data: 20/122 = 16.39 (printed 16.4), 77/301 = 25.58 (printed 25.6), 14/122 = 11.48 (printed 11.5), 23/122 = 18.85 (printed 18.9), 74/303 = 24.42 (printed 24.4) and 44/295 = 14.92 (printed 14.9). These denominators are not printed, and the paper declares missing lesion data only for TDP-43. Second, an adjustment so that a column adds to 100: the CERAD and Braak counts add up to the full column totals, so missing data cannot explain them, but the printed percentages in the affected columns sum to exactly 100.0. The hippocampal sclerosis cell (3.25 printed as 3.2) fits truncation.

## Falsification Checks & Alternative Explanations

The footnote § is the only missing-data statement in Table 2, and it applies only to the TDP-43 row. It therefore does not reach the seven sealed Table 2 rows, which use the column totals that the paper prints as denominators. Missing data in the four vascular and grain rows remains likely but unstated. Each sealed check records the footnote as checked and quotes it.

The non-lesion counts for the cerebral amyloid angiopathy row are derived as column totals minus the printed counts and are used only for its chi-square p value.

For Table 4, the footnote * says that seventeen participants lacked a clinical subtype. They are already outside the 287, so they do not change the sensitivity. The Braak NFT, hippocampal sclerosis and Lewy body rows use Fisher's exact test as their printed test, so only their percentages were sealed. The kernel does not compute Fisher's exact test for 3 x 3 tables, and the Fisher p values were not recomputed.

Alternative explanations for the small percentage gaps include rounding applied before division, a denominator that differs from the printed column total, or a typesetting error. The paper does not say which. The chi-square values that reproduce (CERAD, cerebral amyloid angiopathy) show that the counts and column totals are internally consistent for those rows.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the statistics stated in the text, read from the PMC XML. The raw autopsy and clinical data are available only to qualified researchers on request, so no statistic was recomputed from data. The supplementary tables S1 to S4 were not retrieved, and the Results text cites them for the ordinal and linear model estimates. Those estimates were not checked. The figures were not examined beyond their captions. The Table 1 p values were not checked, and the Fisher's exact p values were not recomputed.

The headline associations do not change. The abstract describes the clinical diagnosis as having high sensitivity to AD; at 78.0% it is still the highest of the three sensitivities in Table 4. The chi-square p values that reproduce support the claim that CERAD, Braak NFT stage, hyaline arteriolosclerosis, lacunar infarcts, siderocalcinosis and Lewy body disease are associated with dementia status at p < .001. The cerebral amyloid angiopathy result (p = 0.004) reproduces, and the argyrophilic grain disease result remains non-significant. The sealed discrepancies therefore do not affect the headline, and the top-level impact is recorded as does not affect the headline.
