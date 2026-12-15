# Audit Report: Effects of the Learning Together intervention on bullying and aggression in English secondary schools (INCLUSIVE): a cluster randomised controlled trial

- Work ID: `clin-pmc6286420`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31782-3`
- PMCID: `PMC6286420`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the 36-month outcomes of the INCLUSIVE cluster-randomised controlled trial across 40 English secondary schools (20 intervention, 20 control), published in The Lancet (DOI `10.1016/s0140-6736(18)31782-3`). The canonical anchor is the PubMed Central JATS XML (`pmc_pmc6286420`), hashed in `source_snapshot.json`.

All numerical figures below are printed unless labelled as derived. The Abstract reports 6667 (93.6%) of 7121 students providing data at baseline (3320 intervention, 3347 control) and 5960 (83.3%) of 7154 students at 36 months. The trial is registered with ISRCTN (ISRCTN10751359). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 4 unadjusted and adjusted odds ratios, Table 4 intervention-arm respondent counts against the column header, Table 1 control-arm parent-work counts and percentages, and Table 1 school-level continuous baseline variables. Exact locators sit in `proof.json`. In Table 4, the header reads "Control group (3087 students) * Intervention group (2281 students) *", the alcohol row reads "Yes 1295 (43·57%) 1044 (37·57%) 0·75 (0·58 to 0·79) .. 0·72 (0·56 to 0·92)", and the police-contact row prints 2485 (88.43%) and 325 (11.57%) in the intervention column. In Table 1, the control-column parent-work counts read "No 298 (8·7%) ... Yes 2437 (74·0%) ... Don't know 566 (11·2%)".

## Deterministic Forensic Verification

1. `chk-t4-alcohol-unadj-or-ci` (table_ratio_and_subgroup). The unadjusted odds ratio for having ever drunk alcohol is printed as 0.75 (95% CI 0.58 to 0.79; p=0.0290). The derived geometric midpoint is 0.677 (asymmetry z = 1.3008), and the implied Wald p value from those bounds is 0.000263 rather than 0.0290. Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
2. `chk-t4-header-n-2281-vs-2810` (contingency). Tables 2, 3 (36 months), and 4 list 2281 students in the intervention-group column header (3087 + 2281 = 5368 total). Yet Table 4 prints 2485 + 325 = 2810 intervention responses for police contact, 2799 for NHS service use, 2779 for alcohol use, 2754 for regular smoking, and 2753 for illicit drug offers. Every one of those five denominators exceeds 2281 by 472 to 529 students. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t1-parent-work-pct` (contingency). In Table 1's control column (n=3347), the three parent-work counts (298, 2437, 566) sum to 3301. The exact percentages out of 3301 are 9.03%, 73.83%, and 17.15% (or 16.91% out of 3347). The printed percentages (8.7%, 74.0%, 11.2%) sum to 93.9%, and 566 divided by 11.2% implies 5054 students, exceeding the control cohort. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t4-smoked-adj-or-clean` (table_ratio_and_subgroup). Adjusted OR for regular smoking (0.58, 95% CI 0.43 to 0.80; p=0.0009) has geometric midpoint 0.587 (asymmetry z = 0.0705). Verdict: REPRODUCED_CLEAN.
5. `chk-t4-alcohol-adj-or-clean` (table_ratio_and_subgroup). Adjusted OR for ever drinking alcohol (0.72, 95% CI 0.56 to 0.92; p=0.0094) has geometric midpoint 0.718 (asymmetry z = 0.0244) and implied Wald p = 0.0095. Verdict: REPRODUCED_CLEAN.
6. `chk-t1-school-baseline-carlisle` (baseline_carlisle). Across the four school-level continuous baseline measures (20 schools per arm), the correlation-adjusted Carlisle-Stouffer Z is -0.9227 (two-sided p = 0.3562). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two simple transcription patterns account for the Table 4 defects. For the unadjusted alcohol OR 0.75 (0.58 to 0.79), solving 0.75^2 / 0.58 yields 0.970; an upper bound of 0.97 gives an implied Wald p of 0.0283 (matching printed p = 0.0290), pointing to a two-digit transposition between 0.97 and 0.79. For the 36-month intervention header N, the Abstract states 5960 total respondents at 36 months; subtracting 3087 control respondents leaves 2873 intervention respondents, which accommodates all observed Table 4 denominators (up to 2810) and suggests 2873 (or a nearby 28xx count) was misprinted as 2281 across Tables 2, 3, and 4.

## Falsification Checks & Alternative Explanations

Item non-response cannot explain the 2281 header mismatch because item non-response reduces question denominators below the respondent total rather than raising five separate question denominators 472 to 529 counts above it. Nor can non-normal cluster standard errors explain the 0.75 (0.58 to 0.79) CI, since all 19 other odds ratios in Table 4 are symmetric on the log scale (asymmetry z <= 0.081) and the unadjusted alcohol p value (0.0290) contradicts (0.58 to 0.79). In Table 1, minor differences also appear in control and intervention sex percentages (1639/3288 = 49.85% printed as 49.9%; 1464/3268 = 44.80% printed as 44.9%), and Table 4 unadjusted ever-drunk-alcohol's OR is superseded by the clean adjusted OR 0.72 (0.56 to 0.92).

## Limitations & Scope of Verdict

These findings do not affect the trial's co-primary outcomes (GBS bullying score and ESYTC aggression score in Table 2), the Table 3 continuous secondary outcomes, or the adjusted Table 4 odds ratios, all of which pass arithmetic and midpoint checks. Individual-level survey data and the 35-page appendix were not inspected.
