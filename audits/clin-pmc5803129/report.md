# Audit Report: Arthroscopic subacromial decompression for subacromial shoulder pain (CSAW): a multicentre, pragmatic, parallel group, placebo-controlled, three-group, randomised surgical trial

- Work ID: `clin-pmc5803129`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32457-1`
- PMCID: `PMC5803129`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is Beard et al. (2018), a multicentre, pragmatic, parallel-group, three-arm randomised surgical trial in The Lancet (DOI 10.1016/s0140-6736(17)32457-1) comparing arthroscopic subacromial decompression (n=106), investigational arthroscopy only (n=103), and no treatment (n=104) across UK NHS hospitals. The canonical sources are the JATS XML full text (`pmc_pmc5803129`) and the ClinicalTrials.gov registry record NCT01623011 (`ctgov_nct01623011`), both recorded with SHA-256 digests in `source_snapshot.json`.

The trial randomly assigned 313 patients using a computer-generated minimisation algorithm stratified by age, sex, baseline Oxford Shoulder Score (OSS), and recruiting site. The primary outcome was the OSS at 6 months post-randomisation, available for 274 participants (90 decompression, 94 arthroscopy only, 90 no treatment). The JATS XML contains three tables (Tables 1 to 3) and two figures. No figure images were digitized; all audited quantities were extracted from the XML tables, prose, and NCT JSON.

## Audited Claims & Verbatim Quotes

Four deterministic checks were run on Table 1 baseline sex counts, 6-month non-receipt proportions in Results, baseline covariate balance across the two surgical arms, and trial registration alignment. Table 1 prints "Decompression (n=106) Arthroscopy only (n=103) No treatment (n=104) Female 54 (51%) 52 (50%) 52 (50%)". The Results text reports treatment non-receipt at 6 months as "24 (23%), 43 (42%), and 12 (12%) of the decompression, arthroscopy only, and no-treatment groups, respectively". Continuous baseline variables in Table 1 include Age, OSS, Modified Constant-Murley Score, PainDETECT Score, HADS Depression and Anxiety Scores, EQ VAS, and EQ-5D-3L Index. Trial registration is anchored in Methods via "This trial has been registered at ClinicalTrials.gov , number NCT01623011 ."

## Deterministic Forensic Verification

1. `chk-t1-female-by-arm` (contingency): Female counts by arm are 54/106 (50.94%, printed 51%), 52/103 (50.49%, printed 50%), and 52/104 (50.00%, printed 50%). All three percentages reproduce cleanly at 0 decimals, and arm totals sum to 313. Verdict: REPRODUCED_CLEAN.
2. `chk-results-nonreceipt-6mo` (contingency): Six-month non-receipt counts are 24/106 (22.64%, printed 23%), 43/103 (41.75%, printed 42%), and 12/104 (11.54%, printed 12%). All three percentages match 0-decimal rounding cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-carlisle-baseline-surgical` (baseline_carlisle): Across eight continuous baseline variables comparing the two masked surgical arms (Decompression n=106 vs Arthroscopy only n=103), the unadjusted independent Stouffer Z is -3.045 (p=0.0023), reflecting exact printed ties in HADS Depression (5.0 vs 5.0) and HADS Anxiety (6.3 vs 6.3). Because the trial used minimisation on age, sex, OSS, and site, and because HADS and pain/QoL scales are correlated, the correlation-adjusted Carlisle-Stouffer test (rho=0.5) yields Z = -1.435 (two-sided p = 0.151) and Fisher combined p = 0.419. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct01623011` (registry_diff): NCT01623011 lists primary outcome "Oxford Shoulder Score" at "6 months post randomisation" (token overlap 0.667) and actual enrollment 313 against 274 analyzed at 6 months (ratio 0.8754, within the 25% threshold). First submission on 2012-06-15 preceded the 2012-09-14 start date by 91 days. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every verified count and percentage in Table 1 and Results lies within 0.5 percentage points of its exact fraction. In the Carlisle-Stouffer baseline check, setting inter-variable correlation rho=0 treats all eight clinical scores as independent, whereas clinical shoulder pain, function, anxiety, depression, and EQ-5D utility scores share strong empirical correlations and were further balanced via minimisation on baseline OSS, age, sex, and site. Under correlation adjustment (rho=0.5), p=0.151 is well above the 0.001 anomaly threshold.

## Falsification Checks & Alternative Explanations

We checked whether any Table 1 or Results percentages differed from reported arm denominators due to missing baseline data. Table 1 explicitly annotates reduced sample sizes where baseline questionnaires were incomplete (for example, Modified Constant-Murley n=102, 101, 100; HADS Depression n=105, 102, 104), and those exact reduced denominators were supplied to the Carlisle-Stouffer kernel. All Table 2 and Table 3 mean differences are model-adjusted estimates from mixed-effects analyses adjusting for baseline OSS and minimisation covariates, explaining why printed mean differences (for example, -1.3 at 6 months) differ slightly from raw unadjusted differences (32.7 - 34.2 = -1.5).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the four deterministic checks above on Table 1 baseline sex and continuous covariates, 6-month compliance counts, and NCT01623011 registry alignment. It does not re-estimate mixed-effects regression models for Table 2 or Table 3 from individual participant data, which were not deposited in the JATS source. NCT01623011 was last updated on 2024-05-30 (3087 days after primary completion on 2015-12-15); no pre-completion registry archive was examined, and this post-completion update is noted as metadata rather than an endpoint discrepancy.
