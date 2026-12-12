# Audit Report: Safety and efficacy of individualized target transcranial magnetic stimulation for major depressive disorder based on DLPFC-pgACC functional connectivity: a randomized, sham-controlled clinical trial.

- Work ID: `clin-pmc13786984`
- Track: `clinical-trials`
- Verdict: `REPRODUCED_CLEAN`
- DOI: `10.1186/s12916-026-05168-1`
- PMCID: `PMC13786984`
- PMID: `43058724`
- Journal: `BMC medicine` (ISSN `1741-7015`)
- Contributor Model: `antigravity-hourly`

## Target Work & Canonical Source Anchors

This audit verifies Liu, Zhang, Lv, Zhang, Tang, Liu, Zhou, Guo, Guan, Luo, Zhao, Zang, Li, Han, Wang, Cai, and Wang (2026), published in BMC Medicine on 2026-08-26 (`received_date`: `2026-04-30`, `accepted_date`: `2026-08-17`, turnaround `109` days, OpenAlex `W7204229678`, `is_retracted: false`, Crossref `update-to: null`). The trial evaluates a 10-day accelerated intermittent theta-burst stimulation (IT-TMS) protocol targeting the left dorsolateral prefrontal cortex node maximally negatively correlated with the pregenual anterior cingulate cortex (`pgACC`), delivered concurrently with standardized venlafaxine across 68 randomized patients with major depressive disorder (`N = 31` IT-TMS vs `N = 34` sham in final intention-to-treat analyses).

Verification anchors directly to the two SHA-256-pinned canonical sources in `source_snapshot.json`:

1. `pmc_pmc13786984` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13786984&retmode=xml`, SHA-256 `d1ef37558f80e86cec93cbbbd22f0de43991106862b9c62ac4675decbf324554` (`142,106` bytes, retrieved `2026-12-12T19:59:43Z` / `2026-12-12 13:59:43 CST`).
2. `ctgov_nct05577481` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05577481`, SHA-256 `a7ad196105f93b7c8119a38bb437246dc1b4da34ea4c94a32954260001ae069b`.

For external cross-validation of timeline and design specifications, this audit also retrieved the peer-reviewed trial protocol (`PMC11552025`, BMJ Open, November 2024, DOI `10.1136/bmjopen-2023-081520`, received `2023-10-30`, accepted `2024-10-17`, published `2024-11-07`, SHA-256 `84159c95a5241501a0621def91707e062bdab237cf1bf90d1f359d8c9db86c09`).

## Audited Claims & Verbatim Quotes

All eight machine-verified proof checks anchor verbatim to canonical JATS XML XPaths in `PMC13786984_fullText.xml`:

1. Primary endpoint definition (`/pmc-articleset/article/front/article-meta/abstract`): `"The primary outcome is the percentage change in the 17-item Hamilton Rating Scale for Depression (HAMD-17) score from baseline to the end of treatment."`
2. Baseline continuous HAMD-17 distribution (`/pmc-articleset/article/body/sec[3]/sec[1]/p[3]/table-wrap`): `"HAMD 25.48 4.37 26.74 4.36"`.
3. Baseline categorical smoking counts (`/pmc-articleset/article/body/sec[3]/sec[1]/p[3]/table-wrap`): `"Daily Smoking Yes 8 25.81 3 8.82"`.
4. Primary Day-10 percentage HAMD reduction (`/pmc-articleset/article/body/sec[3]/sec[2]/p[2]/table-wrap`): `"64.32 55.9, 72.7 41.42 33.9, 48.8 22.9 11.9, 33.9 1.03 0.0001"`.
5. Primary Day-10 absolute HAMD point reduction (`/pmc-articleset/article/body/sec[3]/sec[2]/p[5]`): `"At treatment endpoint, the IT-TMS group demonstrated a mean HAMD score reduction of 16.23 points (SD = 6.05) from baseline, compared with 10.97 points (SD = 5.77) in the sham group"` (`5.26` points difference, 95% CI `2.27` to `8.24`, `P < 0.001`).
6. Adverse reaction incidence (`/pmc-articleset/article/body/sec[3]/sec[3]/p[2]/table-wrap`): `"Headache 6 19.35 1 2.94 0.047"`.
7. Funding and commercial COI declaration (`/pmc-articleset/article/back/notes[4]`): `"All authors report no financial relationships with commercial interests."`

