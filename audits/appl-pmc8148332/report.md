# Audit Report: Taxed and untaxed beverage intake by South African young adults after a national sugar-sweetened beverage tax: A before-and-after study.

- Work ID: `appl-pmc8148332`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1003574`
- PMCID: `PMC8148332`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8148332` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8148332&retmode=xml` (SHA-256: `75ea6cedb35e301c2d76df9a83effaacd1dba29c2d898e96efa89a1367c27af0`)

Essman et al. (2021) evaluate South Africa's April 2018 sugar-content-based Health Promotion Levy using repeat cross-sectional 24-hour dietary recalls from adults aged 18–39 years in Langa township near Cape Town. Pre-tax recruitment in February–March 2018 yielded 2,481 recalls, with 22 dropped for reporting below 400 kcal/day (`n = 2,459`); post-tax recruitment in February–March 2019 yielded 2,507 recalls, with 18 dropped (`n = 2,489`). Beverage intakes (sugar in g/capita/day, energy in kcal/capita/day, and volume in ml/capita/day) were estimated in Stata 16 using a two-part model (`twopm`: probit for any intake, gamma GLM with log-link conditional on positive intake) adjusted for age, sex, weekday versus weekend, average daily temperature, and Living Standards Measure (LSM) category. JATS editorial metadata record manuscript receipt on 2020-08-06, acceptance on 2021-02-24 after three decision rounds (202-day turnaround), and publication on 2021-05-25.

## Audited Claims & Verbatim Quotes

- Results reformulation energy claim for untaxed beverages (`pmc_pmc8148332`, `.//sec[@id='sec018']`):
  > "post-tax period (+33.9%). When accounting for reformulation, there was less of an increase, to 135 (+27.5%) kcal/capita/day (95% CI 76 to 87) in the post-tax period ( Fig 3 ). For total beverages, sugar intake was"
- Table 2 untaxed beverages row (`pmc_pmc8148332`, `.//table-wrap[@id='pmed.1003574.t002']`):
  > "Pre-tax 15.0 (13.9 to 16.0) 105 (99 to 112) 587 (563 to 610) Post-tax 20.3 (19.2 to 21.4) 135 (128 to 141) 926 (899 to 953) Absolute difference 5.3 (3.7 to 6.9) ** 29 (19 to 39) ** 340 (303 to 376)"
- Table 2 taxed beverages row (`pmc_pmc8148332`, `.//table-wrap[@id='pmed.1003574.t002']`):
  > "Pre-tax 28.8 (27.3 to 30.4) 121 (114 to 127) 315 (297 to 332) Post-tax 19.8 (18.5 to 21.1) 82 (76 to 87) 198 (185 to 211) Absolute difference -9.1 ( - 11.2 to - 6.9) ** - 39 ( - 48 to - 30) ** -"
- Additional Results prose versus Table 2 CI discrepancies (`pmc_pmc8148332`, `.//sec[@id='sec018']`):
  > "increased ( p < 0.0001) from 15.0 g/capita/day (95% CI 13.9 to 16.0) pre-tax to 20.3 (95% CI 18.2 to 21.4) post-tax, a 35.5% increase. Energy intake from untaxed beverages increased ( p < 0.0001)"
  > "CI 76 to 87) in the post-tax period ( Fig 3 ). Volume intake was 315 ml/capita/day (95% CI 297 to 352) in the pre-tax period and 241 (95% CI 227 to 256) in the post-tax period (-23.3%). When accounting"
- Table 2 total beverages absolute difference (`pmc_pmc8148332`, `.//table-wrap[@id='pmed.1003574.t002']`):
  > "41.6) 216 (208 to 224) 1,124 (1097 to 1151) Absolute difference - 3.7 ( - 6.2 to - 1.2) * p = 0.004 - 10 ( - 23 to 2) 223 (184 to 261) ** From models adjusting for age, sex, weekday versus weekend,"
- Table 1 LSM distribution (`pmc_pmc8148332`, `.//table-wrap[@id='pmed.1003574.t001']`):
  > "2,489) Male 34.8% 34.8% Female 65​.2% 65​.2% LSM category 1 LSM 3 1.2% 1.6% LSM 4 13.1% 19.1% * LSM 5 34.4% 49.7% * LSM 6 34.9% 27.2% * Missing/incomplete data 16.4% 2.5 Age (years) 27.9 (6.0) 27.8 (6.2)"

## Deterministic Forensic Verification

