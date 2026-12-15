# Audit Report: Planned delivery or expectant management for late preterm pre-eclampsia in low-income and middle-income countries (CRADLE-4)

- Work ID: `clin-pmc11667733`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)00688-8`
- PMCID: `PMC11667733`
- Journal: The Lancet (2023)

## Target Work & Canonical Source Anchors

The target is the CRADLE-4 multicentre, open-label, randomised controlled trial comparing planned delivery against expectant management for pre-eclampsia between 34+0 and 36+6 weeks' gestation across nine referral sites in India and Zambia, published in The Lancet (DOI `10.1016/s0140-6736(23)00688-8`, PMCID `PMC11667733`, OpenAlex cited-by count 46). Between Dec 19, 2019, and March 31, 2022, 565 women were enrolled (284 allocated to planned delivery, 281 to expectant management), with 282 women (301 babies) and 280 women (300 babies) analysed by intention to treat. The canonical anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc11667733`), verified by SHA-256. The trial was prospectively registered with ISRCTN (`ISRCTN10672137`), so no ClinicalTrials.gov JSON record is present. Four tables and one figure appear in the XML; no values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Four claims in Table 1 (`tbl1`) and Table 2 (`tbl2`) were audited against the JATS XML:

1. Table 2 neonatal unit admission >48 h (`tbl2`): `"Neonatal unit admission for >48 h 51/301 (17%) 52/300 (18%) 1·00 (0·71-1·41), p=0·994"`.
2. Table 1 high blood pressure in a previous pregnancy (`tbl1`): `"High blood pressure in a previous pregnancy No 140/184 (76%) 120/186 (64·5%) Yes 37/184 (20%) 51/186 (27·4%) Unknown 7/184 (3%) 15/186"`.
3. Table 1 continuous baseline characteristics (`tbl1`): `"Maternal age, years 28·53 (6·66) 28·07 (6·32)"`, BMI (`26·9 [5·8]` vs `27·5 [6·1]`), highest systolic BP (`158·2 [13·9]` vs `157·7 [13·9]`), and highest diastolic BP (`103·3 [9·6]` vs `103·0 [9·5]`).
4. Table 2 stillbirth adjusted risk ratio (`tbl2`): `"Stillbirth 3/301 (1%) 12/300 (4%) 0·25 (0·07-0·87), p=0·029"`.

## Deterministic Forensic Verification

Two checks confirmed table percentage mismatches against printed denominators, while the Carlisle-Stouffer baseline balance check and stillbirth risk-ratio check reproduced cleanly:

1. `chk-t2-nnu-48h` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 2, neonatal unit admission for >48 h in the expectant management arm prints `52/300 (18%)`. Recomputing `52 / 300` yields `17.33%` (17% at 0 decimals) rather than 18%.
2. `chk-t1-prev-htn` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 1, unknown prior gestational hypertension in the planned delivery arm prints `7/184 (3%)`. Recomputing `7 / 184` yields `3.804%` (4% at 0 decimals), leaving the three category percentages (`76% + 20% + 3%`) summing to 99%.
3. `chk-t1-carlisle` (`baseline_carlisle`, `REPRODUCED_CLEAN`): Across the four continuous baseline variables in Table 1 (`n=282` vs `n=281`), correlation-adjusted Stouffer Z (rho=0.5) is `-0.0027` (`p=0.9978`) and Fisher combined p is `0.6208`, consistent with randomisation balance.
4. `chk-t2-stillbirth-rr` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): For stillbirth adjusted RR `0.25 (95% CI 0.07–0.87; p=0.029)`, the geometric midpoint is `0.2468` (asymmetry z=0.020) and implied Wald p is `0.0294`, matching the printed `p=0.029`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Comparison with Table 4 explains why `18%` was printed in Table 2. Table 2 lists `Stillbirth 3/301 (1%)` in planned delivery and `12/300 (4%)` in expectant management, leaving `298` and `288` live births. In Table 4 (`Any admission to neonatal unit`), the authors explicitly switch denominators to live births (`119/298 [40%]` vs `124/288 [43%]`). Computing `52 / 288` gives `18.06%` (`18%`), and `51 / 298` gives `17.11%` (`17%`). Thus Table 2 prints the total-baby denominator (`52/300`) alongside a percentage derived from the live-birth denominator (`288`) without footnote disclosure. For `7/184 (3%)` in Table 1, `140/184 = 76.09%`, `37/184 = 20.11%`, and `7/184 = 3.80%`; truncation of `3.80%` to `3%` accounts for the mismatch.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes for any mention of live-birth denominators; the footnotes explain minimisation-factor adjustment (`*`), maternal morbidity composite definitions (`†`), and congenital anomaly exclusions (`‡`), without noting a denominator shift for neonatal unit admission >48 h. In `chk-t2-nnu-48h`, we did not test the printed `p=0.994` against unadjusted contingency chi-squared (`p=0.899`) because Table 2 explicitly specifies that `p=0.994` comes from log-binomial regression adjusted for gestational age, twin pregnancy, and parity (`aRR 1.00 [0.71–1.41]`). Across all 17 adjusted risk ratios in Tables 2–4, every point estimate reproduced cleanly against its log-scale CI midpoint. One additional rounding truncation was observed in Table 3 (`Postpartum haemorrhage requiring transfusion or hysterectomy 7/282 [3%]`, where `7/282 = 2.48%` -> 2%) and not counted separately.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies strictly to the printed `52/300 (18%)` denominator-percentage mismatch in Table 2 and the `7/184 (3%)` rounding error in Table 1. It does not inspect individual patient records, clustering adjustments, or the supplementary appendix (pp 1–9). As stated in `what_still_stands`, all adjusted risk ratios, risk differences, non-inferiority `p<0.0001`, and baseline randomisation balance remain intact.