## Deterministic Forensic Verification

All eight formal checks in `proof.json` and every auxiliary check across Tables 1 through 4 and Methods reproduced cleanly under `REPRODUCED_CLEAN`:

1. Trial registry alignment (`verify_trial_registry_alignment`): Outcome token overlap between `NCT05577481` (`Change in the 17-Item Hamilton Rating Scale for Depression (HAMD-17) Score from Baseline to 4 weeks post treatment`) and `PMC13786984` equals `0.6667` (`>= 0.25`), and analyzed enrollment (`65`) vs registered `ACTUAL` enrollment (`68`) yields retention ratio `0.9559`. Zero formal divergences triggered (`REPRODUCED_CLEAN`).
2. Baseline Table 1 categorical integrity (`verify_contingency`): All 11 demographic and clinical variables (26 subgroup rows) sum exactly to `31` in the IT-TMS arm and `34` in the sham arm (`N = 65`), and all 52 printed percentages match exact integer fractions (`25.81% = 8/31`, `8.82% = 3/34`, `74.19% = 23/31`, `91.18% = 31/34`, `P = 0.0993` exact Fisher).
3. Baseline and endpoint mean-SD feasibility (`verify_grim`, `verify_grimmer`): Every baseline continuous score in Table 1 (`Age`, `HAMD`, `HAMA`, `MADRS`, `PDQ-D`, `SI`, 12 group-level pairs) and both Day-10 HAMD point reductions in `Par39` (`16.23`, SD `6.05`, `n = 31`; `10.97`, SD `5.77`, `n = 34`) admit valid integer sample sums and variance parity (`feasible = true`).
4. Baseline randomization uniformity (`verify_baseline_table_carlisle`): Across 6 continuous scales (two-sample Welch p-values `0.2495` to `0.8263`) and 4 categorical features (p-values `0.0682` to `0.9732`), the correlation-adjusted Carlisle-Stouffer statistic (`max_corr = 0.5`) yields `Z = -0.1378` (`P = 0.8904`; Fisher combined `P = 0.6446`), consistent with genuine block randomization.
5. Linear mixed-effects (LMM) efficacy parameters (`verify_regression_parameter`, `verify_nhst`): Across all 5 timepoints in Table 2 (Day 5 through Week 8 post-treatment), every printed between-group difference equals `IT-TMS - Sham` (`19.90`, `22.90`, `26.50`, `20.90`, `18.70`), every 95% confidence interval matches a symmetric Wald interval (`SE = 5.255` to `5.612`), Cohen's `d` (`0.90` to `1.18`) tracks CI-implied pooled SDs (`0.88` to `1.18`), and all 15 LMM parameters in Table 2, `Par39` (HAMD points), and `Par40` (HAMA points) reproduce their reported P values at asymptotic LMM degrees of freedom (`df_resid = 1000`). At treatment end (`Par39`), `t(63) = 3.4538` implies `P = 0.000994 < 0.001`.
6. Response and remission odds ratios (Table 3) and adverse reactions (Table 4): All 20 `n/N` response and remission percentages reflect documented follow-up attrition (`34 -> 32 -> 31` in Sham). Zero-cell Day-5 remission (`5/31` vs `0/34`) reproduces exact Haldane-corrected OR `14.32` (printed `14.30`, 95% CI `0.76-270.63` vs `0.8-270.6`) and exact two-sided Fisher `P = 0.02057` (`0.0206`). All 12 Table 4 adverse-event comparisons match `scipy.stats.fisher_exact` within `0.0005` (`Headache`: `6/31` = `19.35%` vs `1/34` = `2.94%`, Fisher `P = 0.04746 -> 0.047`).
7. PASS 15 power and COI verification (`verify_undisclosed_coi`): Anticipated efficacy (`55%` vs `20%`, SD `0.45`, alpha `0.05`) gives `n = 27` per arm (`54` total, exact noncentral-t power `0.8008`), inflating for 20% attrition (`54 / 0.80 = 67.5 -> 68`). NSFC grant `82330043` matches Crossref (`ROR 01h0zpd94`) with no corporate sponsor omissions detected.