1. `chk_untaxed_energy_prose_ci` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): For the Results prose sentence reporting post-tax untaxed beverage energy intake (`beta = 135.0`, `ci_low = 76.0`, `ci_high = 87.0`, `df_resid = 2480`), the kernel flags `point_estimate_outside_ci`. The reported point estimate `135` falls 48 kcal/capita/day above the stated upper confidence bound `87`.
2. `chk_table2_untaxed_energy_clean` (`regression_consistency` -> `REPRODUCED_CLEAN`): In Table 2 (`pmed.1003574.t002`), the corresponding untaxed post-tax energy entry (`beta = 135.0`, `ci_low = 128.0`, `ci_high = 141.0`) satisfies point-estimate CI containment (`128 <= 135 <= 141`) with symmetric rounding half-widths around `134.5`.
3. `chk_table2_total_sugar_clean` (`regression_consistency` -> `REPRODUCED_CLEAN`): Table 2's headline total beverage sugar difference (`beta = -3.7`, `ci_low = -6.2`, `ci_high = -1.2`, implied Wald `se = 1.2755`, `df_resid = 4939`) yields an expected 95% CI of `[-6.2005, -1.1995]`, matching the published interval within 0.001 g/capita/day and yielding two-sided `z = -2.9008` (`p = 0.0037`, rounding to `p = 0.004`).
4. `chk_table1_lsm5_contingency_clean` (`contingency` -> `REPRODUCED_CLEAN`): Reconstructing integer cell counts for LSM 5 (`846/2,459 = 34.40%` pre-tax; `1,237/2,489 = 49.70%` post-tax) reproduces the Table 1 percentages to 0.1% precision and yields two-sided Fisher exact `p < 1e-26` (`chi2 = 118.70`), matching `p < 0.001`. Additional Fisher exact checks on LSM 3 (`30` vs `40`, `p = 0.279`), LSM 4 (`322` vs `475`, `p = 9.77e-09`), and LSM 6 (`858` vs `677`, `p = 5.12e-09`) also match Table 1 significance flags.
5. `chk_editorial_timeline_clean` (`editorial_and_cartel_forensics` -> `REPRODUCED_CLEAN`): Submission receipt (`2020-08-06`), acceptance (`2021-02-24`), and publication (`2021-05-25`) span 202 days across three peer-review rounds with no chronological inversion.
6. `chk_llm_residue_clean` (`llm_and_reference_forensics` -> `REPRODUCED_CLEAN`): Full-text screening of `pmc_pmc8148332` finds zero conversational LLM prompt or refusal boilerplate patterns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under a normal-theory or delta-method 95% confidence interval for a marginal predicted mean (`135 kcal/capita/day`), the interval must bracket `135` and have approximately symmetric half-widths (`135 - 7 = 128` to `135 + 6 = 141`, as printed in Table 2). An interval of `76 to 87` centers on `81.5` (`82`, implied `SE = 2.81` kcal/capita/day) and cannot contain `135` under any standard two-part model prediction. Cross-checking Table 2 identifies the exact origin of the mismatch: two paragraphs earlier in `sec018`, taxed beverage post-tax energy is reported as `82 kcal/capita/day (95% CI 76 to 87)`. Copying `(95% CI 76 to 87)` into the untaxed beverage paragraph explains the 48-kcal gap above `87`. Two additional single-number transcription mismatches appear in `sec018` relative to Table 2: untaxed post-tax sugar is given as `20.3 (95% CI 18.2 to 21.4)` in prose versus `20.3 (19.2 to 21.4)` in Table 2 (symmetric half-width `1.1`), and taxed pre-tax volume is given as `315 ml/capita/day (95% CI 297 to 352)` in prose versus `315 (297 to 332)` in Table 2 and the Abstract. In addition, the percentage increase for untaxed energy is reported as `28.6%` in the total-effects paragraph (`(135 - 105) / 105`) and `+27.5%` in the reformulation paragraph (`29 / 105.4` using the unrounded Table 2 difference of `29` kcal/capita/day).

## Falsification Checks & Alternative Explanations

Rounding tolerance cannot explain `135 (95% CI 76 to 87)` because `135` lies `48` integer units above `87`, and all Table 2 values are rounded to `1` kcal/capita/day. A non-central or exponentiated log-scale interval also cannot explain `76 to 87` because the log-scale interval must still contain `135`, and Table 2 itself prints `135 (128 to 141)` for the identical model output. Table 2 footnotes (`pmed.1003574.t002`) and Figure 3's legend confirm both series come from the same adjusted two-part model, establishing that the Table 2 interval `(128 to 141)` is internally consistent while the Results prose carries an unedited copy-paste error from the taxed-beverage line. Note also that Table 1 omits the `%` symbol on post-tax missing LSM (`2.5` vs `16.4%`) and that the post-tax LSM percentages sum to `100.1%` (`1.6 + 19.1 + 49.7 + 27.2 + 2.5`) due to single-decimal rounding.

## Limitations & Scope of Verdict

This audit examined the canonical JATS XML (`PMC8148332`), including abstract, methods, results, discussion, Tables 1–2, and JATS peer-review correspondence. Individual-level 24-hour dietary recall microdata (available only upon request from the UNC Carolina Digital Repository), supplementary DOCX/PDF tables (`S1–S5 Tables`), and raster figure pixels (`Figs 1–4`) were not bundled in the local cache and were not re-executed. Accordingly, the verified finding is strictly confined to the published Results narrative statement reporting `135 kcal/capita/day (95% CI 76 to 87)` and the two accompanying prose-versus-Table 2 CI transcription mismatches; the main Table 2 regression summaries and Table 1 sociodemographic comparisons tested here are internally consistent.
