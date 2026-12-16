# Target Work & Canonical Source Anchors

Target article: Leila Abar, Euridice Martinez Steele, Sang Kyu Lee, Lisa Kahle, ..., and Erikka Loftfield, "Identification and validation of poly-metabolite scores for diets high in ultra-processed food: An observational study and post-hoc randomized controlled crossover-feeding trial," PLOS Medicine (published 2025-05-20), DOI `10.1371/journal.pmed.1004560`, PMCID `PMC12091781`, OpenAlex `W4410539974`.

Canonical source records anchored by SHA-256 hashes in `source_snapshot.json`:
1. `pmc_pmc12091781`: Live JATS full-text XML retrieved from NCBI PMC E-utilities (`sha256: 58db4f3463f5077eb6d0530b7599c768d9289cd96063c7bcbd3a2a9fdf0d8b20`, 239,827 bytes).
2. `ctgov_nct03407053`: Live ClinicalTrials.gov APIv2 JSON record for the NIH Clinical Center crossover feeding trial `NCT03407053` (`sha256: eb125f490709dc3921e1a55d91fa2446f0d2ed899993c64db10e49fb33098d13`).
3. `s3_g001` through `s3_g004`: Main Figures 1 through 4 hosted on `pmc-oa-opendata.s3.amazonaws.com` under `PMC12091781.1/`.
4. `s3_s006`, `s3_s007`, `s3_s012`, `s3_s013`: Supporting Excel workbooks S1, S2, S7, and S8 (`pmed.1004560.s006.xlsx` through `.s013.xlsx`) on `pmc-oa-opendata.s3.amazonaws.com`.
5. `openalex_ref39` and `openalex_ref39_ret`: Immutable OpenAlex canonical and retraction records for Reference 39 (`10.1016/j.cmet.2019.05.008`, Hall et al. 2019).

Pre-audit scrutiny queries on 2026-12-16 CST confirmed zero retractions, zero Expressions of Concern, zero Crossref `updated-by` notices, zero JATS retraction links, `is_retracted = false` in OpenAlex, and zero entries in PubPeer v3 (`feedbacks: []`). All four entries in `work_meta.editors` (`Fumiaki Imamura` as Academic Editor with `contrib-type="editor"`, plus PLOS Medicine Senior Editors Alexandra Tosun, Louise Gaynor-Brook, and Rebecca Kirk in editorial decision `sub-article` blocks) were verified directly against JATS XML so no article co-author is misattributed.

## Audited Claims & Verbatim Quotes

Two confirmed arithmetic discrepancies and thirteen consistent supporting records are anchored verbatim to canonical JATS XML:

1. Table 1 participant baseline table (`/pmc-articleset/article/body/sec[3]/sec[1]/table-wrap[1]`): "Overall, N = 718 Female, N = 365 Male, N = 353 ... Body mass index 18.5 to <25 kg/m 2 189 (27%) 126 (35%) 63 (18%) 25 to <30 kg/m 2 307 (43%) 126 (35%) 181 (51%) 30 to <40 kg/m 2 216 (30%) 112 (31%) 104 (29%) >=40 kg/m 2 6 (0.8%) 4 (1%) 2 (0.6%) ... Abbreviations: ASA-24s = automated self-administered 24-h dietary assessment tool; IDATA = interactive diet and activity tracking in AARP."
2. Results urine correlation overlap prose (`/pmc-articleset/article/body/sec[3]/sec[3]/sec[2]/p`): "After FDR correction, mean levels of 293 (214 known and 79 unknown) and 237 (170 known and 67 unknown) out of 1,044 and 1,043 metabolites were significantly correlated with UPF intake in 24-h and FMV urine, respectively, with 212 metabolite correlations common to both urine types."
3. Table 3 biospecimen intersection totals (`/pmc-articleset/article/body/sec[3]/sec[3]/sec[3]/table-wrap`): "Total 161 130 74 49 24 9 3 450" across columns `24-h + FMV urine` (161), `Serum only` (130), `24-h urine only` (74), `Serum + 24-h + FMV urine` (49), `FMV urine only` (24), `Serum + 24-h urine` (9), `Serum + FMV urine` (3), and `Total` (450).
4. Post-hoc trial registration and outcome disclosure (`/pmc-articleset/article/front/article-meta/abstract[1]/sec[2]/p`): "Scores were tested in a post-hoc analysis of a previously conducted randomized, controlled, crossover-feeding trial (clinicaltrials.gov ID NCT03407053 ) of 20 subjects who were admitted to the NIH Clinical Center and randomized to consume ad libitum diets that were 80% or 0% energy from UPF for 2 weeks immediately followed by the alternate diet for 2 weeks".
5. Competing interests (`/pmc-articleset/article/front/article-meta/author-notes/fn`): Discloses USDA-NIFA grant #2022-07671 for author LEO with collaborators from ADM and General Mills, and states all other authors declare no competing interests.