## Counterfactual Mechanism & Sensitivity Analysis

Because primary endpoint percentages (`Par29`, Table 2) rely on mixed-effects repeated-measures covariance, we tested whether inference flips under alternative specifications:

1. Timeframe counterfactual (Day 10 vs Week 4): Had the primary evaluation been fixed strictly at Week 4 post-treatment (`Timepoint 5`) as entered on ClinicalTrials.gov `NCT05577481`, both Table 2 (`20.9%`, 95% CI `10.4-31.4`, `d = 0.98`, `P = 0.0002`) and `Par39` (`4.64` points, 95% CI `1.66-7.63`, `P = 0.003`) remain highly significant in the exact same direction.
2. Unadjusted vs mixed-effects contrast counterfactual: Unadjusted two-sample testing on reported Day-10 HAMD point reductions (`16.23` SD `6.05` vs `10.97` SD `5.77`) gives `t(63) = 3.579` (`P = 0.00067`), confirming that baseline covariate and random-intercept adjustment neither created nor reversed statistical significance.

## Falsification Checks & Alternative Explanations

Four potential alternative explanations for apparent irregularities were explicitly tested and resolved without altering `REPRODUCED_CLEAN`:

1. ClinicalTrials.gov vs published primary timeframe and blinding: `NCT05577481` (`lastUpdateSubmitDate: 2026-04-21`) still specifies `Baseline to 4 weeks post treatment` (`TRIPLE` masking) and omits `CGI`, while `PMC13786984` does not explicitly discuss `NCT05577481`'s 4-week wording and omits longitudinal `BSI-CV`, `SDS`, `SAS`, `ISI`, `THINC-it`, and resting-state fMRI outcomes. However, inspecting the pre-completion peer-reviewed BMJ Open protocol (`PMC11552025`, submitted October 30, 2023, before `primaryCompletionDate: 2025-01-30`) confirms that `baseline and after 10 days of treatment` and unblinded TMS operators/research nurses (`double-blind` for participants, clinicians, and assessors) were pre-specified prior to unblinding.
2. Discussion headache rate typo (`Par47`): Discussion paragraph `Par47` reports headache incidence as `(16.13%)`, which equals `5/31` (Dizziness in Table 4), contradicting Results `Par41` and Table 4 (`6/31 = 19.35%`, Fisher `P = 0.047`). Recomputing Table 4 confirms `6/31` (`19.35%`) against `1/34` (`2.94%`) is the true numerator behind `P = 0.047`; the Discussion text reflects a copy-paste error rather than altered data.
3. Results prose decimal truncation (`Par29`): Five percentages in `Par29` (`73.2%`, `46.7%`, `55.4%`, `61.9%`, `80.6%`) truncate rather than round Table 2 values (`73.29%`, `46.79%`, `55.43%`, `61.97%`, `80.67%`), introducing at most `0.09` percentage points difference.
4. Conditional vs crude odds ratios in Table 3: Response GLMM ORs (`22.16` to `52.19`) exceed crude contingency ORs (`7.46` to `10.50`), expected behavior for subject-specific random-intercept logistic GLMMs, and log-OR Wald intervals match every reported P value (`0.0048`, `0.0001`, `0.0005`, `0.0799`, `0.1340`).

## Limitations & Scope of Verdict

This audit establishes deterministic numerical, distributional, and registry-domain consistency across published tables, text, ClinicalTrials.gov `NCT05577481`, and protocol `PMC11552025`, earning `REPRODUCED_CLEAN`. Individual participant-level datasets were not deposited (`Data availability: available upon reasonable request`; `ipdSharing: NO` on `NCT05577481`), preventing full GLMM and covariate-adjusted LMM re-estimation, and supplementary binary files (`Additional file 1` and `Additional file 2`, containing Tables S1-S3 and Figures S1-S3) and `Fig. 1` plot geometry were not audited from raw binary assets.

## License & AI-Assistance Disclosure

Audit artifacts (`report.md`, `proof.json`, `source_snapshot.json`, and `diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Forensic verification modules under `tools/` remain licensed under `Apache-2.0`. Automated inspection, statistical verification, and drafting were assisted by `antigravity-hourly`, with every quote anchor and deterministic test executed directly against canonical XML and JSON sources.
