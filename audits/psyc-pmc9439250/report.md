# Audit Report: psyc-pmc9439250

## Target Work & Canonical Source Anchors

This audit evaluates Jiang et al. (2022), "Perceived health literacy and COVID-19 vaccine acceptance among Chinese college students: A mediation analysis," published in PLoS ONE (DOI `10.1371/journal.pone.0273285`, PMCID `PMC9439250`, PMID `36054110`, OpenAlex `https://openalex.org/W4294295822`, CC-BY-4.0 license). Primary full-text verification anchors to the live NCBI Entrez PMC JATS XML (`PMC9439250_fullText.xml`, `101,758` bytes, SHA-256 `9fd35de8103c6dff4292a9d2da5f63268b270729f96d26fd4093086347041e58`, retrieved `2026-12-11T03:00:49Z` / `2026-12-10 21:00:49 CST`). JATS `<history>` and `<pub-date>` elements record manuscript receipt on `2022-05-05`, acceptance on `2022-08-05`, and epub publication on `2022-09-02` (92-day review turnaround). Inspecting all `<contrib>` tags confirms seven `contrib-type="author"` entries (`Fangfang Jiang`, `Yang Chun Zhao`, `Jianling Bai`, `Xueying Yang` [corresponding], `Jiajia Zhang`, `Danhua Lin`, `Xiaoming Li`) and one `contrib-type="editor"` entry (`Srikanth Umakanthan`, role `handling_editor`). Crossref and OpenAlex metadata record `is_retracted: false`, zero correction/erratum notices, and zero alerts across 24 citing works.

Priority profiling assigns `priority_score: 35.01` (`cited_by_count: 14`) with four `same_journal` (`PloS one`) confirmed links (`clin-pmc5884496`, `nutr-pmc6730869`, `psyc-pmc13422854`, `psyc-pmc7790395`), one `clean_link` (`appl-pmc7781485`), and nine `same_author` / five `same_team` catalog links (`same_institution: 0`). Direct inspection of prior `PLoS ONE` confirmed findings (`psyc-pmc13422854`, `psyc-pmc7790395`) confirms completely disjoint author, institution, and handling-editor sets relative to `psyc-pmc9439250`, and none of those prior discrepancy classes appear here. Supporting files retrieved under CC-BY-4.0 from PLOS (`pone.0273285.s001.docx` `S1 Table`, `pone.0273285.s002.docx` inclusivity checklist, `pone.0273285.g002.png` `Fig 2`, `pone.0273285.g003.png` `Fig 3`) corroborate item-level descriptive means, exclusion totals, and standardized path estimates.

## Audited Claims & Verbatim Quotes

Nine statistical, structural, and disclosure claims were anchored in `PMC9439250_fullText.xml` and verified deterministically:

1. Table 1 vaccine acceptance frequencies (`(//table-wrap)[1]`): `"Definitely take it 569(21.99) Likely take it 1511(58.41) Likely not take it 255(9.86) Definitely not take it 16(0.62) I don't know yet 236(9.12)"` (rendered in canonical XML with a curly apostrophe; sum `N = 2,587`).
2. Table 2 vaccine acceptance summary (`(//table-wrap)[2]`): `"1 COVID-19 vaccine acceptance 3.91+/-0.87"` (single five-point item scored 1 to 5; canonical XML uses `3.91\u00b10.87`).
3. Table 2 perceived health literacy (`(//table-wrap)[2]`): `"2 Perceived health literacy 33.54\u00b14.69"` (11-item sum scored 11 to 44).
4. Table 2 attitudes toward general vaccination (`(//table-wrap)[2]`): `"3 Positive attitudes toward general vaccination 15.85\u00b13.04"` (4-item sum scored 4 to 28).
5. Table 2 vaccine self-efficacy (`(//table-wrap)[2]`): `"4 Self-efficacy of COVID-19 vaccine 13.35\u00b12.68"` (4-item sum scored 4 to 20).
6. Table 2 correlation NHST (`//body/sec[3]/sec[2]/p[1]`): `"Perceived health literacy was positively and significantly correlated with positive attitudes toward general vaccination (r = 0.07, p < .001) and self-efficacy of COVID-19 vaccine (r = 0.15, p < .001)."`
7. Table 3 mediation model fit (`//body/sec[3]/sec[3]/p[1]`): `"Perceived health literacy had a significantly positive effect (std.beta = 0.09, p < .001) on COVID-19 vaccine acceptance in the absence of mediators. After controlling for covariates (i.e., gender, age, housing arrangement), the final model showed an excellent model fit: chi2/df = 2.913; TLI = 0.926; RMSEA = 0.027 (LO90 = 0.015; HI90 = 0.040); SRMR = 0.018; and CFI = 0.963."`
8. Table 3 total effect and 95% bootstrap CI (`(//table-wrap)[3]//tbody/tr[5]`): `"Total effects b 0.093 (0.048,0.137)"`.
9. Competing-interests and funding declarations (`//author-notes/fn[@id='coi001']`): `"Competing Interests: The authors have declared that no competing interests exist."` paired with `"The author(s) received no specific funding for this work."`