## Deterministic Forensic Verification

Fifteen deterministic kernel checks executed against the live-fetchable canonical sources:

| Check ID | Kernel | Target | Result |
| --- | --- | --- | --- |
| `chk_table1_bmi_margins` | `contingency` | Table 1 BMI x Sex | `CONTINGENCY_MARGIN_IMPOSSIBILITY` (368 vs. 365; 350 vs. 353) |
| `chk_table3_urine_overlap_flow` | `claim_consistency` | Urine overlap 212 vs. 161+49 | `CLAIM_CONSISTENCY_MISMATCH` (212 vs. 210) |
| `chk_table1_age_margins` | `contingency` | Table 1 Age x Sex | `REPRODUCED_CLEAN` (365 / 353) |
| `chk_table1_asa24_margins` | `contingency` | Table 1 ASA-24 x Sex | `REPRODUCED_CLEAN` (365 / 353) |
| `chk_nct03407053_alignment` | `registry_diff` | `NCT03407053` | `REPRODUCED_CLEAN` (n = 20, -40d) |
| `chk_figs_g001_g002` | `subpanel_duplication` | Fig 1 vs. Fig 2 | `REPRODUCED_CLEAN` (0 matches) |
| `chk_figs_g003_g004` | `subpanel_duplication` | Fig 3 vs. Fig 4 | `REPRODUCED_CLEAN` (0 matches) |
| `chk_supp_s006_full` | `spreadsheet_forensics` | S1 Table (`s006.xlsx`) | `REPRODUCED_CLEAN` (0 alerts) |
| `chk_supp_s007_microdata` | `spreadsheet_forensics` | S2 Table (`s007.xlsx`) | `REPRODUCED_CLEAN` (0 microdata alerts) |
| `chk_supp_s012_full` | `spreadsheet_forensics` | S7 Table (`s012.xlsx`) | `REPRODUCED_CLEAN` (0 alerts) |
| `chk_supp_s013_full` | `spreadsheet_forensics` | S8 Table (`s013.xlsx`) | `REPRODUCED_CLEAN` (0 alerts) |
| `chk_coi_intra_xml` | `funding_coi` | FundRef & COI XML | `REPRODUCED_CLEAN` (0 omissions) |
| `chk_review_timeline` | `editorial_and_cartel_forensics` | Review dates | `REPRODUCED_CLEAN` (228 days) |
| `chk_llm_residue` | `llm_and_reference_forensics` | Full XML prose | `REPRODUCED_CLEAN` (0 hits) |
| `chk_ref39_hall_authorship` | `citation_forensics` | Hall 2019 Ref 39 | `REPRODUCED_CLEAN` (Jaccard = 1.0) |

