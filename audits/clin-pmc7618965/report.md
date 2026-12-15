# Audit Report: Safety and efficacy of malaria vaccine candidate R21/Matrix-M in African children: a multicentre, double-blind, randomised, phase 3 trial

- Work ID: `clin-pmc7618965`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)02511-4`
- PMCID: `PMC7618965`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the phase 3 trial of the R21/Matrix-M malaria vaccine in The Lancet (DOI 10.1016/s0140-6736(23)02511-4), audited under the clinical-trials track. The canonical anchors are the JATS XML full text (`pmc_pmc7618965`) and the ClinicalTrials.gov record NCT04704830 (`ctgov_nct04704830`), both hashed in `source_snapshot.json`. Note that the Discussion cites NCT05155579 and NCT05385510 as separate ongoing studies; the phase 3 trial itself is NCT04704830.

All numerical values below are printed unless labelled as derived. Between April 14, 2021, and Jan 12, 2022, 5477 children were screened, 5139 were randomly assigned (2:1), 4878 received at least one dose (3252 R21/Matrix-M, 1626 control), and 4644 were reported in Table 1 for the modified per-protocol analysis (3103 R21/Matrix-M, 1541 control). The JATS file contains four tables (Tables 1 to 4) and two figure captions; no figure image was read.

## Audited Claims & Verbatim Quotes

Six claims were checked: Table 1 bed-net counts at day 70 (`No adequate bed net 92/3096 (2·9%) 52/1535 (3·4%) 144/4631 (3·1%) Adequate bed net 3006/3096 (97·1%) 1483/1535 (96·6%) 4489/4631 (96·9%)`), Table 2 All-sites participant and episode-count breakdowns (`R21/Matrix-M 3102 2639 (85·1) 335 (10·8%) 88 (2·8%) 41 (1·3%)`), Table 1 sex counts, seasonal and standard primary vaccine efficacy estimates (`0·75 (0·71-0·79)` and `0·68 (0·61-0·74)`), and ClinicalTrials.gov registration (`NCT04704830`).

## Deterministic Forensic Verification

1. `chk-t1-bednet-conservation` (`contingency`): In Table 1, R21/Matrix-M bed-net categories sum to 92 + 3006 = 3098, whereas the printed denominator in both rows is 3096 (and Total sums to 144 + 4489 = 4633 against a printed denominator of 4631). Additionally, 92/3096 = 2.972% (and 92/3098 = 2.970%) rounds to 3.0% rather than the printed 2.9%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t2-all-sites-episodes` (`contingency`): In Table 2 under "Time to all clinical malaria episodes", the four mutually exclusive episode-count bins for R21/Matrix-M at All sites sum to 2639 + 335 + 88 + 41 = 3103 (matching Table 1 n=3103), whereas the printed `Number of participants` column states 3102. The same 1-participant mismatch appears at Standard sites (1381 + 124 + 28 + 11 = 1544 vs 1543 printed) and at the Dande site (693 + 71 + 9 + 4 = 777 vs 776 printed). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t1-sex-by-arm` (`contingency`): Table 1 sex counts sum to 3103 and 1541 (4644 total), and all four 1-decimal percentages (51.8%, 48.2%, 52.2%, 47.8%) match exact values. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-ve-seasonal-first` (`table_ratio_and_subgroup`): Converting adjusted seasonal VE 0.75 (0.71-0.79) via HR = 1 - VE gives HR 0.25 (0.21-0.29), with geometric midpoint 0.247 (asymmetry z=0.0802). Verdict: REPRODUCED_CLEAN.
5. `chk-t2-ve-standard-first` (`table_ratio_and_subgroup`): Converting adjusted standard VE 0.68 (0.61-0.74) via HR = 1 - VE gives HR 0.32 (0.26-0.39), with geometric midpoint 0.318 (asymmetry z=0.0472). Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct04704830` (`registry_diff`): NCT04704830 was submitted on 2021-01-07, 111 days before study start on 2021-04-29, with planned enrollment 4800 vs 4878 first-dose recipients and matching primary efficacy endpoints. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under count conservation, either two R21/Matrix-M participants in Table 1 lacked a bed-net denominator update (3098 vs 3096) or two responses were counted in both rows; similarly, in Table 2, one Dande participant (driving 777 vs 776, 1544 vs 1543, and 3103 vs 3102) appears in the episode-bin columns while omitted from the `Number of participants` column (and Results prose `464 (15·0%) of 3102`). Two additional minor discrepancies were noted without separate failure counts: in Table 1, severely underweight R21/Matrix-M is printed as 55/3102 (1.7%) where 55/3102 = 1.773% rounds to 1.8% (making category percentages sum to 99.9%), and in the Discussion first paragraph, the "primary analysis" at seasonal and standard sites is quoted as `75% (72-79)` and `67% (59-73)` (matching multiple-episode standard VE in Table 2 rather than time-to-first-episode `75% [71-79]` and `68% [61-74]`).

## Falsification Checks & Alternative Explanations

We checked Table 1 footnote `*` ("Denominators differ due to missing data"): missing data explains 3096 < 3103, but cannot explain why the two mutually exclusive categories (`92` and `3006`) sum to 3098 rather than 3096 (and `144 + 4489 = 4633` rather than 4631). We also checked whether the Table 2 `3102` total reflected exclusion of one participant without follow-up after day 14: if one participant was excluded from `Time to first clinical malaria episode`, that participant should not simultaneously appear in the four mutually exclusive episode-count bins (`2639 + 335 + 88 + 41 = 3103`) under the shared `3102` participant column.

## Limitations & Scope of Verdict

The confirmed findings are confined to small integer count-conservation mismatches (1 to 2 participants) in Table 1 bed-net counts and Table 2 episode-bin totals, plus minor wording and rounding slips. What still stands: the primary vaccine efficacy estimates (`75%` seasonal, `68%` standard, `73%` overall), all Table 2 log-scale hazard-ratio confidence intervals, safety findings, and prospective NCT04704830 registration are unaffected.
