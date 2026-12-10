# Audit Report: appl-pmc7781485

## Target Work & Canonical Source Anchors

This audit evaluates Leider, Li, and Powell (2021), "Pass-through of the Oakland, California, sugar-sweetened beverage tax in food stores two years post-implementation: A difference-in-differences study," published in PLoS ONE (2021; 16(1):e0244884; DOI: 10.1371/journal.pone.0244884; PMID: 33395444; PMCID: PMC7781485; OpenAlex: W3119977721; CC-BY-4.0). Primary textual verification anchors to the NCBI / Europe PMC JATS full-text XML (`pmc_pmc7781485`, SHA-256 `8f517e1c4dd3272eb579c3de541d51b3adf550da7464177768b9b43ebbaaa482`, retrieved 2026-12-10T15:59:53Z / 2026-12-10T09:59:53 CST). Analytical re-execution anchors to the authors' deposited CC-BY-4.0 `S1 Dataset` CSV (`pone.0244884.s003`, normalized to LF line endings in `data/s1_dataset.csv`, `1,179,966` bytes, `10,976` rows, SHA-256 `c7c3044c4c68d15fc634287a4e18b49b0d225401884b6c0e6a75d8e439c77f51`). Crossref and OpenAlex metadata record zero errata, corrections, or retractions (`is_retracted: false`). JATS `<contrib-group[1]>` lists three `contrib-type="author"` contributors (Julien Leider, Yu Li, Lisa M. Powell), while `<contrib-group[2]>` lists one `contrib-type="editor"` Academic Editor (John William Apolzan, Pennington Biomedical Research Center). Prioritized venue links in `priority_profile.json` note four confirmed findings in other PLoS ONE articles (`clin-pmc5884496`, `nutr-pmc6730869`, `psyc-pmc13422854`, `psyc-pmc7790395`) covering `CONTINGENCY_MARGIN_IMPOSSIBILITY`, `REGRESSION_CI_STAT_IMPOSSIBILITY`, and `DECISION_P_MISMATCH`. Accordingly, all three discrepancy classes were specifically screened in `PMC7781485`, and none recur.

## Audited Claims & Verbatim Quotes

Five empirical and regression claims in `PMC7781485` were anchored directly to JATS XML XPaths and the deposited microdata CSV:

1. Unweighted taxed beverage DID sensitivity estimates (`/pmc-articleset/article/body/sec[3]/p[2]`): `"0.85 cents/ounce (95% CI = 0.54, 1.16) in supermarkets and grocery stores, -0.06 cents/ounce (95% CI = -0.60, 0.48) in convenience stores, and 1.45 cents/ounce (95% CI = 0.91, 1.99) in pharmacies."` Section 2.3 specifies `"linear regression DID models were computed with store and product fixed effects, with robust standard errors clustered on store, using the areg command in Stata/SE, version 15.1"`.

2. Analytical sample partition (`/pmc-articleset/article/body/sec[2]/sec[1]/p[3]`): `"The final analytical sample included 5,830 taxed SSB price observations, 3,096 untaxed ASB price observations, and 2,050 untaxed unsweetened beverage (USB) price observations from 99 stores in Oakland and 111 stores in Sacramento"`.

3. Table 2 weighted taxed DID estimates (`tr[1]/td[2]` and `tr[1]/td[4]`): `"0.73 (0.47, 1.00)"` for supermarkets and grocery stores (`n = 2,516`) and `"0.74 (0.39,1.09)"` for pharmacies (`n = 1,142`), alongside convenience stores `-0.09 (-0.56, 0.39)` (`n = 2,172`).

4. Table 2 weighted untaxed DID estimates (`tr[3]/td[4]`): `"0.40 (0.05,0.75)"` for pharmacies (`n = 1,162`), alongside supermarkets and grocery stores `-0.06 (-0.21, 0.09)` (`n = 2,466`) and convenience stores `0.26 (-0.19, 0.70)` (`n = 1,518`).

## Deterministic Forensic Verification

All five base-branch forensic kernel checks (`reexecution_sandbox`, `contingency`, and `regression_consistency`) reproduce cleanly (`REPRODUCED_CLEAN`) with zero discrepancies:

```
check_id                               kernel                  verdict           detail
chk-reexecution-unweighted-did-s1      reexecution_sandbox     REPRODUCED_CLEAN  TWFE DID: 0.851 (0.54, 1.16), -0.061 (-0.60, 0.48), 1.449 (0.91, 1.99)
chk-analytical-sample-partition        contingency             REPRODUCED_CLEAN  5830 + 5146 = 10976 across 210 stores
chk-table2-taxed-sm-ci-consistency     regression_consistency  REPRODUCED_CLEAN  beta=0.73, mid=0.735, delta=0.005
chk-table2-taxed-pharm-ci-consistency  regression_consistency  REPRODUCED_CLEAN  beta=0.74, mid=0.740, delta=0.000
chk-table2-untaxed-pharm-ci-consistency regression_consistency REPRODUCED_CLEAN  beta=0.40, mid=0.400, delta=0.000
```

