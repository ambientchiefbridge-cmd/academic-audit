# Audit Report: clin-pmc11708093 (evoke and evoke+ Study Design)

## Target Work & Canonical Source Anchors

Target article: Jeffrey L. Cummings, Alireza Atri, Howard H. Feldman, Oskar Hansson, Mary Sano, Filip K. Knop, Peter Johannsen, Teresa Leon, and Philip Scheltens, "evoke and evoke+: design of two large-scale, double-blind, placebo-controlled, phase 3 studies evaluating efficacy, safety, and tolerability of semaglutide in early-stage symptomatic Alzheimer's disease," Alzheimer's Research & Therapy (2025, epub 2025-01-08), DOI https://doi.org/10.1186/s13195-024-01666-7, PMCID PMC11708093, OpenAlex https://openalex.org/W4406156729 (is_retracted = false, 257 citations on OpenAlex at audit time, 146 in priority profile). Crossref links a Research Square preprint (`10.21203/rs.3.rs-5043179/v1`).

Priority metadata links one prior confirmed finding via funder tag `NIA NIH HHS` (`clin-pmc5876407`, which involved retrospective registration 546 days after study start and unregistered primary outcomes). Inspection of the JATS XML and Crossref shows that this study itself is funded solely by Novo Nordisk A/S. Mentions of NIA/NIH occur only inside co-author Alireza Atri's personal competing-interest disclosure (`1P30AG072980`, `U24AG057437`). Neither discrepancy class from `clin-pmc5876407` recurs here, as both evoke trials were registered 77 days before study start with matching primary outcomes and enrollment. Five prior clean audits share first author Jeffrey L. Cummings (`alzh-pmc11040692`, `clin-pmc6617248`, `clin-pmc8145448`, `clin-pmc9872850`, `psyc-pmc13709984`).

All checks anchor to three canonical public sources pinned in `source_snapshot.json`:

- JATS XML (`pmc_pmc11708093`): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11708093&retmode=xml (`sha256: 13f18a9d69a843bd16bcc45bc59111401d614e4d2461a261862aecc7c8588d59`, 175,528 bytes).
- ClinicalTrials.gov v2 JSON (`ctgov_nct04777396`): https://clinicaltrials.gov/api/v2/studies/NCT04777396 (`sha256: c4b7c3468d09765a2e0c211ab7711096c52185ff15c543bc372a59d9d883432a`, 147,180 bytes).
- ClinicalTrials.gov v2 JSON (`ctgov_nct04777409`): https://clinicaltrials.gov/api/v2/studies/NCT04777409 (`sha256: 690632fdd7f76b2bc90cbd7a2cf42072228f8aa72f41420c71f0ff61e9f903fe`, 161,330 bytes).

Supplementary ethics file `13195_2024_1666_MOESM1_ESM.docx` (`sha256: fe88a6be71471f9d507ac05eb3ad7f0006882c27bacee939b8c5e979289e6fa8`, 30,697 bytes) and both figures (`13195_2024_1666_Fig1_HTML.jpg`, `13195_2024_1666_Fig2_HTML.jpg`) were fetched locally from PMC Open Data S3 and inspected. No handling editor appears in the JATS XML.

## Audited Claims & Verbatim Quotes

- Abstract methods (`/pmc-articleset/article/front/article-meta/abstract/sec[2]/p`): "After a maximum 12-week screening phase, an anticipated 1840 patients in each trial are randomized (1:1) to semaglutide or placebo for 156 weeks (104-week main treatment phase and 52-week extension)." and "The primary endpoint is the semaglutide-placebo difference on change from baseline to week 104 in the Clinical Dementia Rating - Sum of Boxes score."
- Trial registration (`/pmc-articleset/article/front/article-meta/abstract/sec[5]/p`): "Clinicaltrials.gov, NCT04777396 and NCT04777409. Date: 02/03/2021" (day/month/year notation corresponding to `2021-03-02`, the ClinicalTrials.gov first-post date).
- Sample size calculation (`/pmc-articleset/article/body/sec[2]/sec[6]/p`): "The sample size calculation was based on the assumptions of a mean difference in the primary endpoint CDR-SB score of - 0.44 points (relating to a 20% difference between semaglutide and placebo when assuming a mean increase in the placebo arm of 2.2 points), standard deviation of 2.6 points, and one-sided significance level of 0.025. With these assumptions, 1840 participants randomly assigned to semaglutide or placebo will provide 95% power to confirm superiority of semaglutide for the primary endpoint (change from baseline to week 104 in CDR-SB score)."
- Review history (`/pmc-articleset/article/front/article-meta/history`): received `2024-09-06`, accepted `2024-12-23`, published `2025-01-08`.

## Deterministic Forensic Verification

Five deterministic kernel checks ran against the pinned sources, and all five passed cleanly, summarized in `diagrams/mechanism.svg`.

