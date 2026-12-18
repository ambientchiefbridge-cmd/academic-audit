# Audit Report: Early initiation of prophylactic anticoagulation for prevention of coronavirus disease 2019 mortality in patients admitted to hospital in the United States: cohort study.

- Work ID: `nutr-pmc7876672`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.n311`
- PMCID: `PMC7876672`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record `pmc_pmc7876672`, fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7876672&retmode=xml` (SHA-256 `a04a471e4ee69ec58f7c295e53014e2571ac3d50e543bb6d5be076dcb4957e09`). The article reports a cohort of 4297 adults admitted to hospital with covid-19 in an integrated US health system, of whom 3627 received prophylactic anticoagulation within 24 hours of admission and 670 did not. The study used inverse probability of treatment weighting and Cox models for 30-day mortality, inpatient mortality and initiation of therapeutic anticoagulation. Published 2021-02-11 in BMJ.

This audit covers the printed arithmetic of the two unweighted descriptive tables (Table 1 and Table 2). The table captions anchor the checks: the Table 1 caption and the Table 2 caption each state the 4297-patient denominator.

## Audited Claims & Verbatim Quotes

The audited claims are the unweighted cell counts and printed percentages in Table 1 (personal, clinical, in-hospital and substance-use characteristics, with 12 categorical blocks) and Table 2 (laboratory findings, with 11 categorical blocks). Each block is a set of mutually exclusive categories with a printed "Missing" row or a complete category set. Each block's rows are quoted from the `table-wrap` elements with xpath `.//table-wrap[@id='tbl1']` and `.//table-wrap[@id='tbl2']`, and the column header quotation `No anticoagulation (n=670) Prophylactic anticoagulation (n=3627)` supplies the two column totals. Every count, total and percentage used by a check is bound to a printed cell in `input_bindings`.

The text states derived totals that were recomputed here. The abstract and results state that 3627 of 4297 patients (84.4%) received prophylactic anticoagulation, and that 622 deaths occurred within 30 days, of which 513 were in the anticoagulation group and 510 of the 622 were inpatient deaths. The Table 3 hazard ratios (0.73 for the inverse-probability-weighted 30-day comparison, 0.85 unweighted) and weighted cumulative incidences (14.3% and 18.7%) are the paper's primary outcome estimates.

## Deterministic Forensic Verification

Rows run: 23 contingency checks, one per categorical block (12 blocks in Table 1 and 11 blocks in Table 2). The blocks cover 86 categories and 172 printed percentages. Each check supplied the unweighted column totals 670 and 3627, the cell counts, and every printed percentage with its denominator and one-decimal precision. The kernel verified that the counts in each block sum to the printed column totals, and that every printed percentage reproduces from its count and column total within rounding.

Rows sealed: all 23. Every block passed. For the sibling variables, the age, race, census region, month of admission, Charlson index, alcohol, smoking, body mass index, oxygen saturation, pulse, systolic blood pressure, temperature and all eleven laboratory blocks each reconcile to 670 and 3627 with no failing sibling. The largest absolute difference between a printed percentage and its exact value is 0.0498 points, against a half-unit tolerance of 0.05 points.

Rows that sit near the threshold (absolute difference at or above 0.048 points; every one still falls inside the 0.05 half-unit tolerance):
- `chk-tbl1-region`: count 622 of 3627 gives 17.1492 percent; printed 17.1; absolute difference 0.0492 (tolerance 0.05).
- `chk-tbl1-smoking`: count 778 of 3627 gives 21.4502 percent; printed 21.5; absolute difference 0.0498 (tolerance 0.05).
- `chk-tbl2-glucose`: count 135 of 670 gives 20.1493 percent; printed 20.1; absolute difference 0.0493 (tolerance 0.05).
- `chk-tbl2-hdl`: count 202 of 670 gives 30.1493 percent; printed 30.1; absolute difference 0.0493 (tolerance 0.05).
- `chk-tbl2-tg`: count 133 of 670 gives 19.8507 percent; printed 19.9; absolute difference 0.0493 (tolerance 0.05).

