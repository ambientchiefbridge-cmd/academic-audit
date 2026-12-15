# Audit Report: Emtricitabine and tenofovir alafenamide vs emtricitabine and tenofovir disoproxil fumarate for HIV pre-exposure prophylaxis (DISCOVER)

- Work ID: `clin-pmc9665936`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31065-5`
- PMCID: `PMC9665936`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the primary results of the phase 3 DISCOVER non-inferiority trial comparing daily emtricitabine and tenofovir alafenamide (F/TAF) against emtricitabine and tenofovir disoproxil fumarate (F/TDF) for HIV pre-exposure prophylaxis across 94 sites in Europe and North America. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML (`pmc_pmc9665936`) and the ClinicalTrials.gov API v2 record NCT02842086 (`ctgov_nct02842086`).

In the printed text, 5857 individuals were screened, 5399 were randomly assigned (2700 F/TAF and 2699 F/TDF), 5387 received at least one dose and formed the safety analysis population (2694 F/TAF and 2693 F/TDF), and 5335 formed the full analysis set for the primary efficacy endpoint (2670 F/TAF and 2665 F/TDF). Two tables appear in the JATS XML (Table 1 baseline demographics and Table 2 adverse events and laboratory abnormalities). All figure panels were omitted from numeric extraction.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover Table 1 race and geographic region distributions, baseline randomization balance across five categorical covariates, the primary HIV incidence rate ratio (IRR) and 95% confidence interval, and ClinicalTrials.gov trial registration alignment. Verbatim locators in `proof.json` anchor Table 1 race counts ("White 2264 (84%) 2247 (84%) Black 240 (9%) 234 (9%) Asian 113 (4%) 120 (4%) Other 74 (3%) 87 (3%)"), Table 1 region counts ("USA 1591 (59%) 1629 (60%) EU 912 (34%) 902 (33%) Canada 191 (7%) 162 (6%)"), the primary IRR ("IRR 0·47 [95% CI 0·19-1·15]"), Table 1 gender identity ("45 (2%) 29 (1%)"), and registration ("NCT02842086").

## Deterministic Forensic Verification

1. `chk-t1-race-by-arm` (contingency). Excluding 3 F/TAF and 5 F/TDF participants with missing race data per the Table 1 footnote, the denominators are 2691 and 2688. The cell counts sum exactly to 2691 and 2688 (grand total 5379 <= 5387), and all eight printed percentages (84, 9, 4, 3, 84, 9, 4, 3) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-region-by-arm` (contingency). Region counts for USA, EU, and Canada sum exactly to 2694 (F/TAF) and 2693 (F/TDF), and all six printed percentages (59, 34, 7, 60, 33, 6) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-irr-primary` (table_ratio_and_subgroup, log_ratio_ci_midpoint). The geometric midpoint of the printed 95% CI bounds (0.19 and 1.15) is 0.467, matching the printed IRR of 0.47 within two-decimal rounding (asymmetry_z = 0.0119). Verdict: REPRODUCED_CLEAN.
4. `chk-carlisle-t1` (baseline_carlisle). A correlation-adjusted Carlisle-Stouffer baseline check across five Table 1 categorical variables (race, Hispanic ethnicity, region, gender identity, and baseline PrEP use) shows no baseline distribution anomaly. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct02842086` (registry_diff). NCT02842086 was first submitted on 2016-07-20, 44 days before the 2016-09-02 actual study start date. The registered primary outcome ("Incidence of HIV-1 Infection Per 100 Person Years (PY)") matches the paper's primary efficacy endpoint (token Jaccard 1.00), and the full-analysis-set N of 5335 aligns with registered actual enrollment of 5399 (ratio 0.9881). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Methods, the authors note that three planned interim analyses incurred an alpha penalty of 0.00001 each, yielding a nominal 95.003% confidence interval reported as 95% CI. Evaluating the log-scale midpoint under a standard 95% interval yields 0.467 for the primary IRR (0.47 printed), 0.544 for the sensitivity IRR excluding five suspected baseline infections (0.55 [0.20-1.48] printed), and 0.4012 for the per-protocol IRR (0.400 [0.078-2.064] printed). Using a 95.003% z-critical value alters the implied standard error by less than 0.01% and leaves the midpoint identity unchanged. For Table 1 race, substituting the unadjusted arm denominators (2694 and 2693) instead of the footnote-adjusted denominators (2691 and 2688) would leave percentages unchanged except for F/TDF White (2247/2693 = 83.44%, which rounds to 83% rather than 84%), confirming that the footnote adjustment was applied in the published table.

## Falsification Checks & Alternative Explanations

Before concluding clean consistency on Table 1 and the efficacy ratios, two apparent discrepancies in other sections were checked against footnotes and surrounding text. First, Table 1 Sexual Orientation prints 2461 (92%) and 2434 (91%) for Gay participants; using 2694 and 2693 gives 91.35% and 90.38%, whereas the Results prose states 4895 [91%] of 5357, indicating missing sexual-orientation responses (18 in F/TAF and 16 in F/TDF; 2461/2676 = 91.97% and 2434/2677 = 90.92%). Second, Table 2 prints a row labeled "Treatment-related serious adverse event" with counts 545 (20%) and 630 (23%), exceeding total serious adverse events (169 [6%] and 138 [5%]). Both footnote dagger in Table 2 and the Results prose confirm that investigator-assessed treatment-related serious adverse events were n=3 and n=5, indicating that the row label erroneously includes the word "serious" for all treatment-related adverse events. Finally, the Discussion states "52 (2%) of 2867 participants enrolled in Europe," whereas Table 1 lists 1814 participants in the EU (912 plus 902) and 2167 in the EU plus Canada.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the five deterministic checks on Table 1 baseline counts, the primary IRR confidence interval, baseline balance, and NCT02842086 registry alignment. Secondary bone mineral density and renal biomarker endpoints, appendix analyses, and Table 2 laboratory percentages (including "Increased alanine aminotransferase" 40 [2%] vs 40/2693 = 1.49%, where laboratory-evaluable N may be slightly below 2693) were not counted in the kernel verdict.
