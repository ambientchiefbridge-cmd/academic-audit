# Audit Report: Sample Denominator Mixing in Baseline Proportions and Pre-Post Knowledge Scores in Tan et al. (2026)

## Target Work & Canonical Source Anchors

This audit examines Tan, Son, Nie, Yang, Staiano, Wang, Shepherd, Queen, Gordon, and Chen (2026), "Integrating technology-assisted behavioral management into a summer obesity prevention intervention program: a pilot controlled trial," published in Frontiers in Physiology (DOI `10.3389/fphys.2026.1914161`; PMCID `PMC13623721`; received June 19, 2026; accepted August 18, 2026; published September 16, 2026; turnaround 60 days). Canonical source verification used live NCBI PMC JATS XML (`PMC13623721_fullText.xml`, 144,032 bytes, SHA-256 `8e279f98c9a201185430bdb0bb0e6553e89da018ab0271231bd978a0b0f15b3c`). Contributor tag verification confirmed ten `contrib-type="author"` entries (eight carrying verified ORCID records and two, Katie Queen and Stewart Gordon, without ORCIDs on OpenAlex) and zero editor entries inside `<contrib>`, while back-matter footnote `<fn id="n1" fn-type="edited-by">` lists Zan Gao (The University of Tennessee, Knoxville, United States) as the handling editor. Crossref showed no `update-to` or `updated-by` correction notices.

Catalog priority profiling reported one institutional `cluster:inst(1)` link (`psyc-pmc7832119`, sharing Our Lady of the Lake Regional Medical Center) with `confirmed_links: []` because `psyc-pmc7832119` had no completed audit at inspection time. Intra-XML competing-interest verification (`verify_undisclosed_coi`) returned `REPRODUCED_CLEAN`, matching disclosed support from the Louisiana Board of Regents (`LEQSF(2022-24)-RD-A-03`), LSU Foundation/Our Lady of the Lake Health Collaboration in Action Program 2024, and the Helen "Bessie" Silverberg Pliner Professorship.

## Audited Claims & Verbatim Quotes

Quantitative claims were extracted and anchored verbatim to JATS XML elements:

1. Table 2 (`//table-wrap[@id='T2']`) reports `"Sex Male 17 7 10 Female 9 5 4"`, `"Age 11 10 3 7 12 8 5 3 13 6 3 3 14 2 1 1"`, and `"Race Black/African American 13 4 9 Asian American 9 8 1 White American 3 0 3 Hispanic American 1 0 1"` across total baseline `N = 26` (`CG = 12`, `IG = 14`).
2. Section 3.1 (`//body//p[contains(., '64% male')]`) states: `"As shown in Table 2 , baseline characteristics include all 26 participants who completed the baseline assessment. One IG participant withdrew after Week 1 but was retained in baseline descriptive analyses. the sample was composed of 64% male participants, with the majority identifying as Black/African American ( n = 13) or Asian Americans ( n = 9)."`.
3. Section 3.4.4 (`//body//p[contains(., '20.36')]`) states: `"Figure 9 shows that CG demonstrated a slight decline in PA self-efficacy, while the IG remained unchanged ( N = 25), and PA and fitness knowledge increased from pre- to post-test in both groups (CG: from 21.50 to 22.08; IG: from 20.36 to 22.08)."`. Methods (`//body//p[contains(., '29 multiple-choice')]`) specify 29 dichotomous items (`0 to 29` integer sum: `"Each correct response was assigned one point, whereas incorrect or unanswered items were assigned zero points."`), and Statistical Analysis (`//body//p[contains(., 'R version 4.5.0')]`) requires complete-case inclusion (`participants with incomplete data for a specific analysis were excluded from that analysis`).
4. Table 4 (`//table-wrap[@id='T4']`) reports Fitbit days (`n = 10`, range 4 to 43 days, `196 person-days; 19.6 ± 14.2 days/participant`), and Section 3.3 (`//body//p[contains(., '571 messages')]`) breaks down `851` chatbot responses into `571` (`67.1%`), `132` (`15.5%`), `77` (`9.0%`), and `71` (`8.3%`).

## Deterministic Forensic Verification

Two deterministic discrepancies and five clean control checks were verified by the kernel:

