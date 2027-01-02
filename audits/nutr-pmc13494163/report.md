# Audit Report: Bovine Lactoferrin Compared With Ferrous sulfate for Treating Iron-Deficiency Anemia in Bangladeshi Women-A Randomized Controlled Trial.

- Work ID: `nutr-pmc13494163`
- Track: `nutrition-epi`
- DOI: `10.1016/j.tjnut.2026.101672`
- PMCID: `PMC13494163`
- Journal: The Journal of nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc13494163` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13494163&retmode=xml` (SHA-256: `90e17c27765473433b293d0764179836c3f52b10a1e91d299a07b828e69b7fb9`)

The target is a double-blind, randomized, parallel-group noninferiority trial in Dhaka, Bangladesh. Of 3722 women screened, 555 were randomly assigned, and 349 completed the 12-week follow-up and form the per-protocol population. The primary outcome is the week-12 change in hemoglobin, and the trial question is whether 200 mg or 400 mg of bovine lactoferrin is noninferior to ferrous sulfate. The canonical source is the full-text JATS XML retrieved from PubMed Central; every quote and numeric token in the bundle is taken from that file. The trial registration (ANZCTR) was not retrieved, so registry history is recorded as not applicable to this run.

## Audited Claims & Verbatim Quotes

The audit tested five groups of printed claims: the abstract's week-12 hemoglobin mean differences against the Table 3 treatment differences; the printed change, week-12 and baseline values for hemoglobin, ferritin, inflammation-adjusted ferritin, hepcidin, C-reactive protein and alpha-1-acid glycoprotein in Tables 3, 4 and 5; the anemia and iron-deficiency anemia rows of Table 6; the inflammation-stage percentages in Table 2; the participant flow counts; and the Table 7 safety percentages and p values. Each numeric token used in a check is anchored to a verbatim quote from the source file. Two representative quotes follow.

> Change from baseline at week 12 1 -3.4 (-12.1, 5.2) -3.3 (-11.3, 4.7) -60.4 (-69.9, -50.8)

> Gastric irritation 14 (9.9) 11 (7.7) 14 (10.4) 0.717 15 (12.1) 11(8.8) 16 (13.1) 0.675

## Deterministic Forensic Verification

The bundle contains 61 deterministic checks: 36 reproduce within rounding and 25 do not. By family: ABS 2 reproduce, 0 discrepant; FLOW 3 reproduce, 0 discrepant; T6 5 reproduce, 1 discrepant; T3 6 reproduce, 3 discrepant; T4 2 reproduce, 4 discrepant; T5 8 reproduce, 4 discrepant; T2 0 reproduce, 6 discrepant; T7 10 reproduce, 7 discrepant. The passing checks include the two abstract hemoglobin differences (`ABS-T3-200`, `ABS-T3-400`) and the hemoglobin change rows in Tables 3 and 5 (`T3-HB-200`, `T3-HB-400`, `T3-HB-FS`, `T5-HB-200`, `T5-HB-400`, `T5-HB-FS`), so the headline noninferiority comparison is internally consistent with the printed tables. Each discrepant check is listed below with its recomputed values. Every number in the list was computed from the stored bindings or by the p-value recomputation.

