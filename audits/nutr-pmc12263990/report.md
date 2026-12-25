# Audit Report: Walker et al. (2025), Nature Communications (PMC12263990)

## Target Work & Canonical Source Anchors

This audit examines "Activated GDF11/8 subforms predict cardiovascular events and mortality in humans," by Ryan G. Walker, Tomohiro Kato, Laura Ben Driss, Stephen A. Williams, Michael A. Hinterberg, Nebojsa Janjic, Amy D. Gelinas, Meredith A. Carpenter, Chandramohan Kattamuri, Joan E. Walter, Christian Mueller, Kourtney R. Mendello, Justis V. Gordon, Keenan A. Walker, Josef Coresh, Shalender Bhasin, Lee L. Rubin, Amy J. Wagers, Thomas B. Thompson, Peter Ganz, and Richard T. Lee, published in Nature Communications (2025; volume 16, article 6534; DOI 10.1038/s41467-025-61815-w; PMID 40664633; PMCID PMC12263990). The JATS XML records a received date of 2024-02-07, an accepted date of 2025-07-01, and a publication date of 2025-07-15 (510 days from receipt to acceptance), with zero handling-editor `<contrib>` entries populated in the XML.

All primary checks anchor to the canonical NCBI PMC JATS full-text XML (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12263990&retmode=xml`), retrieved 2026-12-25T12:24:52Z (2026-12-25 06:24:52 CST) with SHA-256 `ddee383448016a63ad7606e4b94d281e3cb79c3bfbe54b666c32a18d1dfa0062`.

Priority profiling (`priority_profile.json`) linked this paper to prior audited works solely at the funder and journal level, with zero author overlap: NIA NIH HHS (`clin-pmc13157340` and `clin-pmc7808620`, both carrying `CONTINGENCY_MARGIN_IMPOSSIBILITY` among confirmed codes, and clean control `ml-pmc12461088`), NHLBI NIH HHS (`ml-pmc6544023`, `prec-pmc10954546`, `prec-pmc8387338`, `psyc-pmc8939766`, and clean control `nutr-pmc13138925`), U.S. Department of Health & Human Services | National Institutes of Health (`ml-pmc9249733`), and Nature Communications (`appl-pmc7360574`, `appl-pmc8333364`, and `clin-pmc10984970`, plus four clean controls). In this audit, the same class of baseline contingency-table arithmetic discrepancy (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) recurs in Table 2 and its accompanying prose.

## Audited Claims & Verbatim Quotes

Three verified discrepancies anchor to canonical Table 2 and its introducing Results paragraph:

1. Table 2 Hypertension row (`//table-wrap[@id='Tab2']//tbody`):
```text
Hypertension Yes 3659 (66.2%) 1001 (73.6%) 2658 (63.8%) No 1867 (33.8%) 360 (26.4%) 1505 (36.2%)
```

2. Table 2 Sex row (`//table-wrap[@id='Tab2']//tbody`):
```text
Sex Male 2569 (46.5%) 735 (54.0%) 1834 (44.0%) Female 2957 (53.5%) 626 (46.9%) 2331 (56.0%)
```

3. Results prose introducing Table 2 (`//p[contains(.,'5,526')]`):
```text
The characteristics of these individuals are shown in Table 2 . Their overall 4 year event rate (24.7%) is similar to that of the larger meta-cohort (21.9%).
```

Three clean controls anchor to Table 2 Race, Table 1 composite event totals, and the Competing interests note:

- Table 2 Race (`//table-wrap[@id='Tab2']//tbody`): `Race White 4535 (82.1%) 1090 (80.1%) 3445 (82.7%) Black 917 (16.6%) 257 (18.9%) 660 (15.9%) Asian 25 (0.5%) 5 (0.4%) 20 (0.5%) Latine 46 (0.8%) 7 (0.5%) 39 (0.9%) Other / Unknown 3 (0.1%) 2 (0.1%) 1 (0.02%)`
- Table 1 No event (`//table-wrap[@id='Tab1']//tbody`): `No event (%) 102 (73.4%) 394 (50.3%) 3261 (80.0%) 1783 (74.0%) 1494 (89.2%) 2035 (80.7%) 9069 (78.1%)`
- Competing interests (`//notes[@id='FPar2']`): `The remaining authors declare no competing interests.`

## Deterministic Forensic Verification

Running the base-branch forensic kernel (`tools/verify_audit.py`) yields `FINDING_CONFIRMED` with verdict code `CONTINGENCY_MARGIN_IMPOSSIBILITY` across three Table 2 checks and `REPRODUCED_CLEAN` across three control checks:

- `chk-table2-hypertension-margin-impossibility`: In the 2x2 Hypertension matrix `[[1001, 2658], [360, 1505]]`, Row 1 (No) sums to `360 + 1505 = 1865`, falling 2 short of the printed row total `1867`. Column 1 (Endpoint = No Event) sums to `2658 + 1505 = 4163`, falling 2 short of `4165`. Exact percentage `1505 / 4165 = 36.134%` rounds to `36.1%`, not the printed `36.2%`. In the Event column, `1001 / 1361 = 73.549%` (printed `73.6%`) and `360 / 1361 = 26.451%` (printed `26.4%`) reflect a minor complement-rounding adjustment summing to `100.0%`.
- `chk-table2-sex-pct-impossibility`: All sex counts sum accurately (`2569 + 2957 = 5526`, `735 + 626 = 1361`, `1834 + 2331 = 4165`), but Female in the CVD Event column prints `626 (46.9%)`. Exact division yields `626 / 1361 = 45.996%`, which rounds to `46.0%`. The printed `46.9%` is off by 0.90 percentage points and causes the Event column sex percentages (`54.0% + 46.9%`) to sum to `100.9%`.
- `chk-table2-prose-event-rate-drift`: The prose introducing Table 2 states a 4-year event rate of `24.7%`, whereas Table 2 prints `1361 (24.6%)` and exact division gives `1361 / 5526 = 24.629%`, which rounds to `24.6%`.
- `chk-table2-race-contingency-clean`: All five Race rows satisfy row, column, and grand-total conservation (`N = 5526`) and exact 1-decimal total percentages.
- `chk-table1-composite-events-clean`: Composite event and no-event counts across all six cohorts sum to `2540 (21.9%)` and `9069 (78.1%)`, matching `N = 11,609`.
- `chk-coi-and-funding-clean`: The Competing interests section discloses GDF11/GDF8 patents, SomaLogic research support and aptamers, co-author SomaLogic affiliations, and advisory/grant relationships; zero known FundRef tobacco or food corporate parent omission was detected.

![Table 2 reported versus implied baseline values for PMC12263990](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Beyond the three kernel-verified contingency checks, exact deterministic arithmetic reveals three additional baseline reporting discrepancies in Tables 1 and 2, while downstream Cox regression estimates remain consistent:

First, Table 2 Total Age (`N = 5,526`) prints Mean `69.8 (SD 10.1)` and Median `71`. The exhaustive disjoint subgroups report Event (`n = 1,361`) Mean `76.7 (SD 6.8)`, Median `77`, and No Event (`n = 4,165`) Mean `73.6 (SD 6.5)`, Median `73`. Exact pooling produces Mean `74.363` years (rounded-input interval `[74.313, 74.413]`, off by 4.56 years from `69.8`) and SD `6.709` years (rounded-input interval `[6.660, 6.758]`, off by 3.39 years from `10.1`). For the combined median, at most `(4165 - 1) / 2 = 2,082` No-Event observations lie strictly below `73`, and at most `(1361 - 1) / 2 = 680` Event observations lie strictly below `77` (hence at most `680` lie below `73`). Thus at most `2,762` of `5,526` observations lie strictly below `73`, forcing the combined median (average of the 2,763rd and 2,764th order statistics) to fall in `[73, 77]`. The printed median `71` is mathematically impossible. Notably, the string `69.8 (10.1)` is identical to Table 1's full meta-cohort (`N = 11,609`) Age entry, consistent with a cell carried over from Table 1.

Second, for Hypertension = No in Table 2, replacing `1505` with `1507` restores exact row conservation (`360 + 1507 = 1867`), column conservation (`2658 + 1507 = 4165`), and percentage rounding (`1507 / 4165 = 36.182%`, rounding to `36.2%`).

Third, in Table 1, pooled No-Event follow-up across all six cohorts (`n = 9,069`) equals `1669.32` days (rounded-input interval `[1668.82, 1669.82]`, SD `554.91`), compared with printed `1674 (558)` days (a `+4.68`-day gap, exceeding rounding bounds). In Table 1 Race, HUNT3 (`139`), BASEL VIII secondary (`2,410`), and BASEL VIII primary (`1,675`) report `n/a`, yet the meta-cohort White cell prints `10,230 (88.2%)`. That count equals the known White sum (`652 + 3322 + 2032 = 6,006`) plus all `4,224` participants from the three `n/a` cohorts, and `10,230 / 11,609 = 88.121%` rounds to `88.1%`, not `88.2%`.

Fourth, log-scale checks across all Cox regression hazard ratios, 95% confidence intervals, and p-values in Tables 3 and 4 show consistency within standard rounding (for example, Table 3 Composite Model 2 GDF11/8: `HR = 0.735 (0.692-0.781)`, implied log-scale SE `0.0309`, expected CI `[-0.3684, -0.2474]`; Table 4 Dementia Model 3 GDF11/8: `HR = 0.663 (0.514-0.854)`, implied log-scale SE `0.1295`). The headline survival associations are unaffected by these baseline-table transcription errors.

## Falsification Checks & Alternative Explanations

We checked Table 1, Table 2, and Table 3 footnotes for missing-data exclusions or weighting notes; Table 2's footnote lists only abbreviations (`CVD`, `HDL`, `SD`, `BP`) with zero missingness note. We verified the cohort sum in the Results text (`4027 + 768 + 592 + 139 = 5,526`), confirming Table 2 is an exact unweighted subset of Table 1. We checked Table 2 HDL, Total Cholesterol, and Systolic BP pooled means/SDs, all of which match their reported Total column to within 0.04 units (and follow-up mean/SD matches `1737.56 [582.01]` vs. `1738 [582]`), confirming that only Age deviates among continuous rows. We checked Fig. 5 quartile sums (`11,609` each) and Fig. 6 age-group counts (`497 + 571 + 830 + 1111 + 1708 + 2830 + 2232 + 1830 = 11,609`), all exact. A search of the publication record identified no published correction, erratum, or retraction for DOI `10.1038/s41467-025-61815-w`.

Minor 0.05 to 0.1 percentage-point complement adjustments also appear in Table 2 Diabetes (Event: `647/1361 = 47.539%` printed `47.6%`, `714/1361 = 52.461%` printed `52.4%`) and Smoking Former (Event: `707/1361 = 51.947%` printed `52.0%`), which reflect rounding reconciliation rather than count errors and are not flagged as headline findings.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic and documentary consistency within the published Nature Communications JATS XML. Individual-level clinical and proteomic datasets from ARIC, HUNT3, EXSCEL, and BASEL VIII remain under restricted steering-committee access, so raw Cox regression models, Schoenfeld residual diagnostics, and proteomic assay pull-downs could not be re-executed. Experimental figure panels (Figs. 1 through 6) and supplementary files were not audited. ClinicalTrials.gov records for EXSCEL (`NCT01144338`, completed interventional trial) and BASEL VIII (`NCT01838148`, recruiting observational study) were examined only as background context because this paper performs secondary observational pooling rather than reporting a primary interventional trial endpoint. All findings describe observable published figures and calculations and imply no claim regarding authorship intent.

## License & AI-Assistance Disclosure

Audit records, structured proof JSON files, and local SVG diagrams in this bundle are dedicated to the public domain under `CC0-1.0`. Verification and reproduction scripts referenced from the repository are licensed under `Apache-2.0`. This audit was produced with automated computational assistance (`antigravity-hourly`) performing JATS XML parsing, deterministic Python verification via the repository's base-branch forensic kernel (`tools/verify_audit.py`), and report drafting, with all numeric claims checked against the SHA-256-pinned canonical XML source.
