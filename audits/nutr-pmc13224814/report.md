# Audit Report: Renal blood flow and progression to kidney failure in ADPKD.

- Work ID: `nutr-pmc13224814`
- Track: `nutrition-epi`
- DOI: `10.1093/ndt/gfag059`
- PMCID: `PMC13224814`
- Journal: Nephrology, dialysis, transplantation : official publication of the European Dialysis and Transplant Association - European Renal Association

## Target Work & Canonical Source Anchors

- `pmc_pmc13224814` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13224814&retmode=xml` (SHA-256: `452739d4cea82c455772c7608e7bb4e83077810ec9333f814f8203b59d8093e6`)

The target is a 2026 observational analysis of the HALT PKD Study A trial cohort (NCT00283686). It studies 379 participants with early-stage autosomal dominant polycystic kidney disease who had baseline renal blood flow (RBF) measured by phase-contrast MRI. Outcomes were kidney failure (linked to the US Renal Data System), with death as a competing risk, plus eGFR slope and annual change in height-adjusted total kidney volume (htTKV). The primary analysis uses Cox models by RBF tertile. Table 1 gives baseline characteristics by RBF tertile, with tertile sizes of 127, 126 and 126 participants. Tables 2 to 6 report incidence rates, hazard ratios, eGFR slope and htTKV odds ratios.

The audit uses the JATS full text cached from the PMC record and the registry record NCT00283686 as cached. Figures 1 and 2 were not downloaded. The supplement (Supplemental Table 1) was not retrieved. Every quotation below was taken from the cached text with the verification tool, and every printed number comes from the tables or the text.

![Mechanism diagram of the Table 1 checks and the tertile count sum](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four groups of claims were checked.

1. Table 1 printed counts with percentages in parentheses, by RBF tertile. Each tertile header gives the tertile n (for example "(n = 127)"). The printed cells include "Male, n (%) 68 (54) 51 (41) 70 (56)", "Non-Hispanic White 120 (96) 117 (93) 113 (90)", and "PKD1 88 (69) 91 (72) 80 (64)".
2. Table 1 P-values for categorical rows (examined, not sealed). The footnote reads "P-values are based on ANOVA for continuous variables and chi-squared for categorical variables." The Genotype row prints ".11".
3. Results text on the cohort. The text states "50% were male (n = 189)" and "91% (n = 346) were non-Hispanic White".
4. Results text on kidney failure. It states "There were a total of 41 kidney failure events" and, in the Methods, "there were 58 new cases of kidney failure and 11 new deaths in HALT Study A" among 407 linked patients.

## Deterministic Forensic Verification

Seven checks are sealed in this bundle: five `contingency` checks and two `claim_consistency` checks. One check passes and six record discrepancies.

Each Table 1 cell was tested against its count divided by the printed tertile n, rounded half-up to whole numbers. Four rows contain a cell that does not reproduce:

- Male row, tertile 2: 51/126 = 40.476% (derived), printed 41. Gap 0.524 points. Sealed as chk-t1-male-row.
- Non-Hispanic White row, tertile 1: 120/127 = 94.488% (derived), printed 96. Gap 1.51 points. Sealed as chk-t1-nhwhite-row.
- ACEi plus ARB row, tertile 1: 59/127 = 46.457% (derived), printed 47. Gap 0.543 points. Sealed as chk-t1-acei-row.
- PKD1 row, tertile 3: 80/126 = 63.492% (derived), printed 64. Gap 0.508 points. Sealed as chk-t1-pkd1-row.

The other 18 printed percentages (low BP arm, the three BMI categories, PKD2, and no mutation or unknown genotype) reproduce at whole-number precision. The largest gap among them is 0.492 points (BMI normal or underweight, tertile 3: 46/126 = 36.508%, derived, printed 37). These 18 were sealed as one passing check, chk-t1-passing-rows.

Relative-risk wording: the Results say the lowest tertile was "319% (IQR 5–967) more likely" to reach kidney failure. Table 3 Model 4 gives 3.19 (1.05–9.67), which is an increase of 219% with an upper limit of 867% (derived). The lower limit in the sentence, 5%, does follow from 1.05. Sealed as chk-text-319-percent.

Non-Hispanic White flow: the three tertile counts sum to 350 (derived). The Results text gives 346 for the cohort total. The tertiles partition the 379 participants, so the counts should sum to 346. The gap is 4. Sealed as chk-flow-nhwhite-count.

Printed cells run: 30 Table 1 cells (10 rows) were tested in the percentage checks, 12 in the four failing-row checks and 18 in the passing check. One flow total (three counts plus the text total) and one text statement against Table 3 were also tested. Apart from the 319% statement, Tables 2 to 6 were not sealed as kernel checks (see below).

Items not sealed, with reasons:

- Table 1 genotype P-value (printed 0.11). The printed 3x3 counts give 0.129 (derived). The Methods classify genotype in four groups (PKD1, PKD2, no mutation detected, unknown) and state that cells under 11 were suppressed, "with categories combined as necessary". The printed test may have used the four-group table, so the difference is not deterministic and is not sealed.
- Table 1 male, ACEi and low BP P-values (printed 0.03, 0.91 and 0.17). With the other group derived by subtraction, chi-squared gives 0.034, 0.908 and 0.166 (derived), which match. The race P-value (printed 0.23) depends on race categories that are not printed, so it was not tested.
- Table 1 BMI P-value (printed 0.80). Recomputed by hand from the printed 3x3 counts as 0.799 (derived), which agrees. Not sealed as a separate check.
- Table 1 continuous P-values (age, SBP, glucose, eGFR, htTKV, urine albumin). These come from ANOVA and Kruskal-Wallis on summary statistics. ANOVA from rounded means and SDs is not deterministic enough for a kernel check, and no raw data were retrieved.
- Hazard ratios in Tables 3 and 4 and the odds ratios in Table 6. The models cannot be refit from printed values. Most intervals are centred on their ratios on the log scale. The exception is Table 4 Model 3: it prints 3.34 (1.03, 9.15) and 1.58 (0.40, 4.22), and Table 3 Model 3 prints the same two intervals for 3.07 and 1.30. The geometric midpoints are 3.07 and 1.30 (derived), so the intervals fit the Table 3 ratios. The gap is inside the ratio kernel's tolerance, so it is reported here and not sealed.
- Linear-model intervals in Table 5. Two estimates are off the centre of their intervals: 0.52 (−0.13 to 1.36), midpoint 0.615, and 1.44 (0.66–2.13), midpoint 1.395 (derived). No kernel mode tests this without a standard error.
- Incidence rates in Table 2 (1.90 and 0.34 per 100 person-years). Events per tertile are suppressed under USRDS rules, and single-rate intervals have no kernel mode.
- Results "41 kidney failure events" against the Methods "58 new cases of kidney failure" among 407 linked patients. The 41 refers to the 379 participants with RBF; the 58 refers to a larger linked group. The paper does not show how many of the 58 fall in the RBF cohort, so no conflict can be established.

## Counterfactual Mechanism & Sensitivity Analysis

The four failing cells are all off by an amount close to the half-unit tolerance (0.508 to 0.543 points), except the non-Hispanic White tertile 1 cell, which misses by 1.51 points (derived). For each failing cell, the count that the printed percentage implies and the alternative denominator are listed in the check summaries. The Methods state imputation only for systolic BP, htTKV and urine albumin, so a missing-data denominator for sex, race, treatment arm or genotype is not stated and is not cleared as a benign alternative.

The non-Hispanic White flow mismatch can be closed by one digit change. Changing the tertile 1 count from 120 to 116 gives a sum of 346 (derived), but then the tertile 1 percentage would be 91.3% (116/127, derived), not the printed 96%. The printed 96% implies a count of 122 (derived), which gives a sum of 352. The two printed sources therefore cannot both be correct under a single change, and the paper does not say which figure is wrong.

The percentage wording does not alter the hazard ratio. A reader who takes the sentence at face value would infer a hazard ratio of 4.19 (derived) rather than 3.19.

The headline finding (lowest RBF tertile and kidney failure, Table 3) was not reproduced in this bundle, so no effect on that result is claimed. The Table 1 defects are descriptive, and the paper uses Table 1 mainly for baseline description. The headline impact is therefore marked as not affected for the male, ACEi, PKD1, passing-row and percentage-wording checks, and as unclear for the non-Hispanic White row and flow, where the cohort size underlying the race counts is in doubt.

## Falsification Checks & Alternative Explanations

For each failing Table 1 cell, the alternative explanation considered was a different denominator. The alternatives that would reproduce a printed percentage were: 125 for the non-Hispanic White tertile 1 cell (96.0%), 126 for the ACEi tertile 1 cell (46.8%, printed 47%), 124 for the male tertile 2 cell (41.1%), and 125 for the PKD1 tertile 3 cell (64.0%). Each implies a few unreported missing values in a Table 1 row, but the paper does not state any missing values for these variables. These alternatives are therefore recorded, not cleared.

For the 319% statement, the alternative considered was that the authors meant "319% as likely". That reading fits 3.19 and 9.67 but not the lower limit of 5, which would then be 105. The next sentence of the paper reports 32% less likely for a hazard ratio of 0.68, which uses the ratio-minus-1 scale.

For the flow mismatch, the alternative considered was a missing-race explanation for the cohort total. Table 1 has no missing or unknown race row, and the paper states no exclusion for race, so the explanation is not stated and is not cleared.

The difference in event counts (41 and 58) was checked against the two populations and is recorded as inconclusive.

Every number in this report was computed from printed values or taken from the cached text. None was read from a figure image.

## Limitations & Scope of Verdict

The verdict covers only the seven sealed checks. It does not assess the Cox, Fine and Gray or linear models, the trial's randomization, the MRI measurement of RBF, or the linkage to the US Renal Data System and National Death Index. It does not assess whether the imputation of missing systolic BP, htTKV and urine albumin is appropriate. Figures 1 and 2, the Supplemental Table 1 and the registry comparison were not checked. No participant-level data were retrieved, and no value was checked against the source data beyond the cached text.

The verdict is FINDING_CONFIRMED with the headline impact marked as not affected for the descriptive Table 1 defects and the percentage wording, and unclear for the non-Hispanic White row and flow mismatch. The sealed checks support a conclusion about internal consistency of Table 1 and about the non-Hispanic White count conflict between the table and the text. They do not establish which printed count is correct, and they do not change the primary hazard ratio.
