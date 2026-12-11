# Audit Report: clin-pmc8547038

## Target Work & Canonical Source Anchors

This audit evaluates Griffiths et al. (2021), "Serial single-cell genomics reveals convergent subclonal evolution of resistance as early-stage breast cancer patients progress on endocrine plus CDK4/6 therapy," published in Nature Cancer (`DOI: 10.1038/s43018-021-00215-7`, `PMCID: PMC8547038`, `PMID: 34712959`, OpenAlex `https://openalex.org/W3167976827`). All checks anchor directly to two SHA-256-pinned canonical sources: the live NCBI Entrez PMC JATS XML (`PMC8547038_fullText.xml`, `240,088` bytes, SHA-256 `913cb0cbbfc3bbb361008b85f9a451aed034232d6c1d3e2aab50e3438b707121`, retrieved `2026-12-11T07:59:56Z` / `2026-12-11 01:59:56 CST`) and the ClinicalTrials.gov APIv2 JSON record for the FELINE trial (`NCT02712723.json`, `63,804` bytes, SHA-256 `b9016697dd84bbf78b84a9460f46fc42b843d6bdb009054603a900122be12733`). JATS front matter records epub publication on `2021-06-03` (`ppub 2021-06`), 18 `contrib-type="author"` entries led by co-first authors `Jason I. Griffiths` and `Jinfeng Chen` and co-corresponding authors `Qamar J. Khan` and `Andrea H. Bild`, and zero handling editors (`editors: []`).

Live OpenAlex (`is_retracted: false`, `101` citations), Crossref (`update-to: null`, `updated-by: null`), and PubMed efetch for `PMID 34712959` (`0` `CommentsCorrections` entries; grants `P30 CA033572`, `P30 CA042014`, `U01 CA264620`, and `U54 CA209978`) show no retractions, expressions of concern, or corrections. Priority profiling reports `priority_score: 20.8` (`cited_by_count: 91` in catalog) with `confirmed_links: []`, `clean_links: []`, and `cluster:inst(15)`; none of the eight catalog-linked records (`appl-pmc13724564`, `clin-pmc11756276`, `clin-pmc12421166`, `clin-pmc13782046`, `clin-pmc7108198`, `clin-pmc9018426`, `clin-pmc9117143`, `ml-pmc11705925`) have prior audits in `audits/`.

## Audited Claims & Verbatim Quotes

Six deterministic checks anchor to verbatim text in `PMC8547038_fullText.xml`:

1. FELINE randomized trial design and dosing (`//p[contains(.,'NCT02712723') and contains(.,'n=120')]`): `"enrolled in the FELINE trial ( clinicaltrials.gov # NCT02712723 ) ( 19 ). ... Patients (n=120) were randomized equally into three arms: A) endocrine therapy alone (letrozole plus placebo), B) intermittent high dose combination therapy (letrozole plus ribociclib (600 mg/d, three on/one week off)) or C) continuous lower dose combination therapy (letrozole plus ribociclib (400 mg/d))"` across `"six cycles"`, cross-checked against ClinicalTrials.gov `NCT02712723.json`.
2. Single-cell filtered stromal and immune cell proportions (`//p[contains(.,'176,644 cells')]`): `"We obtained scRNAseq transcriptional profiles for 176,644 cells after filtering out low-quality cells and doublets"` followed in the same paragraph by `"A total of 32,781 (18.56%) stromal cells and 16,672 (9.44%) immune cells were identified"`.
3. 10x Genomics scRNA-seq patient and cancer-cell counts across arms (`//fig[@id='F1']//caption`): `"Number of cancer cells (n) and patients (P) with sensitive (S) versus resistant (R) tumors by arm = Letrozole alone: n= 46986, P=11, S=6, R=5; Intermittent high dose ribociclib: n= 27790, P=12, S=6, R=6; Continuous low dose ribociclib: n= 34543, P=11, S=4, R=7."`
4. `FGFR2` upregulation prevalence in patients without `CDK6` amplification (`//p[contains(.,'64% (7/11)')]`): `"with 64% (7/11) of patients showing high expression of FGFR2"`.
5. Two-sided tumor-burden separation between resistant and sensitive cohorts (`//fig[@id='F7']//caption`): `"The changes in tumor size are highly significantly different between resistance categories (two-sided ANOVA test: t=4.45, p<0.001)."` across `P=11` letrozole (`S=6, R=5`), `P=12` intermittent high-dose (`S=6, R=6`), and `P=11` continuous low-dose (`S=4, R=7`).
6. Funding awards and pharmaceutical conflict disclosures (`//ack[@id='S30']`): `"Qamar Khan declares research funding from Novartis. All other authors have no conflicts of interest to disclose."` alongside named disclosures for seven co-authors and federal/state awards (`U54CA209978`, `P30CA042014`, and CPRIT `RP170668`).

## Deterministic Forensic Verification

All six base-branch verification checks pass cleanly with overall verdict `REPRODUCED_CLEAN`:

```
check_id                               kernel         verdict           summary
chk-nct02712723-registry-alignment     registry_diff  REPRODUCED_CLEAN  n=120 randomized of 121 enrolled, 3 arms & PEPI-0 match
chk-scrna-stromal-immune-contingency   contingency    REPRODUCED_CLEAN  32781/176644=18.56%, 16672/176644=9.44%, residual=127191
chk-feline-10x-arm-response-contingency contingency   REPRODUCED_CLEAN  11+12+11=34 patients (16 S, 18 R), chi2=0.7942, p=0.6723
chk-fgfr2-subcohort-contingency        contingency    REPRODUCED_CLEAN  7/11=63.64% -> 64%, 0 anomalies
chk-tumor-burden-anova-nhst            nhst           REPRODUCED_CLEAN  t=4.45, df=32 (34-2), exact p=9.747e-05 (<0.001)
chk-coi-and-funding-clean              funding_coi    REPRODUCED_CLEAN  NCI/CPRIT grants & Khan Novartis disclosure verified
```

