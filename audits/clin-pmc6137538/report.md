# Audit Report: High-sensitivity troponin in the evaluation of patients with suspected acute coronary syndrome: a stepped-wedge, cluster-randomised controlled trial

- Work ID: `clin-pmc6137538`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31923-8`
- PMCID: `PMC6137538`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is Shah et al. (2018), the High-STEACS stepped-wedge cluster-randomised controlled trial across ten hospitals in Scotland published in The Lancet (DOI 10.1016/s0140-6736(18)31923-8). The canonical sources are the JATS XML full text (`pmc_pmc6137538`) and the ClinicalTrials.gov registry record NCT01852123 (`ctgov_nct01852123`), both pinned with SHA-256 digests in `source_snapshot.json`.

A total of 48 282 consecutive patients with suspected acute coronary syndrome were enrolled (18 978 in the validation phase and 29 304 in the implementation phase), stratified into no myocardial injury (n=37 922), reclassified by high-sensitivity cardiac troponin I (n=1771), and identified by contemporary troponin I (n=8589). The primary outcome was subsequent myocardial infarction or death from cardiovascular causes at 1 year in reclassified patients. The JATS XML contains three tables (Tables 1 to 3) and three figures.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on Table 1 sex counts and pooled age conservation, Table 2 primary endpoint counts for reclassified patients, the primary adjusted odds ratio, and ClinicalTrials.gov registration NCT01852123. In Table 1, sex counts print "Number of participants 48 282 37 922 1771 8589 Age, years 61 (17) 58 (17) 75 (14) 70 (15) Sex Women 22 562 (47%) 17 571 (46%) 1470 (83%) 3521 (41%) Men 25 720 (53%) 20 351 (54%) 301 (17%) 5068 (59%)". In Table 2, the primary outcome row prints "Myocardial infarction * or death from cardiovascular causes 2586 (5%) 367 (2%) 479 (2%) 105 (15%) 131 (12%) 634 (19%) 870 (17%)". The Abstract states the adjusted odds ratio as "1·10, 95% CI 0·75 to 1·61; p=0·620". Trial registration is anchored via "This trial is registered with ClinicalTrials.gov , number NCT01852123 ."

## Deterministic Forensic Verification

1. `chk-t2-reclassified-primary` (contingency): Reclassified primary outcome events occurred in 105/720 (14.58%, printed 15%) validation-phase patients and 131/1051 (12.46%, printed 12%) implementation-phase patients, summing to 236 events across 1771 reclassified patients. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-by-troponin-stratum` (contingency): Across the three mutually exclusive troponin strata (37 922, 1771, 8589), women counts (17 571 + 1470 + 3521 = 22 562) and men counts (20 351 + 301 + 5068 = 25 720) sum exactly to the printed total column (48 282), and all six stratum percentages reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-or-reclassified-primary` (table_ratio_and_subgroup): The adjusted odds ratio 1.10 (95% CI 0.75-1.61, p=0.620) has a log-scale midpoint of 1.099 (asymmetry Z = 0.0053) and implied Wald p = 0.6248. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-age-pooled` (table_ratio_and_subgroup): Combining the three troponin strata (37 922 at 58 [SD 17], 1771 at 75 [14], 8589 at 70 [15]) yields weighted mean 60.758 (printed 61) and ANOVA pooled SD bounds [16.791, 18.005], containing the printed SD 17. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct01852123` (registry_diff): NCT01852123 registers primary outcome "Recurrent myocardial infarction or cardiovascular death at 1 year" (overlap 0.625) and actual enrollment 48 282 (ratio 1.000). Submission on 2013-04-29 preceded the 2013-06-10 start date by 43 days. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also checked row-sum conservation across all 11 outcome rows in Table 2 by summing the six phase-by-stratum columns against the All Participants column; all 11 outcome totals (2586, 1046, 672, 4367, 1693, 1273, 1700, 546, 195, 8489, 2673) matched exactly. Notice that Table 1 uses spaces for thousands separators (such as "48 282" and "22 562") in standard Lancet style; those values parse cleanly without truncation.

## Falsification Checks & Alternative Explanations

We checked Table 2 and Table 3 footnotes for denominator exclusions. In Table 2, "Unplanned hospital admission at 30 days" in the no-injury validation column prints 2450 (17%) out of 14 862; footnote § states "Excludes type 1 or type 4b myocardial infarction", and subtracting the 163 validation-phase MIs gives 2450/14 699 = 16.67%, which rounds to 17%. In the Discussion, the authors also cite two separate ongoing trials (NCT03005158 and ACTRN12615001379505); NCT03005158 is not the registration record for High-STEACS and was excluded from registry verification.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the five verified checks on Table 1 and Table 2 margins, pooled age, primary adjusted odds ratio, and NCT01852123 registry alignment. Generalised linear mixed-model estimates could not be re-fitted from individual patient records because NHS Safe Haven data are not part of the public JATS archive.
