# Audit Report: clin-pmc5884496

## Target Work & Canonical Source Anchors

This audit examines Kate Doyle, Ruti G. Levtov, Gary Barker, Gautam Gustav Bastian, Jeffrey B. Bingenheimer, Shamsi Kazimbaya, Anicet Nzabonimpa, Julie Pulerwitz, Felix Sayinzoga, Vandana Sharma, and Dominick C. Shattuck, "Gender-transformative Bandebereho couples' intervention to promote male engagement in reproductive and maternal health and violence prevention in Rwanda: Findings from a randomized controlled trial," PLoS ONE 2018;13(4):e0192756 (`DOI: 10.1371/journal.pone.0192756`, `PMCID: PMC5884496`, `PMID: 29617375`, `OpenAlex: W2795793925`, `NCT02694627`, received `2017-12-02`, accepted `2018-01-18`, published `2018-04-04`, editorial turnaround `47 days`, cited `179` times in the catalog snapshot).

Two canonical records are pinned by SHA-256 in `source_snapshot.json`:

- Target article JATS XML (`pmc_pmc5884496`, `PMC5884496`): SHA-256 `526479cfe952f639d1d1d07ba4cacdd56dd3478368b2efae9aca3ac5403305e5`.
- Trial registry record (`ctgov_nct02694627`, `NCT02694627`): SHA-256 `163edaf9faa5bea238da4c7f65d08e37a336565f8fb6b544d5c0cc92049ba6d8`.

Verification of all JATS `<contrib>` tags confirms 11 entries with `contrib-type="author"` (none carrying an editor role) and 1 handling editor in `<contrib-group>` (`contrib-type="editor"`), Jacobus P. van Wouwe (`TNO, NETHERLANDS`). Supplementary checks inspected Figure 1 (`pone.0192756.g001.jpg`) and open-access PLOS One supplements S1, S3, S5 (study protocol), and S6 (CONSORT checklist) in local cache without committing PDF binaries into this bundle.