- `T6-IDA-FS`: Printed change -60.4 differs from week-12 11.7 minus baseline 67.8 = -56.1 by 4.3, more than the rounding tolerance of 0.1. The baseline that would reproduce the printed change is 72.1.
- `T3-INF-200`: Printed change 2.6 differs from week-12 15.6 minus baseline 13.5 = 2.1 by 0.5, more than the rounding tolerance of 0.1. The baseline that would reproduce the printed change is 13.0.
- `T3-INF-400`: Printed change 3.0 differs from week-12 16.8 minus baseline 13.6 = 3.2 by 0.2, more than the rounding tolerance of 0.1. The baseline that would reproduce the printed change is 13.8.
- `T3-INF-FS`: Printed change 37.6 differs from week-12 50.8 minus baseline 13.8 = 37.0 by 0.6, more than the rounding tolerance of 0.1. The baseline that would reproduce the printed change is 13.2.
- `T4-CRP-FS`: Printed change 0.44 differs from week-12 3.74 minus baseline 3.24 = 0.50 by 0.06, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 3.30.
- `T4-AGP-200`: Printed change -0.09 differs from week-12 71.57 minus baseline 71.68 = -0.11 by 0.02, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 71.66.
- `T4-AGP-400`: Printed change 2.27 differs from week-12 72.74 minus baseline 70.31 = 2.43 by 0.16, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 70.47.
- `T4-AGP-FS`: Printed change -6.38 differs from week-12 72.32 minus baseline 78.65 = -6.33 by 0.05, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 78.70.
- `T5-INF-200`: Printed change 0.54 differs from week-12 14.52 minus baseline 14.05 = 0.47 by 0.07, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 13.98.
- `T5-INF-400`: Printed change 7.12 differs from week-12 21.48 minus baseline 14.16 = 7.32 by 0.20, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 14.36.
- `T5-INF-FS`: Printed change 36.71 differs from week-12 50.99 minus baseline 14.35 = 36.64 by 0.07, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 14.28.
- `T5-HC-400`: Printed change 2.28 differs from week-12 6.54 minus baseline 4.20 = 2.34 by 0.06, more than the rounding tolerance of 0.01. The baseline that would reproduce the printed change is 4.26.
- `T2-CRP-200`: Printed CRP above 5.0 mg/L at baseline, bLF 200 mg: 17.9. The two stage rows defined in the Methods sum to 18.8 (10.2 plus 8.6). The gap is 0.9 percentage points, larger than the rounding tolerance of 0.2.
- `T2-CRP-400`: Printed CRP above 5.0 mg/L at baseline, bLF 400 mg: 13.8. The two stage rows defined in the Methods sum to 15.7 (7.6 plus 8.1). The gap is 1.9 percentage points, larger than the rounding tolerance of 0.2.
- `T2-CRP-FS`: Printed CRP above 5.0 mg/L at baseline, ferrous sulfate: 16.5. The two stage rows defined in the Methods sum to 17.4 (10.9 plus 6.5). The gap is 0.9 percentage points, larger than the rounding tolerance of 0.2.
- `T2-AGP-200`: Printed AGP above 1.0 g/L at baseline, bLF 200 mg: 8.7. The two stage rows defined in the Methods sum to 9.7 (8.6 plus 1.1). The gap is 1.0 percentage points, larger than the rounding tolerance of 0.2.
- `T2-AGP-400`: Printed AGP above 1.0 g/L at baseline, bLF 400 mg: 9.4. The two stage rows defined in the Methods sum to 11.3 (8.1 plus 3.2). The gap is 1.9 percentage points, larger than the rounding tolerance of 0.2.
- `T2-AGP-FS`: Printed AGP above 1.0 g/L at baseline, ferrous sulfate: 8.8. The two stage rows defined in the Methods sum to 9.8 (6.5 plus 3.3). The gap is 1.0 percentage points, larger than the rounding tolerance of 0.2.
- `T7-P-GAS-60D`: Pearson chi-square over the three arms (counts 15, 11, 16 of 124, 126, 122) gives p = 0.5193 (likelihood-ratio p = 0.5084). The printed 0.675 is 1.30 times the Pearson value. A Bonferroni multiplier would need to lie between 1.30 and 1.30; integers in that range: none; the printed and recomputed values fall on the same side of 0.05. Using the 30-day denominators gives p = 0.4954.
- `T7-P-VOM-60D`: Pearson chi-square over the three arms (counts 2, 0, 7 of 124, 126, 122) gives p = 0.0103 (likelihood-ratio p = 0.0048). The printed 0.036 is 3.50 times the Pearson value. A Bonferroni multiplier would need to lie between 3.45 and 3.55; integers in that range: none; the printed and recomputed values fall on the same side of 0.05. Using the 30-day denominators gives p = 0.0087.
- `T7-P-NAU-60D`: Pearson chi-square over the three arms (counts 6, 0, 6 of 124, 126, 122) gives p = 0.0417 (likelihood-ratio p = 0.0063). The printed 0.118 is 2.83 times the Pearson value. A Bonferroni multiplier would need to lie between 2.81 and 2.84; integers in that range: none; the printed and recomputed values fall on opposite sides of 0.05. Using the 30-day denominators gives p = 0.0413.
- `T7-P-CON-60D`: Pearson chi-square over the three arms (counts 4, 3, 6 of 124, 126, 122) gives p = 0.5426 (likelihood-ratio p = 0.5487). The printed 0.683 is 1.26 times the Pearson value. A Bonferroni multiplier would need to lie between 1.26 and 1.26; integers in that range: none; the printed and recomputed values fall on the same side of 0.05. Using the 30-day denominators gives p = 0.5115.
- `T7-P-HEA-60D`: Pearson chi-square over the three arms (counts 2, 6, 11 of 124, 126, 122) gives p = 0.0302 (likelihood-ratio p = 0.0246). The printed 0.088 is 2.92 times the Pearson value. A Bonferroni multiplier would need to lie between 2.90 and 2.93; integers in that range: none; the printed and recomputed values fall on opposite sides of 0.05. Using the 30-day denominators gives p = 0.0247.
- `T7-P-DIA-60D`: Pearson chi-square over the three arms (counts 1, 1, 8 of 124, 126, 122) gives p = 0.0055 (likelihood-ratio p = 0.0078). The printed 0.021 is 3.79 times the Pearson value. A Bonferroni multiplier would need to lie between 3.70 and 3.88; integers in that range: none; the printed and recomputed values fall on the same side of 0.05. Using the 30-day denominators gives p = 0.0045.
- `T7-PCT-60D-GAS-400`: Printed 8.8 for 11 of 126 at 60 days. Recomputed 11/126 = 8.73 percent, which rounds to 8.7, not 8.8. The printed value is reproduced only by a denominator of 125 (11/125 = 8.80). Other bLF 400 mg 60-day cells reproduce with 125 (6 of 6 other cells) and with the printed 126 (6 of 6), so the column gives no single excuse: the gap is one cell of 21 at 60 days with the printed n.

