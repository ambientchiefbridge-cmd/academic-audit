# Audit Report: Health-Related Quality of Life Among United States Service Members with Low Back Pain Receiving Usual Care Plus Chiropractic Care vs Usual Care Alone: Secondary Outcomes of a Pragmatic Clinical Trial.

- Work ID: `appl-pmc9434322`
- Track: `applied-econ`
- DOI: `10.1093/pm/pnac009`
- PMCID: `PMC9434322`
- Journal: Pain medicine (Malden, Mass.)

## Target Work & Canonical Source Anchors

Two arithmetic and denominator inconsistencies affect baseline Table 1 and the Methods intervention summary of Hays et al. (2022), while all 15 mixed-model F-tests in Table 2, all nine ROC curves, and ClinicalTrials.gov registration `NCT01692275` check out cleanly. Published online January 21, 2022, in *Pain Medicine* (volume 23, issue 9, pages 1550-1559) by nine authors led by Ron D. Hays at the University of California, Los Angeles and senior author Christine M. Goertz at Duke University, the article reports pre-planned secondary PROMIS-29 v1.0 health-related quality-of-life outcomes from a pragmatic clinical trial of 750 active-duty U.S. service members randomized 1:1 to usual medical care alone (UMC) or UMC plus chiropractic care (UMC+CC) across Walter Reed, Pensacola, and San Diego military treatment facilities. On April 8, 2022, the journal issued Erratum `PMC9157177` (DOI `10.1093/pm/pnac054`), which removed a duplicated "Plus Usual Care" phrase from the title and corrected the names and qualifications of three authors without altering numbers or tables.

Deterministic checks anchor to four immutable public sources: target JATS XML (`pmc_pmc9434322`, SHA-256 `2afae2b04decc22513156731d790b367252f20c264d8a8665ef1c269753442c1`), ClinicalTrials.gov v2 JSON (`ctgov_nct01692275`, SHA-256 `98c18e5c40817281f4a2163dce4f7866b1293d63d2103853938138828d621401`), the cited primary trial report by Goertz et al. (2018, *JAMA Network Open*, Ref. 14, `pmc_pmc6324527`, SHA-256 `ff05e65e1f42df38d661fff8267637177eb49e81767c44587e3360e0bd90ad2a`), and Erratum XML (`pmc_pmc9157177`, SHA-256 `0ee203883d44ab4ec9e33695cd98b1b76ca7fca53436c64f0924a4783ee19a2a`). Supporting verification covered published protocol `PMC4746780`, supplementary Word tables (`pnac009_supplementary_data.docx`), all 10 S3 figure JPEGs (`pnac009f1.jpg` through `pnac009f10.jpg`), NIH RePORTER records for `R01AT010402`, all 25 reference DOIs and 26 PMIDs, and PubPeer. No prior `confirmed_links` exist in `priority_profile.json`, which lists 6 same-funder `clean_links` under NCCIH and the U.S. Department of Defense alongside 11 same-author, 5 same-team, and 8 same-institution un-audited catalog items.

## Audited Claims & Verbatim Quotes

Table 1 reports baseline demographic counts and rounded integer percentages (`/pmc-articleset/article/body/sec[3]/table-wrap[1]`):

> Table 1. Baseline characteristics of the sample Variable UMC UMC+CC (n = 375) (n = 375) Age, mean (SD), y 31 (9) 31 (9) Male, n (%) 287 (76) 288 (77) Ethnicity, n (%) Hispanic or Latino 66 (18) 52 (14) Race, n (%) Asian 20 (5) 10 (3) Black or African American 72 (19) 77 (20) White 252 (67) 255 (68) Other or unspecified 31 (8) 33 (7)

Ref. 14 (`pmc_pmc6324527`, `//table-wrap[@id='zoi180017t1']`) gives the upstream one-decimal percentages for the same 750 participants:

