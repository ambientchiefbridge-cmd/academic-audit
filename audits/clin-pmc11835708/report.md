# Audit Report: Effects of tirzepatide on circulatory overload and end-organ damage in heart failure with preserved ejection fraction and obesity: a secondary analysis of the SUMMIT trial.

- Work ID: `clin-pmc11835708`
- Track: `clinical-trials`
- PMCID: `PMC11835708`
- Trial registration: NCT04847557

## Target Work & Canonical Source Anchors

- `pmc_pmc11835708` (`jats_xml`): PMC full text cached as `PMC11835708_fullText.xml` for this audit; the full-text source is the canonical source for every quote in this bundle.
- `ctgov_nct04847557` (`clinicaltrials_json`): the cached registry record for NCT04847557 was retrieved and stored with the cache but no check in this bundle depends on it.

The paper is a mechanistic secondary analysis of the SUMMIT trial, a randomized comparison of tirzepatide with placebo in adults with obesity and heart failure with preserved ejection fraction. The Results state that 731 patients were randomized, 364 to tirzepatide and 367 to placebo, at 129 centres in 9 countries. The audited tables are Table 1 (baseline characteristics), Table 2 (hemodynamics, kidney indices and inflammation) and Table 3 (changes from baseline and the treatment-difference estimate). The paper also has four Extended Data tables, three figures and six supplementary items. Only the full text of the main article was available in the cache, so the Extended Data tables, figures and supplements were not checked.

Printed values are the counts, percentages and arm sizes printed in Tables 1 and 2 and in the Results text. Derived values are the recomputed row sums, implied denominators and rounding bounds reported below. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results give the randomized arm sizes: "A total of 731 patients with obesity-related HFpEF were randomly assigned to receive tirzepatide ( n = 364) or placebo ( n = 367)". Table 1 prints the race, region and NYHA class categories for each arm as counts with percentages, for example the race row "Asian 58 (15.9%) 73 (19.9)", the region row "Latin America 193 (53.0%) 197 (53.7%)" and the NYHA row "NYHA Class II 262 (72.0%) 268 (73.0%)".

The table footnote states the classification rule: "Race was self-reported; patients who identified with ≥1 race or with no race were classified as other." No footnote states how missing values were handled for the individual variables, and the Results text does not give per-variable missing counts.

The audited claims are therefore (a) that each category count, divided by its printed arm size, reproduces the printed percentage, and (b) that the categories in each variable sum to the arm size. Claim (a) holds for every cell in the race, region and NYHA class categories. Claim (b) holds for those three variables. Several other cells in Table 1 and Table 2 reproduce only under denominators smaller than the arm size, which is reported below.

## Deterministic Forensic Verification

Three contingency checks were run with the kernel's `contingency` mode. Each returned REPRODUCED_CLEAN with no anomalies.

- chk-1 (race): tirzepatide row sums to 364 and placebo row sums to 367. All ten printed percentages reproduce at one decimal from their arm sizes.
- chk-2 (region): tirzepatide row sums to 364 and placebo row sums to 367. All eight printed percentages reproduce.
- chk-3 (NYHA class): tirzepatide row sums to 364 and placebo row sums to 367. All four printed percentages reproduce.

Cross-table reconciliation, not counted as a kernel check: the Asian counts agree between the race and region rows (58 tirzepatide, 73 placebo). The White race row repeats the count 256 in both arms, but the two percentages differ (70.3 and 69.8) and each reproduces from its own arm size, so this is not a copied row.

Derived single-row results, not counted: for the sex row, the printed 200 women (54.9 percent) and 193 women (52.6 percent) reproduce from 364 and 367. The cardiovascular medication rows for diuretics, renin-angiotensin inhibitors, beta blockers, mineralocorticoid receptor antagonists, SGLT2 inhibitors and atrial fibrillation also reproduce from their arm sizes. The Table 2 stage 3 or greater CKD row (212, 58.2 percent; 229, 62.4 percent) reproduces from the arm sizes.

Table 3 treatment differences were checked for subtraction. For each systolic and diastolic blood pressure, pulse pressure, blood volume and plasma volume row, the printed treatment difference lies within the rounding bounds of the difference between the two printed changes. The derived bounds are one-half unit of the last printed decimal on each change. The percent-change rows (high-sensitivity CRP, UACR, NT-proBNP and troponin T) are not subtractive differences. Their treatment-difference values were compared with a ratio of ratios of the printed percent changes; the ratio agrees to about 0.1 point for several rows and differs by 0.11 point for the NT-proBNP 12-week row. Because these estimates come from a mixed model whose inputs are not printed, they were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancies below are cells that do not reproduce from the arm size but do reproduce from a smaller denominator. The implied missing counts are the arm size minus the denominator. Derived denominators are in the table, and the printed value is the one reported in Table 1 or Table 2.

