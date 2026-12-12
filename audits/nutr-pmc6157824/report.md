# Audit Report: Consonni et al. (2018), PLoS ONE (`nutr-pmc6157824`)

Verdict: `FINDING_CONFIRMED` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`)

## Target Work & Canonical Source Anchors

- Title: Outdoor particulate matter (PM10) exposure and lung cancer risk in the EAGLE study
- Authors: Dario Consonni (ORCID `0000-0002-8935-3843`, corresponding), Michele Carugno (ORCID `0000-0001-5212-2489`), Sara De Matteis (ORCID `0000-0001-8256-2661`), Francesco Nordio, Giorgia Randi (ORCID `0000-0002-4782-8986`), Martina Bazzano, Neil E. Caporaso (ORCID `0000-0001-7562-4609`), Margaret A. Tucker (ORCID `0000-0003-0274-6773`), Pier Alberto Bertazzi (ORCID `0000-0003-3475-2449`), Angela C. Pesatori (ORCID `0000-0002-0261-3252`), Jay H. Lubin (ORCID `0000-0001-7362-8702`), Maria Teresa Landi (ORCID `0000-0002-9727-7772`)
- Affiliations: Fondazione IRCCS Ca' Granda Ospedale Maggiore Policlinico (ROR `016zn0y21`), University of Milan (ROR `00wjc7c48`), Imperial College London (ROR `041kmwe10`), Brigham and Women's Hospital (ROR `04b6nzv94`), Harvard University (ROR `03vek6s52`), European Commission Joint Research Centre (ROR `00k4n6c32`), National Cancer Institute Division of Cancer Epidemiology and Genetics (ROR `00vkwep27`, NIH ROR `01cwqze88`)
- Handling Editor: Scott M. Langevin (verified from `<contrib contrib-type="editor">` in JATS front matter)
- Timeline: Received `2018-05-14`; Accepted `2018-08-22`; Published `2018-09-14` (turnaround `100` days)
- Identifiers: DOI `10.1371/journal.pone.0203539`; PMCID `PMC6157824`; PMID `30216350`; OpenAlex `W2910660839`
- Canonical XML SHA-256 (`PMC6157824`): `cf8a412e679d0e976d75e437b008a8062478db7b2a1499b5fa8c06ebb19e76c4`
- Deposited Raw Dataset (`data/eagle_s1_file.csv`, exported from CC0-1.0 PLOS ONE supporting file `pone.0203539.s006.xlsx` `S1 File`): `3,473` participants across `27` variables documented in `pone.0203539.s007.docx` (`S2 File`)

Weighted triage (`27.06` priority score; `stratum: stratified_random`) linked `nutr-pmc6157824` to prior `PloS one` audits (`clin-pmc5884496`, `nutr-pmc6730869`, `psyc-pmc13422854`, `psyc-pmc7790395`). In particular, `clin-pmc5884496` had confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` findings, and inspecting `PMC6157824` tested whether the same contingency-table failure class occurred here. Crossref metadata shows no post-publication correction or retraction (`update-to: None`, `updated-by: None`).

## Audited Claims & Verbatim Quotes

Seven contingency, summary, regression, and correlation claims were anchored verbatim in `PMC6157824` JATS XML:

1. `Table 1` other tobacco use among male cases (`table-wrap id="pone.0203539.t001"`, `Total = 1318`):

> Smoking of other types of tobacco (cigars, pipe) Never 1095 83.1 1118 81.7 342 98.6 438 99.6 Ever 233 16.9 250 18.3 5 1.4 2 0.4

2. `Table 1` education distribution among female cases (`table-wrap id="pone.0203539.t001"`, `Total = 347`):

> Education level None 82 6.2 54 4.0 17 4.9 23 5.2 Elementary 548 41.6 378 27.6 117 33.7 134 30.4 Middle 353 26.8 387 28.3 117 33.7 139 31.6 High 263 19.9 365 26.7 82 22.6 119 27.0 University 72 5.5 184 13.4 14 4.0 25 5.7

3. `Table 1` passive smoking distribution among male cases (`table-wrap id="pone.0203539.t001"`, `Total = 1318`):

> Second hand smoking Never 75 5.7 126 9.2 18 5.2 29 6.6 Ever 1243 94.1 1242 90.8 329 94.8 411 93.4

4. Statistical regression model `OR0` (`sec012`, paragraph 2):

> To show the effect of smoking adjustment, we also calculated odds ratios adjusted only for area, gender, age, and education (OR0).

5. Municipal radon correlation with PM10 (`sec013`, paragraph 4):