## Deterministic Forensic Verification

All nine forensic verification checks pass with `verdict_code = REPRODUCED_CLEAN`:

```
check_id                             kernel                 verdict           summary
chk-reexecution-tables-and-sem       reexecution_sandbox    REPRODUCED_CLEAN  max_exact_stat_delta=0.0
chk-table1-vaccine-acceptance-counts contingency            REPRODUCED_CLEAN  569+1511+255+16+236 = 2587 (0.00% err)
chk-table2-vaccine-acceptance-sprite sprite_milp            REPRODUCED_CLEAN  MILP feasible; T1 gives 3.9130 +/- 0.8682
chk-table2-health-literacy-sprite    sprite_milp            REPRODUCED_CLEAN  MILP feasible on [11, 44]
chk-table2-attitudes-sprite          sprite_milp            REPRODUCED_CLEAN  MILP feasible on [4, 28]
chk-table2-self-efficacy-sprite      sprite_milp            REPRODUCED_CLEAN  MILP feasible on [4, 20]
chk-table2-literacy-attitude-nhst    nhst                   REPRODUCED_CLEAN  r=0.07, df=2585 -> exact p=0.000367 (<.001)
chk-table3-total-effect-regression   regression_consistency REPRODUCED_CLEAN  all 5 effects fall inside reported 95% CIs
chk-coi-and-funding-clean            funding_coi            REPRODUCED_CLEAN  no omitted funders or COI conflicts found
```

Offline sandbox execution of [repro.py](repro.py) evaluates four CC-BY-4.0 tables archived in `data/`: `data/table1_summary.csv`, `data/table2_corr.csv`, `data/table3_mediation.csv`, and `data/s1_items.csv`. Every `Table 1` sociodemographic section (`gender`, `school_year`, `housing_arrangement`, `shared_accommodation`, `annual_family_income`, `vaccine_acceptance`) sums identically to `2,587`, and all 21 two-decimal category percentages match with zero rounding error (`max_exact_stat_delta = 0.0`). Computing moments directly from `Table 1` vaccine acceptance counts `[16, 255, 236, 1511, 569]` yields exact sample mean `3.913027` and SD `0.868240`, rounding identically to `3.91` and `0.87` in `Table 2`. Item-level `GRIM`, `GRIMMER`, and HiGHS `SPRITE` checks across all 20 rows of `S1 Table` pass cleanly (`EXACT_MILP_WITNESS_FOUND`), and construct item means sum directly to `Table 2` totals: `13.35` (`3.5 + 3.56 + 2.96 + 3.33`) for self-efficacy, `15.85` (`4.52 + 3.32 + 3.71 + 4.3`) for general vaccination attitudes, and `33.55` vs `33.54` (`0.01` 11-term rounding) for perceived health literacy.

