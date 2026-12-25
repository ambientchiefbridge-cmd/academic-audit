# Audit Report: Sodium zirconium cyclosilicate post hospital discharge to prevent hyperkalaemia: phase 4, randomized CONTINUITY trial.

- Work ID: `clin-pmc13284702`
- Track: `clinical-trials`
- DOI: `10.1093/ckj/sfag158`
- PMCID: `PMC13284702`
- Journal: Clinical kidney journal

## Target Work & Canonical Source Anchors

The target is the CONTINUITY trial, a phase 4, randomized, open-label, parallel-group study of post-discharge sodium zirconium cyclosilicate (SZC) versus standard of care (SOC) in adults with chronic kidney disease and hyperkalaemia. The paper reports 137 randomized participants (SZC n = 68; SOC n = 69) and a randomized safety set of 68 participants per arm. The registry identifier is NCT05347693.

Canonical sources: the PMC JATS full text (`pmc_pmc13284702`, SHA-256 `495b6dcf39dc3798a683d82f75d542db30c272662ed829713a73ef386fb48ecc`, from the source snapshot) and the ClinicalTrials.gov record (`ctgov_nct05347693`, SHA-256 `69cbd5ca3a81a49734bd6d44acbd810fb1c0d0a0e604bf7573204881de501a2c`). The registry record was not parsed for this audit, so no registry-versus-paper comparison is sealed. The audit reads the two printed tables only: Table 1 (baseline characteristics, full analysis set) and Table 2 (adverse events, safety analysis set). Figure values were not read from images, and the supplementary tables, including Supplementary Table S1, are not in the body text, so no value from them is used.

## Audited Claims & Verbatim Quotes

The table cells checked are quoted from the JATS source. Table 1 rows: "Stage 3 18 (26.5) 22 (32.3) 40 (29.4)"; "Unknown 0 4 (5.8) 4 (2.9)"; "5 (7.4) 5 (7.4) 10 (7.4)"; "Female 25 (36.8) 16 (23.2) 41 (29.9)". Table 2 row: "Any AE 50 (73.5) 52 (76.5)". Footnote a states "Data missing for two participants in the SOC group." Footnote b states that the randomized safety set "included 68 participants each in the SZC and SOC groups."

Text claims were compared with the tables. These text values reproduce from the printed counts: female 36.8% (SZC) and 23.2% (SOC); Hispanic or Latino 30.9% and 14.5%; CKD stage 4 34 (50.0%) versus 29 (42.6%) and stage 5 14 (20.6%) versus 12 (17.6%); any AE 73.5% and 76.5%; hyperkalaemia 19.1% and 27.9%; any SAE 42.6% versus 30.9%; deaths 6 (8.8%) and 2 (2.9%); AE and SAE discontinuations of 13 and 7 in the SZC arm, with none in the SOC arm. Derived text values also reproduce: CKD stage 4 to 5 at 65.4% equals (63 + 26) / 136, which matches footnote b; moderate or severe sK+ at 31.1% equals (32 + 10) / 135; mild sK+ at 48.1% equals 65 / 135; the mean age of 72.5 years is the n-weighted mean of 72.8 (n = 68) and 72.2 (n = 69). These text-to-table comparisons are recorded here and were not sealed as claim-consistency checks. The primary-analysis responder percentages (30.9% and 36.2%) and missing-data counts (35, 51.5%; 25, 36.2%) reproduce as percentages of 68 and 69, but they are not printed in any table, so they are not sealed. The odds ratios in the text are discussed in the unsealed items below.

## Deterministic Forensic Verification

Rows run: 51 printed table rows. Table 1 contributed 24 rows: 5 rows for sex, age 65 or older, Hispanic or Latino, not Hispanic or Latino, and ACE-inhibitor/ARB use; 3 race rows; 6 country rows; 6 CKD stage rows; and 4 sK+ rows. Table 2 contributed 27 adverse-event rows.

Rows sealed: 47 rows were sealed in full in 7 contingency checks (chk-01, chk-02, chk-03, chk-04, chk-05, chk-06, chk-09). The 4 sK+ rows were sealed only for their SZC column (chk-07), because the SOC and total denominators are not printed and cannot be bound. Of the 47 fully sealed rows, 45 reproduce exactly in every cell (chk-01, chk-02, chk-03, chk-04 and chk-09) and 2 fail (chk-05 and chk-06). Checks sealed: 8 in total, of which 6 are clean (chk-01, chk-02, chk-03, chk-04, chk-07, chk-09) and 2 are findings (chk-05, chk-06). The `routine.py verify` output lists the same eight checks, and it reports ok true.