Inside the network-isolated sandbox, [repro.py](repro.py) fitted exact two-way fixed effects ordinary least squares models (store and product fixed effects) with Stata `areg` finite-sample store-clustered robust standard errors (`busid` clusters) on [data/s1_dataset.csv](data/s1_dataset.csv). Every unweighted estimate matches the published text to 0.005 cents/ounce: supermarkets and grocery stores (`N = 2,516`, `62` stores, `beta = 0.8514`, `SE = 0.1548`, `95% CI = [0.54, 1.16]`), convenience stores (`N = 2,172`, `116` stores, `beta = -0.0611`, `SE = 0.2735`, `95% CI = [-0.60, 0.48]`), and pharmacies (`N = 1,142`, `31` stores, `beta = 1.4493`, `SE = 0.2646`, `95% CI = [0.91, 1.99]`). Cross-tabulating `data/s1_dataset.csv` independently confirms `99` Oakland stores (`17` supermarkets, `14` grocery, `22` chain convenience, `32` non-chain convenience, `14` pharmacies) and `111` Sacramento stores (`21`, `11`, `38`, `24`, `17`), along with all `18` sub-rows (`72` site-period cell counts) in Table 1.

![Verification diagram for appl-pmc7781485 TWFE DID replication and sample partition](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To test whether Table 2 or unweighted DID findings could arise from undocumented sample trimming, clustering mismatches, or asymmetric confidence intervals, three sensitivity tests were run. First, computing unweighted store-clustered confidence intervals with cluster `df = M - 1` (`61`, `115`, `30`) matches published Stata `areg` outputs (`0.54` to `1.16`, `-0.60` to `0.48`, `0.91` to `1.99`) identically at two decimal places, whereas large-sample normal critical values (`1.96`) shift small-cluster (`M = 31`) pharmacy intervals slightly narrower, verifying exact adherence to Stata `areg` t-critical inference. Second, all `20` weighted DID estimates and `95%` confidence bounds reported across Table 2 (`12` estimates) and Figure 1 / Section 3 prose (`8` estimates) were audited for point-estimate containment and CI symmetry (`|beta - midpoint| <= 0.005` in every case, passing `regression_consistency` across the board). Third, checking `S1 Table` (Sacramento-specific `Posttax` coefficients `beta_1` in `.s001`) shows uniform consistency across row counts (`2,516`, `2,172`, `1,142`, `1,104`, `960`, `544`, `356`, `658`, `142`, `2,466`, `1,518`, `1,162`, `760`, `504`, `440`, `232`, `420`, `130`), matching Table 1 and Table 2 without sample inflation.

## Falsification Checks & Alternative Explanations

Mandatory falsification checks excluded false-positive findings cleanly:

1. Cross-venue discrepancy screening (`PLoS ONE` confirmed cluster): Prior findings in PLoS ONE involved contingency margin arithmetic, CI symmetry errors, and NHST threshold flips. In `PMC7781485`, store sums (`99 + 111 = 210`), taxed/untaxed sums (`5,830 + 5,146 = 10,976`), all `18` Table 1 subcategory cell counts (`452..130`), and all `12` Table 2 weighted confidence intervals contain zero arithmetic or CI inconsistencies.

2. Missing-data exclusion accounting: Section 2.1 documents store attrition (`129 -> 106` in Oakland, `124 -> 119` in Sacramento) and restriction to stores/products balanced across both waves plus exclusion of general merchandise and small discount stores lacking Oakland paired observations (`99` and `111` stores remaining). Inside `S1 Dataset`, every `Baseline` observation (`5,488`) pairs one-to-one with `24 Months` (`5,488`).

3. Funding and COI audit: Section disclosures attribute funding to Bloomberg Philanthropies' Obesity Prevention Initiative and University of Illinois Chicago CCTS REDCap (`UL1TR002003`), noting no funder role in study design, analysis, or publication decisions, matching OpenAlex and Crossref metadata cleanly.

## Limitations & Scope of Verdict

The main weighted regressions in Table 1, Table 2, Figure 1, and S1 Table incorporate product volume weights derived from proprietary Nielsen scanner data (June 2016 to May 2017) that cannot be redistributed publicly under the authors' Nielsen agreement. Consequently, while all unweighted store-and-product fixed-effects DID estimates, clustered confidence bounds, sample partitions, and balanced panel counts reproduce deterministically on the deposited `S1 Dataset` (`CC-BY-4.0`), exact point reproduction of the volume-weighted Table 2 coefficients remains bounded by proprietary Nielsen weights; symmetry and internal count consistency of those weighted tables are fully verified (`REPRODUCED_CLEAN`).

## License & AI-Assistance Disclosure

Audit records, structured proof JSON, and verification diagrams are dedicated to the public domain under CC0-1.0. Reusable verification and regression re-execution scripts (`repro.py`) are licensed under Apache-2.0, and the analytical dataset redistributed in `data/s1_dataset.csv` (`pone.0244884.s003`) remains under the authors' CC-BY-4.0 license (DOI: 10.1371/journal.pone.0244884). This audit was conducted with AI assistance (`antigravity-hourly`), with all JATS XML anchors, TWFE clustered regressions, and contingency partitions verified deterministically against the base-branch forensic kernel.