![Arithmetic discrepancy and falsification diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Visual inspection of typeset Table 1 JPG (`pmed.1004560.t001.jpg`) matches the JATS XML exactly. In Table 1, every row sum across Female and Male equals the Overall count (`126 + 63 = 189`, `126 + 181 = 307`, `112 + 104 = 216`, `4 + 2 = 6`; total `718`), meaning no participants were missing BMI values. Instead, Female BMI sums to `368` (+3 above header `N = 365`, with printed percentages totaling `102%` from two identical `126 (35%)` rows) and Male BMI sums to `350` (-3 below header `N = 353`). A `+3 / -3` transcription or sex-misclassification shift across one BMI stratum fully explains the margin contradiction while leaving Age (`365 / 353`), Race/ethnicity (`365 / 353`), and ASA-24 (`365 / 353`) totals intact.

Similarly, direct audit of S3 Table (`pmed.1004560.s008.xlsx`, 293 data rows plus 2 bottom footnote rows) and S4 Table (`pmed.1004560.s009.xlsx`, 237 data rows plus 2 bottom footnote rows) demonstrates that after normalizing trailing significance asterisks on two metabolites (`glutamine conjugate of C8H12O4 (1)` and `2,3-dihydroxy-5-methylthio-4-pentenoate (DMTPA)`), the true urine intersection is `210` (`49` also in serum plus `161` urine-only), matching Table 3 (`161 + 49 = 210`). Including the two shared explanatory footnote rows in an unfiltered column-A intersection reproduces the `212` figure stated in Results prose. Neither baseline demographic transposition nor the `+2` prose overlap count affects LASSO score weights, internal cross-validation (`R = 0.47` to `0.54` in test sets), or the paired t-test separation (`p < 0.001`) in `NCT03407053`, placing both discrepancies at Tier 2 (`does_not_affect_headline`).

## Falsification Checks & Alternative Explanations

Four alternative hypotheses and automated screening alerts were explicitly falsified:
1. Supplementary TIFF duplication alert: Pairwise screening flagged `pmed.1004560.s003.tiff` versus `.s004.tiff` (`SSIM = 0.887`, `229` ORB inliers). Direct visual inspection of rendered previews established that `.s003.tiff` (EDTA plasma score) and `.s004.tiff` (24-h urine score) display clearly distinct boxplot medians and interquartile ranges (`~43` vs. `~46.5` at 0% UPF; `~43.5` vs. `~50` at 30% UPF); similarity stems solely from the shared base-R boxplot frame, tick marks, and axis titles (`Metabolite Score`, `Diet Group`).
2. Supplementary Excel precision alerts: Running `spreadsheet_forensics` in `full` mode on `s007.xlsx`, `s008.xlsx`, `s009.xlsx`, `s014.xlsx`, and `s015.xlsx` triggered `precision_anomalies` in p-value/FDR columns because `:.12f` string conversion maps genuine scientific-notation values below `1e-12` (such as `4.60e-15`) to zero decimal places; zero formula overrides exist in any workbook, and microdata inspection passed cleanly.
3. Secondary cohort & trial registration checks: Observational cohort `NCT03268577` (IDATA, `enrollment = 1,130`, posted 2017 after 2012 start) was audited against `protocolSection` design metadata (`OBSERVATIONAL`, `COHORT`), and the analytic reduction (`1,082` consented -> `718` complete cases) is disclosed in Methods and Abstract. All 54 OpenAlex referenced works had `0` retractions, and Academic Editor `Fumiaki Imamura` appeared in only 1 of 54 references (`1.85%`).
4. Upstream demographic text in Methods: Methods reports `NCT03407053` baseline BMI as `22 +/- 11.6 kg/m2`, whereas the original 2019 trial paper (`Hall et al., PMC7946062`, Ref 39) reported `BMI = 27 +/- 1.5 SE kg/m2` (`SD ~ 6.7`). XML inspection of Ref 24 (`O'Connor et al. 2023, PMC10447619`, co-authored by overlapping investigators) confirms `22 +/- 11.6` already appeared verbatim in Ref 24, identifying an upstream citation inheritance rather than an original calculation in this paper.

## Limitations & Scope of Verdict

This audit establishes arithmetic conservation and cross-table inconsistencies using published XML, typeset figures, supplementary Excel files, OpenAlex records, and ClinicalTrials.gov metadata, without access to individual-level IDATA participant phenotypes (`cdas.cancer.gov`) to determine which specific BMI stratum shifted by three individuals between Female and Male columns, or individual-level MetaboLights `REQ20250409209843` raw spectra. Consistent with `verify_contingency` rules, Table 1 Race/ethnicity integer-rounded percentages (`6.55%` printed as `6%`; `9.59%` printed as `9%`) reflect truncation/rounding conventions rather than an integer headcount impossibility. Separately, the `consigliere` MCP server was inactive in this runtime environment, so `get_life_context`, `check_authority`, and `log_evidence` could not be invoked during execution.

## Audit Metadata & Open Licenses

- Work ID: `clin-pmc12091781` (`clinical-trials`, `stratified_random`)
- Claimed: `2026-12-16 07:01:58 CST` (`America/Chicago`), GitHub Issue #3453
- Compiled: `2026-12-16 07:15:00 CST` (`America/Chicago`)
- Verifier Model: `antigravity-hourly`
- Data and Documentation License: `CC0-1.0`
- Verification Software License: `Apache-2.0`