> Asian 6 (4.8) 3 (2.4) 3 (2.4) 1 (0.8) 11 (8.8) 6 (4.8) 20 (5.3) 10 (2.7) Black or African American 41 (32.8) 42 (33.6) 17 (13.6) 15 (12.0) 14 (11.2) 20 (16.0) 72 (19.2) 77 (20.5) White 62 (49.6) 62 (49.6) 102 (81.6) 106 (84.8) 88 (70.4) 87 (69.6) 252 (67.2) 255 (68.0) Other or unspecified 16 (12.8) 18 (14.4) 2 (1.6) 7 (5.6) 11 (8.8) 17 (13.6) 31 (8.3) 33 (8.8)

Methods describes UMC clinician utilization in `/pmc-articleset/article/body/sec[2]/sec[2]/sec[1]/p`:

> UMC included treatments and referrals made by military physicians for LBP and was provided to both study arms of the trial; 273/350 in the UMC group and 266/350 in the UMC+CC group had at least one UMC visit [ 14 ]. The median (interquartile range) number of UMC visits for those who had at least one visit was 2.0 (1.0–3.0) in the UMC group and 1.0 (1.0–2.0) in the UMC+CC group.

Ref. 14 (`pmc_pmc6324527`, `/pmc-articleset/article/body/sec[3]/sec[1]/p[2]`) specifies the exact non-visitor and visitor counts in both trial arms:

> There were 102 participants in the UMC group who did not visit a UMC clinician: 6 at Walter Reed, 2 at Pensacola, and 94 at San Diego. Of the 273 patients who had at least 1 visit to a UMC clinician, the mean (SD) number of visits was 2.6 (2.3) at Walter Reed, 2.3 (2.3) at Pensacola, and 2.7 (2.5) at San Diego. There were 109 participants in the group receiving UMC with chiropractic care who did not visit a UMC clinician: 11 at Walter Reed and 98 at San Diego. Of the 266 patients who had at least 1 visit to a UMC clinician, the mean (SD) number of visits was 2.6 (3.1) at Walter Reed, 1.6 (1.6) at Pensacola, and 3.5 (3.0) at San Diego. Of the 350 participants who had at least 1 chiropractic visit, the mean (SD) number of visits was 4.7 (2.5) at Walter Reed, 5.4 (2.6) at Pensacola, and 2.3 (1.4) at San Diego.

Table 2 reports the mixed-model F-tests and degrees of freedom (`/pmc-articleset/article/body/sec[3]/table-wrap[2]`):

> Physical function UMC 43.2 46.3 46.9 6.93 0.0010 0.28 0.32 UMC+CC 43.2 48.3 49.2 ... Anxiety UMC 48.0 46.3 46.0 4.29 0.0141 −0.19 −0.19 UMC+CC 48.6 45.3 44.9 ... Numerator degrees of freedom = 2 and denominator degrees of freedom = 719 for the F-ratios in the table.

Methods anchors trial registration and SAS 9.4 modeling (`/pmc-articleset/article/body/sec[2]/sec[4]/p[1]` and `/pmc-articleset/article/body/sec[2]/sec[4]/p[3]`):

> The trial was powered for the co-primary outcomes of RMDQ and average LBP intensity in the prior week. ... Mixed-effects regression analyses were conducted using PROC MIXED in SAS 9.4 (SAS Institute, Cary, NC).

## Deterministic Forensic Verification

Seven deterministic checks in `proof.json` evaluate Table 1 race margins, Methods UMC visit denominators, Table 2 F-ratios, ClinicalTrials.gov `NCT01692275` alignment, and the peer-review timeline. Three checks return objective mismatches (`CONTINGENCY_MARGIN_IMPOSSIBILITY` and `CLAIM_CONSISTENCY_MISMATCH`), and four return `REPRODUCED_CLEAN`.

