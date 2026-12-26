# Audit Report: clin-pmc9200152

## Target Work & Canonical Source Anchors

This audit examines Falsey AR, Walsh EE, Scott DA, Gurtman A, Zareba A, Jansen KU, Gruber WC, Dormitzer PR, Swanson KA, Jiang Q, Gomme E, Cooper D, and Schmoele-Thoma B, "Phase 1/2 Randomized Study of the Immunogenicity, Safety, and Tolerability of a Respiratory Syncytial Virus Prefusion F Vaccine in Adults With Concomitant Inactivated Influenza Vaccine," published in The Journal of Infectious Diseases (epub 2021-12-21, issue date 2022-06-15, DOI 10.1093/infdis/jiab611, PMID 34931667, PMCID PMC9200152, ISSN 0022-1899). Editorial history dates recorded in JATS XML are received 2021-08-19, editorial decision 2021-11-17, accepted 2021-12-20, and published electronically 2021-12-21 (123-day turnaround). The JATS `<contrib-group>` contains 13 `<contrib contrib-type="author">` entries and zero handling-editor entries.

Two immutable canonical public records were retrieved and SHA-256 pinned on 2026-12-26 at 02:25:03 CST (`2026-12-26T08:25:03Z`):

- NCBI PMC JATS full-text XML (`pmc_pmc9200152`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9200152&retmode=xml`, SHA-256 `3b72243f4fc419102dae8fd515ca9ed8500787fd11fa653c412a968abcf7d7be` (88,969 bytes).
- ClinicalTrials.gov API v2 JSON (`ctgov_nct03529773`): `https://clinicaltrials.gov/api/v2/studies/NCT03529773`, SHA-256 `8ef034b34b18a4ef9c709babb0dcd24ef33ba9a65b2f53ffecdd95bc285b7e64` (2,209,817 bytes).

Two additional trial identifiers cited in the Discussion (`NCT03572062` and `NCT04785612`) are separate Pfizer-sponsored and Hvivo-sponsored RSVpreF studies and were cached for context only. In the local catalog priority profile, `confirmed_links` and `clean_links` are empty, so this audit has no prior confirmed-finding linkage; three catalog entries share authors or institution (`clin-pmc9016447`, the companion 18-49 year report for NCT03529773; `ml-pmc12644739`; and `nutr-pmc9301578`).

## Audited Claims & Verbatim Quotes

Primary discrepancy claim (`chk_mild_local_pct_rounding`, XPath `/pmc-articleset/article/body/sec[2]/sec[2]/p[1]`):

> The majority (82.2% [102/124]) of participants who reported local reactions rated them mild in severity; pain at the injection site was the most common (22.2% [109/490]).

Control claim 1 (`chk_systemic_mild_mod_control`, XPath `/pmc-articleset/article/body/sec[2]/sec[2]/p[2]`):

> Most (95.0% [226/238]) who reported systemic events rated them as mild or moderate in severity, with incidence and severity generally similar across RSVpreF groups.

Control claim 2 (`chk_sentinel_completion_control`, XPath `/pmc-articleset/article/body/sec[2]/sec[1]/p`):

> In the sentinel cohort, all participants were vaccinated and 92.9% (78/84) completed the 12-month follow-up visit.

Control claim 3 (`chk_table1_older_ae_control`, XPaths `/pmc-articleset/article/body/sec[2]/sec[2]/table-wrap/table/tbody/tr[2]/td[1]`, `tr[2]/td[2]`, `tr[12]/td[1]`, and `tr[12]/td[2]`):

> Placebo (41) | 5 (12.2) ; 240 µg RSVpreF (41) | 4 (9.8)

Control claim 4 (`chk_nct03529773_registry_alignment`, XPath `/pmc-articleset/article/body/sec[1]/sec[1]/p`):

> This was a phase 1/2 randomized, placebo-controlled, observer-blinded, dose-finding, first-in-human study (NCT03529773) conducted at 36 sites in the United States between 18 April 2018 and 28 December 2020.

Statistical Methods anchor (`/pmc-articleset/article/body/sec[1]/sec[6]/p`):

> This was a dose-ranging, hypothesis-generating study with safety as a primary objective and was not designed or powered for formal hypothesis testing regarding dose or formulation comparisons. All data were analyzed descriptively. Safety endpoints were reported using counts and percentages with 2-sided 95% confidence intervals (CIs).

## Deterministic Forensic Verification

All five deterministic checks executed via `tools/verify_audit.py` against the pinned JATS XML and ClinicalTrials.gov JSON sources.

The primary check (`chk_mild_local_pct_rounding`) invokes `verify_contingency` on `[[102, 22]]` with row total `124`, reported percentage `82.2%`, 1-decimal precision, and `check_any_integer_denominator = true`. Exact decimal division produces `102 / 124 = 82.2580645...%`, which rounds to `82.3%` under both `ROUND_HALF_UP` and `ROUND_HALF_EVEN`. The reported value `82.2%` falls `-0.0581` percentage points below the exact quotient and `-0.1` percentage points below the properly rounded figure. The kernel therefore returns `CONTINGENCY_MARGIN_IMPOSSIBILITY` with `impossible_for_any_integer_denominator = true`.

The four control checks all return `REPRODUCED_CLEAN`:

1. `chk_systemic_mild_mod_control`: `226 / 238 = 94.9580%`, which rounds upward to `95.0%`.
2. `chk_sentinel_completion_control`: `78 / 84 = 92.8571%`, which rounds upward to `92.9%`.
3. `chk_table1_older_ae_control`: representative expanded-cohort 65-85 year Any AE rows in Table 1 (`Placebo`: `5/41 = 12.2%`, and `240 µg RSVpreF`: `4/41 = 9.8%`, exact `9.7561%` rounded upward) match both exact 1-decimal rounding and ClinicalTrials.gov Outcome Measure 11 identically. Beyond the kernel call, an external cross-check of all 19 rows (76 cells) of Table 1 against Outcome Measures 10, 11, 14, and 15 returned 0 mismatches.
4. `chk_nct03529773_registry_alignment`: `verify_trial_registry_alignment` confirms full alignment between the paper's stated primary safety endpoints, timeframe, and full-trial enrollment (`N = 1,235`; `617` older adults analyzed in this report alongside a disclosed companion report for adults aged 18-49 years), with outcome token overlap `1.0` and enrollment ratio `1.0`.

## Counterfactual Mechanism & Sensitivity Analysis

Figure `diagrams/mechanism.svg` compares the signed deviation (reported minus exact percentage points) for all four body prose fractions whose exact second decimal digit is 5 or higher. Three of the four round upward in accordance with standard 1-decimal rounding: `78/84 = 92.8571%` reports `92.9%` (`+0.0429` pp), `238/490 = 48.5714%` reports `48.6%` (`+0.0286` pp), and `226/238 = 94.9580%` reports `95.0%` (`+0.0420` pp). Only `102/124 = 82.2581%` reports `82.2%` (`-0.0581` pp), consistent with single-value truncation toward zero or transcription error rather than a global truncation convention.

Sensitivity bounds confirm that numerator `102` cannot round to `82.2%` under any integer denominator (`102/123 = 82.9%`, `102/124 = 82.3%`, `102/125 = 81.6%`). Holding the denominator at `124`, adjacent integer numerators give `101/124 = 81.5%` and `102/124 = 82.3%`.

## Falsification Checks & Alternative Explanations

Before issuing `CONTINGENCY_MARGIN_IMPOSSIBILITY`, four alternative explanations were tested:

1. Global truncation rule: rejected because the other three `.x5+` prose fractions (`78/84`, `238/490`, `226/238`) and Table 1 `.x5+` cells (`11/42 = 26.1905% -> 26.2%`, `13/42 = 30.9524% -> 31.0%`, `12/42 = 28.5714% -> 28.6%`, `11/43 = 25.5814% -> 25.6%`, `2/41 = 4.8780% -> 4.9%`, `4/41 = 9.7561% -> 9.8%`, `7/41 = 17.0732% -> 17.1%`, `10/41 = 24.3902% -> 24.4%`) all round upward under standard rounding.
2. Weighted or adjusted percentage: rejected because the Statistical Analyses section specifies unweighted descriptive counts and percentages, and the fraction `[102/124]` is printed inline beside `82.2%`.
3. Footnote-modified denominator: Table 1 footnotes (`T1Fn1`-`T1Fn4`) define assessment windows and event definitions without modifying the reactogenicity denominator of `124`.
4. Additional contextual cross-check on mortality counts (not submitted as a kernel finding): the Safety prose states "Four participants 50-85 years of age and 1 participant 18-49 years of age died during the study; no deaths were considered vaccine related." In `NCT03529773`, `adverseEventsModule.eventGroups` records 6 total deaths: 4 in participants aged 50-85 (`EG006`, `EG024`, `EG025`, `EG036`) and 2 in participants aged 18-49 (`EG018` in the 240 mcg RSVpreF + SIIV + placebo arm and `EG029` in the 120 mcg RSVpreF + placebo + SIIV arm). Because `EG018` was eligible for optional revaccination (Vaccination 3) with safety surveillance extending up to 798 days post-Vaccination 1 rather than the 12-month post-Vaccination 1 window, and ClinicalTrials.gov does not provide event timestamps, this count difference cannot be resolved deterministically from the two pinned sources alone. It is recorded here strictly as contextual information.

## Limitations & Scope of Verdict

The confirmed verdict `FINDING_CONFIRMED` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) reflects a single `-0.0581` percentage-point rounding mismatch (`82.2%` reported versus `82.3%` rounded for `102/124`). It does not affect any safety assessment, dose-selection rationale, reactogenicity comparison, or clinical conclusion of the trial. The paper's substantive data quality across Table 1, prose percentages, RSV neutralizing GMTs, and primary ClinicalTrials.gov endpoints matches the registry record closely.

External supplementary tables and figures, raw participant-level datasets, figure image forensics, citation integrity, and the companion 18-49 year report (`clin-pmc9016447`) lie outside the scope of this audit.

## License & AI-Assistance Disclosure

Audit records, prose reports, metadata manifests, and local diagrams in this bundle are released under CC0-1.0 (`https://creativecommons.org/publicdomain/zero/1.0/`). Verification and reproduction scripts referenced by this audit are licensed under Apache-2.0 (`https://www.apache.org/licenses/LICENSE-2.0`).

AI-assistance disclosure: this audit was drafted and executed with the automated agent `antigravity-hourly` running deterministic checks from `tools/verify_audit.py` and `tools/forensics/`. All numerical results, verbatim quotes, XPath locators, and SHA-256 digests were generated from canonical public XML and JSON files and verified programmatically before submission.