Sealed findings (each FINDING_CONFIRMED, severity tier 3 minor rounding, headline impact does_not_affect_headline):

- CKD stage 3, SOC cell: printed 32.3; count 22 over group size 68 gives 32.3529, which rounds to 32.4 (chk-05).
- CKD stage Unknown, SOC cell: printed 5.8; count 4 over group size 68 gives 5.8824, which rounds to 5.9 (chk-06).

Both gaps (0.0529 and 0.0824 percentage point) exceed the half-unit tolerance of 0.05 percentage point that applies at one decimal, so neither is a rounding-tolerance difference.

Unsealed discrepancy (not sealed because the denominator cannot be bound): sK+ above 6.0 to 6.5 mmol/l, SOC cell, printed 7.4. The count 5 over the non-missing SOC denominator 67 gives 7.4627, which rounds to 7.5. The denominator 67 is not printed anywhere; it follows from footnote a (69 minus two participants with missing sK+ values) and from the SOC column sum (14 + 32 + 16 + 5 = 67). The gate requires each denominator to bind to a printed token, and a two-operand difference cannot be written from the word "two", so the cell is listed here with both printed values. The same unbindable denominator applies to the SOC cells of the three other sK+ rows, which reproduce with 67 (14/67 = 20.9; 32/67 = 47.8; 16/67 = 23.9), and to the total column, whose denominator 135 is also unprinted (28/135 = 20.7; 65/135 = 48.1; 32/135 = 23.7; 10/135 = 7.4). The SZC cells of the four sK+ rows reproduce with the printed denominator 68 and are sealed in chk-07.

Rows near a rounding boundary that still reproduce: the SZC cell 5/68 = 7.3529 (sK+ above 6.0 to 6.5; Table 2 renal impairment; acute kidney injury; SAE cardiac disorders) lies 0.0029 above the 7.35 boundary; the SZC cell 29/68 = 42.6471 (Table 2 any SAE row; the CKD stage 4 SOC cell is also 29/68) lies 0.0029 below the 42.65 boundary. Both print the value that the count gives.

Other unsealed items, with reasons. (1) Primary odds ratio: the text prints OR 0.81 (95% CI 0.39 to 1.66; P = .558). The responder counts derived from the printed percentages and group sizes are 21 of 68 (SZC) and 25 of 69 (SOC). A treatment-only Wald logistic model on those counts gives OR 0.786 (95% CI 0.386 to 1.601; P = .508). The paper prints percentages rather than counts, and it does not state the interval method, the P-value method, or any covariates, so the printed OR, CI and P cannot be bound to a deterministic recomputation. (2) Secondary sensitivity odds ratio: the text prints OR 1.19 (0.60 to 2.37); the derived counts 31 of 68 and 29 of 69 give OR 1.156 (0.588 to 2.271), with the same reason for not sealing. (3) Post hoc hazard ratio: the text prints HR 0.47 (95% CI 0.19 to 1.06; nominal P = .200). The printed interval implies a two-sided Wald P of about .085. Both values are above .05, and the paper does not say which test gave the P value for this comparison (a log-rank P can differ from a Wald P), so this is reported without a sealed check. (4) The ethnicity rows sum to 64 (SZC) and 67 (SOC) with no printed missing row, so they are not a partition and no conservation check is run. (5) The CKD stage block totals 136 while the Table 1 header states N = 137; footnote b explains the difference (68 per arm), so it is not a finding. (6) The ACE-inhibitor/ARB row uses denominator 69 for SOC (49 of 69 = 71.0%), while footnote b sets 68 for the CKD block. The printed percentage reproduces only with 69, so the row was sealed with 69 and the basis is recorded here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values below were computed in Python from the printed counts and group sizes. Exact values are shown to four decimals, and each rounding interval is the set of values that print as the stated value at one decimal.