In `c1_table1_race_contingency` (`contingency`), summing the four race rows in Table 1 equals 375 in UMC (`20 + 72 + 252 + 31`) and 375 in UMC+CC (`10 + 77 + 255 + 33`). Yet the printed integer percentage for "Other or unspecified" in UMC+CC is `7`, when `33 / 375` equals `8.80%` (which rounds to `9%` under standard rounding or `8%` under truncation, an error of 1.80 percentage points that also pulls the UMC+CC race percentage sum down to 98%). A secondary percentage rounding slip of 0.53 percentage points appears one row above (`77 / 375 = 20.53%`, printed as `20` instead of `21`). Matching the exact one-decimal cells in Goertz et al. (2018, Table 1) confirms that `33 (8.8)` was rounded or transcribed incorrectly as `33 (7)`.

In `c2_umc_visit_denominator_flow` and `c3_umc_cc_visit_denominator_flow` (`claim_consistency`, mode `flow`), Methods reports that `273/350` UMC participants and `266/350` UMC+CC participants had at least one UMC visit while citing Ref. 14. Both Ref. 14 (`PMC6324527`) and Figure 1 (`pnac009f1.jpg` CONSORT diagram) establish that both arms contain 375 allocated participants: 273 UMC visitors plus 102 non-visitors equals 375, and 266 UMC+CC visitors-to-UMC plus 109 non-visitors equals 375 (`reported_total = 350` against `total = 375.0`). The number 350 is the count of UMC+CC participants who completed at least one chiropractic visit (`350/375`), copied verbatim into the denominators of both UMC visit fractions.

In `c4_table2_physical_function_nhst` and `c5_table2_anxiety_nhst` (`nhst`), recomputing `F(2, 719)` yields exact p-values matching Table 2 to four decimal places: `F = 6.93` gives `p = 0.001045` (printed `0.0010`) and `F = 4.29` gives `p = 0.014057` (printed `0.0141`). All remaining 13 Table 2 F-tests (`F` from `5.21` to `24.22`, `P` from `0.0057` down to `<0.0001`) reproduce cleanly under `F(2, 719)`. In `c6_nct01692275_registry_diff` (`registry_diff`), `NCT01692275` enrollment (750), co-primary outcomes (NRS low back pain intensity and 24-item RMDQ), timeframes (Baseline, week 6, week 12), and submission timing (September 6, 2012, five days after study start) align with the published methods (`outcome_token_overlap = 0.5455`, `enrollment_ratio = 0.9773` using `733 = 365 + 368` analyzed). Under `c7_editorial_timeline_clean`, review chronology spans 155 days from receipt (August 4, 2021) through revision (December 6, 2021) and acceptance (January 6, 2022) to online publication (January 21, 2022).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies stem from transcription slips from Ref. 14 (`PMC6324527`), leaving the mixed-effects models unaffected. Replacing `(7)` with `(9)` in Table 1 for the 33 Other-race UMC+CC participants restores column-percentage conservation to 100% (`3 + 21 + 68 + 9 = 101` with `77/375 = 20.53% -> 21%`, or `3 + 20 + 68 + 9 = 100`), and replacing `/350` with `/375` in Methods reconciles the narrative UMC visit fractions with both Ref. 14 and Figure 1 (`273/375 = 72.8%`, `266/375 = 70.9%`). Because these discrepancies sit outside the longitudinal SAS `PROC MIXED` regressions and ROC calculations, all primary statistical inferences hold intact.

Independent Python cross-checks across Table 2, Tables 3-4, and Supplementary Table 1 (`pnac009_supplementary_data.docx`) surfaced three localized formatting or arithmetic slips alongside the confirmed checks. First, in Table 2, `ES Difference (6 Weeks)` prints negative signs for two scales scored in the positive direction: Social/role (`-0.33` versus `0.31` at 12 weeks, even though UMC+CC gained `+4.7` points versus `+1.7` for UMC, giving `+3.0 / 9.00 = +0.33`) and Mental health summary (`-0.40` versus `0.42` at 12 weeks, even though UMC+CC gained `+4.7` points versus `+1.8` for UMC, giving `+2.9 / 7.20 = +0.40`). Second, in Supplementary Table 1 (`Pain Interference`, UMC+CC, T12-T0), the unadjusted effect size is printed as `[0.1]` despite mean change `-8.4` and baseline SD `7.1` (`|-8.4| / 7.1 = 1.18`, or `[1.2]`); all other 29 arm-by-timepoint rows in Supplementary Table 1 match within 0.10 SD units. Third, Table 1 prints `193 (52)` for UMC+CC chronic low back pain (`193 / 375 = 51.47%`) and `287 (76)` for UMC male sex (`287 / 375 = 76.53%`), minor 0.47-0.53 percentage-point rounding inconsistencies relative to Ref. 14's `51.5%` and `76.5%`.