In the priority-weighted queue (`priority_profile.json`, priority score `33.05`), `clin-pmc5884496` shares its publication venue (`PloS one`) with two prior confirmed audits: `psyc-pmc13422854` (`DECISION_P_MISMATCH`, `REGRESSION_CI_STAT_IMPOSSIBILITY`) and `psyc-pmc7790395` (`BOUNDED_DISTRIBUTION_INFEASIBLE`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`), alongside an institutional cluster link (`cluster:inst(14)`). Zero same-author or same-team prior findings appear in `priority_profile.json`. Notice that the recurring `PloS one` `CONTINGENCY_MARGIN_IMPOSSIBILITY` class appears independently here in two Table 4 women's binary outcome rows, alongside an endpoint divergence from `NCT02694627`.

## Audited Claims & Verbatim Quotes

Six source-anchored claims in `PMC5884496` and `NCT02694627` were tested verbatim against the canonical files:

- Check 1 (`chk-table4-physical-ipv-margin`, `/pmc-articleset/article/body/sec[3]/table-wrap[2]`): Table 4 states column headers `(n = 590 men, 605 women)` for Control, `(n = 533 men, 557 women)` for Intervention, and `(n = 1123 men, 1162 women)` for All, and prints: "Experienced physical violence from partner in past 12 months (women’s reports) 342 (56.53%) 186 (33.33%) 528 (45.40%)". Results text (`/pmc-articleset/article/body/sec[3]/p[3]`) repeats `33.33%`.
- Check 2 (`chk-table4-contraception-women-margin`, `/pmc-articleset/article/body/sec[3]/table-wrap[2]`): Table 4 prints: "% Used modern contraception (women’s reports) 366 (60.50%) 390 (69.89%) 756 (65.00%)".
- Check 3 (`chk-nct02694627-endpoint-divergence`, `/pmc-articleset/article/front/article-meta/abstract` and `NCT02694627`): The Abstract states: "Primary outcomes include women’s experience of physical and sexual IPV, women’s attendance and men’s accompaniment at ANC, modern contraceptive use, and partner support during pregnancy." Meanwhile, Procedure (`/pmc-articleset/article/body/sec[2]/sec[2]/p[3]`) states: "No major changes to the study protocol or study outcomes were made." In `NCT02694627`, all four registered primary outcomes and three secondary outcomes carry `timeFrame: "4 months post intervention"`, including primary outcome 3: "Gender-related attitudes (from questionnaire: a continuous scale variable, adapted from the validated Gender Equitable Men (GEM) scale)."
- Check 4 (`chk-table4-sexual-ipv-clean`, clean control): Table 4 prints: "Experienced sexual violence by partner in past 12 months (women’s reports) 364 (60.17%) 195 (35.01%) 559 (48.11%)".
- Check 5 (`chk-table3-baseline-carlisle-clean`, clean control): Table 3 reports baseline continuous balance across `n = 624` Control and `n = 571` Intervention men, beginning with "Age (years): mean (SD) 28.62 (3.76) 28.70 (3.58) 28.65 (3.68)".
- Check 6 (`chk-table4-support-sprite-clean`, clean control): Table 4 reports "Perceived support during pregnancy (women’s reports) 0.74 (0.34) 0.92 (0.20) 0.82 (0.30)", scored as the mean of 6 binary items in Table 2.

## Deterministic Forensic Verification

Executing the deterministic verification suite (`tools/verify_audit.py`) confirms three findings across two independent verdict codes and three reproducing control checks:

- Check 1 (`chk-table4-physical-ipv-margin`, `contingency`): Against Table 4 stated female denominators (`605` Control, `557` Intervention, `1162` total), `186 / 557` equals `33.3932%` rather than `33.33%`, and `528 / 1162` equals `45.4389%` rather than `45.40%`. Kernel result: `feasible = false`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- Check 2 (`chk-table4-contraception-women-margin`, `contingency`): Against the same female denominators (`557` Intervention, `1162` total), `390 / 557` equals `70.0180%` rather than `69.89%`, and `756 / 1162` equals `65.0602%` rather than `65.00%`. Kernel result: `feasible = false`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- Check 3 (`chk-nct02694627-endpoint-divergence`, `registry_diff`): Comparing `NCT02694627` registered primary outcomes (`4` domains, all at `4 months post intervention`) against the paper's declared primary outcomes (`21 months post-baseline`, `16 months post-intervention`) yields `primary_outcome_switch`, `min_token_jaccard = 0.0435`, `feasible = false`, verdict `REGISTERED_ENDPOINT_DIVERGENCE`.
- Checks 4, 5, and 6 (`REPRODUCED_CLEAN`): Adjacent Sexual IPV (`364/605 = 60.17%`, `195/557 = 35.01%`, `559/1162 = 48.11%`) reproduces cleanly (`anomalies = []`); Table 3 Carlisle-Stouffer randomization balance across all 5 continuous baseline variables yields Stouffer `Z = 0.7871` (`p = 0.4312` independent, `p = 0.6495` correlation-adjusted, Fisher `p = 0.3368`), consistent with genuine randomization; and SPRITE MILP finds an exact discrete distribution witness on `{0, 1/6, ..., 1}` for Control perceived pregnancy support (`n = 605`, mean `0.74`, SD `0.34`, `6` binary items).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the two Table 4 `CONTINGENCY_MARGIN_IMPOSSIBILITY` findings, solving `round(count / N * 100, 2)` across all 10 binary rows isolates the exact underlying denominators:

- In 8 of the 10 binary rows (all 4 male rows, Sexual IPV for women, Child physical punishment for women, and both household decision-making rows for women), implied integer denominators are less than or equal to the Table 4 header counts (`590/533/1123` men and `605/557/1162` women), matching zero to 24 item-level missing responses. Sexual IPV (`195/557 = 35.01%`, `559/1162 = 48.11%`) uses exactly `557` and `1162`.
- By contrast, Physical IPV (`186 / 33.33%`, `528 / 45.40%`) and Modern Contraception for women (`390 / 69.89%`, `756 / 65.00%`) both require an exact Intervention denominator of `N = 558` (`186/558 = 33.333%`, `390/558 = 69.892%`) and total female denominator of `N = 1163` (`605 + 558`, giving `528/1163 = 45.400%` and `756/1163 = 65.004%`).

Figure 1 (`Trial profile`) reports `575` women allocated to Intervention minus `18` women lost to follow-up at 21 months (`8` at 9 months, `18` total at 21 months as shown under 21-month loss and `Analysed (n=1090): 533 men, 557 women surveyed at 21 month follow-up included in intention-to-treat analysis`). Whether `558` women entered an intermediate analysis table or `557` in Figure 1 and Table 4's header omitted 1 Intervention woman, the printed counts and percentages violate the paper's own CONSORT flow and column headers by `+1` woman (`558 > 557`).

For `REGISTERED_ENDPOINT_DIVERGENCE`, inspection of `NCT02694627`, the August 2014 ethics protocol (`S5`), and the 21-month survey instruments (`S1` women, `S3` men) shows the divergence goes beyond timeframe extension alone:

1. `NCT02694627` (last updated `2017-04-03`, more than three months after December 2016 21-month fieldwork ended) registers four primary outcomes (`Gender division of caregiving/domestic tasks`, `Men's participation in family planning and MNCH`, `Gender-related attitudes` via adapted GEM scale, and `Women's experiences of IPV`) and three secondary outcomes (`physical punishment against children`, `Relationship quality`, `Couple communication`), all with `timeFrame: "4 months post intervention"`.
2. `S1` and `S3` prove that the omitted endpoints were collected at 21 months (`Part 4: Relationships`, items `D04`/`D.3` quarreling and `D05` communication; `Part 8: Gender Attitudes`). Notice also that `NCT02694627` later lists `Levtov et al. (2022)` (`PMID: 36219325`), which reported equitable gender attitudes and relationship quality in a separate mediation paper.
3. In `PMC5884496`, however, the Abstract elevates women's ANC attendance to a primary outcome, omits `Gender-related attitudes` (GEM) plus `Relationship quality` and `Couple communication` without mention, omits `Gender division of tasks` from the Abstract primary list, and introduces `Men's dominance in household decision-making` in Table 4 alongside secondary child physical punishment without distinguishing primary versus secondary status.

## Falsification Checks & Alternative Explanations

We ran five mandatory falsification checks before confirming either defect:

1. Table footnotes and missing-data notes: Table 4 contains only one footnote (`t004fn001`), specifying regression covariate adjustment (`age`, `education`, and baseline `socio-economic status`). Neither Table 4 nor the full JATS XML (`0` hits for `558`, `1163`, `missing`, or `excluded`) mentions `n = 558` or `n = 1163`. Item non-response can lower a cell denominator below `557` (as observed in child punishment `374/548`), but cannot raise `557` surveyed Intervention women to `558`.
2. Rounding tolerance: Across 2 decimal places (`33.33%`, `45.40%`, `69.89%`, `65.00%`), all four numbers lie outside exact rounding for `N = 557` and `N = 1162` (`33.39%`, `45.44%`, `70.02%`, `65.06%`) and match `N = 558` and `N = 1163` identically.
3. Disclosed timeframe changes: Methods (`sec[2]/p`) and Discussion (`sec[4]/p[1]`) openly state that `PMC5884496` presents 21-month (`16 months post-intervention`) outcomes rather than 9-month (`4 months post-intervention`) outcomes ("not reported here") to emphasize longer-term effects, and Procedure (`sec[2]/sec[2]/p[3]`) discloses retrospective registration on `2016-02-29`. However, Procedure explicitly states "No major changes to the study protocol or study outcomes were made", and CONSORT checklist Item 6b (`S6`) states "N/A". Those statements conflict directly with omitting registered primary and secondary outcomes (`GEM` attitudes, `Relationship quality`, `Couple communication`) and adding `women's ANC attendance` as a primary outcome.
4. Protocol (`S5`) baseline scope: Protocol Section 3.6iii (`S5`, August 2014) included household decision-making and ANC attendance in its broad list of measured outcomes alongside gender attitudes and couple communication, confirming these items existed before trial launch, rather than justifying their selective presence/absence in the post-2016 `NCT02694627` record and CONSORT 6b declaration.
5. Regression and baseline integrity: Baseline randomization balance (Carlisle `Z = 0.7871`, `p = 0.4312`), Sexual IPV percentages (`557`/`1162`), and Table 4 OR/IRR/Beta confidence interval symmetry passed independent checks cleanly, ruling out systemic fabrication.

## Limitations & Scope of Verdict

This audit establishes two objective discrepancies using only SHA-256-pinned JATS XML and ClinicalTrials.gov v2 JSON: a `+1` respondent margin contradiction in two Table 4 women's binary outcomes (`N = 558 / 1163` versus CONSORT and Table 4 header `N = 557 / 1162`) under `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and undisclosed omissions and additions relative to registered `NCT02694627` endpoints alongside explicit denial of outcome changes under `REGISTERED_ENDPOINT_DIVERGENCE`. It reports mathematical and registry comparisons strictly as observed without inferring author intent or re-estimating GEE regressions because individual-level participant data are access-controlled (`Data Availability` note).

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML, ClinicalTrials.gov JSON, and RFC 3161 cryptographic timestamping.