The largest identity gap is 4.3 for `T6-IDA-FS`, which is far above the one-unit rounding tolerance of the printed decimal places. Of the 6 Table 7 p values that do not reproduce, 2 flip the decision at alpha 0.05 (`T7-P-NAU-60D`, `T7-P-HEA-60D`); the other 4 stay on the same side of 0.05 but differ from the recomputed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a simple arithmetic identity. In each table block the printed change equals the week-12 value minus the baseline value, which the Methods define as the change. Rounding of printed values can move a difference by at most one unit in the last printed place per side, so a gap larger than that cannot come from rounding alone. For `T6-IDA-FS` the printed change of -60.4 would be reproduced only if the baseline were 72.1; the printed baseline is 67.8 and the printed week-12 value is 11.7, which gives a recomputed change of -56.1.

For the Table 7 p values the counterfactuals are the denominator and the test. Substituting the 30-day denominators reproduces the printed 60-day value in 0 of the 6 failing rows. The likelihood-ratio test reproduces it in 0 of them. The footnoted Bonferroni correction would need an integer family size between 1 and 40; for 6 of the 6 failing rows no integer in that range reproduces the printed value. The family size is not stated, so this range is a test, not a proof for larger families.

The sensitivity of the headline hemoglobin rows is small: the largest gap among the passing hemoglobin rows (`T3-HB-200`, `T3-HB-400`, `T3-HB-FS`, `T5-HB-200`, `T5-HB-400`, `T5-HB-FS`) is 0.0, within the one-unit rounding tolerance. The confidence-interval sensitivity is different. A t-interval built from the printed change SDs and group sizes gives half-widths of 0.28 for bLF 200 mg and 0.29 for bLF 400 mg, against printed half-widths of 0.35 and 0.30. An interval that pools the SD over the three arms and applies a Bonferroni correction for three comparisons gives about 0.33 for both, which fits the printed limits. The CI method is not stated, so this is recorded as an unsealed observation rather than a discrepancy.

## Falsification Checks & Alternative Explanations

Rounding was tested first. Each identity allows one unit in the last printed place per side. All 12 identity discrepancies exceed that tolerance, and 7 of the 25 discrepancies are graded minor because their gap is at most 0.1. Definition was tested next. The Methods quote is verbatim, so a different baseline row from the same table block is the only alternative explanation, and the counterfactual above gives the baseline that would be needed.

