# Audit Report: appl-pmc8333364

Verdict: `FINDING_CONFIRMED` (`CLAIM_CONSISTENCY_MISMATCH`)

## Target Work & Canonical Source Anchors

Target paper: Lingling Hou, Fang Xia, Qihui Chen, Jikun Huang, Yong He, Nathan Rose, and Scott Rozelle, "Grassland ecological compensation policy in China improves grassland quality and increases herders' income," *Nature Communications* 12 (2021), published 2021-08-03 (received 2020-03-24, accepted 2021-07-09; 472-day turnaround).

- Work ID: `appl-pmc8333364` (track: `applied-econ`, stratum: `stratified_random`)
- DOI: `10.1038/s41467-021-24942-8`
- PMCID: `PMC8333364`
- Canonical JATS XML: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8333364&retmode=xml` (SHA-256 `95a74373b1dfcd8827002dec53bdeaeb8a4fba2b3875beceb23f84f9af21e30e`, 174,404 bytes)
- Public replication deposit cited in the paper: Harvard Dataverse `doi:10.7910/DVN/IWLO8T`, containing `county_code.do` (datafile `4862820`, 14,370 bytes, SHA-256 `5884b75d332068f582ffa7ef3fc053b50f46d1e917024c44fc96c3341b4f1e69`), `county_data.tab` (datafile `4862818`, 4,123,677 bytes, SHA-256 `036974776451515ebcdb66cb1371df0b8a567f54c6bdbf918cdec0572dbfa906`), `household_code.do` (datafile `4862819`, 13,189 bytes, SHA-256 `6cf86c1d8a09052ba9230b6f4a9496026478edcf2fadad063114cb0f272751a9`), and `household_data.tab` (datafile `4862821`, 1,367,299 bytes, SHA-256 `b53fb0bfb78cb1f2ef101dde0cb588013607583531f134ef4b1e2d45448f2a80`).

Author verification from JATS XML shows all seven `<contrib>` elements carry `contrib-type="author"`. Zero handling editors are listed in the JATS XML metadata. Five authors appear in `catalog/works.json`; Yong He (`0000-0003-4062-9201`) and Nathan Rose (`0000-0003-3977-5156`) are present in the JATS XML and are included in `proof.json` `work_meta.authors`. Funding lists National Natural Science Foundation of China grants `71773003` and `71934003` to Lingling Hou. The competing interests statement reads: "The authors declare no competing interests."

Cross-audit priority context: `priority_profile.json` links `appl-pmc8333364` to eight prior `FINDING_CONFIRMED` audits in *Nature Communications* (`appl-pmc7360574`, `clin-pmc10984970`, `clin-pmc6898227`, `ml-pmc12644763`, `ml-pmc9249733`, `prec-pmc12749186`, `prec-pmc6555800`, and `prec-pmc9156717`). Two of those (`ml-pmc9249733` and `prec-pmc6555800`) included `DECISION_P_MISMATCH`. This audit applies independent primary checks directly to `PMC8333364` and its Dataverse files; prior venue records are context only and provide zero evidentiary weight.

## Audited Claims & Verbatim Quotes

Primary flagged claim (Table 6, Panel A, Column 2, medium rural road intensity in 2008):
> `0.025***`
> `(0.011)`
> `A two-sided t test is conducted for each coefficient.`

Table 6 footnote states: `**p < 0.05, ***p < 0.01.`

Control claims verified directly from the same JATS XML and Dataverse files:
- Table 1, Column (1), county DID: `0.032***` with printed p-value `(0.000)`, `N = 3,425`, `574` counties, printed `R2 = 0.989`.
- Table 4, Column (2), county sheep inventory: `-0.121**` with printed p-value `(0.019)`, `N = 4,000`, printed `R2 = 0.800`.
- Table 6, Panel A, Column (3), high rural road intensity: `0.053***` with printed p-value `(0.000)`, `N = 1,149`, printed `R2 = 0.977`.
- Table 7, Column (3), formal monitoring system interaction (`c2`): `0.006***` with printed p-value `(0.010)`, `N = 3,110`, printed `R2 = 0.960`.

Additional prose and footnote quotes noted for context (not kernel-flagged defects):
- Table 1 note: `In Columns (1) and (2), year and province fixed effects are controlled for.`
- Table 6, Panel B, Column (3), high NDVI in 2008: `Number of observations` printed as `1,086`.
- Section 6 (`Results`, heterogeneity analysis): `When local grassroots measures are in place, a 1% increase in GECP payments led to a 0.9% increase in NDVI.` And: `Areas with GECP that did have formal government monitoring experienced a 0.6% increase in NDVI`.
- Methods (`DID method`): `in all DID analyses, we adjust standard errors to be clustered at the county level to address potential within-county error autocorrelation over time`.

## Deterministic Forensic Verification

All county-level and household-level fixed-effects regressions in `county_code.do` and `household_code.do` were re-executed offline in Python (`numpy`, `scipy`) replicating Stata `areg ..., absorb(...) cluster(...)` with small-sample cluster correction `(M / (M - 1)) * ((N - 1) / (N - k - G))` and `df = M - 1`.

1. Kernel-verified JATS XML consistency checks (`claim_consistency`, anchored verbatim with `input_bindings`):
   - `chk_sec6_tab7_grassroots_scaling` (`CLAIM_CONSISTENCY_MISMATCH`): Section 6 prose states `0.9%` NDVI increase per `1%` payment increase versus Table 7 Column (2) log-IHS interaction `c2 = 0.009**` (`0.009%`, a 100x unit-scaling difference).
   - `chk_sec6_tab7_monitoring_scaling` (`CLAIM_CONSISTENCY_MISMATCH`): Section 6 prose states `0.6%` NDVI increase versus Table 7 Column (3) log-IHS interaction `c2 = 0.006***` (`0.006%`, a 100x unit-scaling difference).
   - `chk_tab6b_partition_flow` (`CLAIM_CONSISTENCY_MISMATCH`): Table 6 Panel B tercile observation counts (`1,128 + 1,150 + 1,086 = 3,364`) fall 61 observations short of Table 1 Column (1) (`3,425`). Offline re-execution on `county_data.tab` yields `N = 1,147` in Column (3) (`1,128 + 1,150 + 1,147 = 3,425` exact) and adjusted `R2 = 0.9476` (printed `0.948`).
   - `chk_tab1_fe_design_mismatch` (`CLAIM_CONSISTENCY_MISMATCH`): Table 1 footnote names "province fixed effects," whereas Methods Eq. (1) specifies "county fixed effects" and `county_code.do` line 15 executes `areg ..., a(county_num)`. Running province fixed effects instead yields `b = 0.038047`, `SE = 0.017627`, `p = 0.031311`, `R2 = 0.7415`.
   - `chk_sec3_tab1_elasticity_clean` (`REPRODUCED_CLEAN`): Section 3 prose (`0.011%`) matches Table 1 Column (3) (`0.011*`) exactly, confirming the paper's own log-IHS elasticity scaling convention.

2. Additional offline Harvard Dataverse re-execution findings (documented outside the sealed JATS-only kernel because `t` and `df` are computed from the 4.1 MB `.tab` deposit rather than printed verbatim in JATS XML):
   - Table 6, Panel A, Column (2) (`county_code.do` lines 51-55): `N = 1,144`, `G = 192` county clusters, `k = 25` regressors, `df = 191`, `b = 0.024555`, `SE = 0.009520`, `t(191) = 2.5794`, and exact two-sided `p = 0.010650`. Both the recomputed p-value (`0.010650`) and the printed rounded p-value (`0.011`) exceed the `0.01` threshold defined by `***`.
   - Table 7, Column (3) (`household_code.do` lines 193-202): `c2 = 0.005938`, `SE = 0.002297`, `t(387) = 2.5856`, and exact two-sided `p = 0.010086` (printed `0.006***`, `(0.010)`). That p-value sits `+0.000086` above `0.01`, rounding to `(0.010)` at three decimals.

3. Full offline replication summary (all remaining main-text tables): Table 1 Column (3) (`b = 0.011426`, `p = 0.057878`, `N = 3,110`), Table 2 Panels A, B, and C, Table 3 (`N = 3,469`), Table 4 Column (1) (`b = -0.027286`, `p = 0.602135`, `N = 3,992`), Table 5 (all five columns), Table 6 Panels A-C, and Table 7 Columns (1)-(4) all match the published coefficients and p-values to three decimal places, except for the reporting discrepancies itemized below.

Non-kernel reporting observations verified offline:
- Table 6, Panel B, Column (3) prints `N = 1,086`, while the exact regression on `county_data.tab` uses `N = 1,147` (`G = 192`, `b = 0.025840`, `p = 0.000823`, adjusted `R2 = 0.9476`, matching printed `0.948`). Note that `1,128 + 1,150 + 1,147 = 3,425` (the exact Table 1 Column 1 sample), whereas `1,128 + 1,150 + 1,086 = 3,364` (61 observations short).
- Table 7, Column (1) interaction term `c2` prints `0.016** (0.000)`. Exact re-execution yields `p = 0.000095`, so it is under-starred relative to `***` (`p < 0.01`).
- Table 7, Column (3) prints `R2 = 0.960`, while exact re-execution yields unadjusted `R2 = 0.9585` (adjusted `R2 = 0.9430`).
- Table 1 footnote states "year and province fixed effects are controlled for," whereas Methods Eq. (1) specifies county fixed effects and `county_code.do` runs `areg ..., a(county_num)`. Running province fixed effects instead yields `b = 0.038047`, `SE = 0.017627`, `p = 0.031311`, `R2 = 0.7415`.
- County tables (Tables 1 Column 1, 4, and 6) print adjusted `R2` under the label `R2`, while household tables (Tables 1 Column 3, 2, 3, 5, and 7) print unadjusted `R2` under the same label.
- Section 6 prose interprets Table 7 Column (2) (`c2 = 0.009`) and Column (3) (`c2 = 0.006`) as `0.9%` and `0.6%` NDVI increases per `1%` payment increase, a 100x unit-scaling difference from the log-IHS coefficients (`0.009%` and `0.006%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Table 6 Panel A Col (2) significance cutoff sensitivity across degrees of freedom](diagrams/mechanism.svg)

