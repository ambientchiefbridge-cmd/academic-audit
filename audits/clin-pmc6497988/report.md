# Audit Report: Placental growth factor testing to assess women with suspected pre-eclampsia: a multicentre, pragmatic, stepped-wedge cluster-randomised controlled trial

- Work ID: `clin-pmc6497988`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)33212-4`
- PMCID: `PMC6497988`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the PARROT stepped-wedge cluster-randomised controlled trial across 11 UK maternity units evaluating placental growth factor (PlGF) testing in 1023 eligible women (1019 analyzed) with suspected pre-eclampsia, published in The Lancet in 2019 (DOI `10.1016/s0140-6736(18)33212-4`). The canonical source anchor is the JATS full-text XML (`pmc_pmc6497988`) with its SHA-256 hash recorded in `source_snapshot.json`.

The trial was prospectively registered with ISRCTN (`ISRCTN16842031`, registered May 19, 2016, prior to enrolment from June 13, 2016 to Oct 27, 2017) with time to documented pre-eclampsia diagnosis as primary outcome. The JATS file contains four tables (Tables 1 to 4) and two figures; figure images were not digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on Tables 1 and 2 and the Abstract/Results:

1. Table 2 (`tbl2`) fetal growth abnormality row: `Received a scan 438 (77%) 307 (69%) Any growth abnormality identified 142 (25%) 67 (22%) Estimated fetal weight of less than the tenth percentile 117 (27%) 62 (20%)`.
2. Table 2 (`tbl2`) primary outcome counts: `Number diagnosed with pre-eclampsia 205 (36%) 155 (35%)` under `n=573` and `n=446`.
3. Table 1 (`tbl1`) six continuous baseline variables (age, initial systolic/diastolic BP, gestation at enrolment, highest systolic/diastolic BP in 48 h before entry) for `n=576` vs `n=447`.
4. Primary time ratio: `time ratio was 0·36 (95% CI 0·15-0·87; p=0·027)`.
5. Maternal severe adverse outcomes adjusted odds ratio: `adjusted odds ratio 0·32, 95% CI 0·11-0·96; p=0·043`.

## Deterministic Forensic Verification

One check confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` in Table 2, and four checks returned `REPRODUCED_CLEAN`.

1. `chk-t2-growth-abnormality-den` (contingency -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 2, `Any growth abnormality identified` prints `142 (25%)` for revealed PlGF and `67 (22%)` for concealed PlGF. Using the Table 2 column denominators (`n=573` and `n=446`) yields `142/573 = 24.78%` (`25%`) but `67/446 = 15.02%` (`15%`, not `22%`; Fisher exact `p=0.00012`). Using the ultrasound-scanned denominators from the preceding row (`n=438` and `n=307`, which are used in the two subsequent rows `117/438 = 27%`, `62/307 = 20%`, `43/438 = 10%`, and `16/307 = 5%`) yields `67/307 = 21.82%` (`22%`) but `142/438 = 32.42%` (`32%`, not `25%`; Fisher exact `p=0.0016`). Thus, the same row uses `n=573` for one arm and `n=307` for the other arm without footnote disclosure.
2. `chk-t2-primary-diagnosis-pe` (contingency -> `REPRODUCED_CLEAN`): Pre-eclampsia diagnoses (`205/573 = 35.78% -> 36%`; `155/446 = 34.75% -> 35%`) reproduce cleanly.
3. `chk-t1-baseline-carlisle` (baseline_carlisle -> `REPRODUCED_CLEAN`): Correlation-adjusted Stouffer Z across the six Table 1 continuous variables is `-1.631` (`p=0.103`), indicating balanced baseline distributions.
4. `chk-primary-time-ratio` (table_ratio_and_subgroup -> `REPRODUCED_CLEAN`): The geometric midpoint of `[0.15, 0.87]` is `0.3612`, matching `0.36` (`p=0.027`).
5. `chk-maternal-sae-or` (table_ratio_and_subgroup -> `REPRODUCED_CLEAN`): The geometric midpoint of `[0.11, 0.96]` is `0.3250`, within rounding bounds of `0.32` (`p=0.043`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under either uniform denominator choice, a roughly 10-percentage-point difference in ultrasound-detected growth abnormalities between revealed and concealed PlGF arms (`32.4% vs 21.8%` among scanned women, or `24.8% vs 15.0%` among all analyzed women) appears in place of the printed `25% vs 22%`. Because revealed PlGF prompts targeted ultrasound surveillance (`77%` vs `69%` scanned), mixing the all-women denominator in the revealed arm with the scanned denominator in the concealed arm compresses the apparent difference between groups.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes and the Results text for any denominator explanation on `Fetal growth abnormalities on ultrasound*`. Footnote `*` on that subheader duplicates the fullPIERS footnote (`*Women could have several adverse events`) rather than specifying denominators, whereas footnote `†` explicitly specifies denominators (`494` and `368`) for the induction-indication section below it. No missing-data rule accounts for applying `573` in column 1 and `307` in column 2 on the same row.

Three additional minor discrepancies were observed outside the counted kernel checks: (a) the Abstract and Results report gestation at delivery as `36·6 weeks vs 36·8 weeks; mean difference −0·52, 95% CI −0·63 to 0·73`, where `-0.52` is asymmetric around the CI midpoint `+0.05` (the unprinted SE prevents algebraic verification); (b) Results prose reports `85 (15%)` fetuses with perinatal adverse outcomes in the revealed arm while Table 3 prints `86 (15%)`; and (c) the Abstract prints `24 (5%) of 447` for maternal severe adverse outcomes while Table 2 uses `n=446`.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is limited to the mixed-denominator percentage error on the secondary fetal growth row in Table 2. It does not alter the trial's primary time-to-diagnosis outcome (`0.36, p=0.027`), the maternal severe adverse outcome reduction (`aOR 0.32, p=0.043`), or the neutral perinatal outcome (`aOR 1.45, 95% CI 0.73-2.90`).