Weighted columns were run for transparency and were not counted as substantive checks, because they are inverse-probability-weighted counts scaled by the constant factor k = 4297/8576 that the methods describe. Their sums differ from the printed weighted totals (2141 for no anticoagulation, 2156 for anticoagulation) by plus or minus one in 17 of the 23 blocks. If the printed weighted counts are integers rounded per cell, a sum of k rounded cells can differ from the true sum by at most k/2, and the printed total can differ by at most 0.5, so a difference of one lies inside that bound for every block. The weighted differences are therefore recorded here and not treated as findings.

Derived values computed for this audit and not printed in the paper: the unweighted 30-day mortality proportions are 513/3627 = 14.1% and 109/670 = 16.3%. These are crude proportions and do not reproduce the weighted cumulative incidences of 14.3% and 18.7%, which is expected under weighting and is not a discrepancy. The printed percentages in the text reproduce: 622/4297 = 14.5%, 3627/4297 = 84.4%, 510/622 = 82.0%, and 198/4297 = 4.6% for transfusion-requiring bleeding. The event counts reconcile: 513 + 109 = 622 and 418 + 92 = 510. The absolute risk difference of 4.4 points equals 18.7 minus 14.3 as printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is the denominator. A percentage in a categorical block reproduces only if its numerator is the printed count and its denominator is the printed column total for that arm. For the smoking "Missing" row in the anticoagulation arm, the printed count 778 of 3627 gives 21.4502 percent, which rounds to the printed 21.5. The counts that would also round to 21.5 are 778, 779, 780 and 781, so the printed percentage constrains the count to that range and the printed count 778 lies inside it. This is the only cell whose exact value sits within 0.0002 points of the rounding boundary, and it does not change under the printed count.

The sensitivity test checked whether an exclusion of the "Missing" rows would explain any printed percentage. For the alcohol "Low risk" row, excluding the 80 missing non-anticoagulated patients from the denominator gives 61.0 percent, not the printed 53.7 percent. Excluding the 351 missing anticoagulated patients gives 55.9 percent, not the printed 50.5 percent. The printed percentages therefore use the full column totals, which include the missing category.

Under the audit brief's tolerance rule, a row flags only when the derived and printed values differ by more than two half-units, which is 0.10 points at one decimal. No cell here differs from its exact value by more than 0.05 points, so no cell would flag under that rule, and the five near-threshold rows listed above stay inside the half-unit tolerance. The Table 3 hazard ratios cannot be recomputed from the printed counts because the models use inverse-probability weights, and the weighted numbers at risk are not printed.

## Falsification Checks & Alternative Explanations

The alternative explanations for the printed percentages were tested directly. First, a denominator that excludes missing values was tested on two rows and does not reproduce the printed values, as stated above. Second, the weighted totals were not used as denominators for any unweighted cell, because the unweighted percentages reproduce with the unweighted totals 670 and 3627 and no alternative denominator is needed to explain them. Third, whole-row duplication was checked: across the 86 category rows, no pair of cell counts (no-anticoagulation count, anticoagulation count) repeats, so no copied block is present.

The CI-midpoint consistency of the Table 3 ratios was also examined as an arithmetic cross-check. The geometric midpoints of the printed intervals are 0.85 (from 0.69 to 1.05), 0.82 (0.66 to 1.03), 1.14 (0.91 to 1.42), 0.73 (0.66 to 0.81), 0.69 (0.61 to 0.77) and 0.81 (0.73 to 0.90). Each matches its printed point estimate to two decimals. A CI-midpoint match is containment-only and was not counted as a substantive check.

The printed interaction result for intensive-care admission (P = 0.009) and the subgroup hazard ratios in the text cannot be recomputed from the printed data, because the stratum-specific counts are not printed in the article text or tables. The check was therefore not attempted and is not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the internal arithmetic of the unweighted Tables 1 and 2: each block's counts and printed percentages. It does not test the outcome models, the weighting, the propensity model, or the Table 3 estimates. Two sources were not analysed: the supplement (precheck found one supplement file, which was not retrieved), and the figure images, from which no value was read. The precheck found one PubPeer thread (one comment, last activity 2021-02-20) which was recorded in `prior_scrutiny`; its comment text was not reviewed. The weighted columns were run but are not counted, as described above. All numbers in this report were computed from the JATS table cells, and no value was read off a figure image.