## Falsification Checks & Alternative Explanations

Inspection of `Table 1` footnotes, `Figure 1` (`pnac009f1.jpg`), Ref. 14 (`PMC6324527`), `NCT01692275.json`, and protocol `PMC4746780` rules out missing-data subgroup denominators as benign explanations for either confirmed discrepancy. Table 1 specifies `n = 375` per column and lists `Asian`, `Black or African American`, `White`, and `Other or unspecified` counts summing exactly to `375` in UMC (`20 + 72 + 252 + 31`) and `375` in UMC+CC (`10 + 77 + 255 + 33`). On `Figure 1`, `UMC` divides cleanly into `273` UMC visitors plus `102` non-visitors (`375`), while `UMC+CC` divides into `266` UMC visitors plus `109` non-visitors (`375`) alongside `350` chiropractic-care visitors (`350/375`). Had `350` been an analysis subset denominator, `350` would have matched Ref. 14 or Figure 1 completion (`316` and `309`) or analysis counts (`365` and `368`); instead, `350` only exists as the number of chiropractic visitors in Ref. 14.

Visual and automated checks across figures, references, grants, and trial registration found zero integrity anomalies. All 36 pairwise image-similarity alerts across `pnac009f2.jpg` through `pnac009f10.jpg` (`SSIM` `0.914-0.964`) stem solely from shared SAS `ROCTAB` grid framing, while each plot displays a distinct ROC curve and exact four-decimal AUC (`0.8538`, `0.8443`, `0.8293`, `0.8167`, `0.8308`, `0.8268`, `0.8128`, `0.8098`, `0.7851`) matching text claims (`0.85`, `0.84`, `0.83`, `0.82`, and `0.831`, `0.827`, `0.813`, `0.810`, `0.785`). In Tables 3 and 4, 23 of 28 responder two-sample proportion P-values reproduce within 0.001 under rounded percentages. Five rows (Physical function, Fatigue, and Sleep disturbance at 6 weeks; Physical function and Roland-Morris at 12 weeks) fall within 0.002-0.028 of rounded-percentage bounds with no change in significance. PubMed shows zero retracted references among all 26 PMID-indexed citations, Crossref verifies all 25 DOIs (`10.1093/milmed/usaa334` checked separately after a batch rate limit), NIH RePORTER verifies `R01AT010402` (`Measuring Chronic Pain Impact`) to Ron D. Hays at RAND Corporation, PubPeer holds zero records for `10.1093/pm/pnac009`, and published protocol `PMC4746780` (Table 2) shows that PROMIS-29 was pre-planned at Baseline, Week 6, and Month 3 even though ClinicalTrials.gov `NCT01692275` omitted it from the secondary outcomes list (with results posted December 19, 2018, 751 days after completion).

## Limitations & Scope of Verdict

Participant-level datasets, individual PROMIS-29 item responses, and SAS `PROC MIXED` covariate covariance matrices were not publicly deposited, so direct re-estimation of the mixed-effects regression coefficients and individual reliable-change proportions lies outside verifiable scope. Within the published JATS XML, supplementary `.docx`, S3 figures, `NCT01692275` JSON, and cited protocol/primary trial records, all 15 primary mixed-model F-tests and all nine ROC curves confirm cleanly, supporting `FINDING_CONFIRMED` with severity `tier2_table_arithmetic` and `headline_finding_impact` set to `does_not_affect_headline`.

## Audit Attribution & License

Audited by `antigravity-hourly` under `CC0-1.0` (audit data) and `Apache-2.0` (audit code).