| Cell | Count | Printed % | Derived % at arm size | Denominator that reproduces | Implied missing |
|---|---|---|---|---|---|
| Coronary artery disease, tirzepatide | 111 | 30.9 | 30.49 (364) | 359 | 5 |
| Coronary artery disease, placebo | 106 | 29.1 | 28.88 (367) | 364 | 3 |
| Elevated troponin T, tirzepatide | 151 | 42.2 | 41.48 (364) | 358 | 6 |
| Elevated troponin T, placebo | 147 | 40.6 | 40.05 (367) | 362 | 5 |
| Microalbuminuria, tirzepatide | 96 | 26.5 | 26.37 (364) | 362 | 2 |
| Microalbuminuria, placebo | 105 | 28.9 | 28.61 (367) | 363 | 4 |
| Macroalbuminuria, tirzepatide | 22 | 6.1 | 6.04 (364) | 362 | 2 |
| Macroalbuminuria, placebo | 39 | 10.7 | 10.63 (367) | 363 | 4 |
| Elevated CRP, tirzepatide | 233 | 66.6 | 64.01 (364) | 350 | 14 |
| Elevated CRP, placebo | 227 | 65.6 | 61.85 (367) | 346 | 21 |

The kernel's percentage tolerance flags a cell when the derived and printed values differ by more than twice the half-unit. For one-decimal values that threshold is 0.10 points. Under that threshold, eight of the ten cells would be flagged at the arm size: the coronary artery disease tirzepatide cell (difference 0.41), the coronary artery disease placebo cell (0.22), the troponin T tirzepatide cell (0.72), the troponin T placebo cell (0.55), the microalbuminuria tirzepatide cell (0.13), the microalbuminuria placebo cell (0.29), and both elevated CRP cells. The two macroalbuminuria cells differ by 0.06 and 0.07 and are not flagged. At the reproducing denominators, every listed cell falls within the tolerance.

The coronary artery disease denominators of 359 and 364 equal the sums of the ethnicity categories in Table 1 (195 plus 164 for tirzepatide, and 205 plus 159 for placebo). That is a pattern of undisclosed missing values in the source, not a counting error. The paper does not state that missing values were excluded from these variables.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the printed percentages use the arm sizes and the counts are wrong. The ten cells in the table above do not reproduce from the arm sizes. A count error in a single cell would not produce a consistent pattern across four variables, so this explanation does not fit the pattern as a whole.

Alternative explanation 2: the percentages use a denominator of non-missing observations. Every cell in the table above reproduces from a denominator below the arm size, and the denominators differ by variable. This is the most plausible explanation. It is not counted, because each cell reproduces under a plausible denominator, which is the exclusion the brief sets for mismatches that disappear under another denominator.

Alternative explanation 3: a different rounding convention. The discrepancies are between 0.4 and 1.0 points for several cells, far above one-decimal rounding.

Alternative explanation 4: the discrepancy is in the race, region or NYHA categories. These three variables reproduce exactly from the arm sizes, so they do not contribute any discrepancy.

Duplication check: no whole row of Table 1 or Table 2 is duplicated between arms. The one repeated count, 256 in the White race row, is coincidental because the percentages differ and each reproduces from its own arm size.

Not checked: the Extended Data tables, the three figures and the six supplementary items were not in the cache as full text. The mixed-model treatment-difference p-values and confidence intervals in Table 3 were not recomputed, because the model specification and inputs are not printed. The DBP 24-week row shows a confidence interval of -2.5 to 0.0 with p = 0.054, which was not evaluated further.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three counted contingency checks on the race, region and NYHA class rows of Table 1. Each check has at least two verified substantive cells and meets the minimum of two checks.

The verdict does not state that Table 1 and Table 2 have no discrepancies. Ten cells reproduce only from denominators below the arm size. These are reported above as undisclosed missingness, not as findings. The paper does not state per-variable missing counts, so the denominators cannot be confirmed from the published article. The percent-change treatment differences in Table 3 were not reproduced exactly. The Extended Data tables, figures and supplements were not checked because only the main-article full text was available.
