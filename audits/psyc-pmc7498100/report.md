# Forensic Audit Report: psyc-pmc7498100

This audit evaluates Kaufman, Niles, Kroll, Bi, and Holick (2020), "SARS-CoV-2 positivity rates associated with circulating 25-hydroxyvitamin D levels", published in PLoS ONE (DOI `10.1371/journal.pone.0239252`, `PMCID: PMC7498100`, `PMID: 32941512`, `OpenAlex: https://openalex.org/W3086048794`, published September 17, 2020). Across six deterministic kernel checks covering cohort attrition margins, vitamin D subgroup splitting, multivariable log-odds confidence interval consistency, offline odds-ratio reconstruction, and conflict-of-interest screening, the overall verdict is `REPRODUCED_CLEAN`.

## Target Work & Canonical Source Anchors

Catalog priority selection on December 11, 2026 at `13:00:13 CST` (`2026-12-11T19:00:13Z`) assigned `psyc-pmc7498100` a priority score of `33.28` (`impact = 14.73`, `detect = 10.38`, `assoc = 8.17`). In `priority_profile.json`, `confirmed_links` lists four prior `PloS one` audits with confirmed findings (`clin-pmc5884496` for contingency margin impossibility and registered endpoint divergence, `nutr-pmc6730869` for regression odds-ratio CI impossibility, `psyc-pmc13422854` for p-value decision mismatch and CI-F contradiction, and `psyc-pmc7790395` for bounded distribution infeasibility and margin impossibility), alongside two clean `PloS one` controls (`appl-pmc7781485`, `psyc-pmc9439250`) and two unaudited author-linked records (`nutr-pmc7875132`, `clin-pmc6881448`). Targeted checks tested each of those confirmed `PloS one` failure classes on `psyc-pmc7498100`, and none recurred.

Two canonical sources anchor this bundle:

