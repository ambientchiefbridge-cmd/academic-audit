# Audit Report: clin-pmc13135162

## Target Work & Canonical Source Anchors

This audit examines Mei Rui, Anthony Brandt, Linda Moore, Enshuo Hsu, Christof Karmonik, Aparajitha Verma, Miguel Valdivia y Alvarado, Jefferson Todd Frazier, and Atiya Dhala, "Impact of Prescribed and Self-Selected Music Interventions on Stress, Sleep, Heart Rate Variability, and Brain Connectivity in Surgeons Using 7-Tesla Functional Magnetic Resonance Imaging and Wearable Actigraphy: Multimodal Feasibility Randomized Controlled Trial," JMIR Formative Research 2026;10:e84899 (`DOI: 10.2196/84899`, `PMCID: PMC13135162`, `PMID: 42061859`, received `2025-09-26`, accepted `2026-03-18`, published `2026-04-17`, editorial turnaround `173 days`, cited `1` time in the catalog snapshot).

Two canonical records are pinned by SHA-256 in `source_snapshot.json`:

- Target article JATS XML (`pmc_pmc13135162`, `PMC13135162`): SHA-256 `6ad5955b3991624189137b1cd610304688ec22b8720cb97f88811bf930d11f16`.
- ClinicalTrials.gov APIv2 record (`nct_NCT05980429`, `NCT05980429`): SHA-256 `606ed6146684b4d04948047d9709533f4cbb38848302b83f30b04809f533b50a`.

Inspection of JATS `<contrib>` tags confirms nine entries with `contrib-type="author"` (none carrying an editor role) and two handling editors with `contrib-type="editor"`, Amy Schwartz (`/pmc-articleset/article/front/article-meta/contrib-group[1]/contrib[1]`) and Matthew Balcarras (`/pmc-articleset/article/front/article-meta/contrib-group[1]/contrib[2]`), alongside one peer reviewer (`Jinyu Guo`).

## Audited Claims & Verbatim Quotes

Five source-anchored checks target Table 9 (`/pmc-articleset/article/body/sec[3]/sec[4]/table-wrap`, caption "Summary of subjective stress survey measures"), whose arm headers specify `Prescribed music (n=4)`, `Self-selected music (n=5)`, and `Control (n=5)`:

- Check 1 (`chk-table9-mbi-cloned-tuples`): Table 9 prints the Maslach Burnout Inventory (footnote `d`) rows verbatim as: "Burnout d Pre, mean (SD) 15.75 (11.24) 11.00 (10.61) 8.80 (3.42) Post, mean (SD) 8.25 (5.12) 8.20 (6.61) 8.60 (3.51) P value .13 .23 .80 Depersonalization d Pre, mean (SD) 11.00 (10.61) 7.20 (4.60) 8.20 (4.15) Post, mean (SD) 8.20 (6.61) 6.60 (4.47) 4.00 (2.00) P value .23 .50 .06 Personal achievement d Pre, mean (SD) 8.80 (3.42) 43.80 (3.83) 40.80 (1.30) Post, mean (SD) 8.60 (3.51) 45.00 (3.54) 42.40 (2.41) P value .80 .58 .10".
- Check 2 (`chk-table9-depers-post-prescribed-grim`): In `Prescribed music (n=4)`, `Depersonalization Post, mean (SD)` is reported as `8.20 (6.61)`.
- Check 3 (`chk-table9-pa-pre-prescribed-grim`): In `Prescribed music (n=4)`, `Personal achievement Pre, mean (SD)` is reported as `8.80 (3.42)`.
- Check 4 (`chk-table9-pa-post-prescribed-grim`): In `Prescribed music (n=4)`, `Personal achievement Post, mean (SD)` is reported as `8.60 (3.51)`.
- Check 5 (`chk-table9-burnout-pre-prescribed-clean`, clean control): In the un-cloned `Burnout` row for `Prescribed music (n=4)`, Pre and Post means are printed as `15.75 (11.24)` and `8.25 (5.12)`.
- Check 6 (`chk-nct05980429-retrospective-registry`): Methods state verbatim "The parallel randomized controlled design (NCT05980429) involved a small sample of full-time attending surgeons" alongside "Trial Registration ClinicalTrials.gov NCT05980429", with no mention of retrospective registration.

## Deterministic Forensic Verification

Running `tools/verify_audit.py` against the SHA-256-pinned JATS XML and ClinicalTrials.gov APIv2 JSON confirms five defects across three independent verdict codes and one reproducing control check:

