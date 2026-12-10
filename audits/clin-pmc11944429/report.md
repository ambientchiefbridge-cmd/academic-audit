# Audit Report: clin-pmc11944429

## Target Work & Canonical Source Anchors

This audit examines Maltz, Nacey, Maury, Ghanem, Lee, Aquilino, Graham, Wrigley, Whittington, Khandaker, Hart, Byrne, Wei, Pradelles, Johnson, and Weir (2025), "Effects of Supplementation with Microalgae Extract from Tetradesmus obliquus Strain Mi175.B1.a on Gastrointestinal Symptoms and Mental Health in Healthy Adults: A Pilot Randomized, Double-Blind, Placebo-Controlled, Parallel-Arm Trial," published in Nutrients (2025; 17(6):960; DOI: 10.3390/nu17060960; PMID: 40289936; PMCID: PMC11944429; OpenAlex: W4408287144; CC-BY-4.0). Primary textual verification anchors to the NCBI / Europe PMC JATS full-text XML (`pmc_pmc11944429`, `214,240` bytes, SHA-256 `6b1fe6f5cc63dc69aeb959d2c87c91d3ccf4d14d98e9c2c0d6c544004a23b3eb`, retrieved 2026-12-10T17:00:26Z / 2026-12-10T11:00:26 CST). Trial registration verification anchors to the ClinicalTrials.gov APIv2 record for `NCT06425094` (`ctgov_nct06425094`, `22,473` bytes, SHA-256 `f92176df7ff7ad36b3f9b914f3bfffc04c8677e507a0b5bcd833f8a9fd853926`). Crossref and OpenAlex records show zero retractions, corrections, or errata (`is_retracted: false`). JATS `<contrib-group[1]>` lists 16 `contrib-type="author"` contributors at Colorado State University and Microphyt, while `<contrib-group[2]>` lists three `contrib-type="editor"` Academic Editors (Maria Costantini, Valerio Zupo, and Paola Nieri). Priority profile links (`priority_profile.json`) note one prior confirmed finding in Nutrients (`appl-pmc5852833`, carrying `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `DECISION_P_MISMATCH`) alongside three unclaimed author-cluster catalog records (`clin-pmc6050247`, `clin-pmc6471193`, `clin-pmc7468981`); screening confirmed that neither contingency margin impossibilities nor NHST threshold flips recur in the audited canonical XML quantities here.

## Audited Claims & Verbatim Quotes

Four claims and outcome definitions in `PMC11944429` were anchored verbatim to JATS XML XPaths and compared against `NCT06425094`:

1. Methods Section 2.1 primary and secondary outcome definitions (`/pmc-articleset/article/body/sec[2]/sec[1]/p[3]`): `"Primary outcomes included safety and tolerability of the product and indicators of GI health, including changes in GI symptoms and bowel movements, microbiota composition, gut function, and permeability biomarkers. Secondary outcomes included assessing impacts on stress and anxiety through mental health assessments and acute stress biomarkers, blood pressure and pulse wave analysis assessment at baseline and during a cold pressor test (CPT), and changes in lipid profiles."`

2. Methods Section 2.13.1 primary-outcome effect-size scope (`/pmc-articleset/article/body/sec[2]/sec[13]/sec[1]/p[1]`): `"Effect sizes for primary outcomes (self-reported GI symptom severity scores and mental health assessments) were determined using partial ETA squared"`. Notice also the Abstract (`/pmc-articleset/article/front/article-meta/abstract`), which defines `"Primary outcomes included the assessment of GI symptoms using the Gastrointestinal Symptom Rating Scale (GSRS) and Bristol Stool Scale (BSS)"`.

3. Table 2 baseline randomization characteristics (`//table-wrap[@id='nutrients-17-00960-t002']`): `"Sex F(M) Placebo 28 16 (12) 0.64 TOME 28 18 (10)"` and continuous baseline descriptors starting with `"Age Placebo 28 30.1 ± 6.25 0.11 TOME 28 33.7 ± 8.68 Total 56 31.9 ± 7.72 Height Placebo 28 170.7 ± 9.97 0.94 (cm) TOME 28 170.5 ± 10.03 Total 56 170.6 ± 10.00"`.

4. Section 3.2.2 Shannon diversity Kruskal-Wallis test (`/pmc-articleset/article/body/sec[3]/sec[2]/sec[2]/p[1]`): `"However, there were differences in Shannon’s diversity index ( p = 0.009; Kruskal-Wallis statistic = 15.43)."`

## Deterministic Forensic Verification

Running all four base-branch forensic kernel checks (`registry_diff`, `baseline_carlisle`, `nhst`, and `contingency`) yields one confirmed endpoint divergence (`REGISTERED_ENDPOINT_DIVERGENCE`) alongside three clean control verifications (`REPRODUCED_CLEAN`):

```
check_id                               kernel             verdict                         detail
chk-nct06425094-endpoint-divergence    registry_diff      REGISTERED_ENDPOINT_DIVERGENCE  outcome_token_overlap=0.0; secondary/unregistered outcomes promoted
chk-table2-baseline-carlisle-clean     baseline_carlisle  REPRODUCED_CLEAN                corr_adjusted Stouffer Z=-0.0770, p=0.9387; Fisher p=0.6138
chk-shannon-kruskal-wallis-nhst        nhst               REPRODUCED_CLEAN                H=15.43, df=5 -> p=0.008675 vs reported 0.009
chk-table2-sex-contingency-clean       contingency        REPRODUCED_CLEAN                16+12=28, 18+10=28, N=56; Barnard exact p=0.6378 matches 0.64
```

In `NCT06425094`, `outcomesModule.primaryOutcomes` registers only two primary measures (`Deviations from Standard Blood Chemistry as an indicator of safety` at `4 Weeks` and `Gastrointestinal symptoms (GSRS)` at `4 weeks`). Three endpoints classified as `"Primary outcomes"` in Methods Section 2.1 (`Bowel movement regularity`, `Gut microbiota composition`, and `Short Chain Fatty Acid quantification in feces`) are explicitly registered under `outcomesModule.secondaryOutcomes`, while fecal permeability biomarkers (zonulin, alpha-1-antitrypsin, and sIgA) do not appear anywhere in `outcomesModule`. At the same time, Section 2.13.1 groups `"mental health assessments"` under `"primary outcomes"`, whereas `NCT06425094` registers GAD-7, PANAS, and PSS as secondary outcomes. Comparing Section 2.1 primary endpoint items against `NCT06425094` returns minimum token Jaccard `0.0`, confirming `REGISTERED_ENDPOINT_DIVERGENCE`.

![Verification map comparing NCT06425094 registered endpoints against PMC11944429 published outcomes and clean statistical checks](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To evaluate sensitivity to alternative interpretations of the ClinicalTrials.gov record, `registry_diff` was re-tested using both split endpoint clauses (`outcome_token_overlap = 0.0`) and the full combined clause from Section 2.1 (`outcome_token_overlap = 0.0556`); both remain below the `0.25` similarity threshold. Inspecting `descriptionModule.briefSummary` in `NCT06425094` shows a looser prose narrative (`GSRS and bowel habits (BSS) as primary outcome measures`), yet `briefSummary` itself still explicitly assigns `"gut microbiota composition"`, `"safety and tolerability through comprehensive metabolic panels"`, and `"fecal and blood biomarkers of intestinal permeability/function"` to `"secondary outcomes"`. Thus, even under the most permissive registry reading, Section 2.1 elevates registered secondary outcomes (`microbiota composition`, `SCFAs`/`gut function`, and `permeability biomarkers`) into primary outcomes, and results highlighted in the Abstract include two promoted secondary metrics (`Shannon's index p = 0.05; FDR = 0.12` and `stool butyrate p = 0.039`, alongside `fecal zonulin group p = 0.04` in Section 3.2.3). Meanwhile, registry timing shows retrospective submission (`startDate: 2024-02-05`, `studyFirstSubmitDate: 2024-05-13`, `studyFirstPostDate: 2024-05-22`, `primaryCompletionDate: 2024-05-24`, `lastUpdateSubmitDate: 2026-02-12`), whereas the article Institutional Review Board statement cites `27 July 2023`.

Independently auditing Table 2 and the reported Kruskal-Wallis test statistics verifies sound baseline randomization and summary arithmetic. Across all 10 variables in Table 2, combined sample means/SDs and Student/Welch p-values reproduce printed values within `0.09` cm (`Height` SD `10.00` vs `9.91`), and correlation-adjusted Carlisle-Stouffer (`p = 0.9387` at `rho = 0.5`) yields no distribution anomaly.

## Falsification Checks & Alternative Explanations

Four systematic falsification checks excluded potential false positives:

1. Amendment and exploratory framing search: Full-text XML searches for `amend` (`0` matches) and `retrospective` (`0` matches) confirm zero disclosure of endpoint promotions, outcome additions, or post-start registration. Only a single `"exploratory study"` mention in Section 2.13.1 discusses sample-size estimation (`20-30 participants per group`).

2. Enrollment accounting (`62` vs `56` vs `53`): On `NCT06425094`, `enrollmentInfo` records `62` (`ACTUAL`), whereas Table 2 and Section 3.1 report `56` randomized (`28` Placebo, `28` TOME) and `53` analyzed Per Protocol. CONSORT Figure 2 reconciles `62` cleanly as participants who completed onsite screening (`68` scheduled minus `6` no-shows = `62`; `62` minus `6` excluded at onsite screening = `56` randomized; ratio `53 / 62 = 0.8548`, well inside the `25%` enrollment threshold).

3. Table 2 `Sex F(M)` p-value (`0.64`): While Pearson uncorrected chi-square (`0.5842`), Yates chi-square (`0.7844`), and two-sided Fisher exact (`0.7848`) differ from `0.64`, Barnard's unconditional exact test yields `p = 0.6378`, matching `0.64` cleanly without altering any inference threshold. Similarly, non-normal age distribution accounts for Table 2 `Age p = 0.11` (parametric `p = 0.0805` under Student t-test) via the Wilcoxon Rank Sum procedure stated in Section 2.13.1.

4. Funding, COI, and supplementary table checks: Funding from `Microphyt (Baillargues, FRA)` and co-author employment of `J.M.` and `R.P.` are openly disclosed in `<funding-group>` and `<notes notes-type="COI-statement">`. Inspection of the publisher supplementary archive (`nutrients-17-00960-s001.zip`) shows baseline-to-week-4 summaries consistent with main text except for minor typographical items (Section 3.2.1 prints `indigestion` time `p = 0.078` matching `G x T = 0.080` while Supplemental Table S3 lists `Time < 0.001`; Supplemental Table S3 lists `Constipation score` `N = 27, 28` and Week 2 TOME `SD = 0.09`; Supplemental Table S2 lists `Creatinine` TOME Week 2 `SD = 1.71`), and reported baseline PSS means (`14.46`, `13.92`) remain GRIM-feasible whenever questionnaire sample size is `n = 26` per arm.

## Limitations & Scope of Verdict

Because raw individual-level trial participant measurements (`S1` sequence counts exist on QIITA `15884`, while questionnaire and biomarker tables remain unshared: `ipdSharing: NO` on `NCT06425094`), full mixed-effects regression re-execution and subgroup F-statistic recomputation could not be performed. Moreover, internal inconsistency across three sections of the paper regarding which outcomes were primary prevents attributing a single uniform endpoint list to the manuscript prose itself; instead, `REGISTERED_ENDPOINT_DIVERGENCE` rests strictly on comparing the explicit ClinicalTrials.gov `NCT06425094` `outcomesModule` (cross-checked against `briefSummary`) against Methods Section 2.1 and Section 2.13.1, alongside clean verification of baseline randomization, Shannon diversity NHST calculation, and sex contingency counts.

## License & AI-Assistance Disclosure

Audit records, structured witness files, and verification diagrams in this bundle are dedicated to the public domain under CC0-1.0. Any reusable verification logic relies on the repository forensic kernel licensed under Apache-2.0. This audit was conducted with AI assistance (`antigravity-hourly`), with all JATS XML quote anchors, ClinicalTrials.gov JSON comparisons, and deterministic statistical checks executed directly against the base-branch verification gates.