![Mediation Model and Statistical Verification Summary for psyc-pmc9439250](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two independent mathematical checks corroborate `Fig 3`, `Table 3`, and the `lavaan` fit indices against `Table 2` without requiring access to individual responses. First, multiplying the `Fig 3` standardized covariate-adjusted path weights gives unrounded indirect components `0.068 * 0.053 = 0.003604` (attitudes path, reported `0.004`) and `0.151 * 0.349 = 0.052699` (self-efficacy path, reported `0.053`). Summing those unrounded components gives `0.056303` (reported total indirect `0.056`, avoiding the `0.057` artifact from summing rounded terms), and adding direct effect `0.037` yields `0.093303` (reported total effect `0.093`), yielding the exact prose indirect proportion `0.056 / 0.093 = 60.215% -> 60.22%`. Second, the 4x4 `Table 2` correlation matrix is strictly positive definite (`eigenvalues = [0.634396, 0.927992, 0.965827, 1.471785]`), and solving the unadjusted linear system for `COVID-19 vaccine acceptance` yields `[c', b1, b2] = [0.0336, 0.0562, 0.3499]` alongside bivariate `a1 = 0.07` and `a2 = 0.15`, matching `Fig 3`'s covariate-adjusted `[0.037, 0.053, 0.349]` and `[0.068, 0.151]` within small demographic adjustments. In addition, the reported goodness-of-fit ratio `chi2/df = 2.913` at `N = 2,587` gives exact `RMSEA = sqrt((2.913 - 1) / 2586) = 0.027198` (`0.027`), and its noncentral chi-square 90% confidence interval matches reported `[0.015, 0.040]` cleanly at `df = 9` (`[0.0154, 0.0396]`).

## Falsification Checks & Alternative Explanations

Adversarial falsification tested four potential concerns:

1. `Fig 2` exclusion ledger and label wording: `3,688` total survey responses minus `989` excluded (`< 90%` completion; `0` straight-liners) leaves `2,699`, and subtracting `112` ineligible or incomplete covariate/outcome cases (`17 + 6 + 15 + 74 = 112`) equals `2,587`. The middle flowchart box omits the word "not" before "filled out the questionnaire carelessly", which is a clerical caption slip contradicted cleanly by the arithmetic exclusions alongside it.
2. Small-category gender coding (`P007`): Methods specify dichotomizing gender (`0 = female, 1 = male`) when categories fall below `5%`, whereas `Table 1` lists `6` respondents (`0.23%`) as `Other gender`. Whether those six observations were recoded as missing and handled via `mice` multiple imputation or kept in `Table 1` and imputed in `lavaan` covariates is not stated explicitly, leaving `N = 2,587` descriptives unaffected.
3. Attitude scale range in `S1 Table`: `S1 Table` prints `7-28` rather than theoretical `4-28` for the four-item seven-point attitude sum, consistent with an observed sample minimum of 7, alongside minor typographical errors (`Cronbatch's alpha`, `out-of-packet`).
4. Cross-paper funding and COI check: Reference `[38]` (`PMC7405224`, 2020) reported institutional mental-health funding for an earlier Acute Stress Disorder survey and was cited strictly for the multi-university online distribution workflow. Checking OpenAlex, Crossref, and corresponding author `Xueying Yang`'s 25 EuropePMC records (`2020` to `2024`) identified zero undisclosed grants or conflicting commercial competing interests contradicting `coi001`.

## Limitations & Scope of Verdict

Participant-level survey microdata cannot be downloaded publicly because of ethical privacy restrictions from the Institutional Review Board of the Faculty of Psychology, Beijing Normal University. Consequently, this audit did not re-run `mice` multiple imputation or participant-level `lavaan` bootstrap resamples from raw responses. Within that verified boundary, all published `Table 1`, `Table 2`, `Table 3`, `Fig 2`, `Fig 3`, `S1 Table`, NHST, SEM matrix, goodness-of-fit, and COI checks pass cleanly with verdict `REPRODUCED_CLEAN`.

## License & AI-Assistance Disclosure

Audit prose (`report.md`), canonical source snapshots (`source_snapshot.json`), proof records (`proof.json`), and vector diagrams (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. The deterministic verification script (`repro.py`) is licensed under `Apache-2.0`. Tabular CSV files in `data/` transcribe summary tables published under `CC-BY-4.0` by Jiang et al. (2022, `10.1371/journal.pone.0273285`). Computational verification and report drafting were assisted by `antigravity-hourly`, with every XML quote anchor and numerical identity verified deterministically against canonical files.