- Check 1 (`chk-table9-mbi-cloned-tuples`, `synthetic_data_forensics`, `mode="cloned_summary_tuples"`): Across all 18 Maslach Burnout Inventory cells (`3` subscales by `2` periods by `3` randomized arms, 2 decimal places each), 4 exact `(mean, SD)` tuples duplicate verbatim across distinct arms and subscales (`11.00 (10.61)`, `8.20 (6.61)`, `8.80 (3.42)`, `8.60 (3.51)`), together with their paired t-test p-values (`.23` and `.80`). Under independent Gaussian rounding bins, the conservative pairwise Poisson collision upper bound is `expected_collisions_upper = 0.000578`, yielding `p_collision_upper < 1e-10` (`0.0` in IEEE-754 double precision) and verdict `SYNTHETIC_DATA_DISPERSION_ANOMALY`.
- Check 2 (`chk-table9-depers-post-prescribed-grim`, `grim`): Testing `mean = 8.20` for `n = 4` (`items_per_score = 1`, bounds `[0, 30]`) yields `feasible = false` (closest feasible means `8.00`, `8.25`, `8.50`), verdict `ARITHMETIC_IMPOSSIBILITY`.
- Check 3 (`chk-table9-pa-pre-prescribed-grim`, `grim`): Testing `mean = 8.80` for `n = 4` (`items_per_score = 1`, bounds `[0, 48]`) yields `feasible = false` (closest feasible means `8.50`, `8.75`, `9.00`), verdict `ARITHMETIC_IMPOSSIBILITY`.
- Check 4 (`chk-table9-pa-post-prescribed-grim`, `grim`): Testing `mean = 8.60` for `n = 4` (`items_per_score = 1`, bounds `[0, 48]`) yields `feasible = false` (closest feasible means `8.25`, `8.50`, `8.75`), verdict `ARITHMETIC_IMPOSSIBILITY`.
- Check 5 (`chk-table9-burnout-pre-prescribed-clean`, `grim`): Testing `mean = 15.75` for `n = 4` reproduces cleanly (`63 / 4 = 15.75`, verdict `REPRODUCED_CLEAN`), alongside `Burnout Post = 8.25` (`33 / 4 = 8.25`).
- Check 6 (`chk-nct05980429-retrospective-registry`, `registry_diff`): ClinicalTrials.gov APIv2 `statusModule` for `NCT05980429` records `startDateStruct = 2020-06-01` (ACTUAL), `primaryCompletionDateStruct = 2021-06-30` (ACTUAL), `completionDateStruct = 2021-08-31` (ACTUAL), and `studyFirstSubmitDate = 2023-07-18` (`1,142` days after start and `748` days after primary completion), with zero disclosure of retrospective registration in `PMC13135162` (verdict `REGISTERED_ENDPOINT_DIVERGENCE`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The exact numerical layout of Table 9 isolates a concrete transposition error in the Maslach Burnout Inventory block:

- In `Burnout`, the three randomized arms print `15.75 (11.24)` / `8.25 (5.12)` / `P = .13` (`Prescribed music, n=4`), `11.00 (10.61)` / `8.20 (6.61)` / `P = .23` (`Self-selected music, n=5`), and `8.80 (3.42)` / `8.60 (3.51)` / `P = .80` (`Control, n=5`).
- Immediately below, the `Prescribed music (n=4)` column of `Depersonalization` prints `11.00 (10.61)` / `8.20 (6.61)` / `P = .23`, copying the entire `Self-selected music (n=5)` Burnout triad.
- Immediately below that, the `Prescribed music (n=4)` column of `Personal achievement` prints `8.80 (3.42)` / `8.60 (3.51)` / `P = .80`, copying the entire `Control (n=5)` Burnout triad. That substitution also drops Prescribed music `Personal achievement` to `8.80` and `8.60`, more than 30 points below the `40.80` to `45.00` range observed in the other two randomized arms.

Every duplicated mean (`8.20 = 41/5`, `8.80 = 44/5`, `8.60 = 43/5`) is an exact fifth-integer ratio (`k/5`) from an `n = 5` arm that cannot be produced by `n = 4` (`k/4` ends only in `.00`, `.25`, `.50`, or `.75`).

## Falsification Checks & Alternative Explanations

We tested four alternative explanations before confirming these defects:

1. Missing-item imputation: Table 9 footnote `a` states "From State-Trait Anxiety Inventory; higher scores indicate greater anxiety. Missing answers were filled with 2.5 points." That footnote attaches only to `State anxiety` and `Trait anxiety`, not to footnote `d` (`Maslach Burnout Inventory`). Even if a fractional imputation had altered `Prescribed music` MBI means, it could not independently reproduce four 2-decimal `(mean, SD)` pairs and two paired t-test p-values verbatim from two different `n = 5` arms.
2. Item-level participant dropout (`n < 4`): Every integer sample size `1 <= n <= 4` yields fractional endings strictly inside `{.00, .25, .33, .50, .67, .75}`. None of `.20`, `.60`, or `.80` is reachable for any integer `n <= 4`.
3. Non-integer subscale averaging: Standard MBI subscales sum integer 0-6 item responses (Emotional Exhaustion / Burnout `0-54`, Depersonalization `0-30`, Personal Achievement `0-48`), matching the `40.80` to `45.00` Personal achievement values and the exact quarter-integer `15.75` and `8.25` Burnout means in `Prescribed music (n=4)`.
4. Terminal-digit screen excluded: Automated precheck also noted excess terminal digits `0` and `5` across all 9 tables (`143` decimal tokens), but that pattern is an expected arithmetic consequence of dividing integer scores by `n = 4` and `n = 5`. Terminal-digit uniformity was therefore rejected as a finding and omitted from `proof.json`.

## Limitations & Scope of Verdict

This audit establishes three objective discrepancies from the SHA-256-pinned JATS XML of `PMC13135162` and canonical ClinicalTrials.gov record `NCT05980429`: verbatim duplication of four 2-decimal `(mean, SD)` tuples (and two paired p-values) across distinct randomized arms and MBI subscales under `SYNTHETIC_DATA_DISPERSION_ANOMALY`, three `n = 4` integer-sum GRIM violations under `ARITHMETIC_IMPOSSIBILITY`, and an undisclosed 1,142-day retrospective trial registration submitted more than two years after primary completion under `REGISTERED_ENDPOINT_DIVERGENCE`. Participant-level survey records are not publicly deposited, so this audit cannot reconstruct the true `Prescribed music (n=4)` Depersonalization and Personal achievement scores and reports the tabular and registry contradictions strictly as observed without inferring how they occurred.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.