ClinicalTrials.gov `NCT02712723` (`OVERALL_STATUS: ACTIVE_NOT_RECRUITING`, primary completion `2018-08-27`, results first posted `2026-03-11`, last updated `2026-03-11`) records `121` enrolled participants and `120` started participants in `participantFlowModule` (`38` placebo plus letrozole, `41` ribociclib `600 mg` plus letrozole, and `41` ribociclib `400 mg` plus letrozole), matching `[P006]` (`n=120`). The registry primary outcome (`Rate of PEPI Score 0 at Surgery`, `24 weeks`) matches `[P037]` (`rate of PEPI scores of zero` across six cycles through day `180`, token overlap `0.5`), while `[P008]` explicitly discloses the longitudinal genomics subcohort (`60 -> 45 -> 34` 10x / `24` WES). In [proof.json](proof.json), `verify_contingency`, `verify_nhst`, and `verify_undisclosed_coi` pass with zero anomalies or omissions.

![Verification Diagram for clin-pmc8547038](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Secondary checks across public GEO metadata, trial registry arms, and the linked GitHub code repository (`https://github.com/U54Bioinformatics/FELINE_project`) confirm internal consistency across subcohorts:

1. Biopsy attrition from `45` OCT samples to GEO `GSE158724`: Paragraph `[P044]` states that `35` patients were sequenced on 10x Chromium and `10` on ICELL8 (`35 + 10 = 45`). Figure 1 shows `34` 10x patients with sufficient cancer cells (`109,319` cancer cells = `46,986 + 27,790 + 34,543`), and Extended Data Fig. 2 shows `7` ICELL8 patients (`3` intermittent high-dose and `4` continuous low-dose; `3,484` total ICELL8 cells). Querying GEO accession `GSE158724` (`95` GSM samples) shows exactly `41` unique patient prefixes (`34 + 7 = 41`), matching the sum of evaluable 10x and ICELL8 tumor cohorts.
2. Whole-exome variant prevalence (`N = 24`): All reported pathway mutation percentages in `[P010]` (`PIK3CA 46% = 11/24 = 45.83%`, `TP53 29% = 7/24 = 29.17%`, `MAP3K1 21% = 5/24 = 20.83%`) and `CDK6` copy-number gain in `[P032]` (`21% = 5/24 = 20.83%`) reconcile exactly with integer numerators over `24` paired WES tumors.
3. Three background trials cited in `[P002]` (`NCT02513394` PALLAS, `NCT03155997` monarchE, `NCT03701334` NATALEE): Cached ClinicalTrials.gov records confirm each cited trial evaluates adjuvant CDK4/6 inhibitor plus endocrine therapy in early ER+/HER2- breast cancer (`5,796`, `5,637`, and `5,101` enrolled), matching `[P002]`'s context summary without misattribution to the FELINE cohort.

## Falsification Checks & Alternative Explanations

Adversarial review examined two statistical and clerical questions in `PMC8547038`:

1. Satterthwaite mixed-model fractional `df` for `[P014]` (`t = -2.721, p = 0.05`): Under a naive single-sample or large-sample normal approximation (`df = 32`), `t = -2.721` would imply `p = 0.0104` rather than `0.05`. Inspecting the authors' own public R source script (`Pathway analysis/FELINE PAPER PLOT JNK pathway trends cancer cell .R`, lines 39 and 62 in `U54Bioinformatics/FELINE_project`) confirms that longitudinal pathway trajectories were fitted with `lmerTest::lmer(ssGSEA ~ -1 + dynamic_class2 * day_fact + (1 + day_fact | Patient.Study.ID))` using Satterthwaite denominator degrees of freedom (`DenDF`). At patient-level subgroup counts (`6` to `7` resistant tumors in an arm), `t = -2.721` gives two-sided `p = 0.0529` at `DenDF = 4` and `p = 0.0417` at `DenDF = 5` (`p = 0.050` near `DenDF = 4.2`), reconciling the reported `p = 0.05` cleanly.
2. Clerical p-value formatting typo in `[P012]` (`t=2.33, p<005`): Because `24` patients yielded longitudinal WES data (`df = 22`), two-sided `t = 2.33` gives `p = 0.0294` (`< 0.05`, and `< 0.05` across all `df >= 20`). Thus `"p<005"` is a dropped decimal point for `"p<0.05"` rather than a `p < 0.005` threshold error.

## Limitations & Scope of Verdict

Single-cell count matrices (`GSE158724`), restricted clinical covariates, BAM/FASTQ exome files, and Supplementary Tables 1-15 were not downloaded or re-executed inside the lightweight CI sandbox, and the linked GitHub repository carries no permissive open-source software license and references external local file paths (`~/Dropbox/FELINE Project/...`). Three introductively cited trials (`NCT02513394`, `NCT03155997`, `NCT03701334`) were checked only for contextual accuracy. Within the verified scope of canonical XML (`PMC8547038_fullText.xml`), ClinicalTrials.gov `NCT02712723.json`, `GSE158724` sample metadata, `lmerTest` model specifications, and full funding/COI disclosures, all audited checks return `REPRODUCED_CLEAN`.

## License & AI-Assistance Disclosure

This audit report (`report.md`), canonical snapshot (`source_snapshot.json`), proof record (`proof.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification scripts in `tools/` are licensed under `Apache-2.0`. Automated inspection, statistical checks, and draft composition were assisted by `antigravity-hourly`, with every quote anchor and kernel output verified deterministically.