1. In `chk-table2-sex-pct-mismatch` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), Table 2 records `17` male and `9` female participants across `N = 26` baseline participants (`CG = 12`, `IG = 14`), giving `17 / 26 = 65.38%` (`65%` rounded to an integer), whereas Section 3.1 states `64%` male across those same `26` baseline records (`exact_pct = 65.38` vs `reported_pct = 64.0`).
2. In `chk-paf-knowledge-ig-pre-grim` (`ARITHMETIC_IMPOSSIBILITY`), under the declared complete-case `N = 25` analysis (`CG = 12`, `IG = 13`) and unweighted `0 to 29` integer scoring (`items_per_score = 1`), GRIM finds zero feasible integer sums for `M = 20.36` at `n = 13` (closest feasible values are `264 / 13 = 20.31` and `265 / 13 = 20.38`, minimum delta `0.0246`).
3. Five verified controls (`REPRODUCED_CLEAN`) confirm arithmetic consistency elsewhere: `chk-paf-knowledge-ig-post-clean` (`287 / 13 = 22.08`), `chk-table2-age-clean` (`10 + 8 + 6 + 2 = 26`), `chk-table2-race-clean` (`13 + 9 + 3 + 1 = 26`), `chk-table4-fitbit-sprite-clean` (MILP witness `{6: 3, 10: 1, 15: 2, 27: 2, 42: 2}` on `[4, 43]`, sum `196`, mean `19.6`, sample SD `14.2`), and `chk-p044-feedback-clean` (`571 + 132 + 77 + 71 = 851`, percentages `67.1%`, `15.5%`, `9.0%`, `8.3%`).

![Baseline versus completer denominator mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Both confirmed anomalies trace deterministically to mixing baseline (`N = 26`, `IG n = 14`) and post-withdrawal completer (`N = 25`, `IG n = 13`) denominators after one intervention-group participant withdrew following Week 1 (Figure 1). For `chk-table2-sex-pct-mismatch`, `16 / 25` equals `64.0%` exactly; thus, Section 3.1 applied the post-withdrawal proportion (likely from a male Week-1 withdrawal leaving `16` males among `25` completers) while stating that all `26` baseline participants were retained in Table 2 (similarly, the Abstract writes `"Twenty-five participants"` before specifying `IG n = 14` plus `CG n = 12`). Conversely, for `chk-paf-knowledge-ig-pre-grim`, `285 / 14 = 20.3571` rounds cleanly to `20.36`, showing that the pre-test PAF knowledge mean retained all `14` allocated IG participants despite Section 3.4.4 declaring `N = 25` (`12 + 13`) and Methods mandating exclusion of incomplete pre-post cases. Inspection of all 24 plotted means across Figures 8 and 9 confirms that all four Figure 8 IG Pre outcomes (`3.77 = 49/13`, `1.46 = 19/13`, `4.62 = 60/13`, `8.69 = 113/13`) and Figure 9 Self-efficacy IG Pre (`27.85 = 362/13`, impossible for `n = 14`) used `n = 13`.

## Falsification Checks & Alternative Explanations

Several potential false-positive patterns were explicitly tested and excluded rather than flagged:

1. Table 3 acceptability percentage scores (`n = 13`, converted by `(1 - raw mean/6) * 100`): Trialability Week 2 (`50.4%`) and Observability Week 1 (`45.2%`) and Week 2 (`51.0%`) do not align with integer multiples of `n = 13` items under complete item responses. Because neither Methods nor Table 3 excludes partial item missingness on the 24-item Perceived-Attribute Questionnaire (unlike PAF knowledge, where missing items explicitly score `0`), Table 3 was excluded from GRIM flagging.
2. Section 3.2 teacher fidelity ratings (`n = 10` camp days): teacher focus (`3.20 ± 0.75` on 1 to 5) and enjoyment (`2.40 ± 0.49` on 1 to 3) fail sample-SD GRIMMER (`N - 1` denominator) but match exact integer sums (`32/10 = 3.20`, `24/10 = 2.40`) under population SD (`N` denominator: `sqrt(5.6/10) = 0.7483`, `sqrt(2.4/10) = 0.4899`) and were therefore excluded.
3. Table 4 Fitbit averages (`30,079 / 196 = 153.5`) and Figure 2 camp activity percentages (`46.6% + 13.0% + 40.4% = 100.0%`) verified clean.
4. For `20.36` in PAF knowledge, Methods explicitly rules out fractional scoring (`1` point per correct item, `0` for incorrect or unanswered items), ruling out non-integer item divisors as an alternative explanation.

## Limitations & Scope of Verdict

Because participant-level de-identified datasets are restricted under IRB protocol `IRBAM-25-0015` ("available from the corresponding author on reasonable request"), re-execution on raw records was not possible. This audit relies strictly on canonical XML text, tables, and summary equations; it documents arithmetic and denominator inconsistencies without inferring personal intent.

## License & AI-Assistance Disclosure

Audit prose (`report.md`), canonical anchors (`source_snapshot.json`), proof records (`proof.json`), and local SVG graphics (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Base verification kernel scripts remain licensed under `Apache-2.0`. Computational screening, GRIM/SPRITE checks, and drafting were assisted by `antigravity-hourly`, with every quote anchor and arithmetic check reproduced deterministically.