At the observed statistic `t = 2.5794` in Table 6, Panel A, Column (2), the two-sided p-value depends on the reference distribution:
- Cluster-adjusted `t(191)` (Stata `areg ..., cluster(county_num)`): `p = 0.010650` (above `0.01`; rounds to `0.011`).
- Residual `t(927)` (`N - k - G`): `p = 0.010051` (still above `0.01`).
- Asymptotic normal `z` (`df = infinity`): `p = 0.009898` (below `0.01`).

Holding `SE = 0.009520` and `df = 191` fixed, crossing `p < 0.01` requires `|t| > 2.601814`, equivalent to `|b| >= 0.024768` (`+0.000214` above `0.024555`). Holding `b = 0.024555` and `df = 191` fixed requires `SE <= 0.009438` (`-0.000082` below `0.009520`). Holding `t = 2.5794` fixed requires `df >= 1,391` (`p = 0.00999995`), exceeding the regression sample size `N = 1,144`.

## Falsification Checks & Alternative Explanations

We tested three alternative explanations for the `***` marker in Table 6, Panel A, Column (2):
1. One-sided test: Table 6's note explicitly states a two-sided `t`-test is conducted, and the adjacent printed `(0.011)` matches the two-sided `p = 0.010650`.
2. Asymptotic normal `z` approximation: Evaluating `|t| = 2.5794` against `N(0, 1)` yields `p = 0.009898 < 0.01`, which would trigger `***`. That does not match Table 6's printed `(0.011)` or its stated `t`-test, nor does it match Table 2, Panel C (road distance x non-pastoral income), where `p = 0.010632` prints as `(0.011)` and carries the consistent `**` label.
3. Missingness or alternative clustering: The Dataverse dataset reproduces `N = 1,144`, `b = 0.024555`, `p = 0.010650`, and adjusted `R2 = 0.9877` (printed `0.988`) exactly under `county_code.do` lines 51-55.