For the CKD stage 3 SOC cell, the printed 32.3 requires an exact value in [32.25, 32.35). The count 22 over 68 gives 32.3529, which is outside that interval by 0.0029. Over 67 it gives 32.8358 and over 69 it gives 31.8841. No integer group size from 20 to 399 reproduces 32.3 from the count 22. At group size 68 the printed 32.3 corresponds to a count of 21.96, which rounds to the integer 22, so the count is consistent and the one-decimal value is the mismatch.

For the CKD Unknown SOC cell, the printed 5.8 requires an exact value in [5.75, 5.85). The count 4 over 68 gives 5.8824, outside that interval by 0.0324. Group size 69 gives 5.7971, which prints as 5.8. It is the only integer from 20 to 399 that reproduces 5.8 from the count 4. Applying 69 to the same column would move stage 2 from 1.5 to 1.4 (1/69 = 1.4493), stage 4 from 42.6 to 42.0 (29/69 = 42.0290) and stage 5 from 17.6 to 17.4 (12/69 = 17.3913), so those printed cells would then fail.

For the unsealed sK+ SOC cell, the printed 7.4 requires an exact value in [7.35, 7.45). The count 5 over 67 gives 7.4627, outside that interval by 0.0127. Over 68 the count gives 7.3529 and prints as 7.4, which is the only integer from 20 to 399 that reproduces 7.4 from the count 5. Over 69 it gives 7.2464 and prints as 7.2. The paper's footnote a fixes the non-missing SOC denominator at 67 rather than 68.

Sensitivity of the verdict: the two sealed findings each change one printed SOC percentage by 0.1 percentage point. Neither cell is the primary outcome, and neither enters the odds ratio or the effect estimates reported in the abstract. The unsealed sK+ cell would change by the same 0.1 percentage point if its denominator were confirmed as 67. The verdict is therefore scoped to baseline table arithmetic.

## Falsification Checks & Alternative Explanations

Each finding check was rerun under the alternative group sizes that are plausible for its cell, and the table footnotes were checked for each. For the CKD stage 3 and Unknown cells, footnote b fixes 68 per arm for the block, which excludes 69 for the stage 3 cell and no integer group size reproduces the stage 3 value at all. For the Unknown cell, the only alternative that reproduces the printed value is 69, which footnote b excludes for this block and which would fail three other printed cells in the same column. These two findings are therefore sealed rather than cleared. The required falsification fields for the contingency verdict (table footnotes checked, and the missing-data footnote quote) are recorded in each finding check.

The unsealed sK+ cell was rerun under the same alternatives. Denominator 68 would reproduce the printed 7.4, but footnote a states that two standard-of-care participants have missing sK+ values, and the SOC column counts of that block sum to 67. The paper therefore states a basis that excludes 68 for that cell. The cell is not sealed only because the number 67 cannot be bound to a printed token, not because an alternative clears it.

The six clean checks reproduce with the group sizes stated in the table header (SZC n = 68, SOC n = 69, Total N = 137), footnote b (68 per arm for the CKD block, total 136), and the printed 68 per arm of the adverse-event table. The ACE-inhibitor/ARB row reproduces only with 69 for SOC, which is recorded as an unstated basis within the CKD block and not as a finding.

Alternative explanations for the unsealed odds-ratio differences include covariate adjustment that the Methods do not describe, a Wald versus likelihood-ratio interval, and a responder count that differs from the one the printed percentages reproduce. The paper states treatment group as the only independent variable, so these alternatives are not excluded by the text, and the result depends on inference details the paper does not state. It is reported above and not sealed.

## Limitations & Scope of Verdict

This audit covers deterministic recomputation of printed table arithmetic only. It does not re-analyse trial data, does not verify the odds ratios, hazard ratios or P-values, and does not read figure values from images. The registry record NCT05347693 was not parsed, so no registry-versus-paper check was run. The supplementary material is not in the body text and was not used. The text-to-table comparisons are listed in the claims section and were not sealed as claim-consistency checks.

The overall verdict FINDING_CONFIRMED rests on two sealed cells, each a 0.1 percentage point difference in the standard-care column of the baseline table. Both are tier 3, minor rounding, and are recorded as not affecting the headline result. One further potassium cell is unsealed because its group size is not printed. The eight sealed contingency checks comprise six clean checks covering 45 fully reproducing rows and the 4 sK+ SZC cells, and two finding checks covering two rows. The unsealed odds-ratio differences and the unbindable sK+ SOC and total cells are reported above so that a reader can assess them, and they are outside the scope of this sealed verdict.