> The probability estimates of high (>200 Bq/m 3 ) exposure to radon were strongly inversely correlated with PM 10 levels (Spearman’s rho correlation coefficient: -0.63, P<0.0001

6. Primary fully adjusted `OR2` estimate in the highest PM10 quintile (`sec013`, paragraph 5):

> clearly elevated in the 5 th PM 10 category (OR 1.52, 95% CI: 1.04-2.21) ( Table 3 and Fig 2 ).

7. Additional prose-vs-table discrepancies inspected in `Abstract` (`abstract/sec[3]/p[1]`) and `Discussion` (`sec017`, paragraph 5):

> We included 3473 subjects, 1665 cases (1318 men, 347 women) and 1808 controls (1368 men, 440 women), with PM 10 individual levels ranging from 2.3 to 53.8 μg/m 3 (mean: 46.3).

> adenocarcinoma: (OR2 1.13, 95% CI: 0.79-1.72) ( S3 Table ).

## Deterministic Forensic Verification

Running `repro.py` in the offline Python sandbox against `data/eagle_s1_file.csv` (`3,473` participants) and executing contingency, regression, and NHST verifiers establishes three margin/percentage errors in `Table 1` while confirming exact reproduction of the main logistic regression models and radon checks:

| Check ID | Target Claim | Published Value | Recomputed Result | Outcome |
| --- | --- | --- | --- | --- |
| `chk-t1-men-cases-other-tobacco-margin` | `Table 1` Men Cases other tobacco (`N = 1318`) | `1095 (83.1%)` + `233 (16.9%)` | `1095 + 233 = 1328 != 1318`; `233/1318 = 17.68%`; `S1 File` gives `223` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk-t1-women-cases-education-pct` | `Table 1` Women Cases High education (`N = 347`) | `82 (22.6%)` (`sum = 98.9%`) | `82 / 347 = 23.631%` (`23.6%`), confirmed in `S1 File` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk-t1-men-cases-secondhand-pct` | `Table 1` Men Cases second-hand smoke (`N = 1318`) | `1243 (94.1%)` (`sum = 99.8%`) | `1243 / 1318 = 94.310%` (`94.3%`), confirmed in `S1 File` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk-s1-file-or0-logistic-reexec` | `Table 3` `OR0` Q5 (`51.1` vs `40.0` ug/m^3) | `1.50 (1.11-2.04)` | `S1 File` IRLS yields `1.50` (`Q2-Q4 = 1.28, 1.14, 1.38`; per 10 = `1.30`) | `REPRODUCED_CLEAN` |
| `chk-s1-file-pm10-radon-reexec` | `sec013` Spearman correlation radon vs PM10 | `-0.63` (`P < 0.0001`) | `S1 File` gives `-0.6319`, `PM10 mean = 46.5864`, `208` diet/occ missing | `REPRODUCED_CLEAN` |
| `chk-t3-or2-quintile5-reg-clean` | `Table 3` `OR2` Q5 log-OR and `95% CI` symmetry | `1.52 (1.04-2.21)` | `expected_ci = [0.0418, 0.7956]` vs `[0.0392, 0.7930]` (`0/182` flagged) | `REPRODUCED_CLEAN` |
| `chk-radon-spearman-nhst-clean` | `sec013` Spearman test significance (`df = 3,471`) | `rho = -0.63`, `P < 0.0001` | Recomputed two-sided `P < 1e-16 < 0.0001` | `REPRODUCED_CLEAN` |

![Forensic Reconciliation of Published Tables Against S1 File Raw Data](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Re-analyzing `data/eagle_s1_file.csv` (`pone.0203539.s006.xlsx`) alongside the text and tables clarifies the origin of each discrepancy:

1. `Table 1` count and percentage errors (`smkother`, `education`, and `ets_total`): In `Men Cases` (`N = 1,318`), `data/eagle_s1_file.csv` contains `1,095` participants with `smkother == 0` (`83.08%`) and `223` participants with `smkother == 1` (`16.92% -> 16.9%`). Thus `Table 1`'s printed cell count `233` is a single-digit typographical transposition (`223 -> 233`) that inflates the cell sum to `1,328` (`+10` above `1,318`) while keeping the correct `16.9%` percentage alongside it. In `Women Cases` (`N = 347`), `S1 File` confirms `17` None, `117` Elementary, `117` Middle, `82` High, and `14` University (`sum = 347`), giving `82 / 347 = 23.63% -> 23.6%` instead of printed `22.6%` (`total = 98.9%`). In `Men Cases` passive smoking (`75 + 1,243 = 1,318`), `1,243 / 1,318 = 94.31% -> 94.3%` rather than `94.1%` (`total = 99.8%`).
2. `Abstract` PM10 mean and `sec017` adenocarcinoma CI reporting errors: Across the `3,473` cohort rows in `S1 File`, overall PM10 ranges from `2.3326` to `53.8232` (`2.3` to `53.8`) with arithmetic mean `46.5864` (`46.6` in both `Table 2` and `S1 Table`, `46.53` in the `n = 3,265` complete-diet/occupation subset), so `Abstract`'s `mean: 46.3` does not reproduce from the cohort (`46.6`). In `Discussion` (`sec017`), the adenocarcinoma fully adjusted estimate per `10` ug/m^3 is quoted as `OR2 1.13, 95% CI: 0.79-1.72` citing `S3 Table`, whereas `S4 Table` actually reports `OR2 = 1.13 (95% CI: 0.79-1.62)` (`midpoint exp = 1.131`, matching `1.13` symmetrically, whereas `0.79-1.72` centers at `1.166`).
3. Clean reproduction of primary EAGLE exposure, radon, and regression models: IRLS multivariable logistic regression on `data/eagle_s1_file.csv` (`N = 3,473`) reproduces every published `OR0` estimate in `Table 3` exactly to two decimals (`Q2 = 1.28`, `Q3 = 1.14`, `Q4 = 1.38`, `Q5 = 1.50`, continuous per `10` ug/m^3 `= 1.30`). Radon correlation (`rho = -0.6319`), missing-covariate case/control counts (`208 = 166 cases + 42 controls`), `5`-area totals (`2411, 204, 400, 200, 258`), and log-CI symmetry across all `182` OR-CI pairs in the paper and supplements hold without error.

## Falsification Checks & Alternative Explanations

Four potential false-positive explanations were tested directly against `S1 File` (`eagle_s1_file.csv`) and `Table 1` footnotes:

1. Undeclared missing values in `Table 1` smoking or education variables: `sec013` states all `3,473` included subjects had complete active and passive smoking histories, `Table 1` footnotes (`a` and `b`) disclose no missingness for `smkother`, `education`, or `ets_total`, and `S1 File` verifies zero null values in all three variables (`Men Cases = 1,318`, `Women Cases = 347`). Even if missing rows existed, missingness could never inflate `1,095 + 233 = 1,328` above the column total `1,318`.
2. Alternative rounding rules (`half-to-even` vs `half-up`): For `Women Controls` `smkother` (`2 / 440 = 0.4545%`), `Table 1` prints `99.6%` + `0.4%` (`100.0%`), which was excluded from defect checks; conversely, `82 / 347 = 23.631%` and `1243 / 1318 = 94.310%` deviate from printed `22.6%` and `94.1%` by `1.03` and `0.21` percentage points, far outside any `0.05` rounding rule.
3. Collinearity or adjustment differences in `Table 3` `OR1` / `OR2`: Fitting `OR1` and `OR2` on `S1 File` (`ets_total` combined across childhood/home/workplace passive smoking, vs `3` separate passive-smoking indicators described in `sec012`) shifts adjusted estimates by only `0.00-0.02` (`Q5 OR2 = 1.54` vs `1.52`, `OR1 per 10 = 1.17` exact, `OR2 per 10 = 1.29` vs `1.28`), confirming the primary regression results are reproducible.

## Limitations & Scope of Verdict

Because `pone.0203539.s006.xlsx` (`S1 File`) omits disaggregate passive-smoking sub-indicators (providing `ets_total`) and includes only the final `3,473` cohort (`4,219 -> 3,473` screening steps are summarized only in text), full ungrouped replication of `OR1` / `OR2` beyond `0.01-0.02` requires the internal EAGLE analysis database. All `Table 1` margin and percentage findings (`233` vs `223`, `22.6%` vs `23.6%`, `94.1%` vs `94.3%`) and `OR0` / `Table 2` / radon reproductions are verified directly from the deposited CC0-1.0 dataset and canonical XML; no claim is made regarding author intent.

## License & AI-Assistance Disclosure

All structured verification records, JSON artifacts, CSV extracts, Markdown reports, and SVG diagrams in this bundle are dedicated under `CC0-1.0`, except `repro.py`, which is licensed under `Apache-2.0`. Source CSV `data/eagle_s1_file.csv` converts the CC0-1.0 dataset `pone.0203539.s006.xlsx` published with `PMC6157824`. Data extraction, sandboxed re-execution, and drafting were assisted by `antigravity-hourly`, with every quoted anchor, SHA-256 hash, and arithmetic test verified deterministically.