Two baseline rows look copied. The Table 3 baseline for inflammation-adjusted ferritin (13.5, 13.6, 13.8) repeats the Table 2 row for all randomized women, although Table 3 is labelled per-protocol. In Table 6 the ferrous sulfate baseline for iron-deficiency anemia, 67.8 (59.3, 76.2), repeats the bLF 400 mg cell beside it. The printed treatment differences agree with the printed change values, which points to the baseline cells rather than the change cells. The paper has no note that explains either one.

The column order was checked against the table headers (bLF 200 mg, bLF 400 mg, ferrous sulfate), because an arm swap would change every gap. The inflammation-stage checks were tested against the Methods definitions of no inflammation, incubation, early convalescence and late convalescence. A threshold row should equal the sum of the stage rows that the Methods define, and the threshold rows do not. A multiple-imputation explanation was considered for Table 5. Pooled means are averages over imputed data sets, so a change equal to week 12 minus baseline should hold in the pool; the Table 5 discrepancies are therefore not explained by pooling.

Three explanations were tested for the Table 7 p values. First, the likelihood-ratio test reproduces the printed value in 0 of 6 failing rows. Second, the 30-day denominators reproduce it in 0 of 6. Third, the dropouts were entered as an extra outcome row. With 125 women in the bLF 400 mg arm, which is the n that also gives the printed 8.8 percent, and 18, 17 and 12 women missing since the 30-day visit, a chi-square with four degrees of freedom reproduces all seven printed 60-day p values to three decimals. This is a reconstruction; the paper does not describe it. It shows how the numbers could have arisen and does not remove the discrepancy, because the footnote says the tests compare proportions and the percentages use available participants. Decision flips are the most consequential result: `T7-P-NAU-60D`, `T7-P-HEA-60D` change the significance decision at alpha 0.05 (printed 0.118, 0.088; recomputed 0.0417, 0.0302). The DECISION_P_MISMATCH falsification fields record the unadjusted test and the two-sided tail.

Table 2 prints percentage blocks without counts. Each block was summed per arm for bLF 200 mg, bLF 400 mg and ferrous sulfate: Education 99.9, 100.0 and 100.0 (bound 0.25); Wealth index 100.1, 100.0 and 100.0 (bound 0.25); Inflammation stages 100.0, 100.0 and 100.1 (bound 0.2). Every block sum lies within its rounding bound of 100 (yes). Each of the 45 printed Table 2 percentages was also tested against every whole-number denominator up to its arm n (186, 185, 184), and 45 of the 45 are feasible, so no percentage in these blocks is a finding. The married percentages are a single row and were tested the same way.

The unsealed observations are listed in the examination inventory with reasons. They do not rely on a kernel that the audit can verify, so they are reported rather than scored.

## Limitations & Scope of Verdict

The scope is the printed values in the canonical JATS XML, not the raw trial data, the protocol or the registry entry. The verdict concerns internal arithmetic consistency of the printed tables and p values. It does not judge whether the trial's noninferiority conclusion is correct, whether the intervention works, or whether the study design was appropriate. The headline hemoglobin rows reproduce, so the verdict is recorded as not affecting the headline.

Several items were not sealed. The supplementary file (Supplementary Tables S1 and S2) was not retrieved. The 60-day gastric irritation cell for bLF 400 mg (printed 8.8 percent for 11 of 126) is sealed as `T7-PCT-60D-GAS-400`, and the implied denominator of 125 is stated in its counterfactual summary. The Table 6 percentage blocks are printed without denominators; every printed value is feasible under some denominator up to the column n, so none is sealed. The Table 3 confidence-interval widths and the Table 6 subset relation between anemia and iron-deficiency anemia have no kernel. The sample-size arithmetic (3 times 161 equals 483) is consistent but has only one quoted source in the paper. The Table 3 hepcidin changes and the treatment differences in Tables 3 to 6 were checked by arithmetic and agree within rounding. In total the inventory records 6 unsealed observations with reasons.

The registry history was not examined. Trial registration, protocol amendments and outcome switching are outside the scope of this audit.