1. `pmc_pmc7498100` (`PMC7498100_fullText.xml`, `114,621` bytes, SHA-256 `a8cf8e015b830e1a1c61b1a543d20a0a4511f2d0062b11529860163bece84c8a`): Europe PMC JATS XML containing five authors in `contrib-group[1]` (`Kaufman Harvey W.`, `Niles Justin K.`, `Kroll Martin H.`, `Bi Caixia`, and corresponding author `Holick Michael F.`, ORCID `0000-0001-6023-9062`) and one handling editor in `contrib-group[2]` (`Sakamuri V. Reddy`, `contrib-type="editor"`, Charles P. Darby Children's Research Institute). Editorial dates record receipt on July 29, 2020, acceptance on September 3, 2020 (`36`-day review window), and publication on September 17, 2020.
2. `openalex_psyc_pmc7498100` (`2,890` bytes canonical snapshot, SHA-256 `889e268d1e7704df3f53261ecc8c7f58247c01c9bc38867741c9649153beec71`): OpenAlex metadata (`W3086048794`, `cited_by_count = 459`, `is_retracted = false`); Crossref also shows zero retraction, correction, or erratum updates.

## Audited Claims & Verbatim Quotes

Primary cohort counts, subgroup margins, Table 1 odds ratios, and competing-interest statements anchor directly to canonical XML XPaths:

1. Cohort exclusions (`//body/sec[title='Results']/p[1]`): `"Our potential cohort included 218,372 patients. After excluding patients with missing residential zip code data (n = 26,387) or inconclusive SARS-CoV-2 NAAT results (n = 206), results from 191,779 (87.8%) patients remained for analysis."` Subtracting `26,387 + 206 = 26,593` from `218,372` yields `191,779` (`87.822%`, printed `87.8%`).
2. High-level 25(OH)D plateau split (`//body/sec[title='Results']/p[2]`): `"SARS-CoV-2 positivity rates were similar between the 4,016 patients with values 55-59 ng/mL (6.0%, 95% C.I. 5.2-6.7%) and the 8,305 patients with higher values (5.9%, 95% C.I. 5.4-6.4%). ... Similarly, the SARS-CoV-2 positivity rate was lower in the 12,321 patients with 25(OH)D values ≥55 ng/mL (5.9%, 95% C.I. 5.5-6.4%) than in patients with adequate values (difference 27%; p<0.001)."` Summing `4,016 + 8,305` equals `12,321` identically, and `(8.1 - 5.9) / 8.1 = 27.16%` matches `27%`.
3. Table 1 regression estimates (`//table-wrap[@id='pone.0239252.t001']`): Reports unadjusted and adjusted odds ratios with 95% CIs for `25(OH)D (per ng/mL increment)` (`0.979 [0.977-0.980]` and `0.984 [0.983-0.986]`), sex (`1.26 [1.22-1.31]` and `1.24 [1.20-1.28]`), age `>=60` (`0.74 [0.71-0.76]` and `0.84 [0.81-0.87]`), latitudes (`Northern 2.43 [2.32-2.54]` and `2.66 [2.54-2.79]`; `Central 1.17 [1.12-1.23]` and `1.22 [1.16-1.28]`), and zip-code race/ethnicity (`Black 2.04 [1.93-2.17]` and `2.03 [1.91-2.15]`; `Hispanic 1.61 [1.54-1.67]` and `1.95 [1.87-2.04]`), noting `188,028` complete cases (`98%` of included patients).
4. Competing interests (`//fn[@id='coi001']`): `"Competing Interests: HWK, JKN, MHK, and CB are employees of Quest Diagnostics. HWK, MHK and CB own stock in Quest Diagnostics. MFH is a consultant to Quest Diagnostics and was on the speakers’ bureau for Abbott Inc. and Hyatt Pharmaceutical Industries Company PLC."` Cross-checking companion XMLs `PMC7875132` (`Kaufman` and `Niles`) and `PMC6881448` (`Holick`) confirms identical Quest Diagnostics employment and identical consulting and speakers' bureau entities.

## Deterministic Forensic Verification

```text
Check ID                         Kernel                  Verdict           Key Output
chk-reexecution-cohort-and-ors   reexecution_sandbox     REPRODUCED_CLEAN  adj_complete_case_n=188028.0 (tol=0.0); 14/14 Wald CIs
chk-cohort-attrition-contingency contingency             REPRODUCED_CLEAN  191779+26387+206=218372 (87.8%)
chk-vitd-plateau-contingency     contingency             REPRODUCED_CLEAN  4016+8305=12321 (>=55 ng/mL bin conservation)
chk-table1-adj-25ohd-or          regression_consistency  REPRODUCED_CLEAN  OR=0.984 (0.983-0.986), SE=0.00078, asym=0.0010
chk-table1-adj-north-lat-or      regression_consistency  REPRODUCED_CLEAN  OR=2.66 (2.54-2.79), SE=0.02395, asym=0.0016
chk-coi-and-funding-clean        funding_coi             REPRODUCED_CLEAN  Quest salaries/stock and Holick consulting disclosed
```

Inside the network-disabled `reexecution_sandbox`, [repro.py](repro.py) verifies all entries across `data/cohort_subgroups_and_positivity.csv` and `data/table1_odds_ratios.csv`. Reconciling subgroup totals (`191,779` included minus `130,473` female minus `61,305` male gives `1` missing sex; `191,779` minus `67,667` age `>=60` minus `120,362` age `<60` gives `3,750` missing age) reproduces the Table 1 complete-case footnote count (`191,779 - 1 - 3,750 = 188,028`, or `98.04%`) to zero error. Across all 14 published binomial positivity rates and Wald 95% CIs (`9.3%`, `10.1%`, `12.5%`, `8.1%`, `6.0%`, `5.9%`, `5.9%`, `15.7%`, `12.8%`, `7.2%`, `10.2%`, `7.7%`, `10.7%`, `8.7%`), exact integer numerators satisfy both the 1-decimal percentage and the 1-decimal CI endpoints simultaneously. Across all 14 Table 1 odds ratios, every point estimate falls inside its printed 95% CI with log-odds half-width asymmetry bounded at `0.0147` or lower (`SE` range `0.00078` to `0.03020`).

![Audit verification summary for psyc-pmc7498100](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To test whether Table 1 unadjusted odds ratios could diverge from Results subgroup counts via selective reference grouping, counterfactual reconstruction modeled the `"All other zip codes"` reference stratum (`191,779 - 9,529 Black - 26,242 Hispanic = 156,008`). At total cohort positivity consistent with `9.3% (95% CI 9.2-9.5%)` (specifically `17,900 / 191,779 = 9.3337%`), removing `1,496` Black (`15.7%`) and `3,359` Hispanic (`12.8%`) positive cases leaves `13,045` cases among `156,008` reference patients (`8.36%`), yielding 2x2 unadjusted odds ratios of `2.041` for Black non-Hispanic (`Table 1: 2.04 [1.93-2.17]`) and `1.609` for Hispanic (`Table 1: 1.61 [1.54-1.67]`). Similarly, pairing reported sex positivities (`10.7%` vs `8.7%`) gives `OR = 1.265` (`Table 1: 1.26 [1.22-1.31]`), and pairing age positivities (`7.7%` vs `10.2%`) gives `OR = 0.734` (`Table 1: 0.74 [0.71-0.76]`). None of the four `PloS one` confirmed-defect mechanisms (table margin overflow, point-outside-CI, SE/F-statistic contradiction, or `alpha = 0.05` decision reversal) appears in these tables.

## Falsification Checks & Alternative Explanations

Four potential anomalies identified during full-text and asset review were falsified before confirming `REPRODUCED_CLEAN`:

1. Inverted SI conversion factor (`Results p[3]`, `Table 1 footnote`, `Fig 1`, `Fig 2`, `Fig 3` captions): Five locations print `"SI conversion factor: 1 ng/mL = 0.400641 nmol/L"`. Because the molecular weight of 25-hydroxyvitamin D3 (`C27H44O2`) is `400.64 g/mol`, the exact factor is `1 nmol/L = 0.400641 ng/mL`, making `1 ng/mL = 2.4960 nmol/L` (`1 / 0.400641`). Because every summary mean, cutoff (`<20`, `30-34`, `55-59`, `>=60`), polynomial curve fit, and regression increment (`per ng/mL`) was analyzed and displayed strictly in `ng/mL` without invoking the inverted footnote text, no statistical result depends on this factor.
2. Apparent `191,778` vs `191,779` sex denominator difference (`Results p[4]`): Summing `130,473` female plus `61,305` male patients equals `191,778` (`1` short of `191,779`). Cross-checking age sums (`67,667 + 120,362 = 188,029`, leaving `3,750` missing age) against the Table 1 complete-case footnote (`188,028`) confirms `1` missing sex plus `3,750` missing age (`191,779 - 1 - 3,750 = 188,028`), reconciling every patient count.
3. High binned polynomial `R^2 = 0.96` (`Fig 1`) compared with low logistic `R^2 = 0.024` and `H-L Fit p = 0.003` (`Table 1`): Methods `sec[2]/sec[5]/p` and `Discussion p[4]` explicitly state that `R^2 = 0.96` fits `2-ng/mL` bin aggregates whereas Table 1 models `188,028` individual binary tests where large sample size drives goodness-of-fit sensitivity.
4. Clerical typo and reviewer COI correspondence: `Discussion p[2]` contains one transposition (`"SASR-CoV-2"`), and `precheck_leads.json` extracts two review-letter snippets from `sub-article` peer-review XML nodes reflecting PLOS editorial requests that produced the complete published `coi001` statement and the Quest health-privacy exemption note verified in `S1.docx`.

## Limitations & Scope of Verdict

Because Quest Diagnostics withholds the `191,779`-row patient-level dataset under federal health-privacy and corporate data-security policy (confirmed in `pone.0239252.s001.docx`), this audit could not re-fit the multivariable logistic regression (`Table 1`), binned second-order polynomial regressions (`Figs 1-3`), or Hosmer-Lemeshow goodness-of-fit test on raw individual observations. Within the verified scope of canonical JATS XML (`PMC7498100_fullText.xml`), Figures 1 through 3, `S1.docx` editorial correspondence, OpenAlex metadata, and co-authored comparator XMLs (`PMC7875132`, `PMC6881448`), all demographic partitions, subgroup CIs, unadjusted and adjusted Table 1 odds-ratio bounds, and COI disclosures pass under `REPRODUCED_CLEAN`, subject to the documented reciprocal SI unit-conversion error (`1 ng/mL = 0.400641 nmol/L` vs `2.4960 nmol/L`) and one text typo (`"SASR-CoV-2"`).

## License & AI-Assistance Disclosure

Audit prose (`report.md`), canonical source snapshots (`source_snapshot.json`), proof records (`proof.json`), verification diagrams (`diagrams/mechanism.svg`), and extracted tables in `data/` are dedicated to the public domain under `CC0-1.0`. The offline verification script ([repro.py](repro.py)) is licensed under `Apache-2.0`, while underlying published figures and XML text remain under the original `CC-BY-4.0` PLOS ONE license (`DOI: 10.1371/journal.pone.0239252`). Audit execution, XML anchoring, and report drafting were assisted by `antigravity-hourly` and verified deterministically against the base-branch verification suite.