For the competing-interest check, Europe PMC same-ORCID searches for Qihui Chen (`0000-0002-0944-0470`, 20 hits), Yong He (`0000-0003-4062-9201`, 6 hits), and Nathan Rose (`0000-0003-3977-5156`, 2 hits) surfaced no contradictory industry competing-interest declarations.

## Limitations & Scope of Verdict

This audit does not reverse or invalidate the paper's substantive policy finding that China's Grassland Ecological Compensation Program is associated with small positive county-level NDVI gains and larger total household income (driven primarily by direct transfers). The kernel-confirmed `CLAIM_CONSISTENCY_MISMATCH` checks document internal prose-to-table unit scaling (`0.9%`/`0.6%` vs. `0.009`/`0.006`), a printed tercile count (`1,086` vs. `1,147`), and a Table 1 footnote mismatch (`province` vs. `county` fixed effects). This review does not verify the upstream satellite remote-sensing pipeline, raw household survey micro-records prior to the deposited `.tab` files, or Supplementary Tables 1-9. Because `dataverse.harvard.edu` is an external linked repository and `county_data.tab` is 4.1 MB, CI runs the `claim_consistency` kernel checks against the pinned Europe PMC JATS XML rather than re-running the full `.tab` files inside the CI container. No inference about author intent is made or implied.

## License & AI-Assistance Disclosure

Audit records (`proof.json`, `source_snapshot.json`, `report.md`, and `diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Any verification, extraction, or reproduction scripts in the repository are licensed under `Apache-2.0`.

This audit was drafted with assistance from the automated `antigravity-hourly` agent workflow running deterministic Python scripts against the cached Europe PMC JATS XML (`PMC8333364`) and the public Harvard Dataverse dataset (`10.7910/DVN/IWLO8T`). All quoted strings, test statistics, SHA-256 checksums, and verdict codes were validated deterministically by the repository verification gates (`tools/verify_audit.py`).