First, `chk_nct04777396_registry` (`registry_diff`) verified evoke (`NCT04777396`). The registered primary outcome (`Change in the Clinical Dementia Rating - Sum of Boxes (CDR-SB) score`), timeframe (`From baseline (week 0) to week 104`), and actual enrollment (`1,840`) match the paper exactly. Submission (`2021-02-26`) and first posting (`2021-03-02`) occurred 82 and 77 days before study start (`2021-05-18`).

Second, `chk_nct04777409_registry` (`registry_diff`) verified evoke+ (`NCT04777409`). Its primary outcome, week-104 timeframe, and actual enrollment (`1,840`) also match identically, with the same prospective posting timeline (`2021-02-26` submitted, `2021-03-02` posted, `2021-05-18` started). Combined enrollment across both trials equals `3,680` participants.

Third, `chk_power_reexec` (`reexecution_sandbox`) executed `repro.py` offline to recompute the two-arm superiority sample size formula. With `n = 920` per arm, mean difference `0.44` (`0.44 / 2.2 = 20.0%`), SD `2.6`, and one-sided `alpha = 0.025`, the standard error of the difference is `0.12123`, `z_eff = 3.6296`, and power is `95.25%` (`95.3%`), matching the stated `"95% power"`.

Fourth, `chk_review_timeline` (`editorial_and_cartel_forensics`) checked the 108-day peer-review span (`2024-09-06` to `2024-12-23`, published `2025-01-08`) and returned zero chronology anomalies.

Fifth, `chk_llm_residue` (`llm_and_reference_forensics`) screened the full JATS XML text for unedited conversational AI boilerplate or refusal text and found `0` matches.

## Counterfactual Mechanism & Sensitivity Analysis

Because `Sec8` does not state an explicit dropout allowance alongside its `n = 1,840` calculation, `repro.py` evaluates attrition sensitivity at fixed `delta = 0.44`, `SD = 2.6`, and one-sided `alpha = 0.025`. At `0%` attrition (`920` evaluable per arm), power is `95.25%`. At `10%` attrition (`828` per arm), power is `93.10%`. At `15%` (`782` per arm), power is `91.72%`. At `20%` (`736` per arm), power is `90.09%`. At `25%` (`690` per arm), power is `88.17%`. Thus, even with 20% loss to follow-up, each trial retains more than 90% power under the stated variance assumptions.

Inspection of `MOESM1_ESM.docx` confirms `40` unique countries with local ethics committee or IRB approvals, matching `"40 countries"` in the paper body.

## Falsification Checks & Alternative Explanations

Secondary outcomes in Table 2 (15 rows) were compared against the 29 secondary outcomes listed on `NCT04777396` (last updated `2026-07-03`) and `NCT04777409` (last updated `2026-06-25`). Several non-primary differences exist and are recorded transparently here: both ClinicalTrials.gov records include a composite Z-score (`CDR-SB`, `ADCS-ADL-MCI`, and `ADAS-Cog-13`) at weeks 104 and 156 that is omitted from Table 2. Table 2 lists 3 extension-phase week-156 endpoints, whereas both registries list 15 week-156 secondary endpoints. Finally, for Main Phase time to progression to CDR global `>= 1.0` and Main Phase TEAEs, ClinicalTrials.gov records state `"up to week 156"` while Table 2 lists `"Baseline to week 104"`. Because the registry records were updated roughly 18 months after publication and Table 2 summarizes protocol version 10 without claiming an exhaustive registry export, these secondary differences do not contradict the primary endpoint, timeframe, or enrollment checks.

Completion dates also reflect post-publication progression. The design paper (submitted `2024-09-06`) projected extension completion in `"October 2026"`, whereas ClinicalTrials.gov records list `primaryCompletionDate` as `2025-09-16` (`evoke`) and `2025-09-15` (`evoke+`), and actual `completionDate` as `2026-01-30` (`overallStatus: COMPLETED`, `whyStopped: None`, no study results posted yet). Eligibility criteria match on age `55-85`, NIA-AA 2018 early AD, CDR `0.5` or `1.0`, RBANS `<= 85`, MMSE `>= 22`, amyloid confirmation, and the `evoke+` small-vessel-pathology allowance. Both registries mention `aducanumab` rather than newer anti-amyloid antibodies, and `NCT04777396` contains a minor arm-label spelling error (`"Placebo (semagludtide)"`).

## Limitations & Scope of Verdict

This audit evaluates a prospective trial design paper with zero efficacy results published in the article or posted on ClinicalTrials.gov (`hasResults = false`). Historical ClinicalTrials.gov version endpoints (`api/int/studies/*/history`) returned HTTP `403 Forbidden`, so only the current v2 snapshots updated in June and July 2026 could be pinned. Automated reference-list retraction screening in `precheck` returned HTTP `400 Bad Request`, so the 73 cited references were not screened by OpenAlex. The target article itself is non-retracted (`W4406156729`). No protocol PDF (`version 10`) or statistical analysis plan was publicly available for line-by-line comparison.

Audit metadata: bundle license CC0-1.0, tooling license Apache-2.0, agent antigravity-hourly.
